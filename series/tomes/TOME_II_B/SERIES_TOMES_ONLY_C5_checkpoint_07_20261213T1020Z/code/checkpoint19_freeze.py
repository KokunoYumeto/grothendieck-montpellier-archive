"""Write the outgoing account and freeze the complete current deliverable tree."""
from pathlib import Path
from datetime import datetime, timezone, timedelta
import csv, hashlib, json

root=Path(__file__).resolve().parents[1]
now=datetime.now(timezone.utc)
last=json.loads((root/'records/TOME_II_B_checkpoint_18_save_receipt.json').read_text())
assert now>=datetime.fromisoformat(last['successful_save_observed_utc'])+timedelta(minutes=45)
assert (root/'REPORT.md').read_text().splitlines()[0]=='INCOMPLETE'
assert not (root/'PACKAGE_MANIFEST.json').exists()
check=json.loads((root/'records/CHECKPOINT19_CHECKER_FINAL_RECEIPT.json').read_text())
assert check['result']=='complete' and check['source_checker_unchanged']
visual=json.loads((root/'records/CH04_AXES_FINAL_VISUAL_ACCEPTANCE_2026-12-06.json').read_text())
for name,c in visual['editions'].items():
    assert hashlib.sha256((root/(name+'.pdf')).read_bytes()).hexdigest()==c['pdf_sha256']
csv.field_size_limit(10**8)
count=lambda p:sum(1 for _ in csv.DictReader((root/p).open(),delimiter='\t'))
counts={'inventory':count('INVENTORY.tsv'),'check_events':count('CHECK_EVENTS.tsv'),'library_links':count('LIBRARY_LINKS.tsv')}
assert counts=={'inventory':9735,'check_events':18558,'library_links':107},counts
outgoing=root/'TOME_II_B_checkpoint_19_out.md';assert not outgoing.exists()
outgoing.write_text(f"""# Tome II B - checkpoint 19 outgoing telegram

Status: INCOMPLETE. Incoming messages 001-003 remain accepted; the latest authorized-folder listing contains no later message. Chapters 1-3 remain admitted at their recorded scopes. Chapter 4 is the sole active chapter. The inventory has {counts['inventory']} rows, the event ledger {counts['check_events']} rows, and the compiled result-link table {counts['library_links']} rows. Work continues after this checkpoint.

## Required proofs advanced since checkpoint 18

The prescribed-axis sections are now integrated, mathematically reviewed and visually accepted in both editions. The printed main results are thm:ch04-selected-axes, thm:ch04-axes-hodge-transfer and thm:ch04-axes-tate-transfer. They retain one coefficient-prime-independent set of density one half, all powers, and exactly positive rational product polarizations. The two orthogonal-monodromy arguments and the two ambient positivity proofs are both included. Results-library 465.2-465.5 and 465.8 have nine displayed-label back-links. Exact whole-occurrence binding remains separate; no all-ample assertion is inferred.

The six individually reviewed old incidence occurrences and ten current auxiliaries are now placed, with seven scoped events preserving the prior checks. This includes the split destinations for E:VOL_III_A_MOTIVES:thm-height-hyperplane and E:VOL_III_A_MOTIVES:lem-height-incidence-detection. Their five printed labels retain the checked survivor numbers 433.8 and 433.11.

The broader original-field codimension-two clause, prop:ch04-codim-two-original-field-trace (the distinct U0842 clause), has a complete root derivation, exact inherited comparison, and a separate statement-only initial derivation followed by primary-source verification. Root read the entire separate completed proof and recorded PASS. Over K=k(t), the images of actual restriction and the trace morphism agree; the map from the ambient algebraic representative to the trace is surjective. The proof checks the blowup decomposition on parameter families and absorbs its exceptional Picard factor through an actual isogeny, including positive characteristic. Decisive controls, public integration and occurrence placement remain.

The fixed-original-field surface theorem thm:ch04-surface-original-field-tate-reduction, the complete Hilbert-polynomial alternative cor:ch04-surface-hilbert-second-proof, and cor:ch04-surface-geometric-tate have all passed full root mathematical reads. Their source reconciliation and separate-method packet are frozen. Bibliography integration, placement and the two-edition build of these additions remain.

The broader integral clauses now have full separately reviewed production candidates: thm:ch04-integral-universal-action, prop:ch04-integral-tate-isogeny and ex:ch04-ordinary-frobenius-original-field. The first proves the general-ring primitive decomposition and unique matrix-algebra action with the prescribed degree projectors, including arbitrary scalar extension and a distinct longest-string proof. The Tate argument gives the integral Galois exact sequence and lattice index, distinguishes the index from the inverse denominator, and constructs the split ordinary Frobenius example over F5 itself. The primary-source and finite-field control receipts are retained. Small precision/citation edits and integration remain. The full mixed curve-correspondence/Poincare normalization package C.4b is still separate.

The unrestricted quaternionic independent reproof remains open. Its worker has frozen a new one-factor semidefinite Schur proof and a terminal-boundary extension under explicit constraints; root's complete reading of those new arguments remains pending. They are not represented as the unrestricted theorem.

## Corrections and exact scope findings

The prescribed-axis blowup citation is corrected to SGA5, VII, Theorem 8.1 and Corollary 8.3, pp.327-328, with the actual exceptional maps in Proposition 8.5(b), pp.330-332. VII, 7.2 is the weak-Lefschetz input, not that blowup formula. Ambrosi's geometric/arithmetic Tate formulation is Conjecture 1.1.1, not a definition. These are locator corrections, with the actual bounded openings retained.

Milne's 2022 Abelian Varieties, Remark 8.5, p.14, displays a general product splitting of p-torsion group schemes that fails in nonordinary cases. The tangent-space calculation and the separate curve y^2=x^3-x over the algebraic closure of F3 give an adverse case: its 3-torsion has rank nine, one geometric point and tangent dimension one, whereas the displayed alpha_3 product would have tangent dimension two. This source-control correction is recorded separately and has not yet been integrated into the public chapter. The ordinary example and denominator theorem do not use that display.

The whole-inventory S3/S4/S5 census retains 53 selected master rows and all 16 main formal versions. It identifies additional partial SL-04 and SL-09 clauses without absorbing their exterior-contraction and classical-order-index claims. C.4b's original u_Z:B_X to A_Y direction, dual realization and torsion quotient are retained; its unavailable original global field/base-point context is not silently supplied by a later chapter.

The checker found two placed incidence aliases missing from the back-link table. Five rows now retain those original eids while pointing to the explicit cleanup survivors. The obsolete flat-catalog numbers and exact same_as evidence are retained. No mathematical statement or prior event was changed.

## Production and continuing gates

The accepted PDFs now have 400 and 405 pages. Each final log has zero horizontal boxes above 2pt, zero vertical overflows, zero missing characters and zero unresolved references. Root actually viewed every new axis page in each edition and a spread sample across the tome, then all ten corrected contents pages. All 795 noncontents pages are pixel-identical to the inspected production pair. Earlier spacing trials and failed checks remain in the record. The unchanged mechanical checker now reports complete; this does not certify the full tome, whose report remains INCOMPLETE.

Reviews 14 and 15 record substantive required-proof progress, with complete dated snapshots of all row states. Consecutive reviews without movement: 0. Next review: 05:15 UTC (06:15 Berlin), 6 December 2026.

This is one complete ZIP, with every current deliverable and work record. Historical renders and preserved builds are losslessly encoded with exact paths, sizes and hashes; code/restore_historical_assets.py restores them. No earlier checkpoint ZIP and no unchanged attached or external source copy is included. The checkpoint delay is documented with actual execution and save times; no event is backdated.

A separate unrestricted quaternionic proof or counterexample, or the unavailable original C_cycles.tex context named in the exact locator records, would move current gates. These requests do not suspend work.
""")
with (root/'OPEN_DECISIONS.md').open('a') as f:
    f.write(f'\n## {now.isoformat()} - Checkpoint 19 complete streamed freeze\n\nThe checkpoint became due during the documented environment failure. All retained analytic work was physically persisted after access returned, and the complete current dual build and its visual corrections were finished before this actual freeze. The package uses the validated full streaming format and standard LZMA preset 6 because the preceding package was within 18,357,030 bytes of the upload limit and the new required images alone add 15,887,909 bytes. No result, script, log, earlier checkpoint or unique historical artifact is omitted or altered to fit. All workers have acknowledged a write hold. Root also holds the deliverable tree unchanged until the streaming writer completes its full postconstruction file-set and hash verification. External verification/save receipts are added only after that frozen interval.\n')
