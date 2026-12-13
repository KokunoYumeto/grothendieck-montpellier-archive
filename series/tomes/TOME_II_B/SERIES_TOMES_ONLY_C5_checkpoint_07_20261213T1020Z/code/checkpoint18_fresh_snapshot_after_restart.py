"""Refresh the outstanding checkpoint18 record and take a complete verified copy."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,shutil

root=Path(__file__).resolve().parents[1]
base=Path('/dev/shm/tome_ii_b_checkpoint18_rebuilt_20261206')
snapshot=base/'snapshot/TOME_II_B'
assert not snapshot.exists()
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
 return h.hexdigest()
now=datetime.now(timezone.utc).isoformat()
pdfs={
 'TOME.pdf':'5848d7e2c809bdc153f27664a1c2f0308d3d10bdf987ba36b275b55f44e0641b',
 'TOME_WITH_HIS_TEXT.pdf':'f66ec10771751aaa4a0c6a87daa15e82b9ddfb437083c70b6a17f32246556ece'}
masters={
 'INVENTORY.tsv':'7ad79bfe4827a945d9841ccfff2dae38990fc90ec4318346f263e42503eac49c',
 'CHECK_EVENTS.tsv':'67f0f8784b9a6d84fb4b85f801ca5ee7e4dcbe3d3cd46db83e3545d71e0c7175',
 'LIBRARY_LINKS.tsv':'ac09390f7b9713b5df03b6820dda9e2f2275742de9576d26cbb2bb812393b6a3'}
for n,h in {**pdfs,**masters}.items():assert sha(root/n)==h,n
assert (root/'REPORT.md').read_text().splitlines()[0]=='INCOMPLETE'
record={
 'at_utc':now,'checkpoint_ordinal':18,'library_upload_attempted_for_18':False,
 'observation':'The persistent working tree and accepted PDFs survived unchanged. Temporary /tmp and /dev/shm contents, including the unfinished archive and closed asset bundle, were absent after the executor restarted.',
 'current_pdf_hashes_verified':pdfs,'master_hashes_verified':masters,
 'previous_durable_checkpoint':17,
 'previous_durable_library_file_id':'libfile_fde3_f-e7762edc27348191917fea81ad2b9b59_c6789dc4b4d481919ad633aabe6d84d0',
 'previous_archive_sha256':'fb956aa07f598de5689ffcfe35f76c72e0362d49d4591a0cd6c05679094d47a7',
 'decision':'Rebuild the still-outstanding ordinal18 from a new complete immutable snapshot, including all newly frozen work. Use separate prepare, solid-compression and ZIP-writing processes. No prior durable checkpoint is changed or nested.',
 'new_work_import_receipt':'records/CH04_STAGED_MEMORY_IMPORT_2026-12-06.json',
 'runtime_note':'The former external TeX runtime symlink is dangling; it will be restored after the snapshot. No new build or visual inspection is claimed. Existing PDF acceptance is verified by exact hash.'}
with (root/'records/CHECKPOINT_18_RESTART_AND_REBUILD_DECISION.json').open('x') as f:json.dump(record,f,indent=2);f.write('\n')
old=root/'TOME_II_B_checkpoint_18_out.md'
saved=root/'records/history/checkpoint18_outgoing_before_refresh/TOME_II_B_checkpoint_18_out.md'
saved.parent.mkdir(parents=True,exist_ok=True);assert not saved.exists()
shutil.copy2(old,saved)
outgoing="""# Tome II B - checkpoint 18 outgoing telegram

Status: INCOMPLETE. Incoming messages 001-003 remain accepted; the latest folder listing contains no later message. Chapters 1-3 remain admitted at their recorded scopes. Chapter 4 is the sole active chapter, and the complete remaining tome is still required. The inventory has 9725 rows, the event ledger 18551 rows, and the compiled library-link table 93 rows. Work continues after this checkpoint.

## Required proofs advanced since checkpoint 17

The incidence section is written in full and accepted in both editions. It includes odd-degree and abelian-parameter detection, every stated hyperplane range, finite norms, inseparable push-pull multiplicities, the smooth-axis constant part, and finite purely inseparable descent of the actual regular incidence data. The explicit abelian-ambient corollary covers every characteristic. The main printed labels are thm:ch04-incidence-hyperplane-restriction and thm:ch04-incidence-smooth-axis-fixed-part. The surviving indexed results are E:VOL_III_A_MOTIVES:thm-height-hyperplane and E:VOL_III_A_MOTIVES:lem-height-incidence-detection, with results-library numbers 433.8 and 433.11. Their precise occurrence and event integration remains pending; mixed source rows are not discharged in bulk.

