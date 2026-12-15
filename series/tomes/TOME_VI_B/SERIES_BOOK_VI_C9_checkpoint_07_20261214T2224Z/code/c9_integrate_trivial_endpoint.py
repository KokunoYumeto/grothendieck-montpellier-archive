#!/usr/bin/env python3
"""Integrate the two completed trivial-endpoint proofs and their check scopes."""
from pathlib import Path
import json
from c9_record_result import B, record_result

chapter = 'chapters/finmon_strong_pair_trivial_endpoint21.tex'
draft = B / 'work_notes/c7_b969_trivial_strong_endpoint_draft.tex'
text = draft.read_text()
text = text[:text.index(r'\paragraph{Verification and provenance.}')]
text = text.replace('% GPT-6 Astra Pro (OpenAI), ChatGPT Pro mode; reasoning effort not exposed.',
                    '% GPT-6 Astra (OpenAI), ChatGPT Pro mode; continued in December 2026.')
text += r'''
\paragraph{Proofs and checks.}
The first proof specializes the projective-endpoint result by the
displayed inverse module maps. The second retains the character-parity
argument of the earlier AI-produced finite-category work. It derives
the required source profile directly and checks the module law,
the signed chain map, and every remaining pair of stalk sizes.
Both proofs were checked by GPT-6 Astra (OpenAI), ChatGPT Pro mode.
No human expert review is recorded.
'''
(B / chapter).write_text(text)
unit = json.loads((B / 'work_notes/c7_b969_original_record_after_seal.json').read_text())
records = '; '.join([
    'work_notes/c7_b969_trivial_endpoint_statement_first.md',
    'work_notes/c7_b969_identity_control.py',
    'work_notes/c7_b969_identity_control_report.json',
    'work_notes/c7_b969_full_original_comparison.md',
    'work_notes/c9_trivial_endpoint_review.md',
])
checks = (
    'Inherited complete statement-first proof and distinct source-exposed parity proof retained. '
    'C9 root read the complete 295-line draft and 314-line original comparison, and checked '
    'the identity functor, inverse augmentation maps, opposite-nerve homeomorphism, Rees count, '
    'one-sided comma contractions, signed bar map, dimension shift, actual character module, '
    'and all final stalk cases. The earlier finite control remains evidence with its original '
    'scope; no new run of that control or independent blind reproof is claimed.'
)
credit = (
    'Original theorem and character-parity method: AI-produced FINMON archive, '
    'GPT-6 Astra (OpenAI), ChatGPT Pro mode, November 2026. '
    'Complete statement-first projective-endpoint application and expanded parity proof: '
    'SERIES_BOOK_VI_C7, /root/four_state_reproof. '
    'Continuation proof check and integration: GPT-6 Astra (OpenAI), ChatGPT Pro mode, '
    'SERIES_BOOK_VI_C9, root. Classical inputs credited at their places.'
)
record_result(
    row_id='B-00969', chapter=chapter,
    label='thm:finmon-strong-pair-trivial-endpoint21',
    title='A strong pair with a trivial endpoint', environment='theorem',
    after='chapters/finmon_strong_pair_projective_endpoint21',
    checks=checks, credit=credit,
    reason=(r'The exact original assertion is proved on the same category by the free '
            r'right module over \(\mathbb Q[\{1\}]\). The distinct complete parity proof '
            r'identifies the actual row augmentation with \(L\oplus L\), giving even '
            r'fourth Betti number; its residual case is treated by the displayed maps.'),
    faithfulness=(r'Total bound \(21\) includes identities; arbitrary compatible '
                  r'crossing sets, both directions, and empty crossings are covered. '
                  r'No terminal-object assumption or unproved source-size assertion is added.'),
    records=records,
    human_names='Daniel Quillen; Saunders Mac Lane; Allen Hatcher',
    human_sources='Quillen1973; MacLaneAct27; Hatcher2002',
    human_loci='Quillen, section 1 Proposition 2 and Theorem A, pp. 92–93; '
               'Mac Lane, V.8 Proposition 8.3 and Theorem 8.4, p. 162; '
               'Hatcher, Theorem 3.19, p. 220.',
    human_reading='Supplied primary-source texts and inherited exact-locus readings; '
                  'current source-of-record bibliography review in work_notes/c9_bibliography_review.md.',
    source_exposure='C7 complete first proof saved before opening the target original; '
                    'the complete second method was reconstructed after source exposure. '
                    'C9 is an explicitly source-exposed check of both completed methods.',
    scope=unit['statement'], original_statement=unit['statement'],
    events=[('root', 'targeted proof check', checks),
            ('state_and_next_proofs', 'targeted proof check',
             'Read all 295 draft lines and verified the explicit maps and dependency scope; '
             'no mathematical gap found in this scoped inspection. Source-exposed review.')],
    literature_keys=['FinArchiveTwenty', 'Quillen1973', 'MacLaneAct27', 'Hatcher2002'],
    source_tier_basis='Assembled from cited classical inputs and complete previously proved '
                      'categorical prerequisites; both different complete methods retained.'
)
p=B/'TOME.tex'
t=p.read_text()
anchor=r'\chapter*{New findings}'
assert t.count(anchor)==1
t=t.replace(anchor,anchor+r'''
\paragraph{Strong pairs with a trivial endpoint.}
Theorem~\ref{thm:finmon-strong-pair-trivial-endpoint21}
(p.~\pageref{thm:finmon-strong-pair-trivial-endpoint21})
excludes the projective-plane homotopy type through twenty-one arrows.
It retains the projective-module specialization and the complete
row-character parity proof.
''',1)
p.write_text(t)
