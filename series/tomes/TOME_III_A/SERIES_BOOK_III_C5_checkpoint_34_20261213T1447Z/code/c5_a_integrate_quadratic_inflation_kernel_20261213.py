from pathlib import Path
from datetime import datetime, timezone
import csv, io, json, hashlib, shutil, collections, difflib

A=Path(__file__).resolve().parents[1]
D=A/'records/C5_root/quadratic_inflation_kernel_integration_20261213'
P=A/'records/C5_workers/quadratic_inflation_kernel_monograph_proposal_01'
Q=A/'records/C5_workers/quadratic_inflation_kernel_credit_distinct_20261213'
R=A/'records/C5_root/quadratic_inflation_kernel_20261213'
sha=lambda b:hashlib.sha256(b).hexdigest()
fixed={
 P/'01s_full_quadratic_inflation_kernel.PROPOSED_v2.tex':'d2776d10c43dc0191324ad539c632318c8fe33f4ab78c9175d7ee37187f36309',
 P/'V1_TO_V2_PROOF_IDEAS.patch':'06b8a33f58852b18a091390972accdd4b76be942de246b61eb3f8ed3da8826d5',
 Q/'PROVENANCE_DISTINCT_CHECKED_9COL.tsv':'33212bfce83bb4e701dfad6aecb38572b5f7c0baba94db0fcbd5f429dfdb0d05',
 Q/'CREDIT_REVIEW.json':'95c1819bb30fc009966c31cfdfbe961ebe5a7b20620e4eee401e8a1bc1a83feb',
 R/'ROOT_MATHEMATICAL_ACCEPTANCE_v2.json':'34af93ace8c44e969aa7eec3d18a864f52b518c9837748bdb38d9936cfd7ba51',
 R/'ROOT_CONVERSION_ACCEPTANCE.json':'1cd79cc1eee0c19c525ccb8fcca60757f09a4ed9bd9b15573e2be3d57ce06912',
 P/'FRAGMENT_MANIFEST.json':'db0433f0afaf02c672548383afaec51be35ef18031830c8423b1e4af94ef33dc',
}
for p,h in fixed.items():assert sha(p.read_bytes())==h,str(p)
fragment_manifest=json.loads((P/'FRAGMENT_MANIFEST.json').read_text())
for item in fragment_manifest['files']:
 p=P/item['path'];assert sha(p.read_bytes())==item['sha256'],str(p);fixed[p]=item['sha256']
for name,h in fragment_manifest['external_pins'].items():
 p=A/name;assert sha(p.read_bytes())==h,str(p);fixed[p]=h
assert not D.exists()
D.mkdir(parents=True);(D/'before').mkdir();(D/'staged').mkdir()
inputs=dict(fixed)
payload={};deltas=[]
def read(p):
 inputs[p]=sha(p.read_bytes())
 with p.open(newline='') as f:
  dr=csv.DictReader(f,delimiter='\t');fields=dr.fieldnames;rows=list(dr)
 assert all(None not in r and all(v is not None for v in r.values()) for r in rows)
 return fields,rows
def enc(fields,rows):
 out=io.StringIO(newline='');w=csv.DictWriter(out,fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows);return out.getvalue().encode()
f,inv=read(A/'INVENTORY.tsv');pf,native=read(P/'INVENTORY_NATIVE_PROPOSED_22COL.tsv')
assert f==pf and len(native)==1
before=json.loads((P/'INVENTORY_NATIVE_BEFORE.json').read_text());inputs[P/'INVENTORY_NATIVE_BEFORE.json']=sha((P/'INVENTORY_NATIVE_BEFORE.json').read_bytes())
pos=[i for i,r in enumerate(inv) if r['row_id']=='A-cbc674aa1f1af9dc23e2'];assert len(pos)==1
assert inv[pos[0]]==before
after=native[0]
assert before['status']=='' and after['status']=='proved'
for k in ['row_id','source','source_locator','source_id','id_namespace','kind','inherited_check_count','source_statement','source_classification_as_received']:assert before[k]==after[k],k
old_checks=json.loads(before['checks']);new_checks=json.loads(after['checks'])
for k in ['inherited_recorded_events','inherited_other_check_metadata']:assert old_checks[k]==new_checks[k]
assert old_checks['this_run']==[] and len(new_checks['this_run'])==2
for k in f:
 if before[k]!=after[k]:deltas.append({'file':'INVENTORY.tsv','row_id':before['row_id'],'field':k,'before':before[k],'after':after[k]})
inv[pos[0]]=after;payload['INVENTORY.tsv']=enc(f,inv)

append_specs=[
 ('CHECK_EVENTS.tsv',P/'CHECK_EVENTS_PROPOSED_8COL.tsv','check_id',2),
 ('PROVENANCE.tsv',Q/'PROVENANCE_DISTINCT_CHECKED_9COL.tsv',None,3),
 ('HUMAN_ACCESS_TIERS.tsv',P/'HUMAN_ACCESS_TIERS_FINAL_5COL.tsv','statement_id',1),
 ('LIBRARY_LINKS.tsv',P/'LIBRARY_LINKS_PROPOSED_6COL.tsv','eid',1),
]
counts={}
for name,part,key,n in append_specs:
 fields,rows=read(A/name);ff,extra=read(part);assert ff==fields and len(extra)==n
 if key:assert not {r[key] for r in rows}&{r[key] for r in extra},name
 if name=='CHECK_EVENTS.tsv':assert extra==new_checks['this_run']
 if name=='PROVENANCE.tsv':assert all(r['checked_by'] and r['checked_at'] for r in extra)
 payload[name]=enc(fields,rows+extra);counts[name]=len(rows)+n
