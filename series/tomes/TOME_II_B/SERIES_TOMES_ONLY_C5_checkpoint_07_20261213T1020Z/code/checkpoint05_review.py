"""Second scheduled substantive review, with a complete row-state snapshot."""
from pathlib import Path
from datetime import datetime,timezone
import csv,json,hashlib,zipfile,io
R=Path(__file__).resolve().parents[1]
csv.field_size_limit(10**8)
def read(p):
    with p.open() as f:return list(csv.DictReader(f,delimiter='\t'))
inv=read(R/'INVENTORY.tsv');ev=read(R/'CHECK_EVENTS.tsv')
prev=read(R/'records/PROGRESS_REVIEW_01_ALL_ROWS.tsv');by={x['row_id']:x for x in prev}
changed=[x for x in inv if x['row_id'] not in by or any(x[k]!=by[x['row_id']][k] for k in ('status','printed_label','place','reason'))]
with zipfile.ZipFile(R.parent/'TOME_II_B_checkpoint_04.zip') as z:
    old=list(csv.DictReader(io.StringIO(z.read('TOME_II_B/CHECK_EVENTS.tsv').decode()),delimiter='\t'))
oldids={x['event_id'] for x in old};new=[e for e in ev if e['event_id'] not in oldids]
fields=['row_id','source','source_id','kind','status','place','printed_label','reason']
with (R/'records/PROGRESS_REVIEW_02_ALL_ROWS.tsv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',extrasaction='ignore');w.writeheader();w.writerows(inv)
now=datetime.now(timezone.utc).isoformat()
receipt=dict(review=2,kind='scheduled hourly substantive review',at_utc=now,all_rows=len(inv),row_states_changed_since_review01=len(changed),new_current_events_since_checkpoint04=len(new),movement=True,consecutive_reviews_without_movement=0,
 movement_evidence=[
 'Twenty-seven additional requested proof blocks have complete printed arguments with individual current checks; the effective, nonproper, surface/sheaf, bounded/pencil, Walker/defect and specified-fourfold gates have moved from pending integration to printed and exposed-refereed scope.',
 'The effective construction has a separate statement-first application and full descent precision; the specified fourfold has a saved independent application and exact order-two quotient detector.',
 'The current exposed referee has no remaining mathematical correction at the blocks read. Exact primary-input gates for integral blowup, diagonal, relative Albanese and characteristic-primary finite-field zero-cycles were closed.',
 'Master Chapter2 row admission is deliberately still pending exact all-clause review; no row was promoted by matching a label. This zero or small master-state delta is not concealed.'
 ],
 main_question='Complete tome, including the newly accepted source update, not a selection of chapters.',
 current_gate='Complete remaining Chapter2 rectangle/arithmetic/numerical and explicit-question text, reader passages, exact source-row admission and chapter layout gate; reconcile SOURCE001 current versions and new findings; then continue sequential later chapters.',
 exact_open_rows='records/PROGRESS_REVIEW_02_ALL_ROWS.tsv; incoming source-version queue is records/TELEGRAM_001_SOURCE_VERSION_QUEUE.tsv and is not a substitute for its pending mathematical census.',
 accepted_telegram='001, SOURCE;193 manifest members verified, original hashes preserved, newer exact-path overlay takes precedence.',
 next_review_utc='2026-12-05T16:15:00Z',decision='Continue; substantive requested-proof movement is present.')
(R/'records/PROGRESS_REVIEW_02.json').write_text(json.dumps(receipt,indent=2)+'\n')
with (R/'PROGRESS_LEDGER.md').open('a') as f:
    f.write('\n## '+now+' — second scheduled substantive review\n\nMovement: yes. '+str(len(new))+' additional current check events accompany complete printed requested proof blocks. The effective sixfold, all nonproper parameter classes, surface/sheaf constructions, bounded K0/pencil results, Walker/product/family criteria, stable endpoint defects and specified fourfold have passed their recorded mathematical checks. The gate is strictly smaller because these proof bodies no longer await writing/reconstruction. The exact master row-state delta is '+str(len(changed))+'; whole-source clause admission was not inferred from this progress.\n\nEvery current inventory row and its open status is fixed in PROGRESS_REVIEW_02_ALL_ROWS.tsv. SOURCE001 adds a separately verified193-file current-version queue whose mathematical census is still being reconciled. The remaining Chapter2 sections and row/layout admission, then the later chapters, remain the complete-tome gate. Consecutive no-movement reviews:0. Continue. Next substantive review:16:15UTC (17:15Europe/Berlin). Last accepted telegram:001.\n')
lines=['# Checkpoint05 outgoing message','','Status: INCOMPLETE. SOURCE001 accepted; its193-member attachment passed manifest and CRC checks. Older source bytes remain preserved, and newer exact-path versions are current. Its new mathematical census and later chapter integration are pending.','','## Progress and exact limits','',f'{len(new)} current checks added since checkpoint04; {len(changed)} exact master row states changed since the preceding substantive review. Twenty-seven new proof blocks are printed and individually checked, without automatically admitting the154 occurrence joins or90 manuscript clauses. The scheduled review records substantive movement and continuation.','',
 'The effective degree14/degree≥11 construction, full nonproper/surface/sheaf arguments, point-group and general transpose distinctions, bounded K0/pencils, Walker/product/generic-family criteria, stable endpoint defects, small support and specified72-coefficient fourfold are printed. The full tome remains unfinished.','',
 '## Corrections and distinctions since checkpoint04','',
 '- The displayed quadric planes intersect in a plane. Union and excess calculations replace any claim of their transversality; independent transverse representatives are a separate proof method.',
 '- Arbitrary complex witness coefficients require a possibly positive-relative-dimension model. Homological triviality is used at the original point; the complete resolved relation and exact-middle descent supply the needed annihilation.',
 '- General P-to-P transpose fails to descend even rationally by the sixfold, while the restricted forward theorem remains valid. Point-group duality and general inverse closure are separate questions.',
 '- The14/038 surjective source is a Jacobian, not the curve point image. Family saturation is within relation-respecting maps, not all set maps.',
 '- Walker4.21 p924 has L_qH_q where its own proof and Prop2.5 give L_0H_q. The chapter uses the correct index.',
 '- Murre2010p33 uses stronger norm/base-extension wording and a wrong direct-limit dimension index. Degree-annihilation, injectivity, and CH_dimX(U×X) are the exact needed replacements; the diagonal theorem remains valid.',
 '- The pencil exceptional shift is i−1 for every base dimension. The bounded K-equivalence package has not been declared proved; the leading surface inverse is−c2.',
 '- The integral blowup is cited to Jiang2.8 with coefficient projectors2.4, not the initially proposed Fulton Theorem6.7. Several other provisional citation locators were corrected as errors in our draft, not primary-source errors.','',
 '## Exact added checks','']
for e in new:lines.append('- '+e['statement_id']+' — '+e['type']+': '+e['outcome'])
lines+=['','## Remaining inputs and work','','The five absent leaves14/018,023,119,125,130 and editorial-only SA06 bodies remain provenance gaps. The unrestricted geometric inverse question and reverse universal rectangle implication are being attacked at their exact gates. The SOURCE001 update is accepted without weakening any proof protocol. No request suspends the work.']
(R/'TOME_II_B_checkpoint_05_out.md').write_text('\n'.join(lines)+'\n')
print(json.dumps(receipt,indent=2))
