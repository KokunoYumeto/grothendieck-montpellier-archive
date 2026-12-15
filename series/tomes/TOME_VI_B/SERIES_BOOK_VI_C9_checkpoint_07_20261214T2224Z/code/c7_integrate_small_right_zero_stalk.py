#!/usr/bin/env python3
"""Record the full eighteen-arrow right-zero-stalk theorem."""
from datetime import datetime, timezone
import json
from c7_record_result import B, record_result

raw=(B.parents[1]/'inputs/TOME_VI_B/index/LIBRARY_UNITS.jsonl').read_text().splitlines()[144]
source=json.loads(raw)
note='''# Root verification of B-00872

Root read all395 lines of the statement-first derivation, the full original
comparison, the complete original JSON statement/proof at row145, and the entire
287-line new chapter before editing its concluding provenance prose. Root also
read the complete106-line arbitrary-object-partition proof,158-line projective
two-point-cover proof, and195-line small-binary-corner proof. The actual open
cover is given by the positive total barycentric weights of either full object
block; deleting the other block composes arrows and defines the stated strong
deformation retraction. The relative cup product thus gives the exact middle
corner restriction used here.

Root expanded the five-term differential of the midpoint cochain T independently
from the displayed formulas: the remaining error term contains sigma_b v_b and
vanishes because a binary set map either has zero augmentation slope or preserves
the midpoint. The vector-valued binary-corner extension has error
beta_c^1(L_b v_a) beta_d^2(L_c v_b), which vanishes for exactly the printed
zero-map/zero-displacement alternative. The order-four corner classification and
its original binary stalk bounds satisfy that alternative, including the
three-element right-zero minimal ideal.

The final pQC cover is projective with actual set fibers(1,|pT|,2).
The escaping surjective idempotent is the identity on the original three-state
stalk. The right-zero multiplication verifies dp=p, so the final quotient,
strict section and transformation i2 q2 => Id are actual functors and homotopy
inverses. The reduced endpoint block has terminal object2. Its arbitrary
full-object partition with the middle corner forces n>=5; the budget is
m+n+x<=11, hence m+x<=6. Singleton x is the actual categorical join;
x=2 has m<=4 and uses the exact small binary-source theorem.

In the remaining case x>=3,m<=3, the projective initial augmentation branch
meets every hypothesis and handedness of the proved sixteen-arrow endpoint
theorem. The nonprojective branch forces the literal equality m=3,n=5,x=3
and initial monoid1+L2. Its projective cover has fibers(2,|Se|,1).
The only escaping case makes the original outgoing actions trivial. The second
quotient and section have natural transformation Id => i0 q0 with component e;
its equations are ea=e and se=s. The resulting category has exactly14 arrows
and the same homotopy type, contradicting the proved fifteen-arrow theorem.
All original corner freedom and the opposite assertion are retained.

The source's unrestricted lower17 theorem is not a dependency of this proof.
The full source comparison identifies no new source error and does not decide
that other original. The printed ending now contains only mathematical source
comparison; chronology remains in these notes. Root added the explicit rational
averaging augmentation section, without changing the result or case analysis.
This is a complete source-exposed root check. The separate worker saved its
full statement-first proof before opening this original proof; its earlier
access to the already checked B944 cover construction is explicitly recorded.
'''
(B/'work_notes/c7_b872_small_right_zero_stalk_root_review.md').write_text(note+'\nRecorded '+datetime.now(timezone.utc).isoformat()+'.\n')
records='work_notes/c7_b872_small_right_zero_stalk_statement_derivation.md; work_notes/c7_b872_small_right_zero_stalk_original_comparison.md; work_notes/c7_b872_small_right_zero_stalk_root_review.md'
record_result(row_id='B-00872',chapter='chapters/finmon_right_zero_small_last_stalk.tex',label='thm:finmon-right-zero-small-last-stalk',title='A small right-zero last stalk through eighteen arrows',environment='theorem',after='chapters/finmon_category_lower_sixteen',checks='Complete statement-first proof by /root/four_state_reproof, saved before the full original target proof; later complete source comparison. Root read the entire new argument, original proof, and full projective-cover, arbitrary-partition and small-binary-corner dependencies, checking both literal transformations and all budgets.',credit='Original assertion: GPT-6 Astra (OpenAI), AI-authored FINMON archive. Complete structural replacement proof: GPT-6 Astra Pro (OpenAI), /root/four_state_reproof; full source-exposed review and explicit averaging section: GPT-6 Astra Pro (OpenAI), root. No novelty or human-expert review asserted.',reason='For the full original eighteen-arrow scope, the final projective cover either kills squares or gives an actual sixteen-arrow quotient. The exact budget and full-object partition reduce its nonprojective branch to1+L2 at the source, whose second actual quotient has14 arrows. No projectivity assumption is imposed on either original unrestricted corner.',faithfulness='Exact R3 multiplication, singleton long hom-set, last stalk at most3, total at most18 including identities, arbitrary initial/middle corners, and opposite assertion all retained.',records=records,human_names='Saunders Mac Lane; Allen Hatcher; Haynes Miller, through the exact proved prerequisites',human_sources='MacLaneAct27; Hatcher2002; SullivanMiller1984; SullivanMiller1985Correction',human_loci='Mac Lane X section2 pp.281–282 for normalized bars; Hatcher section3.2 pp.209–210 and Proposition3.10 p.210 for the relative cup product; Miller Theorem A p.39 with correction pp.605–609 through the exact endpoint theorem.',human_reading='Previously recorded primary loci are adopted through the fully checked prerequisites. Root freshly read their complete printed projective-cover, binary-corner and arbitrary-object-partition proofs; finite-group averaging is exhibited explicitly. No fresh whole-human-source audit is claimed.',source_exposure='Worker read only the original row145 statement until saving the complete395-line proof; the established B944 cover proof was read as a predecessor. Complete original target proof read and compared afterward. Root later fully read the target proof and all new and listed dependency proofs.',scope=source['statement'],events=[('/root/four_state_reproof','independent re-proof','Complete proof of the exact full eighteen-arrow theorem saved before its original target proof; predecessor B944 construction and checked dependency scopes disclosed.'),('/root/four_state_reproof','targeted proof check','Full later original-proof comparison; its separate unrestricted lower17 invocation is replaced by the exact projective/nonprojective case analysis, with no census claim.'),('root','targeted proof check','Complete new and original proof reading and full cover/partition/binary dependency check; explicit quotient, section, naturality, counts and averaging maps verified.')],literature_keys=['FinArchiveTwenty','MacLaneAct27','Hatcher2002'],source_tier_basis='Complete separate statement-first proof, later source comparison, and full root argument/dependency check; actual maps and unrestricted original scope retained.',original_statement=source['statement'])
