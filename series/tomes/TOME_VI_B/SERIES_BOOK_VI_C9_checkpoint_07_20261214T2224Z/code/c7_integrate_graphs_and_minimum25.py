#!/usr/bin/env python3
"""Print seven fully checked results after checkpoint04 closed."""
from datetime import datetime, timezone
import json, shutil
from c7_record_result import B, WHO, read, write, record_result, record_auxiliary, current_original_decisions

units=[json.loads(s) for s in (B.parents[1]/'inputs/TOME_VI_B/index/LIBRARY_UNITS.jsonl').read_text().splitlines()]
now=datetime.now(timezone.utc).isoformat()
human=dict(human_names='Saunders Mac Lane; Allen Hatcher; Daniel Quillen, through the explicitly proved prerequisites',
 human_sources='MacLaneAct27; Hatcher2002; Quillen1973',
 human_loci='Mac Lane VIII section8 pp.239–241 and X section2 pp.281–283; Hatcher Theorem3.2 pp.195–196, section3.2 pp.209–210 and section2.1 pp.113–115; Quillen Theorem A p.93 where invoked through the proved finite-category prerequisites.',
 human_reading='Previously recorded primary-source readings, adopted at the exact displayed prerequisite scope. The current workers and root checked the new complete mathematical proofs and actual maps. No new whole-human-source reading or expert review is claimed.')
credit='Original assertion: the individually credited AI-authored FINMON archive. Current complete derivation and root review: GPT-6 Astra Pro (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C7. The specific authors and exposure order are recorded in CHECK_EVENTS.tsv and the retained proof notes. Reasoning effort is not exposed by the runtime. No human expert review or priority claim.'

# B874 was already printed as an open original with a proved structural clause.
# Preserve that history and its reduction, and transition the existing row.
draft='work_notes/c7_right_zero_three_four_states_minimum25_draft.tex'
chapter='chapters/finmon_right_zero_three_four_states_minimum25.tex'
shutil.copyfile(B/draft,B/chapter)
label='thm:finmon-right-zero-three-four-states-minimum25'
source=units[431]; assert source['id']=='E:FINMON:C:right-zero-three-four-states'
h,inv=read('INVENTORY.tsv');old=next(r for r in inv if r['row_id']=='B-00874');assert old['status'].startswith('open')
(B/'records/c7_b874_previous_original_status.json').write_text(json.dumps(old,indent=2)+'\n')
checks='Complete fresh numerical statement-first reproof saved at07:39:24 UTC before target exposure at07:40:49 UTC, using the now proved B764 and exact printed prerequisites; full later target and prior-draft comparison. Root checked the entire465-line printable proof, complete fresh377-line reproof,150-line comparison,98-line fresh upper-construction checker and its retained result, plus the full original proof and all recorded lower-bound dependencies. The fresh upper check verifies406 composable pairs,7132 triples, both functors,25 naturality equations and the actual composite to the23-element opposite monoid. No historical census or integral-resolution replay is claimed.'
records='; '.join(['work_notes/c7_right_zero_three_four_states_root_review.md','work_notes/c7_b874_fresh_numerical_reproof.md','work_notes/c7_b874_fresh_numerical_reproof_scope.json','work_notes/c7_b874_fresh_numerical_reproof_comparison.md','work_notes/c7_b874_fresh_numerical_comparison_hashes.json','work_notes/c7_b874_fresh_upper25_check.json','code/c7_b874_fresh_upper25/verify.py'])
with (B/'work_notes/c7_right_zero_three_four_states_root_review.md').open('a') as f:
 f.write('\n\n## Complete fresh numerical reproof review — '+now+'\n\nRoot has now read all377 lines of the fresh independent numerical proof, including the entire upper-construction segment, all150 comparison lines, the complete98-line archived checker and the full retained first-run result. The source pair multiplication, opposite right action, exact18+4+3 category, collapse and inclusion, and every naturality arrow type agree. The fresh pre-target proof supplies the complete numerical reproof after B764 became established; the earlier partially exposed numerical assembly is not relabeled as an unexposed complete reproof. The full465-line printable proof and the lower-bound dependencies were already checked as recorded above. The exact original B874 assertion is now fully proved.\n')
