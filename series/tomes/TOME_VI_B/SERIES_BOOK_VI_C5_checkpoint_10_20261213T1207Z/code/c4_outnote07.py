"""Write the exact checkpoint07 continuation note; not a checkpoint creator."""
import pathlib,json,hashlib,datetime
B=pathlib.Path(__file__).resolve().parents[1];R=B.parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
s=json.loads((R/'CONTINUATION_STATE.json').read_text());assert s['new_mathematical_admissions']==32
p=json.loads((B/'records/C4_PRODUCTION09/PROMOTION.json').read_text());assert p['accepted']
gate=json.loads((B/'records/C4_ACTIVE_GATE/PRE_CHECKPOINT07.json').read_text());assert gate['stdout'].rstrip().endswith('not complete: 7 problems')
rev=json.loads((B/'records/C4_REVIEW_03/REVIEW.json').read_text());assert rev['no_movement_streak_after']==0
def status(path):
 p=B/path
 return ('present, SHA256 '+sha(p)) if p.is_file() else 'not present; do not infer a completed seal'
states='\n'.join('- '+path+': '+status(path) for path in [
 'records/C4_GENERAL_CONTROLLED_MULTIBAR/FIRST_SOURCE/FIRST_SEAL.json',
 'records/C4_GENERAL_CONTROLLED_MULTIBAR/FIRST/FIRST_SEAL.json',
 'records/C4_GENERAL_CONTROLLED_MULTIBAR/EXPOSED/RECONSTRUCTION_SEAL.json',
 'records/C4_GENERAL_CONTROLLED_MULTIBAR/EXPOSED/REGULAR_FACTOR_SCOPE_ADDENDUM.json',
 'records/C4_GENERAL_GOOD_PRIME_COROLLARIES/FIRST/FIRST_SEAL.json',
 'records/C4_GENERAL_GOOD_PRIME_COROLLARIES/FIRST/POST_SEAL_AUDIT_SEAL.json'])
