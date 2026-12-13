from pathlib import Path
import csv, json, hashlib, shutil, zipfile, datetime, re

ROOT=Path('/tmp/SERIES_BOOK_VI/deliverables/SERIES_BOOK_VI')
B=ROOT/'TOME_VI_B'
HERE=Path('/tmp/SERIES_BOOK_VI')
CWD=Path('/workspace/scratch/09f3b1492ff9')
REC=B/'records/recovery_20261210'
now=datetime.datetime.now(datetime.timezone.utc)
stamp=now.isoformat()
assert not (HERE/'SERIES_BOOK_VI_checkpoint_08.zip').exists(), 'immutable checkpoint already exists'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def put(p,s):
 p.parent.mkdir(parents=True,exist_ok=True)
 p.write_text(s,encoding='utf-8')
def js(p,v): put(p,json.dumps(v,ensure_ascii=False,indent=2)+'\n')
def rows(name):
 with (B/name).open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
cp=HERE/'SERIES_BOOK_VI_checkpoint_07.zip'
assert sha(cp)=='11aa79a587c7f492f3d3a03d40b121d1767994603f47b5510b6544d9cdc0dfe2'
pdfs={}
with zipfile.ZipFile(cp) as z:
 for n in ['TOME.pdf','TOME_WITH_HIS_TEXT.pdf']:
  p=B/n
  prior=[x for x in z.namelist() if x.endswith('/TOME_VI_B/'+n)]
  assert len(prior)==1
  assert hashlib.sha256(z.read(prior[0])).hexdigest()==sha(p)
  pdfs[n]={'sha256':sha(p),'bytes':p.stat().st_size,'scope':'exact admitted checkpoint07 PDF; post-checkpoint07 integrations not yet reconstructed','pages':140 if n=='TOME.pdf' else 141}
manifest=[]; excluded=[]
def copy_authored(source,dest):
 for p in sorted(source.rglob('*')):
  if p.is_symlink():
   excluded.append({'path':str(p),'reason':'symlink to nonpersistent source/runtime cache; not followed'})
   continue
  if not p.is_file():continue
  rel=p.relative_to(source)
  reason=None
  if '__pycache__' in p.parts or p.suffix in ['.pyc','.zip']:reason='cache or earlier archive'
  elif 'source_inspection' in p.parts and (p.suffix=='.pdf' or (p.suffix=='.png' and not any(x in p.stem for x in ['bottom','crop','detail']))):reason='unchanged human source or full source page'
  elif p.suffix=='.pdf' and 'primary' in str(rel).lower():reason='downloaded human primary text'
  if reason:
   excluded.append({'path':str(p),'reason':reason});continue
  q=dest/rel;q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
  assert sha(p)==sha(q)
  manifest.append({'source':str(p),'saved':str(q.relative_to(ROOT)),'bytes':q.stat().st_size,'sha256':sha(q)})
copy_authored(CWD/'work',REC/'surviving_work')
copy_authored(HERE/'recovery_after_outage',REC/'agents')
snap=CWD/'recovery_after_outage/ROOT_SESSION_SNAPSHOT.json'
shutil.copy2(snap,REC/snap.name)
assert sha(snap)==sha(REC/snap.name)
js(REC/'SURVIVING_WORK_COPY_MANIFEST.json',manifest)
js(REC/'EXCLUDED_INPUTS_AND_CACHES.json',excluded)
shutil.copy2(__file__,B/'code/build_checkpoint08_recovery.py')
inv=rows('INVENTORY.tsv'); tiers=rows('SOURCE_TIERS.tsv')
original=[r for r in inv if r['source']=='index']
dec=[r for r in original if r['status'] and not r['status'].startswith('open')]
op=[r for r in original if r['status'].startswith('open')]
assert len(original)==4623 and len(dec)==87 and len(op)==1 and len(tiers)==128
counts={k:sum(r['tier']==k for r in tiers) for k in ['a','b','c','d']}
assert counts=={'a':11,'b':0,'c':0,'d':117}
post=[
 ('E:DER_LOCALIZERS:A345','5.44','thm:arithmetic-reversible-decomposition','Corrected decomposition in the ordered class of reversible fundamental localizers; the unqualified fundamental join fails for the total localizer.'),
 ('E:DER_LOCALIZERS:A346','5.45','thm:single-accessible-primary-normal-form','Single accessible primary normal form and ordinary-null finite-loop witness equivalence; existence remains undecided.'),
 ('E:DER_EDITORS_ANSWERS:I.10','2.21','prop:editorial-presheaf-cofinality','Exact presheaf cofinality at the opposite comma convention.'),
 ('E:DER_EDITORS_ANSWERS:I.9','2.22','prop:editorial-reference-indices','Correct reference indices and typed adjunctions.'),
 ('E:GALOIS:B.3','2.23 and 2.24','lemma and theorem in relative locally constant descent','Complete relative Theorem A at the fixed derivator scope.'),
 ('E:DER_EDITORS_ANSWERS:I.7','2.24','relative locally constant descent','The original four clauses were checked separately before the outage.'),
 ('E:DER_EDITORS_ANSWERS:I.11','2.25','prop:editorial-product-square','Product-comma contraction; extremal objects need not exist in the comma category.'),
 ('E:DER_EDITORS_ANSWERS:I.12','routine registry','prop:editorial-presheaf-cofinality','Opposite cofinality with all three original clauses.'),
 ('E:DER_EDITORS_ANSWERS:I.13','routine registry','smooth-proper-universal-base-change','The fibre criterion applies to base coefficients, with the exact mate argument; arbitrary coefficient extension is false.'),
 ('E:DER_EDITORS_ANSWERS:I.14','routine registry','derivator-fibration-base-change','Twisted-arrow opfibrations and cofinality; the unqualified fibration assertion has the arrow-category counterexample.')]
