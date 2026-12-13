"""Complete the interrupted style migration; the reader edition inputs TOME."""
from datetime import datetime, timezone
from pathlib import Path
import hashlib, json, shutil, subprocess
from local_tex import tex_environment

ROOT = Path(__file__).resolve().parents[1]
history = ROOT/'records/history/ch03_before_author_year_suffix_fix'
assert history.is_dir()
assert (ROOT/'TOME_WITH_HIS_TEXT.tex').read_text() == (history/'TOME_WITH_HIS_TEXT.tex').read_text()
assert r'\input{TOME}' in (ROOT/'TOME_WITH_HIS_TEXT.tex').read_text()
assert r'\bibliographystyle{TOME_II_B_apalike}' in (ROOT/'TOME.tex').read_text()
assert not (ROOT/'records/CH03_AUTHOR_YEAR_SUFFIX_AND_LAYOUT_FIX.json').exists()
p = ROOT/'chapters/03_surface_zero_cycles.tex'
content = p.read_text()
old_heading = r'\section{Proposed surface argument: verification incomplete}'
assert content.count(old_heading) == 1
content = content.replace(old_heading, r'\section{Proposed surface argument}')
old_line = r'Adding a contractible presentation \(C\xrightarrow{1}C\) leaves'
new_line = 'Adding a contractible presentation\n\\[\n C\\xrightarrow{1}C\n\\]\nleaves'
assert content.count(old_line) == 1
content = content.replace(old_line, new_line)
p.write_text(content)
for name in ['TOME', 'TOME_WITH_HIS_TEXT']:
    aux = ROOT/(name+'.aux')
    data = aux.read_text()
    assert data.count(r'\bibstyle{apalike}') == 1
    aux.write_text(data.replace(r'\bibstyle{apalike}', r'\bibstyle{TOME_II_B_apalike}'))
    run = subprocess.run(['bibtex', name], cwd=ROOT, env=tex_environment(),
                         capture_output=True, text=True)
    (ROOT/'logs'/('bibtex_'+name+'_suffix_bootstrap_corrected.txt')).write_text(run.stdout+run.stderr)
    assert run.returncode == 0, run.stdout+run.stderr
    assert 'The style file: TOME_II_B_apalike.bst' in run.stdout
    assert '2026{' not in (ROOT/(name+'.bbl')).read_text()
before = {str(f.relative_to(history)): hashlib.sha256(f.read_bytes()).hexdigest()
          for f in history.rglob('*') if f.is_file()}
upstream = ROOT.parent/'tex-runtime/install/usr/share/texlive/texmf-dist/bibtex/bst/base/apalike.bst'
receipt = {
    'created_utc': datetime.now(timezone.utc).isoformat(),
    'actor': 'GPT-6 Astra (OpenAI), ChatGPT Pro; reasoning effort not separately exposed; no human check',
    'history': str(history.relative_to(ROOT)), 'before_sha256': before,
    'interrupted_first_migration': 'The first migration stopped after changing TOME.tex: the reader edition contains only an input of TOME and has no separate bibliography-style line. That assumption was corrected here. The first bootstrap still used the old auxiliary style; it is superseded by the explicitly verified corrected bootstrap logs.',
    'upstream_sha256': hashlib.sha256(upstream.read_bytes()).hexdigest(),
    'modified_style': 'TOME_II_B_apalike.bst',
    'modified_style_sha256': hashlib.sha256((ROOT/'TOME_II_B_apalike.bst').read_bytes()).hexdigest(),
    'license': 'Original license preserved; modified file renamed as required.',
    'failure': '27th identical author/year suffix became an opening brace, breaking bibitem syntax.',
    'solution': 'Bijective base26 lower-case suffixes, source authors and years unchanged.',
    'actual_bibtex_control': 'records/CH03_BIBLIOGRAPHY_SUFFIX_CONTROL.json: all703 repeated-author/year labels plus singleton verified by independent lexical word enumeration.',
    'production_bootstrap': 'Both edition logs identify the modified style; malformed brace suffix is absent.',
    'layout_changes': ['Shortened surface section heading while retaining the explicit OPEN status paragraph.', 'Moved the unchanged contractible presentation formula into display math.'],
    'mathematical_change': False,
    'after_sha256': {rel: hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()
        for rel in ['TOME.tex','TOME_WITH_HIS_TEXT.tex','chapters/03_surface_zero_cycles.tex']},
    'full_build_visual_review': 'pending'
}
(ROOT/'records/CH03_AUTHOR_YEAR_SUFFIX_AND_LAYOUT_FIX.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
