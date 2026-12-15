#!/usr/bin/env python3
"""Print the complete new seven-arrow example with both suspension maps."""
import hashlib
import json
from datetime import datetime, timezone
from c7_record_result import B, record_auxiliary

draft = B/'work_notes/c7_order4_two_state_unbounded_draft.tex'
digest = '86d9fb26a468d5b951d4ed73b65db1e11502728d672c89c8df206e8c0743f3d9'
assert hashlib.sha256(draft.read_bytes()).hexdigest() == digest
chapter = 'chapters/finmon_order4_two_state_unbounded.tex'
(B/chapter).write_bytes(draft.read_bytes())
label = 'ex:finmon-order4-two-state-unbounded'
checks = ('Root fully read its own184-line sealed proof, the separate356-line presource proof, the full92-line '
          'comparison, all308 printable lines, all114 lines of its new control and the complete JSON report, '
          'and all65 lines of the separate read-only code review. The all-degree integral resolution, exact '
          'resolution-to-bar chain map, both actual suspension quotients and their intervening quotient, '
          'the relative-cup proof and explicit reduced-diagonal homotopy were verified. The finite modular '
          'ranks through homology degree4 are controls, not the proof of all-degree integral homology.')
credit = ('Literal multiplication and two-state action candidate: GPT-6 Astra Pro (OpenAI), /root/minimum25_reproof. '
          'Complete independently sealed proofs: same model, root and /root/brief_review. Printable synthesis, '
          'explicit bar generators and second suspension quotient: brief_review; full root review and printing. '
          'The maps relating both proof routes are printed. SERIES_BOOK_VI_C7; reasoning effort not exposed; '
          'no human expert review, priority claim, or original-source fault is asserted.')
scope = ('For the literal monoid M={1,a,b,t}, a,b left zero and ta=tb=t²=a, and the two-state right act '
         'with every nonunit constantly0, the ordinary seven-arrow cone has H0=Z,H1=0,Hj=Z for every j≥2. '
         'Every product of positive-degree integral cohomology classes is zero. Both actual suspension '
         'comparisons and their relating quotient are supplied.')
records = ('work_notes/c7_order4_two_state_unbounded_root_proof.md; '
           'work_notes/c7_order4_two_state_unbounded_statement_first.md; '
           'work_notes/c7_order4_two_state_unbounded_comparison.md; '
           'work_notes/c7_order4_two_state_unbounded_draft.tex; '
           'code/c7_order4_two_state_unbounded_check.py; '
           'work_notes/c7_order4_two_state_unbounded_check.json; '
           'work_notes/c7_order4_two_state_unbounded_code_review.md; '
           'work_notes/c7_order4_two_state_unbounded_root_print_review.json')
stamp = record_auxiliary(label=label,title='A seven-arrow cone with unbounded integral homology',
    chapter=chapter,after='chapters/finmon_acyclic_excess_six',
    parent_eid='E:FINMON:C:acyclic-arrow-excess-eight',credit=credit,checks=checks,records=records,scope=scope,
    exposure='The candidate arose during the B682 statement-first proof. Root184-line proof sealed09:50:06.455257UTC; separate worker356-line proof sealed09:56:18.523602UTC before root-proof exposure. Original B682 was closed to both writers. The later comparison preserves both actual suspension maps and explicitly relates them by a quotient. This auxiliary has no original inventory row or Results Library number.',
    human_names='Allen Hatcher; Saunders Mac Lane',human_sources='Hatcher2002; MacLaneAct27',
    human_loci='Hatcher Propositions0.16 and0.17 pp15–16, Section3.2 pp206–210; normalized projective bar resolution as explicitly proved here.',
    human_reading='Root previously fully read the supplied primary Hatcher text of Propositions0.16 and0.17 and their proofs, and the recorded cup-product loci. The actual contractible subcomplexes, quotient coordinates, chain maps and diagonal homotopy are fully proved in the printed text; no new whole-book reading is claimed.')
receipt=dict(completed_at_utc=datetime.now(timezone.utc).isoformat(),printed_at_utc=stamp,
             chapter=chapter,chapter_sha256=digest,label=label,scope=scope,checks=checks,
             source_fault=False,original_inventory_row_assigned=False,library_number_assigned=False,
             controls_executed_at_utc='2026-12-14T09:51:21.580351+00:00',
             control_program_sha256='4fc48cb3012db031944d52c0d870b1f11d7567f31260c6e24daefbf635d50733',
             control_report_sha256='d1054d316225b2e1b8dd7df1f6d9ed1d1878c57df2884a5db611e90d848b8bf4',
             later_review_reran_controls=False)
(B/'work_notes/c7_order4_two_state_unbounded_root_print_review.json').write_text(json.dumps(receipt,indent=2)+'\n')
(B/'records/c7_order4_two_state_unbounded_integration.json').write_text(json.dumps(receipt,indent=2)+'\n')
with (B/'DECISIVE_STEPS.md').open('a') as f:
    f.write('\n## C7 new seven-arrow example\n\nThe decisive all-degree calculation is the exact integral resolution by the two idempotent summands Ra and R(1-a), with first differential right multiplication by b-a and every later differential right multiplication by t-a. Tensoring with the state augmentation sends every differential to zero and the degree-zero module to zero. An explicit resolution-to-bar map gives literal integral generators. The two actual suspension quotient maps and the quotient relating them prove that all positive-degree integral products vanish; both complete geometric arguments are retained. The root definition-based114-line code checks64 associativity triples,32 action equations, exact resolution matrices and normalized nerve boundaries through degree5. The known circle gives the positive control; replacing the repeated map by the identity produces the recorded nonzero composite. The F101 ranks are bounded consistency checks only.\n')
with (B/'HOW_THE_RUN_WORKED.md').open('a') as f:
    f.write('\n## C7 seven-arrow auxiliary discovery\n\nWhile reconstructing B682, the team examined whether a stronger small-corner intersection vanishing statement could help. minimum25_reproof supplied the literal four-element monoid and two-state action. Root and brief_review independently sealed complete integral proofs before comparing routes. The example has a copy of Z in every homology degree at least2, so the proposed universal H3 shortcut cannot be used. No original-source fault is inferred. The printed example retains the exact infinite resolution, explicit bar generators, root source-collapse suspension map, worker fixed-state cone-collapse map, their actual intervening quotient and both cup arguments. It is an auxiliary proved result without an invented original row or Library number.\n')