js(REC/'POST_CP07_ADJUDICATIONS_RECONSTRUCTION_REGISTER.json',{'recorded_at':stamp,'status':'historical decisions recovered from conversation, surviving proof packets and continuity document; central re-integration and source recheck pending','historical_original_decisions':97,'historical_original_open':1,'historical_numbered_statements':137,'entries':[dict(zip(['source_id','historical_number','component','scope'],r)) for r in post]})
historical={'review_number':4,'historical_at_utc':'2026-12-10T06:47:19.765723+00:00','reconstructed_at_utc':stamp,'record_type':'reconstructed historical record; original JSON and original row snapshot were lost with temporary filesystem','evidence':'continuity Google Doc, root conversation and surviving agents packets','original_exact_decisions':97,'original_open':1,'original_status_movements':[r[0] for r in post],'movement':True,'consecutive_no_movement':0,'next_review_scheduled_at_utc':'2026-12-10T07:46:00+00:00'}
js(B/'records/PROGRESS_REVIEW_04_RECONSTRUCTED.json',historical)
review5=None
if now>=datetime.datetime(2026,12,10,7,46,tzinfo=datetime.timezone.utc):
 review5={'review_number':5,'at_utc':stamp,'scheduled_at_utc':'2026-12-10T07:46:00+00:00','active_tome':'TOME_VI_B','movement':False,'consecutive_no_movement':1,'comparison':'Against the actual historical review04 state; restoring prior decisions is not new movement. No original-row decision, newly admitted whole chapter, or strictly smaller main-question gate has been established since review04.','current_materialized_original_decisions':87,'current_materialized_original_open':1,'prior_adjudications_pending_materialized_reconstruction':10,'historical_original_decisions':97,'historical_original_open':1,'all_current_materialized_rows_recorded':len(inv),'row_state_snapshot':'records/PROGRESS_REVIEW_05_ROW_STATES.tsv','main_gate_record':'records/recovery_20261210/MAIN_QUESTION_GATES_AT_RECOVERY.md','next_review_scheduled_at_utc':'2026-12-10T08:46:00+00:00','decision':'Continue Tome B. One no-movement review is not a stop.'}
 js(B/'records/PROGRESS_REVIEW_05.json',review5)
 shutil.copy2(B/'INVENTORY.tsv',B/'records/PROGRESS_REVIEW_05_ROW_STATES.tsv')