note=f'''# SERIES BOOK VI C4 — checkpoint07 continuation

GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI_C4; Tome VI.B.

Prepared {datetime.datetime.now(datetime.timezone.utc).isoformat()}. Scheduled checkpoint boundary: **13 December2026 01:02:55UTC /02:02:55CET**. The actual immutable snapshot time is recorded separately in this checkpoint's SNAPSHOT.json and TRANSPORT.json; this preparation time is not its freeze time.

## Resume this continuation

Continue Tome VI.B from this complete checkpoint. The original task is the long DEFAULT_SERIES_BOOK_VI_CONTINUE_PROMPT(1).md, retained with the restored project and its original input metadata. The user expressly directed actual mathematical continuation after objecting to time spent only inspecting preceding checkpoints. The active continuation began12December2026 19:47:55UTC. Checkpoint saving, restoration, builds and metadata work do not count as mathematical progress and are not stopping conditions.

The archive is the full union of the verified complete C3 checkpoint12 base and this frozen active C4 tree, with current files overriding earlier members. It is not a sparse overlay and contains no nested input or earlier checkpoint ZIP. The base SHA256 is fc4e583099328eb50bb39893f8c6511db968c375cad6b481f0e5f26d59322b82. Reassembly instructions and part hashes accompany the split transport. Every complete-archive member receives a CRC check before transport is declared verified. Consult the saved manifest for this checkpoint's final ZIP/part sizes, hashes and member count rather than copying older transport values.

## Exact mathematical state

**32 original assertions have been admitted in this C4 continuation.** The current original inventory has **3031 determinate,28 open/partial and1564 pending of4623 originals**. All inventory rows total6589, with1615 blank/pending rows and29 open/partial rows across sources. There are1860 numbered statements plus3 separately registered nonnumbered discussions,1863 statement-status rows,523 exact Library identity rows, and70 source findings/910 finding fields. All current central registers and dated proof records are included.

The four original admissions after checkpoint06's28-admission freeze are:

| Original | Result | Exact record |
|---|---|---|
| B-01116 | Nilpotent Rees quotients with a finite unit group, Library592.516 | records/C4_NILPOTENT_REES_UNITS/ADMISSION.json |
| B-01130 | Two regular classes, Library592.526 | records/C4_TWO_REGULAR_CLASSES/ADMISSION.json |
| B-01120 | Controlled principal-image replacement, Library592.268 | records/C4_PRINCIPAL_IMAGE_REPLACEMENT/ADMISSION.json |
| B-01122 | Regular controlled localization, Library592.401 | records/C4_REGULAR_CONTROLLED_LOCALIZATION/ADMISSION.json |

The two-regular-class section also proves and separately registers the supporting minimal-group-collapse lemma. It is a second complete formal statement, with its own inventory/status/provenance/method/check-event rows, but no invented original entry or Library number. Its custom two-formal admission program preserved the generic mathematical guards and accumulated both sets of staged table rows; the initial unexecuted adaptation and exact repair are retained. The final per-register counts were checked after admission.

The units theorem has a statement-only FIRST sealed before target-proof exposure, a separate root exposed reconstruction, full printable and exact homotopy-model wording delta, complete audit, six-element bad-prime table and fifteen-element action formula. Root separately computed actual normalized C2 faces; bounded controls are not substituted for the printed all-degree argument. The two-regular theorem includes a complete elementary minimal-ideal coordinate proof and an actual-map good-prime homology comparison, the finite-group boundary, explicit nilpotence bound and suspended-polynomial obstruction.

The principal-image proof identifies actual actor-image chains and coefficient images, proves the particular full-nerve chain lift, and treats intersections and quotient images literally. Its finite control distinguishes an image intersection from the image of the smaller ideal replacement and rejects an equivariant terminal-section claim. Root replayed27 joint images,54 intersection/quotient cases,45 compositions and30 pairings, preserving the original sealed program/results and recording that this replay is not a separate implementation.

Regular localization uses the independent FIRST's direct prefix-ideal comparison. The full regular-row argument and explicit idempotent bar contractions yield an actual quotient-equivariant map. The final V2 prints the elementary derivation of regularity from one idempotent, rather than leaving the equivalence as an unproved classification import. Nonregular infinite-wedge, S1-versus-point, and zero-sandwich controls are printed. The full alternative root cone/P(Zbar) proof is also retained with exact post-seal comparison; no source finding is inferred from that difference of proof routes.

## Accepted PDF pair and its limits

**P9 was accepted at00:59:19.889992UTC.** The ordinary PDF has2264pages,13889605bytes and SHA25672141aa51cbfea3b261ad7a96f112c4e1ecf070a3729d9f0dedfe7ffd64e4d74. The reader PDF has2291pages,14078120bytes and SHA256fa4525dd7067587e02f032df97ce869e86a360025fcb2f1d52fee1d2ba305b8f. Matching logs and auxiliary outputs were promoted with them.

P9's255-file input snapshot was frozen00:36:50.841596UTC, FROZEN SHA25699d83deb4d24436d4aa94738703868514be3a88111216f294e11f9ef8a04c1ec. It includes the first30 original admissions, including all five new formal statements6.57--6.61 since P8_R1. The entire521-row label/number/page map was refreshed, with86 changed rows and8 exact new URL checks across the two editions. All70 finding records/910 literal fields were checked. Both builds have zero overfull boxes, missing glyphs, undefined citations/references or rerun requests. Inherited bibliography metadata warnings are disclosed; they are not unresolved citations.

The actual visual review covered all48 fresh sheets,70pages per edition, personally viewed by GENERATE. Another223 selected pages per edition reused exact body-raster matches to the previously accepted review chain, with current folios and applicable links checked separately. Root additionally viewed four complete sheets/eight pages. SOURCE viewed no P9 images, preserving its unsealed general-multibar FIRST boundary. This is the documented selected layout scope, not a fresh mathematical audit of every page in the book.

**The two newest original admissions, B-01120 and B-01122, occurred after P9 promotion. Their complete canonical sources are present, but their new compiled theorem/page map rows are still pending.** Do not call P9 a matching build of these later source additions. The next production should include them and any later admitted general theorem/corollaries only after their actual audits and dependency admissions. P10 has not been authorized to freeze before this checkpoint.

## Work in progress and exact seal boundary

The next main target is B-01110, the general controlled multibar theorem, Library592.459. SOURCE's separate statement-only attempt has only the exact target and named dependency statements. Root has a separately sealed source-exposed reconstruction, including an explicit finite positive-letter filtration and join-coordinate identification of its cofibers as suspended longer bars over a smaller monoid. A subsequent additive record corrects the scope of its regular-factor dependency and supplies a complete elementary regular-ideal bimodule factorization and explicit Borel identification. The original sealed root reconstruction is unchanged. FIRST is auditing that entire exposed proof independently as a source-exposed reviewer, not claiming another statement-only FIRST.

The following exact file-presence checks were made when this note was prepared. An absent FIRST seal means that attempt is still in progress at that check, even if a partial working file exists. The coherent-pause receipt and immutable archive settle the final boundary.

{states}

The two global corollaries B-01111/Library592.521 and B-01103/Library592.523 have a joint statement-only FIRST sealed00:52:42.546898UTC, before target historical/new proof exposure. Root's exposed deduction was sealed00:47:53.134542UTC before FIRST hints. The281-line printable and complete historical/root comparison are retained; they remain conditional on admission of B-01110. They are **not admitted**. GENERATE is auditing their complete printable, with any exact production/citation delta preserved separately. Read the actual audit and candidate hashes before using a later version.

## Original completion gate and formal progress review

The unchanged original checker at01:00:25.900439UTC printed **not complete:7 problems**. It reports1615 rows missing statement/place/status/checks/credit,1612 missing reasons, and the two new Library rows lacking compiled pages. Its exit code is0, which is not completion. The exact original script SHA256 remains a964047a15ab522d9b5de68186a9377635655e86dce2393943379d49ad540645. Receipt: records/C4_ACTIVE_GATE/PRE_CHECKPOINT07.json, with full stdout/stderr. **Tome VI.B remains INCOMPLETE; Tome VI.A remains unopened.**

Formal Review03 occurred01:48:20CET/00:48:20.742908UTC against the exact Review02 snapshot. It verified4 new original decisions,5 new formal rows and15 fresh central proof events, with no backdated events counted as new. All29 strongest remaining gates are retained verbatim; no strict gate closure was counted. Movement categories(a) and(b) are true, (c) and(d) false. The consecutive no-movement streak is0. The next formal review is01:47:55UTC/02:47:55CET. The next scheduled checkpoint after this one is01:47:55UTC/02:47:55CET. Continue actual mathematics between these boundaries.

The review03 preparation adapted the previous review's event baseline to all old check events, avoiding misclassification of older events as newly backdated. A first read-only execution stopped on a schema-key mismatch before creating review outputs or central changes. The exact schema adapter preserved the29-gate assertion and all original guards; the successful review and both program versions are retained. Preparation and this metadata repair were not counted as mathematical progress.

## Incoming files and retention

The three authorized incoming Drive folders were completely read before this checkpoint:106+15+20=141 files, no continuation token. Their full returned file records match the preceding checkpoint exactly, with zero additions, modifications or removals. The raw reads and exact comparison are retained under project records/C4_ACTIVE_WORK/PRE_CHECKPOINT07_*.

P8 and P8_R1 superseded media first entered complete checkpoint06. Before omitting them here, all62 selected files totaling87891425bytes were reread through that complete seven-part archive with CRC/SHA/size comparison against its member manifest, immutable snapshot and active files. All part hashes and the concatenated whole hash were freshly checked. Exact member identities, saved-file and Drive locators, nonmedia receipts and the later accepted P9 receipt are retained under records/C4_MEDIA_RETENTION/CP06_P8_P8R1. Its media table SHA256 is d6eff031110274c1a40f4ca0ce2c597c764859ead0ecb9dd92ce41c554e73a84. Only those exact media are omitted; P9 media first enter this checkpoint. All source, logs, proofs and nonmedia review/promotion receipts remain. Earlier exact P1--P7 retention rules remain unchanged.

To maintain enough scratch disk for this full checkpoint, two redundant task-created checkpoint01/02 snapshot directories were removed only after every one of their7244 files/1180377988bytes was compared byte-for-byte by SHA and size with its original complete ZIP member, including CRC reads. The full locally available transport parts and their verified saved/Drive copies remain. No active source, accepted PDF or active review medium was removed. Exact per-file equivalence manifests and retrieval locators are retained under records/C4_SCRATCH_RETENTION. These were disposable staging copies outside the project, not the complete archive deliverables.

Continue under the original attribution, independent-FIRST, source-credit, finite-control, actual-map and full-printable-proof requirements. Never replace a complete proof by a record pointer or promote a conditional candidate by dependency name alone. Save only complete checkpoints at the scheduled boundaries. Do not treat this checkpoint as the final answer.
'''
target=R/'SERIES_BOOK_VI_C4_checkpoint_07_out.md';target.write_text(note);print(json.dumps({'path':str(target),'bytes':target.stat().st_size,'sha256':sha(target),'prepared_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}))
