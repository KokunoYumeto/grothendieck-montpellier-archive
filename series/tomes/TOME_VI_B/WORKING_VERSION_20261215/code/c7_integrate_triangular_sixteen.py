#!/usr/bin/env python3
"""Print the complete checked B934 structural proof at its exact scope."""
import hashlib
import json
from datetime import datetime, timezone
from c7_record_result import B, record_result

def main():
    draft = B / 'work_notes/c7_b934_sixteen_triangular_draft.tex'
    digest = 'd55f8a8863dfd32a267d4fd0d315aae61968183b235a708785dde1d941c1682b'
    assert hashlib.sha256(draft.read_bytes()).hexdigest() == digest
    unit = json.loads((B / 'work_notes/c7_b934_original_postseal.json').read_text())
    assert hashlib.sha256(unit['statement'].encode()).hexdigest() == '3e50c603df890469e9268d6ebbaaeb75e5fd3619caeaeb9365364bf82f49226f'
    assert not json.loads((B / 'records/checkpoint11_stream_timing.json').read_text())['source_freeze_active']
    chapter = 'chapters/finmon_sixteen_triangular_structural.tex'
    assert not (B / chapter).exists()
    (B / chapter).write_bytes(draft.read_bytes())
    checks = ('The separate brief_review worker saved the entire 510-line statement-first proof before opening the original B934 proof, then wrote and ran the fresh 304-line definition control once. Root read all 510 proof lines before the complete original record, including every metadata field. Root subsequently read all 304 control lines, all 168 report lines, the complete 326-line comparison, all 563 draft lines, and the complete isolated typesetting report. An earlier oversized read was truncated and was not counted; bounded rereads supplied the complete code, report, draft and comparison. The first-save hash remains unchanged. The draft has 30 unique labels, no collisions, automatic equation numbering and 14 actual external references. Isolated pdfLaTeX passed twice with three bibliography placeholders and zero overfull boxes, errors or unresolved/rerun warnings. No full-book build or PDF visual review for this newly added chapter is claimed yet. Root did not rerun the finite control or read all literal-data bytes. Original census producers, catalogues and certificates remain unopened and unreplayed.')
    credit = ('Exact original proposition and historical enumerative method: credited AI FINMON archive. Complete new structural statement-first derivation, fresh definition control, original comparison and printable draft: GPT-6 Astra Pro (OpenAI), /root/brief_review. Entire first-proof, code/report, source and draft verification and immediate printing: same model, root. The imported printed prerequisites and actual source exposure are disclosed. Reasoning effort is not exposed; no human expert review or priority claim.')
    control = ('The new program constructs four specified sixteen-arrow categories and all products, checks 3612 composable associativity equations and all units, and verifies the actual maps. A C2 local group gives orbit-mean fibers (2,1), idempotence of the average and 29 naturality equations. A P5-by-P5 six-state full core has 110 retraction-functor equations and exact source section. The 2-by-3-band source with six states has either the common-partition sphere functor with 118 equations and cycle/cocycle pairing 1, or the two-type parallel-arrow cocycle with 118 equations and one-cycle pairing 1. Three concrete omissions fail: unaveraged representatives give a nonzero crossing residual, a wrong column changes a mixed product, and ignoring partition type breaks equivariance. These verify literal models and exact maps, not a census of all actions or categories.')
    exposure = ('Complete first proof saved 2026-12-14T12:29:49.185901Z, SHA dfd23642b2f8362f08c5c8e86c8163b8432afc20c3f025802d9fddafad983aaf. The fresh control ran 12:32:53.662501 to 12:32:53.677260Z. The worker first opened the full original record at 12:33:09.968535Z. Root read that entire record only after reading all 510 proof lines; the exact root first-read instant was not separately timestamped. Full root code/report/draft/comparison reading completed before this integration. The source census table totals were added arithmetically only; the 130150476 bisets and 18455684 representatives have not been independently validated. Original producers and census outputs remain closed. No first-save bytes were altered.')
    names = ['c7_b934_sixteen_triangular_statement_first.md', 'c7_b934_sixteen_triangular_statement_first_scope.json', 'c7_b934_control/verify.py', 'c7_b934_control/report.json', 'c7_b934_control/literal_data.json', 'c7_b934_original_postseal.json', 'c7_b934_original_postseal_scope.json', 'c7_b934_sixteen_triangular_postcomparison.md', 'c7_b934_sixteen_triangular_comparison_scope.json', 'c7_b934_sixteen_triangular_draft.tex', 'c7_b934_sixteen_triangular_draft_scope.json', 'c7_b934_printable_check/report.json']
    records = '; '.join('work_notes/' + n for n in names)
    stamp = record_result(row_id='B-00934', chapter=chapter,
        label='prop:finmon-sixteen-triangular', title='Triangular two-object exclusion through sixteen arrows',
        environment='proposition', after='chapters/finmon_fifteen_triangular_structural',
        checks=checks, credit=credit,
        reason='The actual averaged representable has binary fibers when the small minimal-orbit budget permits. The remaining full two-column cores retract to the actual source corner. The six-state 2-by-3-band case has either a surjective parallel-arrow functor detecting H1 or an explicit sphere functor whose pulled-back degree-two class pairs to one with the displayed bar cycle. These constructions, fixed-state natural transformations and the proved exact small-opposite/act results exhaust the sixteen-arrow profiles.',
        faithfulness='The complete original two-object triangular statement, including both identities and allowing an empty forward hom-set, is proved unchanged. Every quotient, opposite, core retraction, join map and averaged-module isomorphism is explicit. The new structural proof covers every residual profile. The historical enumerative method is retained in the full comparison with its unverified census scope; it is not asserted as a newly checked second proof.',
        records=records, human_names='Daniel Quillen; Allen Hatcher; Saunders Mac Lane',
        human_sources='Quillen1973; Hatcher2002; MacLaneAct27',
        human_loci='Quillen section1 Proposition2 and Theorem A; Hatcher section3.2 and Theorem3.19; Mac Lane bar/module comparisons; the printed projective two-point covers, minimal-column projectivity, extreme-corner quotient, ordinary-act small sources, two- and three-cross-state bounds, small-opposite graph comparison, P5 resolution, and right-zero minimum24 proofs.',
        human_reading='Previously recorded primary-page reading scopes apply. The separate worker fully read the thirteen prerequisite proof files listed with hashes in its first-save receipt; a partial six-state-source chapter read was unused. Root applies the already printed checked prerequisites at their exact scopes; root freshly reread the entire 285-line nine-element-act chapter during the concurrent B932 comparison. No new external primary-page reading or full prerequisite replay is claimed.',
        source_exposure=exposure, scope=unit['statement'], original_statement=unit['statement'],
        events=[('/root/brief_review','independent re-proof','Complete 510-line new structural proof saved before opening the exact original B934 proof or producers; imported printed prerequisites explicitly listed.'),('root','targeted proof check',checks),('/root/brief_review','computation or formal certificate',control)],
        literature_keys=['FinArchiveTwenty','Quillen1973','Hatcher2002','MacLaneAct27'],
        source_tier_basis='Separate complete statement-first structural proof, root full proof/code/report/source/draft reading, fresh bounded definition controls and exact original comparison with its unreplayed census explicitly scoped.')
    receipt = dict(completed_at_utc=datetime.now(timezone.utc).isoformat(), printed_at_utc=stamp,
        chapter=chapter, chapter_sha256=digest, root_checks=checks, finite_control=control,
        original_census_opened=False, original_census_replayed=False,
        original_source_fault_found=False, first_proof_unchanged=True)
    (B / 'records/c7_triangular_sixteen_integration.json').write_text(json.dumps(receipt,indent=2)+'\n')
    with (B / 'DECISIVE_STEPS.md').open('a') as f:
        f.write('\n## C7 B934: the triangular sixteen-arrow boundary\n\nThe decisive constructions are the natural orbit-mean isomorphism Q[C(a,-)e/G] -> QCp, the actual full-core retraction, and the six-state 2-by-3-band partition-type dichotomy. The latter gives either a genuine circle quotient with a nonzero first-homology pullback or an actual functor to P5 with the explicit pairing <u,mu_*[alpha|beta]>=1. The square-zero class thereby obtained contradicts the projective-plane ring. The fresh definition program is work_notes/c7_b934_control/verify.py, with report.json and literal_data.json beside it. '+control+'\n')
    with (B / 'HOW_THE_RUN_WORKED.md').open('a') as f:
        f.write('\n## C7 B934: a structural completion of the triangular sixteen-arrow case\n\nThe separate worker began from the exact statement and closed the core-action cases before opening the original. Its actual averaged representable, core retraction and partition-type functors replaced the need to execute a historical census for this new proof. Root read the complete first derivation, then the original, every new control line and report value, and the complete comparison and draft. The original enumeration is preserved with its honest unopened/unreplayed scope; no numerical output is silently promoted to new evidence. The checked proof was printed as soon as the checkpoint11 source/PDF freeze ended, without adding an administrative admission condition.\n')
    p=B/'TOME.tex';text=p.read_text();anchor=r'\chapter*{New findings}'
    assert text.count(anchor)==1
    addition=r'''
\paragraph{Two ordered objects through sixteen arrows.}
Proposition~\ref{prop:finmon-sixteen-triangular} excludes the projective-plane
homotopy type for every triangular two-object category with at most sixteen
arrows. Its complete structural proof retains the actual local-group average,
core retractions, and the explicit sphere-class and parallel-arrow functors.
The original census is recorded at its actual unreplayed scope.
'''
    p.write_text(text.replace(anchor,anchor+'\n'+addition,1))

if __name__ == '__main__':
    main()
