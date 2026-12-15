#!/usr/bin/env python3
"""Integrate four completed star results and the nineteen-arrow obstruction."""
from c9_record_result import B,WHO,read,write,record_result,record_auxiliary
from datetime import datetime,timezone
import re

chapter='chapters/finmon_star_center_and_leaves.tex'
draft=B/'work_notes/c9_stars_draft.tex'
assert not (B/chapter).exists()
t=draft.read_text()
literal=r'\\(?:ref|pageref|eqref|label|cite|citet|path|integratedlabel|resultslibrary)(?:\[[^]]*\])?\{[^}]*\}'
old_literals=re.findall(literal,t)
def category(m):
 q=re.sub(r'(?<!\\mathcal )C(?![A-Za-z]|_2)',lambda _:r'\mathcal C',m.group())
 return q.replace(r'_\mathcal C',r'_{\mathcal C}')
t=re.sub(r'\\\(.*?\\\)|\\\[.*?\\\]|\\begin\{equation\}.*?\\end\{equation\}',category,t,flags=re.S)
assert old_literals==re.findall(literal,t)
assert r'\mathcal \mathcal' not in t
t=t.replace('For \\(e=x_{i_00}\\)', 'For \\(e=x_{i_0,0}\\)')
(B/chapter).write_text(t);draft.unlink()
records='; '.join(['work_notes/c9_stars_root_first.md',
 'work_notes/c9_stars_independent_first.md',
 'work_notes/c9_stars_source_comparison.md'])
credit=('Exact four original assertions and their original routes: '
 'GPT-6 Astra (OpenAI), ChatGPT Pro mode, FINMON,25 November2026. '
 'Complete new structural derivations, center-twelve strengthening '
 'and nineteen-arrow finite-target obstruction: GPT-6 Astra (OpenAI), '
 'ChatGPT Pro mode, SERIES_BOOK_VI_C9, continuation_requirements; '
 'root separately derived B938/B957/B963 and checked the full final proof.')
checks=('Worker complete first derivation of all four results was saved '
 'before target-original or root-proof exposure. Root read all454 lines '
 'of that derivation, all681 lines of the printable proof, the full '
 'source comparison and each full original record. Root checked actual '
 'orbit and vertex quotients, opposite homeomorphisms, the integral '
 'wedge splitting, canonical crossing section, every nineteen-arrow '
 'source/state/Rees budget, and exact printed transfer/persistence '
 'hypotheses. The core quotient kernel is the stated projective right '
 'ideal; its Hurewicz map proves the asserted wedge equivalence. '
 'No new finite computation or inherited-program rerun was used.')
exposure=('Complete first derivation saved and reported2026-12-14T18:45:18.268687+00:00, '
 'SHA256911128ba1ad64b169866d909102419f7c8d802fb844c041fe6f30845537c92ae, '
 'before all four target-original proofs and the root draft. Root '
 'B938/B957/B963 derivations preceded target exposure; root B960 was '
 'partial before reading the worker full proof. Exact message and '
 'dependency exposure is stated in the retained notes. Original '
 'B960 finite-field route is retained; its separate B758 terminal '
 'criterion is not represented as checked by this integration.')
human=dict(human_names='Allen Hatcher; Daniel Quillen; Saunders Mac Lane; Haynes Miller',
 human_sources='Hatcher2002; Quillen1973; MacLaneAct27; SullivanMiller1984; SullivanMiller1985Correction',
 human_loci='Hatcher2002 Proposition0.17 pp.15–16, §3.2 pp.206–210, '
 'Theorem4.32 p.366 and Corollary4.33 p.367; Quillen1973 §1 '
 'Proposition2 p.92 and TheoremA p.93; MacLaneAct27 X §2 '
 'pp.281–282; SullivanMiller1984 TheoremA p.39 with1985 '
 'correction pp.605–609.',
 human_reading='Full human bibliography and actual reading scope in '
 'work_notes/c9_stars_independent_first.md §9. Worker reopened '
 'Hatcher quotient/Hurewicz/Whitehead statements, Miller TheoremA '
 'and the complete correction. No fresh full-book or whole original '
 'Miller proof verification is claimed.')
aux='lem:finmon-finite-target-act-nineteen'
record_auxiliary(label=aux,title='Primitive finite-target classes through nineteen arrows',
 chapter=chapter,after='chapters/finmon_act_cone_minimum22',
 parent_eid='E:FINMON:C:star-projective-center22',credit=credit,
 checks=checks,records=records,
 scope='Complete exclusion through19 ordinary-act arrows under simple '
 'connectivity, rational CP2 homology, an integral degree-two generator '
 'with nonzero primitive free square, and zero restrictions of that '
 'generator along every finite-group map. No finite-CW premise or '
 'finite-field Betti hypothesis.',exposure=exposure,**human)
data=[
 ('B-00938','cor:finmon-small-center-projective-leaves-starlimit',
  'Projective leaves and centers through order twelve','corollary',
  'The identity functor on each category with center order≤11 places '
  'the exact original in the proved order≤12 range. All original '
  'module handedness, bounded homology, arbitrary leaves and states '
  'and opposite scope are retained.',
  'Successive actual leaf quotients and the explicit identity-leaf '
  'identification give the exact cohomology pullbacks to source12.'),
 ('B-00957','cor:finmon-star-contractible-center18',
  'A contractible center through eighteen arrows','corollary',
  'Exact inward/outward star with at least two leaves, at most18 '
  'arrows and contractible central classifying space, including '
  'the stated one-sided zero cases.',
  'Actual contractible-subcomplex quotients produce the wedge; '
  'integral homology and the square identify one CP2 arm of at most16 arrows.'),
 ('B-00960','thm:finmon-star-projective-center22',
  'A projective center through twenty-two arrows','theorem',
  'Exact22-arrow bound, at least two leaves, trivial left central '
  'module projective for outward stars and trivial right for inward stars.',
  'Actual central orbit map and integral class transfer; trivial '
  'minimal group gives a genuine section and equivalence, and '
  'nontrivial group gives the completely proved19-arrow obstruction.'),
 ('B-00963','cor:finmon-star-small-center18',
  'Centers through order four and eighteen arrows','corollary',
  'Exact18-arrow bound, central monoid order≤4, at least two leaves '
  'and both orientations. No projectivity assumption is added.',
  'Both the short projective-center/left-zero deduction and the '
  'distinct direct source12 arm-product proof are retained.')]
