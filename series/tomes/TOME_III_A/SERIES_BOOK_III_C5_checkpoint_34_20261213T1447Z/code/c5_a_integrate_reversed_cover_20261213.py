from pathlib import Path
from datetime import datetime, timezone
import csv, io, json, hashlib, shutil, collections, difflib

A=Path(__file__).resolve().parents[1]
D=A/'records/C5_root/reversed_cover_integration_20261213'
P=A/'records/C5_workers/reversed_cover_monograph_proposal_01'
Q=A/'records/C5_workers/reversed_cover_credit_distinct_20261213'
R=A/'records/C5_root/reversed_cover_character_20261213'
sha=lambda b:hashlib.sha256(b).hexdigest()
fixed={
 P/'01r_reversed_cover_character.PROPOSED_v2.tex':'8f50bd76e03eedd4f78d0ff724c59bf109b04cdde80d1ed882224ea9bf8fd86a',
 P/'V1_TO_V2_LABELS.patch':'a7f2d1a70de65c192679cabbb831bb63bd911ddeba48f378271b1de5a4340e2c',
 Q/'PROVENANCE_DISTINCT_CHECKED_9COL_v2.tsv':'2f1c033affcc98c840d06d020efb8be2c6b12a2d9310e1b58074978aae8273da',
 Q/'BODY_BINDING_V2_AMENDMENT.json':'261380d6747542f4e8c36bfc233500ca82e899d0ccd539a54eb8035629cd9a0e',
 Q/'CREDIT_REVIEW.json':'118754849ee5fb3b24e4bcc4903165b111defc29de99cd0ac6c08405ea392eef',
 R/'ROOT_MATHEMATICAL_ACCEPTANCE.json':'f86db4c7d0b2dcb0a2f48b931d8b8d7aa23ca33b17676873c70c05ceeeb1c2fd',
 R/'ROOT_CONVERSION_ACCEPTANCE.json':'c550335792d6f55e6e4af23dd3007058298b376abf7dda4ca10ec005aa352368',
 P/'FRAGMENT_MANIFEST_v2.json':'996d0bfd6e9d5c24c39b4b809d39b3d9c5632e02983401f7f852d15bfccb6377',
}
for p,h in fixed.items():assert sha(p.read_bytes())==h,str(p)
fragment_manifest=json.loads((P/'FRAGMENT_MANIFEST_v2.json').read_text())
for item in fragment_manifest['active_files'].values():
 p=P/item['path'];assert sha(p.read_bytes())==item['sha256'],str(p);fixed[p]=item['sha256']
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
f,inv=read(A/'INVENTORY.tsv');pf,native=read(P/'INVENTORY_NATIVE_PROPOSED_22COL_v2.tsv')
assert f==pf and len(native)==1
before=json.loads((P/'INVENTORY_NATIVE_BEFORE.json').read_text());inputs[P/'INVENTORY_NATIVE_BEFORE.json']=sha((P/'INVENTORY_NATIVE_BEFORE.json').read_bytes())
pos=[i for i,r in enumerate(inv) if r['row_id']=='A-87cf347ec9092b5df7f3'];assert len(pos)==1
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
 ('CHECK_EVENTS.tsv',P/'CHECK_EVENTS_PROPOSED_8COL_v2.tsv','check_id',2),
 ('PROVENANCE.tsv',Q/'PROVENANCE_DISTINCT_CHECKED_9COL_v2.tsv',None,2),
 ('HUMAN_ACCESS_TIERS.tsv',P/'HUMAN_ACCESS_TIERS_PROPOSED_5COL_v2.tsv','statement_id',1),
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
changes=json.loads((P/'LITERATURE_APPEND_DELTAS_v2.json').read_text());inputs[P/'LITERATURE_APPEND_DELTAS_v2.json']=sha((P/'LITERATURE_APPEND_DELTAS_v2.json').read_bytes())
for change in changes:
 row=byid[change['identifier']]
 for k,text in change['append_to_fields'].items():
  assert k in ['where_used','how_used','verification','locator']
  old=row[k];row[k]=old+' | '+text
  deltas.append({'file':'LITERATURE.tsv','identifier':change['identifier'],'field':k,'before':old,'after':row[k]})
payload['LITERATURE.tsv']=enc(lf,lit)

body=(A/'TOME_BODY.tex').read_text();anchor='\\input{chapters/01q_native_all_degree_dyadic.tex}\n';assert body.count(anchor)==1
payload['TOME_BODY.tex']=body.replace(anchor,anchor+'\\input{chapters/01r_reversed_cover_character.tex}\n').encode()
new_source='chapters/01r_reversed_cover_character.tex';assert not (A/new_source).exists();payload[new_source]=(P/'01r_reversed_cover_character.PROPOSED_v2.tex').read_bytes()
for name in ['REPORT.md','NEW_FINDINGS.md','TOME_PLAN.md','DECISIVE_STEPS.md']:
 p=P/(name+'.addition');inputs[p]=sha(p.read_bytes());extra=p.read_text().replace('Proposition101.27','Proposition 101.27').replace('after01q','after 01q').replace('native101.27','native 101.27')
 payload[name]=((A/name).read_text().rstrip()+'\n\n'+extra).encode()
ff,notation=read(P/'NOTATION_PROPOSED.tsv');assert ff==['notation','meaning']
extra='\n\n## Reversed-cover characters\n\n| Notation | Meaning |\n|---|---|\n'
extra+=''.join('| '+r['notation'].replace('|','\\vert ')+' | '+r['meaning'].replace('|','\\vert ')+' |\n' for r in notation)
payload['NOTATION.md']=((A/'NOTATION.md').read_text().rstrip()+extra).encode()
p=P/'00_new_findings.tex.addition';inputs[p]=sha(p.read_bytes())
extra=p.read_text()+r'''The complete proofs are on
pp.~\pageref{prop:aq-reversed-cover-character:proof-arithmetic}
and~\pageref{prop:aq-reversed-cover-character:proof-pushout}.
'''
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
rec={'actual_integrated_at_utc':stamp,'actor':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root','status':'APPLIED with exact native before-image and all byte guards','target_native':'A-87cf347ec9092b5df7f3','native_status_before':'','native_status_after':'proved','catalogue_number':'101.27','protected_native_source_fields_and_inherited_checks_unchanged':True,'files':manifest,'inputs':[{'path':str(p.relative_to(A)),'sha256':h} for p,h in inputs.items()],'counts':{'inventory':len(inv),'statuses':dict(collections.Counter(r['status'] for r in inv)),**counts,'literature':len(lit),'body_inputs':payload['TOME_BODY.tex'].decode().count('\\input{')},'two_complete_proofs':True,'new_independent_reproof_events':0,'extra_root_conversion_CHECK':0,'small_editorial_amendments':['Spacing in three non-mathematical fragment phrases.','Explicit page references for both full proof anchors in the opening findings.','Three notation fragment rows rendered as a Markdown table, preserving LaTeX math.'],'whole_chapter_admitted':False,'pdf_promotion':False}
(D/'INTEGRATION.json').write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'receipt':str(D/'INTEGRATION.json'),'sha256':sha((D/'INTEGRATION.json').read_bytes()),'actual':stamp,'counts':rec['counts'],'files':len(manifest)},ensure_ascii=False,indent=2))
