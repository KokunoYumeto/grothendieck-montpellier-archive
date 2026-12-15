#!/usr/bin/env python3
"""Print the complete checked four-state theorem with its actual proof scopes."""
import json
from datetime import datetime, timezone
from c7_record_result import B, record_result
source=json.loads((B.parents[1]/'inputs/TOME_VI_B/index/LIBRARY_UNITS.jsonl').read_text().splitlines()[501])
assert source['id']=='E:FINMON:C:five-row-six-outside-four-state-cones'
chapter='chapters/finmon_five_row_six_outside_four_state.tex'
p=B/chapter
s=p.read_text(); marker='\\paragraph{Proof chronology and comparison.}'
assert marker in s
p.write_text(s.split(marker)[0].rstrip()+'\n')
now=datetime.now(timezone.utc).isoformat()
r=B/'work_notes/c7_b764_partial_root_review.md'
with r.open('a') as f:
 f.write('\n\n## Complete root proof and original comparison — '+now+'\n\nRoot has now read the complete statement-first assembly, all five new Rees/left-zero branch notes, all three residual C++ source files and their exact retained results. The actual ideal and quotient maps, projective comparisons, syzygies, modular determinant bounds and core-pairing tests were checked at their stated scopes. The last three branch notes were read in full before this entry. Root then read the complete postcomparison note and the full original JSON record at line 502, including every proof paragraph and metadata field. The printed producer proof and its full C7 companion checks were read in the earlier recorded review; the final tail was reread and its operational chronology removed from the mathematical chapter, retained in these records. The independent reproof was complete before the separate worker opened the target proof. Root is a source-exposed proof reviewer, not a second blind author. The 25,161 residual instances and 3,888 rank-one spaces are fresh checks by the statement-first workers; root read their code/results without rerunning them. The original large source/action/cup census was neither replayed nor used as a new certificate. The exact four-state theorem is proved.\n')
record_result(
 row_id='B-00764', chapter=chapter,label='thm:finmon-five-row-six-outside-four-state',
 title='Five-row sixteen-element monoids exclude four-state cones',environment='theorem',
 after='chapters/finmon_right_zero_six_small_sources',
 checks='Complete joint statement-first Rees-ideal proof saved before either independent author opened the target or producer proof; complete later original/producer comparison by brief_review. Root read and checked the full assembly, every branch, all three residual C++ sources/results, the full original JSON proof and the complete printed structural proof and C7 dependencies. Three definition-only residues cover 25,161 instances and 3,888 rank-one balanced spaces, all with zero core pairing. Historical large censuses were not replayed.',
 credit='Original assertion: GPT-6 Astra (OpenAI), AI-authored FINMON archive. Printed structural completion and targeted checks: the credited C6/C7 workers and root. Complete separate statement-first proof: GPT-6 Astra Pro (OpenAI), /root/brief_review and /root/frontier. Root full proof/code/source review: GPT-6 Astra Pro (OpenAI). Reasoning effort is not exposed by the runtime. No human expert review or novelty claim.',
 reason='The complete independent proof classifies the literal nonconstant-core submonoid through its actual minimal ideal, retains every constant-core actor and the kernel of Ae to the row augmentation, and proves all required integral quotient or retract maps. Explicit syzygies and three exact finite residual checks exclude the required Tor pattern with nonzero core pairing. The printed structural proof supplies the complete natural cycle comparison and explicit cup primitive or order-21 retraction contradiction.',
 faithfulness='The original five-by-two rectangular minimal band, exactly six outside elements and exactly four states are retained. The complete proof derives connectedness and constant band action instead of adding them. The conclusion excludes the actual specified act collage having CP2 homotopy type. Quotients are used only through the maps and degree ranges proved for them.',
 records='; '.join(['work_notes/c7_b764_complete_statement_first_reproof.md','work_notes/c7_b764_statement_first_postcomparison.md','work_notes/c7_b764_complete_classification_review.md','work_notes/c7_b764_partial_root_review.md','work_notes/c7_four_state_independent.md','work_notes/c7_four_state_dependency_check.md','work_notes/c7_four_state_original_source_comparison.md']),
 human_names='Daniel Quillen; Saunders Mac Lane; Allen Hatcher; Pavel Etingof and coauthors, through the exact proved homotopy and algebra prerequisites',
 human_sources='Quillen1973; MacLaneAct27; Hatcher2002; EtingofEtAl2011',
 human_loci='Quillen Theorem A p.93; Mac Lane X section2 pp.281–283; Hatcher sections1.3 and3.2 and Theorem3.19 p.220; Etingof et al. finite-dimensional algebra results through the proved prerequisites.',
 human_reading='Previously recorded primary-source loci adopted through explicit proved prerequisites. Root freshly checked the full finite-target three-by-five transfer proof and all recorded algebra/compression dependencies. No new whole-human-source reading claimed.',
 source_exposure='The joint complete independent proof was saved at07:12:41 UTC before either author opened the target or structural producer. Brief_review read the full original and producer afterward; frontier retained its closed-source scope. Root had prior producer/dependency exposure and is credited as a full targeted reviewer. The earlier incomplete C6 independent frontier remains identified as incomplete at its original time.',
 scope=source['statement'],original_statement=source['statement'],
 events=[('/root/brief_review and /root/frontier','independent re-proof','Complete joint exact-statement proof before original/producer exposure, all branches and actual maps, including three fresh definition-only one-arrow residues.'),('/root/brief_review','targeted proof check','Full later original and structural producer comparison; exact scope and constructions agree, historical censuses not replayed.'),('/root/frontier','targeted proof check','Read complete joint proof, remaining branch notes and all three residual programs without target/producer exposure; full scope recorded separately.'),('root','targeted proof check','Full assembly, branch proofs, code/results, original JSON proof and printed structural proof checked; exact maps and rational-rank bounds retained. No fresh rerun of already checked computations.')],
 literature_keys=['FinArchiveTwenty','Quillen1973','MacLaneAct27','Hatcher2002','EtingofEtAl2011'],
 source_tier_basis='Complete separate statement-first reproof, full later source comparison, full root structural proof and dependency check, and exact residual calculations at disclosed scopes.'
)
