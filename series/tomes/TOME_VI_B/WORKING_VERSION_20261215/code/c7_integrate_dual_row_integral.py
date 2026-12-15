#!/usr/bin/env python3
"""Print the fully reviewed integral dual-row theorem and exact current records."""
import hashlib
import json
from datetime import datetime, timezone
from c7_record_result import B, record_result

eid = 'E:FINMON:C:dual-row-all-act-cups'
row_id = 'B-00719'
label = 'thm:finmon-dual-row-all-act-cups'
draft = B/'work_notes/c7_b719_dual_row_all_act_cups_draft.tex'
digest = '7b80411ca34915294fc1a5662f4256ce375cf89d08a5c3898661f96abafbeefc'
assert hashlib.sha256(draft.read_bytes()).hexdigest() == digest
raw = next(line for line in (B.parents[1]/'inputs/TOME_VI_B/index/LIBRARY_UNITS.jsonl').read_bytes().splitlines(keepends=True)
           if json.loads(line)['id'] == eid)
unit = json.loads(raw)
assert hashlib.sha256(unit['statement'].encode()).hexdigest() == '0845fbfd291ee50572c4b9fa2f265084d5ca00c4f84d6883f2459773ab958b39'
assert hashlib.sha256(unit['proof'].encode()).hexdigest() == '05bc14e4fc42af039ae725084f53b12354b0eb2992f2a825d3980f4f57aea9b2'
chapter = 'chapters/finmon_dual_row_integral_act_cups.tex'
(B/chapter).write_bytes(draft.read_bytes())
checks = ('Root fully read the separate496-line statement-first proof, the complete385-line printable proof, '
          'all312 lines of the post-seal comparison, every field of original JSONL row406 including its34-line proof, '
          'the full349-line new control program and its full JSON report. Root also completed the full333-line '
          'common-origin prerequisite reading. The actor identity, integral extension coverage, exact splitting '
          'change, full five-face mixed cup primitive and empty-act functors were checked. No independent root '
          'statement-only reproof or fresh root execution of the controls is claimed.')
credit = ('Original exact assertion: credited AI FINMON archive. Separate statement-first full proof, original '
          'comparison, finite controls and printable draft: GPT-6 Astra Pro (OpenAI), /root/four_state_reproof. '
          'Full root proof/code/report/original review and immediate printing: same model, root. '
          'The already proved common-origin integral extension construction is a disclosed prerequisite. '
          'SERIES_BOOK_VI_C7; reasoning effort not exposed; no human expert review or novelty claim.')
reason = ('Every actual row operator is the identity or has integral square zero. Each integral degree-two class '
          'has a representative F(a,b)=c_b lambda(v_a), F(a,s)=ell_s(v_a) from the projective category module. '
          'The explicit integral three-cochain T(a,b,t)=lambda_1(v_a)c_bF_2(b,t) has differential F_1 cup F_2: '
          'the remaining term vanishes by the actual actor identity. Explicit regular-act functors handle the empty act.')
records = ('work_notes/c7_b719_integral_statement_derivation.md; work_notes/c7_b719_presource_scope.json; '
           'work_notes/c7_b719_original_comparison_and_worker_review.md; work_notes/c7_b719_dual_row_all_act_cups_draft.tex; '
           'code/c7_b719_integral_controls.py; work_notes/c7_b719_integral_controls.json; '
           'work_notes/c7_b719_root_complete_review.json')
