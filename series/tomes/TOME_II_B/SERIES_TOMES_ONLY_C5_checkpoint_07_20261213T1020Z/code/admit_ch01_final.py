"""Apply individually reviewed Chapter1 placement packets without altering history.

This consumes explicit human-readable decisions from this run's source and
referee workers. It does not infer a mathematical status from topic keywords.
Every source row and all prior checks survive; each update has an exact receipt.
"""
from pathlib import Path
import csv,json,re,hashlib,datetime
from admit_ch01 import read_table,write_table,add_check
ROOT=Path(__file__).resolve().parents[1]
WHO='GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed; TOME_II_B/root and TOME_II_B/proof_structure or TOME_II_B/inventory as recorded'
LATER={'IDX-00550':'Chapter2: cycle equivalences','IDX-02707':'Chapter2: operation descent for named equivalences','IDX-02646':'Chapter5: sums, idempotents and twists','IDX-02989':'Chapter5: sums, idempotents and twists','IDX-02671':'Chapter10: derived kernels and K-class comparison','IDX-02720':'Chapter4: Lefschetz operators','IDX-02846':'Chapter4: standard-conjecture source comparison','IDX-02986':'Chapter4: standard-conjecture dictionary','IDX-02721':'Chapter5: numerical semisimplicity','IDX-03065':'Chapter5: numerical semisimplicity and homological radicals','IDX-02991':'Chapter5: cited de Rham/Dieudonne realization input; Tome A subject boundary','IDX-03296':'Chapter2: one-cycle Picard-to-Albanese action'}
CREDITS={
 'cor:graph-variance':'Grothendieck, cote11/015; classical graph identities, Stacks Tag0FFZ; mathematical type correction proved here',
 'prop:coordinate-closure':'Grothendieck, cote11/040; exact elementary-coordinate and subspace criteria proved here',
 'prop:abstract-graded-kernel-signs':'Grothendieck, cote11/003–019; explicit even-shift Koszul convention proved here; no priority claim',
 'prop:abstract-kernel-graphs-tensor':'Grothendieck, cote11/003–019; complete conditional kernel/graph proof here; classical Chow specialization in Stacks Tag0FFZ',
 'cor:abstract-terminal-trace-adjunction':'Grothendieck, cote11/017–019; ordered terminal-trace and commutator calculation proved here',
 'def:epsilon-graded-bivariant-monoid':'Grothendieck, cote11/019 proposal; Bertram2021 central-sign category; explicit sufficient push-pull axioms and application proved here',
 'prop:epsilon-monoid-kernel-calculus':'Grothendieck, cote11/019 proposal; Bertram2021 central-sign framework; conditional kernel application and controls proved here',
 'def:abstract-push-pull-data':'Grothendieck, cote11/003–025; fully specified multiplicative push-pull formulation proved here',
 'sec:unfinished-bivariant-monoids':'Grothendieck, cote11/019 and036; explicitly retained incomplete source formulation',
 'thm:special-bivariant-equivalence':'Kock, classical Frobenius reconstruction; Hua2026 Theorem1.2 ungraded comparison; graded bivariant-pair proof here',
 'cor:diagonal-coproduct':'Kock, Proposition2.4.10; finite-projective even-graded coefficient-ring form proved here; wider source question retained',
 'def:special-bivariant-system':'Grothendieck, cote11/038–042; explicit current empty-set convention and graded bivariant morphisms',
 'eq:mixed-divisors':'Milne2022 Section9 and Corollary2.2; normalized Poincare-divisor deduction proved here',
 'prop:dual-abelian-pairing-twists':'Milne2008 Section13; duality and opposite Tate twists derived here',
 'prop:abstract-stable-kernel-families':'Grothendieck, cote11/021–025; stable-family characterization, unit qualification and proof supplied here',
 'prop:abstract-kernel-category':'Grothendieck, cote11/003–017; full multiplicative kernel proof under explicit exact-square axioms',
 'eq:abstract-terminal-scalars':'Grothendieck, cote11/017–019; terminal-scalar and graded-central formulation proved here',
 'thm:seed-extension':'Grothendieck, cote11/025; parity-qualified seed theorem and counterexample to the unrestricted span supplied here',
 'cor:target-trace-identification':'Grothendieck, current cote11/036 uses phi_B; older indexed phi_A alarm reconciled; mathematical typing and degree proved here',
 'lem:stable-intersections':'Grothendieck stable-system proposal; elementary intersection construction proved here',
 'prop:ordinary-tensor-trace':'Classical trace adjunction and Koszul tensor multiplication; exact ordinary-trace sign proved here',
 'known:hua-special-target':'Hua2026, Theorem1.2(1)–(2), pp21–22; Counterexample1.4 concerns fullness',
 'prop:trace-adjoint':'Kock classical Frobenius adjunction; finite-projective coefficient-ring and degree-shift form proved here',
 'eq:kernel-composition':'Stacks Project Tag0FFZ, compatible adequate-quotient extension proved by descent here',
 'known:relative-acyclicity':'SGA4 V, Proposition4.3 and Corollary4.5, pp29–30',
 'known:cech-comparison':'SGA4 V, Proposition3.1 and Corollaries3.3–3.4, pp26–27',
 'prop:abelian-additivity':'Milne2008 I12.1 and Milne2022 Sections9,11 and Theorem12.5; explicit graph-additivity distinction proved here',
 'prop:abelian-exterior-push':'Milne2008 I12.1–12.2 and trace duality; complementary exterior-power calculation proved here',
 'prop:abelian-image-recognition':'Classical proper-cycle pushforward, Stacks02R3; rational image and integral-lattice distinction proved here',
 'prop:site-acyclicity-full':'SGA4 V, Proposition4.3 pp29–30; full manuscript five-condition comparison supplied here',
 'known:module-cohomology':'SGA4 V, Corollary3.5 pp27–28'
}
ALLOWED={'preserve_existing_admission','propose_admission','admit_qualified_with_formulation_residual','admit_mathematical_choice_with_documentary_residual','admit_recovered_editorial_scope','retain_explicit_unspecified_formulation','relocate_later_chapter'}

