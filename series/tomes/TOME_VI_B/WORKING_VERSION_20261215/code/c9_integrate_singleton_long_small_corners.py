#!/usr/bin/env python3
"""Print the complete singleton-long consequences and resolved context finding."""
from datetime import datetime,timezone
import hashlib,json
from c9_record_result import B,read,write,record_result,record_auxiliary

independent=B/'work_notes/c9_singleton_long_one_endpoint_independent_first.md'
assert independent.is_file(), 'Separate exact-scope main-theorem reproof must be saved first'
third_hash=hashlib.sha256(independent.read_bytes()).hexdigest()
credit='Original FINMON results: GPT-6 Astra (OpenAI), ChatGPT Pro mode,25November2026. New C9 proofs and source-context resolution: GPT-6 Astra (OpenAI), ChatGPT Pro mode. The completed B906 proof retains its C7 GPT-6 Astra Pro (OpenAI) credit.'
human=dict(human_names='Allen Hatcher; David Rees; Saunders Mac Lane; Daniel Quillen',human_sources='Hatcher2002; Rees1940; MacLaneAct27; Quillen1973',human_loci='Hatcher2002 Proposition3.10 pp.209–210, Theorem3B.6/Corollary3B.7 pp.275–276, Mayer–Vietoris pp.149–150 and Proposition0.17 p.15; Rees1940 through the complete internal minimal-ideal coordinates; MacLaneAct27 X §2 pp.281–282; Quillen1973 §1 Proposition2 p.92.',human_reading='Full publication metadata and exact primary-page reading scopes are in the complete comparisons. Root read the complete printed B906 dependency, all479worker-first lines, both complete target originals, all412draft lines and all414comparison lines. The separate exact-scope one-endpoint first was fully read before this integration. No fresh whole-book or whole-Rees-article reading is claimed.')
chapter='chapters/finmon_singleton_long_small_corners.tex'
after='chapters/finmon_singleton_long_acyclic_corners'
draft=B/'work_notes/c9_singleton_long_small_corners_draft.tex'
assert draft.is_file() and not (B/chapter).exists()
draft.replace(B/chapter)
records='work_notes/c9_singleton_long_small_corners_root_first.md; work_notes/c9_singleton_long_small_corners_worker_first.md; work_notes/c9_singleton_long_one_endpoint_independent_first.md; work_notes/c9_singleton_long_small_corners_comparison.md'
exposure='Root first b3c8fb422d28a6c5f1f2cbf2bc6495cf970dd2841a8b9409db01744f9f3f5666 saved21:29:50.350460UTC; worker first d879c898bd6d04d145b156f70200f9b96031d1d35ed0ed0b215354fbe4ae9bd6 saved21:34:27.762963UTC. Both preceded target-original and competing-proof reads. The stronger one-endpoint scope was first proved in the worker first, then independently re-proved by the separate child before that author read the other new proofs: SHA'+third_hash+'. Root fully checked all three at their actual distinct exposure scopes.'
checks='Root read the complete firsts, exact original390/409 records, entire final draft/comparison and the separate independent one-endpoint reproof. Checked the literal row/column group isomorphisms, finite averages, both augmented homotopies and opposite signs, actual categorical/geometric join maps, signed tensor contraction, geometric Kunneth and Mayer–Vietoris proof, both object-weight deformations, relative cup maps, exact trivial-middle suspension comparison, and all source-context evidence. No computation was performed or replayed.'
specs=[('B-00941','cor:finmon-small-corners-singleton-long','A singleton long hom-set with small corners','The finite original three-object linear category, every nonempty forward hom-set, singleton long hom-set, all three corner orders≤4 and every pair of positive degrees are retained. The exact identity functor supplies the application of the completed general theorem.'),('B-00943','cor:finmon-small-ends-singleton-long','Small endpoints in the trivial-middle singleton-long setting','The exact indexed antecedent supplies linear support, nonempty forward homsets, no reverse arrows, trivial middle, singleton long homset and endpoint orders≤4. Arbitrary adjacent homset cardinalities and all positive products are proved. The historical specification gap is retained and resolved, with prior credits and current-source evidence; the general acyclic-middle theorem remains separately stated.')]
for row,label,title,scope in specs:
 record_result(row_id=row,chapter=chapter,label=label,title=title,environment='corollary',after=after,checks=checks,credit=credit,reason='Explicit rational small-corner contractions and actual join/cover maps prove the exact consequence; the complete original general-theorem and suspension methods are retained.',faithfulness=scope,records=records,source_exposure=exposure,scope=scope,events=[('root','targeted proof check',checks),('continuation_requirements','independent re-proof',exposure),('root and separate workers','used and rechecked in this run',scope)],literature_keys=['FinArchiveTwenty','Hatcher2002','Rees1940','MacLaneAct27','Quillen1973'],**human)

