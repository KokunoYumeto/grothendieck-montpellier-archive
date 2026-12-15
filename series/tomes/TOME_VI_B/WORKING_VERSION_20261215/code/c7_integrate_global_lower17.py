#!/usr/bin/env python3
"""Print the complete global lower17 assembly and its exact upper maps."""
import json,hashlib
from datetime import datetime,timezone
from c7_record_result import B,record_result

def main():
    p=B/'work_notes/c7_b656_global_lower17_draft.tex';sha='b7076e4880c08972d36ccfebdf90c0670800fb4f29a0adc6cfbe4710acf4aa88'
    assert hashlib.sha256(p.read_bytes()).hexdigest()==sha
    unit=json.loads((B/'work_notes/c7_b656_original_record_after_seal.json').read_text());assert hashlib.sha256(unit['statement'].encode()).hexdigest()=='9311adfb7935f902ceac9e048b829546ba0d18a9cab4c4de9e600e4bf5882fa0'
    chapter='chapters/finmon_category_lower_seventeen.tex';assert not (B/chapter).exists()
    text=p.read_text().replace(r"Quillen's Theorem~A \cite{Quillen1973}",r"Quillen's Theorem~A \cite[\S1, p.~93]{Quillen1973}")
    (B/chapter).write_text(text)
    checks='Root separately sealed a complete 197-line assembly before reading the new worker assembly or original B656. Root then read every line of the 509-line complete worker proof, all 349 lines of the fresh definition program and all 200 report lines before opening the complete original record and every metadata field. Root read the entire 396-line comparison and all 561 lines of the stable TeX draft. Both full upper-model comparison methods were checked: the natural integral bar/Tor comparison through the common contracted algebra and simply connected Whitehead, and the explicit compression isomorphism with its Karoubi natural transformation. All small-object prerequisites are complete and printed. No mathematical defect found. The separate worker read the complete root assembly; its one presentation-only label discrepancy is corrected in the TeX. Root did not rerun the fresh control or read every raw budget/support/literal-data byte. The isolated Tectonic receipt has exit0 and no overfull boxes, with its unresolved external references disclosed. Full-book build and visual checks follow at the next checkpoint.'
    credit='Exact original theorem and object-count assembly: AI FINMON archive. Separate complete statement-first assemblies: GPT-6 Astra Pro (OpenAI), root (197 lines) and /root/four_state_reproof (509 lines), using the explicitly shared fully proved prerequisites. Complete new finite definition controls, original comparison and printable assembly: /root/four_state_reproof. Full proof/control/source/draft verification, exact classical locator and immediate printing: root. The two already established upper-model comparisons are retained completely with their original attribution. Reasoning effort is not exposed; no human expert review or human-priority claim.'
    control='The new work_notes/c7_b656_controls/verify_assembly.py checks all 137 identity-count pairs through16 and every reflexive transitive relation on0,1,2,3 objects, with counts1,1,4,29. Omitting stars leaves6 supports; omitting four objects leaves13 pairs, including10 passing the connected tree bound. A path without its long composite fails transitivity. Actual thin four-chain and outward-star contractions give known cases. From the retained literal23-element table alone, the program constructs the22-arrow model and checks324 source-closure products,180 ideal products,972 right-action equations,382 composable products,6862 associativity and44 unit equations. It checks382 F equations,529 compression-isomorphism products,22 Karoubi arrow conditions,382 Phi equations and22 jF-to-Phi naturalities. Omitting the opposite product fails338 action equations; state0 with labels u=1,v=11 gives sequential2 versus unreversed0. No historical producer or homotopy computation is rerun.'
    exposure='Root complete proof sealed2026-12-14T13:27:04.514751Z, SHA37f4a8b47b23cb8285b5eb97f19942f09bc8c95901d1fcca15bd37598bd3d5f9. Worker complete proof sealed13:35:49.546642Z, SHA5c3fe528e277088e5223989266f3370ad2bad3a0c06f2a2aa0417292b5569091, with root assembly and original closed. Fresh control ran13:39:30.110749 to13:39:30.114544Z, then worker original exposure13:40:00.004862Z. Worker read root assembly afterward. Root read the original only after the full worker first proof and control; root exact first-read instant was not separately timestamped. Earlier incomplete reductions remain distinct immutable notes. No original census, producer or historical TeX proof file was opened for this result.'
    records='; '.join('work_notes/'+n for n in ['c7_b656_root_complete_preoriginal.md','c7_b656_root_complete_preoriginal_scope.json','c7_b656_complete_statement_first_assembly.md','c7_b656_controls/verify_assembly.py','c7_b656_controls/report.json','c7_b656_controls/literal_upper22.json','c7_b656_controls/budget_pairs.json','c7_b656_controls/support_preorders.json','c7_b656_original_record_after_seal.json','c7_b656_original_exposure_receipt.json','c7_b656_full_original_comparison.md','c7_b656_global_lower17_draft.tex','c7_b656_isolated/build_receipt.json','c7_b921_b930_worker_review.md'])
    stamp=record_result(row_id='B-00656',chapter=chapter,label='thm:finmon-cp2-lower17',title='The global seventeen-morphism lower bound',environment='theorem',after='chapters/finmon_category_lower_sixteen',checks=checks,credit=credit,
      reason='The actual component decomposition and explicit relabeling isomorphisms reduce object counts1 through4 to their complete printed strong, triangular, star, chain and four-object assertions. Every k>=5 is excluded on Id_C by n<=16<17<=2k+7. The actual22-arrow category has the displayed18-element source, opposite action and comparison F; both full integral and compression proofs give its required homotopy equivalence. The nonempty integer set of model sizes therefore has minimum m with17<=m<=22.',
      faithfulness='The full exact original theorem, including all finite categories, all identity arrows, the lower bound17 and the source-specific22-arrow upper construction, is proved unchanged. Every object count, strong component and empty/disconnected case is included. The later19-arrow source grouping claim is neither used nor promoted. Both complete established comparisons for the same upper-model functor are printed.',records=records,human_names='Daniel Quillen; Allen Hatcher; Saunders Mac Lane',human_sources='Quillen1973; Hatcher2002; MacLaneAct27',human_loci='Quillen1973 section1 Proposition2 p92 and Theorem A p93; Hatcher2002 Theorem3.19 p220, Theorem4.32 pp366-367, Corollary4.33 pp367-368, fundamental-groupoid and recorded CW/relative-cup pages; Mac Lane recorded integral bar/module inputs. Fully proved small-object and uncapped excess chapters.',human_reading='Previously recorded primary-page readings apply, including the full exact homological Whitehead and bar-comparison scopes used in the original upper22 verification. Root and worker explicitly record their complete prerequisite readings. No new external whole-source reading, historical census replay or human review is claimed.',source_exposure=exposure,scope=unit['statement'],original_statement=unit['statement'],events=[('root','independent re-proof','Complete 197-line exact assembly sealed before original and new worker proof exposure; shared proved prerequisites disclosed.'),('/root/four_state_reproof','independent re-proof','Complete separate509-line assembly sealed before original and root assembly exposure, including exact upper-model maps.'),('/root/four_state_reproof','computation or formal certificate',control),('root','targeted proof check',checks)],literature_keys=['FinArchiveTwenty','Quillen1973','Hatcher2002','MacLaneAct27'],source_tier_basis='Two separately sealed complete assemblies, all case inputs fully proved and printed, exact original comparison, explicit integral/ compression maps and fresh finite definition controls.')
    for name,body in [('DECISIVE_STEPS.md','The decisive lower-bound step is the exhaustive object-count partition: one/two objects use unchanged strong or explicitly relabeled triangular inputs; three use the exact strong/star/chain support split; four use the universal four-object theorem; every larger k uses Id_C and16<17<=2k+7. The upper comparison is the same functor F in both complete methods. The common contracted integral algebra identifies all Tor maps, and simple connectivity upgrades the actual inclusion to a homotopy equivalence. '+control),('HOW_THE_RUN_WORKED.md','The last sixteen-arrow cases were proved structurally and printed before this assembly was admitted. Root and the separate worker then completed their assemblies without reading each other or the source. Their exact maps and all source invocations agree. The complete integral and compression methods for the upper model remain side by side, with the transformation jF=>Phi relating them. No historical category census was adopted as a new checked calculation. '+credit)]:
      with (B/name).open('a') as f:f.write('\n## C7 B656: the global interval17 to22\n\n'+body+'\n')
    p=B/'TOME.tex';text=p.read_text();anchor=r'\chapter*{New findings}';assert text.count(anchor)==1
    text=text.replace(anchor,anchor+r'''
\paragraph{The global seventeen-arrow lower bound.}
Theorem~\ref{thm:finmon-cp2-lower17} proves
\(17\le\mu_{\mathrm{cat}}(\mathbb{CP}^{2})\le22\).
Its complete proof covers every finite object count, using the original
category or the stated relabeling isomorphism. The explicit twenty-two-arrow
model is accompanied by both complete comparisons for the same functor.
''',1)
    old='derivation. The general seventeen-arrow lower bound remains open here.';assert text.count(old)==1
    text=text.replace(old,r'derivation. The completed global assembly is Theorem~\ref{thm:finmon-cp2-lower17}.',1)
    old=r'''Every finite category whose classifying space is homotopy equivalent
to \(\mathbb{CP}^{2}\) has at least sixteen morphisms, with identities
counted. The explicit twenty-two-arrow category and its comparison
functor give
\(16\leq\mu_{\mathrm{cat}}(\mathbb{CP}^{2})\leq22\)
(Theorem~\ref{thm:finmon-cp2-lower16},
p.~\pageref{thm:finmon-cp2-lower16}). The lower proof covers every
object count: the complete structural fifteen-arrow theorem handles
at least three objects, and the monoid, triangular, and strongly
connected arguments handle the remaining supports.'''
    new=r'''Every finite category whose classifying space is homotopy equivalent
to \(\mathbb{CP}^{2}\) has at least seventeen morphisms, with identities
counted. The explicit twenty-two-arrow category and its comparison
functor give
\(17\leq\mu_{\mathrm{cat}}(\mathbb{CP}^{2})\leq22\)
(Theorem~\ref{thm:finmon-cp2-lower17},
p.~\pageref{thm:finmon-cp2-lower17}). The lower proof covers every
object count: the complete sixteen-arrow strong, triangular, star,
chain and four-object theorems handle the small supports; the unrestricted
arrow-excess theorem applies on the original category for every larger count.'''
    assert text.count(old)==1;text=text.replace(old,new,1);p.write_text(text)
    receipt=dict(printed_at_utc=stamp,completed_at_utc=datetime.now(timezone.utc).isoformat(),chapter=chapter,chapter_sha256=hashlib.sha256((B/chapter).read_bytes()).hexdigest(),worker_draft_sha256=sha,checks=checks,control=control,global_interval=[17,22],original_source_fault_found=False)
    (B/'records/c7_global_lower17_integration.json').write_text(json.dumps(receipt,indent=2)+'\n');print(json.dumps({'chapter':chapter,'sha256':receipt['chapter_sha256'],'global_interval':[17,22]}))

if __name__=='__main__':main()
