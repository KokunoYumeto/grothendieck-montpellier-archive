#!/usr/bin/env python3
"""Print the exact B731 theorem and its two complete checked proofs.

Prepared for root's review and execution. Merely parsing this file changes
nothing in the book; every mutation is confined to main().
"""
from datetime import datetime, timezone
import hashlib
import json

from c7_record_result import B, record_result


def main():
    assert not json.loads(
        (B / 'records/checkpoint13_stream_timing.json').read_text()
    )['source_freeze_active']
    p = B / 'work_notes/c7_b731_eighteen_strong_draft.tex'
    draft_sha = '2e16baa487ba673b74449624d7e1898202001a069d31989c86466659023c2151'
    assert hashlib.sha256(p.read_bytes()).hexdigest() == draft_sha
    unit = json.loads(
        (B / 'work_notes/c7_b731_original_record_after_seal.json').read_text()
    )
    assert unit['id'] == 'E:FINMON:C:eighteen-three-strong-component'
    statement_sha = '13f2262dc4b349bf302af37e73adf2d3f1bb2f0f2aecc3db189e4e33d73d2c0f'
    assert hashlib.sha256(unit['statement'].encode()).hexdigest() == statement_sha
    chapter = 'chapters/finmon_eighteen_three_strong_component.tex'
    assert not (B / chapter).exists()

    text = p.read_text() + r'''

\paragraph{Current verification scope.}
Root read all 624 lines of the worker's first proof before opening
the new controls and original record, after separately sealing a
complete 237-line proof. Root then read the complete 337-line
definition control, its 274-line report, the full original record
and all 67 proof lines, the 581-line comparison, all 765 lines of
the stable printable draft, the 119-line parity supplement, and its
775-line report. Both complete proofs and their actual category,
comma, projective, and kernel maps were checked. The isolated build
succeeded without an overfull box. Root did not rerun these programs
or inspect every entry of the raw literal data and necessary-profile
files. The original producers were not opened or replayed. The
broader original assertions B867, B954, and B968 remain outside this
verification; the exact profiles needed here are established by the
maps in the proofs above. Previously recorded primary-page readings
apply to Quillen's Proposition 2 and Theorem A, pp.~92--93, and
Hatcher's Theorem 3.19, p.~220. No human expert review is claimed.
'''

    checks = (
        'Root separately sealed a complete 237-line proof before reading the '
        'worker proof or original. Root then read every line of the separate '
        '624-line first proof before the controls and original, all 337 lines '
        'of the new definition program and its 274-line report, the complete '
        'original record and all 67 proof lines, all 581 comparison lines and '
        '765 stable draft lines, and the complete 119-line parity supplement '
        'with its 775-line report. The exact retract commas, opposition map, '
        'Rees budgets, binary projectives, unital one-row quotient and section, '
        'relative cup supports, actual join realization, final comma deletion, '
        'and distinct two-character Ext parity were checked. No mathematical '
        'gap was found. Root did not rerun the programs or inspect every raw '
        'literal-data/profile entry. The isolated build at 14:29:29.239329 UTC '
        'succeeded with no overfull box; full-book composition and visual '
        'checks follow at the next checkpoint.'
    )
    credit = (
        'Exact original theorem: AI FINMON archive. Two complete statement-first '
        'derivations: GPT-6 Astra Pro (OpenAI), root and '
        '/root/four_state_reproof. Fresh literal controls, post-exposure parity '
        'supplement, complete original comparison, and full two-method draft: '
        '/root/four_state_reproof. Complete proof/control/source/draft review '
        'and printing: root, same model. The printed categorical Rees, strong '
        'minimum 23, seventeen-arrow strong-pair bound, lower 16, projective '
        'binary-cover, object-partition, and categorical two-row results are '
        'credited at their exact proved scopes. Reasoning effort is not exposed; '
        'no human expert review or human-priority claim is made.'
    )
    exposure = (
        'Root complete proof, 237 lines, sealed 2026-12-14T13:57:04.177802Z, '
        'SHA e2f2900ddaf2959c2af1d1bcccd539da1836b157e2f55662352101c7d4c5dbd5. '
        'Worker complete proof, 624 lines, sealed 14:07:59.899419Z, SHA '
        '18623db0e0e5e7a00f0345efd228606c68da43158ea71d9e05053855addad989, '
        'with the root proof and original proof/other metadata/producers closed. '
        'Prior proved prerequisites, including the previously compared B903 '
        'projective method, were disclosed. The first fresh control ran '
        '14:12:24.592173--14:12:24.606027Z before root-proof and original '
        'exposure. The worker subsequently read all 237 root-proof lines and '
        'first opened the complete supplied original JSON record at '
        '14:12:49.240805Z. The separate parity supplement ran at '
        '14:18:12.633892Z after those readings. Root first-proof and full-review '
        'receipts preserve its complete reading scopes. The historical TeX '
        'locator identifies the archive source; the supplied JSON proof was '
        'actually read. Broader B867/B954/B968 proof fields and their producers '
        'remain closed and are not globally adjudicated here. No historical '
        'producer or computation was opened or replayed.'
    )
    control = (
        'The new definition program constructs six specified literal categories '
        'and checks 640 composable products, 4174 associativity equations, and '
        '208 identity equations. Four 18-arrow residual models verify the '
        'actual retained full categories with 6, 7, 9, and 10 arrows and their '
        'comma contractions. The wrong fixed column fails the comma component '
        'equation where two columns occur; deleting the other source object '
        'produces three comma components, so that attempted criterion is '
        'rejected. The 18-arrow P5-sink model verifies the actual binary '
        'projective with fibers (2,1,2), while the unprojected representable '
        'has a three-point fiber. The 14-arrow one-row model verifies the '
        'quotient, unital section, and natural transformation; sending the '
        'new identity to a minimal idempotent fails unitality. All 1500 '
        'necessary integer profiles are covered; removing the final comma '
        'branch leaves eight profiles. This is a numerical budget control, '
        'not a realizability census. The separate post-exposure supplement '
        'reads the four saved residual models and checks 32 projector '
        'idempotence equations, 240 naturality equations, 72 kernel-arrow '
        'matrices, and 492 character-product equations. Omitting the third '
        'row breaks the proposed kernel basis under an actual band actor. '
        'No numerical Ext computation or homotopy certification is claimed.'
    )

    files = [
        'c7_b731_clean_statement_packet.json',
        'c7_b731_root_clean_statement_packet.json',
        'c7_b731_root_complete_preoriginal.md',
        'c7_b731_root_complete_preoriginal_scope.json',
        'c7_b731_complete_statement_first.md',
        'c7_b731_complete_statement_first_receipt.json',
        'c7_b731_controls/verify.py',
        'c7_b731_controls/report.json',
        'c7_b731_controls/literal_models.json',
        'c7_b731_controls/necessary_profiles.json',
        'c7_b731_controls/check_parity.py',
        'c7_b731_controls/parity_report.json',
        'c7_b731_original_record_after_seal.json',
        'c7_b731_original_exposure_receipt.json',
        'c7_b731_full_original_comparison.md',
        'c7_b731_eighteen_strong_draft.tex',
        'c7_b731_complete_draft_receipt.json',
        'c7_b731_root_firstproof_review.json',
        'c7_b731_root_full_review.json',
        'c7_b731_isolated/build_receipt.json',
    ]
    assert all((B / 'work_notes' / name).is_file() for name in files)
    records = '; '.join('work_notes/' + name for name in files)
    human = dict(
        human_names='Daniel Quillen; Allen Hatcher',
        human_sources='Quillen1973; Hatcher2002',
        human_loci=(
            'Quillen1973 section 1 Proposition 2 p.92 and Theorem A p.93; '
            'Hatcher2002 Theorem 3.19 p.220. Previously recorded categorical '
            'Rees, projective-cover, strong minimum, and categorical-act inputs.'
        ),
        human_reading=(
            'Previously recorded primary-page scopes apply. All current new '
            'proof, program/report, original-record, comparison, and final '
            'draft lines specified in checks were read by root. No new external '
            'full-source, expert review, or raw-census reading is claimed.'
        ),
    )
    after = 'chapters/finmon_eighteen_five_acyclic_scope'

    # All local validation precedes the first book mutation.
    (B / chapter).write_text(text)
    stamp = record_result(
        row_id='B-00731', chapter=chapter,
        label='thm:finmon-eighteen-three-strong-component',
        title='Three-object strong-component exclusion through eighteen',
        environment='theorem', after=after, checks=checks, credit=credit,
        reason=(
            'Exact Rees and stalk budgets reduce the only uncovered '
            '18-arrow profile to a 14-arrow strong source. The first proof '
            'contracts the actual comma of the inclusion retaining its '
            'three-row object and sink, producing a homotopy-equivalent '
            'category with at most ten arrows. The second complete proof '
            'constructs an actual projective cover whose augmentation '
            'kernel is two copies of one character, forcing even rational '
            'second Betti number. All other profiles are handled by '
            'explicit quotient, binary-projective, join, and relative cup maps.'
        ),
        faithfulness=(
            'The exact original assertion for every three-object finite '
            'category with at most 18 arrows and a nonsingleton strongly '
            'connected component is proved. No restriction is imposed on '
            'corner monoids, crossing actions, or projectivity of the '
            'singleton corner. Both complete proofs are retained. The '
            'comparison proves every needed small original profile directly '
            'without asserting the unreviewed full scopes of B867, B954, '
            'or B968. No original-source defect has been established.'
        ),
        records=records, source_exposure=exposure,
        scope=unit['statement'], original_statement=unit['statement'],
        events=[
            ('root', 'independent re-proof',
             'Complete 237-line derivation sealed with worker proof and '
             'original closed; distinct character-parity endpoint.'),
            ('/root/four_state_reproof', 'independent re-proof',
             'Complete 624-line derivation sealed with root proof and '
             'original closed; exact prior proved inputs disclosed and '
             'actual comma-inclusion endpoint retained.'),
            ('/root/four_state_reproof', 'computation or formal certificate',
             control),
            ('root', 'targeted proof check', checks),
        ],
        literature_keys=['FinArchiveTwenty', 'Quillen1973', 'Hatcher2002'],
        source_tier_basis=(
            'Two separately sealed complete proofs with actual maps, fresh '
            'definition controls, a separately scoped parity-module check, '
            'and complete original theorem comparison.'
        ),
        **human,
    )

    with (B / 'DECISIVE_STEPS.md').open('a') as f:
        f.write(
            '\n## C7 B731: the eighteen-arrow strong-pair endpoint\n\n'
            'The remaining source has three rows at one object and one at '
            'the other. The full inclusion retaining the three-row object '
            'has an explicitly contracted comma and a target of at most '
            'ten arrows. The second complete proof uses the actual '
            'projective fibers (3,1,1); its augmentation kernel is the '
            'direct sum of two identical character modules, so its Ext '
            'contribution has even dimension. ' + control + '\n'
        )
    with (B / 'HOW_THE_RUN_WORKED.md').open('a') as f:
        f.write(
            '\n## C7 B731: preserving two complete endpoint methods\n\n'
            'Root and worker separately sealed full proofs before their '
            'mutual or original-source comparison. The first fresh program '
            'was executed before those exposures; the later parity '
            'supplement is explicitly marked as post-exposure. The full '
            'printed chapter retains both methods and all actual maps. '
            'The broader source dependencies remain separate original '
            'targets; their exact small profiles here were proved '
            'directly. ' + credit + '\n'
        )
    p = B / 'TOME.tex'
    tome = p.read_text()
    anchor = r'\chapter*{New findings}'
    assert tome.count(anchor) == 1
    tome = tome.replace(anchor, anchor + r'''
\paragraph{Three-object strong components through eighteen arrows.}
Theorem~\ref{thm:finmon-eighteen-three-strong-component} excludes
every such category with a nonsingleton strongly connected component.
Two complete proofs resolve the last profile: an actual full inclusion
with contracted comma reduces it to at most ten arrows, and an actual
projective kernel consisting of two identical characters forces an
even second Betti number.
''', 1)
    p.write_text(tome)

    result = dict(
        printed_at_utc=stamp,
        completed_at_utc=datetime.now(timezone.utc).isoformat(),
        chapter=chapter,
        chapter_sha256=hashlib.sha256((B / chapter).read_bytes()).hexdigest(),
        worker_draft_sha256=draft_sha,
        exact_changes=[
            'Append the actual complete root reading and previously recorded '
            'primary-page scope; preserve both complete proof bodies.'
        ],
        checks=checks, control=control,
        original_source_fault_found=False,
        original_source_scope=(
            'Exact B731 theorem and all required small profiles checked; '
            'broader B867/B954/B968 proofs remain unadjudicated.'
        ),
        original_producer_opened=False,
        original_computation_replayed=False,
    )
    (B / 'records/c7_eighteen_strong_integration.json').write_text(
        json.dumps(result, indent=2) + '\n'
    )
    print(json.dumps({key: result[key] for key in [
        'printed_at_utc', 'chapter', 'chapter_sha256'
    ]}, indent=2))


if __name__ == '__main__':
    main()
