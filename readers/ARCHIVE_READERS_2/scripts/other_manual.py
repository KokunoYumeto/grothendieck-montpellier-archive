from pathlib import Path
import json,re
O=Path('/workspace/scratch/11746215f628/final_work')
P={x['id']:x for x in json.loads((O/'reports/other_pending.json').read_text())}
FILE=O/'scripts/other_overrides.json'; D=json.loads(FILE.read_text()) if FILE.exists() else {}
def f(k,s):
 D[k]=s; save()
def p(k,*pairs):
 s=P[k]['old_en']
 for a,b in pairs:
  assert a in s,(k,a)
  s=s.replace(a,b)
 D[k]=s; save()

def n(k,*pairs):
 s=P[k]['new_fr']
 for a,b in pairs:
  assert a in s,(k,a)
  s=s.replace(a,b)
 D[k]=s; save()

def save():FILE.write_text(json.dumps(D,ensure_ascii=False,indent=2))
