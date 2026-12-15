#!/usr/bin/env python3
"""Prepare B921/B930 printing; root fills actual reading scopes before running.

This file was prepared without executing it or modifying included sources.
The immutable worker drafts and proof seals remain the audit originals.
"""
import csv
import hashlib
import json
from datetime import datetime, timezone
from c7_record_result import B, record_result

# Root supplies only checks actually completed. No root reading is presumed.
ROOT_REVIEW = {
    'B-00921': 'Root read every line of the 86-line first proof before opening either original snapshot. Root then read the whole original proof and every metadata field, all 160 comparison lines, all 88 lines of the new control and all 768 report lines including every one of the 78 budget records, all 151 stable draft lines, the 121-line separate worker review, and the isolated-build receipt. The source formula, two integer bounds, literal functor and contraction equations were checked. No mathematical defect found. One aggregated tool display truncated part of the report; root then reread the entire report in an untruncated call. Root did not rerun the control or read every raw literal-data byte. The full uncapped input had already been read and checked in this run. The original source producers remain unopened and unreplayed.',
    'B-00930': 'Root read every line of the separate 88-line first proof before opening either original snapshot. Root then read the whole original proof and every metadata field, all 202 comparison lines and the 38-line post-comparison H4 proof, all 88 control-code lines and all 768 report lines including the complete integer-budget list, all 244 stable draft lines, the 121-line separate worker review, and the isolated-build receipt. Both short proofs and the full original route with its explicit comma and support maps were checked; the order-three module boundary is preserved. No mathematical defect found. The truncated first report display was followed by a full untruncated rereading. Root did not rerun the control or read every raw literal-data byte. The uncapped and fourth-homology inputs were already fully read and checked in this run. No original producer was opened or replayed.',
    'human_primary_reading': 'The previously recorded primary-page readings apply: Quillen1973 section1 Proposition2 p92 and Theorem A p93; Hatcher2002 Theorem3.19 p220, section3.2 and the recorded Mayer--Vietoris scopes; Mac Lane at the recorded module/bar scopes. No new external whole-source reading or human expert review is claimed.',
}
# Root may add a completed independent-review receipt after reading it.
EXTRA_REVIEW_RECORDS = ['work_notes/c7_b921_b930_worker_review.md']