stamp=record_auxiliary(label=label,title='Four states opposite three right zeros: exact minimum twenty-five',chapter=chapter,after='chapters/finmon_five_row_six_outside_four_state',parent_eid=source['id'],credit=credit+' Fresh separate numerical proof: /root/minimum25_reproof; earlier complete structural reduction: the credited C6 worker.',checks=checks,records=records,scope=source['statement'],exposure='Fresh full numerical proof sealed before original and prior numerical draft exposure; the earlier complete structural proof and all permitted established prerequisites were disclosed. Full later target comparison is retained. Root is a source-exposed full reviewer.',**human)
h,inv=read('INVENTORY.tsv');r=next(r for r in inv if r['row_id']=='B-00874')
r.update(statement=source['statement'],place=chapter+'; '+label,printed_label=label,status='proved',checks=checks,credited_to=credit,reason='The complete lower bound treats every actual source and at most four states, using the exact Karoubi compression and all finite-source residual theorems including B764. The actual25-arrow construction collapses by displayed functors and natural transformation to the proved22-arrow model. The earlier structural reduction remains proved and included.',processing_state='Checked and printed directly in C7 at '+stamp,printed_components='thm:finmon-right-zero-three-four-state-reduction; '+label)
write('INVENTORY.tsv',h,inv)
h,rows=read('LIBRARY_LINKS.tsv');rr=[r for r in rows if r['eid']==source['id']];assert len(rr)==1;rr[0].update(label=label,theorem_number='',page='');write('LIBRARY_LINKS.tsv',h,rows)
h,rows=read('CHECK_EVENTS.tsv')
for role,typ,outcome in [('/root/minimum25_reproof','independent re-proof','Complete fresh exact numerical theorem before target/prior-draft exposure, with all lower branches and actual upper functors.'),('/root/minimum25_reproof','targeted proof check','Full later original and earlier draft comparison, with the explicit arrow-label bijection and exact exposure chronology.'),('/root/minimum25_reproof','computation or formal certificate','Fresh definition-only upper construction:406 composable pairs,7132 composable triples, identities, functor equations, retraction,25 naturality equations, and composite to H23 opposite. Root read the full code and first result without replay.')]:
 rows.append(dict(statement_id=label,date=stamp,who=WHO+'; '+role,type=typ,outcome=outcome,original_statement_id=source['id']))
write('CHECK_EVENTS.tsv',h,rows)
p=B/'chapters/finmon_right_zero_three_four_states.tex';s=p.read_text();s=s.replace('\\resultslibrary{592.414}{c/0592/8/index.html\\#e-finmon-c-right-zero-three-four-states}\n','');tail='The source also states an exact 25-arrow minimum.';assert tail in s
s=s.split(tail)[0]+'The full numerical clause, including its lower bound and literal\n25-arrow attainment, is proved in\nTheorem~\\ref{thm:finmon-right-zero-three-four-states-minimum25}.\n';p.write_text(s)
h,rows=read('LITERATURE.tsv')
for r in rows:
 if r['key'] in ('FinArchiveTwenty','Quillen1973','MacLaneAct27','Hatcher2002'):
  if label not in r['used_in']:r['used_in']+='; '+label
  if r['key']=='FinArchiveTwenty':r['reading_record']+='; B-00874 full numerical completion: '+records+'.'
write('LITERATURE.tsv',h,rows)

