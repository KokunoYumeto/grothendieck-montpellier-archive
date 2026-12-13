"""Apply four verified source-use appends and one exact HSS citation amendment."""
from pathlib import Path
from datetime import datetime,timezone
import base64,csv,difflib,hashlib,io,json,os,tempfile
A=Path(__file__).resolve().parents[1];P=A/'records/C5_workers/01w_four_human_bindings_native_ab_20261213';D=A/'records/C5_root/all_prime_four_human_binding_20261213'
csv.field_size_limit(10**9);sha=lambda b:hashlib.sha256(b).hexdigest();now=lambda:datetime.now(timezone.utc).isoformat();b64=lambda b:base64.b64encode(b).decode()
assert not D.exists()
pins={'PROVENANCE_FOUR_HUMAN_CHECKED_9COL.tsv':'a19788f98ff3ba3549b3fadf509c3c414f04f7768e14bc1421f4af6b0a9b1321','LITERATURE_FOUR_APPEND_ONLY_DELTAS.json':'f95178113c9672657c62b958176ff57a4d1288f1f69c1218cc7f5b0e18719648','PRIMARY_READING_AND_BINDING_RECEIPT.json':'2c009b4ddedd266a53a9e0999f54ace7fc50b163a874ffd4583c327d0021de74','HSS_CITATION_ONLY_COMPLETE.diff':'ae8c195099ef71fb374f158a737b2feb69329b87a6cd0f2f5d44147a2c7a21ea','FINAL_MANIFEST.json':'efeec9631b0d8675177c0a2c1854580813d4b98d20dfac36c99706986ddeef0b'}
for n,h in pins.items():assert sha((P/n).read_bytes())==h,n

def parse(data):
 physical=io.StringIO(data.decode(),newline='').readlines();rd=csv.reader(io.StringIO(data.decode(),newline=''),delimiter='\t');fields=next(rd);prev=rd.line_num;header=''.join(physical[:prev]).encode();out=[];pos=len(header)
 for row in rd:
  assert len(row)==len(fields);raw=''.join(physical[prev:rd.line_num]).encode();out.append((dict(zip(fields,row)),pos,raw));pos+=len(raw);prev=rd.line_num
 assert header+b''.join(x[2] for x in out)==data;return fields,out

def serial(fields,rows):
 f=io.StringIO(newline='');w=csv.DictWriter(f,fields,delimiter='\t',lineterminator='\n');w.writerows(rows);return f.getvalue().encode()
old={n:(A/n).read_bytes() for n in ['chapters/01w_all_odd_companions.tex','PROVENANCE.tsv','LITERATURE.tsv']};protected={n:sha((A/n).read_bytes()) for n in ['INVENTORY.tsv','CHECK_EVENTS.tsv','HUMAN_ACCESS_TIERS.tsv','LIBRARY_LINKS.tsv','TOME_BODY.tex']}
assert sha(old['chapters/01w_all_odd_companions.tex'])=='d0e94d8f6b2dc29ba47df4a521bffde0ce1614cc038bd0d39eb57bd5798e286b'
assert sha(old['PROVENANCE.tsv'])=='5e216a2bbd3c2ed0be1d7246d4ee7c7e2ae8fd33d97db20c516c216aa91895e2'
assert sha(old['LITERATURE.tsv'])=='fd3a7b0a176b69d43e4950e33b298095d4e2b0044af87276b75c1848296e74c1'
patch=json.loads((P/'HSS_CITATION_ONLY_REPLACEMENT.json').read_text());body=old['chapters/01w_all_odd_companions.tex'];needle=patch['old_exact'].encode();replacement=patch['new_exact'].encode();assert body.count(needle)==1
new={'chapters/01w_all_odd_companions.tex':body.replace(needle,replacement)};ops={'chapters/01w_all_odd_companions.tex':[dict(offset=body.index(needle),before_b64=b64(needle),after_b64=b64(replacement))]}
pf,pr=parse(old['PROVENANCE.tsv']);ff,fr=parse((P/'PROVENANCE_FOUR_HUMAN_CHECKED_9COL.tsv').read_bytes());assert pf==ff and len(pr)==186 and len(fr)==4 and all(r['checked_by'] and r['checked_at'] for r,_,_ in fr)
append=serial(pf,[r for r,_,_ in fr]);new['PROVENANCE.tsv']=old['PROVENANCE.tsv']+append;ops['PROVENANCE.tsv']=[dict(offset=len(old['PROVENANCE.tsv']),before_b64='',after_b64=b64(append))]
lf,lr=parse(old['LITERATURE.tsv']);delta=json.loads((P/'LITERATURE_FOUR_APPEND_ONLY_DELTAS.json').read_text());assert len(lr)==60 and len(delta['deltas'])==4
ops['LITERATURE.tsv']=[];modified=[]
for d in delta['deltas']:
 r,o,raw=next(x for x in lr if x[0]['identifier']==d['identifier']);q=r.copy()
 for c in d['changes']:
  k=c['field'];assert sha(q[k].encode())==c['old_sha256'] and c['append_exactly'] not in q[k];q[k]+=c['append_exactly'];assert sha(q[k].encode())==c['new_sha256']
 assert all(q[k]==r[k] for k in lf if k not in ['where_used','how_used','verification','locator'])
 after=serial(lf,[q]);ops['LITERATURE.tsv'].append(dict(offset=o,before_b64=b64(raw),after_b64=b64(after)));modified.append(d['identifier'])
