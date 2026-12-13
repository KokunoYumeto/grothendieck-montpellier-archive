#!/usr/bin/env python3
"""Join saved occurrence, known-input and current-proof proposals. Read-only masters."""
import csv,hashlib,json,os,re
from datetime import datetime,timezone
from pathlib import Path
B=Path(__file__).resolve().parents[1];R=B/'records';NOW=datetime.now(timezone.utc).isoformat()
MODEL='GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed; no override'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):
 with p.open()as f:return list(csv.DictReader(f,delimiter='\t'))
def canon(v):return json.dumps(v,ensure_ascii=False,sort_keys=True,separators=(',',':'))
def split(v):return [x.strip()for x in v.split(';')if x.strip()]
def uniq(xs):return list(dict.fromkeys(xs))
def write(name,data,fields=None):
 p=R/name;tmp=p.with_suffix(p.suffix+'.tmp')
 with tmp.open('w',newline='')as f:
  w=csv.DictWriter(f,fieldnames=fields or list(data[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(data)
 os.replace(tmp,p);return sha(p)
master_rows=rows(B/'INVENTORY.tsv');master={r['row_id']:r for r in master_rows}
event_rows=rows(B/'CHECK_EVENTS.tsv');existing_events={r['event_id']for r in event_rows}
master_hash=sha(B/'INVENTORY.tsv');event_hash=sha(B/'CHECK_EVENTS.tsv')
idx=rows(R/'CH03_INDEX_ADMISSION_PROPOSAL.tsv');formal=rows(R/'CH03_CURRENT_STATEMENT_CENSUS.tsv')
known=rows(R/'CH03_KNOWN_ATOM_ADMISSION_PROPOSAL.tsv');known_add=rows(R/'CH03_KNOWN_ADDITIONS_PROPOSED.tsv')
parts={r['family_id']:r for r in rows(R/'CH03_SCOPE_PART_DECISIONS.tsv')}
groups={r['evidence_group']:r for r in rows(R/'CH03_METHODS_AND_EVIDENCE.tsv')}
fields=list(master_rows[0]);efields=list(event_rows[0])
part_group={x:g for g,r in groups.items()for x in split(r['scope_families'])}

# These are the actual saved checks/reviews. The event is a faithful import of
# this bounded work, not an invented additional independent verifier.
EVENTS=[
 ('A-first-comparison','AB','/root/proof_structure','statement-first derivation and post-source comparison','records/derivations/ch03_theorem_a_statement_first.md;records/derivations/ch03_theorems_ab_comparison.md','The exact rational scalar-form/covariant finite criterion and both implications are proved; imported pure tensor theorems retain their primary-source scopes.'),
 ('A-separate-check','AB','/root/bivariant_reproof','separate same-model statement-first derivation and comparison','records/CH03_THEOREM_A_BIVARIANT_FIRST_SAVE.json;records/CH03_THEOREM_A_BIVARIANT_COMPARISON.json;records/CH03_THEOREM_A_BIVARIANT_CHECKS.json','Canonical A and exact lifting confirmed after separate frozen attempt; no substantive gap. Same model, not an independent model family or human review.'),
 ('B-first-comparison','AB','/root/proof_structure','statement-first derivation and post-source comparison','records/derivations/ch03_theorem_b_statement_first.md;records/derivations/ch03_theorems_ab_comparison.md;records/CH03_THEOREM_B_EXACT_CONTROLS.json','The rational-table degree, odd-variable encoding and arity bounds are proved with all stated coefficient restrictions.'),
 ('B-separate-check','AB','/root/bivariant_reproof','separate same-model statement-first derivation and comparison','records/CH03_THEOREM_B_BIVARIANT_FIRST_SAVE.json;records/CH03_THEOREM_B_BIVARIANT_IMPORT_COMPARISON.json;records/CH03_THEOREM_B_BIVARIANT_CHECKS.json','Bounded acceptance of B, with exposure to A retained; no arbitrary-field effective coefficient oracle is inferred.'),
 ('AB-prose','AB','/root','exposed full mathematical prose review','records/CH03_AB_ROOT_EXPOSED_REFEREE.md','Complete A/B block accepted at its exact rational/coefficient scopes, including both lifts, exterior module markers and homogenization/dehomogenization; not a new blind reproof.'),
 ('graph-matrix-root','graph','/root','saved derivation, exact controls and exposed source comparison','records/CH03_ROOT_GEOMETRIC_AND_EARLIER_REVIEW.json;records/CH03_GRAPH_PAIR_EXACT_CONTROLS.json;records/CH03_EXPLICIT_MATRIX_CONTROLS.json','Graph, ambient contraction, explicit coefficient matrices and pairing dimensions accepted at the recorded snapshot. Root matrix-proof exposure before its save is disclosed.'),
 ('matrix-separate','graph','/root/inventory','separate statement-first derivation and comparison','records/CH03_MATRIX_FERMAT_SEPARATE_FIRST_SAVE.json;records/CH03_MATRIX_FERMAT_SEPARATE_COMPARISON.json;records/CH03_MATRIX_FERMAT_SEPARATE_CHECKS.json','Full ambient-matrix proof frozen before the target proof read, then compared; no restricted tautological perfect pairing assumed.'),
 ('geometric-first-comparison','geometric','/root/bivariant_reproof','statement-first geometric derivation and post-source comparison','records/CH03_GEOMETRIC_BIVARIANT_FIRST_SAVE.json;records/CH03_GEOMETRIC_BIVARIANT_COMPARISON.json;records/CH03_GEOMETRIC_BIVARIANT_CHECKS.json','Curve and regular-surface criteria proved with the recorded known prerequisites; distinct Jacobian and Kimura routes retained.'),
 ('geometric-prose','geometric','/root/bivariant_reproof','bounded exposed mathematical prose referee','records/CH03_GEOMETRIC_PROSE_BIVARIANT_REFEREE.json;records/derivations/ch03_geometric_prose_bivariant_referee.md','Full geometric fragment accepted after explicit connected-surface qualifier repair; nine positive/three negative complementary controls, not arbitrary Chow computation.'),
 ('abelian-two-methods','abelian','/root/proof_structure','bounded exposed mathematical prose referee','records/CH03_ABELIAN_EXPOSED_REFEREE.md;records/CH03_ROOT_GEOMETRIC_AND_EARLIER_REVIEW.json','Abelian marking classification accepted with Pic0 polynomial-log scaling and primitive Fourier-weight proofs, arbitrary-characteristic GRR transfer and torsion translation.'),
 ('quotient-C','C','/root/proof_structure','statement-first derivation, source comparison and exposed prose review','records/CH03_QUOTIENT_ALBANESE_PRIMARY_RECEIPTS.json;records/derivations/ch03_quotient_albanese_statement_first.md;records/derivations/ch03_quotient_albanese_comparison.md;records/CH03_ABELIAN_EXPOSED_REFEREE.md','Exact quotient actual-mark/rational-Albanese torsor statement proved; known quotient mechanism credited. The independent norm and invariant-sum methods are both retained.'),
 ('quotient-norm-root','C','/root','separate algebraic method and exact known-source check','records/research/CH03_C_NORM_PRIMARY_RECEIPT.json;records/CH03_QUOTIENT_ALBANESE_ROOT_RERUN.json','Picard norm identifies the invariant summand; reduced Picard and all-characteristic isogeny scopes kept. Exact control rerun belongs to root.'),
 ('pure-even-route','even','/root/proof_structure','statement-first derivation and primary/source comparison','records/CH03_EARLIER_PRIMARY_RECEIPTS.json;records/derivations/ch03_pure_even_statement_first.md;records/derivations/ch03_pure_even_primary_comparison.md;records/CH03_EARLIER_ROUTES_EXACT_CONTROLS.json','Distinct pure-even full-motive route accepted; ordinary reductive invariants, inverse pairings and Tate-line weights retained. Known finite-field parity/minimal-rectangle theorems are cited separately.'),
 ('mixed-parity-route','mixed','/root/bivariant_reproof','statement-first derivation, exact controls and source comparison','records/CH03_PARITY_MIXED_BIVARIANT_FIRST_SAVE.json;records/CH03_PARITY_MIXED_BIVARIANT_COMPARISON_PRIMARY.json;records/CH03_PARITY_MIXED_BIVARIANT_CHECKS.json;records/CH03_PARITY_MIXED_FINAL_SECTION.json','Three exact projective-mixed/parity/Weil statements accepted;18positive5negative controls. Prior generic category exposure retained, no blanket supergroup reductivity.'),
 ('K3-product-prose','K3products','/root/bivariant_reproof','bounded exposed mathematical prose referee','records/CH03_K3_PRODUCTS_BIVARIANT_REFEREE.json;records/CH03_PRODUCT_PARITY_SPAN_CHECKS.json;records/CH03_PARITY_DERIVATION_CONTROL.json','Exact K3 equivalences and unconditional ranges, product stability and narrow-parity obstruction accepted. General K3 vanishing remains open.'),
 ('Fermat-separate-application','Fermat','/root/inventory','separate saved application derivation and source comparison','records/CH03_MATRIX_FERMAT_SEPARATE_FIRST_SAVE.json;records/CH03_MATRIX_FERMAT_SEPARATE_COMPARISON.json;records/CH03_ROOT_EXTRA_PRIMARY_RECEIPTS.json','The specified known Fermat result has a separately checked Bloch/Beauville application; half odd projection3Sigma, not full pushforward3Sigma. Existing literature priority retained.'),
 ('higher-known-scope','higher','/root/proof_structure','bounded primary-source matching and known consequence proof','records/CH03_HIGHER_DIAGONAL_PRIMARY_RECEIPTS.json;records/CH03_HIGHER_DIAGONAL_SOURCE_STATUS.md','Exact higher diagonal scopes matched. Voisin2015 Section3 unaffected; Section5 incomplete universal-cycle route recorded; NOY supplies the separate specific Hilbert-K3 replacement.'),
 ('critical-retraction-worker','nilpotence','/root/proof_structure','statement-first formal derivation and source comparison','records/CH03_NILPOTENCE_FAMILY_PRIMARY_RECEIPTS.json;records/derivations/ch03_critical_retraction_statement_first.md;records/derivations/ch03_critical_retraction_source_comparison.md','Critical projector and nilpotent-error retraction proved conditionally; zero critical partial trace is not a vanishing proof.'),
 ('critical-retraction-root','nilpotence','/root','separate bounded derivation and exposed prose review','records/CH03_CRITICAL_RETRACTION_ROOT_PRECOMPARISON.json;records/CH03_CRITICAL_RETRACTION_EXACT_CONTROLS.json;records/CH03_ROOT_POST08_REVIEW.json','Exact critical and actual retraction prose accepted; no assumption that compression of a nilpotent is nilpotent.'),
 ('Kummer-root','Kummer','/root','saved independent attempt and exact controls','records/CH03_KUMMER_ROOT_FIRST_SAVE.json;records/CH03_KUMMER_PROSE_FIRST_SAVE.json;records/CH03_KUMMER_EXACT_CONTROLS.json;records/CH03_ROOT_POST08_REVIEW.json','Product Kummer decomposition with corrected inverse errors and two exterior-five proofs; rank-one quartic bounds distinguished; false product-automorphism sentence corrected.'),
 ('Kummer-prose','Kummer','/root/bivariant_reproof','bounded exposed mathematical prose referee','records/CH03_KUMMER_EXAMPLES_BIVARIANT_REFEREE.json;records/derivations/ch03_kummer_examples_bivariant_referee.md','Complete207-line snapshot accepted; Gu exact known family/H2-isometry scopes matched; root17positive2negative controls inspected, not independently rerun.'),
 ('incidence-root','incidence','/root','separate statement-first attempt and exposed comparison','records/CH03_INCIDENCE_ROOT_FIRST_SAVE.json;records/CH03_ROOT_POST08_REVIEW.json','Corrected finite incidence scalarity/nonvanishing accepted at its stated generic Hodge scope; full family/lattice extension remains separate.'),
 ('incidence-worker','incidence','/root/bivariant_reproof','separate statement-first attempt and source comparison','records/CH03_INCIDENCE_BIVARIANT_FIRST_SAVE.json;records/CH03_INCIDENCE_COMPARISON_PRIMARY.json;records/CH03_INCIDENCE_BIVARIANT_CHECKS.json','Finite six-operation theorem accepted with incidence coefficient-2, cusp correction and14positive6negative controls. No main FF theorem refutation or full family proof claimed.'),
 ('literal-root','literal','/root','saved definitions-first calculation and finite exact controls','records/CH03_LITERAL_ROOT_FIRST_SAVE.json;records/CH03_LITERAL_EXACT_CONTROLS.json;records/CH03_ROOT_POST08_REVIEW.json','Equality loci, Gram eigenvalues, L values, P counts, F19 character sum, excess bundle and explicit source corrections proved at the recorded scopes.'),
 ('literal-exposed-review','literal','/root/inventory','bounded exposed mathematical/source-clause review','records/CH03_LITERAL_SCOPE_REVIEW.json','All eight displayed literal proofs/calculations plus subset and composition paragraphs accepted; prior source exposure disclosed, preserved controls inspected without rerun.'),
 ('young-normalization','Young','/root/proof_structure and /root','exact group-algebra/source correction and printed proof review','records/CH03_LZ_YOUNG_NORMALIZATION_CHECK.json;records/derivations/ch03_lz_young_normalization_source_correction.md;records/CH03_LITERAL_SCOPE_REVIEW.json','Y_(2,2)^2=12Y, nonzero; source denominators16/576 rejected; full unnormalized tensor-kernel theorem unchanged.'),
 ('quot-middle-local','quotlocal','/root/proof_structure and /root','definitions-first conditional local calculation and exposed root check','records/research/CH03_QUOT_COEFFICIENT_FIRST_SAVE.json;records/derivations/ch03_quot_coefficient_statement_first.md;records/CH03_QUOT_MIDDLE_EXACT_CONTROLS.json;records/CH03_ROOT_POST08_REVIEW.json','Conditional extracted length-two coefficient6 per order and12 total accepted;14positive6negative controls. Not validation of virtual class, localization, universality or the global Bloch theorem.'),
 ('hua-spink-scope','HuaSpink','/root/inventory and /root','bounded primary-source scope matching and source correction','records/CH03_EXTRA_PRIMARY_RECEIPTS.json;records/CH03_ROOT_EXTRA_PRIMARY_RECEIPTS.json;records/CH03_SPINK_BOUNDARY_CONTROL.json','Hua formal ungraded antecedents, graded geometric extension and Spink fixed-m theorem distinguished; no-relation boundary corrected.'),
 ('editorial-occurrences','editorial','/root/inventory','editorial and documentary occurrence reconciliation','records/research/CH03_N01_N14_CURRENT_AUDIT.tsv;records/CH03_N_EDITORIAL_REPAIR_RECEIPT.json;records/research/CH03_N_DOCUMENTARY_MANIFEST.tsv','N01-N14 and blank/cancelled fragments individually disposed; no mathematical reproof event is inferred from editorial repair.')]
proposed_events=[];events_by_group={}
for short,group,who,typ,records,outcome in EVENTS:
 refs=split(records);assert all((B/x).exists()for x in refs),(short,refs)
 eid='TOME-II-B-CH03-'+short
 assert eid not in existing_events
 e=dict(event_id=eid,statement_id=groups[group]['scope_families'],date='2026-12-05',who=who+'; '+MODEL,type=typ,
   outcome=outcome,record=records,provenance=canon({'exact_record_hashes':{x:sha(B/x)for x in refs},
    'chronology':'Use the first-save/read scopes and actual times inside each original receipt; this import time is not a first-open time.',
    'limits':groups[group]['distinct_methods_and_exposure'],'human_review':False,'proposal_only':True}),source_ids=groups[group]['scope_families'])
 proposed_events.append(e);events_by_group.setdefault(group,[]).append(eid)

# Each new literature atom receives only a known-source match event.  It is not
# a new proof of the literature theorem or an independently sampled second check.
atom_events={}
for a in known:
 if a['reused_inventory_row']:continue
 eid='TOME-II-B-CH03-KNOWN-'+a['atom_id'].split(':',1)[1]
 assert eid not in existing_events
 proposed_events.append(dict(event_id=eid,statement_id=a['atom_id'],date='2026-12-05',
  who='Named original reader(s) in exact receipts; /root/inventory occurrence/ownership join; '+MODEL,
  type='known other-author primary-source match; bounded read scope',outcome=a['proposed_status']+': '+a['statement'],
  record=a['primary_receipts'],provenance=canon({'exact_primary_locator':a['exact_primary_locator'],'receipt_hashes':json.loads(a['receipt_hashes']),
    'read_scope_limit':a['scope_limit'],'ownership':a['source_ownership'],'new_independent_original_proof':False,'proposal_only':True}),source_ids=a['atom_id']))
 atom_events[a['atom_id']]=eid
for r in known_add:r['checks']=canon({'current_run_events':[atom_events[r['source_id']]],'inherited_events':[],'scope':'Known source match only; original proof scope is stated in receipt.'})

def getevents(fs):return uniq(e for f in split(fs)for e in events_by_group.get(part_group.get(f,''),[]))
known_labels={r['printed_label']for r in known}
primary_labels={r['primary_printed_label']for r in idx if r['primary_printed_label']!='not printed'}
equivalent_existing={
 'def:ch03-pointed-partitions':'ADD-2afc9a6d544bc933',
 'cor:ch03-pairing-dimensions':'IDX-05554',
 'cor:ch03-hyperelliptic-marks':'IDX-05512',
 'prop:ch03-chow-graph-reduction':'IDX-05536',
 'rem:ch03-finite-bound-scope':'IDX-05526;IDX-05533'}
aux_group={
 'lem:ch03-torsion-translations':'abelian','prop:ch03-picard-norm-invariants':'C',
 'lem:ch03-marked-augmentation':'AB','ex:ch03-mixed-supertrace':'AB','lem:ch03-rational-orbit-generation':'AB','ex:ch03-rational-contraction':'AB',
 'lem:ch03-equality-loci':'literal','cor:ch03-low-factor-tables':'graph','lem:ch03-connected-excess-bundle':'literal',
 'ex:ch03-three-matching-gram':'literal','ex:ch03-controlled-sequence-values':'literal','ex:ch03-orbit-coordinate-counts':'literal',
 'lem:ch03-seven-term-contractions':'geometric','lem:ch03-even-dimension-threshold':'geometric',
 'rem:ch03-universal-cycle-proof-status':'higher','prop:ch03-incidence-normalization':'incidence',
 'lem:ch03-incidence-scalars':'incidence','ex:ch03-incidence-divisor-square':'incidence','thm:ch03-incidence-nonvanishing':'incidence',
 'prop:ch03-product-kummer':'Kummer','corr:ch03-nonisogenous-automorphisms':'Kummer',
 'lem:ch03-critical-alternating-projector':'nilpotence','prop:ch03-chow-retraction-criterion':'nilpotence',
 'lem:external-parity-cancellation':'mixed','ex:parity-trace-zero-control':'mixed',
 'corr:ch03-spink-boundary':'HuaSpink','ex:ch03-fermat-character-control':'literal',
 'corr:ch03-young-normalization':'Young'}
aux=[];current_cross=[]
for f in formal:
 lab=f['label'];gid=aux_group.get(lab)
 if lab in primary_labels:
  disposition='Exact current primary destination already represented in the139-row occurrence proposal.';dest=';'.join(r['row_id']for r in idx if r['primary_printed_label']==lab)
 elif lab in equivalent_existing:
  disposition='Exact additional printed clause of the indicated existing full source statement; retained as an explicit multi-label annex, not a new obligation.';dest=equivalent_existing[lab]
 elif lab in known_labels:
  disposition='Exact printed literature statement represented by the separately listed atomic known-input rows; no own-result novelty claim.';dest=';'.join(a['reused_inventory_row']or('LIT-CH03-'+hashlib.sha256(a['atom_id'].encode()).hexdigest()[:16])for a in known if a['printed_label']==lab)
 elif gid:
  rid='CUR-CH03-'+hashlib.sha256(lab.encode()).hexdigest()[:16];assert rid not in master
  if lab.startswith('corr:'):
   status='false source assertion corrected; proved correction in '+lab+' at the exact printed statement and hypotheses'
  elif lab.startswith('rem:'):
   status='documentary source-proof limitation recorded; earlier universal-cycle route incomplete, specific replacement and unaffected scopes distinguished'
  else:status='proved at the exact printed hypotheses and scope in '+lab
  if gid=='incidence':status+='; finite generic correspondence statement only, full family/lattice extension remains pending'
  aux.append(dict(zip(fields,[rid,f['source_file']+':'+f['lines'],'CH03-CURRENT:'+lab,f['kind'],f['current_body'],
   'Chapter 3: current auxiliary result or correction',lab,status,canon({'current_run_events':events_by_group[gid],'inherited_events':[]}),
   'Current proof workers at exact recorded settings; known prerequisites separately credited',
   'Current body retained verbatim at SHA'+f['body_sha256']+'. Proof/reading provenance: '+groups[gid]['actual_records_json']+'. '+groups[gid]['distinct_methods_and_exposure']+'. No novelty priority or additional independent reviewer inferred.'])))
  disposition='New exact current auxiliary-result/correction row proposed; not a new source occurrence or priority claim.';dest=rid
 else:
  disposition='Pending exact current-statement identity/evidence decision; no automatic admission from label existence.';dest=''
 current_cross.append({**f,'exact_inventory_destinations':dest,'individual_admission_decision':disposition})

# Join actual proposed checks while keeping every original checks field intact
# within its existing JSON object (or as an exact retained string if non-JSON).
amendments=[json.loads(x)for x in(R/'CH03_AMENDMENTS_PROPOSED.jsonl').read_text().splitlines()if x]
idxmap={r['row_id']:r for r in idx}
for a in amendments:
 old=master[a['row_id']];ev=getevents(idxmap[a['row_id']]['scope_parts'])
 try:ch=json.loads(old['checks'])
 except Exception:ch={'retained_previous_checks':old['checks']}
 if not isinstance(ch,dict):ch={'retained_previous_checks':old['checks']}
 old_events=ch.get('current_run_events',[])
 if not isinstance(old_events,list):old_events=[old_events]
 ch['current_run_events']=uniq(old_events+ev)
 ch['chapter3_occurrence_scope']='Only the exact clauses and limits in CH03_INDEX_ADMISSION_PROPOSAL.tsv; attached partial checks do not promote pending clauses.'
 a['set']['checks']=canon(ch);a['preserve_fields']=[x for x in a['preserve_fields']if x!='checks']
 a['checks_preservation']='Original parsed structure and every original event retained; non-JSON field retained exactly under retained_previous_checks.'

alladd=known_add+aux
assert len({r['row_id']for r in alladd})==len(alladd)
assert not({r['row_id']for r in alladd}&set(master))
assert len({e['event_id']for e in proposed_events})==len(proposed_events)
assert not({e['event_id']for e in proposed_events}&existing_events)
out={}
out['CH03_CURRENT_AUXILIARY_ADDITIONS_PROPOSED.tsv']=write('CH03_CURRENT_AUXILIARY_ADDITIONS_PROPOSED.tsv',aux,fields)
out['CH03_CURRENT_STATEMENT_DESTINATIONS.tsv']=write('CH03_CURRENT_STATEMENT_DESTINATIONS.tsv',current_cross)
out['CH03_ALL_ADDITIONS_PROPOSED.tsv']=write('CH03_ALL_ADDITIONS_PROPOSED.tsv',alladd,fields)
out['CH03_CHECK_EVENTS_PROPOSED.tsv']=write('CH03_CHECK_EVENTS_PROPOSED.tsv',proposed_events,efields)
ap=R/'CH03_COMPLETE_AMENDMENTS_PROPOSED.jsonl';ap.write_text(''.join(json.dumps(a,ensure_ascii=False)+'\n'for a in amendments));out[ap.name]=sha(ap)
expected=[dict(r)for r in master_rows];byid={r['row_id']:r for r in expected}
for a in amendments:byid[a['row_id']].update(a['set'])
expected.extend(alladd)
out['CH03_PROPOSED_INVENTORY.tsv']=write('CH03_PROPOSED_INVENTORY.tsv',expected,fields)

# Stable notation map for readers/reviewers, not an assertion that notation alone
# checks any result. These are actual current labels, not guessed page numbers.
notions=[('R,J versus P','Augmented partition R contains the empty block; J may be empty. Ordinary pointed P partitions{0,...,k}.','lem:ch03-equality-loci;def:ch03-pointed-partitions'),
 ('T_m CH and T_m H','Rational point/diagonal subalgebra and its specified Weil cycle map; full cohomology contraction, not restricted duality.','prop:ch03-contraction-matrix'),
 ('q and beta','q_ij=delta_ij-o_i-o_j; beta=-2g for a curve or b2 for a regular surface.','prop:ch03-pairing-presentation'),
 ('kappa and Gamma','Trace forms on the augmentation ideal and their bent modified-diagonal cycles.','lem:ch03-marked-augmentation;lem:ch03-modified-diagonal'),
 ('a,b versus u,v','Full even/odd dimensions a,b; reduced dimensions u=a-1,v=b.','thm:ch03-finite-criterion'),
 ('L,D,P','Controlled length L, elimination bound D and encoded ordinary variable countP; P is not an optimal geometric cutoff.','lem:ch03-elimination-bound;ex:ch03-orbit-coordinate-counts'),
 ('C+ and external parity','Algebraic realization of even projector/parity; no Chow-idempotence or membership in the narrow generated category presumed.','thm:parity-assisted-finite-criterion'),
 ('K3 narrow and larger ring','Narrow middle rank22 gives45/46; divisor-transcendental rank22-rho gives2(23-rho)-1/2(23-rho).','cor:ch03-k3-transcendental;cor:ch03-k3-stable-range'),
 ('finite incidence versus family','Six-operation theorem requires generic Hodge premise; family and rational-lattice transfer are separate.','thm:ch03-incidence-nonvanishing')]
out['CH03_NOTATION_MAPPINGS_PROPOSED.tsv']=write('CH03_NOTATION_MAPPINGS_PROPOSED.tsv',[dict(notation=x,meaning=y,actual_labels=z)for x,y,z in notions])
assert sha(B/'INVENTORY.tsv')==master_hash and sha(B/'CHECK_EVENTS.tsv')==event_hash
pending=[x['label']for x in current_cross if not x['exact_inventory_destinations']]
receipt={'saved_utc':NOW,'actor':'/root/inventory','settings':MODEL,'master_inventory_before_sha256':master_hash,'master_events_before_sha256':event_hash,
 'counts':{'original_inventory_rows':len(master_rows),'original_events':len(event_rows),'amendment_proposals':len(amendments),'known_atomic_inputs':len(known),'known_new_rows':len(known_add),
  'current_auxiliary_new_rows':len(aux),'all_new_rows':len(alladd),'projected_inventory_rows':len(expected),'current_event_proposals':len(proposed_events),'projected_events':len(event_rows)+len(proposed_events)},
 'output_hashes':out,'unresolved_current_statement_destinations':pending,'master_mutations':False,'mathematical_admissions':0,
 'remaining_major_gates':['Full Floccari-Fu family specialization and rational quadratic-embedding application.',
  'Moretti exact existence inputs and full incidence applications where not yet printed/receipted.',
  'Project-owned conditional Kuga-Satake global proofs and proposed Bloch theorem: full own-proof obligations under SOURCE002.',
  'F063 local6/12 calculation is independently frozen and root accepted; this limited result is included, while full virtual/localization/universality and low-K-squared table gates remain explicit.',
  'Root final exact proposal approval, final dual layout and actual library-link aux insertion.'],
 'preservation':'Original statement fields, unaffected rows, inherited/current event bytes and chronology are unchanged. No master file was written.'}
(R/'CH03_COMPLETE_PROPOSAL_RECEIPT.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
report='# Chapter 3 occurrence admission proposal — frozen handoff\n\n'+\
 f'Saved {NOW}. No master mutation or chapter admission. Master inventory has {len(master_rows)} rows and CHECK_EVENTS has {len(event_rows)} rows.\n\n'+\
 'The existing-statement packet individually retains139 inventory rows,51 IDEA occurrences,184 result-ledger occurrences,30 paired manuscript clauses and72 Chapter1 transfer rows. The incoming aggregate adds no changed statement/example string within a repeated exact Chapter3 ledger ID. Source occurrence counts are not counts of distinct theorems.\n\n'+\
 f'This concrete snapshot proposes {len(amendments)} existing-row amendments, {len(known_add)} new literature atoms and {len(aux)} current auxiliary/correction rows. Eleven of the100 known atoms reuse exact prior inventory destinations. All100 have current bounded opened-primary receipts; no project-owned OpenAI claim is classified known-cited. There are {len(proposed_events)} proposed current evidence events; none has been appended.\n\n'+\
 'Primary printed labels are singular. All other exact labels, source scopes and methods remain in the occurrence annexes. The62 exact catalogue alias rows retain source and survivor numbers; theorem/page fields require the final root aux. No existing Chapter1 admission is silently replaced.\n\n'+\
 '## Remaining gates\n\n'+'\n'.join('- '+x for x in receipt['remaining_major_gates'])+'\n\n'+\
 '## Evidence limits\n\nKnown results are supported by the exact opened other-author statements/local proof scopes, not by inherited origin metadata. All own methods retain their actual statement-first/exposed chronology. Computation outputs check the stated finite algebra and arithmetic; no arbitrary Chow group was computed. The final proposed inventory includes pending clauses explicitly and must not be used as evidence that Chapter3 is complete.\n'
(R/'CH03_COMPLETE_PROPOSAL_REPORT.md').write_text(report)
print(json.dumps(receipt['counts']));print('unresolved_current_labels',pending);print('receipt_sha256',sha(R/'CH03_COMPLETE_PROPOSAL_RECEIPT.json'))