The separate surface worker has completed the fixed-field reduction through a simply connected regular abelian model, after an initial pre-source freeze and direct primary-source study without exposure to project proofs. The original-field arithmetic splitting subgroup gives the geometric universal cover. A prime-to-p isogeny preserves the ample Hodge bundle, and a rebuilt regular model restores H^1(O)=0 before taking the surface. The conjugate-product transfer handles finite extensions while applying the hypothesis only over the original field. Root reviewed the complete core argument and required explicit generic connectedness and fpqc descent of the group law over the imperfect function field; those clarifications are disclosed in immutable versions. A full production candidate and exact source ledger are included. Full-file reconciliation with the retained earlier methods and integration remain pending.

All three prescribed-axis production fragments are complete, retaining both monodromy arguments and both ambient positivity proofs. Root has fully read and accepted the corrected geometry and the complete transfer argument. The full monodromy production read, classical-credit/repetition check, exact occurrence integration and typesetting remain. The main candidate labels are thm:ch04-selected-axes, thm:ch04-axes-hodge-transfer and thm:ch04-axes-tate-transfer. The same coefficient-prime-independent selected set, density one half, all powers and positive rational product polarizations are retained. The draft twist inconsistency has been corrected: V is untwisted and V(r) has weight zero.

Root has completed the detailed source-informed audit of the quaternionic strict and boundary proof. Its separate unexposed worker has a complete one-positive-prefix argument and a frozen strict-prefix argument through length four. The unrestricted admissible-prefix reproof remains open. Exact long-prefix and near-boundary controls pass. An actual strict length-five configuration obstructs the adapted rank-one frame method, while its target pairing has the expected inertia; this is a method obstruction, not a counterexample to the theorem. All attempts and exact controls are retained.

## Errors and scope repairs

Katz (2004), First Variant Lemma 2.1.5, printed p.541, displays an insufficient general-weight error bound Q^(w-1/2). On A^1 with the rank-one constant sheaf Q_l(-1), trace Q and error Q obey that hypothesis but give normalized second moment 4 instead of 1. The sufficient exponent is w/2-1/2. Root independently ran 64 exact BigInt controls and proved the uniform corrected estimate. The chapter uses weight zero, for which the required estimate is valid.

The prescribed-axis common-family proof repairs an unsupported construction of a DVR from Oort's mixed-characteristic integral domain. It spreads to an integral finite-type base, realizes the specific polarization etale locally using Olsson's prescribed-fibre lemma, and compares common operators through relative cohomology. The second positivity proof uses a common rational characteristic polynomial and a finite rational algebraic orbit; no special-fibre cycle is assumed to lift. The characteristic-two monodromy argument uses the exact primary vanishing-cycle statements.

The quaternionic boundary reconstruction supplies the omitted regularized lower-weight quotient at the first flag stage and checks the complex even/odd pairing signs. Root's audit also isolates a missing lambda factor in an inherited telescoping display; the corrected derivations contain it, and its exact original-source binding remains to record.

## Production and review

The accepted PDFs remain 360 pages and 365 pages. Their exact hashes match the final visual-acceptance receipt. The final logs have no horizontal overflow above 2pt, no vertical overflow, no missing character and no unresolved reference. Root previously viewed all 18 final incidence contact sheets and the preceding 22 sheets, including every changed or overflowing page and whole-book samples. The new surface and axis candidates are not yet part of these PDFs. The mechanical checker's earlier complete result is retained with its explicit qualification; the tome is INCOMPLETE.

Review 13 records movement in the required surface, axis, quaternionic-audit and incidence-typesetting gates. All 9725 row states are preserved. Consecutive reviews without substantive movement: 0. Next review: 03:15 UTC (04:15 Berlin), 6 December 2026.

This is one complete ZIP. Current PDFs, TeX, masters, prose records and programs are directly accessible. Historical renderings and build copies are encoded losslessly in one tar.xz inside the ZIP, with every original path, byte count and hash; code/restore_historical_assets.py restores them exactly. No earlier checkpoint ZIP and no attached or external source copy is included.

