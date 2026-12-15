#!/usr/bin/env python3
"""Print the completed twenty-arrow product theorem and original consequence."""
from c9_record_result import B, record_result, record_auxiliary
import json

chapter='chapters/finmon_strong_pair_twenty_cups.tex'
assert not (B/chapter).exists()
(B/chapter).write_text((B/'work_notes/c9_strong_pair_twenty_cups_draft.tex').read_text())
unit=json.loads((B/'work_notes/c7_b759_separate_original_record_after_complete_save.json').read_text())
assert unit['id']=='E:FINMON:C:finite-target-strong-pair-twenty'
records='; '.join([
 'work_notes/c7_b759_twenty_strong_act_statement_first.md',
 'work_notes/c7_b759_separate_complete_statement_first.md',
 'work_notes/c7_b759_separate_worker_review.md',
 'work_notes/c7_b759_separate_control/verify.py',
 'work_notes/c7_b759_separate_control/report.json',
 'work_notes/c9_strong_pair_twenty_and_large_corner_review.md',
 'chapters/finmon_strong_pair_twenty_cups.tex'])
credit=('AI-produced FINMON archive: exact original four-condition obstruction and parity method. '
 'Two complete statement-first product proofs: SERIES_BOOK_VI_C7, root and separate worker. '
 'Full source comparison, assembly and proof check: GPT-6 Astra (OpenAI), ChatGPT Pro mode, '
 'SERIES_BOOK_VI_C9, state_and_next_proofs and root. The derived product theorem is assembled '
 'from the cited categorical prerequisites; no human-priority claim is made.')
checks=('C9 root read every line of the 502-line assembled draft. Checked the seven-arrow '
 'retract-deletion count, aligned Rees profile, injection with its retained final tensor term, '
 'signed coefficient bar, affine natural quotient, balanced functional and pullback identity; '
 'the second method explicitly exhausts all band shapes, outside arrows, columns and state pairs. '
 'The coefficient map is proved using degreewise finite free nerve chains and flat localization. '
 'The original distinct fourth-homology parity proof has its actual module and two-summand '
 'Tor decomposition. Earlier separate proofs and controls retain their original scope; '
 'no new replay or blind proof by C9 root is claimed.')
human=dict(human_names='Daniel Quillen; Saunders Mac Lane; Allen Hatcher',
 human_sources='Quillen1973; MacLaneAct27; Hatcher2002',
 human_loci='Quillen, section 1 Proposition 2 and Theorem A, pp. 92–93; '
 'Mac Lane, V.8 Proposition 8.3 and Theorem 8.4, p. 162; '
 'Hatcher, section 3.2, pp. 206–210.',
 human_reading='Supplied primary-source texts at these loci, with current publication-data '
 'checks recorded in work_notes/c9_bibliography_review.md; no human expert review recorded.')
exposure=('Both C7 complete statement-first proofs preceded target-source exposure and are '
 'retained. C9 state_and_next_proofs read the exact supplied original and compared all its '
 'conditions and parity argument. The current root read the complete assembled proofs after '
 'that comparison. The present checks are source-exposed.')
record_auxiliary(label='thm:finmon-strong-pair-twenty-cups',
 title='Products for a twenty-arrow strong-pair cone',chapter=chapter,
 after='chapters/finmon_strong_pair_trivial_endpoint21',parent_eid=unit['id'],
 credit=credit,checks=checks,records=records,
 scope=r'Every rational product in \(H^2\smile H^2\) vanishes for an ordinary cone '
       r'on a finite strongly connected two-object source with nonempty states and at most '
       r'twenty morphisms, counting identities. Both different complete proofs are retained.',
 exposure=exposure,**human)
record_result(row_id='B-00759',chapter=chapter,
 label='prop:finmon-finite-target-strong-pair-twenty',
 title='The four finite-target conditions through twenty arrows',environment='proposition',
 after='chapters/finmon_strong_pair_trivial_endpoint21',checks=checks,credit=credit,
 reason=r'The exact four-condition assertion follows by the proved localization map '
        r'\(H^*(X;\mathbb Z)\otimes\mathbb Q\to H^*(X;\mathbb Q)\) and cup-product '
        r'compatibility from the stronger product theorem. Its original independent '
        r'fourth-homology parity method is also printed in full.',
 faithfulness=r'The source bound counts identities; both source objects and all nonempty '
              r'state sets are retained. The original rational groups, primitive integral '
              r'square, all finite-group maps, and \(\mathbb F_{65521}\) Betti tuple '
              r'are stated exactly. The stronger theorem carries only the hypotheses it uses.',
 records=records,source_exposure=exposure,scope=unit['statement'],
 events=[('root','targeted proof check',checks),
         ('state_and_next_proofs','targeted proof check',
          'Complete comparison of both inherited first proofs and original four-condition '
          'record; assembled both product proofs and the distinct source parity method.')],
 literature_keys=['FinArchiveTwenty','Quillen1973','MacLaneAct27','Hatcher2002'],
 source_tier_basis='Exact original consequence and complete stronger product theorem '
                   'assembled from cited classical inputs and proved categorical prerequisites.',
 **human)
p=B/'TOME.tex';t=p.read_text();anchor=r'\chapter*{New findings}'
assert t.count(anchor)==1
t=t.replace(anchor,anchor+r'''
\paragraph{Products on strong-pair cones through twenty arrows.}
Theorem~\ref{thm:finmon-strong-pair-twenty-cups}
(p.~\pageref{thm:finmon-strong-pair-twenty-cups}) proves that every
product of two rational degree-two classes vanishes. The affine
class-image method and the complete outside-arrow method are both
given, followed by the exact four-condition obstruction and its
distinct fourth-homology parity proof.
''',1);p.write_text(t)
with (B/'DECISIVE_STEPS.md').open('a') as f:
 f.write('\n## C9: the twenty-arrow strong-pair cone\n\n'
         'The affine method uses the actual natural quotient of state functors and the '
         'balanced functional to retain the selected cohomology class under pullback. '
         'The other method exhausts the literal outside-arrow list and uses explicit '
         'comma contractions. The inherited definition-level controls and their failing '
         'twenty-one-arrow boundaries are retained in work_notes/c7_b759_separate_control/. '
         'Current full proof comparison: work_notes/c9_strong_pair_twenty_and_large_corner_review.md.\n')
