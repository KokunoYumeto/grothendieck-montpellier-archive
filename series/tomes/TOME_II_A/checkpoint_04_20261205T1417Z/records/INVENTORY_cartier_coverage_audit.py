#!/usr/bin/env python3
"""Bounded scope comparison of provisional Chapter12 routes and prior statements."""
import csv
import json
from pathlib import Path
csv.field_size_limit(10**9)
OUT=Path(__file__).resolve().parent
ROWS=list(csv.DictReader((OUT.parent/'INVENTORY.tsv').open(),delimiter='\t'))
BYID={r['source_id']:r for r in ROWS}
SPECS={
'E:DOSSIER_CRISTAUX_DESCENTES:SA15-341':('03','Frobenius, Cartier descent and crystalline realizations','The item asserts full unit-Frobenius stratifications and ordinary abelian p-torsion structure, beyond the curve cohomology and trace statement in Chapter12.'),
'E:POLISH_CRISTAUX:lem:cohom':('09','Theta systems and Frobenius ranks','Divisor cohomology on a product surface, the sF map, and stable-rank subtraction are not stated in Chapter12; duality is only an input.'),
'E:POLISH_CRISTAUX:lem:pfaffian':('10','Nonordinary theta monodromy','The classification of forty exceptional tensor parameters and a three-block decomposition is distinct from the scalar Pfaffian normalization.'),
'E:POLISH_CRISTAUX:thm:birational':('10','Nonordinary theta monodromy','Birationality and codimension for an odd-prime theta radical map are not claims of Chapter12.'),
'E:RESEARCH_SA15:auto:A_monodromy:3502a4b6e144':('10','Nonordinary theta monodromy','This certificate record treats supersingular-product monodromy and F8 witnesses, not the quotient-pairing calculation.'),
'E:RESEARCH_SA15:cor:abstract-Pfaffian-common-incidence':('10','Nonordinary theta monodromy','Reciprocal-contraction maximal ranks and a birational inverse are not the determinant-line normalization of Chapter12.'),
'E:RESEARCH_SA15:lem:DE-A3-ss-Frobenius-endomorphisms':('10','Nonordinary theta monodromy','The rank-two Frobenius pushforward bundle and its endomorphism-space dimensions are not covered by the rank-one quotient theta line.'),
'E:RESEARCH_SA15:lem:prime-five-exceptional-composition':('10','Nonordinary theta monodromy','The five-dimensional adjugate/composition identity and t^5+1 criterion concern specific theta tensors absent from Chapter12.'),
'E:RESEARCH_SA15:prop:abstract-birational-Pfaffian-height-two':('10','Nonordinary theta monodromy','The all-odd-dimension radical-map counterexample and base-support codimensions are distinct from the p-basis quotient pairing.')}
CREDIT={
'lem:c-trace-differential-basis':'EGA IV 0-IV 21.1.5–21.1.7; finite-type premise retained',
'thm:c-trace-cartier':'Cartier, Katz Theorem7.2, finite Hom/Tate duality and normalized Verdier comparison; exact coefficient scope checked in chapter',
'prop:c-trace-residue':'Finite-duality counit and ordered Koszul residue transitivity; explicit relative formula checked in chapter',
'prop:c-trace-derived-transpose':'Relative Serre duality and finite adjunction with normalized arbitrary base-change comparison',
'prop:c-trace-quotient-pairing':'Raynaud1982 §4.1 and Tong2010 Proposition1.2.1.1; arbitrary coefficient-ring formula and characteristic-two qualification checked here',
'prop:c-trace-pfaffian':'Standard Pfaffian construction; inherited normalization corrected by explicit coefficient and change-of-basis calculations',
'prop:c-trace-higher-boundaries':'Mehta–Srinivas1987 geometric antecedent; arbitrary coefficient-ring proof, ranks and sign checked here',
'thm:c-trace-curve-sequences':'Relative Cartier plus curve cohomology/base-change and relative top-differential vanishing; family formulation checked here',
'prop:c-trace-curve-transpose':'Cartier duality as recorded by Serre1958 and Oda1969 F,V kernels; normalized family signs checked here'}
routes=[];audit=[];decisions=[]
for eid,(key,title,why) in SPECS.items():
 r=BYID[eid]
 routes.append({'source_id':eid,'set':{'chapter_key':key,'place':title+' / exact statement placement pending','routing_status':'Chapter12 false topic match corrected; new subject route provisional','routing_reason':why}})
 audit.append({'source_id':eid,'inventory_row_id':r['row_id'],'library_number':r['library_number'],'scope_relation':'Not the Chapter12 statement; retain separately','chapter12_covered':'no','new_chapter_key':key,'printed_label':'','reason':why})
