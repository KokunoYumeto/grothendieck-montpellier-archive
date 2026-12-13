"""Freeze factual state and outgoing telegram for the scheduled seventeenth checkpoint."""
from datetime import datetime, timezone
from pathlib import Path
import csv, hashlib, json
import fitz

root=Path(__file__).resolve().parents[1]
now=datetime.now(timezone.utc)
due=datetime.fromisoformat('2026-12-06T00:03:25.421807+00:00')
assert now>=due
out=root/'records/CHECKPOINT_17_CONSTRUCTION_STATE.json';assert not out.exists()
listing=root/'records/CHECKPOINT_17_TELEGRAM_LISTING.json';assert listing.exists()
csv.field_size_limit(10**8)
rows=list(csv.DictReader((root/'INVENTORY.tsv').open(),delimiter='\t'))
events=list(csv.DictReader((root/'CHECK_EVENTS.tsv').open(),delimiter='\t'))
sha=lambda p:hashlib.sha256((root/p).read_bytes()).hexdigest()
pdfs={}
for name in ['TOME','TOME_WITH_HIS_TEXT']:
 p=root/(name+'.pdf');pdfs[name]={'pages':len(fitz.open(p)),'bytes':p.stat().st_size,'sha256':sha(name+'.pdf')}
visual='records/layout/ch04_initial_sections/VISUAL_REVIEW.json'
assert (root/'REPORT.md').read_text().splitlines()[0]=='INCOMPLETE'
assert json.loads((root/visual).read_text())['status'].startswith('passed')
state={'recorded_utc':now.isoformat(),'checkpoint_due_utc':due.isoformat(),
 'completion_status':'INCOMPLETE','last_accepted_telegram':'003','telegram_listing':str(listing.relative_to(root)),
 'admitted_chapters':[1,2,3],'active_drafting_chapter':4,'chapter4_admitted':False,
 'inventory_rows':len(rows),'recorded_events':len(events),'inherited_events_retained':17924,
 'original_index_rows_retained':8436,'whole_book_census_complete':False,
 'master_sha256':{p:sha(p)for p in ['INVENTORY.tsv','CHECK_EVENTS.tsv','LIBRARY_LINKS.tsv','records/INVENTORY_AMENDMENTS.jsonl','NOTATION.md']},
 'chapter3_admission':'records/CH03_CHAPTER_ADMISSION.json',
 'chapter3_open_globals':['thm:ch03-surface-integral-degree','cor:ch03-surface-pg-zero-albanese','thm:ch03-surface-chow-relation','cor:ch03-surface-tate-consequences'],
 'chapter4_current_sections':['chapters/04_standard_conjectures.tex','chapters/04_integral_operators.tex','chapters/04_isogeny_denominators.tex','chapters/04_affine_trace.tex'],
 'chapter4_gates':{
  'S1':'Complete source-informed proof has been read by root; a route-informed root continuation is frozen with its earlier exposure disclosed. The separate clean full reproof remains unsuccessful, although its numerical/geometric amplification is proved. Exact primary input comparison continues.',
  'S2':'Complete k<=2 proof and further diagonal/residual-degree3 cases are frozen. Root has read the complete inherited higher-degree proof after its own partial freezes. The separate source-informed audit now submits complete strict-prefix and boundary reconstructions in v6/v7; full root verification and complete unexposed reproof are still pending. No general theorem is admitted.',
  'S3_S4_S5':'All three exact proofs are now in the chapter with eight stable statements/examples. Root comparison, separate statement-only reproof, exact computation rerun and dual visual gate pass. Fourteen actual per-label check events have been appended. Inventory occurrence adjudication is not complete.',
  'S6':'Root and fresh worker independently froze the full cycle-family fixed-part route. The worker completed the finite-data descent appendix after classical lookup and disclosed generic root feedback. Root read both notes, the full inherited proof and the principal primary descent statements; no defect identified. Production placement and credit/source-end checks remain pending.',
  'S7':'Root and a new isolated worker have frozen initial independent attempts. Gram positivity, parity and axis Lefschetz formulas are derived; full prescribed-base-locus monodromy, density-half simultaneous spectral selection and tensor positivity remain open gates.',
  'scope':'All277 extracted structural text units have individual reviews, covering834/840 structural occurrences; six mixed examples/remarks remain quarantined. Historical boundary clauses are being reviewed in append-only batches. All86 incoming transfers have separate dispositions. Coverage is not mathematical admission.'},
 'pdfs':pdfs,'visual_receipt':visual,'visual_sha256':sha(visual),
 'mechanical_checker_result':(root/'logs/tome_done_ch04_first_sections.txt').read_text().strip(),
 'mechanical_checker_is_book_completion':False,
 'latest_scheduled_review':'records/PROGRESS_REVIEW_10.json','next_review_utc':'2026-12-06T00:15:00Z',
 'previous_saved_checkpoint':'TOME_II_B_checkpoint_16.zip',
 'previous_saved_checkpoint_library_file_id':'libfile_fde3_f-f064897786708191a934db0e7464201d_c6789dc4b4d481919ad633aabe6d84d0',
 'model':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed; no human verification',
 'archive_policy':'All deliverables and work records; no earlier ZIP, unchanged attachment, external paper/scan or external plaintext extraction.'}