put(REC/'MAIN_QUESTION_GATES_AT_RECOVERY.md',r'''# Main-question gates at recovery

No recovered or new side calculation is counted as movement at review 05.

The existence gate remains the exact primary nullification witness established before the outage. In particular, no example with the required zero intersection with finite spectra is proved. The Moore connected-cover construction has nonzero stable maps to a finite spectrum, so it does not belong to the previously suggested dual-vanishing localizing class. A map to a finite spectrum does not prove that the localizing class contains a finite spectrum.

For the ordinary free bifibration comparison, the prior two-connectivity theorem is retained as an already established result. The Hopf construction supplies an integral class \(\Gamma\) and the criterion that its vanishing controls injectivity of the relevant \(\pi_3\)-map. Its value on the free total category is not known. The explicit cycle in the auxiliary central-extension category has not been lifted to the free category. Finite probes cannot decide this global class.

The editorial entries I15 and I16 still lack their exact historical antecedents. Typing nearby manuscript variants does not decide those entries. Their original status stays unadjudicated.
''')
incident={'at_utc':'2026-12-10T06:30:34–06:31:30Z','recorded_again_at_utc':stamp,'event':'An agent globally inspected ZIP member-name lists and displayed 50 Tome A member names. No Tome A member contents were read, unpacked or used, according to the agent report. The user was informed before the outage.','prior_incident_record_sha256':'d6ebfc406cfdd7b5e0269159e804774d29e12eae0398260dffe3fa8a36cb362d','original_record_status':'lost with /tmp; this is a reconstruction from conversation, not the old bytes','restriction':'Do not inspect Tome A archive or contents until the permitted transition. No names from that listing are reproduced.'}
js(REC/'TOME_A_FILENAME_INCIDENT_RECONSTRUCTED.json',incident)
save07={'checkpoint':7,'saved_at_utc':'2026-12-10T06:07:51.505256+00:00','reconstructed_at_utc':stamp,'zip':{'sha256':'11aa79a587c7f492f3d3a03d40b121d1767994603f47b5510b6544d9cdc0dfe2','library_file_id':'libfile_c85050d2a09881918021578c2d541095','drive_file_id':'1BNWIgESaiVm7Fm2ZubEbd8VpgjjvZWMy'},'out':{'sha256':'0dba60eb5d1d04b0b4789e87ada98776e0cfeebfc8426e63a5936032827c8746','library_file_id':'libfile_8d3d9ff1e2c0819194df8f69e57707e5','drive_file_id':'1QyYqXYg6xtlw8Ej2zBHAFdlrIydomycj'},'basis':'historical successful save plus actual rematerialization and SHA256 verification after outage; complete rematerialization receipts included'}
js(ROOT/'CHECKPOINT_07_SAVE_RECEIPTS.json',save07)
put(REC/'RECOVERED_FROM_AGENTS.md',f'''# Recovered work after the temporary-filesystem loss

Recorded at {stamp}. This is the consolidated recovery index required by the prompt.

The complete immutable checkpoint07 was rematerialized and verified by its SHA256. Its central manuscript, records and both PDFs were extracted exactly. An attempted extraction onto the full workspace volume failed; it was repeated successfully on the separate temporary filesystem. No unrelated project was deleted or modified.

The editorial agent recovered 65 surviving files byte-for-byte, reconstructed the complete Hopf argument and its distinct-review record, and recorded the lost I15/I16 notes. The free-fibre agent recovered 16 surviving files byte-for-byte and reconstructed its additional Hopf proofs, finite-probe observations and a fresh arithmetic check of the thirteen-term cycle. The supplementary agent recovered 102 surviving files byte-for-byte, wrote the connected-cover and nullity work in progress, and reconstructed the A345/A346 revisions from author version one and the remembered root corrections. Reconstructed revisions carry new hashes, not the hashes of lost files.

All source directories and per-file hashes are in SURVIVING_WORK_COPY_MANIFEST.json and the agents' own manifests. The native continuity document is saved both as its raw structured response and with its text-run line breaks preserved. ROOT_SESSION_SNAPSHOT.json is an additional conversation-state capture, not a replacement for the manuscript or for that document.

The 137-statement pre-outage central integration and its 159/160-page PDFs were lost. Their historical hashes are evidence of former builds only. This checkpoint carries the exact admitted 128-statement, 140/141-page checkpoint07 PDFs plus the complete recovered authored work. The nine numbered additions and ten original adjudications must be re-integrated and checked against their sources before the reconstructed PDFs are admitted.

The three obstruction arguments, Hopf class, finite probes and new connected-cover arguments remain work in progress. None settles the primary existence question. The current manuscripts and inventories are explicitly incomplete. Reconstructing them does not count as new mathematical movement.
''')
put(B/'RECOVERED_FROM_AGENTS.md',(REC/'RECOVERED_FROM_AGENTS.md').read_text())
put(ROOT/'RECOVERED_FROM_AGENTS.md',(REC/'RECOVERED_FROM_AGENTS.md').read_text())
out=f'''# SERIES_BOOK_VI — checkpoint 08

Prepared at {stamp}. Tome B remains INCOMPLETE. Work continues.

## Current complete working snapshot

This ZIP contains the complete restored manuscript, both exact checkpoint07 PDFs, all current records, all surviving authored work after checkpoint07, the agents' recovery notes and the full native continuity document written during the environment interruption. It is not an extract or a replacement summary. The central 137-statement integration and its newer PDFs were lost; reconstruction is pending. The actual packaged PDFs have 128 numbered statements and 140/141 pages. Their bytes were compared directly with the immutable checkpoint07 ZIP.

The current materialized inventory has {len(inv)} rows, including 4,623 original index entries. It records 87 exact original decisions and one original open gate. The historical post-checkpoint07 state had 97 decisions and one open gate, 137 numbered statements, and 14 routine registry entries. The ten original adjudications below are preserved in the recovery register and proof packets; this message does not pretend that they have already been restored into the central inventory. The current routine registry has 11 entries. The completion checker last ran before the outage and reported `not complete: 7 problems`; it has not been rerun while the original source directory is being recovered.

## Incoming telegrams

The incoming folder was listed for this checkpoint and was empty. No new numbered message was taken in. The actual connector response is in records/TELEGRAM_CP08.json.

## Mathematical decisions since checkpoint07

'''
for eid,num,label,scope in post:out+=f'- `{eid}`: {scope} Historical printed location: {num}.\n'
out+=r'''
These decisions were made before the interruption. They are being reconstructed, not counted a second time. The two additional numbered statements 4.21 and 4.22 establish the connectivity input and two-connectivity of the ordinary free total category; they do not decide the original existence problem.

## Corrections, tests and unresolved points

The join in A345 is proved in the ordered class of reversible fundamental localizers. If read as a join among all fundamental localizers, the total localizer is a counterexample: its rational and primary components preserve \(\pi_0\), whereas the total localizer contains \(\varnothing\to e\). A346 is an equivalence of existence criteria, not an existence proof.

For I11, the product-comma category is contractible by the initial/final product calculation; it need not itself have an extremal object. The fork-times-opposite example tests that boundary. For I13, the base-coefficient restriction is essential; the arrow-category example disproves extension to arbitrary coefficients. For I14, the twisted-arrow projections are opfibrations with the stated comma properties; the arrow-category example refutes the unqualified fibration assertion.

The Hopf work constructs an integral cocycle, a central-extension model and an explicit thirteen-term cycle with evaluation one in that auxiliary model. The arithmetic boundary and evaluation were checked again after recovery. Its evaluation on the ordinary free total category remains unknown; no lift of the cycle is asserted. Finite-modulus probes remain finite observations. The separate three-obstruction packet records why finite Goodwillie stages and universal phantom maps do not supply the missing nullification witness. The Moore connected-cover argument gives a nonzero stable map to a finite spectrum; it neither proves that a finite spectrum belongs to the generated localizing class nor settles the required zero-finite-intersection condition.

The possible supplied Higher Topos Theory wording anomaly remains distinguished from the published edition. A reading flag is also needed for the unqualified unstable contractibility wording in the published harmonic-localization proposition; the source text and the simply-connected boundary must be checked at the precise published locus before any correction is admitted. No source-access or proof claim is inferred from an unavailable primary text.

The Tome A member-name-list incident is recorded explicitly. An agent displayed names before the permitted transition; no member contents were read or used according to its report. No further inspection of Tome A has occurred during recovery.

## Human-source test

For the actual 128 numbered statements packaged here, SOURCE_TIERS.tsv records tier (a): 11, tier (b): 0, tier (c): 0, tier (d): 117. There is no tier-(c) entry and thus no tier-(c) search ledger to report. No tier-(c) entry is stated in a human text held or accessible, since that tier is empty. No entry's human provenance rests on AI material: inherited AI drafts and our deductions retain separate credits. Source access, mathematical origin, faithfulness, AI checking and human expert review remain separate fields. The pre-outage 137-statement census was (a): 13, (b): 0, (c): 0, (d): 124; that is historical and is not substituted for the currently packaged census. Inclusion of work in progress is not admission, and no whole-volume human expert review is claimed.

## What could move an open item

The exact handwritten or editorial antecedents for the answers I15 and I16 would permit their literal statements to be identified. In particular, a legible source for the relevant manuscript pages 97–100 and the precise variants of Der 3 would be useful; nearby typing checks do not establish the missing assertions. For the primary existence problem, a proof of the zero intersection with finite spectra for a concrete proposed localizing class, together with the exact ordinary-null witness, would move the gate. For the free-category route, a global evaluation or a primitive of the integral class on the free total category would move the dimension-three test. These observations do not suspend the work.

## Progress review and continuation

The historical review04 at 06:47:19 UTC recorded ten original movements and no-movement streak zero. Its lost JSON has been reconstructed explicitly from continuity evidence. Recovery, packaging, source access and side calculations are not counted as movement. The next review uses that historical state, not the older materialized checkpoint07 state, as its baseline. Tome B is still active; Tome A's mathematical contents remain outside the permitted scope.

The scheduled checkpoint08 slot was due at 06:52:51 UTC and was delayed by the environment interruption and restoration. This is that delayed full checkpoint. Its actual successful save time will determine the next forty-five-minute slot. Earlier checkpoints, attached inputs, unchanged downloaded human sources, runtime dependencies and caches are excluded. Every included authored file is retained in full.
'''
if review5:out+=f'\nReview05 was actually performed at {stamp}: no new qualifying movement; consecutive no-movement count 1. Continue Tome B. Review06 is due at 08:46 UTC.\n'
out=out.replace('\\\\(','\\(').replace('\\\\)','\\)').replace('\\\\pi','\\pi').replace('\\\\varnothing','\\varnothing').replace('\\\\to','\\to')
name='SERIES_BOOK_VI_checkpoint_08_out.md'
put(ROOT/name,out)
put(HERE/name,out)
old=(B/'REPORT.md').read_text()
put(B/'records/REPORT_AT_RESTORED_CP07.md',old)
put(B/'REPORT.md','INCOMPLETE\n\n'+out+'\n## Earlier checkpoint07 report\n\n'+old)
with (B/'OPEN_DECISIONS.md').open('a') as f:f.write('\n\n## Recovery after interruption — '+stamp+'\n\n'+(REC/'RECOVERED_FROM_AGENTS.md').read_text()+'\nThe recovered original source directory is not yet rematerialized. Generated checkpoint07 was recovered from Library, not confused with an initially available attachment. The Tome A filename-list incident is recorded in records/recovery_20261210/TOME_A_FILENAME_INCIDENT_RECONSTRUCTED.json.\n')
for ledger in [ROOT/'PROGRESS_LEDGER.md',B/'PROGRESS_LEDGER.md']:
 with ledger.open('a') as f:
  f.write('\n\n## Checkpoint08 recovery — '+stamp+'\n\nComplete current work saved. Central PDFs are the exact checkpoint07 editions; nine numbered additions and ten prior adjudications await materialized reconstruction. No restoration is mathematical movement. Review04 historical movement is retained.\n')
  if review5:f.write('\nFormal review05: no qualifying movement since historical review04; no-movement streak 1. Continue Tome B. Next review 08:46 UTC. Current row states and exact main gates are recorded.\n')
