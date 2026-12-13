"""Freeze factual state and outgoing telegram for the scheduled sixteenth checkpoint."""
from datetime import datetime, timezone
from pathlib import Path
import csv, hashlib, json
import fitz

root = Path(__file__).resolve().parents[1]
now = datetime.now(timezone.utc)
due = datetime.fromisoformat('2026-12-05T23:12:03.286299+00:00')
assert now >= due
out = root / 'records/CHECKPOINT_16_CONSTRUCTION_STATE.json'
assert not out.exists()
listing = root / 'records/CHECKPOINT_16_TELEGRAM_LISTING.json'
assert listing.exists()
assert (root / 'records/CH03_CHAPTER_ADMISSION.json').exists()
csv.field_size_limit(10**8)
rows = list(csv.DictReader((root / 'INVENTORY.tsv').open(), delimiter='\t'))
events = list(csv.DictReader((root / 'CHECK_EVENTS.tsv').open(), delimiter='\t'))
sha = lambda p: hashlib.sha256((root / p).read_bytes()).hexdigest()
pdfs = {}
for name in ['TOME', 'TOME_WITH_HIS_TEXT']:
    p = root / (name + '.pdf')
    pdfs[name] = {'pages': len(fitz.open(p)), 'bytes': p.stat().st_size, 'sha256': sha(name + '.pdf')}
visual = 'records/layout/ch03_admission_proof_anchors/VISUAL_REVIEW.json'
assert (root / 'REPORT.md').read_text().splitlines()[0] == 'INCOMPLETE'
state = {'recorded_utc': now.isoformat(), 'checkpoint_due_utc': due.isoformat(),
         'completion_status': 'INCOMPLETE', 'last_accepted_telegram': '003',
         'telegram_listing': str(listing.relative_to(root)),
         'admitted_chapters': [1, 2, 3], 'active_drafting_chapter': 4,
         'chapter4_production_tex_written': any((root / 'chapters').glob('04*.tex')),
         'inventory_rows': len(rows), 'recorded_events': len(events),
         'inherited_events_retained': 17924, 'original_index_rows_retained': 8436,
         'whole_book_census_complete': False,
         'master_sha256': {p: sha(p) for p in ['INVENTORY.tsv', 'CHECK_EVENTS.tsv', 'LIBRARY_LINKS.tsv', 'records/INVENTORY_AMENDMENTS.jsonl']},
         'chapter3_admission': 'records/CH03_CHAPTER_ADMISSION.json',
         'chapter3_admission_sha256': sha('records/CH03_CHAPTER_ADMISSION.json'),
         'chapter3_open_globals': ['thm:ch03-surface-integral-degree', 'cor:ch03-surface-pg-zero-albanese', 'thm:ch03-surface-chow-relation', 'cor:ch03-surface-tate-consequences'],
         'chapter4_gates': {
             'S1': 'Root and fresh strict first attempts remain incomplete at the arbitrary-surface reduction. A separate complete source-informed reconstruction is frozen after disclosed incidental snippets; root full comparison and clean complete reproof remain pending.',
             'S2': 'The worker has frozen a complete k<=2 proof and exact special cases, controls and failed proof routes. Higher exterior degree remains unproved. Root full review of that new packet remains pending.',
             'S3_S4_S5': 'Root first derivations and a separate complete statement-only frozen reproof exist. Exact independent finite controls pass. Full root receipt/proof comparison and chapter placement remain pending.',
             'additional_operators': 'Root froze degree/string-projector and order-two derivations, then read the three matching proof environments. Earlier exposure to elementary decomposition and annihilator prose is explicit. No Chapter4 master admission yet.',
             'scope': '57 canonical IDs in59 exact statement versions,306 source occurrences and86 prior transfers are mapped.775 master boundary candidates and840 structural occurrences are still under adjudication. Incidence and axes standalone prompts are being completed.'},
         'pdfs': pdfs, 'visual_receipt': visual, 'visual_sha256': sha(visual),
         'mechanical_checker_result': (root / 'logs/tome_done_ch03_admission_after_exact_labels.txt').read_text().strip(),
         'mechanical_checker_is_book_completion': False,
         'latest_scheduled_review': 'records/PROGRESS_REVIEW_09.json',
         'next_review_utc': '2026-12-05T23:15:00Z',
         'previous_saved_checkpoint': 'TOME_II_B_checkpoint_15.zip',
         'previous_saved_checkpoint_library_file_id': 'libfile_fde3_f-66473aaecba88191a5afd2b349d51be7_c6789dc4b4d481919ad633aabe6d84d0',
         'model': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed; no human verification',
         'archive_policy': 'All deliverables and work records; no earlier ZIP, unchanged attachment, external paper/scan or external plaintext extraction.'}
