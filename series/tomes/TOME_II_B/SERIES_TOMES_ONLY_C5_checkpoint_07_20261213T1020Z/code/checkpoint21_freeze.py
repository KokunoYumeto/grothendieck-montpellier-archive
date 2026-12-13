"""Prepare the full time-based checkpoint after an explicit all-worker write hold."""
from pathlib import Path
from datetime import datetime,timezone
import csv,hashlib,json
R=Path(__file__).resolve().parents[1]
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
now=datetime.now(timezone.utc)
last=json.loads((R/'records/TOME_II_B_checkpoint_20_save_receipt.json').read_text())
assert now>=datetime.fromisoformat(last['next_checkpoint_not_before_utc'])
assert (R/'REPORT.md').read_text().splitlines()[0]=='INCOMPLETE'
assert not (R/'PACKAGE_MANIFEST.json').exists()
check=json.loads((R/'records/CHECKPOINT21_CHECKER_FINAL_RECEIPT.json').read_text())
assert check['source_checker_unchanged'] and check['result']=='complete' and check['returncode']==0
assert check['quote_candidates_before_sha256']==check['quote_candidates_after_sha256']
visual_path=R/'records/layout/ch04_post20_spacing_final_20261206/ACTUAL_VISUAL_REVIEW.json'
visual=json.loads(visual_path.read_text())
for stem,d in visual['editions'].items():
 assert sha(R/(stem+'.pdf'))==d['pdf_sha256']
 assert sha(R/(stem+'.log'))==d['log_sha256']
verified=[]
# The two newly completed packets have different deliberately explicit schemas.
p=R/'records/derivations/ch04_surface_primaryonly_picalb_unscaled_and_jacobian_candidate_v1_2026-12-06_receipt.json'
d=json.loads(p.read_text())
for item in d['artifacts']+[d['writer'],d['unchanged_initial']]:
 q=Path(item['path']);assert q.stat().st_size==item['bytes'] and sha(q)==item['sha256']
verified.append({'receipt':str(p.relative_to(R)),'sha256':sha(p),'files_verified':len(d['artifacts'])+2})
p=R/'records/derivations/CH04_S345_OCCURRENCE_PLACEMENT_SECOND_V2_2026-12-06/RECEIPT.json'
d=json.loads(p.read_text())
for name,item in d['files'].items():
 q=p.parent/name;assert q.stat().st_size==item['bytes'] and sha(q)==item['sha256']
verified.append({'receipt':str(p.relative_to(R)),'sha256':sha(p),'files_verified':len(d['files'])})
candidates=list((R/'records').glob('CH04_S2_SECOND_CURRENT_WORKER_MANIFEST_V*_2026-12-06.json'))
p=max(candidates,key=lambda x:int(x.name.split('_MANIFEST_V')[1].split('_')[0]));d=json.loads(p.read_text())
n=0
for item in d['files']:
 q=Path(item['path'])
 if not q.is_absolute():q=R/q
 if '__pycache__' in q.parts:continue
 assert q.stat().st_size==item['bytes'] and sha(q)==item['sha256'],q
 n+=1
