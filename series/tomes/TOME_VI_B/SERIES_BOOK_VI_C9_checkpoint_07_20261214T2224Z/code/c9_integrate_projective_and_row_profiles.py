#!/usr/bin/env python3
"""Print the four fully checked originals and their complete strengthening proofs."""
import json,re
from c9_record_result import B,read,write,record_result,record_auxiliary

credit=('Original FINMON results: GPT-6 Astra (OpenAI), ChatGPT Pro mode, 25 November 2026. '
        'Current independent derivations, arbitrary-act strengthenings and source comparisons: '
        'GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C9.')
human=dict(human_names='Saunders Mac Lane; Daniel Quillen; Allen Hatcher; David Rees',
 human_sources='MacLaneAct27; Quillen1973; Hatcher2002; Rees1940',
 human_loci='MacLaneAct27 V §8 Proposition8.3/Theorem8.4 p.162 and X §2 pp.281–282; Quillen1973 §1 Proposition2 p.92 and TheoremA p.93; Hatcher2002 §§3.1–3.2 pp.198–199,206–210 and Theorem3.19 p.220; Rees1940 minimal-ideal coordinates through the complete internal proofs.',
 human_reading='Complete publication entries and actual primary-source reading scopes are retained in the first proofs and complete comparisons. All needed internal proofs and actual maps were read; no fresh whole-book or whole-Rees-article reading is claimed.')

