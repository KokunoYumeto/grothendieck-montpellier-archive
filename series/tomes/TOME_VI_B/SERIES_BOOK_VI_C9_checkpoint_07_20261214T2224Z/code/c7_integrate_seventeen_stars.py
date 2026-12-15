#!/usr/bin/env python3
"""Print the complete B898 theorem after root's full reading; not run by worker."""
from datetime import datetime, timezone
import hashlib
import json
from c7_record_result import B, record_result


def main():
    assert not json.loads((B / 'records/checkpoint13_stream_timing.json').read_text())['source_freeze_active']
    draft = B / 'work_notes/c7_b898_seventeen_stars_draft.tex'
    draft_sha = 'a429bbc6c7c813117a7285e74074930a5e0a05c0e7867a3b6456abca47c9d613'
    assert hashlib.sha256(draft.read_bytes()).hexdigest() == draft_sha
    unit = json.loads((B / 'work_notes/c7_b898_original_postseal.json').read_text())
    assert unit['id'] == 'E:FINMON:C:seventeen-all-stars'
    assert hashlib.sha256(unit['statement'].encode()).hexdigest() == '55dfcb3fdfc88abb6f457a86366397123ba482cf594541b9920a6ef8c1dd7dfa'
    chapter = 'chapters/finmon_seventeen_stars_structural.tex'
    assert not (B / chapter).exists()
    text = draft.read_text() + r'''

\paragraph{Current verification scope.}
Root read the entire 684-line first proof before opening the original
or the new controls. Root subsequently read the full 300-line fresh
program, its complete report, the original proof and every metadata
field, the complete comparison, the local-group image correction,
the post-source integer-arithmetic program, and the complete 819-line
stable printable draft. The local-group correction was checked against
the literal rank-one idempotent example; the original first-save bytes
remain unchanged. Root did not rerun the finite program or read every
raw literal-data byte. The previous primary-source reading scopes for
Quillen's Proposition 2 and Theorem A, pp.~92--93, and Hatcher's
Theorem 3.19, p.~220, apply. No human expert review is claimed.
'''
    (B / chapter).write_text(text)
    checks = (
        'Root read every line of the 684-line statement-first proof before opening '
        'the original or new controls, then the complete 300-line control and its '
        '417-line report, the full original record and every metadata field, the '
        'complete 365-line comparison, the local-group image correction and its '
        'literal counterexample, the post-source integer-arithmetic program, and '
        'all 819 stable draft lines. The exact star budgets, actual orbit covers, '
        'trivial-right-action H2 comparison, two possible five-element sources, '
        'dual-number Tor=Q calculation, corner retractions and minimal-right-ideal '
        'arm removal were checked. No unresolved case or mathematical defect remains '
        'after the explicitly recorded image-scope correction. Root did not rerun '
        'the new finite program or read all raw action data. The final isolated '
        'two-pass pdfLaTeX build has two exit codes zero, eleven pages, fifteen '
        'actual external references, no number placeholders, no overfull boxes, '
        'errors or undefined/rerun warnings. It is not a full-book or visual check.'
    )
    credit = (
        'Exact original theorem: AI FINMON archive. Complete statement-first '
        'structural derivation, fresh definition control, original comparison '
        'and full printable proof: GPT-6 Astra Pro (OpenAI), ChatGPT Pro mode, '
        '/root/brief_review. Complete proof/control/source/draft reading and '
        'printing: root, same model. The printed sixteen-star, extreme-corner, '
        'projective-cover, ordinary-source-twelve, small-graph, P5-resolution '
        'and monoid-minimum results are credited as proved inputs at their '
        'exact scopes. Reasoning effort is not exposed. No human expert review '
        'or human-priority claim is made.'
    )
    exposure = (
        'Clean statement saved 2026-12-14T13:32:35.059236Z. Complete 684-line '
        'structural derivation saved 14:14:43.627001Z, SHA '
        '08b69aa1643c02b56b7f73e4479030579922fa895a97cbb742b60ef2df1eaa7f, '
        'with original proof, other metadata and all producers closed. Root '
        'first-proof reading receipt is 14:21:05.888257Z. New control finished '
        '14:21:44.483416Z; the complete original record was first opened '
        '14:22:08.221021Z. The local-group fixed-point sentence was explicitly '
        'restricted to its identity-idempotent image on full printable rereading '
        'at 14:31:24.465293Z, after original exposure, with all first-save bytes '
        'retained. The rank-one known-answer control already witnesses the need '
        'for this precision. All branches and finite outputs are unchanged. '
        'The original 20193947-case computation, catalogs and producers were '
        'not opened, replayed or validated. A separate post-source program '
        'checks only the original integer-profile counts and outcome-count sum.'
    )
    control = (
        'Fresh work_notes/c7_b898_control/verify.py checks 1036 positive profiles '
        'with leaf orders a>=b, all fifteen large-leaf profiles, and the unique '
        '(5,5,1,5,1) maximal singleton-leg profile. It enumerates every commuting '
        'five-state action for the four left core-choice maps and the two literal '
        'sources P5 and identity-adjoined L2 times C2: 132 actions, split into '
        '104 actual averaged binary covers, 20 strict corner retractions and '
        'eight explicit first-cohomology cocycles. Every resulting 17-arrow '
        'category passes all 657 composable associativity equations and all '
        'identity laws; each retraction or cocycle passes all 107 composable '
        'pair equations. All 64 one-column C2 Rees-coordinate equations pass. '
        'Three independently prescribed known-answer actions realize the three '
        'outcomes. The false commuting action is an actual right P5 action but '
        'has (k00 t)m=x00 and k00(tm)=x10, numeric residual 0 versus 2. '
        'Omitting the maximal singleton branch leaves the exact uncovered '
        '(5,5,1,5,1) tuple. This is a finite branch/budget control, not a census '
        'of all stars or a replay of the original large computation.'
    )
    names = [
        'c7_seventeen_stars_clean_statement_packet.json',
        'c7_b898_seventeen_stars_statement_first_complete.md',
        'c7_b898_seventeen_stars_presource_scope.json',
        'c7_b898_root_firstproof_review.json',
        'c7_b898_root_control_original_review.json',
        'c7_b898_root_final_review.json',
        'c7_b898_control/verify.py', 'c7_b898_control/report.json',
        'c7_b898_control/literal_actions.json',
        'c7_b898_control/profile_arithmetic_after_source.py',
        'c7_b898_control/profile_arithmetic_after_source.json',
        'c7_b898_original_postseal.json',
        'c7_b898_original_opening_scope.json',
        'c7_b898_seventeen_stars_postcomparison.md',
        'c7_b898_local_group_image_precision.md',
        'c7_b898_draft_precision_receipt.json',
        'c7_b898_seventeen_stars_draft.tex',
        'c7_b898_seventeen_stars_draft_first_save.tex',
        'c7_b898_seventeen_stars_draft_scope.json',
        'c7_b898_printable_check/report.json',
    ]
    assert all((B / 'work_notes' / name).is_file() for name in names)
    records = '; '.join('work_notes/' + name for name in names)
    human = dict(
        human_names='Daniel Quillen; Allen Hatcher',
        human_sources='Quillen1973; Hatcher2002',
        human_loci='Quillen1973 section1 Proposition2 p92 and TheoremA p93; Hatcher2002 section3.2 pp206-210 and Theorem3.19 p220. Previously recorded printed categorical and ordinary-act prerequisites.',
        human_reading='Previously recorded primary-page scopes apply. Current exact full proof, program/report, original, correction and draft reading scopes are stated in checks. No new external full-source or raw-census reading is claimed.',
    )
    stamp = record_result(
        row_id='B-00898', chapter=chapter,
        label='thm:finmon-seventeen-all-stars',
        title='Three-object stars through seventeen arrows', environment='theorem',
        after='chapters/finmon_sixteen_stars_structural', checks=checks, credit=credit,
        reason='Actual minimal-ideal projective covers, singleton-leg corner retractions and complete cardinality exhaustion settle every seventeen-arrow profile. The maximal five-state leg includes both possible source local groups. The final nilpotent source is settled by Tor=Q and the rank-one Mayer-Vietoris map; minimal-right-ideal legs are removed by their explicit translation-category contraction.',
        faithfulness='The full exact original theorem is proved for both star orientations, all finite corner monoids and commuting bisets, with identities counted. The source large enumeration is retained with its exact unread/unreplayed scope and is not used as an unverified premise. No additional hypothesis is inserted.',
        records=records, source_exposure=exposure, scope=unit['statement'],
        original_statement=unit['statement'],
        events=[
            ('/root/brief_review', 'independent re-proof', 'Complete structural derivation sealed with original and producers closed; exact local-group image sentence corrected after original exposure with first bytes retained and all branches unchanged.'),
            ('/root/brief_review', 'computation or formal certificate', control),
            ('root', 'targeted proof check', checks),
        ],
        literature_keys=['FinArchiveTwenty', 'Quillen1973', 'Hatcher2002'],
        source_tier_basis='Complete statement-first structural proof, explicit post-source image-scope precision, fresh definition controls, full original comparison and complete root reading.',
        **human,
    )
    with (B / 'DECISIVE_STEPS.md').open('a') as f:
        f.write('\n## C7 B898: the five-state image and the nilpotent-source tensor\n\n'
                'The decisive structural branches retain the actual local-group orbits of Xe and both possible order-five source ideals. Local groups fix the points in their idempotent image; the original broader wording is corrected explicitly with its rank-one counterexample preserved. In the remaining order-six source, U and V are the actual one-dimensional residue modules, so Tor1(U,Q)=Q. Its fixed-state corner map and the rank-one star Mayer-Vietoris map force all corner restrictions to vanish. The ordinary eM leg is removed through its explicit translation-category contraction. ' + control + '\n')
    with (B / 'HOW_THE_RUN_WORKED.md').open('a') as f:
        f.write('\n## C7 B898: completing the seventeen-arrow star theorem\n\n'
                'The exact statement was isolated before reading its target proof. The worker saved every structural branch and actual map, root read the complete first proof, and a fresh finite control checked the decisive five-state actions before the original was opened. The full original large-enumeration text and metadata are retained, with no producer or computation replay claimed. A full printable rereading narrowed one local-group sentence to its actual idempotent image; the first proof, first draft and first build receipt remain byte-preserved. The corrected complete proof and fresh control cover all cases. ' + credit + '\n')
    p = B / 'TOME.tex'
    t = p.read_text()
    anchor = r'\chapter*{New findings}'
    assert t.count(anchor) == 1
    t = t.replace(anchor, anchor + r'''
\paragraph{Three-object stars through seventeen arrows.}
Theorem~\ref{thm:finmon-seventeen-all-stars} completes the structural
star exclusion with all original corner monoids and commuting bisets.
The five-state boundary uses actual averaged covers or strict corner
retractions, and the nilpotent-source boundary uses the explicit
one-dimensional tensor and the global rank-one cohomology map.
''', 1)
    p.write_text(t)
    result = dict(
        printed_at_utc=stamp, completed_at_utc=datetime.now(timezone.utc).isoformat(),
        chapter=chapter, chapter_sha256=hashlib.sha256((B / chapter).read_bytes()).hexdigest(),
        worker_draft_sha256=draft_sha, checks=checks, control=control,
        exact_changes=['Append actual root reading scope and previously recorded classical locators.'],
        original_source_fault_found=False, original_producers_read_or_run=False,
        original_large_computation_validated=False,
        first_proof_image_wording_corrected_after_source=True,
    )
    (B / 'records/c7_seventeen_stars_integration.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: result[k] for k in ['printed_at_utc', 'chapter', 'chapter_sha256']}, indent=2))


if __name__ == '__main__':
    main()
