"""Write the exact CP08 outgoing state after actual Review04; no checkpoint creation.
GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI_C4; Tome VI.B.
"""
import csv,datetime,hashlib,json
from pathlib import Path
B=Path(__file__).resolve().parents[1];R=B.parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
s=json.loads((R/'CONTINUATION_STATE.json').read_text());c=s['counts']
assert s['new_mathematical_admissions']==35 and s['accepted_pdf_pair']=='C4_PRODUCTION09'
assert not (B/'records/C4_PRODUCTION11/PROMOTION.json').exists()
assert not (B/'records/C4_REGULAR_QUOTIENT_CONSEQUENCES/ADMISSION.json').exists()
assert not (B/'records/C4_REGULAR_BALANCED_FINITENESS/ADMISSION.json').exists()
assert sha(B/'code/c4_checkpoint.py')=='0b180c1888aec5d8b8da552f47d4414225007c300e80f4e865ab01ea5e069f6b'
gate=json.loads((B/'records/C4_ACTIVE_GATE/PRE_CHECKPOINT08.json').read_text())
assert gate['final_line']=='not complete: 7 problems' and not gate['complete']
rev=json.loads((B/'records/C4_REVIEW_04/REVIEW.json').read_text());assert rev['review']==4
incoming=json.loads((R/'records/C4_ACTIVE_WORK/PRE_CHECKPOINT08_INCOMING_COMPARISON.json').read_text())
assert incoming['status']=='PASS' and incoming['distinct_files']==141 and not incoming['new_or_changed'] and not incoming['removed']
clock=json.loads((R/'records/C4_ACTIVE_WORK/CLOCK.json').read_text())
promotion=json.loads((B/'records/C4_PRODUCTION09/PROMOTION.json').read_text());assert promotion['accepted']
with (B/'LIBRARY_LINKS.tsv').open() as f:links=list(csv.DictReader(f,delimiter='\t'))
pending=[x for x in links if not x['page']];assert len(links)==526 and len(pending)==5
with (B/'SOURCE_FINDINGS.tsv').open() as f:findings=list(csv.DictReader(f,delimiter='\t'))
assert len(findings)==70
pdfrows=[]
for stem,x in promotion['pdfs'].items():
 p=B/(stem+'.pdf');assert p.stat().st_size==x['bytes'] and sha(p)==x['sha256']
 pdfrows.append(f"| {stem} | {x['pages']} | {x['bytes']} | {x['sha256']} |")
pendingrows='\n'.join(f"| {x['eid']} | {x['library_number']} | {x['label']} |" for x in pending)
def record_status(rel):
 p=B/rel
 return ('present; SHA256 '+sha(p)) if p.is_file() else 'not present at note preparation'
workfiles=[
 'records/C4_REGULAR_QUOTIENT_CONSEQUENCES/FIRST/FIRST_SEAL.json',
 'records/C4_REGULAR_QUOTIENT_CONSEQUENCES/EXPOSED/RECONSTRUCTION_SEAL.json',
 'records/C4_REGULAR_QUOTIENT_CONSEQUENCES/FIRST/POST_SEAL_AUDIT_SEAL.json',
 'records/C4_REGULAR_QUOTIENT_CONSEQUENCES/SOURCE_REVIEW/REGULAR_QUOTIENT_CONSEQUENCES_PRINTABLE.tex',
 'records/C4_REGULAR_BALANCED_FINITENESS/FIRST_SOURCE/FIRST_SEAL.json',
 'records/C4_REGULAR_BALANCED_FINITENESS/EXPOSED/RECONSTRUCTION_SEAL.json',
 'records/C4_PRODUCTION11/FROZEN.json',
 'records/C4_PRODUCTION11/BUILD_AUDIT.json',
 'records/C4_PRODUCTION11/QUALITY_GATE.json',
 'records/C4_PRODUCTION11/VISUAL_REVIEW.json',
 'records/C4_PRODUCTION11/PROMOTION_READY.json']
