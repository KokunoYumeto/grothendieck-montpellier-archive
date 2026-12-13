#!/usr/bin/env python3
"""Bounded integrity checks for the admission program; never applies to masters."""
import csv,importlib.util,io,json,hashlib,shutil,tempfile
from datetime import datetime,timezone
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
PROPOSAL=ROOT.parent/'tmp_work_cp06/status_revision/records'
spec=importlib.util.spec_from_file_location('admit',ROOT/'code/apply_ch02_master_admission.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
masters=[ROOT/'INVENTORY.tsv',ROOT/'CHECK_EVENTS.tsv',ROOT/'records/INVENTORY_AMENDMENTS.jsonl']
before={str(p.relative_to(ROOT)):h(p) for p in masters}
positive=m.build(ROOT,PROPOSAL)
tests=[{'test':'full read-only proposal validation','result':'pass','counts':positive['counts']}]
base=Path(tempfile.mkdtemp(prefix='ch02_admission_negative_',dir=ROOT.parent/'tmp_work_cp06'))
def copy_case(name):
 p=base/name;p.mkdir()
 for f in ['CH02_MASTER_ADMISSION_PROPOSAL_RECEIPT.json','CH02_ADMISSION_AMENDMENTS_PROPOSED.jsonl','CH02_ADMISSION_NEW_ROWS.tsv']:shutil.copy2(PROPOSAL/f,p/f)
 return p
def repin(p,name):
 f=p/'CH02_MASTER_ADMISSION_PROPOSAL_RECEIPT.json';r=json.loads(f.read_text());r['outputs_sha256']['records/'+name]=h(p/name);f.write_text(json.dumps(r))
def reject(name,p,expected):
 try:m.build(ROOT,p)
 except AssertionError as e:
  assert expected in str(e),(name,str(e));tests.append({'test':name,'result':'rejected as required','reason':str(e)})
 else:raise AssertionError(name+' was incorrectly accepted')
p=copy_case('protected_statement')
f=p/'CH02_ADMISSION_AMENDMENTS_PROPOSED.jsonl';a=[json.loads(s) for s in f.read_text().splitlines()];a[0]['set']['statement']='unauthorized replacement'
f.write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in a));repin(p,f.name)
reject('protected original statement mutation despite correctly repinned proposal hash',p,'protected/unexpected field mutation')
p=copy_case('new_id_collision');f=p/'CH02_ADMISSION_NEW_ROWS.tsv'
with f.open() as g:r=list(csv.DictReader(g,delimiter='\t'))
r[0]['row_id']='IDX-00001'
with f.open('w',newline='') as g:w=csv.DictWriter(g,fieldnames=list(r[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(r)
repin(p,f.name);reject('new row identifier collides with retained master row',p,'new row_id collision')
p=copy_case('changed_existing_row');f=p/'CH02_ADMISSION_AMENDMENTS_PROPOSED.jsonl';a=[json.loads(s) for s in f.read_text().splitlines()];a[0]['before_row_sha256']='0'*64
f.write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in a));repin(p,f.name)
reject('stale or changed original row',p,'amendment row changed')
after={str(p.relative_to(ROOT)):h(p) for p in masters};assert before==after
receipt={'at_utc':datetime.now(timezone.utc).isoformat(),'kind':'data-integrity controls, not mathematical proof checks',
 'tests':tests,'master_mutations':0,'master_sha256_before_and_after':before,
 'apply_program_sha256':h(ROOT/'code/apply_ch02_master_admission.py'),
 'proposal_receipt_sha256':h(PROPOSAL/'CH02_MASTER_ADMISSION_PROPOSAL_RECEIPT.json'),
 'negative_fixtures_outside_tome':str(base)}
(ROOT/'records/CH02_ADMISSION_APPLY_SAFETY_CHECKS.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(receipt,ensure_ascii=False,indent=2))
