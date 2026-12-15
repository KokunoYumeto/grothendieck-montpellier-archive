#!/usr/bin/env python3
"""Print the complete checked six-state right-zero-corner theorem."""
import json
from c7_record_result import B, record_result

source = json.loads((B.parents[1] / 'inputs/TOME_VI_B/index/LIBRARY_UNITS.jsonl').read_text().splitlines()[438])
assert source['id'] == 'E:FINMON:C:right-zero-six-small-sources'
chapter = 'chapters/finmon_right_zero_six_small_sources.tex'
draft = B / 'work_notes/c7_b871_right_zero_six_draft.tex'
assert draft.exists() and not (B / chapter).exists()
draft.rename(B / chapter)
records = '; '.join('work_notes/' + name for name in [
    'c7_b871_right_zero_six_statement_derivation.md',
    'c7_b871_right_zero_six_original_comparison.md',
    'c7_b871_root_review.md',
])
record_result(
    row_id='B-00871', chapter=chapter,
    label='thm:finmon-right-zero-six-small-sources',
    title='Six states and a source of order at most eight', environment='theorem',
    after='chapters/finmon_right_zero_three_five_small_sources',
    checks='Complete 849-line B871 statement-first proof saved by /root/four_state_reproof before opening the original target proof; earlier B873/prerequisite exposure and root minimal-ideal contribution disclosed. Complete original-proof comparison afterward. Root read the entire derivation, comparison, original proof and printable draft, and freshly checked the full two-column localization and contracted-four persistence proofs. No fresh census/control computation claimed.',
    credit='Original assertion: GPT-6 Astra (OpenAI), AI-authored FINMON archive. Complete structural proof: GPT-6 Astra Pro (OpenAI), /root/four_state_reproof. Literal minimal-ideal reduction, full source-exposed proof/prerequisite review and explicit contracted-Rees quotient dependency: GPT-6 Astra Pro (OpenAI), root. Reasoning effort is not exposed by the runtime. No novelty or human-expert review asserted.',
    reason='The projective binary cover leaves at most three graph edges, whose complete oriented distribution is handled by explicit fixed-vertex, cycle-scalar, subgraph and quotient maps. The final disconnected mixed-P5 component is treated on the original source: its two-column ideal gives an actual contracted-Tor comparison, and its three-column ideal gives a low-degree row sequence forcing the exact graph retraction. This excludes every original source of order at most eight on at most six states.',
    faithfulness='Exact identity-adjoined two-element right-zero band, arbitrary source of order at most eight, all bisets of at most six states including the empty set, actual CP2 exclusion and the explicit seventeen-arrow profile retained. Eventual vanishing is used only on the original hypothetical CP2 realization; no stronger unconditional rational-square theorem is asserted.',
    records=records,
    human_names='Saunders Mac Lane; Allen Hatcher; Pavel Etingof and coauthors, through the exact proved bar and finite-algebra prerequisites',
    human_sources='MacLaneAct27; Hatcher2002; EtingofEtAl2011',
    human_loci='Mac Lane X section2 pp.281–283 for bars; Hatcher section3.2 pp.209–210 and Theorem3.19 p.220 for cup products and the projective-space ring; Etingof et al. Proposition3.5.3 and Theorem3.5.4 pp.46–47 through the proved finite-algebra prerequisites.',
    human_reading='Previously recorded primary loci are adopted through the proved prerequisites. Root freshly read full printed two-column localization and contracted-four persistence; the natural graph, connected Tor, projective cover, P5 and ordinary-act arguments were fully read in the current predecessor checks. No fresh whole-human-source reading is claimed.',
    source_exposure='The worker saved the complete B871 derivation before reading its target proof. Earlier B873 and checked prerequisite exposure, and root collaboration on the original minimal-ideal restriction, are explicit. The complete B871 original proof was read afterward by worker and root. Its original connected dependency and two finite controls are replaced structurally and not recertified.',
    scope=source['statement'],
    events=[
        ('/root/four_state_reproof', 'independent re-proof', 'Complete exact six-state theorem saved before B871 target-proof exposure; all previous graph/B873 input and parent minimal-ideal contribution disclosed.'),
        ('/root/four_state_reproof', 'targeted proof check', 'Full later source-proof comparison; every graph distribution matched, source controls replaced by actual maps and original-source algebra, with no computation/census recertification.'),
        ('root', 'targeted proof check', 'Read full derivation, printed proof and original proof; full two-column localization and contracted-four persistence freshly checked. Verified every map/degree range, character tensor constraint and final retraction. Printed exact Rees quotient algebra isomorphism and used the proved contracted-four theorem for both two-column shapes.'),
    ],
    literature_keys=['FinArchiveTwenty', 'MacLaneAct27', 'Hatcher2002', 'EtingofEtAl2011'],
    source_tier_basis='Complete target-statement-first proof with disclosed predecessor/root contribution, complete later original comparison and full root proof/prerequisite check; actual source and map scopes retained.',
    original_statement=source['statement'],
)
