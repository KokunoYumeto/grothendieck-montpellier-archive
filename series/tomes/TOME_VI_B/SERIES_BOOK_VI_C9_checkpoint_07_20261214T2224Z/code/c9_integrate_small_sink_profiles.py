#!/usr/bin/env python3
"""Print the three complete small-sink proofs after checkpoint06 closure."""
from c9_record_result import B, record_result, record_auxiliary

credit = ('Original FINMON results: GPT-6 Astra (OpenAI), ChatGPT Pro mode, '
          '25 November 2026. New independent proofs, strengthenings and complete '
          'source comparisons: GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C9.')
human = dict(
    human_names='Allen Hatcher; Saunders Mac Lane; Daniel Quillen; David Rees',
    human_sources='Hatcher2002; MacLaneAct27; Quillen1973; Rees1940',
    human_loci='Hatcher2002 §§3.1–3.2 and Theorem3.19 pp.220–221; Corollary4.33 pp.367–368; MacLaneAct27 X §2 pp.281–282 and V §8 p.162; Quillen1973 §1 Proposition2 p.92; Rees1940 through the completed internal minimal-ideal construction.',
    human_reading='Full human publication entries and exact primary-source reading scopes are in the retained complete comparisons. All used internal comparisons and the current complete printed proofs were read. No fresh full-book or full-Rees-article reading is claimed.')

specs = [
    dict(row='B-00862', stem='right_zero_four_state_bounds', chapter='chapters/finmon_right_zero_four_state_bounds.tex', after='chapters/finmon_right_zero_minimal_two_three_states', label='cor:finmon-right-zero-four-state-bounds', environment='corollary', title='Four cross arrows opposite a three-element corner',
         firsts=['c9_small_sink_bounds_root_first.md','c9_right_zero_four_state_bounds_worker_first.md'],
         checks='Root read all568 lines of the independent worker first before the entire original record388. Root subsequently read all518 draft lines and all374 comparison lines. Checked the complete seven-table derivation, row-group average, exact terminal chain homotopy and opposite reversal, every core-state case, moving-actor coinvariants, empty-act retraction, stronger sum bound and each distinct original state-count and bounded-nine/ten route. No computation was rerun.',
         exposure='Root first SHA69ade112d44360703bfca4b3be84f1630223f44191dad163e03d91847d3aa665 saved21:16:46.957044UTC; independent worker first SHAc6b3d8deb3d6e8aa1cd4eb887f4a54bbb82ddc176200b91afd6263a3bbdf9d3b saved21:16:10.814842UTC. Both preceded target-original and competing-first reads. The subsequent comparison corrects one degree-zero wording in the unchanged root first and records each exact exposure.',
         scope='All exact original source/state bounds and the sixteen-arrow profile are proved. The right-zero exclusion is strengthened to |S|≤4 and |M|+|S|≤20. A separate unconditional all-pairs theorem covers every three-element sink through source order11, including empty states, and arbitrary state sets in the projective branch.',
         reason='Actual same-source reduction and the completed ordinary-act minimum prove the exact original and stronger count; explicit averaging and low-degree comparisons also prove the complete product strengthening.'),
    dict(row='B-00947', stem='small_opposite_corner_three_states', chapter='chapters/finmon_small_opposite_corner_three_states.tex', after='chapters/finmon_right_zero_four_state_bounds', label='thm:finmon-small-opposite-corner-three-states', environment='theorem', title='Opposite corners through order four',
         firsts=['c9_small_sink_bounds_root_first.md','c9_small_opposite_corner_three_states_worker_first.md'],
         checks='Root read all652 lines of the independent worker first and the full original record355 after both first saves, then all483 draft lines and all411 comparison lines. Checked the exact row-group coordinate isomorphism, finite average, original opposite functor, integral retract, corner-cocycle and separate relative-suspension arguments, distinct moving-actor and complete original unicyclic power-map proofs, and both attaining families. Arbitrary source-monoid scope is proved by the displayed finite-filtration bars. No computation was rerun.',
         exposure='Root first SHA69ade112d44360703bfca4b3be84f1630223f44191dad163e03d91847d3aa665 saved21:16:46.957044UTC; independent worker first SHAe8de9bf42e2e4cf619b8579f9fd67c613281272942faa1811fc196840d400272 saved21:22:28.353583UTC. Both preceded competing B947 proof and original reads; exact permitted sections, historical checks and degree-zero wording correction are retained in the full comparison.',
         scope='Original arbitrary source monoid M, sink order≤4, one to three states, actual ordinary-cone homotopy type, source bound18 and separate minima21+n for n=1,2,3,4. Strengthened to |S|=3, pointwise trivial original N-action and homotopy equivalence of the exact functor retaining M,S and killing N.',
         reason='The actual projective orbit and right-zero retract comparisons force three fixed original states and give the integral equivalence. The ordinary minimum and both explicit attaining families give every exact sink-order minimum.'),
    dict(row='B-00867', stem='right_zero_singleton_three_stalks', chapter='chapters/finmon_right_zero_singleton_three_stalks.tex', after='chapters/finmon_small_opposite_corner_three_states', label='lem:finmon-right-zero-singleton-three-stalks', environment='lemma', title='A singleton stalk and a three-state stalk',
         firsts=['c9_singleton_three_stalks_root_first.md','c9_right_zero_singleton_three_stalks_first.md'],
         checks='Root read the complete transmitted child first before the full original record180, and read both final draft parts and the complete comparison. Checked the actual natural representable-image functor, all crossing and actor maps, projectivity, inverse ordinary-cone functors, strict natural graph/forest quotients, complete category-bar conventions, exact cone kernel, loop-doubling naturality and both eigenvalue identities. No computation or historical program was run.',
         exposure='Root first SHA0f6d1cb6b709be95b6adea79f85ce24a379699286b5c3da1de86b84e047af35a saved21:21:50.997490UTC. Independent child first SHA195119d3acd678e254f3ac74350fedd5f560face1a0cb1236ea90e6d4b249132 saved verbatim by root21:23:52.733342UTC. Both preceded target original. Child subsequently checked root finite-N extension via full transmitted equations, not a claimed local-file read. Complete source comparison is retained.',
         scope='The literal finite two-object source, explicit three-element right-zero sink, stalk sizes1and3, ordinary-act hypothesis and rank-one conclusion are retained. The complete new proof gives all-pairs vanishing without rank restriction and allows any finite N with minimal ideal a right-zero pair. Both directions of source arrows are permitted. The full distinct original graph/eigenvalue proof remains printed.',
         reason='The idempotent image of the actual sink representable either gives a projective two-point cover or has both stalks fixed by the sink; the latter has explicit inverse ordinary-cone functors. The separate original loop-doubling proof verifies the exact original rank-one conclusion.')
]

