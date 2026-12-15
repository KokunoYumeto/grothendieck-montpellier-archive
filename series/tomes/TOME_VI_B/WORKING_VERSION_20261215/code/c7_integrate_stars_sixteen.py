#!/usr/bin/env python3
"""Print the complete statement-first B920 theorem and its exact checks."""
import hashlib
import json
from datetime import datetime, timezone
from c7_record_result import B, record_result

def main():
    draft=B/'work_notes/c7_b920_sixteen_stars_draft.tex'
    expected='b1cefba0cf7940b73776274d5f9e4ef706d2023a571a9bef87a9778a264d6b2f'
    assert hashlib.sha256(draft.read_bytes()).hexdigest()==expected
    unit=json.loads((B/'work_notes/c7_b920_original_record_after_seal.json').read_text())
    assert hashlib.sha256(unit['statement'].encode()).hexdigest()=='7dee22cae7cf5987df7cca67d3059040fc1b3e5b8f0f921b4e30244374e0bd74'
    chapter='chapters/finmon_sixteen_stars_structural.tex'
    assert not (B/chapter).exists()
    text=draft.read_text()
    assert text.count('The\nTheorem~')==1
    text=text.replace('The\nTheorem~','Theorem~',1)
    assert text.startswith('% GPT-6 Astra (OpenAI)')
    text=text.replace('% GPT-6 Astra (OpenAI)','% GPT-6 Astra Pro (OpenAI)',1)
    text+=r'''

\par\smallskip\noindent\textbf{Definition-based controls.}\enspace
The program \path{work_notes/c7_b920_controls/verify.py} checks the
complete positive integer partition of the arrow budget and the following
literal constructions. All \(1{,}365\) ordered profiles of total sixteen
receive a proved branch. Deleting the order-ten branch leaves precisely
\((10,1,1,2,2)\) uncovered.

For the actual star with \(M=A=P_5\), \(B=1+RZ_2\),
\(|X|=2\), and \(|Y|=1\), the program records every one of its
sixteen arrows and \(87\) composable products. All \(476\)
associativity equations and \(32\) unit equations pass. The two
right-projective summands have two-point total fibers at every object;
their six projection-inclusion identities, \(62\) naturality equations,
and \(174\) contravariant functor equations pass. This explicit
projective cover supplies the independently proved square-zero answer.
Deleting the second summand leaves its leaf fiber empty and destroys
the surjectivity of the augmentation there.

The two-sink identification is checked on the actual three-vertex,
four-edge star. Its first integral homology has rank two, whereas the
two-vertex image has rank three; both nerves are one-dimensional.
This detects the failure of extending the comparison to degree one.
For \(1+RZ_3\) on two states, the displayed graph functor passes
\(32\) composition and \(16\) strict equivariance equations.
Two integral cycles pair with the two surviving loops by the identity
matrix. The graph therefore needs three cells, and the other discrete
two-state leg makes the required total five. A proposed uniform
two-cell estimate fails on this literal example.

The report summary, full arrow table, and separately hashed profile
certificate are retained beside the program. These calculations verify
the stated finite constructions and budget partition. The original
\(6{,}384{,}648\)-case category census has not been opened or replayed.
A separate post-exposure arithmetic program checks only the source's
\(74\) cardinality profiles and the sum of its four printed outcomes.
'''
    (B/chapter).write_text(text)
    chapter_sha=hashlib.sha256((B/chapter).read_bytes()).hexdigest()
    checks=('Separate four_state_reproof worker saved the entire 681-line first proof before opening original B920, then wrote and ran the 378-line fresh control once. Root read all 681 proof lines before opening the complete original record and all metadata. Root then read every line of the 378-line control, every value in report_summary.json, the whole 393-line comparison, the entire post-exposure check_original_profiles.py and all 74 reported profiles, and all 687 lines of the stable TeX draft. No mathematical defect was found. The included chapter corrects the repeated article before Theorem and the model-name comment, and appends the exact finite-control scope; the worker draft and immutable first proof remain unchanged. Root did not rerun these controls or read every raw literal-data or 1365-profile certificate byte. No full-book build or current-chapter visual PDF inspection is claimed at this printing.')
    credit=('Exact original theorem and historical census route: credited AI FINMON archive. Complete new statement-first structural proof, fresh control, exact original comparison and full initial draft: GPT-6 Astra Pro (OpenAI), /root/four_state_reproof. Full first-proof, code/report, original-record and draft verification, explicit control exposition and immediate printing: same model, root. The proof uses its listed fully proved prerequisites and did not read the new B934 triangular proof. Reasoning effort is not exposed; no human expert review or priority claim.')
    control=('The new definition program assigns every one of the 1365 positive ordered profiles of total16; omitting the order10 branch leaves exactly (10,1,1,2,2). One actual 16-arrow star with corners P5,P5,1+RZ2 has 87 products, 476 associativity and 32 unit equations, 6 projection-inclusion identities, 62 projection-naturality equations and 174 contravariant functor equations. Dropping its second leaf projective leaves the B fiber empty, rejecting augmentation surjectivity. The actual sink identification on a 3-vertex/4-edge graph changes H1 rank2 to3, rejecting an all-degree overclaim. The 1+RZ3 two-state coefficient functor satisfies 32 composition and 16 strict equivariance equations; two integral cycles pair by the identity matrix with the surviving loops, forcing three cells. This rejects a two-cell estimate and leaves exactly five cells after adding the other leg. Post-exposure arithmetic independently reproduces only the 74 source cardinality profiles and adds its four reported integers; it does not validate the historical census.')
    exposure=('First complete proof saved 2026-12-14T12:44:56.218220Z, SHA 6e93941408e0f44830b01ddb4fff3c062ed9be53329d40a55d5c3ec54db790d1. Fresh control ran 12:47:55.299170 to12:47:55.303750Z, before worker original exposure at12:48:19.552588Z. The post-exposure arithmetic comparison finished12:49:16.772124Z. Root read the original only after all681 first-proof lines; its exact first-read instant was not separately timestamped. Historical source scope JSON, original monoid catalogs, action enumeration, producer programs and case certificates remain unopened and unreplayed. The reported6384648-case result is retained only at its source-reported scope.')
    names=['c7_b920_clean_statement_packet.json','c7_b920_sixteen_stars_statement_first.md','c7_b920_first_proof_seal.json','c7_b920_controls/verify.py','c7_b920_controls/report_summary.json','c7_b920_controls/report.json','c7_b920_controls/budget_profiles.jsonl','c7_b920_controls/literal_star.json','c7_b920_controls/check_original_profiles.py','c7_b920_controls/original_profile_comparison.json','c7_b920_original_record_after_seal.json','c7_b920_original_exposure.json','c7_b920_full_original_comparison.md','c7_b920_sixteen_stars_draft.tex']
    records='; '.join('work_notes/'+n for n in names)
    stamp=record_result(row_id='B-00920',chapter=chapter,label='thm:finmon-sixteen-all-stars',
        title='Three-object stars through sixteen arrows',environment='theorem',after='chapters/finmon_fifteen_all_stars',checks=checks,credit=credit,
        reason='The actual nerve is the CW union of its two arms over its center. Complete cochain, contractible-center, small-corner graph and averaged projective-cover arguments treat every positive16-arrow profile. The order10 center uses the actual sink-identification map only in degrees at least2. The larger-leaf residual uses the sum of both leaf projectives or a strict P5 corner retraction. The actual nerve-reversal homeomorphism supplies the inward case.',
        faithfulness='The full exact original theorem for both three-object star orientations and at most16 arrows, including identities and arbitrary incident monoids/actions, is proved unchanged. Auxiliary projectivity, boundedness and rank conditions are derived inside the relevant branches. No general product-vanishing assertion beyond the proved branches is substituted for the target homotopy exclusion. The source census is fully retained with its precise unverified computational scope.',
        records=records,human_names='Daniel Quillen; Allen Hatcher; Saunders Mac Lane',human_sources='Quillen1973; Hatcher2002; MacLaneAct27',
        human_loci='Quillen section1 Proposition2 and Theorem A; Hatcher CW quotient, Hurewicz/Whitehead, Mayer--Vietoris, Kunneth and relative cup results; Mac Lane bar/module inputs; the printed lower16, Rees, projective two-point covers, ordinary act sources9/10, small-opposite graphs and stars, five-cell graph square, two-state bisets, and P5 one-core results.',
        human_reading='Previously recorded primary-page scopes apply. The worker explicitly records its complete prerequisite readings and fresh rereads in the first proof. Root applies those already printed proved inputs at their exact scopes; the entire nine-element-act chapter was freshly reread during B932. No new external primary-page reading, historical census replay or human review is claimed.',
        source_exposure=exposure,scope=unit['statement'],original_statement=unit['statement'],
        events=[('/root/four_state_reproof','independent re-proof','Complete 681-line structural proof of the exact theorem saved with original B920 proof and producers closed; all imported prerequisite scopes are explicit.'),('root','targeted proof check',checks),('/root/four_state_reproof','computation or formal certificate',control)],
        literature_keys=['FinArchiveTwenty','Quillen1973','Hatcher2002','MacLaneAct27'],
        source_tier_basis='Separate complete statement-first structural proof, root full first-proof/source/control/draft reading, new bounded definition controls and exact original comparison with its unreplayed census scope.')
    receipt=dict(completed_at_utc=datetime.now(timezone.utc).isoformat(),printed_at_utc=stamp,chapter=chapter,chapter_sha256=chapter_sha,worker_draft_sha256=expected,
        exact_changes_from_worker_draft=['Remove the repeated article before Theorem.','Correct the model-name comment to GPT-6 Astra Pro.','Append the fully read definition-control and source-census scope.'],root_checks=checks,finite_control_scope=control,original_source_fault_found=False,original_census_opened=False,original_census_replayed=False)
    (B/'records/c7_stars_sixteen_integration.json').write_text(json.dumps(receipt,indent=2)+'\n')
    with (B/'DECISIVE_STEPS.md').open('a') as f:f.write('\n## C7 B920: stars at the sixteen-arrow boundary\n\nThe decisive larger-leaf construction is the contravariant finite-set basis of p_A QC direct-sum p_B QC, with fiber sizes (2,c_A,c_B), together with the actual P5 corner retraction when a full core remains. The order10-center endpoint identifies the two identity sinks by an actual functor; its normalized chain map changes only degree0 and induces isomorphisms in homology degrees at least2. The exceptional coefficient graphs are used only for the proved degree2 cup pullback. The fresh definition program is work_notes/c7_b920_controls/verify.py. '+control+'\n')
    with (B/'HOW_THE_RUN_WORKED.md').open('a') as f:f.write('\n## C7 B920: keeping the exact comparison scope in a complete structural proof\n\nThe separate worker treated the full positive16-arrow budget from the exact star statement. Its proof preserves the two leaves until an explicit sink-identification map is used with the precise degree range it proves. The projective cover is the sum of the two leaf summands, so the augmentation remains onto at both leaves. A literal H1 control and a three-cell graph control detect the two tempting overextensions. Root read the complete first proof, full original metadata, all new control code and summary outputs, the post-exposure arithmetic and complete draft. The historical category census remains explicitly unopened and unreplayed. The proof was printed immediately after those mathematical checks.\n')
    p=B/'TOME.tex';text=p.read_text();anchor=r'\chapter*{New findings}'
    assert text.count(anchor)==1
    addition=r'''
\paragraph{Three-object stars through sixteen arrows.}
Theorem~\ref{thm:finmon-sixteen-all-stars} proves the exclusion for every
outward or inward three-object star with at most sixteen arrows. Its
complete proof gives the two-leaf projective cover, the actual small
coefficient graphs and the precise homology comparison for identifying
the terminal vertices. The finite controls detect each stated scope limit.
'''
    p.write_text(text.replace(anchor,anchor+'\n'+addition,1))
    print(json.dumps(dict(chapter=chapter,sha256=chapter_sha,lines=len((B/chapter).read_text().splitlines()))))

if __name__=='__main__':main()