graphchapter='chapters/finmon_graph_action_comparisons.tex'
shutil.copyfile(B/'work_notes/c7_b799_b801_graph_comparisons_draft.tex',B/graphchapter)
graphrecords='; '.join(['work_notes/c7_b799_b801_graph_comparisons_statement_derivation.md','work_notes/c7_b799_b801_graph_comparisons_original_comparison.md','work_notes/c7_graph_comparisons_root_derivation.md','work_notes/c7_graph_comparisons_root_review.md'])
graphchecks='Complete separate592-line exact-statement derivation saved before original or root-proof exposure; full later original proof and metadata comparison. Root independently derived the statements before reading those proofs, then read the entire worker derivation, full comparison, all559 printable lines and every original JSON field. All chain maps, cone signs, augmentation shifts, degree ranges and counterexamples were checked. No historical numerical computation was replayed.'
graphspecs=[('B-00799',150,'lem:finmon-graph-action-image-low-homology','Low homology under a quotient of a nonempty graph action','false as stated, with the counterexample and the corrected statement','The original omitted nonemptiness. The literal empty graph and the parity homomorphism Z to C2 give the displayed failures; the nonempty corrected lemma retains arbitrary monoids, disconnected or infinite graphs, integral coefficients and every field. The failure was already recorded in the source metadata on December3, and this work confirms it independently.'),('B-00800',151,'lem:finmon-graph-component-eigenvalues','Component and cycle eigenvalues','proved','The exact finite-monoid finite-graph rational statement is retained, including all degrees, the fixed-image equality and rank-one square consequence. The actual continuous equivariant map is preserved through singular coefficients and natural truncation.'),('B-00801',219,'lem:finmon-graph-cycle-kernel-quotient','Graph quotient with zero cycle-kernel coinvariants','proved','The original arbitrary-monoid, arbitrary-graph and every-field scope is retained. The actual induced cofiber map gives the second-homology isomorphism by the explicit cone projection and triple shift; no chainwise surjectivity or finiteness assumption is added.')]
for row,index,lbl,title,status,faith in graphspecs:
 src=units[index]
 record_result(row_id=row,chapter=graphchapter,label=lbl,title=title,environment='lemma',after=chapter.removesuffix('.tex'),checks=graphchecks,credit=credit+' Separate complete proof: /root/four_state_reproof; root statement derivation and full later review.',reason=faith,faithfulness=faith,records=graphrecords,source_exposure='Worker complete statement-only proof before target or root-proof exposure; root separate pre-target derivation with disclosed prior bar-prerequisite exposure. Full later original proof and metadata comparison by both.',scope=src['statement'],events=[('/root/four_state_reproof','independent re-proof','Complete separate proof of exact B800/B801 and corrected nonempty B799 with explicit boundary counterexamples before target exposure.'),('root','targeted proof check',graphchecks)],original_status=status,original_statement=src['statement'],literature_keys=['FinArchiveTwenty','MacLaneAct27','Hatcher2002'],**human)

