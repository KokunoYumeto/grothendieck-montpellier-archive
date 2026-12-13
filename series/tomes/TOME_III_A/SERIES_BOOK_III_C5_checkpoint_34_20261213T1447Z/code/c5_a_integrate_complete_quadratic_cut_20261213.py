"""Stage or apply the reviewed complete current-group quadratic cut."""
from pathlib import Path
from datetime import datetime, timezone
import argparse, csv, io, json, hashlib, shutil, difflib, collections
A=Path(__file__).resolve().parents[1]
P=A/'records/C5_workers/complete_quadratic_residual_normalization_proposal_01'
D=A/'records/C5_root/complete_quadratic_cut_integration_20261213'
sha=lambda b:hashlib.sha256(b).hexdigest()
csv.field_size_limit(10**9)
WHO='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root'
RID='A-4077e6b18fd54fc3a4ba'
FIXED={P/'FRAGMENT_MANIFEST.json':'267f76501dc710aea2b8d826a739c148161597f71d32919cd2511b3301e5271f',P/'COMPLETE_QUADRATIC_RESIDUAL_NORMALIZATION_PROPOSED.tex':'f64fead7ba7f9c20fdacc0ca9184b5003d8bd17df3dc16b9920877f8f9828e47',P/'FINAL_ACCEPTANCE_BINDINGS.json':'0df5364e1eee2cea1211f19d85516e2258149e0fda0256ed5e6a31b42ca9475a'}
def table(p):
 with p.open(newline='') as f:
  dr=csv.DictReader(f,delimiter='\t');fields=dr.fieldnames;rows=list(dr)
 assert all(None not in r and all(v is not None for v in r.values()) for r in rows)
 return fields,rows
def encode(fields,rows,header=True):
 o=io.StringIO(newline='');w=csv.DictWriter(o,fields,delimiter='\t',lineterminator='\n')
 if header:w.writeheader()
 w.writerows(rows);return o.getvalue().encode()
def checkpins(pins):
 for p,h in pins.items():assert sha(Path(p).read_bytes())==h,str(p)
