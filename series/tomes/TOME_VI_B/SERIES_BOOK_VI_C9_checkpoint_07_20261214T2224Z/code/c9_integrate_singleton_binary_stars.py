#!/usr/bin/env python3
"""Print the complete, independently checked B962/B959 proofs directly."""
from c9_record_result import B,record_result,record_auxiliary

draft=B/'work_notes/c9_singleton_binary_star_draft.tex'
chapter='chapters/finmon_singleton_binary_star.tex'
target=B/chapter
assert draft.is_file() and not target.exists()
comparison=B/'work_notes/c9_singleton_binary_star_comparison.md'
assert comparison.is_file()
t=draft.read_text()
assert 'eC(' not in t
for lab,alias in [('thm:finmon-star-singleton-sphere-two-states','C:star-singleton-sphere-two-states'),('prop:finmon-star-eight-one-five-singleton-two','C:star-eight-one-five-singleton-two')]:
 needle=r'\label{'+lab+'}';assert t.count(needle)==1;t=t.replace(needle,needle+'\n'+r'\label{'+alias+'}',1)
target.write_text(t);draft.unlink()
part=B/'work_notes/c9_singleton_binary_star_original_bar.tex'
assert part.read_text().strip() in t
part.unlink()
records='; '.join('work_notes/'+n for n in ['c9_singleton_sphere_star_root_first.md','c9_singleton_binary_star_first.tex','c9_singleton_binary_star_comparison.md'])
credit='Original FINMON assertions: GPT-6 Astra (OpenAI), ChatGPT Pro mode,25November2026. Complete new derivations and the arbitrary-center,at-most-five oppositecorner strengthening: GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C9; root andstate_and_next_proofs.'
checks='Root read its complete249-line first, the complete386-line independent workerfirst, both full originalJSONrecords, all623lines of the final printable draft and the complete finalcomparison; the finalcategorynotationcorrections were inspected. Allfive two-stateP5actions, actualprojectivecover, representableidempotentsummand, oppositehomeomorphism, retractionfunctor/naturaltransformation, literalstarcone, mixedbarcoordinates, sections/nullhomotopies, cofiberinverse, Rees≤5identification and both B959deductions are checked. Three genuinely different complete proof routes are printed. Nofiniteenumeration or existingcalculation rerun.'
human=dict(human_names='Saunders Mac Lane; Daniel Quillen; Allen Hatcher; Graeme Segal; David Rees',human_sources='MacLaneAct27; Quillen1973; Hatcher2002; SegalMC; Rees1940',human_loci='MacLaneAct27 III Theorem6.1/Corollary6.3 pp.87–88 andV§8 p.162; Quillen1973 §1 Proposition2 p.92 andTheoremA p.93; Hatcher2002 §3.2 pp.206–210,Theorem3.19 p.220,§4.G pp.457–459; SegalMC Proposition2.1 p.106 as cited in the rootfirst; Rees1940 pp.387–400.',human_reading='Complete human bibliography and exact held-source scopes are in the comparison and chapter. The actual functors, bars, cofibers, projective summands and Rees identification are fully rederived. No fresh full-book reading or external human review is claimed.')
exposure='Root first saved19:21:44.290861UTC,249lines12268bytes SHA6a20dd537efdf4cc85c60dca153bd705092e36211c5d74dd7f444b5f1b8f9705; independentworkerfirst19:21:59.898462UTC,386lines14274bytes SHA3171568ae9f52de22724cf173be972942d3b86121754a41d9b3c62832009ae77. Bothcompletefirsts preceded mutualproof andtargetoriginal exposure. Both originals were then fullyread; nofaultfound. Originalmixedbar method retainedinfull, historical smallmonoidcensus replaced by the proved exactReesidentification withoutclaimingcensusrerun.'
record_result(row_id='B-00962',chapter=chapter,label='thm:finmon-star-singleton-sphere-two-states',title='A singleton arm and a two-state sphere arm',environment='theorem',after='chapters/finmon_star_center_and_leaves',checks=checks,credit=credit,reason='The exact original arbitrary-finite-center statement is proved with three complete methods and actual comparisons.',faithfulness='Identicalthreeobjects, cornersM/1/P5, singletonarmu,two-statecommutingbisetS, emptyremaininghomsets and allrationalH²productszero. No central-size or boundedhomology premise added.',records=records,source_exposure=exposure,scope='Complete B962 original; three full proof routes and the five literal two-state left actions.',events=[('root','independent re-proof','Complete independent249-line first saved beforeworkerroute and originalproof.'),('state_and_next_proofs','independent re-proof','Complete386-line statement-first proof saved before rootfirst or originalproof exposure.'),('root','targeted proof check',checks)],literature_keys=['FinArchiveTwenty','MacLaneAct27','Quillen1973','Hatcher2002','Rees1940'],**human)
record_auxiliary(label='thm:finmon-star-singleton-small-five-two-states',title='The opposite corner may be any monoid of order at most five',chapter=chapter,after='chapters/finmon_star_center_and_leaves',parent_eid='E:FINMON:C:star-singleton-sphere-two-states',credit=credit,checks=checks,records=records,scope='ArbitraryfinitecenterM,singletontrivialleaf,two-statebisettoanyfinitecornerNoforder≤5; all rationaldegree-two products vanish, alsofortheopposite. ExactReescoordinatesgiveN≅P5 wheneverH²BNisnonzero.',exposure=exposure,**human)
record_result(row_id='B-00959',chapter=chapter,label='prop:finmon-star-eight-one-five-singleton-two',title='The eight-one-five singleton/two profile',environment='corollary',after='chapters/finmon_star_center_and_leaves',checks=checks,credit=credit,reason='The literal eight-one-five profile follows by the identity functor from the stronger proved corner theorem and independently from the seventeen-arrow star bound.',faithfulness='Exactcornercounts8,1,5; crosscounts1,2; allremainingoffdiagonalhomsetsempty; bothorientationsretained. Its category is unchanged by either application.',records=records,source_exposure=exposure,scope='Complete B959 original and its actual opposite; both distinct deductions printed.',events=[('root','independent re-proof','The completejointfirst provedtheexactprofilewitharbitrarycenterstrengtheningbeforeoriginalreading.'),('state_and_next_proofs','independent re-proof','Complete separatefirstincludes both the structuralRees and independent17-arrow deductive paths.'),('root','targeted proof check',checks)],literature_keys=['FinArchiveTwenty','MacLaneAct27','Quillen1973','Hatcher2002','Rees1940'],**human)
with comparison.open('a') as f:f.write('\n## Direct integration\n\nRoot read every line of the final comparison and all623mathematicaldraftlines, then checked the eC/ambientcategorynotationchanges. Allthree complete proof methods are now printed in '+chapter+'. Both original C: aliases remain literal. The separately assembled original mixed-bar subsection was removed only as an exact duplicate of its full printed text; both completefirstproofs remainunchanged.\n')
p=B/'TOME.tex';t=p.read_text();anchor=r'\chapter*{New findings}';assert t.count(anchor)==1
t=t.replace(anchor,anchor+r'''
\paragraph{Singleton arms and exact graph quotients.}
Section~\ref{sec:finmon-singleton-binary-star}
gives three complete proofs for the singleton and two-state
sphere-arm star, and extends the product vanishing to every
opposite corner of order at most five.
Section~\ref{sec:finmon-right-zero-constant-star-removal}
identifies the actual graph, bar and cofiber chain maps for
removing constant outside stars, retaining both complete
coinvariant arguments.
''',1);p.write_text(t)
print('B962/B959 and the ≤5corner strengthening printed; all three methods retained.')