verified.append({'receipt':str(p.relative_to(R)),'sha256':sha(p),'files_verified':n,'runtime_caches_not_deliverables':True})
csv.field_size_limit(10**8)
counts={k:sum(1 for _ in csv.DictReader((R/p).open(),delimiter='\t')) for k,p in [('inventory','INVENTORY.tsv'),('check_events','CHECK_EVENTS.tsv'),('library_links','LIBRARY_LINKS.tsv')]}
assert counts=={'inventory':9753,'check_events':18647,'library_links':114}
tel={'observed_utc_approx':'2026-12-06T07:35:00Z','precision':'Minute-level observation from the actual successful read-only listing, not a server-completion timestamp.','folder_id':'1mEpCYL_gM5fhmFLo8XxhxAUV8VFn0hj7','last_accepted':'003','listed':[{'name':'TOME_II_B_in_003.md','id':'1We3H0ukDyr05GjJOog7MTGqf0Cdw-zFY'},{'name':'TOME_II_B_in_002.md','id':'1PkXggNN0xRMkWBdGDf46gM9QgCrtd9ov'},{'name':'TOME_II_B_in_001','id':'1DBjaV3Gu6f3jsfUfaNg9N6fSTm3gTyNu','kind':'folder'},{'name':'TOME_II_B_in_001.md','id':'1ZYVxfUZToJRGsvNESXY9SkZo_G_Z_2Fu'}],'new_messages':0,'drive_writes':0}
p=R/'records/TELEGRAM_LISTING_CHECKPOINT21_20261206.json';assert not p.exists();p.write_text(json.dumps(tel,indent=2)+'\n')
out=R/'TOME_II_B_checkpoint_21_out.md';assert not out.exists()
out.write_text('''# Tome II B — checkpoint 21 outgoing telegram

Status: INCOMPLETE. Incoming messages 001–003 remain accepted; a fresh authorized-folder listing found no later message. Chapters 1–3 remain admitted at their recorded scopes. Chapter 4 remains the sole active chapter. The inventory has 9,753 rows, the event ledger 18,647 rows, and the compiled result-link table 114 rows. Work continues after this checkpoint.

## Required statements integrated since checkpoint 20

The fixed-lattice weighted Lefschetz order SL-09 is now printed with its full all-rank corner formula, indices 1, 32 and 483729408 in ranks n=1,2,3, and complete constructive small-rank fiber-product presentations. The proof distinguishes ordinary-power integral generators from unit lowering and from divided powers. The independent reproof, lattice controls, adverse projector test and inherited-method comparison are preserved. Its retained result-library number 245.17 is printed.

The complete current-scope C.4b Picard–Albanese correspondence is printed with normalized divisor/Hom classification, the actual map induced by a one-cycle, its exact Tate realization, both odd-degree signs, the rational inverse correspondence, the full finite-kernel denominator, the integral index and the separate Néron–Severi torsion obstruction. The mixed-ample corollary proves the isogeny and its ell-independent inverse. The all-characteristic proof permits infinitesimal kernels and characteristic two. Its exact independent controls include a non-diagonal matrix with Smith factors 2,2,6,6 and denominator 6, degree 144, and the required negative controls.

The original-field codimension-two pencil proposition is integrated at prop:ch04-codim-two-original-field-trace. It identifies the actual ambient restriction image with the actual K/k-trace image over K=k(t), proves surjectivity of the ambient-to-trace map and identifies the trace map onto this image as an isogeny. It does not assert finite kernel for the ambient-to-trace map. The statement-credit comparison finds the core theorem in our earlier prepared E_IIIA_02_HEIGHTS paper and records the exact classical inputs separately. No priority claim is made.

The general abelian-fibration and prescribed-finite-field surface constructions are integrated with their complete hypotheses and numerical bounds. The two distinct smooth-fibre and geometric-genus methods are retained. The arbitrary-field Hilbert-square correspondence section now includes the canonical trace/conjugation treatment in characteristic two, the integral graph compositions, the chosen ample pullback/pairing, and the complete fourfold/test-cut numerical package. The cyclic strictness proposition is integrated with both the regular-representation construction and the distinct Fermat construction. These close the previously missing S1 mathematical clauses; exact individual placement remains a separate operation.

The SL-04 contraction normalization is integrated at lem:ch04-contraction-normalization and rem:ch04-contraction-rank-four. It separates exterior contraction, weighted lowering, coefficient-one rational lowering and divided powers, with all factorials explicit. The exact definitions-based controls checked 1,365 basis vectors, 4,095 commutators, 84 explicit primitive monomials and 210 partial iterates, plus five adverse tests. The rank-four top-class computation detects the factor 2. Historical H8/cote attribution remains documentary.

## Newly identified residual clauses and corrections

The full occurrence audit found that B-PA:mixed-polarization asserts an actual unscaled polarization, stronger than the already printed scaled ample identity and isogeny. Root and a separate worker froze initial derivations before reading its inherited proof. The worker's complete candidate gives an actual line bundle from signed normalized-curve theta pullbacks, and retains the distinct inherited odd-multiplier/Bézout construction. Its exact primary inputs are opened. The candidate is preserved but has not yet been integrated or admitted.

The exact B-PA:jacobian-realization identity psi_A Z_*=(phi_Z^vee)^* requires a typed sign/transpose dictionary, even though the general correspondence theorem is already printed. Root froze a separate derivation before reading that inherited proof or the worker's new dictionary. The worker's dictionary is explicitly source-exposed at the notation-crosswalk stage and is not falsely called a new blind reproof. Both records and the complete candidate are retained for immediate comparison and integration.

The normalization proof's verbal equation reference was corrected: its CL^r identity is an unnumbered display before the numbered equation. Seven new result-library calls received explicit spacing. The retained 766.62, 766.77, 766.91 and 766.104 bindings are now printed at every relevant split destination. They were not merged into the existing 465-series numbers. All 114 printed locators were refreshed from the stable main auxiliary file. The previous checkpoint's failed checker output remains preserved.

The new candidate corrects two auxiliary locator types: Milne AV 12.2 is a lemma, and JV 6.3 is a corollary. Its odd very-ample powers use the opened EGA II 4.5.5(d) and 4.4.8, rather than a relative-ampleness citation. The exact source ledger distinguishes these verified inputs from the broader statement-credit comparison still underway.

## Exact placement and remaining gates

The S1 proposal retains all 35 rows, including all 31 known original/paper EIDs and every duplicate; no incoming EID is invented where none is located. Its general-scope and cyclic clauses are now individually routed. The S3/S4/S5 proposal retains 253 overlapping occurrence-layer rows, including 53 selected master rows, 31 unit occurrences, 69 canonical occurrences, 17 formal versions, 21 idea records, 53 SOURCE001 joins and nine selected transfers. All 41 original events and all 86 incoming records with their 86 prior adjudications remain intact. Those are occurrence layers, not a count of distinct theorems. No master admission has been made merely by generating the proposal.

The unrestricted quaternionic independent reproof remains open. Its bounded valid cases and failed proof-route controls remain in the full packet; they do not prove the unrestricted theorem. The intrinsic degree/primitive projector recovery, rational weighted envelope without supplied projectors, general ring/parameter clauses, motivic tensor and relative Chow clauses, and full IIB-C24/C25/C27 scope also retain explicit gates. Historical missing witnesses and incomplete source tails are not silently closed by a mathematical overlap.

## Build, checking and continuation

The current main and reader PDFs have 480 and 485 pages. Both have two stable full LuaLaTeX passes, zero horizontal overflows above 2pt, zero vertical overflows, zero missing characters and zero unresolved references. Root actually viewed the full 33-page focused sample in each edition and every page affected by the final reference/spacing correction. All other pages are pixel-identical to the preceding build. The larger render-only set is not described as inspected.

The unchanged supplied checker now reports complete; its exact source hash, inputs and output are recorded. The quotation-candidate table is byte-identical to the earlier reviewed empty table. This is a mechanical check of the present files, not a declaration that the tome is complete. REPORT.md still begins INCOMPLETE. Review 18 at 07:15:16 UTC recorded substantive movement on required proofs, zero consecutive reviews without movement and the next review at 08:15 UTC. Packaging is not counted as mathematical progress.

The next work is the unscaled-polarization/Jacobian comparison and integration, exact S1/S3/S4/S5 placement, and the remaining Chapter 4 proof gates. The named unavailable original witnesses, exact manuscript pages for the documentary claims, or a full proof of the unrestricted quaternionic gate could move those items; no request suspends the work. No human mathematical check is claimed.
''')
receipt={'freeze_prepared_utc':now.isoformat(),'prior_successful_checkpoint':20,'checkpoint_not_before_utc':last['next_checkpoint_not_before_utc'],'worker_write_holds':['ch04_surface_primaryonly','ch04_quaternionic_clean_second','ch04_classical_order_second'],'verified_worker_packets':verified,'counts':counts,'visual_acceptance':str(visual_path.relative_to(R)),'visual_acceptance_sha256':sha(visual_path),'checker_result':check['result'],'checker_not_bypassed':True,'completion_status':'INCOMPLETE','next_substantive_review_utc':'2026-12-06T08:15:00Z','archive_policy':'Full current deliverable tree; no previous checkpoint ZIP, unchanged supplied source, or full external-paper extract.'}
p=R/'records/CHECKPOINT21_FREEZE_RECEIPT.json';assert not p.exists();p.write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
