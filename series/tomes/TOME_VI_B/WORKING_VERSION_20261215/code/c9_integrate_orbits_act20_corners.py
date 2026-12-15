#!/usr/bin/env python3
"""Print the completed orbit family, twenty-arrow criterion and corner consequences."""
from c9_record_result import B,WHO,read,write,record_result,record_auxiliary
from datetime import datetime,timezone
import re

human=dict(human_names='Saunders Mac Lane; Allen Hatcher; Daniel Quillen; Haynes Miller',
 human_sources='MacLaneAct27; Hatcher2002; Quillen1973; SullivanMiller1984; SullivanMiller1985Correction',
 human_loci='MacLaneAct27 X §2 pp.281–283; Hatcher2002 Proposition0.17 pp.15–16, §§3.1–3.2 pp.190–210, Theorem4.32 p.366, Corollary4.33 pp.367–368 and §4.G pp.457–459; Quillen1973 TheoremA p.93; SullivanMiller1984 TheoremA p.39 and1985correction pp.605–609.',
 human_reading='Complete human bibliography and exact held-source reading scopes are recorded in the family comparison notes. The actual bar, kernel, wedge, compression, quotient and finite-target maps are rederived in full. No fresh full-book reading or external human review is claimed.')
keys=['FinArchiveTwenty','MacLaneAct27','Hatcher2002','Quillen1973','SullivanMiller1984','SullivanMiller1985Correction']
credit='Original FINMON assertions: GPT-6 Astra (OpenAI), ChatGPT Pro mode,25 November2026. Complete new derivations, explicit maps and strengthened consequences: GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C9; root and the named independent investigators in the check events.'

def move(draft,chapter,aliases):
 p=B/draft;q=B/chapter;assert p.is_file() and not q.exists()
 t=p.read_text()
 for label,alias in aliases:
  needle=r'\label{'+label+'}';assert t.count(needle)==1
  t=t.replace(needle,needle+'\n'+r'\label{'+alias+'}',1)
 for skip in ('smallskip','medskip'):
  t=t.replace('\\par\\'+skip+'\\noindent\\textbf','\\par\\'+skip+'\\Needspace{4\\baselineskip}\\noindent\\textbf')
 q.write_text(t);p.unlink()
 return t

orbit='chapters/finmon_column_orbit_kernel_wedge_finite_target.tex'
data=[
 ('B-00797','lem:finmon-full-column-orbit-kernel','C:full-column-orbit-kernel','The projective kernel for full column orbits','lemma','Arbitrary monoid M with rectangular minimal band and finite nonempty act with full column core orbits; exact projective module kernel and actual integral homology isomorphisms in degrees≥3.'),
 ('B-01027','lem:finmon-two-column-projective-orbit-kernel','C:two-column-projective-orbit-kernel','The two-column kernel and its low-degree sequence','lemma','Arbitrary monoid with two-column rectangular minimal band, finite nonempty act with no band-fixed state; exact projective kernel, all higher integral isomorphisms and the specified H2/H1 exact sequence with crossing-edge difference map.'),
 ('B-01026','cor:finmon-two-column-orbit-wedge','C:two-column-orbit-wedge','Sphere summands and the constant-action compression','corollary','Finite-monoid original, simply connected source, literal columnwise quotient; actual equivalence k:X∨∨S²→Y with k|X=BQ exactly, and the precisely specified finite compression. Sphere splitting is proved more generally for arbitrary M.'),
 ('B-00755','lem:finmon-finite-target-orbit-wedge','C:finite-target-orbit-wedge','Finite targets after a two-column orbit quotient','lemma','Arbitrary-monoid original and finite nonempty act; actual finite-target H² isomorphism and zero restrictions of all integral degree-two classes along every finite-group map. The arbitrary-M scope extension from the initially finite-M first headings is recorded honestly.')]
