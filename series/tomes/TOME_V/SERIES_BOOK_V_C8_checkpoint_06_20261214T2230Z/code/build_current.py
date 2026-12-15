"""Build both current editions; keep one current build and measure every PDF line.

Usage: python code/build_current.py /path/to/original/TOME_V [--settle-only]
Use --settle-only to resolve an existing rerun warning without repeating BibTeX.
Use --refresh-only for a prose-only change with unchanged bibliography:
one initial LaTeX pass per edition, followed by any required settling passes.
No historical source copies or review images are created by this program.
"""
from pathlib import Path
import collections
import datetime
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys

import fitz

root = Path(__file__).resolve().parents[1]
source = Path(sys.argv[1]).resolve()
settle_only = '--settle-only' in sys.argv[2:]
refresh_only = '--refresh-only' in sys.argv[2:]
resume_from_his = '--resume-from-his' in sys.argv[2:]
build = root / 'records' / 'build'
build.mkdir(parents=True, exist_ok=True)
env = os.environ.copy()
env['TEXINPUTS'] = str(root / 'tools') + '//:'
env['BIBINPUTS'] = str(root) + '//:'
env['BSTINPUTS'] = str(root) + '//:'
cache = root.parents[1] / 'texmf-var'
overlay = root.parents[1] / 'reference_inputs/texlive_runtime/luatex-overlay/usr/share/texlive/texmf-dist'
env['TEXMF'] = '{' + str(cache) + ',' + str(overlay) + ',/usr/share/texlive/texmf-dist,/usr/share/texmf}'
env['TEXMFVAR'] = str(cache)
cache_path = build / 'cache'
cache_path.mkdir(parents=True, exist_ok=True)
env['TEXMFCACHE'] = str(cache_path.relative_to(root))
fmt = cache / 'web2c' / 'luahbtex' / 'lualatex.fmt'
if not fmt.is_file():
    fmt.parent.mkdir(parents=True, exist_ok=True)
    with (build / 'format.stdout').open('w') as stream:
        subprocess.run(['luahbtex', '--ini', '--interaction=nonstopmode',
                        '--halt-on-error', '--jobname=lualatex', '--progname=lualatex',
                        'lualatex.ini'], cwd=fmt.parent, env=env, stdout=stream,
                       stderr=subprocess.STDOUT, check=True)
env['TEXFORMATS'] = str(fmt.parent) + '//:'
now = datetime.datetime.now(datetime.timezone.utc).isoformat()
capacity = shutil.disk_usage(root)
mem = {line.split(':')[0]: line.split(':')[1].strip()
       for line in Path('/proc/meminfo').read_text().splitlines()
       if line.startswith(('MemTotal:', 'MemAvailable:'))}
assert capacity.free > 1_000_000_000, 'Insufficient build capacity'

def run(command, name):
    with (build / name).open('w') as stream:
        result = subprocess.run(command, cwd=root, env=env, stdout=stream,
                                stderr=subprocess.STDOUT)
    if result.returncode:
        print((build / name).read_text(errors='replace')[-6000:])
        raise SystemExit(result.returncode)

if not settle_only:
    run([sys.executable, str(source / 'tools/fill_his.py'),
         'HIS_PASSAGES.tsv', str(source)], 'fill_his.stdout')
results = {'started_utc': now, 'capacity': {'free_bytes': capacity.free, **mem},
           'settle_only': settle_only, 'refresh_only': refresh_only,
           'resume_from_his': resume_from_his, 'editions': {}}

def needs_rerun(log):
    return bool(re.search(r'Rerun to get|Label\(s\) may have changed|'
                          r'Package rerunfilecheck Warning|Please \(re\)run', log))

for stem in ('TOME', 'TOME_WITH_HIS_TEXT'):
    latex = ['lualatex', '-no-shell-escape', '-interaction=nonstopmode',
             '-halt-on-error', '-output-directory=records/build', stem + '.tex']
    if not settle_only and not (resume_from_his and stem == 'TOME'):
        commands = ((latex,) if refresh_only else
                    (latex, ['bibtex', 'records/build/' + stem], latex, latex))
        for old_stdout in build.glob(f'{stem}_pass_*.stdout'):
            old_stdout.unlink()
        old_rerun = build / f'{stem}_rerun.stdout'
        if old_rerun.exists():
            old_rerun.unlink()
        for index, command in enumerate(commands, 1):
            run(command, f'{stem}_pass_{index}.stdout')
    log = (build / (stem + '.log')).read_text(errors='replace')
    extra_passes = 0
    while needs_rerun(log) and extra_passes < 3:
        run(latex, f'{stem}_rerun.stdout')
        extra_passes += 1
        log = (build / (stem + '.log')).read_text(errors='replace')
    over = [(kind, float(value)) for kind, value in
            re.findall(r'Overfull \\(hbox|vbox) \(([\d.]+)pt', log)]
    pdf = build / (stem + '.pdf')
    with fitz.open(pdf) as doc:
        lines = [(page.number + 1, line['bbox'], ''.join(s['text'] for s in line['spans']))
                 for page in doc for block in page.get_text('dict')['blocks']
                 if block.get('type') == 0 for line in block['lines']]
        ends = collections.Counter(round(box[2] * 4) / 4
                                   for _, box, text in lines
                                   if len(text.strip()) > 5 and box[2] > 350)
        edge = ends.most_common(1)[0][0]
        flags = [{'page': p, 'right': box[2], 'excess': box[2] - edge,
                  'text': text} for p, box, text in lines if box[2] > edge + 4]
        result = {'pages': len(doc), 'sha256': hashlib.sha256(pdf.read_bytes()).hexdigest(),
                  'bytes': pdf.stat().st_size, 'overfull_above_2pt':
                  [{'kind': kind, 'pt': value} for kind, value in over if value > 2],
                  'all_overfull_notices': len(over),
                  'missing_characters': log.count('Missing character'),
                  'undefined': bool(re.search(r'There were undefined references|Citation .+ undefined|Reference .+ undefined', log)),
                  'multiply_defined': 'multiply defined' in log,
                  'rerun_required': needs_rerun(log),
                  'extra_latex_passes': extra_passes,
                  'text_block_right_pt': edge, 'line_overflow_count': len(flags),
                  'line_overflows': flags}
    for suffix in ('.pdf', '.log', '.aux', '.bbl', '.blg', '.toc'):
        item = build / (stem + suffix)
        if item.exists():
            shutil.copyfile(item, root / item.name)
    results['editions'][stem] = result
    results['last_completed_edition_utc'] = datetime.datetime.now(datetime.timezone.utc).isoformat()
    (build / 'BUILD_RESULT.json').write_text(json.dumps(results, ensure_ascii=False, indent=2) + '\n')
    print(stem, json.dumps({k: v for k, v in result.items() if k != 'line_overflows'}), flush=True)
results['completed_utc'] = datetime.datetime.now(datetime.timezone.utc).isoformat()
(build / 'BUILD_RESULT.json').write_text(json.dumps(results, ensure_ascii=False, indent=2) + '\n')
bad = any(r['overfull_above_2pt'] or r['missing_characters'] or r['undefined']
          or r['multiply_defined'] or r['rerun_required'] or r['line_overflow_count']
          for r in results['editions'].values())
raise SystemExit(1 if bad else 0)
