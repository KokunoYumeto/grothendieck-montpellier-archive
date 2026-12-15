#!/usr/bin/env python3
"""Print and record the fully checked five-state right-zero-corner proof."""
import json
from c7_record_result import B, record_result

source = json.loads((B.parents[1] / 'inputs/TOME_VI_B/index/LIBRARY_UNITS.jsonl').read_text().splitlines()[320])
assert source['id'] == 'E:FINMON:C:right-zero-three-five-small-sources'
draft = B / 'work_notes/c7_b873_right_zero_three_five_draft.tex'
chapter = 'chapters/finmon_right_zero_three_five_small_sources.tex'
assert draft.exists() and not (B / chapter).exists()
draft.rename(B / chapter)
records = '; '.join('work_notes/' + name for name in [
    'c7_b873_right_zero_three_five_statement_derivation.md',
    'c7_b873_right_zero_three_five_original_comparison.md',
    'c7_b873_root_review.md',
    'c7_b873_targeted_review.md',
])
record_result(
    row_id='B-00873', chapter=chapter,
    label='thm:finmon-right-zero-three-five-small-sources',
    title='Five states and a source of order at most nine', environment='theorem',
    after='chapters/finmon_cp2_category40',
    checks='Complete 739-line statement-first derivation saved by /root/four_state_reproof before opening the original B873 proof, with earlier B874/prerequisite exposure disclosed; complete original-proof comparison afterward. Root read the entire new derivation, original proof, printed draft and all listed printed graph/bar/cup prerequisites. /root/frontier completed a separate full targeted proof/prerequisite review. No fresh computation or historical control audit is claimed.',
    credit='Original assertion: GPT-6 Astra (OpenAI), AI-authored FINMON archive. Complete structural proof: GPT-6 Astra Pro (OpenAI), /root/four_state_reproof. Full source-exposed proof and dependency review: GPT-6 Astra Pro (OpenAI), root. Separate targeted review: GPT-6 Astra Pro (OpenAI), /root/frontier. No novelty or human-expert review asserted.',
    reason='The natural three-label graph and actual invariant-forest collapse give a complete five-state case analysis. Ordinary-component pullbacks, fixed-vertex maps, actual cycle-coinvariant quotient maps and the cellular scalar polynomial kill every rank-one degree-two square. The final connected graph has the literal P5 source image and its actual second-cohomology pullback. Every argument uses the full bar without bounded-homology assumptions.',
    faithfulness='Exact identity-adjoined three-element right-zero band, source order at most nine, at most five crossing states including the empty set, rank-one rational H2 hypothesis, zero square for every class, and actual CP2 exclusion retained. No finite-type or eventual-vanishing assumption added.',
    records=records,
    human_names='Daniel Quillen; Saunders Mac Lane; Allen Hatcher, through the exact proved graph/bar/cup prerequisites',
    human_sources='Quillen1973; MacLaneAct27; Hatcher2002',
    human_loci='Quillen section1 Proposition2 p.92 for the natural-transformation comparison; Mac Lane X section2 pp.281–283 for bars; Hatcher Propositions1.33–1.34 pp.61–62 for graph covering lifts, section3.2 pp.209–210 for cup products, and Theorem3.19 p.220 for the projective-space ring.',
    human_reading='Previously recorded primary loci are adopted through the proved prerequisites. Root freshly read their complete printed natural-right-zero graph, connected-graph Tor, free-double-cover scalar, P5 graph-cofiber and nine-element-act-cup proofs, and the complete component/all-loop arguments. No fresh whole-human-source reading is claimed.',
    source_exposure='The worker saved the complete B873 derivation before reading its target proof. Earlier exposure to B874 and the checked graph prerequisites is explicitly disclosed. The full B873 original proof was read afterward by the worker and root. Frontier read the complete new argument and prerequisites, exact original statement and worker comparison; it did not reopen the original proof or certify its thirteen-arrow control.',
    scope=source['statement'],
    events=[
        ('/root/four_state_reproof', 'independent re-proof', 'Complete exact five-state theorem derived before the B873 target proof was opened; earlier B874 and checked prerequisite exposure explicitly retained.'),
        ('/root/four_state_reproof', 'targeted proof check', 'Complete later original-proof comparison; identical rank-one scope with no added bounded-homology assumption. No original thirteen-arrow control or primitive rerun claimed.'),
        ('root', 'targeted proof check', 'Complete derivation, printed proof, original-proof and prerequisite reading; actual graph/quotient maps, full-bar polynomial, all pattern cases and P5 second-cohomology pullback checked. Presentation and exact primary-source loci added.'),
        ('/root/frontier', 'targeted proof check', 'Complete new proof and exact prerequisite review, including the cellular polynomial and final P5 image; source comparison scope is explicitly bounded and no additional computation asserted.'),
    ],
    literature_keys=['FinArchiveTwenty', 'Quillen1973', 'MacLaneAct27', 'Hatcher2002'],
    source_tier_basis='Complete target-statement-first proof, later full original-source comparison, full root proof/prerequisite check and separate targeted review; actual maps retain the unconditional rational-square scope.',
    original_statement=source['statement'],
)