move('work_notes/c9_column_orbit_kernel_wedge_finite_target_draft.tex',orbit,[(x[1],x[2]) for x in data])
records='; '.join('work_notes/'+x for x in ['c9_two_column_orbit_wedge_root_first.md','c9_two_column_core_finite_target_first.md','c9_two_column_orbit_additional_first.md','c9_two_column_kernel_compression_additional_first.md','c9_full_column_kernel_root_first.md','c9_full_column_kernel_additional_first.md','c9_column_orbit_kernel_wedge_comparison.md'])
checks='Root read all505+352+128lines of the separate first notes, both complete root extensions, all four full original records, the724-line mathematical draft and final Θ line-break change, and all297comparisonlines. Both complete sphere methods are verified: projective integral nerve kernel with Hurewicz/Whitehead, and actual core pushout with explicit inverse mapping-cone maps. The final HEP fixes the quotient restriction exactly. All compression products/functors and finite-target degree-two maps are checked. No new finite computation.'
exposure='Each complete first derivation or exact-scope extension preceded the corresponding original proof; the six first-save times/hashes and precise mutual exposure are in the full comparison. The first B755 headings assumed finiteM; the general kernel extensions preceded originals, and the later full proof verifies the literal arbitrary-M original. No new original fault is claimed.'
for row,label,alias,title,env,scope in data:
 record_result(row_id=row,chapter=orbit,label=label,title=title,environment=env,after='chapters/finmon_constant_minimal_act_compression',checks=checks,credit=credit,reason='Complete exact-map proof at the full original scope; both genuinely different wedge methods retained.',faithfulness=scope,records=records,source_exposure=exposure,scope=scope,events=[('root','independent re-proof','Complete corresponding first derivation before target-original reading, with earlier related-method exposure declared.'),('state_and_next_proofs/four17_strong_components','independent re-proof','Complete separate first derivation before the corresponding original and root derivation; all maps and scopes retained.'),('root','targeted proof check',checks)],literature_keys=keys,**human)
with (B/'work_notes/c9_column_orbit_kernel_wedge_comparison.md').open('a') as f:f.write('\n## Direct integration\n\nAll four complete originals are now printed in '+orbit+'. Root fully read this297-line comparison and the final changed Θ display after the724-line mathematical draft. Four literal original alias labels were added; chains, cones and all other noncategory C symbols remain unchanged. Both complete proof methods and every original scope are retained.\n')

