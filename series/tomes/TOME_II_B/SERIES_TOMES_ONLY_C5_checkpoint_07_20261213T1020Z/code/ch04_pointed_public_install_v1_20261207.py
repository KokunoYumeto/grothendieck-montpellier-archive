"""Install the exact reviewed pointed-fibration text and four small public-source additions."""
from pathlib import Path
import datetime,hashlib,json,os,shutil,stat
R=Path(__file__).resolve().parents[1]
S=R.parent/'offline_exact_20261207/pointed_fibration_integration_patch_20261207T011832Z'
D=R/'records/CH04_POINTED_FIBRATION_PUBLIC_INSTALL_V1_20261207'
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def hashbytes(b):return {'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def ident(p):return {**hashbytes(p.read_bytes()),'mode':stat.S_IMODE(p.stat().st_mode)}
started=now()
assert not D.exists()
assert ident(S/'FREEZE_CENSUS.json')['sha256']=='9ff5fd7fde38dd8164df2719c9b4774c557f30edb96492c0158e27a48f001b25'
baseline=json.loads((S/'SEVEN_SOURCE_BASELINE.json').read_bytes())
result=json.loads((S/'EXPECTED_SOURCE_RESULTS.json').read_bytes())
ops=json.loads((S/'EXACT_PATCH_OPERATIONS.json').read_bytes())['operations']
newpath=baseline['new_target']['path'];assert not (R/newpath).exists()
old={}
for row in baseline['files']:
 p=R/row['path'];b=p.read_bytes();assert hashbytes(b)=={k:row[k] for k in ('bytes','sha256')}
 old[row['path']]=b
assert set(result['changed_or_added_paths'])=={x['path'] for x in ops}
prepared=dict(old)
for op in ops:
 name=op['path'];kind=op['operation']
 if kind=='insert after exact unique bytes':
  anchor=op['anchor'].encode();addition=op['addition'].encode()
  assert prepared[name].count(anchor)==1;prepared[name]=prepared[name].replace(anchor,anchor+addition)
 elif kind=='append':prepared[name]+=op['addition'].encode()
 elif kind=='create absent file':
  assert name==newpath and name not in prepared
  source=R/'records/CH04_POINTED_FIBRATION_PUBLIC_CANDIDATE_V1_20261207/04_surface_pointed_fibrations.tex'
  b=source.read_bytes();assert hashbytes(b)=={k:op[k] for k in ('bytes','sha256')};prepared[name]=b
 else:raise AssertionError(kind)
for row in result['expected_files']:
 assert hashbytes(prepared[row['path']])=={k:row[k] for k in ('bytes','sha256')}
masters=['INVENTORY.tsv','CHECK_EVENTS.tsv','LITERATURE.tsv','LIBRARY_LINKS.tsv',
 'records/INVENTORY_AMENDMENTS.jsonl','records/INVENTORY_NEW_FINDINGS_CANDIDATES.tsv','NEW_FINDINGS.md',
 'TOME.pdf','TOME.aux','TOME_WITH_HIS_TEXT.pdf','TOME_WITH_HIS_TEXT.aux']
protected={n:ident(R/n) for n in masters}
D.mkdir();shutil.copytree(S,D/'reviewed_patch_packet')
for p in S.rglob('*'):
 if p.is_file():assert ident(p)==ident(D/'reviewed_patch_packet'/p.relative_to(S))
before=[];applied=[]
for name in result['changed_or_added_paths']:
 p=R/name
 if p.exists():
  q=D/'before'/name;q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
  before.append({'path':name,**ident(p),'preserved_path':q.relative_to(R).as_posix()})
 temp=p.with_name(p.name+'.pointed_install_tmp');assert not temp.exists()
 with temp.open('xb') as f:f.write(prepared[name]);f.flush();os.fsync(f.fileno())
 temp.chmod(stat.S_IMODE(p.stat().st_mode) if p.exists() else 0o644)
 os.replace(temp,p)
 assert hashbytes(p.read_bytes())==hashbytes(prepared[name]);applied.append({'path':name,**ident(p)})
for row in result['expected_files']:
 assert hashbytes((R/row['path']).read_bytes())=={k:row[k] for k in ('bytes','sha256')}
assert protected=={n:ident(R/n) for n in masters}
receipt={'actual_started_utc':started,'actual_completed_utc':now(),
 'root_review':'Complete accepted public TeX previously read; complete six-operation proposal, source guards and expected results read before this application. The original source candidate is unchanged.',
 'before_images':before,'installed_files':applied,'all_final_source_guards':result['expected_files'],
 'unchanged_protected_master_and_pdf_identities':protected,
 'mathematical_acceptance':'records/CH04_POINTED_FIBRATION_PUBLIC_CANDIDATE_V1_20261207/ROOT_RETENTION_AND_PUBLIC_TEXT_REVIEW.json',
 'build_run':False,'master_application':False,'chapter4_admitted':False,
 'scope':'Public source installation only; separate complete dual build, visual review and exact-statement metadata application remain required.'}
p=D/'INSTALLATION_RECEIPT.json'
with p.open('x') as f:json.dump(receipt,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
print(json.dumps({'actual_completed_utc':receipt['actual_completed_utc'],'installed_files':applied,'receipt':ident(p)},indent=2))
