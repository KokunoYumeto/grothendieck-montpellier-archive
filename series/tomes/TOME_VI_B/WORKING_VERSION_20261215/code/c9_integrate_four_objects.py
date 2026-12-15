#!/usr/bin/env python3
"""Record the completed structural proof of the exact four-object assertion."""
from c9_record_result import B,WHO,record_result
from datetime import datetime,timezone

chapter='chapters/finmon_seventeen_four_objects.tex'
label='thm:finmon-seventeen-four-objects'
records='; '.join([
 'work_notes/c9_four17_complete_statement_first.md',
 'work_notes/c9_four17_ordered_small_corners_first.md',
 'work_notes/c9_four17_strong_components_first.md',
 'work_notes/c9_four17_tree_large_corners_first.md',
 'work_notes/c9_four17_diamond_large_corners_first.md',
 'work_notes/c9_four17_triangle_leaf_large_corners_first.md',
 'work_notes/c9_four17_source_comparison.md',
 'work_notes/c9_four17_source_review/ARCHIVE_REVIEW.md'])
checks=('The complete five-branch structural proof was saved before the '
 'target proof or producer was opened. Root read and checked every full '
 'branch, its exact support and integer budget, actual functors, comma '
 'contractions, full-nerve unions, integral wedge and idempotent rigidity '
 'arguments, projective diagram maps and affine displacements. The '
 'complete original statement, proof and metadata were subsequently read. '
 'The original census coverage and certificate arguments are preserved '
 'and compared with related later code. Its missing literal catalog and '
 'certificate streams were not checked or rerun; historical counts are '
 'source-reported, and the structural proof uses none of them.')
credit=('Exact original assertion and finite-enumeration method: supplied '
 'FINMON unit, GPT-6 Astra (OpenAI), ChatGPT Pro mode, 25 November2026. '
 'Complete structural proof: GPT-6 Astra (OpenAI), ChatGPT Pro mode, '
 'SERIES_BOOK_VI_C9, state_and_next_proofs and four17_strong_components; '
 'root checked all branches. No human-priority or new census claim.')
exposure=('All five full branch derivations and the complete assembly '
 'were saved before target or producer exposure; assembly saved '
 '2026-12-14T18:23:43.669660Z, SHA256 '
 '5596f9c7b3568865a5c26f7e733b8a8d249165fc9898dae8b21ca92cd703605d. '
 'Root read every branch before the original, then read the complete '
 'original and final substantive comparison. Final source comparison '
 'and printable conversion are source-exposed work, with exact scopes '
 'in the retained notes.')
record_result(row_id='B-00900',chapter=chapter,label=label,
 title='Four objects through seventeen arrows',environment='theorem',
 after='chapters/finmon_seventeen_four_large_corner',checks=checks,
 credit=credit,reason='Every support and strong-component configuration '
 'is excluded by complete structural arguments on the actual category. '
 'Corner orders5–7 are explicit; the large-corner result is used only '
 'at its proved threshold8. The historical finite counts are not needed.',
 faithfulness='Exactly four objects and at most17 arrows including every '
 'identity; all finite categories, all corner monoids and all crossing '
 'multiplicities. No extra connectivity, support or finiteness premise.',
 records=records,
 human_names='Daniel Quillen; Allen Hatcher; Saunders Mac Lane; D. Rees',
 human_sources='Quillen1973; Hatcher2002; MacLaneAct27; Rees1940',
 human_loci='Quillen1973 §1 Proposition2 p.92 and TheoremA p.93; '
 'Hatcher2002 §2.2 pp.149–150, §3.2 pp.206–210, Theorem3.19 p.220, '
 'Corollary4.33 pp.367–368; MacLaneAct27 V§8 Proposition8.3 and '
 'Theorem8.4 p.162. Rees is credited at the exact published metadata '
 'scope; the operative categorical coordinates are the proved tome lemma.',
 human_reading='Complete full bibliographic entries and actual reading '
 'scope in work_notes/c9_four17_source_comparison.md. Exact already '
 'printed comparison proofs and the actual new maps were checked; no '
 'fresh full human-paper or whole-book reading is claimed.',
 source_exposure=exposure,
 scope='Unconditional complete exclusion of the CP2 homotopy type for '
 'exactly four objects through17 arrows; full distinct historical '
 'enumeration method retained with explicitly unverified absent streams.',
 events=[('state_and_next_proofs and four17_strong_components',
  'independent re-proof','Complete structural reproof from the statement '
  'and already printed dependencies, saved before target or producer '
  'access. Five branches jointly cover every case; the assembly is not '
  'represented as a second independent invention of those branches.'),
  ('root','targeted proof check',checks),
  ('state_and_next_proofs and four17_strong_components',
   'targeted proof check','Full original and later available producer '
   'comparison, with distinct scopes and counts kept separate; source '
   'inspection only, with no missing-stream replay claim.')],
 literature_keys=['FinArchiveTwenty','Quillen1973','Hatcher2002',
                  'MacLaneAct27','Rees1940'],
 source_tier_basis='Complete original-free structural proof and root '
 'step-by-step checks; complete original comparison at actual scope. '
 'No absent historical finite certificate is used as evidence.')

p=B/'TOME.tex';t=p.read_text();anchor=r'\chapter*{New findings}'
assert t.count(anchor)==1
t=t.replace(anchor,anchor+r'''
\paragraph{Four objects through seventeen arrows.}
Theorem~\ref{thm:finmon-seventeen-four-objects}
(p.~\pageref{thm:finmon-seventeen-four-objects}) excludes the
projective-plane homotopy type by a complete structural proof.
It treats every strong component and every ordered support,
including corners of orders five, six, and seven. The original
enumeration method is retained with the precise scope of its
available programs and missing literal certificates.
''',1);p.write_text(t)
now=datetime.now(timezone.utc).isoformat()
for path in ('NEW_FINDINGS.md','TOME_PLAN.md','records/HOW_THE_RUN_WORKED.md'):
 with (B/path).open('a') as f:f.write('\n### '+now+' — Four-object structural proof\n\n'
  'B-00900 is proved and printed at its exact four-object/17-arrow '
  'scope. All five full branches and the original-source comparison '
  'are retained. The source-reported original census remains described '
  'without claiming verification of its absent literal streams.\n')
p=B/'work_notes/c9_four17_source_comparison.md';t=p.read_text()
t=t.replace('The full current chapter draft is work_notes/c9_seventeen_four_objects_draft.tex.',
 'The complete printable draft was moved directly to chapters/finmon_seventeen_four_objects.tex at integration; checkpoint02 retains its earlier work_notes/c9_seventeen_four_objects_draft.tex path.')
t=t.replace('The exact B900 statement is fully proved by the complete structural argument and is ready for root\'s final reading and integration after the freeze.',
 'The exact B900 statement is fully proved by the complete structural argument. Root read all five full branches and this complete source comparison, then integrated it directly after checkpoint02 closed.')
p.write_text(t)
print('B900 structural theorem printed with the original census scope retained.')