with out.open('x') as f: json.dump(state, f, indent=2); f.write('\n')
message = f'''# TOME II B — checkpoint 16 outgoing telegram

Status: INCOMPLETE. Incoming001–003 are accepted; the fresh folder listing is recorded. Chapters1,2 and3 are admitted at their exact scopes. Chapter4 is active. Current inventory:{len(rows)} rows; event ledger:{len(events)} rows, preserving all17,924 inherited events. Work continues after the save.

Since checkpoint15, the Chapter3 V2 packet was reviewed and applied:137 amendments,275 new rows,144 existing-evidence imports and62 compiled library placements. The exact-label finish check exposed58 documentary binding omissions, now repaired by58 append-only imports of actual earlier checks. Seven already written proofs also lacked the checker-recognized proof anchors. These repairs add no mathematical proof claim. The notation map now includes513 overlapping source occurrences. Four global surface statements remain OPEN: thm:ch03-surface-integral-degree; cor:ch03-surface-pg-zero-albanese; thm:ch03-surface-chow-relation; cor:ch03-surface-tate-consequences. The complete proposed argument remains printed, with three unsuccessful strict reconstructions preserved.

The current master correction also distinguishes actual field-rational marked points from rational Chow marks, preserves project ownership of the global surface assertions, and corrects stale proposal-only metadata. V1 and every earlier event remain unchanged. The exact per-row correction records and root approvals are retained.

Chapter4 new proof work: S3/B-LA:universal-ring has a complete integral matrix-unit construction, independently reproduced, with distinct longest-block and bottom-projector methods now compared. The normalization control fails as required: ordinary sl2 lowering gives dimension7 rather than14 at n=2 over F2. S4/B-PA:exponent and E:RESEARCH_SA06:C.4b have a frozen full-kernel-scheme descent proof of the inverse denominator. S5/WB-0001.009 has a frozen compact-support Gysin-kernel trace proof with the exact twist and sign. Separate source/finite-control verification is complete; root full comparison and production placement are still pending.

S1/E:IIIA_04_SURFACES:thm-surface-criterion has a complete source-informed reconstruction, with the original field retained. Its worker disclosed accidental target-paper search snippets after the initial freeze. A new isolated worker independently proved the numerical/geometric amplification and continues the arbitrary-surface reduction. No complete clean main reproof is claimed. S2/B-LA:quaternionic-cone now has a worker-frozen proof for exterior degree k<=2, plus exact boundary cases and tests. The general k>=3 gate is still open; finite tests are not a proof.

New source issues reported by the independent checks: Harvey–Lawson arXiv0912.5220v2 Corollary2.32 p.21 has a degree-two endpoint problem for edge preservation, detected by p(x,y)=xy and interior direction(1,1); the worker supplies the corrected m>=3 argument needed for its local proof. Root's source comparison is pending at this snapshot. The supplied SGA4-half French Cycle2.3.1 line907 uses a negative smooth dualizing twist/shift, inconsistent with the subsequent calculation and SGA4 XVIII3.2.5. This is recorded only as a supplied-transcription inconsistency; the original printed edition has not been checked. The trace proof uses the consistent positive smooth orientation.

Both PDFs remain the fully checked Chapter1–3 builds: main{pdfs['TOME']['pages']} pages, reader{pdfs['TOME_WITH_HIS_TEXT']['pages']} pages. There are no overflows above2pt, missing characters, vertical overflows or unresolved references. All675 page texts match the pre-anchor build;673 page images match exactly. Two first-line spacing changes were separately viewed full size and accepted. The initial all-pixel-identity assertion failed and is retained honestly. The unmodified checker prints complete; the tome is still INCOMPLETE.

The next substantive review is23:15UTC (00:15Berlin,6December). Material that could move open gates: a fully independent complete-chain surface argument at the printed hypotheses; a general higher-degree quaternionic exterior proof or admissible counterexample; complete source witnesses for the previously listed truncated index records and missing manuscript leaves. These requests do not suspend the work.
'''
with (root / 'TOME_II_B_checkpoint_16_out.md').open('x') as f: f.write(message)
with (root / 'REPORT.md').open('a') as f:
    f.write(f'\n## {now.isoformat()} — Scheduled checkpoint16 state\n\nThe tome remains INCOMPLETE. Chapters1–3 are admitted at their recorded scopes, with four global surface statements OPEN. Chapter4 is active; its independent first derivations, complete three-target reproof and incomplete main-theorem gates are documented in records/CHECKPOINT_16_CONSTRUCTION_STATE.json. The two current PDFs remain the admitted335/340-page build. The next hourly substantive review is23:15UTC. This checkpoint does not stop the work.\n')
print(json.dumps({'recorded_utc': now.isoformat(), 'rows': len(rows), 'events': len(events),
                  'admitted_chapters': [1, 2, 3], 'active_chapter': 4}, indent=2))