# Centralize the already reported nonempty-graph correction, with prior credit.
fid='C7-SF-FINMON-001';h,rows=read('SOURCE_FINDINGS.tsv');assert not any(r['finding_id']==fid for r in rows)
rows.append(dict(finding_id=fid,source='AI-authored FINMON Results Library, E:FINMON:C:graph-action-image-low-homology',source_version='Supplied TOME_VI_B index/LIBRARY_UNITS.jsonl, complete record151; the record includes the December3 clean.fault notice.',exact_locator='B-00799; Results Library592.139; original statement, proof and clean.fault metadata.',kind_and_status='Confirmed prior omission of the nonempty-graph hypothesis; exact counterexamples and corrected lemma proved.',source_claim='For a monoid quotient acting through its image on a graph, the induced cofiber map is an H1 isomorphism and H2 surjection, without an explicit nonemptiness hypothesis.',evidence='For the empty graph the positive homology is that of BM. The parity quotient Z to C2 induces Z to Z/2 in integral H1, which is not an isomorphism, and0 to F2 in second homology over F2, which is not surjective. The printed Laurent resolution and normalized C2 bar calculate both maps. The preexisting metadata also gives the finite C2 to1 witness.',repair='Require the graph to be nonempty. The actual normalized source-letter bar map is the identity in total degree0 and surjective in degree1 on the augmented coefficient kernel, proving H1 isomorphism and H2 surjectivity after the exact cofiber shift.',remaining_valid_results='The complete corrected nonempty lemma is valid integrally and over every field for arbitrary monoids and graphs. The component-eigenvalue and cycle-kernel quotient lemmas are separately proved at their full original scopes.',earlier_or_later_status='Already reported by the AI FINMON source metadata dated December3. The present pre-source derivations independently confirm it; no discovery or priority claim.',check_events='CHECK_EVENTS.tsv entries for lem:finmon-graph-action-image-low-homology; work_notes/c7_graph_comparisons_root_review.md.',scope='Full original record read; exact boundary examples and corrected proof checked. No historical computation replay.',attribution='Prior finding: the credited AI FINMON clean.fault record. Current independent confirmation and proof: GPT-6 Astra Pro (OpenAI), /root/four_state_reproof and root, SERIES_BOOK_VI_C7. No human expert review.'))
write('SOURCE_FINDINGS.tsv',h,rows)
h,rows=read('CHECK_EVENTS.tsv');rows.append(dict(statement_id='lem:finmon-graph-action-image-low-homology',date=now,who=WHO+'; root and /root/four_state_reproof',type="refuted, with the refined statement's id",outcome='Original B799 fails for the empty graph; the corrected nonempty statement is lem:finmon-graph-action-image-low-homology. Exact parity and finite cyclic witnesses are printed. Prior December3 metadata finding credited.',original_statement_id=units[150]['id']));write('CHECK_EVENTS.tsv',h,rows)
with (B/'SOURCE_FINDINGS_APPENDIX.tex').open('a') as f:
 f.write(r'''

\section{Nonemptiness in the graph-action comparison}
\label{sf:finmon-graph-action-nonempty}\label{C7-SF-FINMON-001}
\findingparagraph{Source and version}{The AI-authored FINMON Results Library,
entry~592.139, \texttt{E:FINMON:C:graph-action-image-low-homology};
the supplied \path{index/LIBRARY_UNITS.jsonl}, record~151, including its
December~3 fault notice.}
\findingparagraph{Claim and exact failure}{The original comparison omitted
nonemptiness of the graph. For the empty graph, its positive cofiber homology
is that of the source monoid. The parity homomorphism
\(\mathbb Z\to C_2\) induces \(\mathbb Z\to\mathbb Z/2\) on integral
first homology and \(0\to\mathbb F_2\) on second homology over
\(\mathbb F_2\). These maps violate the respective conclusions.
The Laurent resolution and normalized cyclic bar proving both calculations
are given with Lemma~\ref{lem:finmon-graph-action-image-low-homology}.}
\findingparagraph{Repair}{Require the graph to be nonempty. The same lemma
proves the complete corrected comparison integrally and over every field,
using the actual source-letter map and its exact augmentation shift.
No finiteness or connectedness hypothesis is added.}
\findingparagraph{Prior notice and check}{The original metadata had already
identified this omission, using \(C_2\to1\). The current statement-first
proofs independently confirm that prior finding; no discovery or priority
claim is made. The complete original record and all new proofs were read
by the current workers and root, as recorded in
\path{CHECK_EVENTS.tsv}. Attribution: the prior credited AI FINMON record;
current confirmation by GPT-6 Astra Pro (OpenAI),
\texttt{SERIES\_BOOK\_VI\_C7}.}
''')

chapter2='chapters/finmon_fifteen_profiles_and_six_state_controls.tex'
shutil.copyfile(B/'work_notes/c7_fifteen_profiles_and_six_state_controls_draft.tex',B/chapter2)
cr='; '.join(['work_notes/c7_b740_b870_direct_derivation.md','work_notes/c7_b740_b870_exact_statements.json','work_notes/c7_b740_b870_original_comparison.md','work_notes/c7_b740_b870_root_review.md'])
cc='Complete targeted exact-corollary derivations saved before target proofs; full later original comparison. Root read the entire231-line derivation, full comparison,206-line draft and both full original proofs. Exact profile sums, strict opposite/relabeling functors, all control maps and actual-source applications checked. No additional independent proof of the global16 or B871 main theorems is claimed; original computational counts were not replayed.'
for row,index,lbl,title,env,faith in [('B-00740',271,'cor:finmon-fifteen-extreme-eight','Three extreme eight-element profiles','corollary','All three exact fifteen-arrow profiles and their opposites are retained. The displayed object-renaming category isomorphism and barycentric nerve reversal identify the actual categories to which the proved global sixteen-arrow bound applies.'),('B-00870',276,'prop:finmon-right-zero-six-disconnected-controls','Two bounded disconnected six-state controls','proposition','Both complete original P/Q lists, invariant functional and exact restricted transformation set are retained. The proved B871 bound applies to each original M,N,S collage through the identity maps. Relabeling and swapping the two right zeros are justified by explicit inverse functors; no action-image quotient is substituted.')]:
 src=units[index]
 record_result(row_id=row,chapter=chapter2,label=lbl,title=title,environment=env,after=graphchapter.removesuffix('.tex'),checks=cc,credit=credit+' Targeted exact corollary derivation: /root/frontier; full later review: root.',reason=faith,faithfulness=faith,records=cr,source_exposure='Complete exact corollary proofs before target-proof exposure, using the already proved main prerequisites. Full later comparison; historical census claims read without replay.',scope=src['statement'],events=[('/root/frontier','targeted proof check','Exact statement-first corollaries with actual functors, followed by full original-proof comparison.'),('root','targeted proof check',cc)],original_statement=src['statement'],literature_keys=['FinArchiveTwenty','Hatcher2002'],**human)