js(B/'records/CHECKPOINT_08_RECOVERY_VALIDATION.json',{'prepared_at_utc':stamp,'checkpoint07_zip_sha256':sha(cp),'pdfs':pdfs,'current_inventory_rows':len(inv),'original_index_rows':len(original),'exact_original_decisions':len(dec),'exact_original_open':len(op),'numbered_statements':len(tiers),'tier_counts':counts,'authored_files_copied':len(manifest),'inputs_excluded':len(excluded),'source_reconstruction_pending':True,'post_checkpoint07_central_integration_pending':True,'formal_review05':review5,'checker_last_historical_result':'not complete: 7 problems','whole_tome_admission':False})
target=HERE/'SERIES_BOOK_VI_checkpoint_08.zip'
filelist=[]
with zipfile.ZipFile(target,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for p in sorted(ROOT.rglob('*')):
  if not p.is_file() or p.is_symlink():continue
  rel=p.relative_to(ROOT)
  if p.suffix=='.zip' or '__pycache__' in p.parts or p.suffix=='.pyc':continue
  if re.fullmatch(r'SERIES_BOOK_VI_checkpoint_\d+_out\.md',p.name) and p.name!=name:continue
  assert 'TOME_VI_A' not in rel.parts
  z.write(p,str(Path('SERIES_BOOK_VI')/rel));filelist.append(str(rel))
with zipfile.ZipFile(target) as z:
 assert z.testzip() is None
 assert len(z.namelist())==len(filelist)
 for n,v in pdfs.items():assert hashlib.sha256(z.read('SERIES_BOOK_VI/TOME_VI_B/'+n)).hexdigest()==v['sha256']
assert (ROOT/name).read_bytes()==(HERE/name).read_bytes()
result={'zip':str(target),'bytes':target.stat().st_size,'sha256':sha(target),'files':len(filelist),'out':str(HERE/name),'out_sha256':sha(HERE/name),'review5_performed':bool(review5),'pdfs':pdfs,'authored_files_copied':len(manifest)}
js(HERE/'CHECKPOINT_08_LOCAL_BUILD_RECEIPT.json',result)
print(json.dumps(result,indent=2))