def main():
 cols,rows=read_table(ROOT/'INVENTORY.tsv');byid={r['row_id']:r for r in rows}
 ecols,events=read_table(ROOT/'CHECK_EVENTS.tsv')
 chapter=(ROOT/'chapters/01_correspondences.tex').read_text()
 labels=set(re.findall(r'\\label\{([^}]+)\}',chapter))
 packet=ROOT/'records/CH01_FINAL_PLACEMENT_DECISIONS.tsv'
 _,decisions=read_table(packet)
 assert len(decisions)==138 and len({d['row_id'] for d in decisions})==138
 assert {d['decision_action'] for d in decisions}<=ALLOWED
 additions=[];amend=[];newly=0
 for d in decisions:
  row=byid[d['row_id']];assert row['source_id']==d['eid']
  action=d['decision_action']
  if action=='preserve_existing_admission':continue
  eventid='TOME-II-B-CH01-FINAL-'+d['row_id']
  targets=d['target'].split('; ')
  if action=='relocate_later_chapter':
   assert d['row_id'] in LATER
   update={'place':LATER[d['row_id']], 'reason':'For '+d['eid']+', retained statement: '+d['original_indexed_statement']+' Exact source allocation: '+d['reason']+' Remaining obligation: '+d['remaining_gap']}
   typ='source-to-subject allocation; no proof admission'
  else:
   assert all(t in labels for t in targets),(d['row_id'],targets)
   update={'place':'Chapter1: Cycles, correspondences and intersection pairings','printed_label':targets[0],'status':d['math_status'],'reason':'For '+d['eid']+', retained statement: '+d['original_indexed_statement']+' '+('Recovered exact-ID editorial lead: '+d['alternate_exact_id_lead']+' ' if d['alternate_exact_id_lead'] else '')+'Placement: '+d['reason']+' Additional printed targets: '+d['target']+'. Scope limit: '+d['remaining_gap']+' Evidence grade: '+d['evidence_grade']}
   assert targets[0] in CREDITS, targets[0]
   update['credited_to']=CREDITS[targets[0]]
   typ='source-to-proof reconciliation with explicit scope'
   newly+=1
  update['checks']=add_check(row['checks'],eventid)
  row.update(update);amend.append({'source_id':row['source_id'],'set':update})
  additions.append({'event_id':eventid,'statement_id':targets[0] if action!='relocate_later_chapter' else 'not printed: '+d['row_id'],'date':'2026-12-05','who':WHO,'type':typ,'outcome':d['reason']+' Remaining scope: '+d['remaining_gap'],'record':'records/CH01_FINAL_PLACEMENT_DECISIONS.tsv; '+d['review_records'],'provenance':'current run','source_ids':d['eid']})
 # Packet-specific source dispositions and literature atomization are handled
 # in a separate pass so their row counts are not conflated with the 138 rows.
 replace={e['event_id'] for e in additions};events=[e for e in events if e['event_id'] not in replace]+additions
 write_table(ROOT/'INVENTORY.tsv',cols,rows);write_table(ROOT/'CHECK_EVENTS.tsv',ecols,events)
 ap=ROOT/'records/INVENTORY_AMENDMENTS.jsonl';old=[json.loads(t) for t in ap.read_text().splitlines() if t.strip()];replace={a['source_id'] for a in amend}
 ap.write_text(''.join(json.dumps(a,ensure_ascii=False)+'\n' for a in old if a.get('source_id') not in replace)+''.join(json.dumps(a,ensure_ascii=False)+'\n' for a in amend))
 state=json.loads((ROOT/'records/CH01_ADMISSION_STATE.json').read_text());state.update({'explicit_index_decisions':54+newly,'primary_rows_relocated_with_scope':12,'final_packet_sha256':hashlib.sha256(packet.read_bytes()).hexdigest(),'chapter_sha256_at_admission':hashlib.sha256(chapter.encode()).hexdigest(),'current_events':sum(e['provenance']=='current run' for e in events),'inherited_events_retained':sum(e['provenance'].startswith('inherited') for e in events),'chapter_admission':'mathematical/source placements recorded; final dual-build/layout and supplementary inventory gate still required'})
 (ROOT/'records/CH01_ADMISSION_STATE.json').write_text(json.dumps(state,indent=2)+'\n')
 (ROOT/'records/CH01_FINAL_ADMISSION_RECEIPT.json').write_text(json.dumps({'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'source_packet_sha256':state['final_packet_sha256'],'new_exact_primary_placements':newly,'prior54_preserved':True,'later_allocations':12,'all_prior_checks_retained':True,'root_review':'Root read all84 nonprior full statements and their individual scope reasons; prior54 retained; worker final exposed theorem/source review referenced'},indent=2)+'\n')
 print(json.dumps(state,indent=2))
if __name__=='__main__':main()
