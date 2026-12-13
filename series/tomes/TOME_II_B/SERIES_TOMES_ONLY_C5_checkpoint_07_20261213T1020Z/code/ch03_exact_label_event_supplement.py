#!/usr/bin/env python3
"""Prepare documentary exact-label imports; never edit a master or production file."""
from pathlib import Path
import csv,hashlib,io,json,re,collections
from datetime import datetime,timezone
ROOT=Path(__file__).resolve().parents[1]
P='CH03_EXACT_LABEL_EVENT_SUPPLEMENT_'
sha=lambda b:hashlib.sha256(b).hexdigest()
canon=lambda x:json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'))
def j(n):return json.loads((ROOT/n).read_text())
def t(n):
 with (ROOT/n).open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def tv(rows,fields=None):
 fields=fields or list(rows[0]);s=io.StringIO(newline='');w=csv.DictWriter(s,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows);return s.getvalue().encode()
def enc(row,fields):
 s=io.StringIO(newline='');csv.DictWriter(s,fieldnames=fields,delimiter='\t',lineterminator='\n').writerow(row);return s.getvalue().encode()
def expanded(p,depth=0):
 if depth>10 or not p.is_file():return ''
 s=p.read_text()
 def sub(m):
  name=m[1].strip();q=ROOT/name
  if not q.suffix:q=q.with_suffix('.tex')
  return m[0] if name.startswith('his/') or not q.is_file() else expanded(q,depth+1)
 return re.sub(r'\\(?:input|include|subfile)\{([^}]+)\}',sub,s)