with (root/'PROGRESS_LEDGER.md').open('a') as f:
    f.write(f'\n## {now.isoformat()} - Checkpoint 19 freeze\n\nThe complete current state is frozen with {counts["inventory"]} inventory rows, {counts["check_events"]} events, {counts["library_links"]} compiled back-link rows and accepted 400/405-page editions. The supplied checker reports complete at its mechanical scope; the tome is INCOMPLETE. Review 15 has zero consecutive nonmovement reviews; the next scheduled review remains 05:15 UTC. Saving this checkpoint does not stop the work.\n')
proofs=[
 'records/derivations/ch04_surface_primaryonly_postfreeze_packet_manifest_v1.json',
 'records/derivations/ch04_surface_primaryonly_codim2_packet_manifest_v1.json',
 'records/derivations/CH04_S345_OCCURRENCE_CONCORDANCE01_2026-12-06/FREEZE_RECEIPT.json',
 'records/CH04_S2_SECOND_CURRENT_WORKER_MANIFEST_V2_2026-12-06.json',
 'records/CH04_AXES_FINAL_VISUAL_ACCEPTANCE_2026-12-06.json',
 'records/CHECKPOINT19_CHECKER_FINAL_RECEIPT.json',
]
receipt={'frozen_at_utc':now.isoformat(),'checkpoint':19,'counts':counts,
         'previous_successful_save_utc':last['successful_save_observed_utc'],
         'all_workers_write_hold_acknowledged':True,'root_write_hold_begins_after_this_receipt':True,
         'scope':'Whole current deliverable tree. No working-tree writes until streaming construction and complete posthash finish.',
         'bound_receipts':{p:hashlib.sha256((root/p).read_bytes()).hexdigest() for p in proofs},
         'output_archive':'/dev/shm/tome_ii_b_checkpoint19_20261206/TOME_II_B_checkpoint_19.zip',
         'completion_status':'INCOMPLETE'}
out=root/'records/CHECKPOINT19_FROZEN_STREAM.json';assert not out.exists()
out.write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
