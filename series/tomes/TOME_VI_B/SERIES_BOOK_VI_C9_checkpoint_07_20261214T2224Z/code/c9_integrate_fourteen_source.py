#!/usr/bin/env python3
"""Print the complete source-bounded theorem and its exact original consequence."""
from c9_record_result import B,WHO,read,write,record_result,record_auxiliary
from datetime import datetime,timezone

chapter='chapters/finmon_strong_pair_fourteen_source.tex'
assert not (B/chapter).exists()
(B/chapter).write_text((B/'work_notes/c9_strong_pair_fourteen_source_draft.tex').read_text())
eid='E:FINMON:C:strong-pair-fourteen-source-cone'
records='; '.join(['work_notes/c9_b967_independent_reproof.md',
 'work_notes/c9_b967_root_statement_first.tex',
 'work_notes/c9_b967_source_comparison.md',
 'work_notes/c9_strong_pair_fourteen_source_draft.tex'])
credit=('Original bounded assertion and Rees/deletion method: supplied FINMON '
 'unit, GPT-6 Astra (OpenAI), ChatGPT Pro mode, 25 November2026. '
 'The strengthening with no total-collage bound, explicit comma contraction '
 'in both identity cases, normalized product cochains, and full comparison '
 'are by GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C9. '
 'Separate root and continuation worker proofs were saved before target '
 'proof exposure; root had heard the worker route summary. No human-priority '
 'or human expert review claim is made.')
checks=('Root read all264 lines of the printable draft, the complete source '
 'comparison, and then the original statement, full proof and metadata in '
 'LIBRARY_UNITS.jsonl line433. Checked both act values nonempty; extension '
 'of normalized primitives and every Alexander--Whitney crossing position; '
 'minimal ideal count and the two local row/column alternatives; the finite '
 'group averaging section; identity-in-band constraints; retained-corner '
 'orders8 and7; all incoming comma objects and morphisms, vug=g and '
 '(ugprime)h=ug; the literal restricted collage and cohomology pullback; '
 'opposite-nerve involution; orthogonal-idempotent Tor calculation; and '
 'both exact routes to the original bounded conclusion. No new computation '
 'was needed or represented as performed.')
exposure=('Two complete statement-first derivations were saved before opening '
 'the original proof and producer record. The root had the worker route '
 'summary but had not read its complete derivation. Afterward the worker '
 'and root read the complete original and compared all branches. Matching '
 'Rees/deletion arguments are printed once in full; the separate supported '
 'Tor calculation and identity application of the bounded endpoint theorem '
 'are retained with explicit scope.')
human=dict(human_names='Allen Hatcher; Daniel Quillen; Saunders Mac Lane',
 human_sources='Hatcher2002; Quillen1973; MacLaneAct27',
 human_loci='Hatcher, section3.2 pp.206-207 and Theorem3.19 p.220; '
 'Quillen, section1 Proposition2 and TheoremA pp.92-93; '
 'Mac Lane, Homology, III Theorem6.1 and Corollary6.3 pp.87-88, '
 'through the printed projective/Tor prerequisite.',
 human_reading='Actual primary passages and full bibliography are identified '
 'in work_notes/c9_b967_source_comparison.md and '
 'work_notes/c9_bibliography_review.md; no renewed reading of every '
 'historical source is claimed.')
strong='thm:finmon-strong-pair-fourteen-source-cups'
record_auxiliary(label=strong,title='Fourteen source arrows',chapter=chapter,
 after='chapters/finmon_many_object_existing_bounds',parent_eid=eid,
 credit=credit,checks=checks,records=records,
 scope='Every rational degree-two product vanishes for an ordinary act '
 'cone over a strongly connected two-object source with at most14 arrows, '
 'including identities. The finite nonempty act has no size bound. '
 'The identity-source left-act dual is proved by an explicit homeomorphism.',
 exposure=exposure,**human)
record_result(row_id='B-00967',chapter=chapter,
 label='cor:finmon-strong-pair-fourteen-source-cone',
 title='The bounded source-pair assertion',environment='corollary',
 after='chapters/finmon_many_object_existing_bounds',checks=checks,credit=credit,
 reason='The stronger cup theorem kills the pullback of the projective-plane '
 'generator square. The same original category, identified by the identity '
 'functor on all objects and arrows, also satisfies the already proved '
 'twenty-one-arrow trivial-endpoint theorem.',
 faithfulness='All four nonempty source hom-sets, both identity-inclusive '
 'arrow bounds14 and21, the actual right-act collage and its left-act dual '
 'are retained in the original corollary. The total-bound-free strengthening '
 'has its own theorem label. The source alias is retained in TeX.',
 records=records,source_exposure=exposure,
 scope='Exact original B-00967 plus the separately numbered stronger theorem.',
 events=[('continuation_requirements','independent re-proof',
  'Complete proof for arbitrary finite act size saved before target proof '
  'exposure; Rees count, both identity cases, comma contraction and '
  'separated-support Tor branch checked.'),
 ('root','independent re-proof',
  'Complete first derivation saved before target proof and before reading '
  'the worker complete note; prior route summary exposure explicitly retained.'),
 ('root','targeted proof check',checks)],
 literature_keys=['FinArchiveTwenty','Hatcher2002','Quillen1973','MacLaneAct27'],
 source_tier_basis='Full strengthened proof, two declared statement-first '
 'derivations, and complete comparison with every original branch.',**human)
now=datetime.now(timezone.utc).isoformat()
h,rows=read('CHECK_EVENTS.tsv')
rows.append(dict(statement_id=strong,date=now,who=WHO+'; continuation_requirements',
 type='independent re-proof',original_statement_id=eid,
 outcome='The complete arbitrary-act strengthening was saved before original '
 'proof exposure; explicit count, identity alternatives, comma contraction '
 'and supported Tor calculation are retained in the independent proof.'))
write('CHECK_EVENTS.tsv',h,rows)
p=B/'TOME.tex';t=p.read_text();anchor=r'\chapter*{New findings}'
assert t.count(anchor)==1
t=t.replace(anchor,anchor+r'''
\paragraph{Fourteen source arrows, with arbitrarily many states.}
Theorem~\ref{thm:finmon-strong-pair-fourteen-source-cups}
(p.~\pageref{thm:finmon-strong-pair-fourteen-source-cups})
annihilates every rational degree-two product in the act cone of a
strong two-object source with at most fourteen arrows. Its explicit
comma contraction retains a corner of at most eight elements, so
the number of crossing states requires no bound. The original
twenty-one-arrow conclusion is retained separately.
''',1);p.write_text(t)
with (B/'work_notes/c9_b967_source_comparison.md').open('a') as f:
 f.write('\n## Root completed comparison and printing\n\n'+now+' — '+checks+'\n')
for path in ('NEW_FINDINGS.md','TOME_PLAN.md','records/HOW_THE_RUN_WORKED.md'):
 with (B/path).open('a') as f:
  f.write('\n### '+now+' — Fourteen source arrows\n\n'
   'B-00967 is proved and printed with its exact original scope, beside '
   'the stronger arbitrary-act-size cup theorem. The actual inclusion '
   'deletes the one-row object by its explicit contractible comma '
   'categories and retains an at-most-eight-element corner. Both first '
   'proofs, complete comparison and declared exposures are retained.\n')
print('B967 and its stronger theorem integrated; next scheduled paired build.')