for r in ROWS:
 if '/work/book/c_cartier_trace_pairing.tex:' in r['source_id']:
  label=r['source_id'].split('.tex:',1)[1]
  assert label in CREDIT,label
  checks=json.loads(r['checks'])
  checks['current_writer_and_referee']='records/CARTIER_COVERAGE.tsv; records/CARTIER_REFEREE.md (accepted repaired revision and successor addendum)'
  checks['inventory_scope_comparison']='Original statement and setup compared with current same label: coefficient ring, relative twist, proper/smooth/noetherian family premises retained. This comparison is not another independent proof.'
  status='known, cited' if label=='lem:c-trace-differential-basis' else 'proved'
  decisions.append({'source_id':r['source_id'],'set':{'place':'Cartier trace, exact-form duality and curve Frobenius / '+label,'printed_label':label,'chapter_key':'12','routing_status':'source/current statement and setup matched','status':status,'current_run_status':'current writer and separate referee accepted; phase-limited proof independence recorded','checks':json.dumps(checks,ensure_ascii=False),'credited_to':CREDIT[label],'reason':'The same labelled prior statement and its surrounding hypotheses are covered by the accepted current Chapter12. '+CREDIT[label]+'. Existing writer/referee acceptance is recorded, without inventing an additional blind proof.'}})
  audit.append({'source_id':r['source_id'],'inventory_row_id':r['row_id'],'library_number':'','scope_relation':'Same prior mathematical statement with current repaired normalization and explicit hypotheses','chapter12_covered':'yes','new_chapter_key':'12','printed_label':label,'reason':CREDIT[label]})
 if r['source']=='idea' and r['source_labels'] in {'C-GM-05','C-GM-04'}:
  covered=r['source_labels']=='C-GM-05'
  why=('The complete idea and examples are present: normalized trace/residue/transpose, determinant and Pfaffian, nonreduced coordinate changes, twisted theta line and conic, exact-form duality, and the two elliptic ranks.' if covered else 'Only the coefficient-ring setup overlaps. Inverse-Cartier representatives, differential-operator matrices, rank-one p-curvature and logarithmic criteria require Chapter3; a scan177 overlap does not establish full coverage.')
  audit.append({'source_id':r['source_id'],'inventory_row_id':r['row_id'],'library_number':'','scope_relation':'Full idea covered, exact physical duplicate retained' if covered else 'Partial setup overlap only','chapter12_covered':'yes' if covered else 'no','new_chapter_key':'12' if covered else '03','printed_label':'sec:cartier-trace-pairing' if covered else '', 'reason':why})
  if covered:
   decisions.append({'source_id':r['source_id'],'set':{'place':'Cartier trace, exact-form duality and curve Frobenius','printed_label':'sec:cartier-trace-pairing','chapter_key':'12','routing_status':'complete idea and example list matched','status':'proved','current_run_status':'current chapter coverage matched; exact duplicate provenance retained','reason':why+' The two physical records are identical and retain separate source locations.','checks':'Current chapter statement/example coverage compared; writer/referee mathematical checks: CARTIER_COVERAGE.tsv and CARTIER_REFEREE.md. No additional blind proof is claimed.'}})
  else:
   routes.append({'source_id':r['source_id'],'set':{'chapter_key':'03','place':'Frobenius, Cartier descent and crystalline realizations / Cartier connections and p-curvature','routing_status':'separate idea scope; partial shared setup only','routing_reason':why}})
assert len(decisions)==11 and len(audit)==22
# The coordinator froze the mathematical chapter after the separate referee
# accepted the repairs. Register that already-completed review by its actual
# source ID and retain the phase-limited writer/statement-only scopes verbatim.
coverage=list(csv.DictReader((OUT/'CARTIER_COVERAGE.tsv').open(),delimiter='\t'))
proposals={x['source_id']:x for x in [json.loads(s) for s in (OUT/'INVENTORY_CARTIER_PROPOSALS.jsonl').read_text().splitlines()]}
assert len(coverage)==34
for c in coverage:
 r=BYID[c['source_id']]
 historical=json.loads(proposals[c['source_id']]['set']['checks'])
 historical['current_writer_check']=c['current_writer_check']
 historical['statement_only_reproof']=c['statement_only_reproof']
 historical['current_referee']='CARTIER_REFEREE.md: complete mathematical revision and successor addendum accepted; typesetting is a separate gate'
 historical['inventory_action']='Current scope/placement registered from the accepted writer coverage; no additional proof or source reopening asserted'
 corrected=c['source_result_id']=='C-TR:NONSMOOTH-TRACE'
 decisions.append({'source_id':c['source_id'],'set':{
  'place':'Cartier trace, exact-form duality and curve Frobenius / '+c['printed_labels'],
  'printed_label':c['printed_labels'],'chapter_key':'12','routing_status':'accepted source-ledger coverage in current chapter',
  'status':'false as stated; corrected statement proved' if corrected else 'proved',
  'current_run_status':'current writer and separate referee accepted; statement-only scope retained separately',
  'checks':json.dumps(historical,ensure_ascii=False),
  'credited_to':'Statement-specific classical and manuscript credit at '+c['printed_labels']+'; see INVENTORY_CARTIER_KNOWN_RESULTS.tsv and EXTERNAL_CT9_ATTRIBUTION.md',
  'reason':('The inherited nonsmooth wording is retained alongside the accepted correction in current_proposed_statement; the map on degree-minus-n cohomology exists without concentration.' if corrected else 'The source-ledger statement is covered at the listed labels in the accepted current chapter, with its source hypotheses and the current writer/referee scope recorded separately from inherited checks.')}})
assert len(decisions)==45
for name,data in [('INVENTORY_ROUTE_CORRECTIONS.jsonl',routes),('INVENTORY_CARTIER_ACCEPTED_DECISIONS.jsonl',decisions)]:
 (OUT/name).write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in data))
with (OUT/'INVENTORY_CARTIER_INDEX_AUDIT.tsv').open('w',newline='') as h:
 w=csv.DictWriter(h,fieldnames=list(audit[0]),delimiter='\t');w.writeheader();w.writerows(audit)
with (OUT/'INVENTORY_CARTIER_LIBRARY_LINKS.tsv').open('w',newline='') as h:
 csv.writer(h,delimiter='\t').writerow(['source_id','library_number','printed_label','reason'])
print({'false_index_routes_corrected':len(SPECS),'accepted_source_statement_and_idea_decisions':len(decisions),'coverage_audit_rows':len(audit),'established_indexed_library_equivalences':0})