DATA = [
    dict(row_id='B-00921', number='921',
         draft='work_notes/c7_b921_sixteen_five_six_objects_draft.tex',
         draft_sha='cb241baad7aa4b52970fc40d4af4cbfae2ec691d84e58e370c35b634d5078c1c',
         statement_sha='0674308ce87f6ab94b95e204ec5a360f57cf31e94ba211b457f873fc66c1b96a',
         chapter='chapters/finmon_sixteen_five_six_objects.tex',
         label='thm:finmon-sixteen-five-six-objects',
         title='Five or six objects through sixteen arrows',
         after='chapters/finmon_all_category_excess_eight_all_orders',
         seal='2026-12-14T13:23:48.652129Z',
         proof_sha='d3a4c5c79dc5bf41508c45eac3e72d3480abe496de11d364dcaf349956aa76fa',
         original_read='2026-12-14T13:25:03.317530Z',
         reason='Apply the fully proved uncapped theorem to the unchanged category through its literal identity functor. Projective-plane homotopy type would require at least18 arrows at five objects and at least20 at six, contradicting sixteen. Both object counts are included without connectedness, retract, corner, or support assumptions.',
         original_scope='The complete original support/decorated-category enumeration, all historical totals and all metadata were read after the seal. Its 8301658/51458 finished-table totals and bar gates are retained as source-reported computations; no original producer, corner catalogue, or retained stream was opened or replayed.',
         addition=r'\citet[\S1, Proposition~2, p.~92]{Quillen1973} supplies the natural-transformation homotopies used in the controls. '),
    dict(row_id='B-00930', number='930',
         draft='work_notes/c7_b930_sixteen_seven_objects_draft.tex',
         draft_sha='5f9800c1624b889d4ef11c865f4055290637c390458a2f87dc11678008edc506',
         statement_sha='5445d9e24e15be8b178894ebe9f7f2ff88871bc42d8475b6d438fcc0da1910d1',
         chapter='chapters/finmon_sixteen_seven_objects.tex',
         label='thm:finmon-sixteen-seven-objects',
         title='At least seven objects through sixteen arrows',
         after='chapters/finmon_sixteen_five_six_objects',
         seal='2026-12-14T13:23:48.652321Z',
         proof_sha='4198c018f4dab1eff2bbb1845c9e4b1b255c6caf8017dda919f362ffa8205292',
         original_read='2026-12-14T13:25:03.319893Z',
         reason='The uncapped theorem applied through Id_C requires at least2k+8>=22 arrows. Identities give k<=n<=16, so this treats the unbounded object quantifier exactly. A second, explicitly post-exposure complete proof uses connectedness under the CP2 assumption and the already proved n<=2k+2 fourth-homology lemma. The full original structural route is retained with actual retract and one-sided comma maps, the literal singleton-support functor, semisimple strict-object bars, and precisely order-three act Tor vanishing.',
         original_scope='The complete structural original proof and every metadata field were read after the separate seal. Its full route has been preserved with exact maps and scopes. The second H4 proof was written after original exposure, never described as a second independent pre-exposure derivation. No original producer was opened or replayed.',
         addition=r'\citet[\S1, Proposition~2 and Theorem~A, pp.~92--93]{Quillen1973} supplies the natural-transformation and comma-category comparisons used below. '),
]
CONTROL_HASHES = {
    'work_notes/c7_b921_b930_control/verify.py': '72357e6d9029321dc4b2d1badeebb5d47f927e6f4deff99a94365e76b9c08893',
    'work_notes/c7_b921_b930_control/report.json': '7542c96eba05936dd76ded043289068db9fe1740d73b5d1026930c94813bb6de',
    'work_notes/c7_b921_b930_control/literal_categories.json': 'f0f31955fbd4bdd1be6381d8c70dcfc31b72143e6a9173fd0e68da3d1fd95e1a',
}
CONTROL = ('Fresh standard-library program checks all78 identity-inclusive integer budgets:23 at five/six objects and55 at seven through sixteen. Four literal categories satisfy98 composable products and identity-functor product equations and156 associativity equations. A thin five-object chain and six/seven-object terminal stars give39 verified naturality equations and known contractible nerves. A four-object16-arrow parallel star rejects the attempted input inequality16<=15 with residual1 and rejects the proposed terminal contraction on9 arrows; the first residual consists of the distinct arrows a_1,0 and a_1,1. That negative example is not claimed to realize CP2. These are finite definition controls, not a category census or a new proof of the uncapped input.')
WORKER_CHECKS = ('The worker read the complete803-line printed uncapped theorem, then saved two separate complete statement-first deductions,86 and88 lines, before either original was opened. The fresh88-line control completed2026-12-14T13:24:48.094452Z, before original exposure. Every original proof and metadata field was then read and compared. The two complete151/244-line drafts preserve the exact original assertions and all additional complete routes at their actual chronology. Static checking found19 unique new labels, no missing theorem/equation reference labels, and no manual equation tags. Two isolated pdftex passes using the actual book preamble completed13:38:36Z with return codes0/0, no errors, overfull boxes, or missing characters; external reference warnings were expected in the isolated document. Both draft hashes remained unchanged. No full-book build or current-chapter visual PDF inspection is claimed by this worker.')


def atomic_text(path, text):
    temp = path.with_name(path.name + '.tmp')
    temp.write_text(text)
    temp.replace(path)


