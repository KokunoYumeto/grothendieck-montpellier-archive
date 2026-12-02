"""List only final AR148/AR142 editions with current successful two-pass receipts."""
from pathlib import Path
import datetime,hashlib,json
OUT=Path('/workspace/scratch/11746215f628/final_work');R=OUT/'reports'
EDITIONS=[f'AR{k}_{suffix}' for k in ['148','142'] for suffix in ['FR_lecture','FR_complet','EN_reading','EN_full']]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def ready():
 plan=json.loads((R/'FINAL_BUILD_PLAN.json').read_text());threshold=datetime.datetime.fromisoformat(plan['started_utc']);answer={}
 for edition in EDITIONS:
  why='no final successful two-pass receipt';valid=None
  for path in sorted((R/'compile_receipts').glob(edition+'_*.json'),reverse=True):
   r=json.loads(path.read_text())
   if datetime.datetime.fromisoformat(r['started_utc'])<threshold or r['passes']!=2 or r['exit_code']!=0:continue
   mismatches=[name for name,digest in r['input_sha256'].items() if not (OUT/name).exists() or sha(OUT/name)!=digest]
   if mismatches:why='current input hash mismatch: '+', '.join(mismatches);continue
   p=OUT/(edition+'.pdf')
   if not p.exists() or sha(p)!=r['pdf_sha256']:why='current PDF hash mismatch';continue
   valid={'edition':edition,'receipt':str(path.relative_to(OUT)),**r};break
  answer[edition]={'ready':valid is not None,'receipt':valid,'reason':None if valid else why}
 return plan,answer
if __name__=='__main__':
 plan,answer=ready()
 for ed,r in answer.items():
  print(ed, 'READY '+r['receipt']['finished_utc'] if r['ready'] else 'WAIT '+r['reason'])
 (R/'VISUAL_GATE_topology.json').write_text(json.dumps({'build_plan_started_utc':plan['started_utc'],'editions':answer},ensure_ascii=False,indent=2))
