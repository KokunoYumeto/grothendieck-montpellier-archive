#!/usr/bin/env python3
"""Record eight exact original consequences, with five shared statements."""
from datetime import datetime, timezone
import json
from c7_record_result import B, record_result

data={r['inventory_id']:r for r in json.loads((B/'work_notes/c7_weaker_bounds_and_support_statements.json').read_text())['entries']}
note='''# Root review of eight further bound and support assertions

Root read the entire244-line statement-first proof and later source-comparison
note, all exact saved statement fields, the entire284-line printed draft, all
seven available original proof fields, and the empty B695 proof field. The
full checked proper-biset-retraction chapter was also read. No historical census
counts or model-resolution computations were replayed or certified here.

B651's identifier is lower10 but its exact statement requires12; that is the
literal clause retained. The16 lower bound implies each smaller bound on the
unchanged category. B653's separate exact23 existence uses the one-object
category of the literal23-element monoid, with the identity simplicial map.
B654 keeps the exact22 source model and actual comparison functor already
checked in full for B655. These examples establish their precise existence
clauses, as well as nonemptiness and the asserted minimum intervals.

For B695 the actual functors fix both objects and all corner arrows and use
inclusion/retraction on crossing arrows; equivariance is precisely every mixed
composition equation. In the predecessor proof, a class vanishing on the
subcollage can be represented by a cocycle zero on both full corners. Every
four-string crosses at most once, so its cup square is the zero cochain. The
integral generator of CP2 therefore survives the idempotent retract, whose
induced action on H2 is1 rather than0. Cup naturality and integral homological
Whitehead make the idempotent self-map a homotopy equivalence, hence homotopic
to the identity. This proves that the displayed inclusion and retraction are
homotopy inverse maps. Proper finite images reduce the arrow count strictly;
the16-arrow clause then uses the exact triangular exclusion through15.
The original B695 proof field is absent, so no old proof reading is invented.

B953 uses its literal triangular category, with the empty forward set treated
as the actual two-component coproduct. B972 keeps all ten monoid elements,
the sink identity and the three original states, giving exactly14 arrows.
The proved15-arrow triangular theorem has no extra monoid-type assumption.

B975's inequality13>=2k-1, with k>=7, forces k=7 and exactly six distinct
cross edges. Every additional loop, parallel arrow or reverse companion would
use an unavailable arrow. A composable nonidentity pair would create a
triangle edge, impossible in that tree. Each leaf-deletion functor preserves
the only compositions, which involve identities; the orientation determines
the displayed natural transformation. Repeated actual homotopy equivalences
give a point. The full contractibility conclusion is proved.

B1011 uses the exact strong-component and star exclusions, then the literal
transitive partial order and three-vertex edge exhaustion. The copied hom-sets
and inverse object renaming give an actual category isomorphism with exactly
the asserted three forward hom-sets. The stronger final chain exclusion is
also stated; the intermediate support conclusion asserts no existence.

All eight conclusions agree with their original full statements. The source
proof comparisons are complete at the scopes recorded by the worker and root.
This is a source-exposed root check; the worker's complete proofs preceded
opening those original proof fields. B652's specific40-arrow construction is
outside this batch and remains a separate proof obligation.
'''
(B/'work_notes/c7_weaker_bounds_and_support_root_review.md').write_text(note+'\nRecorded '+datetime.now(timezone.utc).isoformat()+'.\n')
records='work_notes/c7_weaker_bounds_and_support_independent.md; work_notes/c7_weaker_bounds_and_support_statements.json; work_notes/c7_weaker_bounds_and_support_root_review.md'
groups=[('cor:finmon-weaker-global-bounds','Earlier global bounds with their exact upper examples','corollary',['B-00651','B-00653','B-00654']),('prop:finmon-biset-core-prune','Biset retractions and minimal models','proposition',['B-00695']),('cor:finmon-small-triangular-consequences','Two small triangular consequences','corollary',['B-00953','B-00972']),('prop:finmon-thirteen-seven-contractible','The exact thirteen-arrow tree case','proposition',['B-00975']),('prop:finmon-twelve-three-condensation','The three-object support reduction through twelve','proposition',['B-01011'])]
reasons={
 'B-00651':'The source statement requires the twelve-arrow bound despite its lower10 identifier; the proved global sixteen-arrow theorem applies to the identical category and implies that exact conclusion.',
 'B-00653':'The global bound16 implies the original lower14. The literal one-object category of the checked23-element monoid proves the separate exact23-arrow existence, and hence the full interval[14,23].',
 'B-00654':'The global bound16 implies lower15, while the exact source22-arrow category and its actual homotopy-equivalence functor prove the original upper construction and interval[15,22].',
 'B-00695':'The displayed biset inclusion and retraction are unital functors and actual homotopy inverses by the integral-square argument. A proper image strictly reduces the arrow count; a16-arrow model would reduce to the excluded triangular range through15.',
 'B-00953':'The literal two-object triangular category through10 arrows lies in the proved15-arrow triangular scope; an empty crossing set is its actual two-component coproduct.',
 'B-00972':'The complete act-cone arrow set has exactly10+1+3=14 arrows. The checked15-arrow triangular theorem applies to the original monoid and literal three states without a row restriction.',
 'B-00975':'Connectedness and the exact13-arrow budget force seven objects, six unique tree edges and no nonidentity composable pair. Explicit leaf-deletion functors and natural transformations contract the realization to a point.',
 'B-01011':'The checked strong-component and star exclusions through15 apply at the original12-arrow bound. The remaining transitive partial order is a three-element chain; the copied-hom-set object renaming is an explicit category isomorphism.'}