act='chapters/finmon_finite_target_small_act_twenty.tex'
move('work_notes/c9_finite_target_small_act20_draft.tex',act,[('prop:finmon-finite-target-small-act-twenty','C:finite-target-small-act-twenty')])
# The separately assembled original-method subsection is now printed verbatim;
# its temporary duplicate is removed. Both independent first proofs remain.
p=B/'work_notes/c9_finite_target_small_act20_original_method.tex';assert p.read_text().strip() in (B/act).read_text();p.unlink()
records='; '.join('work_notes/'+x for x in ['c9_finite_target_small_act20_first.tex','c9_act20_second_first.md','c9_finite_target_small_act20_comparison.md','c9_b758_original_finite_route_evidence.md','c9_b758_original_archive_scan.json','c7_b676_four_rows_two_columns_complete_scope.json','c7_b676_residual_consumer_report.json'])
checks='Two complete independent first proofs,779 and404lines, were saved before the target original and each other. Root read both in full, all1173lines of the final printable proof, all152comparisonlines, the complete original B758 record, all223lines of the C7 producer and the complete relevant domain/cup proof, scope and independent consumer report. Every budget, map, group parity and all five coboundary faces were checked. The explicit integral W=(F cup F−δTtilde)/2 gives v²=2[W] including fourth-cohomology torsion. Existing92neededC7pair-imagecases≤6outsideactors are reused; no old computation was rerun.'
exposure='First proofs saved2026-12-14T19:04:00.218831UTC and19:02:18.955846UTC before either target-original reading or mutual proof exposure. Both workers later read all original finite-route dependencies. Historical17/6534sourceclasses,173rowresolutions and110418acts remain attributed numerical reports; matching producer/certificate filenames were not found in the supplied archive inventories. Complete actual finite-input and exposure scopes are in the comparison.'
act_human={**human,'human_names':human['human_names']+'; David Rees','human_sources':human['human_sources']+'; Rees1940','human_loci':human['human_loci']+' Rees1940 pp.387–400; MacLaneAct27 IV §7 pp.121–122 and V §8 p.162.'}
strong='thm:finmon-finite-target-small-act-twenty-strong'
record_auxiliary(label=strong,title='Integral obstruction through twenty arrows',chapter=act,after=orbit.removesuffix('.tex'),parent_eid='E:FINMON:C:finite-target-small-act-twenty',credit=credit,checks=checks,records=records,scope='Complete three-condition strengthening through20ordinary-act arrows: simple connectivity and rational CP2 homology, integral degree-two generator with nonzero primitive free square, and zero finite-group restrictions. No finite-CW or finite-field Betti premise.',exposure=exposure,**act_human)
record_result(row_id='B-00758',chapter=act,label='prop:finmon-finite-target-small-act-twenty',title='Four simultaneous obstructions for small act cones',environment='corollary',after=orbit.removesuffix('.tex'),checks=checks,credit=credit,reason='The complete stronger three-condition theorem proves the literal original four-condition statement through the identity functor, including its specified F65521 and absence of a finite-CW assumption.',faithfulness='Exact original four incompatible conditions and20-arrow count retained, with the stronger theorem separately numbered. Same category, every object/arrow and original integral class fixed by the identity comparison.',records=records,source_exposure=exposure,scope='The literal B758 original is proved; its distinct original finite-field method is printed at the source-reported numerical scope, alongside the complete checked-input strengthening.',events=[('state_and_next_proofs','independent re-proof','Complete direct all-budget first proof saved before original or other first exposure.'),('continuation_requirements','independent re-proof','Complete independent19-arrow-plus-boundary derivation saved before original or other first exposure.'),('root','targeted proof check',checks),('root','used and rechecked in this run','The inherited C7 universal binary cup certificates cover all92neededimages. The existing consumer verified343certificates and663399scalaridentities; only the≤6outsideactor scope is used here, and no rerun is claimed.')],literature_keys=keys+['Rees1940'],**act_human)
with (B/'work_notes/c9_finite_target_small_act20_comparison.md').open('a') as f:f.write('\n## Direct integration\n\nRoot fully read all1173finalprooflines and all152comparisonlines. The complete draft is now printed in '+act+', after the orbit family. The original C: alias was added. The duplicate assembled original-method subsection was removed because its full text is now in the chapter; both independent first proofs and the original-route evidence note remain unchanged.\n')

corner='chapters/finmon_orbit_nullity_projective_corner.tex'
cornerdata=[('B-00843','lem:finmon-orbit-quotient-local-nullity','C:orbit-quotient-local-nullity','Nullity survives the orbit quotient','lemma','Exact finite two-column source, no band-fixed state, simply connected X and nullity for every integralH²class along everyfiniteBGmap; the literal quotientY and namedcompressionBP inherit that full nullity.'),('B-00848','cor:finmon-projective-opposite-corner-twenty-one','C:projective-opposite-corner-twenty-one','Projective opposite corners at twenty-one and twenty-two arrows','corollary','Both original bounds retained: total≤21withsinkorder≥2, andtotal≤22withsinkorder≥3; exact right-module hypothesis and left-module opposite. Both three-condition and original good-prime four-condition deductions are complete.')]
move('work_notes/c9_orbit_nullity_projective_corner_draft.tex',corner,[(x[1],x[2]) for x in cornerdata])
records='; '.join('work_notes/'+x for x in ['c9_orbit_nullity_projective_corner_root_first.md','c9_orbit_quotient_local_nullity_first.md','c9_projective_opposite_corner_bounds_first.md','c9_orbit_nullity_projective_corner_comparison.md'])
checks='Root and worker independently saved complete first derivations before target originals or mutual proof exposure. Root read all206+390workerfirstlines, the full two originalJSONrecords, the415-line mathematical draft, all311comparisonlines and final423-line style fragments. Actual wedge retractions, exactcompression, orbit/retract/stabilizer maps, integral generator/free-square, finiteBG restrictions, both budgets, p65521 and explicit opposite-module/homeomorphism maps are checked. No new finite computation.'
exposure='Root first saved19:16:28.711599UTC; worker B84319:15:27.513724UTC and B84819:18:00.219726UTC. Exact hashes and exposure ordering are in the comparison. Target originals were fully read only afterward. Their same wedge method and original good-prime route are retained; no original fault was found.'
for row,label,alias,title,env,scope in cornerdata:
 record_result(row_id=row,chapter=corner,label=label,title=title,environment=env,after=act.removesuffix('.tex'),checks=checks,credit=credit,reason='Complete actual-map proof at the full original scope; the old four-condition corner deduction and new stronger deduction are both retained.',faithfulness=scope,records=records,source_exposure=exposure,scope=scope,events=[('root','independent re-proof','Complete joint first derivation saved before either target original and before receipt of worker route.'),('state_and_next_proofs/four17_strong_components','independent re-proof','Complete separate target first proofs saved before originals and root first note.'),('root','targeted proof check',checks)],literature_keys=keys,**human)
