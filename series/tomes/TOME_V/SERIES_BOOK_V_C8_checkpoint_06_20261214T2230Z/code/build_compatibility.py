"""Check the public edition with pdfLaTeX without replacing delivered Lua PDFs.

Usage: python code/build_compatibility.py [--settle-from-first]
A separate build directory contains the diagnostic PDF and complete logs.
"""
from pathlib import Path
import datetime, json, os, re, subprocess, sys
root = Path(__file__).resolve().parents[1]
build = root / 'records/build_pdftex'
build.mkdir(parents=True, exist_ok=True)
cache = root.parents[1] / 'texmf-var'
env = os.environ.copy()
env.update(TEXMF='{' + str(cache) + ',/usr/share/texlive/texmf-dist,/usr/share/texmf}',
           TEXFORMATS=str(cache / 'web2c/pdftex') + '//:',
           TEXINPUTS=str(root) + '//:', BIBINPUTS=str(root) + '//:',
           BSTINPUTS=str(root) + '//:')
def run(command, name, cwd=root):
    with (build/name).open('w') as stream:
        result = subprocess.run(command, cwd=cwd, env=env,
                                stdout=stream, stderr=subprocess.STDOUT)
    if result.returncode:
        print((build/name).read_text(errors='replace')[-6000:])
        raise SystemExit(result.returncode)
fmt = cache / 'web2c/pdftex/pdflatex.fmt'
if not fmt.is_file():
    fmt.parent.mkdir(parents=True, exist_ok=True)
    run(['pdftex', '--ini', '--etex', '--interaction=nonstopmode',
         '--halt-on-error', '--jobname=pdflatex', '--progname=pdflatex',
         'pdflatex.ini'], 'format.stdout', fmt.parent)
fontmap = cache / 'fonts/map/pdftex/local/pdftex.map'
if not fontmap.is_file():
    maps = [Path('/usr/share/texmf/fonts/map/dvips/lm/lm.map')]
    maps += sorted(Path('/usr/share/texlive/texmf-dist/fonts/map/dvips/amsfonts').glob('*.map'))
    maps += [Path('/usr/share/texlive/texmf-dist/fonts/map/dvips/rsfs/rsfs.map')]
    fontmap.parent.mkdir(parents=True, exist_ok=True)
    fontmap.write_text('\n'.join(p.read_text() for p in maps))
latex = ['pdflatex', '-no-shell-escape', '-interaction=nonstopmode',
         '-halt-on-error', '-output-directory=records/build_pdftex', 'TOME.tex']
if '--settle-from-first' not in sys.argv:
    run(latex, 'TOME_pass_1.stdout')
run(['bibtex', 'records/build_pdftex/TOME'], 'TOME_pass_2.stdout')
run(latex, 'TOME_pass_3.stdout')
run(latex, 'TOME_pass_4.stdout')
log = (build/'TOME.log').read_text(errors='replace')
rerun = r'Rerun to get|Label\(s\) may have changed|Package rerunfilecheck Warning|Please \(re\)run'
for _ in range(3):
    if not re.search(rerun, log): break
    run(latex, 'TOME_rerun.stdout')
    log = (build/'TOME.log').read_text(errors='replace')
result = {'completed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
          'engine':'pdfLaTeX', 'delivered_pdf':False,
          'missing_characters':log.count('Missing character'),
          'undefined':bool(re.search(r'There were undefined references|Citation .+ undefined|Reference .+ undefined',log)),
          'multiply_defined':'multiply defined' in log,
          'rerun_required':bool(re.search(rerun,log)),
          'overfull_above_2pt':[{'kind':k,'pt':float(v)} for k,v in re.findall(r'Overfull \\(hbox|vbox) \(([\d.]+)pt',log) if float(v)>2]}
(build/'COMPATIBILITY_RESULT.json').write_text(json.dumps(result, indent=2)+'\n')
print(json.dumps(result), flush=True)
raise SystemExit(1 if any(result[k] for k in ('missing_characters','undefined','multiply_defined','rerun_required','overfull_above_2pt')) else 0)