for s in specs:
    draft=B/'work_notes'/('c9_'+s['stem']+'_draft.tex')
    dest=B/s['chapter']
    assert draft.is_file() and not dest.exists()
    text=draft.read_text()
    if s['row']=='B-00867':
        anchor=r'\label{lem:finmon-right-zero-singleton-three-stalks}'
        text=text.replace(anchor,anchor+'\n'+r'\label{C:right-zero-singleton-three-stalks}',1)
    if s['row']=='B-00947':
        text=text.replace('The small sink can be removed by an actual homotopy-equivalence\nfunctor.', 'For a collage of projective-plane homotopy type, the small sink\ncan be removed by an actual homotopy-equivalence functor.',1)
    draft.write_text(text)
    draft.replace(dest)
    comp='c9_'+s['stem']+'_comparison.md'
    records='; '.join('work_notes/'+x for x in s['firsts']+[comp])
    events=[('root','targeted proof check',s['checks']),
            ('separate statement-first worker','independent re-proof',s['exposure']),
            ('root and separate worker','used and rechecked in this run','Full target-original comparison after both complete firsts; all distinct complete original methods retained. '+s['scope'])]
    record_result(row_id=s['row'],chapter=s['chapter'],label=s['label'],title=s['title'],environment=s['environment'],after=s['after'],checks=s['checks'],credit=credit,reason=s['reason'],faithfulness=s['scope'],records=records,source_exposure=s['exposure'],scope=s['scope'],events=events,literature_keys=['FinArchiveTwenty','Hatcher2002','MacLaneAct27','Quillen1973','Rees1940'],**human)
    with (B/'work_notes'/comp).open('a') as f:
        f.write('\n## Root integration\n\nThe complete draft has been read and moved into `'+s['chapter']+'`, preserving every proved route. '+s['checks']+' The exact source alias and catalogue number are retained. The working-draft hash above identifies the pre-integration text; no unchanged final hash is asserted after adding the alias or introductory scope clarification.\n')

s=specs[0]
record_auxiliary(label='thm:finmon-three-element-sink-eleven-cups',title='Products at a three-element sink through source order eleven',chapter=s['chapter'],after=s['after'],parent_eid='E:FINMON:C:right-zero-four-state-bounds',credit=credit,checks=s['checks'],records='work_notes/c9_small_sink_bounds_root_first.md; work_notes/c9_right_zero_four_state_bounds_worker_first.md; work_notes/c9_right_zero_four_state_bounds_comparison.md',scope='Unconditional vanishing of every rational degree-two product for source order≤11, sink order3 and at most4states including empty. Nonexceptional sink permits arbitrary infinite state sets. Full direct table and row-average proofs, exact functor chain comparisons, all right-zero core cases and empty regular-act proof are printed.',exposure=s['exposure'],**human)

p=B/'TOME.tex';text=p.read_text();needle=r'\chapter*{New findings}';assert text.count(needle)==1
text=text.replace(needle,needle+r'''
\paragraph{Small terminal corners and actual three-state cones.}
Theorem~\ref{thm:finmon-three-element-sink-eleven-cups} proves every
rational degree-two product zero through source order eleven and
three-element sink order, including empty crossing sets.
Corollary~\ref{cor:finmon-right-zero-four-state-bounds} retains the
original bounds and proves the sharper right-zero sum bound.
Theorem~\ref{thm:finmon-small-opposite-corner-three-states} identifies
the actual three original states and the precise quotient functor for
every sink of order at most four; its four minima are attained by
two displayed monoid families.
Lemma~\ref{lem:finmon-right-zero-singleton-three-stalks} proves the
all-pairs extension for singleton and three-state stalks, preserving
the separate original graph and loop-doubling argument.
''',1);p.write_text(text)