specs=[
 dict(row='B-00847',draft='c9_projective_initial_singleton_draft.tex',chapter='chapters/finmon_projective_initial_singleton_arbitrary.tex',after='chapters/finmon_projective_endpoints_seventeen',label='thm:finmon-projective-initial-singleton-arbitrary',env='theorem',title='One adjacent orbit and a final corner through eleven',
 notes=['c9_projective_initial_singleton_root_first.md','c9_projective_initial_singleton_worker_first.md','c9_unconditional_eleven_act_independent_first.md','c9_projective_initial_singleton_comparison.md'],
 checks='Root read both complete B847 firsts, the complete independent 416-line eleven-act first, both exact B/A original records, the full printable proof and comparison. Both initial quotient methods, the middle retraction and comma proof, opposite realization, unconditional two-outside primitive, distinct contracted-algebra route, arbitrary-state functional, and bounded three-by-three perturbation proof are retained and checked. No finite computation was rerun.',
 exposure='Root first c4bccee54b33cebf253d76195f8e9ccb397750772018844eeada1f120f3bbd5b; worker first cb7ed5601cec699e016ba833972d8d58bc269314c74c3e22d82d9a723aef3326; third independent eleven-act first a785fcd3e83d2312020d33490316ff1896ce549459108ef57c919e1c78834588. Each was saved before its author read the exact target original and competing current derivation. The third complete first preceded its author reading the other proofs. The subsequent full comparison records the exact exposure sequence.',
 faith='The original arbitrary small-category scope and dual clause are retained. The printed theorem removes the bounded-homology premise, proves every degree-two product zero, and allows arbitrary initial/middle corners and crossing sets. The separate complete bounded proof is preserved. B original has no numeric slot; the explicitly identified A survivor606.105 is not transferred to it.',
 reason='Complete map-level initial quotient and middle retraction transfer products from the fully proved unconditional order-eleven arbitrary-act result; a separate bounded proof repairs the original finite-act invocation.'),
 dict(row='B-00865',draft='c9_right_zero_minimal_two_four_states_draft.tex',chapter='chapters/finmon_right_zero_minimal_two_four_states.tex',after='chapters/finmon_right_zero_three_four_states',label='thm:finmon-right-zero-minimal-two-four-states',env='theorem',title='Four-state collages with two minimal right zeros',
 notes=['c9_right_zero_minimal_two_four_root_first.md','c9_right_zero_minimal_two_four_states_first.md','c9_right_zero_minimal_two_four_states_comparison.md'],
 checks='Root read both complete independent first proofs, the entire original record314, the complete648-line final draft and123-line comparison. Checked arbitrary-arrow projective cover and explicit primitive, actual mixed-nerve maps, low-degree coinvariants, strict natural graph quotient, full-core equivalence, moving-actor proof, independent normalized-cochain proof, integral retract, original suspension/tree/groupoid cases and arbitrary-monoid unicyclic power map. All distinct complete routes are printed; no existing computation was rerun.',
 exposure='Root first b9e4428c0e8f675b1392d9f830d767535a0f062f956e6187f167fb07a18b8898 and separate child first1952bdcac8eb9e27ce158e2fd804e1f88356d7897c35f87bbafdc862f68f73ed were saved before root/child opened the target original. The earlier parent-agent incidental exposure is explicitly not assigned to these independent authors.',
 faith='Finite N with its exact two-element right-zero minimal ideal; arbitrary source monoid M in the first assertion; at most four states; actual ordinary-act homotopy type with the same M and no more states. The finite-collage minimum for each fixed N is exactly21+|N|, with explicit attainment.',
 reason='The complete projective-cover and graph/retraction arguments prove the actual ordinary-act comparison, and the established ordinary minimum gives the exact fixed-N count.'),
 dict(row='B-00879',draft='c9_row_pd_one_act_cups_draft.tex',chapter='chapters/finmon_row_pd_one_act_cups.tex',after='chapters/finmon_constant_minimal_act_consequences',label='lem:finmon-row-pd-one-act-cups',env='lemma',title='Row projective dimension one, including empty acts',
 notes=['c9_row_pd_and_small_profiles_root_first.md','c9_row_pd_one_act_worker_first.md','c9_row_pd_one_and_small_initial_comparison.md'],
 checks='Root read the complete432-line worker first, original record415, all307 lines of the printable draft and all352 lines of the joint comparison. The exact quotient, compression, contracted-algebra and row-module isomorphisms, both group-case proofs, regular-act retraction, empty-act witness and global arbitrary-act coboundary are checked. Complete internal quotient, compression and categorical band-Tor proofs were read. No finite computation was required or rerun.',
 exposure='Root combined first38756a65381a1db0eccdd8353660f0675a8755a56cbcac2fb9ea51965954f769 and worker first5ffb627b2a777c260d1520935a400e33a420ba71095cabca0cf1156fa03f326f were saved before mutual proof reading and exact target-original exposure.',
 faith='Original finite monoid, arbitrary maximal group in the minimal ideal, actual row module and projective dimension at most one are retained. Every finite act, including empty, is proved, and the complete finite-support argument strengthens this to every infinite act. The K=M case has both complete proof routes.',
 reason='The exact compression has fourth homology Tor2(W,V)=0. Its actual homotopy comparison and the original quotient pullback transport every degree-two product. The regular-act retraction completes the empty endpoint.'),
]

