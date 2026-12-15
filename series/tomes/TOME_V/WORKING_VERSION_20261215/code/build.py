"""Compile both editions with LuaLaTeX and record actual diagnostics.

Usage: python code/build.py SOURCE_PACKAGE
The source package supplies its original fill_his.py; it is not copied.
"""
import argparse
import json
import os
import pathlib
import re
import shutil
import subprocess

parser = argparse.ArgumentParser()
parser.add_argument('source_package', type=pathlib.Path)
args = parser.parse_args()
root = pathlib.Path(__file__).resolve().parents[1]
cache = root.parents[1] / 'texmf-var'
env = os.environ.copy()
env['TEXINPUTS'] = str(root / 'tools') + '//:'
env['TEXMF'] = '{' + str(cache) + ',/usr/share/texlive/texmf-dist,/usr/share/texmf}'
env['TEXMFVAR'] = str(cache)
env['TEXMFCACHE'] = str(cache.parent / 'texmf-cache')
fmt = cache / 'web2c/luahbtex/lualatex.fmt'
if not fmt.is_file():
    fmt.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(['luahbtex', '--ini', '--interaction=nonstopmode',
                    '--halt-on-error', '--jobname=lualatex', '--progname=lualatex',
                    'lualatex.ini'], cwd=fmt.parent, env=env, check=True)
env['TEXFORMATS'] = str(fmt.parent) + '//:'
logs = root / 'records/build'
logs.mkdir(parents=True, exist_ok=True)
with (logs / 'fill_his.stdout').open('w') as stream:
    subprocess.run(['python', str(args.source_package / 'tools/fill_his.py'),
                    'HIS_PASSAGES.tsv', str(args.source_package)],
                   cwd=root, env=env, stdout=stream, stderr=subprocess.STDOUT, check=True)
report = {}
for stem in ['TOME', 'TOME_WITH_HIS_TEXT']:
    commands = [['lualatex', '-interaction=nonstopmode', '-halt-on-error', stem+'.tex'],
                ['bibtex', stem],
                ['lualatex', '-interaction=nonstopmode', '-halt-on-error', stem+'.tex'],
                ['lualatex', '-interaction=nonstopmode', '-halt-on-error', stem+'.tex']]
    runs = []
    for i, command in enumerate(commands, 1):
        logpath = logs / (stem + '_pass_' + str(i) + '.stdout')
        with logpath.open('w') as stream:
            run = subprocess.run(command, cwd=root, env=env, stdout=stream,
                                 stderr=subprocess.STDOUT)
        runs.append({'command':command,'exit_code':run.returncode,'log':str(logpath.relative_to(root))})
        if run.returncode:
            print(logpath.read_text(errors='replace')[-6000:])
            report[stem] = {'runs':runs,'build_succeeded':False}
            break
    else:
        text = (root / (stem+'.log')).read_text(errors='replace')
        over = [float(s) for s in re.findall(r'Overfull \\hbox \(([\d.]+)pt too wide',text)]
        vover = [float(s) for s in re.findall(r'Overfull \\vbox \(([\d.]+)pt too high',text)]
        report[stem] = {'runs':runs,'build_succeeded':True,
                        'overfull_hboxes_over_2pt':[x for x in over if x>2],
                        'overfull_vboxes_over_2pt':[x for x in vover if x>2],
                        'missing_characters':text.count('Missing character'),
                        'undefined_references':bool(re.search(r'There were undefined references|Citation .+ undefined',text))}
        for suffix in ['.pdf', '.log', '.aux', '.bbl', '.blg', '.toc']:
            built = root / (stem + suffix)
            if built.exists():
                shutil.copy2(built, logs / built.name)
(logs/'BUILD_RESULT.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
raise SystemExit(0 if all(r.get('build_succeeded') for r in report.values()) and len(report)==2 else 1)