label='thm:finmon-singleton-long-one-acyclic-endpoint'
record_auxiliary(label=label,title='A singleton long arrow, an acyclic middle, and one acyclic endpoint',chapter=chapter,after=after,parent_eid='E:FINMON:C:small-corners-singleton-long',credit=credit,checks=checks,records=records,scope='For an arbitrary small linear three-object category with singleton long homset, rational acyclicity of the middle and one endpoint suffices for all positive rational products to vanish. The other endpoint and both adjacent homsets are arbitrary. Both complete signed-chain and geometric join proofs are printed; an independent separate-worker proof at this exact stronger scope has also been fully read.',exposure=exposure,**human)

h,findings=read('SOURCE_FINDINGS.tsv');finding=json.loads((B/'work_notes/c9_small_ends_singleton_long_finding.json').read_text());assert set(finding)==set(h);assert not any(r['finding_id']==finding['finding_id'] for r in findings)
finding['scope']='Current target/antecedent statement-proof-check records, exact current index positions, complete printed B906 dependency and all displayed new maps. Root and workers read the scopes identified in the comparison. The physical producer and earlier unavailable package were not newly reconstructed. Now printed and integrated; no priority, new false-theorem, human-expert or computational-census claim.'
findings.append(finding);write('SOURCE_FINDINGS.tsv',h,findings)
appendix=(B/'work_notes/c9_small_ends_singleton_long_finding.tex').read_text().replace('% Candidate appendix text; no main appendix mutation.','% Historical context finding integrated after full source comparison.')
with (B/'SOURCE_FINDINGS_APPENDIX.tex').open('a') as f:f.write('\n'+appendix)

h,events=read('CHECK_EVENTS.tsv');now=datetime.now(timezone.utc).isoformat()
events.extend([
 dict(statement_id=label,date=now,who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI_C9; /root/state_and_next_proofs/four17_strong_components',type='independent re-proof',outcome='Complete statement-only independent proof at the exact one-acyclic-endpoint and arbitrary-small-category scope, saved before this author read the other new proofs, SHA'+third_hash+'. Root read and checked it fully before integration. The existing root first independently covered the two-endpoint scope; no stronger blind-root claim is made.',original_statement_id='E:FINMON:C:small-corners-singleton-long'),
 dict(statement_id='C9-SF-FINMON-004',date=now,who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI_C9; root and continuation_requirements',type='targeted proof check',outcome='Full target/check histories and exact current antecedent evidence read at the documented author scopes; explicit trivial-middle specialization and complete proofs printed. Prior November/December specification notices receive credit; present availability does not refute an earlier package-absence report.',original_statement_id='E:FINMON:C:small-ends-singleton-long')])
write('CHECK_EVENTS.tsv',h,events)

p=B/'TOME.tex';s=p.read_text();needle=r'\chapter*{New findings}';assert s.count(needle)==1;s=s.replace(needle,needle+r'''
\paragraph{A singleton long arrow and one acyclic endpoint.}
Theorem~\ref{thm:finmon-singleton-long-one-acyclic-endpoint} proves
that an acyclic middle and one acyclic endpoint suffice for every
positive rational product to vanish. The signed join-chain and
geometric join proofs both retain the actual object-partition maps.
Corollaries~\ref{cor:finmon-small-corners-singleton-long}
and~\ref{cor:finmon-small-ends-singleton-long} preserve the two
original small-corner scopes and their distinct original methods.
Finding~\ref{C9-SF-FINMON-004} resolves the inherited abbreviated
antecedent at the exact present source-index scope, with prior credits.
''',1);p.write_text(s)
with (B/'work_notes/c9_singleton_long_small_corners_comparison.md').open('a') as f:
 f.write('\n## Root final integration and exact-scope independent proof\n\n'+checks+' The new stronger theorem additionally has the separate statement-only proof in `work_notes/c9_singleton_long_one_endpoint_independent_first.md`, SHA'+third_hash+', by `/root/state_and_next_proofs/four17_strong_components`. This author did not read the other current proofs before completing it. Root read the whole proof and verified the explicit cover retractions and one-endpoint join calculation. The complete draft moved into `'+chapter+'`; the historical-context finding was integrated with it. No claim of stronger-scope independence is added to root\'s earlier two-endpoint first.\n')
