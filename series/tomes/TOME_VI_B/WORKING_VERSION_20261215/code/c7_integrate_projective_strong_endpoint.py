#!/usr/bin/env python3
"""Integrate the fully proved B968 result after root's complete review.

Prepared but not executed by the worker. All mutations are in main().
The original B759 and B969 records are not modified by this helper.
"""
from datetime import datetime, timezone
import hashlib
import json
import csv

from c7_record_result import B, record_result


def main():
    assert not json.loads(
        (B / 'records/checkpoint14_stream_timing.json').read_text()
    )['source_freeze_active']
    p = B / 'work_notes/c7_b968_projective_strong_endpoint_draft.tex'
    draft_sha = '24aaf6ac4d04e3eccc80802c8ead84163eaec09ef0e0d8027f15711132b2b4c9'
    assert hashlib.sha256(p.read_bytes()).hexdigest() == draft_sha
    for name, digest in {
        'c7_b968_complete_statement_first.md': '6e789dcc27b325385d17a63329d07dc4ec7502df491518b6a51ac4995591644e',
        'c7_b968_controls/verify.py': 'c3e149ced76356b811048e204b330f7bfca4123a63d43f9a6c19362eac8feeed',
        'c7_b968_controls/report.json': '8247b83b269e75a02fa289f78bc28bf876fc9017067a1133b266840f2fbcfde5',
        'c7_b968_full_original_comparison.md': '3d80c52587106fa58454bb28d782a1beca8075e3798ea346b3afd7b0d1f8269a',
    }.items():
        assert hashlib.sha256((B/'work_notes'/name).read_bytes()).hexdigest() == digest
    isolated = json.loads((B/'work_notes/c7_b968_isolated/build_receipt.json').read_text())
    assert isolated['exit_code'] == 0 and not isolated['overfull_lines']
    assert isolated['draft_sha256'] == draft_sha
    inv = {row['row_id']: row for row in csv.DictReader((B/'INVENTORY.tsv').open(), delimiter='\t')}
    assert not inv['B-00968']['status']
    unit = json.loads(
        (B / 'work_notes/c7_b968_original_record_after_seal.json').read_text()
    )
    assert unit['id'] == 'E:FINMON:C:strong-pair-projective-endpoint21'
    assert hashlib.sha256(unit['statement'].encode()).hexdigest() == (
        '4f43ebcd86c80db7ab584e54208d5da45f1a3f2d2cbf16a1b9dbf6014a66e772'
    )
    chapter = 'chapters/finmon_strong_pair_projective_endpoint21.tex'
    assert not (B / chapter).exists()

    text = p.read_text() + r'''

\paragraph{Current complete reading scope.}
Root read and checked all 545 lines of the first proof before
opening the new control or original record. It then read all
480 lines of the new program, its complete 413-line report,
every field and the complete proof of the supplied original
record, the 373-line comparison, and the complete 574-line
stable printable draft. The actual orbit and class quotients,
the natural two-kernel comparison, both comma contractions,
and every composition of the final fold were checked. The
isolated build succeeds without an overfull box; its external
book references and bibliography were intentionally absent.
The six base
models and the separately checked opposite are finite controls;
root did not rerun them or inspect every raw literal-data entry.
No historical producer was opened or replayed. The comparison
retains the original B759 and B969 invocation scopes separately
and does not decide either of their original proof records.
Previously recorded primary-page readings apply to the classical
locators stated above; no new full-source human reading or
human expert review is claimed.
'''

    checks = (
        'Root fully read and checked the 545-line first proof before the '
        'new controls and original. Root subsequently read all 480 program '
        'lines, all 413 report lines, every field and the complete proof of '
        'the supplied original B968 JSON record, the entire 373-line '
        'comparison and all 574 stable draft lines. The exact grc and arrow '
        'budgets, rational orbit functor, class-dependent affine quotient, '
        'retained final tensor term, natural identification of the two '
        'degree-two kernels, actual one-sided comma maps, every composition '
        'of the strict fold, and the effective dual were checked. No gap '
        'was found. The isolated Tectonic build at 15:13:12.014332 UTC '
        'has no overfull box; its initial running-title and inline-fiber '
        'layout problems were corrected without changing the mathematics. '
        'The isolated wrapper deliberately omitted external book references '
        'and bibliography, so those are outside that isolated check. '
        'Root did not rerun the fresh program or inspect every raw literal '
        'model/profile entry. Full-book build and visual checks follow at '
        'the next checkpoint.'
    )
    credit = (
        'Original theorem: AI FINMON archive. Complete target-source-closed '
        'derivation, fresh definition control, full original comparison, '
        'and printable proof: GPT-6 Astra Pro (OpenAI), '
        '/root/four_state_reproof. Complete proof/control/source/draft review '
        'and integration: root, same model. The printed categorical Rees, '
        'categorical band Tor, projective orbit comparison, two-row and '
        'two-point-cover results, one-sided deletion, global lower17, and '
        'unconditional order-nine act theorem are credited at their '
        'exact proved scopes. This is not a claim that those prerequisites '
        'were independently invented here. Reasoning effort is not exposed; '
        'no human expert review or human-priority claim is made.'
    )
    exposure = (
        'The exact B968 statement was seen in the earlier B731 comparison '
        'and reread with identifying/status fields for this task. The '
        'complete 545-line proof was sealed 2026-12-14T14:52:27.060681Z, '
        'SHA 6e789dcc27b325385d17a63329d07dc4ec7502df491518b6a51ac4995591644e, '
        'with target proof, remaining metadata, producers, and any new '
        'root B968 proof closed. The fresh control ran '
        '14:59:09.316284--14:59:09.379458Z before original exposure. The '
        'entire supplied original JSON record was first opened '
        '14:59:22.175974Z and read in full; the historical TeX pathname '
        'was treated as a locator, not a local full-reading claim. The '
        'source B759/B969 exact statements were subsequently identified, '
        'and separate new proofs were saved before their proof fields '
        'were opened. Those records remain outside this integration. '
        'No historical producer or computation was opened or replayed.'
    )
    control = (
        'The new definition code constructs six base categories with 1011 '
        'composable products, 8396 associativity equations, and 250 '
        'identity equations. The actual opposite of the final model adds '
        '183 products, 1605 associativity equations, and 42 identity '
        'equations. It verifies a genuine affine quotient from stalks '
        '(4,2) to (2,1), with 48 affine and 240 scalar balancing equations; '
        'the two full comma contractions; a strict 21-to-11-arrow fold '
        'onto an ordinary cone over a seven-element monoid; and actual '
        'orbit quotients for a projective left-zero sink and a C2 sink '
        'with rational augmentation splitting. All 284 necessary integer '
        'profiles are classified; omitting the final fold leaves four. '
        'A valid 22-arrow category with nonsingleton removed stalk makes '
        'the proposed fold fail exactly at F(s_z1 u)=s_a1 whereas '
        'F(s_z1)F(u)=s_a0. This tests that map hypothesis, not the '
        '21-arrow theorem. No category census, arbitrary-act enumeration, '
        'or computed cohomology rank is claimed.'
    )
    files = [
        'c7_b968_clean_statement_packet.json',
        'c7_b968_complete_statement_first.md',
        'c7_b968_complete_statement_first_receipt.json',
        'c7_b968_root_first_proof_full_review.json',
        'c7_b968_controls/verify.py',
        'c7_b968_controls/report.json',
        'c7_b968_controls/literal_models.json',
        'c7_b968_controls/necessary_profiles.json',
        'c7_b968_controls/README.md',
        'c7_b968_original_record_after_seal.json',
        'c7_b968_original_exposure_receipt.json',
        'c7_b968_root_control_original_review.json',
        'c7_b968_root_draft_comparison_review.json',
        'c7_b968_full_original_comparison.md',
        'c7_b968_projective_strong_endpoint_draft.tex',
        'c7_b968_complete_draft_receipt.json',
        'c7_b968_isolated/build_receipt.json',
    ]
    assert all((B / 'work_notes' / name).is_file() for name in files)
    records = '; '.join('work_notes/' + name for name in files)
    human = dict(
        human_names='Daniel Quillen; Saunders Mac Lane; Allen Hatcher',
        human_sources='Quillen1973; MacLaneAct27; Hatcher2002',
        human_loci=(
            'Quillen1973 section1 Proposition2 and TheoremA pp.92--93; '
            'MacLaneAct27 V section8 Proposition8.3 and Theorem8.4 p.162; '
            'Hatcher2002 Theorem3.2 pp.195--197, Proposition3.10 p.210 '
            'and Theorem3.19 p.220. Previously recorded printed '
            'categorical and order-nine prerequisite proofs.'
        ),
        human_reading=(
            'Previously recorded primary-page readings apply. The '
            'complete new proof/control/original/comparison/draft scopes '
            'are stated in checks. No new external full-source or '
            'human expert review is claimed. Miller is used only in '
            'the explicitly scoped comparison of the original route.'
        ),
    )
    after = 'chapters/finmon_eighteen_three_strong_component'

    (B / chapter).write_text(text)
    stamp = record_result(
        row_id='B-00968', chapter=chapter,
        label='cor:finmon-strong-pair-projective-endpoint21',
        title='A strong pair and a projective endpoint',
        environment='corollary', after=after, checks=checks, credit=credit,
        reason=(
            'Exact projective orbit reduction and Rees counts leave local '
            'profiles (3,2) and (1,1), with at most two nonidentity '
            'outside source actors and an at-most-nine-element retained '
            'corner. A natural tensor-functional state quotient makes '
            'the one-row stalk a singleton. Actual one-sided deletions '
            'or a checked strict fold, with its natural H2 comparison, '
            'then transfer every chosen class to the unconditional '
            'order-nine ordinary-act cup obstruction.'
        ),
        faithfulness=(
            'The full original <=21 three-object assertion, arbitrary '
            'compatible stalks, unrestricted finite source and endpoint '
            'groups, right-projective sink and effective left-projective '
            'source dual are retained. The proof does not transfer '
            'finite homotopy type through a rational quotient. The '
            'original B759/B969 invocation chain is compared with exact '
            'scope but neither original status is changed by this entry. '
            'No original-source fault has been established.'
        ),
        records=records, source_exposure=exposure,
        scope=unit['statement'], original_statement=unit['statement'],
        events=[
            ('/root/four_state_reproof', 'independent re-proof',
             'Complete 545-line statement-first proof sealed with target '
             'proof and producers closed; all proved inputs disclosed.'),
            ('/root/four_state_reproof', 'computation or formal certificate',
             control),
            ('root', 'targeted proof check', checks),
        ],
        literature_keys=['FinArchiveTwenty', 'Quillen1973',
                         'MacLaneAct27', 'Hatcher2002'],
        source_tier_basis=(
            'Complete target-source-closed derivation, exact natural '
            'bar and category maps, fresh literal controls, full root '
            'proof review, and complete original-record comparison.'
        ),
        **human,
    )
    with (B / 'DECISIVE_STEPS.md').open('a') as f:
        f.write(
            '\n## C7 B968: a singleton class quotient and the actual corner\n\n'
            'The decisive class construction extends its H2 functional '
            'across the natural tensor injection and takes its actual '
            'finite coordinate images. The one-row stalk becomes a '
            'singleton. Both tensor terms, including W tensor P, have '
            'literal corner identifications; their kernels therefore '
            'identify the actual inclusion in H2. This supplies the '
            'needed degree-two surjection for the strict final fold. '
            + control + '\n'
        )
    with (B / 'HOW_THE_RUN_WORKED.md').open('a') as f:
        f.write(
            '\n## C7 B968: direct structural completion before source comparison\n\n'
            'The original B731 comparison identified the next pending '
            'projective-endpoint theorem. Its exact statement was used '
            'to derive and seal the entire proof before the B968 original '
            'was opened. The new proof is complete at arbitrary stalk '
            'sizes and retains every map. The original source uses '
            'separate finite-target and trivial-endpoint entries; their '
            'comparison and later new derivations remain separately '
            'scoped. ' + credit + '\n'
        )
    p = B / 'TOME.tex'
    tome = p.read_text()
    anchor = r'\chapter*{New findings}'
    assert tome.count(anchor) == 1
    tome = tome.replace(anchor, anchor + r'''
\paragraph{Strong pairs with a projective endpoint through twenty-one arrows.}
Corollary~\ref{cor:finmon-strong-pair-projective-endpoint21}
handles arbitrary crossing stalks and the full effective dual.
Its actual affine class quotient makes the one-row stalk a
singleton; the resulting comma deletion or strict fold transfers
the class to an ordinary act over a monoid of order at most nine.
''', 1)
    p.write_text(tome)
    result = dict(
        printed_at_utc=stamp,
        completed_at_utc=datetime.now(timezone.utc).isoformat(),
        chapter=chapter,
        chapter_sha256=hashlib.sha256((B / chapter).read_bytes()).hexdigest(),
        worker_draft_sha256=draft_sha,
        exact_changes=['Append complete root reading and exact verification scope.'],
        checks=checks, control=control,
        original_source_fault_found=False,
        original_producer_opened=False,
        original_computation_replayed=False,
        other_original_statuses_changed=[],
    )
    (B / 'records/c7_projective_strong_endpoint_integration.json').write_text(
        json.dumps(result, indent=2) + '\n'
    )
    print(json.dumps({key: result[key] for key in [
        'printed_at_utc', 'chapter', 'chapter_sha256'
    ]}, indent=2))


if __name__ == '__main__':
    main()
