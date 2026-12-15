#!/usr/bin/env python3
"""Print B966 with both complete methods, its strengthening, and B690."""
import hashlib
import json
from datetime import datetime, timezone
from c7_record_result import B, record_result, record_auxiliary

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def main():
    w=B/'work_notes'
    d=w/'c7_b966_strong_pair_excess_nine_draft.tex'
    assert sha(d)=='5f35275f2ba461bee21f0aa87a4c73ceae7ead4d12e7d73ecd0aaf11fcbc9612'
    second=w/'c7_b966_source_method_completion_root.tex'
    assert sha(second)=='831dcd96ac196e6437d8fc4b799376506fc360aeb81de6a11a64d490c5061046'
    preserved=w/'c7_b966_strong_pair_excess_nine_draft_before_source_method.tex'
    assert not preserved.exists()
    preserved.write_bytes(d.read_bytes())
    text=d.read_text()
    anchor=r'\paragraph{A literal model for the final partition.}'
    assert text.count(anchor)==1
    text=text.replace(anchor,second.read_text()+'\n\n'+anchor)
    text=text[:text.index(r'\paragraph{Provenance.}')]+r'''\paragraph{Provenance.}
The first proposition is the original assertion
\cite[\texttt{C:strong-pair-excess-nine-through21}]{FinArchiveTwenty}.
The weighted component proof and all its actual comparison maps
were completed by the separate worker before the original proof
was read. Root observed after that save that the argument never
uses the twenty-one-arrow cap; the second proposition records
the fully proved wider scope.

The complete extreme and nonextreme source method is also
retained above. Root completed its sixteen-arrow endpoint with
actual leaf folds and the component comparison; the worker
supplied the additional direct partition into the strong pair
and its outside interval. The worker read the complete saved
source-method proof. Both endpoint proofs are printed, and
the source route uses the established sixteen-arrow lower bound.
The earlier comparison record correctly recorded an unresolved
invocation of a global seventeen-arrow bound at its own date;
the later complete proof replaces that invocation by the
displayed endpoint argument. No proof of the global
seventeen-arrow assertion is claimed here.
'''
    d.write_text(text)
    chapter='chapters/finmon_strong_pair_excess_nine.tex'
    assert not (B/chapter).exists()
    assert r'\tag{' not in text
    (B/chapter).write_text(text)
    originals={x['id']:x for x in map(json.loads,(B.parents[1]/'inputs/TOME_VI_B/index/LIBRARY_UNITS.jsonl').read_text().splitlines())}
    human=dict(human_names='Daniel Quillen; Allen Hatcher; Saunders Mac Lane',human_sources='Quillen1973; Hatcher2002; MacLaneAct27',
        human_loci='Quillen Higher algebraic K-theory I, section 1 Proposition 2 and Theorem A; Hatcher Kunneth Theorem 3B.6 and relative cup products; printed categorical Rees, arbitrary object partitions, lower-sixteen, one-sided deletion, source-block and fixed-entrance collapses, ordered excess-eight and strong minimum-twenty-three results.',
        human_reading='The already recorded primary source reading scopes apply, with no new primary-page reading claimed at integration. Root freshly read the entire categorical Rees and strong-minimum chapters before its uncapped derivation. All new maps, counts and endpoint arguments are written in full.')
    credit966=('Original exact statement and extreme/nonextreme route: credited AI FINMON archive. Complete pre-original 684-line weighted-component proof and fresh definition controls: GPT-6 Astra Pro (OpenAI), /root/four_state_reproof. Root checked the proof, identified its uncapped scope, and completed the full original source route in a separately sealed 239-line proof. The worker supplied the direct endpoint partition and read the complete second proof. Full original/code/report/comparison/draft reading and immediate printing: root. Reasoning effort is not exposed; no human expert review or priority claim.')
    checks966=('Root read all 684 lines of the first derivation, all 348 control-code lines and every value of the 900-line report, the entire original proof and metadata, all 848 comparison lines, and all 664 original draft lines. Root wrote and checked the complete 239-line source-method proof; the worker then read that entire file and found no fault. Both complete proofs and both endpoint arguments are now included. The final chapter is the fully read first draft plus the fully checked second proof and the explicit provenance revision. Root did not rerun the worker controls. The stated 780-line B965 reading in the second-proof scope means coverage of all 778 earlier lines plus the exact later basepoint and layout edits, as separately recorded; no unseen mathematical span is included.')
    records966='; '.join('work_notes/'+n for n in ['c7_b966_strong_pair_excess_nine_statement_derivation.md','c7_b966_presource_scope.json','c7_b966_definition_controls.py','c7_b966_definition_controls.json','c7_b966_original_comparison_and_worker_review.md','c7_b966_comparison_and_draft_scope.json','c7_b966_strong_pair_excess_nine_draft_before_source_method.tex','c7_b966_source_method_completion_root.tex','c7_b966_source_method_completion_root_scope.json','c7_b966_source_method_completion_worker_review.md','c7_b966_strong_pair_excess_nine_draft.tex'])
    exposure966=('First complete proof sealed 11:34:00.319325 UTC on 2026-12-14 with the target original and B965 proofs closed. Fresh controls ran 11:42:08.035863 to 11:42:08.095834 UTC before original exposure at 11:42:28.661113 UTC. Root then read the complete original and developed the source-exposed 239-line second proof, sealed 12:02:16.477174 UTC and fully reviewed by the worker. The original source producer was not used. Earlier notes remain unchanged and retain their actual chronological scopes.')
    comp966=('The fresh program performed 24497 checks: 252 one-pair budget profiles, nine two-pair profiles, seven permitted Rees profiles, the complete graph family with at most four edges on eight labels, and the explicit final sixteen-arrow category. All 24158 graph cases were checked; the 1456 nonbipartite graphs contain a triangle. The literal four-object model checks 53 products, 164 associativity equations, 16 unit equations and two no-retract equations, with the actual two-block partition, interval quotient, section and natural transformation. Adverse controls detect an omitted final triangle profile, the missing cycle-rank cost of a five-cycle, a partition leaving parallel arrows, and an altered product whose associativity sides differ. The bad partition is not asserted to be a cup-product counterexample. These are fresh definition controls, not a category census.')
    eid966='E:FINMON:C:strong-pair-excess-nine-through21'
    stamp966=record_result(**human,row_id='B-00966',chapter=chapter,label='thm:finmon-strong-pair-excess-nine-through21',title='A proper strong pair with nine arrow excesses',environment='proposition',after='chapters/finmon_fixed_entrance_and_pair_excess_eight',checks=checks966,credit=credit966,
        reason='The weighted component count permits one or two strong pairs. Actual quotient functors, orbit representatives, finite-group comparisons, the component realization filtration and full object partitions cover every residual profile. The marked graph is bipartite or has the fully treated triangle endpoint. The original capped method is completed independently by explicit extreme and nonextreme reductions, leaf folds and both sixteen-arrow endpoint proofs.',
        faithfulness='The complete original connected finite no-retract assertion with a proper strong pair and n<=min(21,2k+8) is proved. A separate proposition states and proves the n<=2k+8 scope for all object counts. All normalizations are related by actual functors, natural transformations or explicit realization maps.',records=records966,source_exposure=exposure966,scope=originals[eid966]['statement'],original_statement=originals[eid966]['statement'],
        events=[('/root/four_state_reproof','independent re-proof','Complete 684-line proof sealed before target original and B965 proof exposure.'),('root','targeted proof check',checks966),('/root/four_state_reproof','targeted proof check','Read the complete root 239-line source-method proof, including every quotient/deletion/leaf map and both endpoint proofs; no mathematical fault found.'),('/root/four_state_reproof','computation or formal certificate',comp966)],literature_keys=['FinArchiveTwenty','Quillen1973','Hatcher2002','MacLaneAct27'],source_tier_basis='Complete pre-original proof, fresh controls, complete root reading and original comparison, and a fully completed source-exposed second method separately reviewed by the worker.')
    stampaux=record_auxiliary(**human,label='prop:finmon-strong-pair-excess-nine-all-orders',title='Nine arrow excesses with a proper strong pair at every object count',chapter=chapter,after='chapters/finmon_fixed_entrance_and_pair_excess_eight',parent_eid=eid966,credit=credit966,checks=checks966,records=records966,scope='Every connected finite category with k objects, n<=2k+8 arrows, no retract between distinct objects and a proper two-object strong component has classifying space not homotopy equivalent to CP2. The complete first proof does not use a 21-arrow cap.',exposure=exposure966)
    d690=w/'c7_b690_all_category_excess_eight_draft.tex'
    assert sha(d690)=='0a4615b2a0977e9bf0a658f83838e13c38fc3255ebe32e8eb81a2f4bf7a3865e'
    ch690='chapters/finmon_all_category_excess_eight.tex'
    assert not (B/ch690).exists()
    (B/ch690).write_bytes(d690.read_bytes())
    checks690=('Root read the entire 384-line pre-original proof, all 178 lines of the fresh structural control and every report value, the whole 26-line original proof and all metadata, the complete 112-line comparison and all 278 initial draft lines. Root retained the original whole-strong minimum23 route by an explicit identity comparison and corrected the B966 environment name, preserving the first draft. The complete B966 prerequisite was proved and read before the B690 seal; its final proof is now printed immediately before this result. No unresolved hypothesis is substituted for a proved dependency. Root did not replay the structural controls.')
    credit690=('Original exact assertion and original minimum23 route: credited AI FINMON archive. Complete 384-line statement-first proof, fresh structural controls and original comparison: GPT-6 Astra Pro (OpenAI), /root/brief_review. Root read the complete proof/code/report/original/comparison/draft, retained the full source method, and printed the result. The completed B966 derivation is an explicitly disclosed mathematical input. Reasoning effort not exposed; no human review or priority claim.')
    exposure690=('Fresh structural control ran 11:24:10.565108 to 11:24:10.567343 UTC. Complete B966 first proof was subsequently read in full. B690 proof sealed 11:37:10.909417 UTC with the B690 original closed; first full original read 11:37:30.554221 UTC. Root read the B690 worker proof only after its own uncapped proof had been sealed. Root method-retention revision saved 11:57:15.849252 UTC; all earlier versions preserved.')
    comp690=('Three literal finite-set categories check the actual structural steps. The walking retract has five arrows, 13 products and 34 associativity equations; its two comma categories and six naturality equations give the known contraction. A deliberately proposed identity compression fails because ir is a nonidentity idempotent. A three-object strong block with a terminal object has 16 arrows, 64 products and 256 associativity equations and attains the exact count 16=2*4+9-1. A thin indiscrete three-object block with a terminal object has 13 arrows, 40 products and 121 associativity equations; explicit retract witnesses reject application of the no-retract inequality. These known terminal controls and failed transformations were newly constructed; no category census is claimed.')
    records690='; '.join('work_notes/'+n for n in ['c7_b690_all_category_excess_eight_statement_first.md','c7_b690_all_category_excess_eight_scope.json','c7_b690_structural_control/verify.py','c7_b690_structural_control/report.json','c7_b690_structural_control/literal_data.json','c7_b690_structural_scope.json','c7_b690_original_postseal.json','c7_b690_all_category_excess_eight_postcomparison.md','c7_b690_all_category_excess_eight_draft_before_source_method.tex','c7_b690_root_draft_method_retention.json','c7_b690_all_category_excess_eight_draft.tex'])
    eid690='E:FINMON:C:all-category-excess-eight-through21'
    stamp690=record_result(**human,row_id='B-00690',chapter=ch690,label='thm:finmon-all-category-excess-eight-through21',title='Eight arrow excesses for every finite category through twenty-one arrows',environment='theorem',after=chapter.removesuffix('.tex'),checks=checks690,credit=credit690,
        reason='Actual retract-deletion inclusions and explicit comma contractions preserve homotopy type while decreasing excess. The exact interface inequality excludes proper strong components of at least three objects. Whole strong categories are excluded both by the small-count lower16 route and by the complete original minimum23 route. The remaining proper pair uses the fully proved B966 assertion on the same category, and singleton components use the printed ordered-support theorem.',
        faithfulness='The original finite-category assertion n<=min(21,2k+7) is proved with no added initial connectivity, ordering, corner, or no-retract assumption. Connectivity and retract deletion are established by actual maps in the proof. Both complete whole-strong methods are retained.',records=records690,source_exposure=exposure690,scope=originals[eid690]['statement'],original_statement=originals[eid690]['statement'],
        events=[('/root/brief_review','independent re-proof','Complete 384-line proof saved before the B690 original, using the previously completed and fully read B966 proof.'),('root','targeted proof check',checks690),('/root/brief_review','computation or formal certificate',comp690)],literature_keys=['FinArchiveTwenty','Quillen1973','Hatcher2002','MacLaneAct27'],source_tier_basis='Complete exact pre-original derivation with all prerequisites actually proved, fresh structural controls, complete original comparison and full root reading.')
    receipt=dict(completed_at_utc=datetime.now(timezone.utc).isoformat(),B966_printed_utc=stamp966,B966_uncapped_printed_utc=stampaux,B690_printed_utc=stamp690,chapters={chapter:sha(B/chapter),ch690:sha(B/ch690)},B966_first_draft_preserved=str(preserved.relative_to(B)),B966_source_method_added_sha256=sha(second),root_checks_B966=checks966,root_checks_B690=checks690,source_comparison_update='The historical B966 comparison left a lower17 invocation unclosed; the later complete source-method proof resolves its endpoint directly and is retained with that chronology.',root_control_replay=False)
    (B/'records/c7_pair_nine_and_all_category_eight_integration.json').write_text(json.dumps(receipt,indent=2)+'\n')
    with (B/'DECISIVE_STEPS.md').open('a') as f:
        f.write('\n## C7 B966 and its uncapped proper-pair strengthening\n\nThe decisive one-pair residual is d+R+a+D+P<=6. A nonbipartite marked graph with at most four edges contains a triangle; the final profile has d=2,R=1,P=3,a=D=0. The actual object partition removes its cup square. The retained original route reaches a sixteen-arrow four-object endpoint, handled by both the marked-component comparison and the direct strong-pair/interval partition. '+comp966+'\n\n## C7 B690: all categories at eight arrow excesses\n\nThe decisive interface inequality is n>=2k+q^2-1 for a proper no-retract strong component of q objects. Actual retract deletion reduces to this scope; q>=3 is incompatible with n<=2k+7. The proper-pair and ordered cases then invoke fully proved results on the identical category. '+comp690+'\n')
    with (B/'HOW_THE_RUN_WORKED.md').open('a') as f:
        f.write('\n## C7 B966 and B690: closing the source endpoint\n\nThe B966 worker completed a weighted component proof before opening its original. Root noticed that it proves the same excess bound without the numerical cap. To retain the different original method in full, root rebuilt its final sixteen-arrow case using actual folds and two complete endpoint arguments; the worker read all239 lines and contributed the direct full partition. The original invocation of the unfinished global lower17 theorem is thus replaced by a complete displayed proof at this exact endpoint, with the earlier comparison record preserved. B690 then uses the complete strong-pair result after actual retract deletion, while both its small-count and original minimum23 arguments remain printed.\n')

if __name__=='__main__':
    main()