def preflight():
    for key in ('B-00921', 'B-00930'):
        value = ROOT_REVIEW[key]
        if not isinstance(value, str) or not value.strip():
            raise SystemExit('Root must fill the actual completed reading scope for ' + key + ' before execution. No files have been modified.')
    for name, expected in CONTROL_HASHES.items():
        assert hashlib.sha256((B/name).read_bytes()).hexdigest() == expected, name
    inventory = {r['row_id']: r for r in csv.DictReader((B/'INVENTORY.tsv').open(), delimiter='\t')}
    tome = (B/'TOME.tex').read_text()
    assert tome.count(r'\chapter*{New findings}') == 1
    assert tome.count(r'\input{chapters/finmon_all_category_excess_eight_all_orders}') == 1
    prepared = []
    for d in DATA:
        assert not inventory[d['row_id']]['status'], d['row_id']
        assert not (B/d['chapter']).exists(), d['chapter']
        raw = (B/d['draft']).read_bytes()
        assert hashlib.sha256(raw).hexdigest() == d['draft_sha'], d['draft']
        original = B/('work_notes/c7_b' + d['number'] + '_original_record_after_complete_save.json')
        unit = json.loads(original.read_text())
        assert hashlib.sha256(unit['statement'].encode()).hexdigest() == d['statement_sha']
        text = raw.decode()
        assert text.count(r'\sourcecredit{') == 1
        text = text.replace(r'\sourcecredit{', r'\sourcecredit{' + d['addition'], 1)
        prepared.append((d, unit, text))
    return prepared


def records_for(d):
    prefix = 'work_notes/c7_b' + d['number']
    records = [prefix + suffix for suffix in (
        '_clean_statement_packet.json', '_complete_statement_first.md',
        '_complete_statement_first_scope.json', '_original_record_after_complete_save.json',
        '_original_exposure_receipt.json', '_full_original_comparison.md',
        '_full_comparison_scope.json')]
    records += [d['draft'], d['draft'].removesuffix('.tex') + '_scope.json']
    records += list(CONTROL_HASHES)
    records += ['work_notes/c7_b921_b930_isolated/build_receipt.json',
                'work_notes/c7_b921_b930_complete_manifest.json']
    if d['number'] == '930':
        records += ['work_notes/c7_b930_postcomparison_h4_route.md']
    records += EXTRA_REVIEW_RECORDS
    return '; '.join(records)