with out.open('x') as f:json.dump(state,f,indent=2);f.write('\n')
message=f'''# TOME II B — checkpoint 17 outgoing telegram

Status: INCOMPLETE. Incoming001–003 are accepted; a fresh folder listing is recorded. Chapters1–3 remain admitted at their exact recorded scopes. Chapter4 is active and is not admitted. Inventory:{len(rows)} rows; event ledger:{len(events)} rows, preserving all17,924 inherited events. Work continues after this save.

Since checkpoint16, the first Chapter4 sections have been written and checked. thm:ch04-integral-lefschetz-algebra proves the integral full product of unit-string matrix algebras by both bottom-threshold projectors and the distinct longest-block method. prop:ch04-isogeny-inverse-denominator proves that the exact inverse denominator is the full kernel-scheme exponent, including inseparable kernels, with exact prime support. prop:ch04-gysin-trace-remainder identifies the actual boundary kernel, correct Tate twist and sign, and ordered middle tensor power. Root read the entire separate frozen reproof and computation program and reran the program; output matches exactly after JSON normalization. Fourteen append-only check events bind the three proofs and five associated statements/examples to their printed labels. No mixed source row is discharged merely by sharing one of these labels.

S6/source label thm-bl-heights-h has a complete fresh proof submission for all the stated smooth-axis pencils, not only Lefschetz pencils. Root independently obtained the same family/norm/closure/axis-absorption route before comparison. The new proof supplies finite purely inseparable descent of the actual incidence data by a normed integral test, a closed abelian image, and finite line-bundle data. This additional construction follows disclosed generic post-freeze feedback and is not falsely attributed to Saito. Root has read the complete submission and its main primary inputs and identified no defect; source-end checking, credit comparison and production placement remain pending. A type(3,3) curve on a product of elliptic curves checks that middle-range finite kernel cannot be strengthened to an isogeny: the Picard dimensions are2 and10.

S1/E:IIIA_04_SURFACES:thm-surface-criterion has a complete source-informed route over the original finite field. Root has now read it and frozen a separately disclosed route-informed continuation. The clean worker proves the high-degree simply-connected numerical amplification but did not complete reduction from an arbitrary surface. This verification gate remains open.

S2/B-LA:quaternionic-cone: the k<=2 proof is complete and frozen, with additional diagonal residual-degree3 cases. A source-informed audit now submits complete higher-degree strict-prefix joint-Schur and boundary-filtration reconstructions in its frozen v6/v7 notes. In the boundary argument, the i=1 term needs an explicit regularized lower-weight module that the short inherited proof does not spell out; the detailed reconstruction retains it. Root has not yet audited the full new v6/v7 packet, and no full higher-degree admission is claimed. Scalar hyperbolicity alone is insufficient: an exact eight-variable square-zero example has positive scalar polynomial but a primitive exterior square of negative sign. This is a counterexample to that proposed shortcut, not to the stated sequential-product theorem. Root reran its exact primitive and negative-square calculation from definitions, with a failing perturbation control.

S7, the standalone prescribed-axis target, has root and fresh-worker first attempts frozen before inherited proof comparison. The explicit prescribed classes have a positive signed Gram matrix for large degree; parity and axis inverse formulas are derived. Full orthogonal monodromy, the density-half simultaneous Frobenius selection and all-power tensor positivity remain the main gates. The same coefficient-prime and product-polarization quantifiers are retained.

The chapter census now has individual exact-text review of277 structural units covering834/840 structural occurrences, with six mixed examples/remarks separately quarantined. All86 earlier transfers have explicit dispositions. Historical clauses continue to be reviewed; these documentary counts are not proofs.

Source corrections since the previous message: root has now verified the degree-two failure in Harvey–Lawson0912.5220v2 Corollary2.32 p21, with p(x,y)=xy and direction(1,1); the m>=3 correction is proved in the frozen notes. The SGA4-half negative smooth orientation remains a supplied-transcription inconsistency only; no error in the original printed edition is asserted. The earlier Chapter1 trace formula uses the correct convention.

Both PDFs pass the current partial-chapter typesetting gate:main{pdfs['TOME']['pages']} pages,reader{pdfs['TOME_WITH_HIS_TEXT']['pages']} pages. The first new build had three horizontal overflows above2pt in each edition; all were repaired. There are now none, and no missing characters, vertical overflows or unresolved references. All693 pages were compared with the admitted baseline:611 are pixel-identical; all82 changed pages plus a whole-book sample were actually viewed, and the repaired overflow pages were separately inspected full size. The unchanged mechanical checker prints complete; the tome remains INCOMPLETE.

The next substantive review is00:15UTC on6December (01:15Berlin). Sources that could move gates: a complete unexposed surface reduction, a full independently reconstructed quaternionic boundary induction at the exact cone hypotheses, and precise prescribed-base-locus monodromy/Frobenius-torus inputs for S7. The earlier missing/truncated source witnesses remain requested. No request suspends the work.
'''
with (root/'TOME_II_B_checkpoint_17_out.md').open('x') as f:f.write(message)
with (root/'REPORT.md').open('a') as f:
 f.write(f'\n## {now.isoformat()} — Scheduled checkpoint17 state\n\nThe tome remains INCOMPLETE. Chapters1–3 retain their recorded admissions; Chapter4 has its first three checked sections and a344/349-page dual build, but its complete census and main proof gates are unfinished. The fourteen new per-label events leave every earlier ledger byte unchanged. S6 has a complete submitted argument with root comparison; S1 and S2 retain their explicit independent-verification gates, and S7 is under fresh reconstruction. Full state:records/CHECKPOINT_17_CONSTRUCTION_STATE.json. The next hourly review is00:15UTC on6December. Work continues after the save.\n')
print(json.dumps({'recorded_utc':now.isoformat(),'rows':len(rows),'events':len(events),'pdf_pages':{k:v['pages']for k,v in pdfs.items()}},indent=2))