def main():
 if not __debug__:raise RuntimeError('Optimized Python forbidden')
 masters=['INVENTORY.tsv','CHECK_EVENTS.tsv','LIBRARY_LINKS.tsv','records/INVENTORY_AMENDMENTS.jsonl']
 baseline={n:sha((ROOT/n).read_bytes()) for n in masters}
 assert baseline['INVENTORY.tsv']=='7ad79bfe4827a945d9841ccfff2dae38990fc90ec4318346f263e42503eac49c'
 assert baseline['CHECK_EVENTS.tsv']=='444b2ac0ed1e135cba3e5b051c5fec168a79eff0dbe48ba15a731bbfb3f8d2a7'
 inv=t('INVENTORY.tsv');ev=t('CHECK_EVENTS.tsv');by={e['event_id']:e for e in ev};assert len(by)==len(ev)==18479
 labels=set(re.findall(r'\\label\{([^}]+)\}',expanded(ROOT/'TOME.tex')))
 key=(ROOT.parent/'source/KEY.txt').read_text().strip();checked=collections.defaultdict(list)
 for e in ev:checked[e['statement_id'].strip()].append(e)
 missing=collections.defaultdict(list)
 for r in inv:
  lab=r['printed_label'].strip()
  if 'ours' not in r['credited_to'].lower() or not r['status'].lower().startswith('proved') or lab not in labels:continue
  es=checked[lab]+checked[r['row_id']]
  if not any((key and key in e['who']) or 'this run' in e['who'].lower() for e in es):missing[lab].append(r)
 assert sum(map(len,missing.values()))==58 and len(missing)==58
 binding={x['event_id']:x for x in t('records/CH03_SCOPED_APPLICATION_EVENT_BINDINGS_V2.tsv')}
 selected={}
 def event(labs,suffix,scope):
  eid='TOME-II-B-CH03-'+suffix;assert eid in by
  for lab in labs:
   assert lab in missing and lab not in selected
   selected[lab]={'event_id':eid,'scope':scope,'receipt_paths':by[eid]['record'].split(';')}
 event(['lem:ch03-torsion-translations'],'abelian-two-methods','The existing complete abelian-marking referee includes the torsion-translation proof; the conclusion concerns rational Chow translations, not merely cohomological invariance.')
 event(['lem:ch03-marked-augmentation'],'AB-prose','The A/B full-block referee explicitly checks the actual group-like Chow mark, ideal V and ambient bending (item1), and states that all lemmas were read. This supplies the marked-augmentation/propagation lemma; the unrelated abelian-method event is not used instead.')
 event(['ex:ch03-mixed-supertrace'],'AB-prose','Item3 of the full A/B referee explicitly checks the supertrace example rejecting semisimplicity of arbitrary mixed supergroup representations. This is the displayed End(Q^(1|1)) counterexample, not a proof of broader mixed reductivity.')
 event(['lem:ch03-rational-orbit-generation'],'AB-prose','The full A/B referee explicitly read the rational orbit proof; items4–5 retain the rational kernel, full coordinate superalgebra, fixed covariant lifts and rectangular tensor ideal. Arbitrary coefficient fields retain finite existence, with effectivity only under the exact presentation assumptions.')
 event(['ex:ch03-rational-contraction'],'AB-prose','Item4 explicitly checks the transcendental-coefficient example: no rational polynomial relation, but an extra relation over the coefficient field. It is the recorded negative control against replacing rational contraction by all coefficient-field relations.')
 event(['ex:ch03-controlled-sequence-values','ex:ch03-orbit-coordinate-counts','lem:ch03-connected-excess-bundle','ex:ch03-three-matching-gram','ex:ch03-fermat-character-control'],'literal-exposed-review','The exact label occurs among the individually read ten clauses of CH03_LITERAL_SCOPE_REVIEW.json: its full displayed proof/calculation and stated limitations were reviewed. Inspected controls are not claimed rerun; no Chow-group computation is inferred.')
 event(['lem:ch03-incidence-scalars','ex:ch03-incidence-divisor-square'],'incidence-worker','The separately saved finite six-operation proof and comparison establish the exact scalar read-off/divisor-square computation at generic End_Hdg(T)=Q scope. Later fixed-exterior and rational-quadratic extensions remain separately checked statements, not retroactive enlargement of this event.')
 event(['lem:external-parity-cancellation','ex:parity-trace-zero-control'],'mixed-parity-route','The recorded projective-injective mixed/parity derivation includes the external-parity cancellation and the induced GL(1|1) trace control. Algebraic availability of parity remains an explicit premise; no reductivity of arbitrary supergroup representations is asserted.')
 event(['lem:ch03-even-dimension-threshold'],'geometric-prose','The bounded referee read the complete connected regular-surface fragment, including the pure-even finite-dimensional-motive threshold. Kimura finite-dimensionality/nilpotence is essential; realization dimension alone is not used as a vanishing proof.')
 event(['lem:ch03-k3-fixed-exterior-specialization','lem:ch03-pointwise-fourfold-retraction'],'CONSOL-extension-primary-comparison','The later full extension derivation and primary comparison explicitly prove these two lemmas at the smooth irreducible family and pointwise actual-incidence hypotheses. The finite controls remain diagnostic, not a separate geometry proof.')
 ks=[lab for lab in missing if any(lab.startswith(x) for x in ['conditional:ch03-kuga-satake-','prop:ch03-ks-','lem:ch03-ks-','rem:ch03-ks-']) and lab not in selected and not any(x in lab for x in ['geometric','nonzero-amplification','independent-coefficient','graded-orthogonal','explicit-primitive'])]
 ks=[l for l in ks if l not in {'prop:ch03-ks-explicit-primitive-compression'}]
 # The old generic-recovery statement has one differently prefixed lemma.
 ks.append('prop:ch03-full-clifford-generation')
 ks=list(dict.fromkeys(ks))
 expected_ks=['conditional:ch03-kuga-satake-recovery','prop:ch03-ks-surface-input','rem:ch03-ks-poincare-degree-adjustment','lem:ch03-ks-full-multiplication','lem:ch03-ks-generic-group','lem:ch03-ks-spin-width','lem:ch03-ks-vector-multiplicity','prop:ch03-full-clifford-generation','lem:ch03-ks-analytic-hilbert','lem:ch03-ks-flat-cycle-class','prop:ch03-ks-analytic-specialization','lem:ch03-ks-local-families','prop:ch03-ks-primitive-specialization','lem:ch03-ks-transcendental-restriction','prop:ch03-ks-quadratic-data','rem:ch03-ks-trace-dual-descent','rem:ch03-ks-domain-normalization','conditional:ch03-kuga-satake-specialization','conditional:ch03-kuga-satake-all-degrees']
 assert set(ks)==set(expected_ks),(ks,expected_ks)
 kr='records/CH03_CONDITIONAL_KS_BIVARIANT_FINAL_RECEIPT.json';k=j(kr)
 for lab in expected_ks:
  selected[lab]={'event_id':None,'receipt_paths':[kr,'records/derivations/ch03_conditional_ks_bivariant_exposed_referee.md','records/CH03_KS_EXPOSED_RECONSTRUCTION_RECEIPT.json','records/CH03_KS_HYPOTHESIS_REVIEW.md','records/CH03_KS_ROOT_INTEGRATION.json'],'actor':k['actor']+'; '+k['model']+'; TOME_II_B','date':k['saved_utc'][:10],'original_time':k['saved_utc'],'exposure':k['chronology'],'scope':'The saved19:15 exposed final referee read actual chapter1–1155 and accepted every printed conditional implication; its C1–C5 crosswalk names the width, multiplicity, Hilbert/family and special-data clauses. The full exposed reconstruction and root1115-line reading are additional evidence. The earlier limited/strict freezes remain incomplete at their original timestamps. Initial actual cycle/cover existence, unconditional KS and a Chow-motive retraction are not asserted.'}
 trace='rem:ch03-ks-trace-dual-descent';tr='records/CH03_KS_TRACE_ALTERNATIVE_ROOT_INTEGRATION.json';tj=j(tr)
 selected[trace].update(receipt_paths=[tr,'records/derivations/ch03_ks_trace_descent_alternative.tex',kr,'records/CH03_CONDITIONAL_KS_POSTCOMPARISON_CONTROLS.json'],actor=tj['actor']+'; '+tj['control_output']['model'],date=tj['at_utc'][:10],original_time=tj['at_utc'],exposure=tj['type']+'; '+tj['control_output']['phase'],scope='The exact19:13:46 root full-proof comparison accepts the separate trace-dual/Galois descent: all conjugates are first Hodge, signed roots and both slots are retained, and coefficient trace descends the exact target. This is explicitly post-comparison and does not prove initial-cycle existence.')
 mr='records/CH03_MORETTI_ROOT_FRAGMENT_READ_09.json';m=j(mr)
 selected['lem:ch03-incidence-divisor-diagonal']={'event_id':None,'receipt_paths':[mr,'records/derivations/ch03_moretti_incidence_statement_first.md','records/derivations/ch03_moretti_incidence_source_comparison.md','records/CH03_MORETTI_PRIMARY_RECEIPTS.json'],'actor':m['who'],'date':m['read_utc'][:10],'original_time':m['read_utc'],'exposure':m['exposure'],'scope':'The18:50 full306-line Moretti-fragment root referee explicitly lists the integral divisor diagonal and its rational/projective/Picard-one/normalization hypotheses. The existing inventory event for the separate Floccari–Fu extension is not used as proof of this lemma; its exact Moretti receipts supply the missing binding.'}
 event(['lem:ch03-surface-trace-surjectivity','prop:ch03-surface-quot-theory','lem:ch03-surface-fixed-map','lem:ch03-surface-rank-one-family','lem:ch03-surface-point-obstruction','lem:ch03-surface-relative-pullback','lem:ch03-surface-low-excess'],'POST14-obstruction','The existing separate local obstruction reconstruction and bounded primary applicability audit cover this exact actual-family map/bundle/relative-triangle clause at the finite-presentation and base-flat hypotheses. The global degree/Albanese/Chow/motivic conclusions remain OPEN.')
 event(['lem:ch03-surface-canonical-sign','prop:ch03-surface-auxiliary-fiber','lem:ch03-surface-positive-pairing'],'CONSOL-surface-exposed-draft','The original complete exposed reconstruction includes this local canonical-sign/auxiliary-fibre/lattice-pairing proof; subsequent individual local-scope acceptance is separately recorded in the root19-formal/31-clause review. This binding does not turn the unsuccessful independent global attempts into a main-theorem proof.')
 for lab in ['lem:ch03-surface-canonical-sign','prop:ch03-surface-auxiliary-fiber','lem:ch03-surface-positive-pairing']:
  selected[lab]['receipt_paths']+=['records/CH03_ROOT_FOLLOWON_AND_KNOWN_IDENTITY_REVIEW.json','records/CH03_PENDING_FINDINGS_AND_DELTA_ROOT_REVIEW.json']
 event(['prop:ch03-surface-chow-universality'],'POST14-marked-output','The separate local marked two-output reconstruction and root comparison close only the named-class/structural-projection Chow-valued consequence. They do not prove global coefficient nonvanishing or an arbitrary-output/arbitrary-bundle theorem.')
 event(['lem:ch03-ks-nonzero-amplification','lem:ch03-ks-independent-coefficient-matrices','lem:ch03-ks-graded-orthogonal-covariants','cor:ch03-ks-saturated-cycle-targets','prop:ch03-ks-explicit-primitive-compression'],'POST14-ks-supplement','The saved full-saturation supplement explicitly proves this auxiliary/conditional clause with its full multiplicities and exact nonzero/representation/compression hypotheses. The complete proof is the evidence; finite controls alone are not substituted for it. Initial actual-cycle existence remains a premise where required.')
 event(['lem:ch03-ks-geometric-constancy','thm:ch03-ks-geometric-hilbert-baire','lem:ch03-ks-geometric-generic-group','thm:ch03-ks-geometric-global-primitive','cor:ch03-ks-geometric-every-prescribed-target'],'POST14-geometry','The recorded geometric addendum contains the full proof of this exact one of six declarations, including the separately integrated sixth prescribed-target deduction. Multiplicities, full flat class and componentwise very-general actual-cycle premise are retained as applicable.')
 assert set(selected)==set(missing),(set(missing)-set(selected),set(selected)-set(missing))
 fields=list(ev[0]);new=[];cross=[];unresolved=[]
 for lab,rs in missing.items():
  d=selected[lab];eid=d['event_id'];src=by[eid] if eid else None
  paths=list(dict.fromkeys(d['receipt_paths']));assert all((ROOT/p).is_file() for p in paths)
  hashes={p:sha((ROOT/p).read_bytes()) for p in paths}
  currentchecks={r['row_id']:json.loads(r['checks']) for r in rs};currentids=list(dict.fromkeys(e for x in currentchecks.values() for e in x.get('current_run_events',[])))
  if src:
   who=src['who'];date=src['date'];orig={'event':src};scope0=binding.get(eid,{})
   priorbinding=('exact current event primary' if src['statement_id']==lab else 'approved V2 event secondary scope' if lab in scope0.get('additional_scoped_labels','').split(';') else 'exact proof subclause in the existing full-review receipt; absent from prior grouped-label list')
  else:
   who=d['actor'];date=d['date'];orig={'actor':d['actor'],'date':d['date'],'original_receipt_time':d['original_time'],'exposure':d['exposure']};priorbinding='checked proof receipt already linked by inventory; no qualifying exact-label event previously indexed'
  assert 'TOME_II_B' in who and 'Astra' in who
  newid='TOME-II-B-CH03-EXACT-LABEL-'+sha(lab.encode())[:18];assert newid not in by
  status=rs[0]['status'];assert all(r['status']==status for r in rs)
  out='Documentary per-label import of existing checked evidence; no new mathematical check. Exact bound statement '+lab+': '+status+'. '+d['scope']+' Original actor/model/date/exposure and underlying outcomes are preserved in provenance and the unchanged source receipts.'
  e={'event_id':newid,'statement_id':lab,'date':date,'who':who+'; documentary per-label import by /root/inventory; no new mathematical check','type':'documentary exact-label binding of existing mathematical check/receipt; no new mathematical check','outcome':out,'record':';'.join(paths),'provenance':canon({'documentary_import_only':True,'new_mathematical_check':False,'new_primary_opening':False,'original_event_ids':[eid] if eid else [],'original_evidence':orig,'receipt_hashes':hashes,'current_inventory_row_ids':[r['row_id'] for r in rs],'existing_inventory_checks':currentchecks,'binding_basis':priorbinding,'exact_scope_rationale':d['scope'],'four_global_surface_proposals_remain_open':True,'import_actor':'/root/inventory; GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed; no override; no human review'}),'source_ids':';'.join(dict.fromkeys(r['source_id'] for r in rs))}
  new.append(e)
  cross.append({'printed_label':lab,'inventory_row_ids':';'.join(r['row_id'] for r in rs),'statement_sha256s':';'.join(sha(r['statement'].encode()) for r in rs),'current_mathematical_status':status,'proposed_event_id':newid,'selected_original_event_ids':canon([eid] if eid else []),'existing_inventory_event_ids':canon(currentids),'existing_inventory_check_field_preserved':canon(currentchecks),'selected_existing_receipts':';'.join(paths),'receipt_hashes':canon(hashes),'binding_basis':priorbinding,'original_actor_and_settings':who,'original_date':date,'scope_rationale':d['scope'],'underlying_event_or_receipt_provenance':canon(orig),'new_mathematical_check':'false','remaining_evidence_gap':'none identified at the recorded bounded scope; global main-theorem gates unchanged'})
 assert len(new)==len({e['statement_id'] for e in new})==58
 after=ev+new
 pending=[]
 for lab,rs in missing.items():
  for r in rs:
   es=[e for e in after if e['statement_id'] in [lab,r['row_id']]]
   if not any((key and key in e['who']) or 'this run' in e['who'].lower() for e in es):pending.append(r['row_id'])
 assert not pending
 outputs={P+'EVENTS.tsv':tv(new,fields),P+'CROSSWALK.tsv':tv(cross)}
 outpaths={n:{'path':'records/'+n,'sha256':sha(b)} for n,b in outputs.items()}
 ec=(ROOT/'CHECK_EVENTS.tsv').read_bytes()+b''.join(enc(e,fields) for e in new)
 receipt={'created_utc':datetime.now(timezone.utc).isoformat(),'actor':'/root/inventory; GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed; no override; no human review','operation':'read-only exact-label reconciliation and append-only proposal','master_mutations':0,'production_mutations':0,'baseline_hashes':baseline,'baseline_inventory_rows':len(inv),'baseline_event_rows':len(ev),'checker_source':'../source/tools/tome_done.py','checker_source_sha256':sha((ROOT.parent/'source/tools/tome_done.py').read_bytes()),'checker_log':'logs/tome_done_ch03_admission_source_root.txt','checker_log_sha256':sha((ROOT/'logs/tome_done_ch03_admission_source_root.txt').read_bytes()),'missing_proved_own_occurrences':58,'distinct_missing_labels':58,'proposed_documentary_imports':58,'from_existing_mathematical_event':sum(bool(d['event_id']) for d in selected.values()),'from_existing_checked_receipt_not_yet_event_indexed':sum(not d['event_id'] for d in selected.values()),'unresolved_evidence_labels':unresolved,'simulated_remaining_exact_label_event_gaps':pending,'future_event_rows_if_approved':len(after),'expected_event_hash_after_append':sha(ec),'original_event_bytes_preserved':len((ROOT/'CHECK_EVENTS.tsv').read_bytes()),'outputs':outpaths,'program_sha256':sha(Path(__file__).read_bytes()),'read_scope':'Current58 exact missing inventory statements/status/check fields; applicable V2 event scopes and original receipts. A/B complete referee, KS complete exposed referee/root integration/C1–C5 crosswalk/trace alternative, Moretti full-fragment root receipt, and already reviewed scoped event records were reopened. No primary paper or new mathematical proof was checked in preparing this import.','limits':['This simulates only the exact-label event predicate against the proposed rows; it does not claim an executed full checker pass after mutation.','The seven proof-anchor findings belong to the separate root production repair.','Four global surface proposals remain OPEN; existing strict failures and exposed audits remain distinct.','No inventory check field, prior event, V1/V2 packet or production file is changed.','Original per-label check receipt dates/actors/settings/exposure are preserved; preparation time is not a new check time.']}
 outputs[P+'RECEIPT.json']=(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n').encode()
 report='# Chapter3 exact-label event supplement\n\nPrepared as an append-only proposal; no master or production mutation.\n\nThe checker reports58 proved-own occurrences, and these are58 distinct printed labels. The proposal adds58 documentary exact-label imports:38 bind existing mathematical check events to their exact clauses;20 import already linked checked receipts that did not yet have a qualifying exact-label event (19 earlier conditional-KS declarations and the Moretti divisor-diagonal lemma). No event is a new mathematical check.\n\nThe three A/B examples absent from the earlier secondary-label table are explicitly covered by the saved complete A/B referee, items3–5. The marked augmentation is covered by its item1 and all-lemma read scope. The older KS receipt explicitly records the full1155-line exposed referee and its C1–C5 local clause closures, while retaining the incompleteness of earlier first freezes. The trace alternative uses its own19:13 root comparison. The Moretti divisor diagonal uses the explicit18:50 full-fragment root check, not the unrelated Floccari–Fu group event.\n\nEvery exact label has a full row-specific crosswalk to current status, existing inventory checks, actual source event/receipt, actor/date/model/exposure, receipt hash and applicability rationale. The four global surface statements remain OPEN. The scoped simulation has zero remaining event-label gaps after the proposed append; the separate proof-anchor repair and full checker/build remain root-owned.\n'
 assert receipt['from_existing_mathematical_event']==38 and receipt['from_existing_checked_receipt_not_yet_event_indexed']==20
 outputs[P+'REPORT.md']=report.encode()
 for n,b in outputs.items():assert not (ROOT/'records'/n).exists(),n
 assert all(sha((ROOT/n).read_bytes())==h for n,h in baseline.items())
 for n,b in outputs.items():
  with (ROOT/'records'/n).open('xb') as f:f.write(b)
 print(json.dumps({'receipt':'records/'+P+'RECEIPT.json','receipt_sha256':sha(outputs[P+'RECEIPT.json']),'outputs':outpaths,'counts':{k:receipt[k] for k in ['missing_proved_own_occurrences','distinct_missing_labels','proposed_documentary_imports','from_existing_mathematical_event','from_existing_checked_receipt_not_yet_event_indexed','future_event_rows_if_approved']},'master_mutations':0,'unresolved_evidence_labels':unresolved},indent=2))
if __name__=='__main__':main()