for s in specs:
 src=B/'work_notes'/s['draft'];dst=B/s['chapter'];assert src.is_file() and not dst.exists()
 t=src.read_text().replace('% Work-notes draft only; no included source is edited by this worker.\n','')
 if s['row']=='B-00865':
  needle=r'\label{'+s['label']+'}'
  t=t.replace(needle,needle+'\n'+r'\label{C:right-zero-minimal-two-four-states}',1)
  t+=r'''
\Needspace{4\baselineskip}
\paragraph{Original source and complete proof routes.}
The original is \cite[\texttt{C:right-zero-minimal-two-four-states}]{FinArchiveTwenty}.
Its exact arbitrary-source assertion, three-state and four-state branches,
and fixed-sink minimum are retained above. The direct cover calculation,
the moving-actor argument, and the original relative-suspension and
unicyclic routes have each been supplied with their actual maps.
'''
 dst.write_text(t);src.unlink()
 records='; '.join('work_notes/'+n for n in s['notes'])
 record_result(row_id=s['row'],chapter=s['chapter'],label=s['label'],title=s['title'],environment=s['env'],after=s['after'],checks=s['checks'],credit=credit,reason=s['reason'],faithfulness=s['faith'],records=records,source_exposure=s['exposure'],scope=s['faith'],events=[('root','independent re-proof','The complete saved root derivation preceded its target-original exposure.'),('separate worker','independent re-proof',s['exposure']),('root','targeted proof check',s['checks'])],literature_keys=['FinArchiveTwenty','FinArchivePlane','MacLaneAct27','Quillen1973','Hatcher2002','Rees1940'],**human)
 parent=next(r['source_id'] for r in read('INVENTORY.tsv')[1] if r['row_id']==s['row'])
 for m in re.finditer(r'\\begin\{(theorem|lemma|proposition|corollary|example)\}(?:\[(.*?)\])?\s*\\label\{([^}]+)\}',t):
  env,title,label=m.groups()
  if label in (s['label'],'cor:finmon-small-projective-initial-singleton'):continue
  record_auxiliary(label=label,title=title,chapter=s['chapter'],after=s['after'],parent_eid=parent,credit=credit,checks=s['checks'],records=records,scope='Complete derived assertion at its exact printed scope; every proof route and explicit comparison is retained. '+s['faith'],exposure=s['exposure'],**human)
 with (B/'work_notes'/s['notes'][-1]).open('a') as f:f.write('\n## Direct printing in C9\n\nThe complete checked draft was moved to '+s['chapter']+'. Root read every printed argument and full source comparison. The exact original and every separately numbered derived assertion were entered directly in the existing registers; no duplicate working draft remains.\n')

record_result(row_id='B-00952',chapter=specs[0]['chapter'],label='cor:finmon-small-projective-initial-singleton',title='A small initial corner and one adjacent orbit',environment='corollary',after=specs[0]['after'],checks='Root read the complete294-line independent worker first, entire original record248, all71 new corollary lines and the complete352-line joint comparison. Every order-two augmentation splitting, actual B847 comparison, profile and opposite clause is checked; the original unnamed proposition remains historically unnamed.',credit=credit,reason='The two explicit order-two augmentation splittings meet the completed arbitrary-cardinality B847 theorem; its actual cohomology-ring comparison excludes the projective-plane square.',faithfulness='The original finite singleton profile x=1,m≤2,p≤11 and all unrestricted positive finite n,y,u are retained with their opposites. The stronger one-orbit and arbitrary remaining arrow-set statement is proved.',records='work_notes/c9_row_pd_and_small_profiles_root_first.md; work_notes/c9_small_initial_singleton_worker_first.md; work_notes/c9_row_pd_one_and_small_initial_comparison.md',source_exposure='Root first38756a65381a1db0eccdd8353660f0675a8755a56cbcac2fb9ea51965954f769 and worker first8990e7fd582713720de59ee064a9e670ae1e142c19a43cd81d3f85e3387236a3 preceded mutual and target-original exposure. The exact source index adjacency is recorded without inventing an explicit old reference.',scope='Complete B952 with the proved one-orbit arbitrary-middle strengthening and exact dual.',events=[('root','independent re-proof','The full root combined derivation was saved before record248 was read.'),('continuation_requirements','independent re-proof','The separate294-line complete proof preceded root and target-original reading.'),('root','targeted proof check','Every case a²=1 or a²=a, splitting, ring map, original profile and opposite realization checked; entire source comparison read.')],literature_keys=['FinArchiveTwenty','MacLaneAct27','Quillen1973','Hatcher2002'],**human)

