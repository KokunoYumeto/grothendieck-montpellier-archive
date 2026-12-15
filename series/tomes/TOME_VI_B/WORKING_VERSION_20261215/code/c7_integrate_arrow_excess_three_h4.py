#!/usr/bin/env python3
"""Print B693 and its two complete auxiliary lemmas after full root reading."""
import hashlib
import json
from datetime import datetime, timezone
from c7_record_result import B, record_result, record_auxiliary

def main():
    eid = 'E:FINMON:C:arrow-excess-three-H4'
    draft = B / 'work_notes/c7_b693_arrow_excess_three_h4_draft.tex'
    expected = '3aceb10f77f13d918e8d7ca4622e80e85a14187d7dae1b6f1475add2937b277c'
    assert hashlib.sha256(draft.read_bytes()).hexdigest() == expected
    manifest = json.loads((B / 'work_notes/c7_b693_complete_scope.json').read_text())
    assert all(hashlib.sha256((B / a['path']).read_bytes()).hexdigest() == a['sha256'] for a in manifest['artifacts'])
    raw = next(x for x in (B.parents[1] / 'inputs/TOME_VI_B/index/LIBRARY_UNITS.jsonl').read_bytes().splitlines(keepends=True)
               if json.loads(x)['id'] == eid)
    unit = json.loads(raw)
    assert hashlib.sha256(unit['statement'].encode()).hexdigest() == 'c7c266add833ee1cd09918ab305aef4b1b31e72c95ce38ea60faf519d23fb70e'
    assert hashlib.sha256(unit['proof'].encode()).hexdigest() == 'd101c527f039502bb21221b79cedbaefa70b89e79d04d98b188b0f3e728471dc'
    chapter = 'chapters/finmon_arrow_excess_three_h4.tex'
    label = 'lem:finmon-arrow-excess-three-h4'
    assert not (B / chapter).exists()
    assert r'\tag{' not in draft.read_text()
    (B / chapter).write_bytes(draft.read_bytes())
    checks = ('Root wrote and sealed a complete 346-line proof before seeing the separate 249-line '
              'worker proof or target original. Root then read that entire worker proof and the entire '
              'original JSONL165 statement, proof and metadata. Root subsequently read all 266 lines '
              'of the fresh definition-based program, the complete 230-line report, all 225 lines '
              'of the full comparison, all 621 lines of the printable draft and the full aggregate '
              'manifest. Every retract comma map, exact arrow budget, strong-pair contraction, '
              'singleton-support object-block map, relative-bar projection, small-monoid classification '
              'and resolution, act-space map, signed chain relationship and edge-nerve gluing was '
              'checked. Root did not rerun the worker controls or read every literal-data byte. '
              'The sealed root proof is unchanged; its explicit post-save clarification of the '
              'semisimple binary-edge orders (2,1) and (1,2) is retained in the comparison and draft.')
    credit = ('Original exact fourth-homology assertion and original proof: credited AI FINMON archive. '
              'Separate complete statement-first derivations: GPT-6 Astra Pro (OpenAI), root and '
              '/root/minimum25_reproof, each saved before mutual proof and target-original exposure. '
              'Fresh finite definition controls, complete comparison and combined printable draft: '
              'same model, /root/minimum25_reproof. Full root code/report/comparison/draft check '
              'and immediate printing: root. The previously proved small-corner, Rees, relative-bar '
              'and act-kernel results are disclosed inputs. SERIES_BOOK_VI_C7; reasoning effort '
              'not exposed; no human expert review or novelty claim.')
    records = '; '.join('work_notes/' + n for n in [
        'c7_b693_clean_statement_packet.json', 'c7_b693_fourth_homology_statement_first.md',
        'c7_b693_root_statement_first.md', 'c7_b693_statement_first_scope.json',
        'c7_b693_root_statement_first_scope.json', 'c7_b693_original_record_after_complete_saves.json',
        'c7_b693_full_original_and_root_comparison.md', 'c7_b693_control/verify.py',
        'c7_b693_control/report.json', 'c7_b693_control/literal_data.json',
        'c7_b693_arrow_excess_three_h4_draft.tex', 'c7_b693_complete_scope.json',
        'c7_b693_root_print_review.json'])
    exposure = ('The preceding B905 original invoked the B693 assertion but supplied no proof; this '
                'exposure was disclosed by both writers. Worker proof sealed 11:11:26.907007 UTC; '
                'root proof sealed 11:12:03.486781 UTC, with no mutual mathematical proof exchange '
                'or target-original reading before both saves. Worker first full original read '
                '11:12:50.247346 UTC. The fresh control ran 11:17:13.802483 UTC after both proofs '
                'and source comparison. No original producer was read or imported. The complete '
                'draft saved 11:22:16.774265 UTC was read in full by root before printing.')
    computation = ('Three literal categories and the explicit order-three projective resolution were '
                   'constructed from their definitions. All 215 associativity equations and 840 '
                   'normalized d-squared identities passed. The six-arrow strong pair has an actual '
                   'six-component-equation natural contraction; the six-arrow order-three constant-act '
                   'cone has the known H2=Q and Hj=0 for j>=3 from the exact short resolution. '
                   'Their d4/d5 ranks are (11,21) and (12,20), each with C4 dimension 32. The known '
                   'seven-arrow order-four example has ranks (34,100), C4 dimension 135 and H4 '
                   'dimension one; this rejects extension to excess four. Replacing the resolution '
                   'kernel vector a-b by a+b produces augmentation residual two. All source code '
                   'and report values were read by root; no replay, census, or fresh all-degree '
                   'computation is claimed. Full literal tables and boundary matrices are retained.')
    human_loci = ('Quillen Higher algebraic K-theory I, Theorem A and section 1 Proposition 2; '
                  'Hatcher Theorem 3B.6 pages 275-276, Corollary 3B.7 page 276 and Mayer-Vietoris '
                  'section 2.2 pages 149-150. Printed prop:fin-excess, lem:fin-corners, '
                  'lem:finmon-acyclic-eight-small-corners, lem:finmon-finite-category-rees and '
                  'lem:finmon-act-cone-literal-bar-kernel are the exact prior prerequisites.')
    human_reading = ('The already recorded primary Quillen and Hatcher reading scopes apply. Root '
                     'freshly read the complete Hatcher Kunneth passage during B906; this integration '
                     'claims no further new primary-page reading. All new classifications, maps, '
                     'short resolutions, signed comparisons and support arguments are printed fully.')
    stamp = record_result(
        row_id='B-00693', chapter=chapter, label=label,
        title='Fourth homology through three arrow excesses', environment='lemma',
        after='chapters/finmon_acyclic_excess_eight', checks=checks, credit=credit,
        reason='Actual retract-deletion inclusions preserve homotopy type and lower excess. The exact d+P+b+R budget leaves a contracted six-arrow strong pair or ordered support of strict height at most three. Singleton support has an actual all-degree rational comparison; a semisimple diagonal has the displayed relative resolution. The sole remaining tree has one order-three corner and one binary edge; its actual act cone has vanishing H4 by both complete small-monoid/bar calculations, and actual edge-nerve gluing completes the proof.',
        faithfulness='The complete original assertion is proved: every connected finite category with k objects and n<=2k+2 arrows including identities has H4(BC;Q)=0. No ordered-support hypothesis, finite-CW condition, bound on k, or corner projectivity is added to the statement. Actual maps relate every reduction and both completed act-space calculations.',
        records=records, human_names='Daniel Quillen; Allen Hatcher; Saunders Mac Lane',
        human_sources='Quillen1973; Hatcher2002; MacLaneAct27', human_loci=human_loci,
        human_reading=human_reading, source_exposure=exposure, scope=unit['statement'],
        original_statement=unit['statement'],
        events=[('root','independent re-proof','Complete 346-line statement-first proof sealed before the worker proof and original target were opened; all exact maps and the elementary order-three classification are preserved.'),
                ('/root/minimum25_reproof','independent re-proof','Complete separate 249-line statement-first proof sealed before the root proof and original target were opened; the Rees classification and augmentation-kernel route are retained.'),
                ('root','targeted proof check',checks),
                ('/root/minimum25_reproof','computation or formal certificate',computation)],
        source_tier_basis='Two separately sealed complete proofs, full root original/code/report/comparison/draft reading, complete exact comparison maps, and fresh literal controls with known and failing cases.',
        literature_keys=['FinArchiveTwenty','Quillen1973','Hatcher2002','MacLaneAct27'])
    auxiliary_stamps = []
    for alabel, title, scope in [
        ('lem:finmon-singleton-support-acyclic-comparison', 'Singleton support with acyclic corner spaces',
         'For a finite category with ordered support, singleton nonempty strict hom-sets and rationally acyclic corner spaces, the actual support functor is an all-degree rational homology isomorphism. The block realization homeomorphism and finite filtration maps are explicit.'),
        ('lem:finmon-order-three-trivial-pd-one', 'The trivial modules of the smallest monoids',
         'For every monoid of order at most three the trivial rational modules on both sides have projective dimension at most one. Every nonempty finite right or left act cone has zero rational homology in degrees at least three. Both complete classifications and both act-space calculations, including their signed chain relationship, are printed.')]:
        auxiliary_stamps.append(record_auxiliary(label=alabel,title=title,chapter=chapter,
            after='chapters/finmon_acyclic_excess_eight',parent_eid=eid,credit=credit,
            checks=checks,records=records,scope=scope,exposure=exposure,
            human_names='Daniel Quillen; Allen Hatcher; Saunders Mac Lane',
            human_sources='Quillen1973; Hatcher2002; MacLaneAct27',human_loci=human_loci,
            human_reading=human_reading))
    review = dict(completed_at_utc=datetime.now(timezone.utc).isoformat(),printed_at_utc=stamp,
                  auxiliary_printed_at_utc=auxiliary_stamps,original_id=eid,
                  original_record_sha256=hashlib.sha256(raw).hexdigest(),chapter=chapter,
                  chapter_sha256=expected,root_reading_scope=checks,
                  original_comparison='No defect found in the complete original record. Both first saves remain unchanged, and the post-save root semisimple-subcase wording clarification is explicit.',
                  root_control_replay=False)
    for n in ['work_notes/c7_b693_root_print_review.json','records/c7_arrow_excess_three_h4_integration.json']:
        (B / n).write_text(json.dumps(review,indent=2)+'\n')
    with (B / 'DECISIVE_STEPS.md').open('a') as f:
        f.write('\n## C7 B693: fourth homology at three excess\n\n'+computation+' The decisive universal residual is d=2,P=1,R=0 after the exact strong-component count, singleton-support comparison and semisimple relative bar. The explicit two-term projective resolution annihilates the actual order-three edge homology. The literal inclusion L into QS, the Tor exact sequence and the signed bar/cone composite minus that inclusion relate both full calculations.\n')
    with (B / 'HOW_THE_RUN_WORKED.md').open('a') as f:
        f.write('\n## C7 B693: verifying the stronger fourth-homology input\n\nB905 exposed the assertion without its proof. Root and minimum25_reproof each proved the complete exact target before opening the other derivation or the original. Their elementary and Rees classifications, and whole-action-space and augmentation-kernel comparisons, were both kept with explicit basis and signed chain maps. The fresh controls followed both proof saves and original comparison; their chronology is disclosed. Root preserved its first file and recorded the small semisimple-corner wording clarification separately. Full code/report/comparison/draft reading was followed by immediate printing of the main result and two proved auxiliaries. The prior B905 proof remains valid through its independently proved cup argument, while the new H4 theorem now also verifies the stronger original component input.\n')

if __name__ == '__main__':
    main()
