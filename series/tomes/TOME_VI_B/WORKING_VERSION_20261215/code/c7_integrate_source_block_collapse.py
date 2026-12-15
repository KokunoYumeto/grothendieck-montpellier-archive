#!/usr/bin/env python3
"""Print the complete checked B840 statement and both actual-map proofs."""
import hashlib
import json
from datetime import datetime, timezone
from c7_record_result import B, record_result

def main():
    eid = 'E:FINMON:C:one-row-source-block-collapse'
    draft = B / 'work_notes/c7_b840_source_block_collapse_draft.tex'
    expected = '92981236b9d0dcc8fb185f59855791a2a671861cf1e40fdb621829e81c11379b'
    assert hashlib.sha256(draft.read_bytes()).hexdigest() == expected
    raw = next(x for x in (B.parents[1] / 'inputs/TOME_VI_B/index/LIBRARY_UNITS.jsonl').read_bytes().splitlines(keepends=True)
               if json.loads(x)['id'] == eid)
    unit = json.loads(raw)
    assert hashlib.sha256(unit['statement'].encode()).hexdigest() == 'b8d1680373b6b746a1798581d0b1ad2ea74a21cbfb348cc262c95ea08572abec'
    assert hashlib.sha256(unit['proof'].encode()).hexdigest() == 'cf36eb2cb7c18b502eecb669057b5ec2261d08d2620c0a13706bd1be932ebcba'
    chapter = 'chapters/finmon_one_row_source_block_collapse.tex'
    label = 'lem:finmon-one-row-source-block-collapse'
    assert not (B / chapter).exists()
    assert r'\tag{' not in draft.read_text()
    (B / chapter).write_bytes(draft.read_bytes())
    checks = ('Root fully read the sealed 323-line statement-first proof, all 390 lines of the new '
              'definition-based control, every value of its 819-line report in complete compact JSON, '
              'the 451-line printable two-method draft, the entire 344-line comparison, and the '
              'complete original JSONL251 record with its 38-line proof, all metadata and pre-cleanup '
              'statement. Root checked the unique u_i and v_i arrows, inverse orbit representative '
              'maps, strict quotient and section functors, all source and sink naturality equations, '
              'empty cases, the full element-category comparison, bisimplicial crossing space and '
              'compatible barycentric/prism gluing. The code and report were read without replay. '
              'No separate root statement-first derivation is claimed.')
    credit = ('Original exact assertion and element-category mixed-nerve argument: credited AI FINMON '
              'archive. Separate complete statement-first direct functor proof, fresh literal controls, '
              'full source comparison and two-method printable draft: GPT-6 Astra Pro (OpenAI), '
              '/root/four_state_reproof. Full root proof/code/report/draft/comparison/original review '
              'and printing: same model, root. SERIES_BOOK_VI_C7; reasoning effort not exposed; '
              'no human expert review or novelty claim.')
    records = '; '.join('work_notes/' + n for n in [
        'c7_b840_source_block_statement_derivation.md', 'c7_b840_presource_scope.json',
        'c7_b840_definition_controls.py', 'c7_b840_definition_controls.json',
        'c7_b840_original_comparison_and_worker_review.md',
        'c7_b840_source_block_collapse_draft.tex', 'c7_b840_comparison_and_draft_scope.json',
        'c7_b840_root_print_review.json'])
    exposure = ('Complete statement-first proof sealed at 11:05:23.155033 UTC before the target proof, '
                'producer and proof metadata were opened. The full printed 202-line categorical Rees '
                'proof and earlier B842/B1007 methods were disclosed prior exposure. Fresh control '
                'ran 11:08:07.826126 to 11:08:07.840009 UTC before the full original was read. Root '
                'read the whole separate proof before target exposure, then the code/report/draft, '
                'complete comparison and complete original record. The linked A-high-one-sided '
                'target proof was not opened or used.')
    computation = ('The literal strong source block has two objects, trivial minimal group, rows (1,1) '
                   'and unrestricted unequal columns (2,3), giving 12 arrows. Its interval complement '
                   'and representable-plus-fixed-point acts give 29 arrows, and its actual quotient '
                   'has seven. All 4550 checks passed, including 1087 source-category associativity '
                   'triples, the complete quotient/section/naturality equations and opposite-model '
                   'checks. The quotient has a free two-simplex/composite-edge collapse to a circle; '
                   'both F2 first-homology dimensions are one, with source dimensions (4,25,126), '
                   'boundary ranks (3,21), and quotient dimensions (3,4,1), ranks (2,1). Omitting '
                   'one-row structure gives an eleven-arrow regular-act cone on the identity-adjoined '
                   '2-by-2 rectangular band. Its integral four-term cycle and cocycle pair to one, '
                   'all 144 normalized triple cocycle equations hold, and its orbit quotient is an '
                   'interval. This is a complete explicit failure witness for that omitted hypothesis; '
                   'no finite-category census or higher homology check is claimed. Root reviewed '
                   'without replay.')
    stamp = record_result(
        row_id='B-00840', chapter=chapter, label=label,
        title='Collapsing a source block with one minimal row', environment='lemma',
        after='chapters/finmon_trivial_group_opposite_corner', checks=checks, credit=credit,
        reason='The singleton actual minimal-arrow sets give f u_i=u_j. The orbit representative [x] maps to x u_i with inverse z maps to [z]. These maps define a section with QJ=Id and JQ naturally mapping to Id; the sink construction gives the opposite naturality direction. The complete original element-category and mixed-nerve proof realizes the same Q and J.',
        faithfulness='The full finite strongly connected source block, its full arbitrary complement, absence of incoming arrows, trivial minimal group, exactly one minimal row at every object and arbitrary column counts are preserved. The exact quotient functor induces a homotopy equivalence. The sink/one-column assertion is proved with explicit maps, including empty complements and empty incident acts.',
        records=records, human_names='Daniel Quillen; Allen Hatcher',
        human_sources='Quillen1973; Hatcher2002',
        human_loci='Quillen Higher algebraic K-theory I, section 1 Proposition 2, page 92; Hatcher Algebraic Topology section 4G, Proposition 4G.1 and homotopy gluing, pages 457-459. The already printed categorical Rees proof supplies the minimal-coordinate sets.',
        human_reading='The primary natural-transformation and homotopy-gluing reading scopes are retained in the earlier B842/B1007 records; no additional primary full-proof reading is claimed. Worker freshly read all 202 lines of the printed categorical Rees proof.',
        source_exposure=exposure, scope=unit['statement'], original_statement=unit['statement'],
        events=[('/root/four_state_reproof','independent re-proof','Complete statement-first direct quotient/section/natural-transformation proof with unrestricted columns and explicit sink dual.'),
                ('root','targeted proof check',checks),
                ('/root/four_state_reproof','computation or formal certificate',computation)],
        source_tier_basis='Complete separate statement-first proof, full root proof/code/report/draft/comparison/original review, both full retained methods and exact literal controls with known and failing cases.',
        literature_keys=['FinArchiveTwenty','Quillen1973','Hatcher2002'])
    review = dict(completed_at_utc=datetime.now(timezone.utc).isoformat(), printed_at_utc=stamp,
                  original_id=eid, original_record_sha256=hashlib.sha256(raw).hexdigest(),
                  chapter=chapter, chapter_sha256=expected, root_reading_scope=checks,
                  original_comparison='No defect found in the complete original record. Both retained constructions realize the same actual orbit quotient and its section.',
                  root_control_replay=False)
    for n in ['work_notes/c7_b840_root_print_review.json','records/c7_source_block_collapse_integration.json']:
        (B / n).write_text(json.dumps(review,indent=2)+'\n')
    with (B / 'DECISIVE_STEPS.md').open('a') as f:
        f.write('\n## C7 B840: actual one-row block quotient\n\n'+computation+' The decisive universal step is the inverse orbit map [x] to x u_i and the natural transformation with component u_i. The identity of the quotient object is sent by the section to 1_a. The local e is retained as a natural-transformation component, with every identity and composition checked.\n')
    with (B / 'HOW_THE_RUN_WORKED.md').open('a') as f:
        f.write('\n## C7 B840: from a corner quotient to a full source block\n\nThe proved B842 and B1007 constructions motivated the pending full-block target. four_state_reproof wrote a complete statement-first quotient, section and natural homotopy with arbitrary columns. Fresh literal controls preceded the original exposure. The original element-category gluing proof was then expanded in full, with the same Q and J identified on the mixed nerve. Root read all proof, code, output, draft, comparison and original fields before immediate printing.\n')

if __name__ == '__main__':
    main()