h,rows=read('SOURCE_FINDINGS.tsv')
assert not any(r['finding_id'] in ('C9-SF-FINMON-002','C9-SF-FINMON-003') for r in rows)
rows.append(dict(finding_id='C9-SF-FINMON-002',source='AI FINMON C:projective-initial-singleton-middle; explicit survivor CP2:A-eleven-projective-singleton',source_version='Full supplied B record147 and A record409, including the survivor review of3 December2026.',exact_locator='B-00847; B source C_projective_initial_singleton.tex statement4–12/proof13–40; A survivor606.105 remains separately identified.',kind_and_status='Confirmed prior finite-act applicability gap; exact original and stronger unrestricted conclusion now fully proved.',source_claim='The indexed proof calls U/N a finite M-act without an arrow-set finiteness premise in the displayed statement.',evidence='N=P=M={1}, X={x}, T={t}, U={u0,u1,...}, tx=u0. The explicit middle retraction gives the countable parallel-edge graph. H0=Q, H1 is countably free rational, and all H_i for i≥2 vanish, yet U/N is infinite.',repair='Explicit initial chain and mixed-bar comparisons, middle retraction and opposite homeomorphism; complete arbitrary-act eleven-element proof and separate bounded three-by-three proof.',remaining_valid_results='Every original bounded assertion and dual remain proved, and the new theorem removes boundedness and kills every degree-two product.',earlier_or_later_status='The A survivor review of3 December2026 already identifies this exact missing finiteness step. Current work confirms it with a literal witness and full repair; no priority or unread ambient-convention claim.',check_events='Complete separate root/worker first proofs and third independent eleven-act proof; all exact originals and final proof routes read. See CHECK_EVENTS.tsv and c9_projective_initial_singleton_comparison.md.',scope='Standalone retained indexed statements and proofs, plus the displayed actual witness and repair.',attribution=credit))
finding=json.loads((B/'work_notes/c9_row_pd_one_empty_act_finding.json').read_text())
finding['scope']='Exact standalone indexed statement/proof and literal two-element witness, now printed and recorded. No finite census, producer execution, or human expert review claimed.'
rows.append(finding);write('SOURCE_FINDINGS.tsv',h,rows)

with (B/'SOURCE_FINDINGS_APPENDIX.tex').open('a') as f:f.write(r'''

\section{The cardinality of the surviving initial orbit act}
\label{sf:finmon-projective-initial-singleton-scope}\label{C9-SF-FINMON-002}
\findingparagraph{Source and version}{The supplied AI FINMON entry
\texttt{C:projective-initial-singleton-middle}, full B record~147,
and its explicitly identified A survivor~606.105, full record~409
\cite{FinArchiveTwenty,FinArchivePlane}. The B entry has no assigned
numeric locator of its own.}
\findingparagraph{Claim and exact gap}{The standalone proof calls
\(U/N\) a finite act, then uses its finite-act lemma. Its displayed
statement supplies no finiteness premise on that hom-set.}
\findingparagraph{Evidence}{Example~\ref{ex:finmon-projective-singleton-infinite-surviving-act}
has trivial corners, \(X=\{x\}\), \(T=\{t\}\),
\(U=\{u_0,u_1,\ldots\}\), and \(tx=u_0\).
Its actual middle retraction gives the graph with two vertices
and the countably many edges \(u_n\). Its rational homology
vanishes in degrees at least two, although \(U/N\) is infinite.}
\findingparagraph{Repair and surviving result}{Theorem~\ref{thm:finmon-projective-initial-singleton-arbitrary}
proves the full original conclusion and removes its boundedness
premise. The initial chain and mixed-bar comparisons, middle
retraction, opposite homeomorphism, unconditional arbitrary-act
proof, and separate bounded three-by-three proof are all printed.}
\findingparagraph{Prior notice and check}{The survivor review of
3 December 2026 already identifies this finiteness gap. The current
independent proofs confirm it and supply the displayed witness
and complete repair; no discovery priority or unread ambient
convention is asserted. GPT-6 Astra (OpenAI), ChatGPT Pro mode,
\texttt{SERIES\_BOOK\_VI\_C9}; the exact proof and source-reading
events are retained in \path{CHECK_EVENTS.tsv}.}

\section{The empty-act endpoint of the row compression}
\label{sf:finmon-row-pd-one-empty-act}\label{C9-SF-FINMON-003}
\findingparagraph{Source and version}{The AI FINMON entry~592.397,
\texttt{C:row-pd-one-act-cups}, full supplied record~415
\cite{FinArchiveTwenty}. The indexed proper-ideal proof invokes
the nonempty finite-act quotient and compression.}
\findingparagraph{Claim and exact gap}{The statement includes
every finite act, hence the empty act. The displayed proof
does not supply that endpoint before its nonempty-act invocation.}
\findingparagraph{Evidence}{Example~\ref{ex:finmon-row-pd-one-empty-act}
uses \(M=\{1,z\}\), \(z^2=z\), \(K=\{z\}\),
\(V=0\), \(A\cong\mathbb Q\), and \(T=\varnothing\).
The original category has two contractible components. The formal
compression set is \(\{1\}\), with one component; its unique
comparison functor induces a two-to-one map on components. Thus
that map cannot supply the invoked homotopy equivalence.}
\findingparagraph{Repair and surviving result}{Apply the proved
nonempty case to the regular act \(M\). The functor
\(\mathcal C(M,M)\to M\), sending crossing \(m\) to actor
\(m\), has the source inclusion as a homotopy inverse through
the natural transformation with crossing component~\(1\).
This proves the cup conclusion for \(BM\), and hence for
\(BM\sqcup\{b\}\). Lemma~\ref{lem:finmon-row-pd-one-act-cups}
therefore proves the exact original and its arbitrary-act strengthening.}
\findingparagraph{Earlier notice and check}{None of the four fully
read target checks identifies this endpoint. No exhaustive prior
or later-version search, discovery priority, or ambient convention
is asserted. Root and a separate worker proved the general empty
case independently, then checked the literal witness and its
component map. GPT-6 Astra (OpenAI), ChatGPT Pro mode,
\texttt{SERIES\_BOOK\_VI\_C9}; exact events and attribution are
in \path{CHECK_EVENTS.tsv}. No finite census or human review is claimed.}
''')

