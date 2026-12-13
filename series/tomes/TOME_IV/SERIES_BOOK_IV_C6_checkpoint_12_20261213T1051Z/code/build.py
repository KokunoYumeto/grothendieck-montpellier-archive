"""Build both editions with the supplied removable-passage tooling.

Run from any directory. The source package remains a separate input tree.
No copy of the input styles or tools is made in this deliverable.
"""
from pathlib import Path
import hashlib
import csv
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

ROOT=Path(__file__).resolve().parents[1]
SOURCE=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else ROOT.parent/'source_tome'
env=dict(os.environ)
local_environment=ROOT.parent/'work_analysis'/'tex_runtime'/'tex_environment.json'
if local_environment.exists():
    env.update(json.loads(local_environment.read_text()))
archive_links=ROOT.parent/'source_telegrams'/'004'/'archive_style'
if not (archive_links/'archive_links.lua').is_file():
    raise SystemExit('Supply the unchanged archive_links.lua from telegram 004 before building.')
env['TEXINPUTS']=str(archive_links)+os.pathsep+str(SOURCE/'tools')+os.pathsep+str(ROOT/'code')+os.pathsep+env.get('TEXINPUTS','')
record=ROOT/'records'/'build'
record.mkdir(parents=True,exist_ok=True)
# Every subsequent complete build records resources before the heavy stages.
from datetime import datetime, timezone
resource = {'at_utc': datetime.now(timezone.utc).isoformat(),
            'step': 'before complete two-edition build',
            'disk': dict(zip(['total', 'used', 'free'], shutil.disk_usage(ROOT))),
            'meminfo': Path('/proc/meminfo').read_text(),
            'cgroup_memory_max': {str(p): p.read_text().strip() for p in Path('/sys/fs/cgroup').rglob('memory.max')}}
with (ROOT/'records/c2/RESOURCE_MEASUREMENTS.jsonl').open('a') as stream:
    stream.write(json.dumps(resource)+'\n')
# Only the explicitly selected page pairs enter this disposable overlay.
# The original source trees and the original fill_his.py remain unchanged.
with (ROOT/'HIS_PASSAGES.tsv').open(newline='') as stream:
    passage_rows=list(csv.DictReader(stream,delimiter='\t'))
page_pairs=sorted({(row['cote'],row['page_file']) for row in passage_rows})
overlay_sources=[]
with tempfile.TemporaryDirectory(prefix='tome_his_overlay_') as temporary:
    overlay=Path(temporary)
    for cote,page_file in page_pairs:
        assert Path(cote).name==cote and Path(page_file).name==page_file
        for kind in ('his_french','his_english'):
            relative=Path(kind)/cote/page_file
            original=SOURCE/relative
            supplemental=ROOT/'reader_sources'/relative
            telegram_french=ROOT.parent/'source_telegrams'/'004'/'cote67'/page_file
            if original.is_file():
                selected=original
            elif kind=='his_french' and cote=='67' and telegram_french.is_file():
                selected=telegram_french
            else:
                selected=supplemental
            if not selected.is_file():
                raise SystemExit('No original or supplementary reader page: '+str(relative))
            target=overlay/relative
            target.parent.mkdir(parents=True,exist_ok=True)
            target.symlink_to(selected.resolve())
            overlay_sources.append({'page':str(relative),'selected_source':str(selected),
                                    'resolved_source':str(selected.resolve()),
                                    'sha256':hashlib.sha256(selected.read_bytes()).hexdigest(),
                                    'supplementary':not original.is_file()})
    subprocess.run([sys.executable,str(SOURCE/'tools'/'fill_his.py'),
                    'HIS_PASSAGES.tsv',str(overlay)],cwd=ROOT,check=True)
(record/'HIS_INPUT_OVERLAY.json').write_text(json.dumps({
    'sources':overlay_sources,'original_fill_his_sha256':hashlib.sha256((SOURCE/'tools'/'fill_his.py').read_bytes()).hexdigest(),
    'original_tool_unchanged':True,'temporary_overlay_removed_after_fill':True},indent=2)+'\n')
summary={}
for stem in ('TOME','TOME_WITH_HIS_TEXT'):
    stages=[['lualatex','-interaction=nonstopmode','-halt-on-error',stem+'.tex'],['bibtex',stem],['lualatex','-interaction=nonstopmode','-halt-on-error',stem+'.tex'],['lualatex','-interaction=nonstopmode','-halt-on-error',stem+'.tex']]
    for i,command in enumerate(stages,1):
        run=subprocess.run(command,cwd=ROOT,env=env,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        (record/(stem+f'_stage_{i}.txt')).write_text(run.stdout)
        if run.returncode:
            print(run.stdout[-8000:])
            raise SystemExit(run.returncode)
    log=(ROOT/(stem+'.log')).read_text(errors='replace')
    problems=[x for x in log.splitlines() if 'Missing character:' in x or 'undefined' in x.lower() or 'multiply defined' in x.lower()]
    overfull=[float(x) for x in re.findall(r'Overfull \\[hv]box \((\d+(?:\.\d+)?)pt',log)]
    summary[stem]={'pdf_sha256':hashlib.sha256((ROOT/(stem+'.pdf')).read_bytes()).hexdigest(),'log_sha256':hashlib.sha256((ROOT/(stem+'.log')).read_bytes()).hexdigest(),'log_problems':problems,'overfull_all_pt':overfull,'overfull_above_2pt':[x for x in overfull if x>2]}
    shutil.copyfile(ROOT/(stem+'.log'),record/(stem+'.log'))
    shutil.copyfile(ROOT/(stem+'.pdf'),record/(stem+'.pdf'))
    assert hashlib.sha256((record/(stem+'.pdf')).read_bytes()).hexdigest()==summary[stem]['pdf_sha256']
(record/'BUILD_CHECK.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary,indent=2))
