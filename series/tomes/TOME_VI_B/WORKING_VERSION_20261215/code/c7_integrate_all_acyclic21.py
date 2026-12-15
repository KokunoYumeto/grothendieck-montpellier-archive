#!/usr/bin/env python3
"""Print the complete two-method twenty-one-arrow trivial-corner theorem."""
import hashlib
import json
from datetime import datetime, timezone
from c7_record_result import B, record_result, record_auxiliary

eid = 'E:FINMON:C:all-acyclic21'
draft = B/'work_notes/c7_b689_all_acyclic21_draft.tex'
digest = '2bf682afb16abb390ddc290954e7fe8dee37bf05769d118e7d4abe1a409d2e42'
assert hashlib.sha256(draft.read_bytes()).hexdigest() == digest
raw = next(line for line in (B.parents[1]/'inputs/TOME_VI_B/index/LIBRARY_UNITS.jsonl').read_bytes().splitlines(keepends=True)
           if json.loads(line)['id'] == eid)
unit = json.loads(raw)
assert hashlib.sha256(unit['statement'].encode()).hexdigest() == '68b55e2013b55979c6081923d64499b877818e2d051c01501de8fb882647c5de'
assert hashlib.sha256(unit['proof'].encode()).hexdigest() == '925bd8b9c949186ae5a10a220e8b7e45a6ff986d8ca59db40da194abbfa2a918'
chapter = 'chapters/finmon_all_acyclic_twenty_one.tex'
(B/chapter).write_bytes(draft.read_bytes())
label = 'thm:finmon-all-acyclic-twenty-one'
checks = ('Root fully read all350 lines of the sealed statement-first derivation, all257 lines of its new '
          'control program and all416 lines of its output, all100 original proof lines and the supplied metadata, '
          'the complete337-line comparison and354-line printable chapter. The original reading completed only '
          'after the new proof. Every object-count case, graph partition, actual full-subcategory application, '
          'outside-simplex count and doubled-level face projection was checked. The two separately named '
          'original small-chain proof fields were not opened; their needed Q and F2 conclusions are proved '
          'directly by the printed full-block lemma. Root did not rerun the finite controls.')
credit = ('Original exact assertion and second top-dimensional-face method: credited AI FINMON archive. '
          'Separate complete statement-first partition proof, finite controls, original comparison and full '
          'two-method draft: GPT-6 Astra Pro (OpenAI), /root/four_state_reproof. Full root proof/code/report/'
          'original/comparison/draft reading and immediate printing: same model, root. The previously proved '
          'arbitrary-object-partition and B682 theorems are disclosed prerequisites. SERIES_BOOK_VI_C7; '
          'reasoning effort not exposed; no human expert review or novelty claim.')
records = ('work_notes/c7_b689_all_acyclic21_statement_derivation.md; work_notes/c7_b689_presource_scope.json; '
           'work_notes/c7_b689_definition_controls.py; work_notes/c7_b689_definition_controls.json; '
           'work_notes/c7_b689_original_comparison_and_worker_review.md; '
           'work_notes/c7_b689_all_acyclic21_draft.tex; work_notes/c7_b689_root_print_review.json')
exposure = ('The complete350-line worker proof and controls were sealed at10:23:22.760133UTC before original '
            'target proof, metadata or producer exposure. Root had read the full new proof/code/report before '
            'the full100-line target proof was actually read in two bounded chunks at about10:33–10:34UTC; '
            'the preceding truncated request was not counted as reading. The worker and root then fully '
            'checked the source method and retained it as the complete second proof. The separate original '
            'small-chain proof fields remain unopened; no full verification of those archival proofs is claimed.')
human_loci = ('Hatcher Section3.2 pp209–210, Proposition3.10 p210, and Theorem3.19 p220. '
              'The actual arbitrary-object-partition proof and the complete B682 proof are printed prerequisites.')
human_reading = ('Previously recorded primary readings of relative cup products and the CP2 cohomology ring '
                 'apply. No new full-page primary reading is claimed in this integration. All new finite '
                 'chain maps and graph arguments are printed in full.')