h,events=read('CHECK_EVENTS.tsv')
from datetime import datetime,timezone
for fid,eid,outcome in [('C9-SF-FINMON-002','E:FINMON:C:projective-initial-singleton-middle','Root and worker checked the literal infinite-act witness, all natural transformations and the complete repaired proofs, confirming the explicitly credited prior3December notice.'),('C9-SF-FINMON-003','E:FINMON:C:row-pd-one-act-cups','Root and worker checked the empty-act witness, ideal and row algebra, exact two-to-one component map, regular-act retraction and full original repair.')]:
 events.append(dict(statement_id=fid,date=datetime.now(timezone.utc).isoformat(),who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI_C9; root and separate worker',type='targeted proof check',outcome=outcome,original_statement_id=eid))
write('CHECK_EVENTS.tsv',h,events)

p=B/'TOME.tex';t=p.read_text();needle=r'\chapter*{New findings}';assert t.count(needle)==1
t=t.replace(needle,needle+r'''
\paragraph{Arbitrary states and exact right-zero comparisons.}
Theorem~\ref{thm:finmon-order-eleven-arbitrary-act-cups} kills every
rational degree-two product for arbitrary acts over a monoid of
order at most eleven. Two complete methods cover its remaining
three-by-three case. The actual initial quotient and middle retraction
give Theorem~\ref{thm:finmon-projective-initial-singleton-arbitrary}
at unrestricted arrow cardinality. Theorem~\ref{thm:finmon-right-zero-minimal-two-four-states}
gives the exact four-state comparison for arbitrary source monoids
and the finite minimum \(21+|N|\), retaining all distinct proofs.
The row projective-dimension lemma now covers empty and infinite
acts. Sections~\ref{sf:finmon-projective-initial-singleton-scope}
and~\ref{sf:finmon-row-pd-one-empty-act} state the exact source
scope gaps, prior notices, literal witnesses and complete repairs.
''',1);p.write_text(t)
print('Printed B847, B865, B879 and B952 with six derived assertions and two exact source findings.')