def prepare():
 checkpins(FIXED)
 fm=json.loads((P/'FRAGMENT_MANIFEST.json').read_text());pins=dict(FIXED)
 for item in list(fm['active_files'].values())+fm['external_pins']:
  pins[Path(item['path'])]=item['sha256']
 checkpins(pins)
 assert not D.exists();D.mkdir(parents=True);(D/'before').mkdir();(D/'staged').mkdir()
 payload={};field_deltas=[];counts={}
 body=(P/'COMPLETE_QUADRATIC_RESIDUAL_NORMALIZATION_PROPOSED.tex').read_bytes()
 assert len(body.splitlines())==509
 for name,part,key,expected,ncols in [('INVENTORY.tsv','INVENTORY_LOCAL_PROPOSED_22COL.tsv','row_id',1,22),('CHECK_EVENTS.tsv','CHECK_EVENTS_PROPOSED_8COL.tsv','check_id',4,8),('PROVENANCE.tsv','PROVENANCE_FINAL_9COL.tsv',None,3,9),('HUMAN_ACCESS_TIERS.tsv','HUMAN_ACCESS_TIER_PROPOSED_5COL.tsv','statement_id',1,5)]:
  f,rows=table(A/name);ff,extra=table(P/part);assert f==ff and len(f)==ncols and len(extra)==expected
  if key:assert not {r[key] for r in rows}&{r[key] for r in extra}
  if name=='INVENTORY.tsv':
   assert extra[0]['row_id']==RID and extra[0]['status']=='proved'
   assert extra[0]['statement']==extra[0]['source_statement']
   inv=rows+extra;new_events=json.loads(extra[0]['checks'])['this_run']
  if name=='CHECK_EVENTS.tsv':
   assert extra==new_events
   for row in extra:
    assert '\\\\(' not in row['scope']
    assert row['type']=='targeted proof check'
  if name=='PROVENANCE.tsv':
   assert all(r['checked_by'] and r['checked_at'] for r in extra)
   assert all(not r[k] for r in extra[:2] for k in ['names','sources','locators'])
   hf,hr=table(A/'records/C5_workers/complete_quadratic_residual_credit_distinct_20261213/PROVENANCE_HUMAN_CHECKED_9COL.tsv')
   assert hf==f and extra[2:]==hr
  old=(A/name).read_bytes();assert old.endswith(b'\n')
  payload[name]=old+encode(f,extra,False);counts[name]=len(rows)+expected
  assert payload[name].startswith(old)
 lf,lit=table(A/'LITERATURE.tsv');ff,add=table(P/'LITERATURE_APPEND_PROPOSED_9COL.tsv');assert ff==lf and len(lf)==9 and len(add)==2
 byid={r['identifier']:r for r in lit};assert len(byid)==len(lit)
 for r in add:
  dest=byid[r['identifier']]
  for k in ['identifier','authors','title','date','url']:assert r[k]==dest[k],(r['identifier'],k)
  for k in ['where_used','how_used','verification','locator']:
   old=dest[k];dest[k]=old+' | '+r[k];field_deltas.append({'file':'LITERATURE.tsv','identifier':r['identifier'],'field':k,'before':old,'after':dest[k]})
 payload['LITERATURE.tsv']=encode(lf,lit);counts['LITERATURE.tsv']=len(lit)
 current=(A/'TOME_BODY.tex').read_bytes();anchor=b'\\input{chapters/01t_odd_pair_residual_normalization.tex}\n';assert current.count(anchor)==1
 payload['TOME_BODY.tex']=current.replace(anchor,anchor+b'\\input{chapters/01u_complete_quadratic_residual_normalization.tex}\n')
 newname='chapters/01u_complete_quadratic_residual_normalization.tex';assert not (A/newname).exists();payload[newname]=body
 for name,part in [('REPORT.md','REPORT_ADDITION_FINAL.md'),('DECISIVE_STEPS.md','DECISIVE_STEPS_ADDITION_FINAL.md')]:
  payload[name]=(A/name).read_bytes()+b'\n\n'+(P/part).read_bytes()
 nf,nr=table(P/'NOTATION_PROPOSED.tsv');assert nf==['notation','definition','scope']
 notation='## Complete quadratic residual cut\n\n| Notation | Definition | Scope |\n|---|---|---|\n'+''.join('| '+' | '.join(r[k].replace('|','\\vert ') for k in nf)+' |\n' for r in nr)
 payload['NOTATION.md']=(A/'NOTATION.md').read_bytes()+b'\n\n'+notation.encode()
 notes={
 'NEW_FINDINGS.md':r'''## Complete quadratic residual normalization

Theorem `thm:aq-complete-quadratic-residual-normalization` (local occurrence `A-4077e6b18fd54fc3a4ba`) supplies the full cut \(S\), its exact kernel \(W\), the arithmetic section and the decomposition \(X_2=\operatorname{Hom}_{\mathrm{cts}}(B_{\mathrm{rel}},\mathbb F_2)\oplus W\). It determines the exact image on \(S\), retains the entire relative quotient and covers all finite cuts. All odd primes, including \(3\), are retained. The two complete half-Kummer calculations are kept in one common proof; four actual mathematical checks have their separate recorded scopes. The five stronger received occurrences remain unchanged. No vanishing, novelty or new independent reproof is claimed.
''',
 'OPEN_DECISIONS.md':r'''## Boundary after the complete quadratic cut

The current subgroup \(S\) is established, together with \(G=SH\) and the whole relative quotient. The remaining relative characters and the vanishing of \(B_{\mathrm{rel}}\) are undecided. The stronger received prescriptions involving the global equality \(\nu_3=\tau+\psi_3\), the full complex-multiplication factor and the groups \(R^*,V^*\) remain unmodified in the inventory. The new section uses the actual \(\nu_3\), so arithmetic agreement is not substituted for the unproved global equality.
''',
 'PROGRESS_LEDGER.md':r'''## Complete quadratic cut integrated

The actual time is recorded in `records/C5_root/complete_quadratic_cut_integration_20261213/INTEGRATION.json`. One distinct current-group theorem is integrated in full, with its complete statement, proof, arithmetic section, direct sum, exact residual restriction image and finite variants. It strictly reduces the residual subgroup while retaining all of \(B_{\mathrm{rel}}\). The four linked mathematical events have their original times; integration, conversion, source-credit binding and formatting create no additional CHECK. No chapter admission or PDF promotion occurs in this transaction.
''',
 'TOME_PLAN.md':r'''### Complete quadratic residual normalization

Place `chapters/01u_complete_quadratic_residual_normalization.tex` after the odd-pair cut. One complete proof contains two separately anchored half-Kummer calculations and all full and finite-cut consequences. The actual characters, the included prime \(3\), and the exact relative denominator remain explicit. Accepted PDFs keep their earlier source state until the next complete build and page review. The stronger received complex-multiplication and companion occurrences remain separate work.
'''}
 for name,part in notes.items():payload[name]=(A/name).read_bytes()+b'\n\n'+part.encode()
 payload['chapters/00_new_findings.tex']=(A/'chapters/00_new_findings.tex').read_bytes()+b'\n\n'+(P/'NEW_FINDINGS_ADDITION_FINAL.tex').read_bytes()
 manifest=[]
 for name,data in payload.items():
  target=A/name;old=target.read_bytes() if target.exists() else None
  if old is not None:
   q=D/'before'/name;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(old)
  q=D/'staged'/name;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(data)
  manifest.append({'path':name,'before_sha256':sha(old) if old is not None else None,'after_sha256':sha(data),'bytes':len(data)})
  if name.endswith(('.md','.tex')):
   diff=''.join(difflib.unified_diff(old.decode().splitlines(True) if old else [],data.decode().splitlines(True),fromfile='before/'+name,tofile='after/'+name))
   (D/(name.replace('/','__')+'.diff')).write_text(diff)
 protected={str(A/'LIBRARY_LINKS.tsv'):sha((A/'LIBRARY_LINKS.tsv').read_bytes()),str(A.parent/'C5_SESSION_STATE.json'):sha((A.parent/'C5_SESSION_STATE.json').read_bytes())}
 checkpins(pins)
 out={'prepared_at_utc':datetime.now(timezone.utc).isoformat(),'actor':WHO,'files':manifest,'inputs':{str(p):h for p,h in pins.items()},'protected':protected,'counts':{'inventory':len(inv),'statuses':dict(collections.Counter(r['status'] for r in inv)),**counts,'body_inputs':payload['TOME_BODY.tex'].count(b'\\input{')},'local_row_id':RID,'new_received_decisions':0,'new_local_proved_occurrences':1,'one_complete_common_proof_with_two_explicit_half_Kummer_calculations':True,'new_independent_reproof_events':0,'field_deltas':field_deltas,'source_body_byte_identity_verified':True}
 (D/'PLAN.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
 print(json.dumps({'plan':str(D/'PLAN.json'),'sha256':sha((D/'PLAN.json').read_bytes()),'files':len(manifest),'counts':out['counts']},indent=2))
def apply(expected):
 p=D/'PLAN.json';assert sha(p.read_bytes())==expected;plan=json.loads(p.read_text())
 checkpins(plan['inputs']);checkpins(plan['protected']);assert not (D/'INTEGRATION.json').exists()
 for item in plan['files']:
  q=A/item['path'];assert (sha(q.read_bytes()) if q.exists() else None)==item['before_sha256']
  assert sha((D/'staged'/item['path']).read_bytes())==item['after_sha256']
 actual=datetime.now(timezone.utc).isoformat()
 for item in plan['files']:
  q=A/item['path'];q.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(D/'staged'/item['path'],q)
 for item in plan['files']:assert sha((A/item['path']).read_bytes())==item['after_sha256']
 checkpins(plan['protected'])
 out={**plan,'actual_integrated_at_utc':actual,'status':'APPLIED with exact source identity and all byte guards','plan_sha256':expected,'received_rows_preserved_byte_for_byte':True,'catalogue_links_unchanged':True,'whole_chapter_admitted':False,'pdf_promotion':False,'extra_conversion_CHECK_events':0}
 (D/'INTEGRATION.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
 print(json.dumps({'receipt':str(D/'INTEGRATION.json'),'sha256':sha((D/'INTEGRATION.json').read_bytes()),'actual':actual,'counts':out['counts']},indent=2))
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('action',choices=['prepare','apply']);ap.add_argument('--plan-sha256');args=ap.parse_args()
 if args.action=='prepare':prepare()
 else:assert args.plan_sha256;apply(args.plan_sha256)
