#!/usr/bin/env python3
"""Print the exact three-element-sink/five-state minimum with its full proof."""
import hashlib
import json
from datetime import datetime, timezone
from c7_record_result import B, record_result

eid = 'E:FINMON:C:right-zero-five-state-minimum24'
draft = B/'work_notes/c7_b860_minimum24_draft.tex'
digest = 'f73b6df9ea44a23b9c30d96510d179448bc2fc345a0e04b440b1b1188408242c'
assert hashlib.sha256(draft.read_bytes()).hexdigest() == digest
raw = next(line for line in (B.parents[1]/'inputs/TOME_VI_B/index/LIBRARY_UNITS.jsonl').read_bytes().splitlines(keepends=True)
           if json.loads(line)['id'] == eid)
unit = json.loads(raw)
assert hashlib.sha256(unit['statement'].encode()).hexdigest() == 'fb009dbe3a264f74f0c24da5ce67da441b59d9b2070adce386ac560f76e520cc'
assert hashlib.sha256(unit['proof'].encode()).hexdigest() == '97463eaa457db12783950ff0c542bf42e3a4e7ed39901b539164d83723eb0969'
chapter = 'chapters/finmon_right_zero_five_state_minimum24.tex'
(B/chapter).write_bytes(draft.read_bytes())
label = 'cor:finmon-right-zero-five-state-minimum24'
checks = ('Root fully read the complete487-line statement-first proof, all417 printable lines, the complete '
          'post-seal comparison, the whole original JSONL445 record including the829-character proof, '
          'the188-line new control and its full report, and the isolated typesetting report. Root checked '
          'the graph functors, equivariant forest collapse, projective presheaf, integral retract and actual '
          'homological Whitehead map, full component-bar exact sequence, disconnected cycle map and its '
          'chain polynomial, and the literal upper-model homotopy inverses. Root did not rerun the controls '
          'or claim an independent root statement-first derivation. The printed minimum22 and upper22 '
          'theorems are exact disclosed prerequisites.')
credit = ('Original exact assertion: credited AI FINMON archive. Separate statement-first full proof, '
          'definition-only controls, source comparison and complete printable draft: GPT-6 Astra Pro '
          '(OpenAI), /root/brief_review. Full root proof/code/report/original/comparison/draft check and '
          'immediate printing: same model, root. SERIES_BOOK_VI_C7; reasoning effort not exposed; '
          'no human expert review or novelty claim.')
records = ('work_notes/c7_b860_minimum24_statement_first.md; '
           'work_notes/c7_b860_minimum24_postcomparison.md; work_notes/c7_b860_minimum24_draft.tex; '
           'work_notes/c7_b860_definition_controls/verify.py; work_notes/c7_b860_definition_controls/report.json; '
           'work_notes/c7_b860_definition_controls/category24_definition.json; '
           'work_notes/c7_b860_definition_controls/graph_shape_coverage.json; '
           'work_notes/c7_b860_root_print_review.json')
exposure = ('The complete487-line proof was sealed10:23:37.077635UTC before original target/producers '
            'were opened. The fresh controls ran10:27:44.332390–10:27:44.337886UTC, also before target '
            'exposure. Worker first opened the full original record10:27:53.058638UTC. Root fully read '
            'the sealed proof before the original, then all final materials and the exact original record '
            'at about10:41–10:42UTC. The original unnamed preceding reduction was not opened as a new '
            'proof input: its needed scope is proved fully here. No historical upper22 homotopy calculation '
            'was rerun; the fresh control rechecks the literal table and the newly constructed category/maps.')
