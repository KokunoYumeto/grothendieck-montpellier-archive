"""Prepare, inspect and apply bounded byte deltas for the seven all-prime natives."""
from pathlib import Path
from datetime import datetime, timezone
import argparse,base64,csv,hashlib,io,json,os,re,tempfile,collections
A=Path(__file__).resolve().parents[1]
D=A/'records/C5_root/all_prime_integration_20261213'
P=A/'records/C5_workers/all_prime_companion_monograph_proposal_01'
L=A/'records/C5_workers/all_odd_companion_literature_operator_20261213'
C=L/'COMPARISON_BINDING_01'
actor='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root'
csv.field_size_limit(10**9)
sha=lambda b:hashlib.sha256(b).hexdigest()
now=lambda:datetime.now(timezone.utc).isoformat()
b64=lambda b:base64.b64encode(b).decode()
dec=lambda s:base64.b64decode(s)
def write_json(p,x):
 with p.open('x') as f:json.dump(x,f,ensure_ascii=False,indent=2);f.write('\n')
def table(data):
 physical=io.StringIO(data.decode(),newline='').readlines()
 rd=csv.reader(io.StringIO(data.decode(),newline=''),delimiter='\t');fields=next(rd);prev=rd.line_num
 head=''.join(physical[:prev]).encode();offset=len(head);out=[]
 for v in rd:
  assert len(v)==len(fields)
  raw=''.join(physical[prev:rd.line_num]).encode();out.append((dict(zip(fields,v)),offset,raw));offset+=len(raw);prev=rd.line_num
 assert head+b''.join(x[2] for x in out)==data
 return fields,out

def serial(fields,rows):
 out=io.StringIO(newline='');w=csv.DictWriter(out,fields,delimiter='\t',lineterminator='\n');w.writerows(rows);return out.getvalue().encode()
def readrows(path):return [r for r,_,_ in table(path.read_bytes())[1]]

