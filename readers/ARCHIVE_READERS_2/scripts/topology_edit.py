import json
from pathlib import Path
D=Path('/workspace/scratch/11746215f628/final_work/reports')
def addterms(s):
 p=D/'topology_custom.json';d=json.loads(p.read_text()) if p.exists() else {}
 for l in s.strip('\n').splitlines():
  if not l or l.startswith('#'):continue
  a,b=l.split('\t',1);d[a]=b
 p.write_text(json.dumps(d,ensure_ascii=False,indent=1))
def addlines(s):
 p=D/'topology_overrides.json';d=json.loads(p.read_text()) if p.exists() else {}
 for l in s.strip('\n').splitlines():
  if not l or l.startswith('#'):continue
  a,b=l.split('\t',1);d[a]=b
 p.write_text(json.dumps(d,ensure_ascii=False,indent=1))
def addpatches(d):
 p=D/'topology_patches.json';old=json.loads(p.read_text()) if p.exists() else {}
 old.update(d);p.write_text(json.dumps(old,ensure_ascii=False,indent=1))