lit=old['LITERATURE.tsv']
for op in sorted(ops['LITERATURE.tsv'],key=lambda x:x['offset'],reverse=True):
 o=op['offset'];before=base64.b64decode(op['before_b64']);assert lit[o:o+len(before)]==before;lit=lit[:o]+base64.b64decode(op['after_b64'])+lit[o+len(before):]
new['LITERATURE.tsv']=lit
assert len(parse(new['PROVENANCE.tsv'])[1])==190 and len(parse(lit)[1])==60
D.mkdir();(D/'CANONICAL_V4_TO_V5_COMPLETE.diff').write_text(''.join(difflib.unified_diff(body.decode().splitlines(True),new['chapters/01w_all_odd_companions.tex'].decode().splitlines(True),fromfile='canonical_v4',tofile='canonical_v5')))
plan=dict(prepared_at_utc=now(),input_pins=pins,operations=ops,before={k:sha(v) for k,v in old.items()},after={k:sha(v) for k,v in new.items()},protected=protected,source_rows_appended=modified,new_PROV=4,new_CHECK=0,new_independence=0)
(D/'EXACT_PATCH_PLAN.json').write_text(json.dumps(plan,indent=2)+'\n')
for fn,data in old.items():assert (A/fn).read_bytes()==data

def atomic(p,b):
 fd,tmp=tempfile.mkstemp(dir=p.parent,prefix='.human-binding-')
 try:
  with os.fdopen(fd,'wb') as f:f.write(b);f.flush();os.fsync(f.fileno())
  os.replace(tmp,p)
 finally:
  if os.path.exists(tmp):os.unlink(tmp)
started=now();done=[]
try:
 for fn,b in new.items():atomic(A/fn,b);done.append(fn)
except BaseException:
 for fn in reversed(done):atomic(A/fn,old[fn])
 raise
assert protected=={n:sha((A/n).read_bytes()) for n in protected}
for fn,b in new.items():assert (A/fn).read_bytes()==b
receipt=dict(actual_integrated_at_utc=started,completed_at_utc=now(),actor='/root',plan_sha256=sha((D/'EXACT_PATCH_PLAN.json').read_bytes()),files_after=plan['after'],PROV_rows=190,LIT_rows=60,unchanged_other_LIT_raw_records=56,all_prior_field_values_exact_prefixes=True,source_use_binding='AB source-use windows refer to frozen C V3. Root V4 added only the separately checked introductory comparison paragraph; all those use passages were identical. Current V5 inserts exactly the AB-reviewed local HSS citation, with no statement or mathematical conclusion change. Source readings remain AB own; no new root primary reading.',no_inventory_or_CHECK_change=True,new_mathematical_movement=False,new_independence=0)
(D/'INTEGRATION.json').write_text(json.dumps(receipt,indent=2)+'\n');print(json.dumps(receipt,indent=2));print('receipt_sha256',sha((D/'INTEGRATION.json').read_bytes()))
