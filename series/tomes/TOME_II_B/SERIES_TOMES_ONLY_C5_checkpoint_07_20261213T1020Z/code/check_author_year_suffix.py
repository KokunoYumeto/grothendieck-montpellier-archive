"""Exercise the modified style using actual BibTeX, including z/aa and zz/aaa."""
from datetime import datetime, timezone
from pathlib import Path
import hashlib, json, os, re, subprocess, tempfile
from local_tex import tex_environment

ROOT = Path(__file__).resolve().parents[1]
fixture = ROOT / 'records/bibliography_suffix_fixture'
fixture.mkdir(exist_ok=True)
work = Path(tempfile.mkdtemp(prefix='tome_ii_b_bibtex_suffix_'))
entries = []
for i in range(1, 704):
    entries.append('@misc{same%04d, author={{Suffix Control}}, year={2026}, title={Title %04d}}' % (i, i))
entries.append('@misc{single, author={{Unique Control}}, year={2025}, title={Single item}}')
(work/'fixture.bib').write_text('\n'.join(entries)+'\n')
(work/'fixture.aux').write_text('\\relax\n\\citation{*}\n\\bibstyle{TOME_II_B_apalike}\n\\bibdata{fixture}\n')
env = tex_environment()
env['BSTINPUTS'] = str(ROOT) + os.pathsep + env.get('BSTINPUTS', '')
run = subprocess.run(['bibtex', 'fixture'], cwd=work, env=env,
                     capture_output=True, text=True)
(fixture/'bibtex_stdout.txt').write_text(run.stdout + run.stderr)
assert run.returncode == 0, run.stdout + run.stderr
bbl = (work/'fixture.bbl').read_text()
actual = dict(re.findall(r'\\bibitem\[.*?, 2026([a-z]+)\]\{same(\d{4})\}', bbl))
# A distinct reference construction enumerates all words by length and lexical
# order, rather than duplicating the style's repeated-subtraction algorithm.
import itertools, string
words = []
for length in [1, 2, 3]:
    for letters in itertools.product(string.ascii_lowercase, repeat=length):
        words.append(''.join(letters))
        if len(words) == 703:
            break
    if len(words) == 703:
        break
expected = {word: '%04d' % i for i, word in enumerate(words, 1)}
assert actual == expected, (len(actual), len(expected), sorted(set(expected)-set(actual))[:5])
assert re.search(r'\\bibitem\[.*?, 2025\]\{single\}', bbl)
assert '2026{' not in bbl
for ext in ['.bib', '.aux', '.bbl', '.blg']:
    (fixture/('fixture'+ext)).write_bytes((work/('fixture'+ext)).read_bytes())
receipt = {
    'created_utc': datetime.now(timezone.utc).isoformat(),
    'style_sha256': hashlib.sha256((ROOT/'TOME_II_B_apalike.bst').read_bytes()).hexdigest(),
    'actual_bibtex_entries_checked': 704,
    'duplicate_group': 703,
    'independent_reference': 'Lexical enumeration of lower-case words by increasing length.',
    'boundaries': {str(i): words[i-1] for i in [1,2,25,26,27,52,53,676,702,703]},
    'singleton_unsuffixed': True,
    'malformed_opening_brace_absent': True,
    'result': 'passed'
}
(ROOT/'records/CH03_BIBLIOGRAPHY_SUFFIX_CONTROL.json').write_text(json.dumps(receipt, indent=2)+'\n')
print(json.dumps(receipt, indent=2))

# Regenerate the two malformed existing bibliographies before the full build.
for name in ['TOME', 'TOME_WITH_HIS_TEXT']:
    run = subprocess.run(['bibtex', name], cwd=ROOT, env=env,
                         capture_output=True, text=True)
    (ROOT/'logs'/('bibtex_'+name+'_suffix_bootstrap.txt')).write_text(run.stdout+run.stderr)
    assert run.returncode == 0, run.stdout+run.stderr
print('Both existing bibliographies regenerated with the new style.')