for row,label,title,env,scope,reason in data:
 events=[('continuation_requirements','independent re-proof',
  'Complete statement-first proof saved before every target-original '
  'proof and the root draft; exact printed dependencies recorded.'),
  ('root','targeted proof check',checks)]
 if row!='B-00960':events.insert(1,('root','independent re-proof',
  'Separate complete first derivation before target-original reading; '
  'exact related-proof/message exposure disclosed in root first note.'))
 record_result(row_id=row,chapter=chapter,label=label,title=title,
  environment=env,after='chapters/finmon_act_cone_minimum22',
  checks=checks,credit=credit,reason=reason,faithfulness=scope,
  records=records,source_exposure=exposure,scope=scope,events=events,
  literature_keys=['FinArchiveTwenty','Hatcher2002','Quillen1973',
   'MacLaneAct27','SullivanMiller1984','SullivanMiller1985Correction'],
  source_tier_basis='Complete structural proofs, exact printed '
  'dependencies and full root checks. Original good-prime argument '
  'retained with the separate terminal-criterion scope stated.',**human)
now=datetime.now(timezone.utc).isoformat();h,rows=read('CHECK_EVENTS.tsv')
rows.append(dict(statement_id=aux,date=now,who=WHO+'; continuation_requirements',
 type='independent re-proof',original_statement_id='E:FINMON:C:star-projective-center22',
 outcome='Complete nineteen-arrow auxiliary proof saved before target '
 'star-original exposure, including the final4×2 five-state case '
 'and its actual projective-kernel wedge map.'))
write('CHECK_EVENTS.tsv',h,rows)
p=B/'TOME.tex';t=p.read_text();anchor=r'\chapter*{New findings}'
assert t.count(anchor)==1
t=t.replace(anchor,anchor+r'''
\paragraph{Star categories and integral arm obstructions.}
Section~\ref{sec:finmon-star-center-and-leaves}
(p.~\pageref{sec:finmon-star-center-and-leaves}) proves four
original star assertions. Projective leaves allow center order
twelve with unrestricted crossing sizes. Contractible centers
exclude the projective-plane homotopy type through eighteen arrows;
projective central modules exclude it through twenty-two.
The latter proof includes a nineteen-arrow obstruction retaining
the integral primitive square and every finite-group restriction,
and an explicit quotient map whose target is the original space
wedged with two-spheres.
''',1);p.write_text(t)
h,rows=read('GLOSSARY.tsv')
for term,notation,meaning,locus in [
 ('outward star category',r'\(\mathcal C\)',
  'A center and leaves whose only hom-sets between distinct objects run from the center to each leaf; every listed crossing set is nonempty.',
  'sec:finmon-star-center-and-leaves'),
 ('full arm',r'\(D_i\)',
  'The actual full two-object subcategory on the star center and one leaf, retaining both corner monoids and their crossing biset.',
  'eq:finmon-star-literal-union'),
 ('core of an act',r'\(SK\)',
  'The set of states reached by the minimal ideal; in the two-column proof it splits into invariant singleton or two-point column orbits.',
  'eq:finmon-act19-core-homology'),
 ('columnwise core quotient',r'\(q:S\to\bar S\)',
  'The actual equivariant quotient merging the equal column labels of distinct two-point core copies and retaining every noncore state.',
  'eq:finmon-act19-core-wedge'),
 ('coefficient graph',r'\(\Gamma(F)\)',
  'The semisimple-pair orbit graph with state-orbit vertices and balanced crossing edges, obtained from the element category by its displayed functor.',
  'lem:finmon-semisimple-pair-element-graph')]:
 assert not any(r['english']==term for r in rows)
 r={k:'' for k in h};r.update(english=term,notation=notation,meaning=meaning,
  defined_tome=locus,notes='Current C9 usage; no unverified Grothendieck definition locator asserted.')
 rows.append(r)
write('GLOSSARY.tsv',h,rows)
for path in ('NEW_FINDINGS.md','TOME_PLAN.md','records/HOW_THE_RUN_WORKED.md'):
 with (B/path).open('a') as f:f.write('\n### '+now+' — Four star assertions\n\n'
  'B-00938, B-00957, B-00960 and B-00963 are proved and printed, '
  'with the center12 strengthening and the fully proved19-arrow '
  'finite-target auxiliary lemma. Both different B963 arguments '
  'and the original B960 good-prime route are retained with exact '
  'dependency scopes. The independent first proofs remain unchanged.\n')
p=B/'work_notes/c9_stars_source_comparison.md'
with p.open('a') as f:f.write('\n## Direct integration\n\n'
 'Root read the entire454-line first proof,681-line printable draft, '
 'this complete comparison and all four full original records, and '
 'checked the exact printed finite-algebra/transfer scopes. The '
 'printable draft was moved directly to chapters/finmon_star_center_and_leaves.tex '
 'with literal labels/citations preserved and new category notation '
 'in the common style. The original B758 terminal dependency remains '
 'separately identified until its own completed proof is integrated.\n')
print('Four star originals and the19-arrow auxiliary integrated.')
