#!/usr/bin/env python3
"""Print both checked originals and the arbitrary-ring five-object theorem."""
from c9_record_result import B,WHO,read,write,record_result,record_auxiliary
from datetime import datetime,timezone
import json

chapter='chapters/finmon_five_objects_integral_cups.tex'
assert (B/chapter).is_file()
for path in ('work_notes/c9_five_chain_cups.json','work_notes/c9_five_acyclic21_cups.json'):
 assert json.loads((B/path).read_text())['status']=='PASS'
records='; '.join(['work_notes/c9_five_chain_root_first.tex',
 'work_notes/c9_five_chain_independent.md','work_notes/c9_five_acyclic_root_first.md',
 'work_notes/c9_five_acyclic_independent.md','work_notes/c9_five_object_source_comparison.md',
 'code/c9_five_chain_cups.py','work_notes/c9_five_chain_cups.json',
 'code/c9_five_acyclic21_cups.py','work_notes/c9_five_acyclic21_cups.json',
 'work_notes/c9_five_acyclic20_tables.jsonl','work_notes/c9_five_acyclic21_tables.jsonl'])
credit=('Original two assertions and finite-table methods: supplied FINMON '
 'units, GPT-6 Astra (OpenAI), ChatGPT Pro mode,25 November2026. '
 'The existing C7 small-full-block lemma already has Q/F2 products '
 'through23 arrows. Explicit arbitrary-ring primitives, fully specified '
 'partition maps, a separate direct three-cochain primitive through19, '
 'and independent reconstructed finite enumeration: GPT-6 Astra (OpenAI), '
 'ChatGPT Pro mode, SERIES_BOOK_VI_C9. No human-priority claim is made.')
checks=('Root checked the full worker first proofs, all original statements, '
 'proofs and metadata after saving its first derivations, and every printed '
 'map and count. Explicit singleton-triangle primitives, barycentric weight '
 'homotopies with every face/degeneracy, all triple/complement choices, '
 'relative product naturality, all five faces of the direct degree-three '
 'primitive, and the exact binary/homotopy conclusions were rederived. '
 'Fresh computation covers29041 associative tables,4769794 identity-inclusive '
 'associativity equations and13448 ordered H2 basis products; all primitives '
 'pass. The532 selected orbits reproduce13382 strict typed triples. '
 'Historical programs were unavailable and are not represented as rerun; '
 'the complete independent implementation and literal table streams are retained.')
exposure=('Root B761 proof and worker B761 proof were saved independently '
 'before target or mutual proof exposure. B762 derivations were saved before '
 'its target proof; root had read the worker smaller proof and the printed '
 'Q/F2 small-block lemma, while worker had only been told that lemma scope. '
 'Complete exposure details are in the comparison. The finite computations '
 'and final direct primitive are source-exposed actual new work.')
human=dict(human_names='Allen Hatcher',human_sources='Hatcher2002',
 human_loci='Section3.2 pp.206-207, pp.209-210, Proposition3.10 p.210, '
 'and Theorem3.19 p.220.',
 human_reading='Full bibliographic entry and exact actual reading scope in '
 'work_notes/c9_five_object_source_comparison.md; root reread the entire '
 'relative-product passage pp.209-210 in this integration.')
strong='thm:finmon-five-objects-integral-cups23'
record_auxiliary(label=strong,title='Five objects through twenty-three arrows',
 chapter=chapter,after='chapters/finmon_all_acyclic_twenty_one',
 parent_eid='E:FINMON:C:five-object-acyclic21',credit=credit,checks=checks,
 records=records,scope='Every degree-two product over every commutative '
 'coefficient ring vanishes for a five-object identity-corner category '
 'with acyclic support and at most23 arrows; no count bound for nontotal '
 'support. No H1, rank or connectivity premise.',exposure=exposure,**human)
for row,label,title,env,scope,reason in [
 ('B-00761','lem:finmon-five-chain-nineteen-products',
  'The original nineteen-arrow binary product assertion','lemma',
  'Exact full ordered five-object scope, identity corners, total at most19, '
  'and every binary degree-two product, with no H1 or rank premise.',
  'The explicit primitive proves every product; the complete original '
  'finite-table method is independently reconstructed with all69 labeled '
  'tables and all8 ordered basis products.'),
 ('B-00762','prop:finmon-five-object-acyclic21',
  'The original five-object acyclic assertion','proposition',
  'Exact five-object acyclic-support scope, identity corners, parallel arrows '
  'allowed and total at most21, excluding the CP2 homotopy type.',
  'The same category is mapped by its identity functor to the stronger '
  'arbitrary-ring theorem. Its zero rational square contradicts the actual '
  'CP2 ring. The distinct finite proof is fully printed and freshly checked.')]:
 record_result(row_id=row,chapter=chapter,label=label,title=title,
  environment=env,after='chapters/finmon_all_acyclic_twenty_one',
  checks=checks,credit=credit,reason=reason,faithfulness=scope,
  records=records,source_exposure=exposure,scope=scope,
  events=[('continuation_requirements','independent re-proof',
   'Complete arbitrary-ring partition derivation saved before original proof '
   'exposure; exact maps and disclosed prior related-result scope retained.'),
   ('root','independent re-proof',
    'Complete first derivation saved before this original proof; exact '
    'related-proof exposure is stated in the comparison.'),
   ('root','targeted proof check',checks),
   ('root','computation or formal certificate',
    'Definition-based independent finite enumeration, all normalized '
    'differentials and full-basis product primitives actually ran and passed; '
    'scope and counts in the retained JSON and table streams.')],
  literature_keys=['FinArchiveTwenty','Hatcher2002'],
  source_tier_basis='Complete geometric and cochain proofs with exact '
  'maps, separate first derivations and a complete independently rebuilt '
  'finite proof, preserving the original coefficient scope.',**human)
now=datetime.now(timezone.utc).isoformat();h,rows=read('CHECK_EVENTS.tsv')
rows.append(dict(statement_id=strong,date=now,who=WHO+'; continuation_requirements',
 type='independent re-proof',original_statement_id='E:FINMON:C:five-object-acyclic21',
 outcome='Complete proof over every commutative ring through23 arrows saved '
 'before target and root-proof exposure, with literal cochain primitives '
 'and full-object-partition deformation retractions.'))
write('CHECK_EVENTS.tsv',h,rows)
p=B/'TOME.tex';t=p.read_text();anchor=r'\chapter*{New findings}'
assert t.count(anchor)==1
t=t.replace(anchor,anchor+r'''
\paragraph{Five-object products with arbitrary coefficients.}
Theorem~\ref{thm:finmon-five-objects-integral-cups23}
(p.~\pageref{thm:finmon-five-objects-integral-cups23}) proves
vanishing over every commutative coefficient ring through
twenty-three arrows, retaining the already proved rational and
binary conclusions. Its actual full-object partitions and
cochain primitives accompany both original finite-table proofs.
''',1);p.write_text(t)
for path in ('NEW_FINDINGS.md','TOME_PLAN.md','records/HOW_THE_RUN_WORKED.md'):
 with (B/path).open('a') as f:f.write('\n### '+now+' — Five-object coefficient extension\n\n'
  'B-00761 and B-00762 are proved and printed with their exact original '
  'statements. The new arbitrary-ring theorem extends the existing Q/F2 '
  'five-object result through23 arrows. Full partition and direct cochain '
  'proofs, the reconstructed original finite methods, all29041 literal '
  'tables and the exact13448 product checks are retained.\n')
print('Both five-object originals and arbitrary-ring strengthening printed.')
