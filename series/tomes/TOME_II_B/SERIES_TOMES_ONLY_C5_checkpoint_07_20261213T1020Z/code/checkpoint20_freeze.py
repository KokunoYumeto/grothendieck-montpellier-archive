"""Freeze a full, explicitly incomplete checkpoint without concealing checker gates."""
from pathlib import Path
from datetime import datetime, timezone, timedelta
import csv, hashlib, json

R=Path(__file__).resolve().parents[1]
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
 return h.hexdigest()
now=datetime.now(timezone.utc)
last=json.loads((R/'records/TOME_II_B_checkpoint_19_save_receipt.json').read_text())
assert now>=datetime.fromisoformat(last['successful_save_observed_utc'])+timedelta(minutes=45)
assert (R/'REPORT.md').read_text().splitlines()[0]=='INCOMPLETE'
assert not (R/'PACKAGE_MANIFEST.json').exists()
check=json.loads((R/'records/CHECKPOINT20_CHECKER_FINAL_RECEIPT.json').read_text())
assert check['source_checker_unchanged'] and check['result']=='not complete: 1 problems'
assert check['quote_candidates_before_sha256']==check['quote_candidates_after_sha256']
visual=json.loads((R/'records/layout/ch04_noether_locator_20261206/ACTUAL_VISUAL_REVIEW.json').read_text())
for name,d in visual['editions'].items():assert sha(R/(name+'.pdf'))==d['pdf_sha256']
manifests=[
 'records/derivations/ch04_surface_primaryonly_picalb_packet_manifest_v1.json',
 'records/CH04_S2_SECOND_CURRENT_WORKER_MANIFEST_V6_2026-12-06.json',
 'records/derivations/ch04_surface_primaryonly_s1_full_occurrence_checkpoint_manifest_v1.json']
verified=[]
for name in manifests:
 p=R/name;d=json.loads(p.read_text())
 for item in d['files']:
  q=R/item['path'];assert q.stat().st_size==item['bytes'] and sha(q)==item['sha256'],q
 verified.append({'path':name,'sha256':sha(p),'files_verified':len(d['files'])})
initial=R/'records/reproofs/surface_strictness_second_statement_only_initial_20261206.md'
assert sha(initial)=='cb5ef608f47094b5f8b31c07d3d0d8e7547aa546f0dd15ebd8a53d4bc824b797'
csv.field_size_limit(10**8)
count=lambda p:sum(1 for _ in csv.DictReader((R/p).open(),delimiter='\t'))
counts={k:count(p) for k,p in [('inventory','INVENTORY.tsv'),('check_events','CHECK_EVENTS.tsv'),('library_links','LIBRARY_LINKS.tsv')]}
assert counts=={'inventory':9753,'check_events':18647,'library_links':107},counts
gate={
 'at_utc':now.isoformat(),'checker_result':check['result'],'mathematical_admission':False,
 'missing_printed_library_bindings':[
  {'eid':'E:HODGE_MEETS_OUR_AG:lem:centresgram','number':'766.62','label':'prop:ch04-axes-gram-polynomial'},
  {'eid':'E:HODGE_MEETS_OUR_AG:lem:centresmonodromy','number':'766.77','label':'prop:ch04-axes-coherent-full-orthogonal'},
  {'eid':'E:HODGE_MEETS_OUR_AG:lem:frobeniustorus','number':'766.91','label':'lem:ch04-axes-maximal-torus-open'},
  {'eid':'E:HODGE_MEETS_OUR_AG:lem:pairtensors','number':'766.104','label':'prop:ch04-axes-positive-diagrams'}],
 'cleanup_verification':'All four exact original cleanup records were opened. Each has empty same_as, no dropped flag and action keep. None may silently be relabelled as a merged alias of a 465-series result.',
 'next_action':'Add each retained number beside the appropriate strongest printed statement, with all split destinations where relevant; rebuild both editions and add the exact compiled back-links. Preserve the present failed checker output.',
 'checkpoint_decision':'The time-based full checkpoint is overdue and preserves the exact current incomplete state. The final-book checker is not altered or represented as passed. This is not a chapter admission or a final deliverable.'}
p=R/'records/CHECKPOINT20_OPEN_LIBRARY_BINDINGS.json';assert not p.exists();p.write_text(json.dumps(gate,indent=2)+'\n')
with (R/'REPORT.md').open('a') as f:
 f.write('\n### Current mechanical gate at checkpoint 20\n\nThe unchanged supplied checker reports not complete: one problem, namely four placed S7 occurrences without their own printed-number back-links. The missing retained numbers are 766.62, 766.77, 766.91 and 766.104. Their cleanup records have no merge destination, so they cannot be silently assigned the existing 465-series numbers. The exact four identities and required repair are in records/CHECKPOINT20_OPEN_LIBRARY_BINDINGS.json. The current quotation candidate table is byte-identical to the previously reviewed one. This complete time-based checkpoint preserves that unresolved gate; no checker pass is claimed.\n')