chapter3='chapters/finmon_right_zero_six_connected.tex'
shutil.copyfile(B/'work_notes/c7_b868_connected_six_draft.tex',B/chapter3)
src=units[202];assert src['id']=='E:FINMON:C:right-zero-six-connected'
bc='Complete351-line statement-first proof saved before original exposure; full later original comparison. Root read the complete derivation, comparison,324-line printable proof and entire8312-character original proof. The projective binary cover, unit-speed invariant cycle, actual inclusion, full natural Tor comparison and equivariant power map were checked. Original F2 controls and faithful-image census were not replayed or used.'
record_result(row_id='B-00868',chapter=chapter3,label='thm:finmon-right-zero-six-connected',title='Connected six-state right-zero obstruction',environment='theorem',after=chapter2.removesuffix('.tex'),checks=bc,credit=credit+' Complete separate proof: /root/four_state_reproof; full review: root.',reason='At most two core vertices give an actual projective binary cover. Three core vertices give a tree or a unique cycle; its nonzero coinvariant action preserves the cycle by rotations. The actual cycle inclusion and equivariant power map force all rational degree-two products to vanish, excluding the stated actual projective-plane homotopy type.',faithfulness='The original arbitrary finite source monoid, at most six states and connected normalized graph are retained. No source-order or bounded-homology assumption is added. Stronger product vanishing is derived in the proof and not retroactively attributed to the source.',records='; '.join(['work_notes/c7_b868_connected_six_statement_derivation.md','work_notes/c7_b868_connected_six_original_comparison.md','work_notes/c7_b868_root_review.md']),source_exposure='Complete new statement-first proof before target exposure, with prior graph and projective-cover prerequisites disclosed; full original proof and metadata subsequently read by the worker. Root full proof review and original proof-field reading recorded separately.',scope=src['statement'],events=[('/root/four_state_reproof','independent re-proof','Complete exact arbitrary-finite-source theorem and stronger degree-two product calculation before target exposure.'),('root','targeted proof check',bc)],original_statement=src['statement'],literature_keys=['FinArchiveTwenty','MacLaneAct27','Hatcher2002'],**human)

_,inv=read('INVENTORY.tsv');_,sts=read('STATEMENT_STATUS.tsv')
summary={'time':datetime.now(timezone.utc).isoformat(),'original_decisions':len(current_original_decisions()),'new_numbered_statements':len(sts)-2052,'original_pending':sum(r['source']=='index' and not r['status'] for r in inv),'original_open':sum(r['source']=='index' and r['status'].lower().startswith('open') for r in inv),'integrated':['B-00874','B-00799','B-00800','B-00801','B-00740','B-00870','B-00868']}
(B/'records/c7_graphs_minimum25_integration.json').write_text(json.dumps(summary,indent=2)+'\n')
for p in (B/'PROGRESS_LEDGER.md',B.parent/'PROGRESS_LEDGER.md'):
 with p.open('a') as f:f.write('\n### '+summary['time']+' — Full B874 transition and seven completed decisions\n\nThe existing open B874 row now records the fully proved original assertion, preserving its old structural chapter and status snapshot. Six previously pending originals are also decided, including the exact B799 refutation and corrected lemma. C7 now has '+str(summary['original_decisions'])+' original decisions and '+str(summary['new_numbered_statements'])+' new numbered statements. Original pending: '+str(summary['original_pending'])+'; original open or partial: '+str(summary['original_open'])+'. The current canonical PDF pair is checkpoint04 and precedes these additions.\n')
print(json.dumps(summary,indent=2))
