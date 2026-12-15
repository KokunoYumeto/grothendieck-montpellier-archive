"""Integrate the completed independent upper construction and comparison."""
from c6_record_result import B, WHO, read, write, record_result
rid='B-PRINTED-C6-MOORE3-ALTERNATE17'
label='thm:finmon-moore3-alternate17'
h,rows=read('INVENTORY.tsv');assert not any(r['row_id']==rid for r in rows)
r={k:'' for k in h};r.update(row_id=rid,source='printed statement',source_id=label,kind='theorem',source_title='An alternative aperiodic monoid of order seventeen',printed_label='not printed',processing_state='Complete independent construction and later literal comparison ready to print')
rows.append(r);write('INVENTORY.tsv',h,rows)
checks=('Root read the entire258line supplementary chapter and85line later-exposure record, after having fully read the original independent upper derivation, exact verifier and complete literal output. Both augmentation shifts, integral quotient comparison, lattice kernel, tensor determinant and actual topological recognition were checked. The literal saved tables give14 versus15idempotents; current_proof_comparison.json records the independent direct count. No completed homology calculation was repeated.')
record_result(row_id=rid,chapter='chapters/finmon_moore3_alternate.tex',label=label,
 title='An alternative aperiodic monoid of order seventeen',environment='theorem',
 after='chapters/finmon_moore3_seventeen',checks=checks,
 credit='Construction and complete proof obtained during the separate B567 re-proof by '+WHO+'; torsion_reproof. Root checked every step and the later nonisomorphism comparison. The source17-element construction retains its FINMON attribution. No priority claim or human expert review.',
 reason='The independently defined transformation monoid has the exact integral contracted resolution0→(Cf)²→Cp→U→0 and tensor matrix[[-2,1],[1,-2]]. Its Moore-space homotopy type follows by an actual simply connected homology equivalence. Its14idempotents distinguish it from the source model with15.',
 faithfulness='The full independent upper construction, aperiodicity, actual homotopy type, and later exact nonisomorphism comparison are printed.',
 records='work_notes/moore_three_seventeen_independent.md; records/mathematical_checks/moore_three_alternate_postproof.md; records/mathematical_checks/moore3_minimum_comparison.md; code/c6_moore_three_independent/upper_resolution.json; code/c6_moore3_seventeen/current_proof_comparison.json',
 human_names='Allen Hatcher; Saunders Mac Lane',human_sources='Algebraic Topology; Homology',
 human_loci='Hatcher Theorem4.32/Corollary4.33/Example4.34 pp.366–368, natural Hurewicz p.370 and Theorem4.37 statement p.371; Mac Lane X.2 Theorem2.1/Corollary2.2 pp.281–282',
 human_reading='Hatcher recognition statements/proofs were directly read at the exact scopes in the comparison. Mac Lane bar interpretation was previously read and adopted. The integral change of rings is explicitly derived here. No fresh full Hurewicz proof reading is claimed.',
 source_exposure='The independent construction and all-degree proof preceded any reading of the source Moore model. Only after completion did the worker read current source chapter opening throughline260, including collapse/small-group lemmas and the upper definition/start ofresolution. That later exposure is used for the literal idempotent comparison and recorded separately.',
 scope='The explicit second17-element aperiodic Moore-space monoid and its nonisomorphism to the first model.',
 source_tier_basis='Complete independently obtained construction and proof within the separate B567 task, then root full targeted proof check and explicit later idempotent comparison; no additional independent author is claimed.',
 literature_keys=('Hatcher2002','MacLaneAct27','FinArchiveTwenty'),
 events=[('root','targeted proof check',checks),('torsion_reproof','computation or formal certificate','Previously completed exact upper_resolution program/output verifies the integral resolution and tensor matrix. Later direct squaring of the two literal actor lists gives14 and15idempotents. No homology rerun.')])
