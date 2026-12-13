"""Preserve the failed build and extend apalike's finite suffix counter.

This changes bibliography disambiguation and two line breaks, not mathematics.
The upstream license permits redistribution only under a different filename.
"""
from datetime import datetime, timezone
from pathlib import Path
import hashlib, json, shutil

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT.parent
history = ROOT / 'records/history/ch03_before_author_year_suffix_fix'
assert not history.exists(), 'This migration must run only once.'
history.mkdir(parents=True)
before = {}
paths = ['TOME.tex', 'TOME_WITH_HIS_TEXT.tex',
         'chapters/03_surface_zero_cycles.tex']
for name in ['TOME', 'TOME_WITH_HIS_TEXT']:
    paths += [name + ext for ext in ['.aux', '.bbl', '.blg', '.log']]
    paths += ['logs/' + name + '_full_parallel_' + str(i) + '.txt' for i in [1, 2]]
    paths += ['logs/bibtex_' + name + '.txt']
for rel in paths:
    source = ROOT / rel
    if source.is_file():
        dest = history / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, dest)
        before[rel] = hashlib.sha256(source.read_bytes()).hexdigest()

upstream = WORK / 'tex-runtime/install/usr/share/texlive/texmf-dist/bibtex/bst/base/apalike.bst'
original = upstream.read_text()
modified = original.replace(
    'STRINGS { last.label next.extra }',
    'STRINGS { last.label next.extra suffix.string }', 1).replace(
    'INTEGERS { last.extra.num }',
    'INTEGERS { last.extra.num suffix.value suffix.quotient }', 1)
old = '''FUNCTION {forward.pass}
{ last.label label =
    { last.extra.num #1 + 'last.extra.num :=
      last.extra.num int.to.chr$ 'extra.label :=
    }
    { "a" chr.to.int$ 'last.extra.num :=
      "" 'extra.label :=
      label 'last.label :=
    }
  if$
}'''
new = '''% Renamed adaptation, 2026-12-05, GPT-6 Astra (OpenAI), ChatGPT Pro.
% Use bijective base 26: a,...,z,aa,...,az,ba,...,zz,aaa,... .
% BibTeX has no integer-division primitive; the inner loop divides by 26.
FUNCTION {format.extra.label}
{ 'suffix.value :=
  "" 'suffix.string :=
  { suffix.value #0 > }
  { suffix.value #1 - 'suffix.value :=
    #0 'suffix.quotient :=
    { suffix.value #25 > }
    { suffix.value #26 - 'suffix.value :=
      suffix.quotient #1 + 'suffix.quotient :=
    }
    while$
    suffix.value "a" chr.to.int$ + int.to.chr$
      suffix.string * 'suffix.string :=
    suffix.quotient 'suffix.value :=
  }
  while$
  suffix.string
}

FUNCTION {forward.pass}
{ last.label label =
    { last.extra.num #1 + 'last.extra.num :=
      last.extra.num format.extra.label 'extra.label :=
    }
    { #1 'last.extra.num :=
      "" 'extra.label :=
      label 'last.label :=
    }
  if$
}'''
assert modified.count(old) == 1
modified = modified.replace(old, new)
notice = '% TOME_II_B_apalike.bst: renamed, modified version; upstream license retained below.\n'
bst = ROOT / 'TOME_II_B_apalike.bst'
assert not bst.exists()
bst.write_text(notice + modified)

for rel in ['TOME.tex', 'TOME_WITH_HIS_TEXT.tex']:
    p = ROOT / rel
    content = p.read_text()
    assert content.count(r'\bibliographystyle{apalike}') == 1
    p.write_text(content.replace(r'\bibliographystyle{apalike}',
                                r'\bibliographystyle{TOME_II_B_apalike}'))

p = ROOT / 'chapters/03_surface_zero_cycles.tex'
content = p.read_text()
old_heading = r'\section{Proposed surface argument: verification incomplete}'
assert content.count(old_heading) == 1
content = content.replace(old_heading, r'\section{Proposed surface argument}')
old_line = r'Adding a contractible presentation \(C\xrightarrow{1}C\) leaves'
new_line = 'Adding a contractible presentation\n\\[\n C\\xrightarrow{1}C\n\\]\nleaves'
assert content.count(old_line) == 1
content = content.replace(old_line, new_line)
p.write_text(content)

# The failed second pass left a malformed bibliography. Bootstrap BibTeX with
# the new style before a fresh LaTeX pass; these are generated auxiliary files.
for name in ['TOME', 'TOME_WITH_HIS_TEXT']:
    aux = ROOT / (name + '.aux')
    data = aux.read_text()
    assert data.count(r'\bibstyle{apalike}') == 1
    aux.write_text(data.replace(r'\bibstyle{apalike}', r'\bibstyle{TOME_II_B_apalike}'))

receipt = {
    'created_utc': datetime.now(timezone.utc).isoformat(),
    'actor': 'GPT-6 Astra (OpenAI), ChatGPT Pro; reasoning effort not separately exposed; no human check',
    'upstream': str(upstream.relative_to(WORK)),
    'upstream_sha256': hashlib.sha256(upstream.read_bytes()).hexdigest(),
    'modified_style': bst.name,
    'modified_style_sha256': hashlib.sha256(bst.read_bytes()).hexdigest(),
    'license': 'Original license preserved; modified file renamed as required.',
    'failure': 'The 27th identical author/year label became an opening brace, which broke the optional bibitem argument.',
    'solution': 'Bijective base-26 lower-case letter suffixes; source authors and years unchanged.',
    'history': str(history.relative_to(ROOT)), 'before_sha256': before,
    'after_sha256': {rel: hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()
                     for rel in ['TOME.tex', 'TOME_WITH_HIS_TEXT.tex', 'chapters/03_surface_zero_cycles.tex']},
    'layout_changes': ['Shortened section heading; explicit OPEN status paragraph retained.',
                       'Displayed the contractible presentation already present in the cofactor proof.'],
    'mathematical_change': False,
    'verification': 'Pending actual BibTeX suffix fixture and full dual-edition build.'
}
(ROOT/'records/CH03_AUTHOR_YEAR_SUFFIX_AND_LAYOUT_FIX.json').write_text(json.dumps(receipt, indent=2)+'\n')
print(json.dumps(receipt, indent=2))