out=R/'TOME_II_B_checkpoint_20_out.md';assert not out.exists()
out.write_text(f'''# Tome II B — checkpoint 20 outgoing telegram

Status: INCOMPLETE. Incoming messages 001–003 remain accepted. The fresh authorized-folder listing contains no later message. Chapters 1–3 remain admitted at their recorded scopes. Chapter 4 remains the sole active chapter. The inventory has {counts['inventory']} rows, the event ledger {counts['check_events']} rows, and the current compiled result-link table {counts['library_links']} rows. Work continues after this checkpoint.

## Required work advanced since checkpoint 19

The prescribed-axis proof now has exact whole-occurrence placement for fifteen original rows and eighteen separately scoped auxiliary rows, with eighty-nine current check events. Prior events remain intact. Twenty-seven printed formal results are distinguished from ten partial source bindings, which were not admitted as whole statements. The completed production remains restricted to its explicit positive rational product polarizations and does not settle a separate all-ample claim.

The original-field surface reduction, its distinct Hilbert-polynomial proof, and its geometric Tate consequence are integrated in both editions. The general-ring universal divided-power action and the integral Tate-isogeny/ordinary-Frobenius clauses are also integrated. Both editions passed full mathematical production reads, stable dual builds and actual visual review. The current PDFs contain 434 and 439 pages. Exact S1/S3/S4/S5 occurrence binding is still separate and pending.

The complete mixed Picard–Albanese correspondence package C.4b now has a physically frozen separate statement-only initial derivation, a full source-verified proof, and a complete public candidate. Root read each complete proof and the public candidate, checking the two odd-degree signs, the actual morphism P_X to A_Y, the torsion quotient, the scheme-theoretic inverse denominator, the exact integral index, and the mixed ample realization in arbitrary characteristic. The characteristic-two and infinitesimal-kernel boundaries are explicit. The full proof is approved mathematically for public integration; integration and exact occurrence placement remain.

The ordinary-power integral order clause SL-09 now has a separate statement-only proof, exact lattice controls and a complete constructive public candidate. The fixed-lattice corner description gives indices 1, 32 and 483729408 for n=1,2,3. The rank-two and rank-three fiber-product descriptions are proved in both directions using actual integral generators before the index is counted. Root reviewed the entire argument. The rational projector control fails integrally as required. Public integration remains.

The original-field codimension-two trace argument has a fully reviewed public rewrite. It proves equality of the image of actual restriction with the image of the K/k-trace map over K=k(t), and surjectivity of the induced ambient-to-trace map; it does not assert that the latter has finite kernel. Exact blowup sign and normalized-family controls passed. The source scope uses the full étale Lefschetz statement and finite generation of the Néron–Severi group, without assuming torsion-freeness. Integration and placement remain.

## Corrections and newly exposed required clauses

The Noether-formula citation was corrected from an unsuitable SGA6 locator to Borel–Serre (1958), §1 p.97 and §7 p.113. The source scope includes arbitrary characteristic. Only one page in each edition changed; both were actually inspected. All remaining pages are pixel-identical to the accepted baseline.

For C.4b, the polarization pullback identity is in Milne's Abelian Varieties (2022), the proof of 16.2(d), p.30. The integral-isomorphism criterion now explicitly repeats the isogeny hypothesis. The inverse denominator concerns the full finite kernel scheme, not only its geometric points; the retained Frobenius control detects this distinction.

The full source-paper census for the simply connected surface reduction has seventeen formal occurrences, rather than the earlier selected twelve. It exposes the required cyclic strictness proposition prop-surface-strictness: surfaces with H1(O)=0, very ample canonical bundle and arbitrarily large numerical invariants close to K²/c2=1 can still have nontrivial finite geometric fundamental group. Root and a separate worker each wrote and physically froze a derivation before reading that printed proof. They use distinct amplification routes. Their exact classical-source checks, inherited comparison, controls and public integration are still open; the proposition is not yet admitted.

The unrestricted quaternionic independent reproof remains open. The separate worker has complete bounded reductions through rank two and short strict products. Its new primary-source audit shows that replacing an actual Lefschetz summand by a cyclic numerical subquotient is an invalid shortcut: a retained known-positive module has a negative primitive square in the proposed cyclic quotient. This is a control against that proof route, not a counterexample to the required unrestricted statement. Optional extensions are not counted as progress on the complete tome.

The unchanged finish checker currently reports one problem: four S7 occurrences now placed in the inventory lack their own printed result-library back-links (766.62, 766.77, 766.91 and 766.104). Their cleanup records retain them and do not merge them into the 465-series entries already displayed. The exact failed output is preserved. The next production edit adds the retained numbers and their compiled links. No checker pass is claimed for this checkpoint.

## Verification and continuing work

Both final build logs have zero horizontal boxes above 2pt, zero vertical overflows, zero missing characters and zero unresolved references. All quotation candidates are unchanged from the reviewed table. The full-inventory review 17 records substantive proof progress and zero consecutive reviews without movement. Every packet carries its actual freeze/save times, separately from any earlier in-memory review. No human check is claimed.

The next work is the four back-link repair, integration of the accepted SL-09/C.4b/codimension-two proofs, strictness verification, exact S1/S3/S4/S5 placement and the remaining Chapter 4 proof gates. The unrestricted quaternionic separate derivation and the distinct broader canonical clauses remain explicit. Later chapters have not been drafted out of order. An original-field or all-characteristic source resolving a named open gate may help, but no request suspends work.
''')
receipt={'freeze_prepared_utc':now.isoformat(),'prior_successful_checkpoint':19,
 'worker_write_holds':['ch04_surface_primaryonly','ch04_quaternionic_clean_second','ch04_classical_order_second'],
 'verified_worker_manifests':verified,'counts':counts,
 'visual_acceptance':'records/layout/ch04_noether_locator_20261206/ACTUAL_VISUAL_REVIEW.json',
 'checker_result':check['result'],'checker_not_bypassed':True,'completion_status':'INCOMPLETE',
 'new_source_statement_initial_sha256':sha(initial),
 'archive_policy':'Full current deliverable tree; no previous checkpoint ZIP, unchanged supplied source, or full external-paper extract.'}
p=R/'records/CHECKPOINT20_FREEZE_RECEIPT.json';assert not p.exists();p.write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
