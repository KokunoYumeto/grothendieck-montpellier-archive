"""Stage or apply the fully reviewed current-group odd-pair cut."""
from pathlib import Path
from datetime import datetime, timezone
import argparse, csv, io, json, hashlib, shutil, difflib, collections
A=Path(__file__).resolve().parents[1]
P=A/'records/C5_workers/relative_gate_analysis_20261213'
Q=A/'records/C5_workers/relative_gate_credit_distinct_20261213'
D=A/'records/C5_root/odd_pair_cut_integration_20261213'
sha=lambda b:hashlib.sha256(b).hexdigest()
csv.field_size_limit(10**9)
WHO='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root'
RID='A-69d9d223507310768caf'
FIXED={P/'FINAL_FRAGMENT_MANIFEST.json':'3bbd86c070333b3718e6e72884e1bb89f3533ca23ff3cb6d895691fd3f765ae1',P/'ODD_PAIR_RESIDUAL_NORMALIZATION_PROPOSED_v4.tex':'d818cc1a5a7663d93bcff0291ad01e1d54f20b199a1ee62422778fc519ec3da0',Q/'BODY_BINDING_V4_AMENDMENT.json':'dbfb3a1bc8d385a146d5b5e223b40ebd06c189d157b70f7f853cb3bb4c4c400c',A/'records/C5_root/relative_cross_cup_gate_20261213/ROOT_MATHEMATICAL_ACCEPTANCE.json':'0253732811718072642327433f4a588b1d7084ba96c31b0386dcadc3c932acaa',A/'records/C5_root/relative_cross_cup_gate_20261213/ROOT_COMMUTING_QUOTIENT_MATH_ACCEPTANCE.json':'96badd75422a102e9b8cea23af320d2f38d5fcc42cc21e1fc03ba0e8df852956',A/'records/C5_root/relative_cross_cup_gate_20261213/ROOT_ALTERNATIVE_CONVERSION_ACCEPTANCE.json':'0181c95919a9d83e7439c600f7ebf689c268a3647079dd9f33796ac3b6dc0130'}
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
 fm=json.loads((P/'FINAL_FRAGMENT_MANIFEST.json').read_text());pins=dict(FIXED)
 for item in fm['files']:pins[Path(item['path'])]=item['sha256']
 checkpins(pins)
 assert not D.exists();D.mkdir(parents=True);(D/'before').mkdir();(D/'staged').mkdir()
 payload={};field_deltas=[];counts={}
 body=(P/'ODD_PAIR_RESIDUAL_NORMALIZATION_PROPOSED_v4.tex').read_bytes()
 oldbody=(P/'ODD_PAIR_RESIDUAL_NORMALIZATION_PROPOSED_v3.tex').read_bytes()
 fragment=(A/'records/C5_workers/simultaneous_cup_alternative_proposal_01/ALTERNATIVE_PROOF_FRAGMENT.tex').read_bytes()
 anchor=b'\\subsection{The remaining full-vanishing question}'
 assert oldbody.count(anchor)==1 and body==oldbody.replace(anchor,fragment+anchor)
 assert len(body.splitlines())==715
 for name,part,key,expected in [('INVENTORY.tsv','FINAL_INVENTORY_22COL.tsv','row_id',1),('CHECK_EVENTS.tsv','FINAL_CHECK_EVENTS_8COL.tsv','check_id',3),('PROVENANCE.tsv','FINAL_PROVENANCE_9COL.tsv',None,5),('HUMAN_ACCESS_TIERS.tsv','FINAL_HUMAN_ACCESS_TIERS_5COL.tsv','statement_id',1)]:
  f,rows=table(A/name);ff,extra=table(P/part);assert f==ff and len(extra)==expected
  if key:assert not {r[key] for r in rows}&{r[key] for r in extra}
  if name=='INVENTORY.tsv':
   assert extra[0]['row_id']==RID and extra[0]['status']=='proved'
   for k,v in {'place':'Chapter 1; chapters/01t_odd_pair_residual_normalization.tex; actual printed number and pages pending the next accepted build','processing_state':'Complete current-group theorem integrated with both full proofs; exact transaction receipt records the actual integration time. Received occurrences and catalogue links are unchanged; pagination awaits the next accepted build.'}.items():
    field_deltas.append({'file':name,'row_id':RID,'field':k,'proposal':extra[0][k],'integrated':v});extra[0][k]=v
   inv=rows+extra;new_events=json.loads(extra[0]['checks'])['this_run']
  if name=='CHECK_EVENTS.tsv':assert extra==new_events
  if name=='PROVENANCE.tsv':assert all(r['checked_by'] and r['checked_at'] for r in extra)
  old=(A/name).read_bytes();assert old.endswith(b'\n')
  payload[name]=old+encode(f,extra,False);counts[name]=len(rows)+expected
  assert payload[name].startswith(old)
 lf,lit=table(A/'LITERATURE.tsv');ff,add=table(P/'FINAL_LITERATURE_APPEND_9COL.tsv');assert ff==lf and len(add)==3
 byid={r['identifier']:r for r in lit};assert len(byid)==len(lit)
 for r in add:
  dest=byid[r['identifier']]
  for k in ['identifier','authors','title','date','url']:assert r[k]==dest[k],(r['identifier'],k,r[k],dest[k])
  for k in ['where_used','how_used','verification','locator']:
   old=dest[k];dest[k]=old+' | '+r[k];field_deltas.append({'file':'LITERATURE.tsv','identifier':r['identifier'],'field':k,'before':old,'after':dest[k]})
 payload['LITERATURE.tsv']=encode(lf,lit);counts['LITERATURE.tsv']=len(lit)
 current=(A/'TOME_BODY.tex').read_bytes();a=b'\\input{chapters/01s_full_quadratic_inflation_kernel.tex}\n';assert current.count(a)==1
 payload['TOME_BODY.tex']=current.replace(a,a+b'\\input{chapters/01t_odd_pair_residual_normalization.tex}\n')
 newname='chapters/01t_odd_pair_residual_normalization.tex';assert not (A/newname).exists();payload[newname]=body
 for name,part in [('REPORT.md','FINAL_REPORT_APPEND.md'),('OPEN_DECISIONS.md','FINAL_OPEN_DECISIONS_APPEND.md'),('PROGRESS_LEDGER.md','FINAL_PROGRESS_LEDGER_APPEND.md'),('NOTATION.md','FINAL_NOTATION_APPEND.md'),('DECISIVE_STEPS.md','FINAL_DECISIVE_STEPS_APPEND.md')]:
  payload[name]=(A/name).read_bytes()+b'\n\n'+(P/part).read_bytes()
 payload['NEW_FINDINGS.md']=(A/'NEW_FINDINGS.md').read_bytes()+b'\n\n## Current odd-prime cover reduction\n\n| Statement | Verification | Result and boundary |\n|---|---|---|\n'+(P/'FINAL_NEW_FINDINGS_APPEND.md').read_bytes()
 plan=r'''### Strict odd-prime cover normalization

Place chapters/01t_odd_pair_residual_normalization.tex immediately after 01s. One distinct local theorem retains both complete proofs, their proof-idea paragraphs and separate anchors. It gives the smaller subgroup \(R_{\mathrm{cup}}\), preserves the whole \(B_{\mathrm{rel}}\), and records the exact character kernel and every finite cut. The source method credits and bounded distinct human-source checks are preserved. No received occurrence is changed, and no catalogue link or novelty claim is added. Actual source integration is recorded by the transaction receipt; accepted PDFs retain their previous build until a complete new review.
'''
 payload['TOME_PLAN.md']=(A/'TOME_PLAN.md').read_bytes()+b'\n\n'+plan.encode()
 finding=r'''\paragraph{A strict residual cut by odd-prime cover characters.}
Theorem~\ref{thm:aq-odd-pair-residual-normalization} replaces
\(R_{\mathrm{rad}}\) by a closed normal subgroup of infinite index
while preserving the entire relative quotient \(B_{\mathrm{rel}}\).
The full and arithmetic quotients by this cut are the same product
\(\prod_{p<q\text{ odd}}\mathbb F_2\).
The exact quadratic kernel and every finite cut are included.
The complete inertia proof is on
p.~\pageref{thm:aq-odd-pair-residual-normalization:proof};
the alternative using commuting lifts in the marked arithmetic quotient
is on p.~\pageref{thm:aq-odd-pair-residual-normalization:proof-commuting-quotient}.
These reductions leave the vanishing of the retained relative quotient open.
'''
 payload['chapters/00_new_findings.tex']=(A/'chapters/00_new_findings.tex').read_bytes()+b'\n\n'+finding.encode()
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
 out={'prepared_at_utc':datetime.now(timezone.utc).isoformat(),'actor':WHO,'files':manifest,'inputs':{str(p):h for p,h in pins.items()},'protected':protected,'counts':{'inventory':len(inv),'statuses':dict(collections.Counter(r['status'] for r in inv)),**counts,'body_inputs':payload['TOME_BODY.tex'].count(b'\\input{')},'local_row_id':RID,'new_received_decisions':0,'new_local_proved_occurrences':1,'two_complete_proofs':True,'new_independent_reproof_events':0,'field_deltas':field_deltas,'source_body_byte_identity_verified':True}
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