def main():
    prepared = preflight()  # All completeness checks precede any mutation.
    receipts = []
    for d, unit, text in prepared:
        atomic_text(B/d['chapter'], text)
        checks = WORKER_CHECKS + ' Root actual reading and verification: ' + ROOT_REVIEW[d['row_id']]
        credit = ('Exact original theorem and historical method: credited AI FINMON archive. Separate complete statement-first proof, new finite control, full original comparison and printable draft: GPT-6 Astra Pro (OpenAI), /root/minimum25_reproof. Root verification and printing: same model, with the exact completed scope recorded in the root checks. The already printed uncapped and fourth-homology inputs are credited as prerequisites, not newly proved by this corollary. Reasoning effort is not exposed; no human expert review or priority claim.')
        exposure = ('Complete statement-first proof sealed ' + d['seal'] + ', SHA256 ' + d['proof_sha'] + '. Fresh control completed2026-12-14T13:24:48.094452Z. Full original first read ' + d['original_read'] + '. ' + d['original_scope'] + ' Root exposure and reading scope: ' + ROOT_REVIEW[d['row_id']])
        human_reading = ROOT_REVIEW['human_primary_reading'] or ('Previously recorded primary-page scopes apply. This integration does not claim a new external primary-source reading. The worker read the complete printed all-orders theorem and the exact printed fourth-homology/local-module comparisons used here; the first proof records its prior B682/B965 dependency exposure.')
        stamp = record_result(
            row_id=d['row_id'], chapter=d['chapter'], label=d['label'], title=d['title'],
            environment='theorem', after=d['after'], checks=checks, credit=credit,
            reason=d['reason'], faithfulness='The full exact original statement is proved with its identity-inclusive count and no additional hypothesis. The comparison functor for each short proof is Id_C on every object, arrow and nerve string. All connectedness, retract, support and small-corner conditions in the original B930 route are internal reductions with their actual maps. Historical computation scopes and post-exposure additions remain explicit.',
            records=records_for(d), human_names='Daniel Quillen; Allen Hatcher; Saunders Mac Lane',
            human_sources='Quillen1973; Hatcher2002; MacLaneAct27',
            human_loci='Quillen section1 Proposition2 p92 and Theorem A p93 for actual natural transformations and comma maps; Hatcher Theorem3.19 p220 and the previously recorded homology/Mayer--Vietoris scopes; Mac Lane bar/module inputs at the exact printed small-corner scopes. The fully read all-orders excess theorem and B693 are the principal already proved inputs.',
            human_reading=human_reading, source_exposure=exposure, scope=unit['statement'], original_statement=unit['statement'],
            events=[('/root/minimum25_reproof', 'independent re-proof', 'Separate complete proof saved before opening either target original; the actual printed input is applied through Id_C. ' + d['reason']),
                    ('/root/minimum25_reproof', 'computation or formal certificate', CONTROL),
                    ('root', 'targeted proof check', ROOT_REVIEW[d['row_id']])],
            literature_keys=['FinArchiveTwenty', 'Quillen1973', 'Hatcher2002', 'MacLaneAct27'],
            source_tier_basis='Complete statement-first corollary from the fully read printed proof, fresh bounded definition controls, complete original comparison with precise unreplayed source scope, and the actual root reading supplied at execution.')
        receipts.append(dict(row_id=d['row_id'], printed_at_utc=stamp, chapter=d['chapter'],
                             chapter_sha256=hashlib.sha256((B/d['chapter']).read_bytes()).hexdigest(),
                             immutable_worker_draft_sha256=d['draft_sha'], root_checks=ROOT_REVIEW[d['row_id']],
                             exact_copy_change='Prepend the exact Quillen human-source credit; all proof text, source route, controls, and chronology are preserved.'))
    control_note = '\n## C7 B921 and B930: five or more objects through sixteen arrows\n\nThe decisive application uses the identity functor on the original category and the proved universal necessary bound n>=2k+8. It gives18 and20 for five/six objects and at least22 for seven or more. No deletion, skeleton, or action-image replacement enters either first proof. B930 additionally retains the post-original H4 proof and every source structural branch, with actual comma/support maps and the order-three-only Tor range. ' + CONTROL + '\n'
    with (B/'DECISIVE_STEPS.md').open('a') as f:
        f.write(control_note)
    how = '\n## C7 B921 and B930: separate seals and exact inherited scopes\n\nBoth exact clean statements and unresolved statuses were read before derivation. After reading the entire803-line uncapped theorem, the worker saved two separate complete proofs at13:23:48 UTC. Its new definition control finished13:24:48, and only then were both full original proofs and all metadata opened at13:25:03. The B921 historical enumeration remains source-reported and unreplayed. B930 preserves both its first identity-functor argument and the later complete homology/source routes, with the actual exposure chronology. The two isolated TeX passes left both draft hashes fixed. Root records its own completed reading below rather than inheriting an unperformed verification claim.\n\nB921 root reading: ' + ROOT_REVIEW['B-00921'] + '\n\nB930 root reading: ' + ROOT_REVIEW['B-00930'] + '\n'
    with (B/'HOW_THE_RUN_WORKED.md').open('a') as f:
        f.write(how)
    p = B/'TOME.tex'
    text = p.read_text()
    anchor = r'\chapter*{New findings}'
    assert text.count(anchor) == 1
    addition = r'''
\paragraph{Five or more objects through sixteen arrows.}
Theorems~\ref{thm:finmon-sixteen-five-six-objects} and
\ref{thm:finmon-sixteen-seven-objects} decide the exact five/six-object
and at-least-seven-object statements. The universal excess bound applies
through the identity functor and would require respectively eighteen,
twenty, and at least twenty-two arrows. The latter theorem also retains
its complete fourth-homology proof and the original structural route,
with the precise order-three boundary on the action-bar argument.
'''
    atomic_text(p, text.replace(anchor, anchor + '\n' + addition, 1))
    receipt = dict(completed_utc=datetime.now(timezone.utc).isoformat(), results=receipts,
                   root_readings=ROOT_REVIEW, finite_control_scope=CONTROL,
                   original_producers_opened=False, historical_computations_replayed=False,
                   full_book_build_claimed=False)
    atomic_text(B/'records/c7_five_plus_sixteen_integration.json', json.dumps(receipt, indent=2) + '\n')
    print(json.dumps(receipt, indent=2))


if __name__ == '__main__':
    main()