statuses='\n'.join('- '+x+': '+record_status(x) for x in workfiles)
admissions=[]
for name in ['C4_GENERAL_CONTROLLED_MULTIBAR','C4_GENERAL_GOOD_PRIME_COROLLARIES']:
 p=B/'records'/name/'ADMISSION.json';a=json.loads(p.read_text())
 admissions.append(f"- records/{name}/ADMISSION.json: admitted {a['at_utc']}; originals {', '.join(a['original_rows_decided'])}; SHA256 {sha(p)}.")
transport=json.loads((B/'records/C4_CHECKPOINT_07/TRANSPORT.json').read_text())
note=f'''# SERIES BOOK VI C4 — checkpoint08 continuation

GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI_C4; Tome VI.B.

Prepared {datetime.datetime.now(datetime.timezone.utc).isoformat()}. The scheduled checkpoint boundary is **13 December 2026 at01:47:55UTC /02:47:55CET**. The actual coherent snapshot time is recorded in SNAPSHOT.json and TRANSPORT.json; this note's preparation time is not a claimed freeze or successful transport time.

## Resume the actual continuation

Continue Tome VI.B under the complete DEFAULT_SERIES_BOOK_VI_CONTINUE_PROMPT(1).md retained with the project and original input metadata. The user explicitly requested actual continuation after objecting to time spent only checking preceding checkpoints. Active work began12December2026 at19:47:55UTC. Checkpoint restoration, packaging, builds, page review and metadata repairs are not mathematical movement and are not stopping conditions.

The checkpoint must be the complete union of verified C3 checkpoint12 and the frozen current C4 tree, with current members overriding earlier members. Never treat the sparse live extraction as the complete archive. Do not nest input or earlier checkpoint ZIPs or runtime dependencies. The immutable complete base SHA256 remains fc4e583099328eb50bb39893f8c6511db968c375cad6b481f0e5f26d59322b82. Every newly written archive member must pass CRC verification. Use this checkpoint's final external transport manifest for final sizes, part hashes and member count.

The preceding complete saved checkpoint is **CP07**, frozen {transport['frozen_at_utc']}, with {transport['bytes']} bytes and {transport['entries']} members in seven transport parts, whole SHA256 {transport['sha256']}. Its ten saved-file copies and ten Drive copies were verified, and the Space index readback is recorded in C4_CHECKPOINT_07. CLOCK.json records CP07 as the latest complete transport. Older startup fields in CONTINUATION_STATE.json are historical and do not override the later admission receipts, current registers, clock, or CP07 verification records.

## Exact admitted mathematical state

**35 original assertions have been admitted in this continuation.** The original inventory has **{c['determinate']} determinate, {c['open_or_partial']} open/partial, and {c['pending']} pending of {c['original']} originals**. Across all sources there are {c['all_inventory_rows']} inventory rows, {c['all_undecided_rows']} blank/pending rows and {c['all_open_or_partial_rows']} open/partial rows. There are {c['numbered']} numbered statements plus {c['separately_registered_nonnumbered']} nonnumbered discussions, {c['statement_status_rows']} statement-status rows, **526 Library rows**, and **70 source findings**. The finding table retains910 literal fields. No new source finding is claimed for the mathematical work after CP07.

The three original admissions after CP07's32-admission freeze are the general controlled multibar theorem B-01110/Library592.459, the general good-prime local-finiteness corollary B-01111/Library592.521, and the suspended infinite-projective-space exclusion B-01103/Library592.523.

{chr(10).join(admissions)}

The general theorem has an independently sealed statement-only FIRST, a separately sealed root source-exposed reconstruction, full comparisons and audits, complete printed proof and concrete finite controls. Its induction treats regular minimal ideals using actual controlled quotient actions and elementary ideal factorization. The square-zero branch uses actual pointed-space filtrations and suspended longer bars over a smaller quotient; high filtration connectivity lets a single class lift from one finite locally-finite stage. It does not invoke arbitrary stable-extension closure for Steenrod local finiteness. The regular-factor scope addendum remains separate from the original sealed root proof, with its elementary proof printed where required.

The two general corollaries have their separate joint statement-only FIRST and root exposed reconstruction. They identify the fresh-zero endpoint bar literally with (BM)+, retain ordinary degree zero, account for every proper-idempotent local group and the exact category double shift, and exhibit an infinite Steenrod orbit on the suspension of CP-infinity at every prime. The top operations are applied before suspension. The full C2 bad-prime calculation and trivial-monoid control are printed. Both originals have distinct formal labels, original inventory rows, check/provenance/method/status records and Library rows. Their shared admission program verifies both targets and accumulates both sets of table rows.

All earlier32 original admissions and their proof records remain. In particular the principal-image and regular-localization lemmas are admitted complete canonical sources; their actual controlled quotient and strict actor-image constructions are inputs to the general theorem.

## Accepted PDFs and pending production

**P9 remains the accepted root PDF pair. P11 has not been promoted.** P9 was promoted at {promotion['at_utc']} from its255-file frozen source and contains the first30 original admissions. Its existing settled outputs and actual visual-review receipts remain valid for that source scope.

| Edition | Pages | Bytes | SHA256 |
|---|---:|---:|---|
{chr(10).join(pdfrows)}

The current canonical source contains five additional original/formal proofs after P9. These exact Library identities still lack compiled page/number metadata in the central map:

| Original identity | Library | Label |
|---|---|---|
{pendingrows}

P10 and P11 preparation/build/review records are retained. P11 has frozen the source containing35 admitted originals and produced both full-book editions. Root reports that all22 reader images covering68 selected pages have actually been viewed and passed; its review receipt is deliberately not yet written during the coherent freeze. A small contact-sheet navigation digit was initially misread; actual PDF text and a fresh high-resolution view of leaf27 both show p934, matching the actual paragraph and settled reader auxiliary label. No navigation defect remains from that question. A completed page inspection without its final bound receipts and remaining acceptance gates is not promotion. Do not represent P9 as matching the five later proofs or P11 as already promoted. The exact presence/hash list below records the current boundary. Root will write the actual reader receipt, complete the final gates and promote only after the checkpoint freeze.

## Unadmitted proof work and next actions

**B-01117 and B-01107 are not admitted.** Their combined regular-quotient consequences have a statement-only FIRST sealed01:30:12.915864UTC and root exposed reconstruction sealed01:31:49.297496UTC, without exchanged proof hints before both seals. The complete350-line two-formal printable and honest post-seal comparison are retained. Root reports full FIRST/printable mathematical PASS and a separate control replay using its alternative pre-seal matrix realization:296 associativity triples, two rejected set sections,90 normalized C2 faces and169 cup pairs. Their full all-degree arguments are printed, not inferred from finite samples.

The selected deduction identifies every nonzero Rees-quotient corner group by explicit inverse equations. Nilpotence prevents a nonzero idempotent from disappearing, and the minimal ideal contributes exactly the extra H-group condition. The category proof distinguishes the fresh identity and zero from all original arrows and includes every proper idempotent and the empty case. The regularity hypotheses remain in the original formal statements; the stronger admitted general theorem makes them unnecessary for these deductions. The historical filtered spectral proof and its different regular-balanced dependency are described honestly, without claiming that an unread stronger lemma was certified. A guarded35-to37 admission program and blocked configuration template are prepared; **neither READY nor an admission is inferred merely from their presence**. Hold central admission until P11 promotion as directed, then finish actual independent audit and root gate records and admit once. These two later proofs will require a subsequent matching production.

**B-01121, regular-balanced-finiteness, is also not admitted.** Its independent FIRST was sealed01:41:49UTC and the separate root exposed reconstruction at01:36:33UTC. They await full comparison and actual admission gates. Its finite-total-homology conclusion is stronger than Steenrod local finiteness; the latter cannot substitute for a proof. Preserve both seals and complete the actual mathematical comparison after the coherent checkpoint pause. B-01118 remains a possible subsequent exact original target, not an admitted assertion.

Exact work-file status when this note was generated:

{statuses}

## Fresh original completion checker

The unchanged original checker, SHA256 {gate['original_checker_sha256']}, ran from the current book tree with the original input directory argument. It started {gate['started_at_utc']} and finished **{gate['finished_at_utc']}**. Its exit code was {gate['exit_code']}, but its actual final line was **{gate['final_line']}**. Completion is determined by the original output, not exit code zero.

Its exact current stdout is retained here and in records/C4_ACTIVE_GATE/PRE_CHECKPOINT08.stdout:

```text
{gate['stdout'].rstrip()}
```

The JSON receipt and stderr are retained beside it. **Tome VI.B remains INCOMPLETE. Tome VI.A remains unopened.**

## Actual formal Review04

Review04 ran at **{rev['at_utc']}**, at or after its scheduled01:47:55UTC boundary, using the unchanged prepared program and the exact immutable Review03 baseline. The actual result is:

```json
{json.dumps({'movement':rev['movement'],'counts':rev['counts'],'no_movement_streak_after':rev['no_movement_streak_after'],'next_review_due_utc':rev['next_review_due_utc']},indent=2)}
```

The full original-row, formal-row, admission, dated-check-event and strongest-gate comparisons are in records/C4_REVIEW_04. No unadmitted working proof, compilation, page review, packaging, transport or metadata repair was counted as mathematical movement. The original two-consecutive-no-movement stopping rule remains unchanged. Do not stop merely because this checkpoint is saved. The next review is {rev['next_review_due_utc']}; the next45-minute checkpoint after CP08 is02:32:55UTC/03:32:55CET.

## Incoming folders, retention and exact packaging scope

The saved fresh reads of the three incoming Drive folders contain106+15+20=141 files, with no further page token. The complete returned metadata dictionaries were compared with CP07's saved reads; there are **zero additions/changes and zero removals**. The comparison unwraps CP08's fulfilled result wrappers and CP07's results array explicitly. No new remote request was made while performing this comparison. Raw reads and comparison receipt are retained under project records/C4_ACTIVE_WORK/PRE_CHECKPOINT08_*.

The canonical packager remains unchanged at SHA256 **0b180c1888aec5d8b8da552f47d4414225007c300e80f4e865ab01ea5e069f6b**. Its earlier exact P1-through-P8/P8_R1 retention rules remain in force. **P9 media are retained in CP08 because P9 is still the accepted pair and P11 is not promoted.**

The proposed later P9 omission has been fully prepared but is not activated:50 media files/54,539,994bytes and377 nonmedia files/42,240,823bytes were individually read through the complete CP07 archive with CRC/SHA/size comparison against manifest, immutable snapshot and active files. All seven part hashes and whole CP07 hash were freshly checked, and exact saved-file/Drive locators and Space readback links were cross-checked. The complete receipts and proposed narrow diff are in records/C4_MEDIA_RETENTION/CP07_P9. The proposed loader requires actual accepted P11 promotion, exact receipt/TSV hashes, every media member hash and preservation of all377 nonmedia files. It excludes no P10/P11 or accepted root media. **Do not execute that proposed copy in its records directory or infer activation from the proposal.** No files were deleted by this work.

P10 and P11 media first enter this complete checkpoint with all their current review records, whether accepted or still pending. All frozen sources, logs, proofs, comparison records, nonmedia receipts and current unadmitted working proofs remain included. Earlier verified removal of redundant task-created snapshot staging directories remains documented; all complete transport parts and verified persistent copies remain available.

Resume with the actual P11 acceptance gates and the unadmitted proof comparisons above. Preserve the exact attribution, honest source/method credit, independent FIRST boundaries, complete printable proofs and genuine negative controls required by the original prompt. Save only complete archives at the scheduled boundaries; this checkpoint is continuation state, not a final answer.
'''
target=R/'SERIES_BOOK_VI_C4_checkpoint_08_out.md';target.write_text(note)
s=json.loads((R/'CONTINUATION_STATE.json').read_text())
s['original_gate_current']={'receipt':'TOME_VI_B/records/C4_ACTIVE_GATE/PRE_CHECKPOINT08.json','finished_at_utc':gate['finished_at_utc'],'stdout':gate['stdout'],'exit_code':gate['exit_code'],'complete':gate['complete']}
(R/'CONTINUATION_STATE.json').write_text(json.dumps(s,indent=2)+'\n')
print(json.dumps({'path':str(target),'bytes':target.stat().st_size,'sha256':sha(target),'prepared_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'review04_at_utc':rev['at_utc'],'canonical_packager_unchanged':True}))