for label,title,env,ids in groups:
 for j,row_id in enumerate(ids):
  r=data[row_id]
  comparison=('The exact original statement was compared; the supplied proof field and historical proof locator are empty, explicitly recorded.' if row_id=='B-00695' else 'The complete original proof was read after the saved derivation and compared at exact scope; historical census claims were not recertified.')
  record_result(row_id=row_id,chapter='chapters/finmon_weaker_bounds_and_support.tex',label=label,title=title,environment=env,after='chapters/finmon_right_zero_small_last_stalk',checks='Complete separate statement-first proofs saved06:10:24UTC before original proof reads06:10:33/06:10:42UTC; full later comparison. Root read the whole244-line derivation/comparison, complete new chapter, all seven available full original proofs, the absent B695 field, and the full proper-biset-retraction dependency.',credit='Original assertion '+r['source_id']+': GPT-6 Astra (OpenAI), AI-authored FINMON archive. Separate statement-first proof and full later source comparison: GPT-6 Astra Pro (OpenAI), /root/frontier. Complete source-exposed root proof and dependency review: GPT-6 Astra Pro (OpenAI). No human-expert review or novelty claim.',reason=reasons[row_id],faithfulness=row_id+': exact original bound, identity count, existence construction and support or contractibility conclusion retained in its displayed clause.',records=records,human_names='Saunders Mac Lane; Allen Hatcher; Haynes Miller, through the exact proved finite-model and cup prerequisites',human_sources='MacLaneAct27; Hatcher2002; SullivanMiller1984; SullivanMiller1985Correction',human_loci='Mac Lane X section2 pp.281–282 and V section8 p.162 through the prior finite-model proofs; Hatcher pp.206–207, Theorem3.19 p.220 and Corollary4.33 pp.367–368 for the literal biset-retract cup and homotopy argument; Miller Theorem A p.39 and correction pp.605–609 through the checked bound prerequisites.',human_reading='Previously recorded primary loci adopted through the exact proved prerequisites. Root freshly read the full proper-biset-retraction argument and, for the preceding global assembly, the complete312-line exact22-category proof. No new whole-human-source audit or original census computation is claimed.',source_exposure='All eight original target proof fields unopened at the complete save06:10:24UTC; available proofs read in full afterward by worker, and later by root. B695 proof-field absence explicitly retained.',scope=r['statement'],events=[('/root/frontier','independent re-proof','Complete exact-statement deduction saved before original target proofs were opened, with all specified upper constructions and stronger contractibility clauses retained.'),('/root/frontier','targeted proof check',comparison),('root','targeted proof check','Complete new proof, original statement and available full source proof checked; exact category maps, strict count reductions and full contractibility conclusion verified. B695 has no supplied old proof.')],literature_keys=['FinArchiveTwenty','Hatcher2002'],source_tier_basis='Complete separate statement-first structural proof, full available source comparison and root review, with exact original clauses and actual maps.',shared=j>0,original_statement=r['statement'])