stamp = record_result(
    row_id=row_id, chapter=chapter, label=label,
    title='Integral products for a dual-number row image', environment='theorem',
    after='chapters/finmon_act_common_origin', checks=checks, credit=credit, reason=reason,
    faithfulness='The full integral statement is retained for every finite right act, including the empty act, with the original three-row two-column rectangular band and rational nonsemisimple dual-number image. No cardinality, finite-type, or common-fixed-row hypothesis is added.',
    records=records, human_names='Saunders Mac Lane; Allen Hatcher', human_sources='MacLaneAct27; Hatcher2002',
    human_loci='Mac Lane III section9 Theorem9.1 pp97–99; Hatcher Section3.2 pp206–207. The printed common-origin theorem supplies the full integral category-module construction.',
    human_reading='Previously recorded primary-source readings apply to categorical extension formalism and cup products; no new full-page primary-source reading is claimed in this integration. The entire333-line printed common-origin prerequisite was read, and every new module, splitting, functor and differential is proved explicitly.',
    source_exposure='Separate worker sealed all496 proof lines at09:53:07.695576UTC before original target proof, metadata or producer exposure, using the disclosed printed common-origin prerequisite. Worker then fully read the original and saved the312-line comparison. Root fully read the new proof before fully reading original row406 at about10:04UTC. Original compression dependencies were not all reread; direct integral coverage replaces that invocation in the complete new proof.',
    scope=unit['statement'], original_statement=unit['statement'],
    events=[('/root/four_state_reproof','independent re-proof','Complete separate statement-first proof sealed before target exposure, including integral class coverage and empty-act functors; exact prerequisite scope retained.'),
            ('root','targeted proof check',checks),
            ('/root/four_state_reproof','computation or formal certificate','Fresh definition-based control executed once at09:50:52.100061UTC:27 row maps,9 literal dual row-image monoids; actual8-element source and2-state act,512 associativity triples,128 action equations,441 cocycle equations,3087 primitive equations, integral cycle evaluation1; omitted final face residual-1. Actual12-element source verifies necessary zero-covector branch. Root read full code/report without rerunning.')],
    source_tier_basis='Complete separate statement-first integral reproof, full root proof/code/report/original review, explicit maps and primitive printed.',
    literature_keys=['FinArchiveTwenty','MacLaneAct27','Hatcher2002'])
receipt = dict(completed_at_utc=datetime.now(timezone.utc).isoformat(), original_id=eid,
               original_record_sha256=hashlib.sha256(raw).hexdigest(),
               original_statement_sha256=hashlib.sha256(unit['statement'].encode()).hexdigest(),
               original_proof_sha256=hashlib.sha256(unit['proof'].encode()).hexdigest(),
               printed_at_utc=stamp, chapter=chapter, chapter_sha256=digest, root_reading_scope=checks,
               comparison='The exact original assertion is proved. No assertion defect found. The original invokes separately developed constant-action compression; this review does not claim complete current reading of all those dependencies. The new direct integral extension proof covers every class and the empty act explicitly.',
               new_execution_by_root=False)
(B/'work_notes/c7_b719_root_complete_review.json').write_text(json.dumps(receipt,indent=2)+'\n')
(B/'records/c7_dual_row_integral_integration.json').write_text(json.dumps(receipt,indent=2)+'\n')
with (B/'DECISIVE_STEPS.md').open('a') as f:
    f.write('\n## C7 B719: integral products for dual-number rows\n\nThe decisive identity is the integral five-face differential of T(a,b,t)=lambda_1(v_a)c_bF_2(b,t). Its extra term vanishes because every actual three-row operator is the identity or has square zero on the integral augmentation lattice. The projective category-module extension construction supplies every integral degree-two class, including torsion; explicit regular-act functors cover the empty act. The new definition-based code c7_b719_integral_controls.py and full report test an actual eight-element source:441 cocycle and3087 primitive equations, a nonzero integral class with evaluation1, and48 nonzero cup-cochain values. Omitting the final face gives residual-1 on the printed four-string. The twelve-element control has no common fixed row and forces the necessary zero-covector branch. The27-map calculation and9 literal image monoids are finite controls, not a census of arbitrary sources or a substitute for the general proof.\n')
with (B/'HOW_THE_RUN_WORKED.md').open('a') as f:
    f.write('\n## C7 integral dual-row continuation\n\nThe common-origin integral cochain calculation exposed an explicit remaining term for arbitrary row actions. The dual-number three-row hypothesis makes that term vanish through an integral identity on each actual actor. four_state_reproof reconstructed and sealed the full theorem from the clean statement and the disclosed common-origin prerequisite, then compared the original and prepared the complete proof. Root read all496 derivation lines, all385 printable lines, all312 comparison lines, the full original record and the entire new code/report before immediate printing. The original rational character argument is accounted for by actual covector maps; the new proof establishes integral coverage directly and preserves the empty-act case. No independent root statement-only reproof or new human priority is claimed.\n')
