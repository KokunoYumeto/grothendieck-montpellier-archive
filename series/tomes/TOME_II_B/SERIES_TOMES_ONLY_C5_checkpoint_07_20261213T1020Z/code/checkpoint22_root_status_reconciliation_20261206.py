"""Record current physical state without relabelling memory reviews as file reads."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json, re

root=Path(__file__).resolve().parents[1]
now=datetime.now(timezone.utc).isoformat()
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def write_new(path,text):
    with path.open('x') as out:out.write(text)
def dump_new(path,obj):write_new(path,json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
masters={}
rows=[]
for name in ['INVENTORY.tsv','CHECK_EVENTS.tsv']:
    p=root/name
    with p.open(newline='') as f:actual=list(csv.DictReader(f,delimiter='\t'))
    masters[name]={'rows':len(actual),'sha256':sha(p)}
    if name=='INVENTORY.tsv':rows=actual
assert masters=={
 'INVENTORY.tsv':{'rows':9753,'sha256':'f01ea771f4230bced0ba7c46b115e1980e1ba91147eb1366f76c2e36f90c9d87'},
 'CHECK_EVENTS.tsv':{'rows':18647,'sha256':'ea902d12d87749f467a59d175f265a89e9529ef08367a99659587d026e7fde8e'}}
snapshot=root/'records/CHECKPOINT22_CURRENT_ALL_ROW_STATES_20261206.tsv'
fields=['row_id','source','source_id','kind','place','printed_label','status']
with snapshot.open('x',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader()
    for row in rows:w.writerow({k:row.get(k,'') for k in fields})
editions={}
for stem,pages,expected in [
 ('TOME',480,'5386d26bc92289ca3fd493ec0be686bbd3c58f9f0e731bd682e08156cb6ce7fd'),
 ('TOME_WITH_HIS_TEXT',485,'7fba25b226db05fd43996d33448a546705d98441384d0ab60716105a43d0bd90')]:
    pdf=root/(stem+'.pdf');log=root/(stem+'.log');text=log.read_text(errors='replace')
    boxes=[float(x) for x in re.findall(r'Overfull \\hbox \(([\d.]+)pt too wide\)',text)]
    assert sha(pdf)==expected
    assert re.findall(r'Output written on .*?\((\d+) pages',text)==[str(pages)]
    data={'pages':pages,'pdf_sha256':expected,'log_sha256':sha(log),
      'horizontal_overflows_above_2pt':sum(x>2 for x in boxes),
      'small_horizontal_overflows':boxes,'vertical_overflows':len(re.findall(r'Overfull \\vbox',text)),
      'missing_characters':len(re.findall('Missing character:',text)),
      'unresolved_references':len(re.findall(r'(?:undefined references|undefined citations|Reference .* undefined|Citation .* undefined)',text))}
    assert not any(data[k] for k in ['horizontal_overflows_above_2pt','vertical_overflows','missing_characters','unresolved_references'])
    editions[stem]=data
state={'actual_physical_census_utc':now,'checkpoint':22,'completion_status':'INCOMPLETE',
 'chapters_admitted':[1,2,3],'sole_active_chapter':4,'masters':masters,
 'all_row_state_snapshot':str(snapshot.relative_to(root)),'all_row_snapshot_sha256':sha(snapshot),
 'master_changes_since_retained_review21':0,'new_master_admissions':0,
 'restoration_receipt':'records/CHECKPOINT21_SECOND_ACTUAL_RESTORATION_20261206.json',
 'restoration_receipt_sha256':sha(root/'records/CHECKPOINT21_SECOND_ACTUAL_RESTORATION_20261206.json'),
 'memory_physical_merge_receipt':'records/SECOND_OUTAGE_STAGING_MERGE_20261206.json',
 'memory_reviews_preserved':[22,23],'memory_reviews_are_not_backdated_physical_censuses':True,
 'last_review':23,'consecutive_no_movement_reviews':0,'next_review_due_utc':'2026-12-06T13:15:00Z',
 'editions':editions,'new_build_claimed':False,
 'current_pdf_acceptance':'records/layout/ch04_post20_spacing_final_20261206/ACTUAL_VISUAL_REVIEW.json',
 'additional_actual_visual_inspection':{'sheets':['records/layout/ch04_post20_spacing_final_20261206/TOME_01.png','records/layout/ch04_post20_spacing_final_20261206/TOME_WITH_HIS_TEXT_01.png'],
  'main_physical_pages':[321,323,417,424,426,429],'reader_physical_pages':[326,328,422,429,431,434],
  'observation':'Root displayed both exact retained contact sheets again: no clipping, collisions or missing glyphs. Prior full focused-sample acceptance applies by exact PDF identity. No claim to newly inspect every page.'},
 'latest_durable_checkpoint_before_this_save':21,'checkpoint22_already_saved':False}
dump_new(root/'records/CHECKPOINT22_CURRENT_PHYSICAL_STATE_20261206.json',state)

loss='''# Current physical state and reconstruction boundary after the second outage

The exact checkpoint21 archive was restored and every original logical file verified at 2026-12-06T12:44:03.568167+00:00. Its archive SHA256 is d033927951f730c5f59eb74025b28303035a9b1e2cad6d8f19baf63dcf5af794. The receipt is records/CHECKPOINT21_SECOND_ACTUAL_RESTORATION_20261206.json. This restores 5,113 nonempty ordinary files and 56 original empties, including 2,438 historical files. The archive and earlier saved checkpoints remain unchanged.

The 78 root memory payloads and available worker records were subsequently materialized with exact readback checks. The guarded staging merge at 12:47:34.901735 UTC retained 173 files, 172 new and one identical. Its receipt is records/SECOND_OUTAGE_STAGING_MERGE_20261206.json. Later independent derivations and controls are physical files in their own records folders. They are included in the new full checkpoint, not substituted for the complete tome tree.

There was no completed, independently verified or saved checkpoint22 before this construction. The old partial archive, frozen input snapshot, local TeX runtime and post-checkpoint21 production files in volatile storage were lost. The accepted 501/506-page PDFs and their former hashes are historical observations only. The current PDFs are the exact accepted checkpoint21 480/485-page editions. No new build or restoration of the later PDFs is claimed.

The post-checkpoint21 intrinsic-projector, rational weighted-envelope, general Picard-Albanese, unscaled C.4b and curve-inverse public integrations must be reconstructed under new version identities. Old hashes do not establish recovered bytes. The exact S1 application/review code and available generator/validator literals survive; the old complete plan, actual event payload and several production builders do not. They must be regenerated with new timestamps and guards. The old 53-decision scripts, their revisions and the complete six-source scope audit are physically retained, but no current master placement has been applied from them.

The factorial-localization two-method proof, controls and public candidate; corner, support, duality and endpoint derivations; Lefschetz-locus and six-dimensional public candidates and separate reproofs; and current S2 refinements are retained as authored records. Their source/production/master gates remain explicit. Seven strict-prefix diagnostic outputs were deterministically reconstructed from retained exact data and matched their original hashes; this restoration is not relabelled as a new numerical inertia execution. Missing worker manifest versions and one free-pair note remain explicitly listed as missing in the current worker manifest.

The master inventory and check-event files are exactly unchanged from the retained review21 identities. Every current row has been physically reread at the new timestamp in CHECKPOINT22_CURRENT_PHYSICAL_STATE_20261206.json. Memory reviews22/23 retain their actual observation times and their original no-physical-read qualification. Earlier review19--21 exact JSON payloads not present in the restored tree are not fabricated; their known chronology and last census are preserved through the retained review22/23 objects.

Neither restoration, packaging, layout checks nor classical re-derivations are counted as new mathematical progress. The new accepted strict-to-boundary weight-three reduction is a genuine smaller gate for the existing S2 problem. The strict unrestricted-prefix initialization theorem remains open. Work continues on Chapter4; later chapters have not been opened for drafting.
'''
write_new(root/'records/SECOND_OUTAGE_RECONSTRUCTION_BOUNDARIES_20261206.md',loss)

report=root/'REPORT.md';old=report.read_text();assert old.startswith('INCOMPLETE\n')
write_new(root/'records/history/CHECKPOINT21_REPORT_BEFORE_CURRENT_RECONCILIATION_20261206.md',old)
current=f'''## Current state at {now}

The tome remains INCOMPLETE. Chapters1--3 are admitted at their recorded scopes; Chapter4 is the sole active chapter. The current physical inventory has 9,753 rows and CHECK_EVENTS.tsv has 18,647 rows. All rows were reread for records/CHECKPOINT22_CURRENT_ALL_ROW_STATES_20261206.tsv. Their master hashes are unchanged; no new source-row admission is implied by the later proof records.

The supplied PDFs are the exact accepted 480-page main and 485-page reader editions. The current log reread finds zero horizontal overflows above2pt, zero vertical overflows, zero missing characters and zero unresolved references in each. Eight/nine remaining horizontal overflows are all at most1.93858pt. Root again viewed two retained contact sheets, twelve pages in total; the earlier full focused-sample acceptance remains bound to the exact PDF hashes. No new build is claimed. The later historical 501/506-page output was not preserved and is not supplied as current.

The effective-weight-three S2 boundary-initialization gate now reduces to strict-prefix initialization, by an exact first-annihilator factor deletion. The separate statement-only reproof and root exact exterior control pass at the stated scalar inputs. The unrestricted strict-prefix theorem and full S2 remain OPEN. The finite compact-cone spectral-bound reduction, complete ordinary factorial-localization proof and six precise algebraic source comparisons are retained; they are not automatic public/master admissions.

Checkpoint22 contains the complete restored deliverable tree plus all physically retained new work. records/SECOND_OUTAGE_RECONSTRUCTION_BOUNDARIES_20261206.md distinguishes exact retained bytes, historical observations and reconstruction still required. The current checkpoint writer reuses the exact prior historical transport without a second full snapshot, and the independent verifier must read every original file and the complete XZ footer before saving. There was no prior successful checkpoint22 save.

Review23 was observed at12:18:06UTC with qualifying movement and zero consecutive reviews without movement. Its original memory-only scope is preserved. The next review is due13:15UTC. Saving a checkpoint is not a stopping point.

## Earlier chronological report, retained verbatim

The following dated entries describe their states when written; the current-state section above governs present physical availability and pending work.

'''
report.write_text('INCOMPLETE\n\n'+current+old[len('INCOMPLETE\n'):].lstrip())
with (root/'PROGRESS_LEDGER.md').open('a') as f:f.write(f'''

## Physical reconciliation at {now}; retained reviews22 and23

The current all-row census has9,753 inventory rows and18,647 check events, with hashes f01ea771f4230bced0ba7c46b115e1980e1ba91147eb1366f76c2e36f90c9d87 and ea902d12d87749f467a59d175f265a89e9529ef08367a99659587d026e7fde8e. Every current row/state is in records/CHECKPOINT22_CURRENT_ALL_ROW_STATES_20261206.tsv. The census is performed now, not backdated to a memory review. No master status/placement has changed since the retained review21 census.

Review22 was observed11:15:30UTC. Its retained object records required factorial-localization proof closure and the admissible amplification reduction, together with the then-current curve-inverse production work. Review23 was observed12:18:06UTC and counts only the strict reduction of the sufficient spectral estimate to any finite bound at fixed product/dimension on compact scalar-cone sets including a possible hidden wall. The bound is still unproved. Both reviews have zero consecutive no-movement count. Exact objects and their original qualifications are retained under records/derivations/ROOT_SECOND_OUTAGE_MEMORY_RETAINED_20261206/entries/.

The current PDFs are the accepted480/485-page baseline, not the lost later501/506-page files. Required post-baseline public integrations must be reconstructed. This loss is recorded honestly and is not erased by historical proof acceptance. Packaging and restoration do not count as movement. The newly checked strict-to-boundary weight-three reduction is available for the next substantive review, due13:15UTC; it has not admitted the unrestricted strict theorem or a master row. Chapter4 remains the sole active chapter.
''')
with (root/'DECISIVE_STEPS.md').open('a') as f:f.write('''

## Weight-three first-annihilator boundary reduction, 6 December 2026

The decisive step is Omega theta=c Omega(u wedge ju), c>0, at the first prefix factor killing u. Lorentzian cone equality gives proportionality modulo the scalar radical; identifying that radical with the actual degree-two annihilator makes it an exterior identity. The shortened ordered prefix is checked admissible before and after the deleted factor, and its actual quotient and positive trace scaling transfer HL/HR. Root and a separate statement-only worker complete the argument at its accepted scalar inputs. The exact d5/s2 control checks5,136 assertions, including every quotient product, while a generic matrix with positive moving Schur complement and negative limiting quotient rejects an unjustified continuity shortcut. Records: CH04_ROOT_N3_BOUNDARY_REDUCTION_REVIEW_20261206.md and CH04_ROOT_N3_FIRST_LOSS_EXACT_CONTROL_20261206.json. Strict unrestricted-prefix initialization remains open.
''')
with (root/'records/HOW_THE_RUN_WORKED.md').open('a') as f:f.write('''

## Exact first-loss reduction and six supplied algebraic scopes

The root's stable-Gram limiting attempt exposed the unresolved degree-one rank drop and an adverse generic matrix. The quaternionic worker used the exact scalar Lorentzian radical to convert first loss into an actual positive rank-one factor; a newly isolated statement-only worker independently found the same mechanism. This replaces a singular limit by a shorter admissible prefix. The root then tested the actual exterior identity and quotient transport by signed bitsets; this is a post-derivation control, not a second blind proof.

The six algebraic obligations were first reconstructed at precise hypotheses. Their complete index fields were then read against exact source bytes. This resolved the earlier mistaken generic missing-tail description: all six mathematical statements are complete, and the non-Poincare qualification of the six-dimensional example was already in the supplied metadata. Compatibility, dual reindexing and finite projectivity still must be stated explicitly because the source wording leaves them implicit. No cleaned-statement join is invented where the exact reconciliation records none.
''')
with (root/'OPEN_DECISIONS.md').open('a') as f:f.write('''

## Current checkpoint22 decision after physical reconciliation

Preserve the accepted480/485-page baseline and every current retained proof, program and receipt in a full new checkpoint now. Do not postpone the required durable checkpoint until the lost later public integrations are rebuilt, and do not claim their old hashes establish current bytes. The exact historical bundle is reused once, with complete original-file and stream verification, and the old canonical manifest is retained verbatim under records/history before replacement inside the new archive. This is a lossless transport decision; it does not omit mathematics or count as progress. User-required restoration continues with newly identified versions and timestamps. All old checkpoints remain immutable. No Drive write requiring review is attempted.
''')
out='''# TOME II B checkpoint22

INCOMPLETE. Telegrams001--003 are incorporated at their recorded scopes; the latest read-only folder listing still has no004. Work continues with Chapter4 as the sole active chapter.

The complete current package retains the9,753-row inventory,18,647 check events, accepted480/485-page editions, all original checkpoint21 files and all available new proof/control records. Post-checkpoint21 public integrations whose exact bytes were lost remain explicit reconstruction obligations; historical501/506-page PDFs are not claimed current.

Required new mathematics: the ordinary exterior HL criterion is equivalent to invertibility of n!, with independently derived subset-incidence and contraction inverses and exact controls. The weight-three boundary case of S2 reduces to strict-prefix initialization: first degree-one loss yields an exact positive rank-one replacement and a shorter actual admissible quotient. A separate statement-only reproof and5,136 exact exterior assertions check the reduction. Strict unrestricted-prefix initialization and full S2 remain open. The fixed-product deformation reduces the sufficient spectral estimate to finite boundedness on compact scalar-cone subsets including hidden walls; that boundedness is not proved.

The six algebraic obligations U0149/IDX00953,U0159/IDX00963,U0161/IDX00965,U0162/IDX00966,U0163/IDX00967,U0164/IDX00968 now have precise root/fresh derivations and complete supplied mathematical-field comparisons. The wrong inverse support is refuted by the length-two string. The six-dimensional top-power example is Lefschetz for x but not y, and is not Poincare; this qualification was already explicit in the supplied audit metadata. All mathematical fields are complete; five enclosing metadata tails, but not those statements, are clipped. The unknown compatibility definition and implicit projectivity/dual convention are stated explicitly in the new formulations. No automatic source-row admission follows.

Useful additional material, if available: the original DOSSIER_MOTIFS_claims.json at the exact six indexed ranges75708--78298 for original manuscript provenance; the missing Questions1--2 tail at the IDX05798 source; and a proof or counterexample for strict effective-weight-three quaternionic initialization at unrestricted prefix length. These requests do not suspend work.

The exact old and new proofs, failed controls, source comparisons and recovery boundaries are in the package. No claim of human verification or whole-tome completion is made.
'''
write_new(root/'TOME_II_B_checkpoint_22_out.md',out)
print(json.dumps({'actual_utc':now,'masters':masters,'editions':editions,'status':'current records written; archive not yet started'},indent=2))