def prepare():
 assert not (D/'PLAN.json').exists() and not (D/'INTEGRATION.json').exists()
 D.mkdir(parents=True,exist_ok=True)
 pins={P/'ALL_ODD_COMPANION_MONOGRAPH_PROPOSED_v3.tex':'5e887494622fab7927954f15c8b7ba8ecc2768fc80aaac8c4fdaf62132bc74ed',P/'FRAGMENT_MANIFEST.json':'00dec113e2e7b4367f347401886d841ba7a44105fd24daa1b6423ade94ea33d8',P/'NATIVE_STATEMENT_PATCH_PROPOSED_v3.json':'ceb59216b50abcad77a413e7f4d160ab6e318b9750376e62dc008fb4eb8ed6c3',A/'records/C5_root/all_prime_mathematical_acceptance_20261213/ROOT_MATHEMATICAL_ACCEPTANCE.json':'06d1ab9e5aa34535b71394d23b5f7a98de7e09dcda1fed2c12bbffffddfd03f9',A/'records/C5_root/all_prime_source_comparison_20261213/ROOT_SOURCE_COMPARISON.json':'cc5019907abe5baba6d47c2767d06786e1bb8e13c189bd423e1b4b9bd5014341'}
 manifest=json.loads((P/'FRAGMENT_MANIFEST.json').read_text())
 for x in manifest['active_files'].values():pins[Path(x['path'])]=x['sha256']
 for k,v in manifest['external_pins'].items():pins[Path(k)]=v
 for p,h in pins.items():assert sha(p.read_bytes())==h,str(p)
 for n in ['PROVENANCE_9COL.tsv','LITERATURE_9COL.tsv','BIB_ADDITIONS.bib','RECEIPT.json']:
  p=C/n;assert p.is_file();pins[p]=sha(p.read_bytes())
 stamp=now();ops={}
 def replace(fn,start,old,new):
  path=A/fn;data=path.read_bytes() if path.exists() else b''
  assert data[start:start+len(old)]==old
  if fn not in ops:ops[fn]={'before_sha256':sha(data) if path.exists() else None,'operations':[]}
  ops[fn]['operations'].append({'offset':start,'before_b64':b64(old),'after_b64':b64(new)})
 def append(fn,x):
  data=(A/fn).read_bytes();replace(fn,len(data),b'',x.encode() if isinstance(x,str) else x)
 def append_rows(fn,rows):
  fields,_=table((A/fn).read_bytes());assert all(set(r)==set(fields) for r in rows);append(fn,serial(fields,rows))
 body=(P/'ALL_ODD_COMPANION_MONOGRAPH_PROPOSED_v3.tex').read_text()
 paragraph=(C/'PARAGRAPH_EXACT.tex').read_text()+'\n'
 assert sha((C/'PARAGRAPH_EXACT.tex').read_bytes())=='22fdd904eff6338c503a4d0592b15659a7218ee1e607ec5f94f3c02318911dc7'
 pins[C/'PARAGRAPH_EXACT.tex']=sha((C/'PARAGRAPH_EXACT.tex').read_bytes())
 assert body.count('\nPut\n')==1
 final=body.replace('\nPut\n','\n'+paragraph+'Put\n')
 assert re.findall(r'\\begin\{proof\}.*?\\end\{proof\}',body,re.S)==re.findall(r'\\begin\{proof\}.*?\\end\{proof\}',final,re.S)
 replace('chapters/01w_all_odd_companions.tex',0,b'',final.encode())
 (D/'BODY_v4.tex').write_text(final)
 (D/'BODY_COMPARISON_PARAGRAPH.tex').write_text(paragraph)
 import difflib
 (D/'BODY_V3_TO_V4.diff').write_text(''.join(difflib.unified_diff(body.splitlines(True),final.splitlines(True),fromfile='C_frozen_v3',tofile='root_v4')))
 native=json.loads((P/'NATIVE_STATEMENT_PATCH_PROPOSED_v3.json').read_text())['patches'];assert len(native)==7
 inv=(A/'INVENTORY.tsv').read_bytes();assert sha(inv)=='c5d8d127b861213f35bb9c227e2a6626c65fa0cba8e06dfd2240ceaf578d3d87'
 fields,rawrows=table(inv);assert len(rawrows)==10511 and len(fields)==22
 index={r['row_id']:(r,o,b) for r,o,b in rawrows}
 theorem_ids=[p['source_id'] for p in native if p['proposed_printed_label'].startswith('thm:')]
 all_ids=[p['source_id'] for p in native]
 common='Source-aware actual mathematical review; no new independence. The same procedure supports the explicitly mapped occurrences and is recorded once globally.'
 events=[]
 specs=[('AB205','2026-12-13T08:30:29+00:00','native_ab_independent','all_prime_companion_peer_native_ab_20261213/MATHEMATICAL_CHECK_RECEIPT.json','The complete root205 proof for the full GT multiplier kernel; no independent verification of the additional conditional peripheral domain or the two arbitrary-domain lemmas.',theorem_ids),('C205','2026-12-13T08:37:23.974997+00:00','native_c_finalize','all_prime_companion_statement_attempt_native_c_20261213/ROOT205_CRITICAL_REVIEW_RECEIPT.json','The complete root205 proof for the full GT multiplier kernel; no independent verification of the additional conditional peripheral domain or the two arbitrary-domain lemmas.',theorem_ids),('ABNATIVE','2026-12-13T08:48:58.327440+00:00','native_ab_independent','all_prime_native_scope_peer_native_ab_20261213/MATHEMATICAL_CHECK_RECEIPT.json','Complete C465 proof and generic first-layer plus exact integral Fourier scope, including the conditional peripheral theorem. Seven occurrences mapped by the separately recorded full source comparison.',all_ids),('ROOT','2026-12-13T08:56:20.797950+00:00','root',None,'Complete root205, C465, AB337, C107, C149 and AB343 proofs and reviews; generic first-layer Hilbert90 trace; exact integral Alexander-to-Schreier Fourier identity; full GT and conditional peripheral companion theorem; both diagonal arguments and cubic arithmetic alternative. Root finite-case reproduction supports only its stated finite cases. Full source comparison for all seven natives.',all_ids)]
 mapping={}
 for key,date,who,record,scope,ids in specs:
  path=A/('records/C5_workers/'+record if record else 'records/C5_root/all_prime_mathematical_acceptance_20261213/ROOT_MATHEMATICAL_ACCEPTANCE.json')
  assert path.is_file();pins[path]=sha(path.read_bytes())
  ev=dict(statement_id='; '.join(ids),date=date,who=actor if who=='root' else 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / '+who,type='targeted proof check',outcome='PASS at the exact scope stated; source-aware review with no new independence.',scope=scope+' '+common,record=str(path.relative_to(A)),check_id='C5-A-ALL-PRIME-'+key+'-01')
  events.append(ev);mapping[ev['check_id']]=ids
 oldevents=readrows(A/'CHECK_EVENTS.tsv');assert len(oldevents)==284 and not(set(x['check_id'] for x in oldevents)&set(x['check_id'] for x in events))
 append_rows('CHECK_EVENTS.tsv',events)
 decisions=[]
 for p in native:
  before,offset,raw=index[p['row_id']];row=before.copy();assert row['status']==p['status_read']==''
  for k in ['source_id','source_locator','source_statement','source_classification_as_received']:assert row[k]==p[k]
  assert sha(row['source_statement'].encode())==p['source_statement_sha256']
  label=p['proposed_printed_label'];env=next(m.group(0) for m in re.finditer(r'\\begin\{(theorem|lemma)\}.*?\\end\{\1\}',final,re.S) if '\\label{'+label+'}' in m.group(0))
  assert ' '.join(env.split())==p['proposed_statement']
  checks=json.loads(row['checks']);assert isinstance(checks,dict) and isinstance(checks['this_run'],list)
  shared=[e for e in events if row['source_id'] in mapping[e['check_id']]];checks['this_run'].extend(shared)
  row.update(status='proved',statement=env,printed_label=label,place='Chapter 1; chapters/01w_all_odd_companions.tex; '+label+'; pagination pending the next fully reviewed build',checks=json.dumps(checks,ensure_ascii=False,separators=(',',':')),credited_to='Received and current AI method/authorship are recorded only in the AI provenance new_and_whose fields. Classical human inputs and comparison sources retain their separate, scoped primary-source credits.',reason=r'The exact finite-character scalar and integral Fourier coefficient determine the first-unit-layer companion on \(N_{\mathrm{ar}}\). Arithmetic transgression and \(M_{\mathrm{glob}}=N_{\mathrm{ar}}H^{\mathrm{cyc}}\) extend equality to the full multiplier kernel; the additional peripheral domain retains duplication as a hypothesis.',origin='ours',statement_faithfulness=p['statement_faithfulness']+' Received source_statement, source locator and classification are preserved byte for byte.',formal_or_ai_check='Four actual shared source-aware mathematical reviews are recorded globally. The first two cover the full-GT theorem only; the last two cover all three complete claims. The exact subset attached here preserves that scope. Conversion and source-credit checks add no CHECK; no new independent procedure or formal certificate.',human_expert_review='none recorded',processing_state='Whole native decided through the strongest three-statement monograph section and seven exact occurrence mappings; no chapter admission or PDF promotion. All inherited and earlier this_run checks preserved.',publication_boundary=r'No whole composite duplication theorem, separate marked H17 equality, relative-quotient vanishing, larger gentle-group duplication or priority claim is established. Finite controls concern only \(p=3,5,7\), not an all-prime numerical certificate.')
  replace('INVENTORY.tsv',offset,raw,serial(fields,[row]));decisions.append({'row_id':row['row_id'],'source_id':row['source_id'],'label':label,'changed_fields':[k for k in fields if row[k]!=before[k]],'check_ids':[e['check_id'] for e in shared],'source_statement_sha256':p['source_statement_sha256']})
 prov=readrows(P/'PROVENANCE_FINAL_PROPOSED_9COL.tsv')+readrows(C/'PROVENANCE_9COL.tsv');assert len(prov)==7
 append_rows('PROVENANCE.tsv',prov)
 lf,lr=table((A/'LITERATURE.tsv').read_bytes());delta=json.loads((P/'LITERATURE_AI_APPEND_DELTAS.json').read_text())
 old,offset,raw=next(t for t in lr if t[0]['identifier']==delta['identifier']);new=old.copy()
 for c in delta['changes']:
  k=c['field'];assert sha(new[k].encode())==c['before_sha256'];new[k]+=c['append_literal'];assert sha(new[k].encode())==c['after_sha256']
 replace('LITERATURE.tsv',offset,raw,serial(lf,[new]))
 lit=readrows(L/'LITERATURE_HUMAN_CHECKED_9COL.tsv')+readrows(C/'LITERATURE_9COL.tsv');assert len(lit)==4 and not(set(r['identifier'] for r in lit)&set(r['identifier'] for r,_,_ in lr))
 append_rows('LITERATURE.tsv',lit)
 append('TOME_references.bib','\n'+(P/'BIB_ADDITIONS_PROPOSED_v2.bib').read_text()+'\n'+(C/'BIB_ADDITIONS.bib').read_text())
 labels=list(dict.fromkeys(p['proposed_printed_label'] for p in native))
 append_rows('HUMAN_ACCESS_TIERS.tsv',[dict(statement_id=x,tier='d',scope='Complete source-aware mathematical proof with scoped verified human interfaces; no whole human attribution or expert certification.',evidence='records/C5_root/all_prime_integration_20261213/PLAN.json; four shared actual CHECK events and seven native mappings',recorded_at=stamp) for x in labels])
 links=readrows(P/'NATIVE_OCCURRENCE_MAPPING_8COL.tsv');append_rows('LIBRARY_LINKS.tsv',[dict(eid=x['eid'],library_number=x['library_number'],tome='TOME_III_A',label=x['label'],theorem_number='',page='') for x in links])
 main=(A/'TOME_BODY.tex').read_bytes();anchor=b'\\input{chapters/02_relation_IV_outer_reduction.tex}'
 assert main.count(anchor)==1;replace('TOME_BODY.tex',main.index(anchor),b'',b'\\input{chapters/01w_all_odd_companions.tex}\n')
 addition=r'''
\paragraph{All odd-prime compact-cover companions.}
Theorem~\ref{thm:aq-all-odd-companion-equality}
(p.~\pageref{thm:aq-all-odd-companion-equality}) identifies the actual companion
with the integral half-Kummer character on the full multiplier kernel.
Lemmas~\ref{lem:aq-companion-first-layer} and
\ref{lem:aq-cyclic-kummer-fourier} give the arbitrary-degree first-layer trace
and the exact integral Fourier formula. The derivative and geometric
calculations of the diagonal scalar, and the cubic four-torsion arithmetic
calculation, are proved in the same section. The additional positive
peripheral formulation assumes integral duplication.
'''
 append('chapters/00_new_findings.tex',addition)
 note='\n## All odd-prime companions: integrated scoped decision\n\n'+r'Three complete printed statements decide seven existing native occurrences. The first-layer formula covers arbitrary unramified degree; the Fourier formula is integral before reduction; the companion equals the divided Kummer character on the full multiplier kernel. The additional positive peripheral formulation explicitly assumes integral duplication. Two diagonal arguments and the cubic four-torsion alternative are printed. Four actual source-aware reviews are shared across the exact mapped scopes; no conversion or source-credit work is counted as mathematical independence. The finite controls test \(p=3,5,7\), including wrong-trace and omitted-pair controls. No whole H17 identification, composite duplication or relative vanishing is decided.'+'\n\nEvidence: `records/C5_root/all_prime_integration_20261213/PLAN.json`; exact mathematical acceptance and source-comparison receipts are pinned there. Actual integration time is written by the apply step. Pagination remains pending; the current PDFs are not changed.\n'
 for fn in ['REPORT.md','NEW_FINDINGS.md','DECISIVE_STEPS.md','OPEN_DECISIONS.md','TOME_PLAN.md','PROGRESS_LEDGER.md']:append(fn,note)
 append('NOTATION.md',r'''
## All odd-prime compact-cover companions

| Symbol | Meaning |
|---|---|
| \(R_p=\mathbb Z_2[T]/(1+T+\cdots+T^{p-1})\) | Integral cyclotomic coefficient algebra, with \(\bar T=T^{-1}\). |
| \(\beta_s\) | Companion on the norm-one units in an unramified extension of degree \(2s\). |
| \(\ell_{p,2}(f)=c_0\) | Actual positive Schreier coefficient; the historical inverse-word convention is \(\rho_{p,2}^I=-c_0\). |
| \(S_{p,f}\) | Reciprocal-pair Fourier sum, with \(pc_0=2S_{p,f}\) integrally. |
| \(\widetilde\psi_p\) | Actual compact-cover companion on \(M_{\mathrm{glob}}\), equal to \(\rho_{p,2}/2\bmod2\). |
''')
 for fn,item in ops.items():
  data=(A/fn).read_bytes() if (A/fn).exists() else b'';last=len(data)+1
  for op in sorted(item['operations'],key=lambda o:o['offset'],reverse=True):
   start=op['offset'];old=dec(op['before_b64']);assert start+len(old)<=last;last=start
   assert data[start:start+len(old)]==old;data=data[:start]+dec(op['after_b64'])+data[start+len(old):]
  item['after_sha256']=sha(data);item['after_bytes']=len(data)
 plan=dict(prepared_at_utc=stamp,actor=actor,pins={str(k.relative_to(A)):v for k,v in pins.items()},operations=ops,decisions=decisions,events=events,new_proved=7,new_inventory_rows=0,new_independence=0,unchanged_other_inventory_raw_records=10504,source_statements_preserved=True,proof_bodies_unchanged_from_C_v3=True,counts_after={'inventory':10511,'proved':104,'known_cited':23,'blank':10384,'CHECK':288,'PROV':186,'LIT':60,'TIERS':119,'LINKS':38,'body_inputs':25},body_review='Root fully read808-line V2 and the complete V2-to-V3 diff before conversion acceptance. The only V3-to-V4 change is the exact source-comparison paragraph authored here. All five proof environments are byte-identical. Operator verifies the two primary comparisons without transferring primary reading to root.')
 write_json(D/'PLAN.json',plan)
 summary={k:v for k,v in plan.items() if k not in ['operations','pins','events']};summary['files']={k:{'before':v['before_sha256'],'after':v['after_sha256'],'delta_count':len(v['operations'])} for k,v in ops.items()}
 write_json(D/'PLAN_SUMMARY.json',summary)
 print(json.dumps({'plan':str(D/'PLAN.json'),'sha256':sha((D/'PLAN.json').read_bytes()),'summary':str(D/'PLAN_SUMMARY.json'),'files':len(ops),'counts_after':plan['counts_after']},indent=2))

def apply(expected):
 p=D/'PLAN.json';assert sha(p.read_bytes())==expected;plan=json.loads(p.read_text());assert not (D/'INTEGRATION.json').exists()
 for fn,h in plan['pins'].items():assert sha((A/fn).read_bytes())==h,fn
 before={};after={}
 for fn,item in plan['operations'].items():
  p=A/fn;data=p.read_bytes() if p.exists() else b''
  assert (sha(data) if p.exists() else None)==item['before_sha256'],fn;before[fn]=data if p.exists() else None
  for op in sorted(item['operations'],key=lambda o:o['offset'],reverse=True):
   i=op['offset'];old=dec(op['before_b64']);assert data[i:i+len(old)]==old;data=data[:i]+dec(op['after_b64'])+data[i+len(old):]
  assert sha(data)==item['after_sha256'];after[fn]=data
 def atomic(p,data):
  fd,tmp=tempfile.mkstemp(dir=p.parent,prefix='.all-prime-')
  try:
   with os.fdopen(fd,'wb') as f:f.write(data);f.flush();os.fsync(f.fileno())
   os.replace(tmp,p)
  finally:
   if os.path.exists(tmp):os.unlink(tmp)
 started=now();done=[]
 try:
  for fn,data in after.items():atomic(A/fn,data);done.append(fn)
 except BaseException:
  for fn in reversed(done):
   if before[fn] is None:(A/fn).unlink()
   else:atomic(A/fn,before[fn])
  raise
 for fn,data in after.items():assert (A/fn).read_bytes()==data
 inv=readrows(A/'INVENTORY.tsv');count=collections.Counter(r['status'] for r in inv);assert count=={'proved':104,'known, cited':23,'':10384},count
 receipt=dict(actual_integrated_at_utc=started,completed_at_utc=now(),actor=actor,plan_sha256=expected,files={fn:sha(data) for fn,data in after.items()},new_proved_entries=7,new_inventory_rows=0,new_independence=0,unchanged_other_inventory_raw_records=10504,source_statements_preserved=True,counts_after=plan['counts_after'],no_chapter_or_pdf_promotion=True)
 write_json(D/'INTEGRATION.json',receipt);print(json.dumps(receipt,indent=2));print('receipt_sha256',sha((D/'INTEGRATION.json').read_bytes()))

ap=argparse.ArgumentParser();ap.add_argument('mode',choices=['prepare','apply']);ap.add_argument('--plan-sha256');args=ap.parse_args()
if args.mode=='prepare':prepare()
else:assert args.plan_sha256;apply(args.plan_sha256)