stamp = record_result(
    row_id='B-00860',chapter=chapter,label=label,
    title='The exact minimum for the three-element right-zero sink',environment='corollary',
    after='chapters/finmon_act_cone_minimum22',checks=checks,credit=credit,
    reason='The actual graph model has at most5 vertices plus edges. Projective two-point covers and the complete residual loop/parallel-cycle argument exclude non-reducing cases. Forests and all-loop graphs give specified homotopy equivalences to ordinary act cones, so the exact minimum22 yields24. The literal source18/state3 model with trivial three-element sink action attains24 by explicit section, collapse and natural transformation.',
    faithfulness='The exact three-element sink R={1,p,q}, ab=b for nonidentity sink actors, arbitrary finite source monoid, at most5 crossing states, commuting actions and attained minimum24 are retained. The four-element sink in B873/B874 is not substituted or used as a numerical input.',
    records=records,human_names='Allen Hatcher; Daniel Quillen',human_sources='Hatcher2002; Quillen1973',
    human_loci='Hatcher Section3.2 pp206–210, simply connected homological Whitehead comparison Corollary4.33 pp367–368, and homotopy gluing Section4G pp457–459; Quillen Higher I Section1 Proposition2 and Corollary1 p92. Printed natural graph, projective two-point cover, binary-act cup, minimum22 and upper22 proofs are the exact prerequisites.',
    human_reading='Previously recorded primary readings of normalized cups, CW gluing, natural transformations and homological Whitehead apply. No new complete primary-source reading is claimed in this integration. The new functors, chain exact sequence, polynomial and homotopy inverses are all explicitly proved.',
    source_exposure=exposure,scope=unit['statement'],original_statement=unit['statement'],
    events=[('/root/brief_review','independent re-proof','Complete487-line separate statement-first proof sealed before target exposure, including every disconnected graph case and actual ordinary-cone equivalences.'),
            ('root','targeted proof check',checks),
            ('/root/brief_review','computation or formal certificate','Fresh definition-only control executed once before target exposure. It checks all7020 composable associativity equations of the24-arrow table,396 collapse and382 section equations,22 retraction equalities,24 naturality equalities, and all199 labeled graph shapes. Altering p after c1 rejects the functor equation; omitting the parallel-edge branch leaves a concrete graph uncovered. It rechecks6862 inherited category22 associativity equations but does not rerun its homotopy calculation. Root read full code/report without rerunning.')],
    source_tier_basis='Complete separately sealed proof with actual homotopy equivalences, full root proof/code/report/original/comparison/draft review, and complete printed derivation.',
    literature_keys=['FinArchiveTwenty','Hatcher2002','Quillen1973'])
review = dict(completed_at_utc=datetime.now(timezone.utc).isoformat(),original_id=eid,
              original_record_sha256=hashlib.sha256(raw).hexdigest(),
              original_statement_sha256=hashlib.sha256(unit['statement'].encode()).hexdigest(),
              original_proof_sha256=hashlib.sha256(unit['proof'].encode()).hexdigest(),
              printed_at_utc=stamp,chapter=chapter,chapter_sha256=digest,root_reading_scope=checks,
              comparison='Exact statement and original lower/upper assembly agree with the complete new proof. The preceding unnamed reduction is supplied directly, not claimed reread. No original source fault found.',
              new_execution_by_root=False)
(B/'work_notes/c7_b860_root_print_review.json').write_text(json.dumps(review,indent=2)+'\n')
(B/'records/c7_right_zero_minimum24_integration.json').write_text(json.dumps(review,indent=2)+'\n')
with (B/'DECISIVE_STEPS.md').open('a') as f:
    f.write('\n## C7 B860: the exact three-element-sink minimum24\n\nThe key numerical transfer uses actual ordinary-act homotopy equivalences. A forest uses the component functor; an all-loop graph uses the integral retraction, the nonzero CP2 square and the simply connected homological Whitehead theorem. The remaining disconnected rank-one cycle graphs are excluded by the natural component-bar sequence and the equivariant degree3 cycle map, whose chain polynomial gives48 times the square equal to zero over Q. The definition-only control work_notes/c7_b860_definition_controls/verify.py constructs the complete24-arrow upper table from the known22-arrow model and checks7020 associativity,396 collapse,382 section and24 naturality equations. Its known case is the literal ordinary22 category and its identity/trivial-sink comparison. Altering one crossing product gives different arrows in the functor equation. All199 small graph shapes are covered; removing the parallel-edge case produces the explicit two-edge cycle plus isolated vertex. No source/action census or new homology computation is claimed.\n')
with (B/'HOW_THE_RUN_WORKED.md').open('a') as f:
    f.write('\n## C7 B860: keeping the fixed sink and the actual transfer\n\nThe three-element fixed sink was recovered from the clean statement before any target proof was opened. brief_review used the already proved ordinary minimum22 and the literal upper22 model, then supplied the complete five-state graph reduction, including disconnected cases. The all-loop branch was carried through an integral retract to an actual homotopy equivalence, preserving the precise hypothesis required by minimum22. The complete proof and fresh category/graph controls preceded source exposure. Root read the full proof, every final printable line, the entire new code/report, comparison and original record before printing. The actual upper functors retain every source and crossing arrow and contract only the prescribed sink through the component p. No four-element-sink numerical theorem was substituted.\n')