stamp = record_result(
    row_id='B-00689', chapter=chapter, label=label, title='Acyclic categories with trivial corners',
    environment='theorem', after='chapters/finmon_acyclic_excess_eight', checks=checks,
    credit=credit, reason='The five-object case has a singleton adjacent arrow in an actual full triple; the six-object parallel-hom graph has at most four edges and admits the proved balanced partition. Relative cup products vanish on the original category. B682 handles at least seven objects. A complete second proof retains the original mod-two outside-simplex count and explicit top-boundary face projections.',
    faithfulness='The full exact original assertion is retained: every finite category with identity endomorphisms, ordered support, arbitrary parallel arrows and at most21 arrows including identities is excluded from the CP2 homotopy type. No Betti-rank or first-homology hypothesis is added.',
    records=records, human_names='Allen Hatcher', human_sources='Hatcher2002', human_loci=human_loci,
    human_reading=human_reading, source_exposure=exposure, scope=unit['statement'], original_statement=unit['statement'],
    events=[('/root/four_state_reproof','independent re-proof','Complete separate partition proof sealed before target exposure, using disclosed arbitrary-partition and B682 prerequisites; all object counts covered.'),
            ('root','targeted proof check',checks),
            ('/root/four_state_reproof','computation or formal certificate','Fresh definition-only control executed once10:22:01.724447–10:22:01.821659UTC: all1941 six-vertex graphs with at most4 edges,19410 independent balanced partitions,106 literal three-object categories,3150 associativity equations, exact boundary composites and split endpoint faces. Five-edge star and binary-adjacent/singleton-long category detect the exact omitted hypotheses. Root fully read code/output without rerunning.')],
    source_tier_basis='Complete separately sealed proof, full root proof/code/report/original/comparison/draft review, and both complete proof methods printed.',
    literature_keys=['FinArchiveTwenty','Hatcher2002'])
aux = [
    ('lem:finmon-acyclic-small-full-blocks','Small full blocks and five-object chains',
     'Over Q or F2, the stated small full blocks have zero second cohomology; all degree-two products on five-object categories below24 arrows vanish, and their fourth homology/cohomology vanish through17 arrows. The integral endpoint-face left inverse proves precisely the two field scopes.'),
    ('lem:finmon-six-vertex-four-edge-partition','A balanced partition of a sparse six-vertex graph',
     'Every simple six-vertex graph with at most4 edges admits two3-vertex blocks each spanning at most one edge; the complete constructive case proof is printed.')]
for alabel, title, scope in aux:
    record_auxiliary(label=alabel,title=title,chapter=chapter,after='chapters/finmon_acyclic_excess_eight',
                     parent_eid=eid,credit=credit,checks=checks,records=records,scope=scope,exposure=exposure,
                     human_names='Allen Hatcher',human_sources='Hatcher2002',human_loci=human_loci,
                     human_reading=human_reading)
review = dict(completed_at_utc=datetime.now(timezone.utc).isoformat(),original_id=eid,
              original_record_sha256=hashlib.sha256(raw).hexdigest(),
              original_statement_sha256=hashlib.sha256(unit['statement'].encode()).hexdigest(),
              original_proof_sha256=hashlib.sha256(unit['proof'].encode()).hexdigest(),
              printed_at_utc=stamp,chapter=chapter,chapter_sha256=digest,root_reading_scope=checks,
              comparison='No defect found in the exact original assertion or its100-line proof at the explicitly supplied prerequisite scopes. Both distinct complete methods are retained.',
              new_execution_by_root=False)
(B/'work_notes/c7_b689_root_print_review.json').write_text(json.dumps(review,indent=2)+'\n')
(B/'records/c7_all_acyclic21_integration.json').write_text(json.dumps(review,indent=2)+'\n')
with (B/'DECISIVE_STEPS.md').open('a') as f:
    f.write('\n## C7 B689: trivial corners through twenty-one arrows\n\nThe decisive finite structure is an actual full-object partition. On three objects an adjacent singleton makes projection of the two-boundary an integral basis bijection. Below24 arrows on five objects, such a triple has a two-object complement. On six objects the21-arrow bound leaves at most4 parallel hom-sets, and the complete sparse-graph argument gives two suitable triples. The printed arbitrary-partition maps annihilate their cups. The fresh definition-based program work_notes/c7_b689_definition_controls.py checks all1941 graphs and19410 partitions, plus106 literal categories and3150 associativity equations. Thin triples are known zero-H2 controls; the binary-adjacent, singleton-long category has the explicit nonzero2-cycle, and the five-edge star fails the partition requirement. These failures test the exact hypotheses. The original independent method is preserved through literal chain inclusions and selected face matrices on both doubled-level branches.\n')
with (B/'HOW_THE_RUN_WORKED.md').open('a') as f:
    f.write('\n## C7 B689: full partitions and top-dimensional faces\n\nAfter B682, the unresolved21-arrow trivial-corner entry reduced to five and six objects. four_state_reproof built the full-triple argument and sparse-six-vertex partition from the clean statement, executed finite definition controls and sealed the complete proof before target exposure. The subsequent original comparison exposed a different complete mod-two method, which was retained with every inclusion and face projection. Root fully read the sealed proof, entire code and output, complete original proof and metadata, comparison and printable draft before immediate printing. The two original dependency proofs were not read; the needed statements are proved directly in the new small-block lemma. No extra integral theorem or numerical catalogue entry was invented.\n')
