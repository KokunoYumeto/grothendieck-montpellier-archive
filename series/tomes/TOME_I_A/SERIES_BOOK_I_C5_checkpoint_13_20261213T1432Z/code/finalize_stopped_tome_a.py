#!/usr/bin/env python3
"""Finalize documentation only after the real stop, build and visual review.

No missing proof, chapter, human-source decision or independent referee is
manufactured. The complete checker remains authoritative and must fail here.
"""
from pathlib import Path
import csv,datetime,hashlib,json,subprocess,sys
R=Path(__file__).resolve().parents[1]
W=R.parents[1]
D=R/'records'
review=json.loads((D/'PROGRESS_REVIEW_05.json').read_text())
now=datetime.datetime.now(datetime.timezone.utc)
assert now>=datetime.datetime.fromisoformat(review['actual_review_at'])
assert review['consecutive_reviews_without_movement']>=2 and not review['strict_movement']
assert review['decision'].lower().startswith(('stop ','stopped '))
assert review['chapters']==review['printed_statements']==0 and not review['tome_b_opened']
build=json.loads((D/'TOME_A_STOP_BUILD_RECEIPT.json').read_text())
visual=json.loads((D/'TOME_A_STOP_VISUAL_REVIEW.json').read_text())
assert visual['all_pages_inspected'] and visual['visual_defects']==0
assert build['admitted_chapters']==build['printed_mathematical_statements']==0
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
expected_pdf_names={'TOME.pdf','TOME_WITH_HIS_TEXT.pdf'}
assert len(build['pdfs'])==len(visual['pdfs'])==2
assert {f['path'] for f in build['pdfs']}==expected_pdf_names
assert {(f['path'],f['sha256']) for f in visual['pdfs']}=={(f['path'],f['sha256']) for f in build['pdfs']}
assert build['stopped_review_sha256']==sha(D/'PROGRESS_REVIEW_05.json')
assert {(f['path'],f['sha256']) for f in visual['rendered_pages']}=={(f['path'],f['sha256']) for f in build['rendered_pages']}
assert visual['rendered_pages']
assert datetime.datetime.fromisoformat(build['created_at'])<=datetime.datetime.fromisoformat(visual['inspected_at'])<=now
assert not (W/'inputs/TOME_I_B').exists(), 'Tome B must remain unopened until finalization.'
for f in build['pdfs']:assert sha(R/f['path'])==f['sha256']
for f in visual['pdfs']:assert sha(R/f['path'])==f['sha256']
def read(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def new(rel,text):
 p=R/rel;assert not p.exists(),p;p.write_text(text);return p
def table(rel,fields):return new(rel,'\t'.join(fields)+'\n')
inv=read(R/'INVENTORY.tsv');states=read(D/'PROGRESS_REVIEW_05_ROWS.tsv')
groups=read(D/'PROGRESS_REVIEW_05_QUESTION_GROUPS.tsv')
assert len(inv)==len(states)==10440 and len(groups)==856
assert {r['row_id'] for r in inv}=={r['row_id'] for r in states}
required={x['eid'] for x in read(W/'inputs/TOME_I_A/index/ENTRIES_TOME.tsv')}
assert len(required)==8506 and required<={x['source_id'] for x in inv}
assert all(x['printed_label']=='not printed' for x in inv)
assert len(read(D/'INPUT_CHECKS.tsv'))==18317
human=json.loads((D/'HUMAN_ENTRY_CENSUS.json').read_text())
placed=sum(human['tiers'].values());assert placed+human['pending']==10440
adj=read(D/'ADJUDICATIONS.tsv')
protected={str(p.relative_to(R)):sha(p) for p in [R/'INVENTORY.tsv',D/'ADJUDICATIONS.tsv',D/'INPUT_CHECKS.tsv',D/'HUMAN_ENTRY_CENSUS.tsv']}
created=[]
for rel,fields in [
 ('CHECK_EVENTS.tsv',['statement_id','date','who','type','outcome']),
 ('LIBRARY_LINKS.tsv',['eid','library_number','tome','label','theorem_number','page']),
 ('PROVENANCE.tsv',['statement','role','names','sources','locators','new_and_whose','read','checked_by','checked_at']),
 ('LITERATURE.tsv',['identifier','authors','title','date','where_used','how_used']),
 ('QUOTE_REVIEW.tsv',['passage_start','decision','why'])]:
 created.append(table(rel,fields))
created.append(new('NOTATION.md','''# Notation at the timed stop

No mathematical chapter, statement or proof is printed. Consequently no mathematical notation has been admitted as the notation of this tome. The research proofs retain their own explicit conventions in their original records; these have not been silently standardized or merged into a nonexistent chapter. A future continuation must perform the whole-tome notation integration when it actually writes the text.
'''))
created.append(new('NEW_FINDINGS.md',f'''# Printed findings at the timed stop

There are no printed new findings and no theorem labels or proof pages in either edition. No page references can honestly be supplied. This omission remains a completion-check failure.

The research record contains {len(adj)} exact mathematical occurrences with verdicts, each with its checked scope, proof, comparison and credit in records/ADJUDICATIONS.tsv. Their existence does not mean they have been integrated into the tome. The current mathematical outcomes and the three earlier strict question decisions remain in the dated progress reviews and full proof records. No result is called unchecked merely because it is unprinted.

The full row state is records/PROGRESS_REVIEW_05_ROWS.tsv, and the inherited question groups are records/PROGRESS_REVIEW_05_QUESTION_GROUPS.tsv. These cover 10,440 reconciliation rows and 856 groups respectively. No omitted text, automatic source copy or newly inferred theorem is used to fill the missing chapter tree.
'''))
created.append(new('REFEREE.md','''# Referee state of the unfinished tome

No complete mathematical manuscript exists, so the required final whole-tome independent referee reading has not occurred. The short editorial PDFs have undergone actual compilation and visual inspection; that inspection is not a mathematical referee report.

The research records preserve the independent reconstructions, source-aware comparisons, adversarial reviews, finite programs and historical checks with their actual readers and scope. In particular, the general proper fixed-boundary proof, its source-aware adversarial audit, and the separately incomplete third statement-only reconstruction remain distinct. No incomplete attempt is called a complete independent check. No finite computation is called a certificate of an infinite theorem. No human expert review is recorded.

Outstanding objection: the provenance census, integrated full proofs, chapter admissions, printed-result checks, complete bibliographic and notation integration, two full manuscript readings and final independent referee remain unfinished. Answer: the actual progress-stop exception is invoked, with these obligations retained as unfinished rather than marked satisfied.
'''))
created.append(new('GATES.md',f'''# Whole-tome gates at the timed stop

These are unfinished-gate answers, not an admission. No chapter has been admitted, and no new theorem is printed. The main text therefore supplies no mathematical abstract, statement or finding.

| Gate | Actual state and evidence |
|---|---|
| 0: human provenance | {placed} exact placements, {human['pending']} pending; the complete census and approved source receipts retain all readers and access limits. Whole-volume gate remains unfinished. |
| 1: useful result | Research results have exact scopes in ADJUDICATIONS; no result has reached a printed chapter. The completed tome requested by the user is not supplied. |
| 2: idea | Full proof records retain the ideas and their human lineages. No integrated mathematical account has been written. |
| 3: attacked main step | Thirteen accepted strict main reconstruction groups cover 34 occurrences, with the valuation question separately one group/one occurrence. Other checks and all scope limits remain separate; no whole-tome pass follows. |
| 4: faithful statement | Each accepted research verdict has its own statement/proof comparison. The remaining inventory has no inferred verdict; no stronger printed statement is invented. |
| 5: nearest human work | Approved source packets record actual readings and searches. They do not cover the complete volume, and no universal novelty claim follows. |
| 6: usable text | The two PDFs expressly contain no mathematical theorem or proof. They are the honest text present at the stop, not a complete reference work or a mathematical submission. |
| 7: length | Zero admitted mathematical chapters. The text is short because the timed-stop exception applies, not because a summary substitutes for the requested tome. |
| 8: reader cost | No paper is posted or proposed as ready. Findings, proof pages and a substantive whole-tome abstract remain to be written. |

The source/proof checking workers are identified in their separate receipts. This gate record does not claim that the writer independently checked its own credits. The required whole-tome PROVENANCE row is unfinished; the header-only printed register does not invent a mathematical provenance claim.
'''))
created.append(new('STOP_STATE.md',f'''# Tome A stopped under the dated progress rule

Actual review: {review['actual_review_at']}. Two consecutive reviews without strict movement. Mathematical work on this tome is stopped under the explicit per-tome exception in the user's prompt; this is not a complete verdict.

The 10,440 reconciliation rows, all 8,506 required identities, 856 inherited question groups, and 18,317 historical events are retained. The review05 row and group snapshots are the final dated workflow states. A row awaiting examination is not thereby declared mathematically open. The permanent Mellin exclusion remains in force.

There are {len(adj)} adjudicated mathematical occurrences and {placed} human-provenance placements. The full census is still unfinished. Both editions are built from the actual written text: editorial material only, with zero admitted mathematical chapters or statements. The source templates, actual build logs, visual-review receipt and unchanged completion-check report distinguish typesetting success from mathematical incompleteness.

Printed-result CHECK_EVENTS, LIBRARY_LINKS, PROVENANCE, LITERATURE and QUOTE_REVIEW tables contain headers only. The research events, historical credits, human-source catalogs and full proofs remain in records. Their empty printed counterparts do not erase that work. No fictitious result, citation, page or quote is inserted to satisfy the checker.

After this folder is finalized, the run continues to Tome B. That continuation is authorized by the per-tome stop exception and does not waive the unfinished work recorded here.
'''))
with (R/'OPEN_DECISIONS.md').open('a') as f:
 f.write('\n## Actual timed-stop exception — '+now.isoformat()+'\n\nThe actual review05 records two consecutive reviews without strict movement. The specific instruction to finish the stopped tome folder with every row state and both editions, then continue to the next tome, controls this transition. It does not turn incomplete provenance or manuscript gates into passes. Header-only printed registries are retained because zero results are printed; all research evidence remains in its separate registers. The original supplied tools and every source file remain unchanged. No source corpus or earlier ZIP is copied into the deliverable.\n')
pkg=W/'inputs/TOME_I_A'
start=datetime.datetime.now(datetime.timezone.utc).isoformat()
check=subprocess.run([sys.executable,'tools/tome_done.py',str(pkg)],cwd=R,text=True,capture_output=True,timeout=55)
(D/'TOME_DONE_CHECK_AT_STOP.txt').write_text(check.stdout+check.stderr)
assert check.returncode==0 and check.stdout.rstrip().splitlines()[-1].startswith('not complete:')
assert all(sha(R/k)==v for k,v in protected.items())
counts=[{'edition':x['edition'],'pass':x['pass'],'overfull_boxes':x['overfull_boxes'],'overfull_over_2pt':x['overfull_over_2pt'],'missing_character_lines':len(x['missing_character_lines'])} for x in build['typesetting_checks']]
report='\n## Final state of Tome A after the actual timed stop\n\n'
report+=f"Review05 at {review['actual_review_at']} is the second consecutive review without strict movement. Tome A is stopped, incomplete. Every row and question group retains its exact final state in the review05 snapshots. No source or mathematical verdict is changed by this finalization.\n\n"
report+=f"The human census is {placed} placed ({human['tiers']}) and {human['pending']} pending; no tier-(c) entry exists. The mathematical register has {len(adj)} exact occurrences. Thirteen strict main proof groups cover34 occurrences, plus the separate valuation question. Zero chapters and statements are printed.\n\n"
report+='Both actual LuaLaTeX editions contain the title, rights declaration, unfinished-state notice and exact AI authorship disclosure; the reader layer adds its editorial front. Build-pass counts, before and after: '+json.dumps(counts)+'. Every rendered page was inspected: zero visual defects. The absent native OpenType loader and successful explicit Type1 fallback are disclosed in the build receipt and raw logs.\n\n'
report+='The unchanged official checker says **'+check.stdout.rstrip().splitlines()[-1]+'**. Its complete output is records/TOME_DONE_CHECK_AT_STOP.txt. Empty printed registers and missing substantive text are retained as failures. A technical PDF build is not a completed tome. No final whole-tome referee is claimed. The run proceeds to Tome B only after this finalization.\n'
with (R/'REPORT.md').open('a') as f:f.write(report)
with (R/'PROGRESS_LEDGER.md').open('a') as f:f.write(report)
receipt={'finalized_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'review':review['actual_review_at'],
 'tome_a_stopped':True,'tome_a_complete':False,'every_row_state_recorded':True,'row_count':len(states),'question_group_count':len(groups),
 'mathematical_rows':len(adj),'human_placements':placed,'human_pending':human['pending'],
 'zero_printed_chapters':True,'both_editions_built_and_visually_reviewed':True,
 'original_checker':str(pkg/'tools/tome_done.py'),'original_checker_sha256':sha(pkg/'tools/tome_done.py'),
 'checker_started_at':start,'checker_result':check.stdout.rstrip().splitlines()[-1],
 'protected_files_unchanged':protected,'created_documents':[{'path':str(p.relative_to(R)),'sha256':sha(p)} for p in created],
 'review_sha256':sha(D/'PROGRESS_REVIEW_05.json'),'row_states_sha256':sha(D/'PROGRESS_REVIEW_05_ROWS.tsv'),
 'question_groups_sha256':sha(D/'PROGRESS_REVIEW_05_QUESTION_GROUPS.tsv'),
 'build_receipt_sha256':sha(D/'TOME_A_STOP_BUILD_RECEIPT.json'),'visual_receipt_sha256':sha(D/'TOME_A_STOP_VISUAL_REVIEW.json'),
 'tome_b_opened_by_this_script':False,'next_action':'Open Tome B and begin its separate timed work period.'}
new('records/TOME_A_STOP_FINALIZATION_RECEIPT.json',json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