A fully independent arbitrary-prefix quaternionic proof or counterexample, and the missing original witnesses identified in the retained chapter-scope records, would move the remaining gates. This request does not suspend work.
"""
old.write_text(outgoing)
with (root/'REPORT.md').open('a') as f:
 f.write('\n## 6 December 2026, review 13 and the outstanding checkpoint 18\n\nThe complete fresh surface argument and source ledger are now preserved, including the explicitly reviewed imperfect-field fpqc descent and generic connectedness. Its full production candidate awaits reconciliation and integration. The corrected prescribed-axis geometry and complete transfer have passed full root mathematical reads; the monodromy production read and bibliography/occurrence/layout gates remain. Root has completed the source-informed quaternionic strict/boundary audit; its unrestricted independent gate remains open. All newly frozen programs, exact outputs and original memory receipts are retained. Current PDF hashes match the already accepted 360/365-page pair; no new candidate is represented as compiled. Review 13 records the precise reduced gates and every inventory row.\n')
with (root/'records/HOW_THE_RUN_WORKED.md').open('a') as f:
 f.write('\n## 6 December 2026 - completed source-assisted surface route and transfer checks\n\nThe surface worker first froze its amplification and finite-extension removal arguments, then independently selected Yuan through direct primary endpoints. The regular-model construction suggested using the zero section to control every finite etale cover. Root requested explicit geometric connectedness of the generic cuts and finite-etale fpqc descent over F(t), because Galois invariance alone would not discuss its purely inseparable closure. These are disclosed post-derivation clarifications. The full comparison record and immutable versions preserve what was known at each point.\n\nThe prescribed-axis production keeps its direct Weyl-string multiplier calculation and its distinct common-family positive-ratio proof. The latter was repaired by reading what the mixed-characteristic lifting theorem actually supplies and by using the exact prescribed-fibre polarization lemma. Its finite rational orbit is controlled by a common rational characteristic polynomial, not by an assumption about the dimension of all rational cycle classes. Root read both complete arguments and the full corrected geometry. The source-informed quaternionic audit separately checked the strict rank reduction and every boundary flag stage; the independent general-prefix route remains a distinct gate.\n')
with (root/'OPEN_DECISIONS.md').open('a') as f:
 f.write('\n## 6 December 2026 - outstanding checkpoint 18 after executor restart\n\nThe persistent working tree and accepted PDFs survived with their recorded hashes, but the incomplete checkpoint18 temporary ZIP and its closed solid asset bundle did not. No checkpoint18 upload had been attempted. Rebuild ordinal18 from a fresh complete immutable copy, now including all newly frozen work, and split compression and ZIP construction into separate processes. Preserve every prior failure receipt and code version. The last durable checkpoint17 remains unchanged. This decision changes no mathematical status and counts as no substantive movement.\n')
files=[p for p in sorted(root.rglob('*')) if p.is_file() and '__pycache__' not in p.parts]
assert not any(p.is_symlink() for p in root.rglob('*'))
assert not any(p.suffix.lower()=='.zip' for p in files)
entries=[{'path':str(p.relative_to(root)),'bytes':p.stat().st_size,'sha256':sha(p)} for p in files]
snapshot.mkdir(parents=True)
for e in entries:
 src=root/e['path'];dst=snapshot/e['path'];dst.parent.mkdir(parents=True,exist_ok=True)
 shutil.copy2(src,dst)
 assert dst.stat().st_size==e['bytes'] and sha(dst)==e['sha256']
 assert sha(src)==e['sha256'],'Working tree changed during copy: '+e['path']
result={'started_utc':now,'completed_utc':datetime.now(timezone.utc).isoformat(),
        'snapshot':str(snapshot),'files':len(entries),'bytes':sum(x['bytes'] for x in entries),
        'all_original_and_copied_sha256_verified':True,'entries':entries}
with (base/'SNAPSHOT_VERIFICATION.json').open('x') as f:json.dump(result,f,indent=2);f.write('\n')
for destination in [root/'records/CHECKPOINT_18_FRESH_SNAPSHOT_COMPLETED.json',snapshot/'records/CHECKPOINT_18_FRESH_SNAPSHOT_COMPLETED.json']:
 with destination.open('x') as f:json.dump({k:v for k,v in result.items() if k!='entries'},f,indent=2);f.write('\n')
print(json.dumps({k:v for k,v in result.items() if k!='entries'},indent=2),flush=True)
