#!/usr/bin/env python3
"""Print the fully reviewed B838 after checkpoint09's source freeze closes."""
import hashlib
import json
from datetime import datetime, timezone
from c7_record_result import B, record_result

def main():
    eid = 'E:FINMON:C:one-row-excess-act-cups'
    draft = B / 'work_notes/c7_b838_one_row_excess_draft.tex'
    expected = '509968ec6f12187f1efb87b4e87e249f15b72bdec8f1813ad4d86826182dd902'
    assert hashlib.sha256(draft.read_bytes()).hexdigest() == expected
    raw = next(x for x in (B.parents[1] / 'inputs/TOME_VI_B/index/LIBRARY_UNITS.jsonl').read_bytes().splitlines(keepends=True)
               if json.loads(x)['id'] == eid)
    unit = json.loads(raw)
    assert hashlib.sha256(unit['statement'].encode()).hexdigest() == 'c729fe1181fea6b174fa2d362866596fb128b3378905049af240b374e7e84489'
    assert hashlib.sha256(unit['proof'].encode()).hexdigest() == '8b47e017389810c6a2cbbe7db65935be01dd3f7ceacde4803b8635d8f082e2b2'
    chapter = 'chapters/finmon_one_row_excess_act_cups.tex'
    label = 'thm:finmon-one-row-excess-act-cups'
    assert not (B / chapter).exists()
    assert r'\tag{' not in draft.read_text()
    (B / chapter).write_bytes(draft.read_bytes())
    checks = ('Root fully read the 184-line sealed statement-first proof, 168-line new definition control, '
              '36-line report, 131-line full comparison, 255-line draft, and complete original JSONL121 '
              'record with its 95-line proof and every metadata field. The local minimal-ideal '
              'identification, explicit Green-row multipliers, inverse row-class maps, local group '
              'isomorphisms and identity functor on the full original cone were checked. The source '
              'method is retained with its projective row module, natural class functional, finite '
              'quotient act, interval diagram, pointed bar/cofiber maps and strict circle power map. '
              'Root read every code/report line without replay. No separate root statement-first '
              'derivation is claimed; root reminded the worker of the already proved B698 application '
              'before the worker seal, as recorded there.')
    credit = ('Original exact assertion and specialized direct class construction: credited AI FINMON '
              'archive. Separate statement-first application, fresh finite definition control, full '
              'original comparison and printable draft: GPT-6 Astra Pro (OpenAI), /root/brief_review. '
              'Full root proof/code/report/source/comparison/draft check and printing: same model, root. '
              'The complete printed B698 theorem is the disclosed prerequisite. SERIES_BOOK_VI_C7; '
              'reasoning effort not exposed; no human expert review or novelty claim.')
    records = '; '.join('work_notes/' + name for name in [
        'c7_b838_one_row_excess_statement_first.md', 'c7_b838_one_row_excess_postcomparison.md',
        'c7_b838_original_postseal.json', 'c7_b838_one_row_excess_draft.tex',
        'c7_b838_definition_control/verify.py', 'c7_b838_definition_control/report.json',
        'c7_b838_definition_control/literal_data.json', 'c7_b838_root_print_review.json'])
    exposure = ('Complete 184-line proof sealed 11:05:45.934027 UTC before target exposure, using the '
                'fully read 456-line B698 prerequisite and the disclosed root reminder. The fresh '
                'control ran 11:07:27.952536 to 11:07:27.953789 UTC before the original was opened. '
                'Worker read the complete original record at 11:07:57.389973 UTC. Root then fully '
                'read proof, code, report, comparison and draft before opening all original fields. '
                'No target producer or historical census was used.')
    computation = ('Two literal two-object Rees categories over C2 are constructed from their sandwich '
                   'products. Positive row profile (2,1): 14 arrows, 98 composable pairs and 686 '
                   'associativity equations. Local ideals, Green right classes, explicit multipliers '
                   'and local-group maps check. Its singleton-act cone has 17 arrows, 115 pairs, '
                   '801 associativity equations and 17 terminal-transformation equations, giving '
                   'the known contractible case. Omitting excess one gives row profile (3,1), '
                   '18 arrows, 162 pairs and 1458 associativity equations; the actual three-row '
                   'local ideal fails the tested B698 application condition. No nonzero cup is '
                   'claimed for that omission example. Root reviewed without replay.')
    stamp = record_result(
        row_id='B-00838', chapter=chapter, label=label, title='One total row excess',
        environment='theorem', after='chapters/finmon_categorical_two_row_acts',
        checks=checks, credit=credit,
        reason='The nonnegative row excesses sum to one, so exactly one local minimal ideal has two rows and all others have one. Explicit local ideal and Green-class maps verify the exact B698 hypotheses. The identity functor on the entire original source and act cone transfers its proved degree-two product vanishing. The source specialized class construction is also retained with all its actual maps.',
        faithfulness='The complete original finite strongly connected source, categorical minimal Rees ideal, arbitrary finite maximal group, exact total row excess one, nonempty finite right act and specified trivial-sink cone are retained. The original-cone conclusion concerns every rational H2-by-H2 product; no claim in other degrees is substituted.',
        records=records, human_names='Saunders Mac Lane; Allen Hatcher',
        human_sources='MacLaneAct27; Hatcher2002',
        human_loci='The exact printed prerequisite thm:finmon-categorical-two-row-act-cups and its cited bar, Ext, cofibration, homotopy-gluing and cup constructions.',
        human_reading='Worker freshly read all 456 lines of the printed B698 proof. Root prior full review of that proof and its primary-source reading records apply. No new primary-source reading is claimed for this application.',
        source_exposure=exposure, scope=unit['statement'], original_statement=unit['statement'],
        events=[('/root/brief_review','independent re-proof','Complete statement-first application with explicit local-minimal-ideal, Green-row, local-group and identity-functor identifications, using the disclosed printed B698 theorem and root prerequisite reminder.'),
                ('root','targeted proof check',checks),
                ('/root/brief_review','computation or formal certificate',computation)],
        source_tier_basis='Complete statement-first exact application, full root proof/code/report/original/comparison/draft review, explicit maps and finite controls with a known case and a failing hypothesis implication.',
        literature_keys=['FinArchiveTwenty','MacLaneAct27','Hatcher2002'])
    review = dict(completed_at_utc=datetime.now(timezone.utc).isoformat(), printed_at_utc=stamp,
                  original_id=eid, original_record_sha256=hashlib.sha256(raw).hexdigest(),
                  chapter=chapter, chapter_sha256=expected, root_reading_scope=checks,
                  original_comparison='No defect found. The exact direct application and the retained specialized source method prove the same original degree-two assertion.',
                  root_control_replay=False)
    for name in ['work_notes/c7_b838_root_print_review.json','records/c7_one_row_excess_integration.json']:
        (B / name).write_text(json.dumps(review,indent=2)+'\n')
    with (B / 'DECISIVE_STEPS.md').open('a') as f:
        f.write('\n## C7 B838: one total row excess on the actual source\n\n'+computation+' The decisive universal implication is that every nonnegative r_c-1 is at most one. The local Green-row bijection and the identity functor on the original cone make the B698 application exact. The complete direct class construction is retained as well.\n')
    with (B / 'HOW_THE_RUN_WORKED.md').open('a') as f:
        f.write('\n## C7 B838: an unresolved exact consequence of the two-row theorem\n\nThe established B698 theorem suggested checking the pending one-total-row-excess entry. brief_review verified its local hypotheses and unchanged cone explicitly before opening the original. The root prerequisite reminder is disclosed. Fresh controls preceded original exposure. The original also contained a specialized averaging, class-quotient and interval construction, which was retained with its actual maps. Root fully read every proof, program, output, source, comparison and draft before printing.\n')

if __name__ == '__main__':
    main()