with (B/'work_notes/c9_orbit_nullity_projective_corner_comparison.md').open('a') as f:f.write('\n## Direct integration\n\nRoot read this entire311-line comparison and the finalcategory/headingfragments, after all415mathematicaldraftlines. Both complete originals are now printed in '+corner+'. The two literal source alias labels were added. Both complete B848 deductions and the exact all-class B843 scope remain intact.\n')

# The original B960 route now has its fully proved terminal reference.
p=B/'chapters/finmon_star_center_and_leaves.tex';t=p.read_text()
old='''The structural proof above proves the required star conclusion
using the explicit nineteen-arrow lemma and the trivial-group
section. The source criterion's original proof and computation
producer are not represented as newly checked here.'''
new=r'''Corollary~\ref{prop:finmon-finite-target-small-act-twenty}
now proves this exact terminal criterion, so the displayed
good-prime argument is a second complete deduction of the star
conclusion.  Its complete source comparison is in
Section~\ref{sec:finmon-finite-target-small-act-twenty}.
The original source-table census remains recorded there at its
historical verification scope; the new proof uses the retained
C7 binary cup certificates.  The structural proof above also
gives its separate nineteen-arrow and trivial-group deduction.'''
assert t.count(old)==1;t=t.replace(old,new);p.write_text(t)
now=datetime.now(timezone.utc).isoformat();h,rows=read('CHECK_EVENTS.tsv')
rows.append(dict(statement_id='thm:finmon-star-projective-center22',date=now,who=WHO+'; root',type='used and rechecked in this run',original_statement_id='E:FINMON:C:star-projective-center22',outcome='The full good-prime comparison already printed now closes through the fully proved B758 corollary. The actual central quotient and field/integral classes are unchanged; its historical source-table census is not newly verified.'))
write('CHECK_EVENTS.tsv',h,rows)
p=B/'TOME.tex';t=p.read_text();anchor=r'\chapter*{New findings}';assert t.count(anchor)==1
t=t.replace(anchor,anchor+r'''
\paragraph{Actual orbit splittings and integral twenty-arrow obstructions.}
Section~\ref{sec:finmon-column-orbit-kernel-wedge}
(p.~\pageref{sec:finmon-column-orbit-kernel-wedge}) proves the
integral projective kernel and the exact quotient-preserving
sphere splitting by both homology and direct CW constructions.
Section~\ref{sec:finmon-finite-target-small-act-twenty}
proves that rational projective-plane homology, a primitive
integral square and finite-group restriction nullity already
exclude an ordinary act cone through twenty arrows.
The original four-condition statement and its historical
finite-field method remain fully stated at their exact scopes.
Section~\ref{sec:finmon-orbit-nullity-projective-corner}
transports all integral second-class restrictions through the
actual orbit quotient and proves both projective-corner bounds.
''',1);p.write_text(t)
for path in ('NEW_FINDINGS.md','TOME_PLAN.md','records/HOW_THE_RUN_WORKED.md'):
 with (B/path).open('a') as f:f.write('\n### '+now+' — Orbit splittings, twenty-arrow obstruction and corner consequences\n\nSeven original entries B755/B797/B1026/B1027/B758/B843/B848 are checked and printed. The three-condition20-arrow strengthening is separately numbered. Both complete sphere-splitting methods, every exact original scope and the historical finite-field method/evidence boundary are retained. B960 now also has its completed original good-prime terminal deduction. No existing computation was rerun.\n')
print('Seven original entries and one strengthened auxiliary integrated; all independent first notes retained.')