lf,lit=read(A/'LITERATURE.tsv');byid={r['identifier']:r for r in lit};assert len(byid)==len(lit)
changes=json.loads((P/'LITERATURE_APPEND_DELTAS.json').read_text());inputs[P/'LITERATURE_APPEND_DELTAS.json']=sha((P/'LITERATURE_APPEND_DELTAS.json').read_bytes())
for change in changes:
 row=byid[change['identifier']]
 for k,text in change['append_to_fields'].items():
  assert k in ['where_used','how_used','verification','locator']
  old=row[k];row[k]=old+' | '+text
  deltas.append({'file':'LITERATURE.tsv','identifier':change['identifier'],'field':k,'before':old,'after':row[k]})
payload['LITERATURE.tsv']=enc(lf,lit)

body=(A/'TOME_BODY.tex').read_text();anchor='\\input{chapters/01r_reversed_cover_character.tex}\n';assert body.count(anchor)==1
payload['TOME_BODY.tex']=body.replace(anchor,anchor+'\\input{chapters/01s_full_quadratic_inflation_kernel.tex}\n').encode()
new_source='chapters/01s_full_quadratic_inflation_kernel.tex';assert not (A/new_source).exists();payload[new_source]=(P/'01s_full_quadratic_inflation_kernel.PROPOSED_v2.tex').read_bytes()
for name in ['REPORT.md','NEW_FINDINGS.md','TOME_PLAN.md','DECISIVE_STEPS.md']:
 p=P/(name+'.addition');inputs[p]=sha(p.read_bytes());extra=p.read_text()
 payload[name]=((A/name).read_text().rstrip()+'\n\n'+extra).encode()
ff,notation=read(P/'NOTATION_PROPOSED.tsv');assert ff==['notation','meaning']
extra='\n\n## Equality of the quadratic inflation kernels\n\n| Notation | Meaning |\n|---|---|\n'
extra+=''.join('| '+r['notation'].replace('|','\\vert ')+' | '+r['meaning'].replace('|','\\vert ')+' |\n' for r in notation)
payload['NOTATION.md']=((A/'NOTATION.md').read_text().rstrip()+extra).encode()
p=P/'00_new_findings.tex.addition';inputs[p]=sha(p.read_bytes())
extra=p.read_text()
payload['chapters/00_new_findings.tex']=((A/'chapters/00_new_findings.tex').read_text().rstrip()+'\n\n'+extra).encode()

manifest=[]
for name,data in payload.items():
 target=A/name;old=target.read_bytes() if target.exists() else None
 if old is not None:
  q=D/'before'/name;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(old)
 q=D/'staged'/name;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(data)
 manifest.append({'path':name,'before_sha256':sha(old) if old is not None else None,'after_sha256':sha(data),'bytes':len(data)})
 if name.endswith(('.tex','.md')):
  diff=''.join(difflib.unified_diff(old.decode().splitlines(True) if old else [],data.decode().splitlines(True),fromfile='before/'+name,tofile='after/'+name))
  (D/(name.replace('/','__')+'.diff')).write_text(diff)
(D/'FIELD_DELTAS.json').write_text(json.dumps(deltas,ensure_ascii=False,indent=2)+'\n')
for p,h in inputs.items():assert sha(p.read_bytes())==h,str(p)
for item in manifest:
 p=A/item['path'];assert (sha(p.read_bytes()) if p.exists() else None)==item['before_sha256'],item['path']
stamp=datetime.now(timezone.utc).isoformat()
for item in manifest:
 p=A/item['path'];p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(D/'staged'/item['path'],p)
for item in manifest:assert sha((A/item['path']).read_bytes())==item['after_sha256']
rec={'actual_integrated_at_utc':stamp,'actor':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root','status':'APPLIED with exact native before-image and all byte guards','target_native':'A-cbc674aa1f1af9dc23e2','native_status_before':'','native_status_after':'proved','catalogue_number':'152.98','protected_native_source_fields_and_inherited_checks_unchanged':True,'files':manifest,'inputs':[{'path':str(p.relative_to(A)),'sha256':h} for p,h in inputs.items()],'counts':{'inventory':len(inv),'statuses':dict(collections.Counter(r['status'] for r in inv)),**counts,'literature':len(lit),'body_inputs':payload['TOME_BODY.tex'].decode().count('\\input{')},'two_complete_proofs':True,'new_independent_reproof_events':0,'extra_root_conversion_CHECK':0,'small_editorial_amendments':['Three notation fragment rows rendered as a Markdown table, preserving LaTeX math.'],'whole_chapter_admitted':False,'pdf_promotion':False}
(D/'INTEGRATION.json').write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'receipt':str(D/'INTEGRATION.json'),'sha256':sha((D/'INTEGRATION.json').read_bytes()),'actual':stamp,'counts':rec['counts'],'files':len(manifest)},ensure_ascii=False,indent=2))
