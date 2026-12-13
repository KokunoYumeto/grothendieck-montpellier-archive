"""Record the completed Chapter 3 scoped admission, preserving its open global statements."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json, shutil
import fitz
import numpy as np

root = Path(__file__).resolve().parents[1]
sha = lambda p: hashlib.sha256((root / p).read_bytes()).hexdigest()
load = lambda p: json.loads((root / p).read_text())
now = datetime.now(timezone.utc).isoformat()
actor = '/root; TOME_II_B; GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed; no human verification'
comparison_path = 'records/layout/ch03_admission_proof_anchors/ALL_PAGE_COMPARISON.json'
comparison = load(comparison_path)
build = load('records/BUILD_REPORT.json')
assert (root / 'logs/tome_done_ch03_admission_after_exact_labels.txt').read_text().strip() == 'complete'
assert sha('../source/tools/tome_done.py') == 'ffd9d0f3019e903f6a271b720ded0da9fc566502d72072d5eef5ba0be3940927'
assert not (root / 'records/CH03_CHAPTER_ADMISSION.json').exists()
changes = {}
for name, data in comparison['editions'].items():
    assert sha(name + '.pdf') == data['pdf_sha256']
    assert not build[name]['horizontal_overflows_above_2pt']
    assert not build[name]['vertical_overflows']
    assert not build[name]['missing_characters']
    assert not build[name]['unresolved_references']
    differences = data['pixel_and_text_differences']
    expected_page = 159 if name == 'TOME' else 164
    assert [d['page'] for d in differences] == [expected_page]
    assert all(d['observed']['text_sha256'] == d['baseline']['text_sha256'] for d in differences)
    old = fitz.open(root / 'records/history/ch03_before_proof_anchor_rebuild' / (name + '.pdf'))
    current = fitz.open(root / (name + '.pdf'))
    before = old[expected_page - 1].get_pixmap(alpha=False)
    after = current[expected_page - 1].get_pixmap(alpha=False)
    a = np.frombuffer(before.samples, dtype=np.uint8).reshape(before.height, before.width, 3)
    b = np.frombuffer(after.samples, dtype=np.uint8).reshape(after.height, after.width, 3)
    yy, xx = np.where(np.any(a != b, axis=2))
    changes[name] = {'physical_page': expected_page, 'changed_pixels': len(xx),
                     'bounding_rectangle_at_72dpi': [int(xx.min()), int(yy.min()), int(xx.max()), int(yy.max())],
                     'text_unchanged': True,
                     'manual_finding': 'The first line of the controlled-sequence derivation has a small spacing change. Full-size current-page inspection found complete text, clear margins, and no clipping or overlap.'}
visual_path = 'records/layout/ch03_admission_proof_anchors/VISUAL_REVIEW.json'
visual = {'at_utc': now, 'actor': actor, 'all_page_comparison': comparison_path,
          'comparison_sha256': sha(comparison_path),
          'initial_expectation': 'All page pixels would be identical after adding invisible labels.',
          'initial_test_outcome': 'The identity assertion failed honestly: two pages differ in a single text line. The failed expectation was not rewritten as a pass.',
          'pages_with_identical_extracted_text': 675, 'pages_with_identical_pixels': 673,
          'changed_pages_reviewed_full_size': changes,
          'current_manual_page_views': {'TOME': [153, 159, 160, 166, 208, 218, 232],
                                        'TOME_WITH_HIS_TEXT': [157, 164, 165, 171]},
          'current_view_scope': 'Root viewed both full-size changed pages and the seven main-edition anchor pages. Only the first four reader contact tiles are counted as inspected; the long contact image is not used to claim unread lower tiles.',
          'prior_coverage': 'The previous 118-edition-page review and all overflow-page views remain applicable wherever pixels match. Both exceptional current pages were separately inspected full size.',
          'prior_visual_receipt': 'records/layout/ch03_checkpoint15/VISUAL_REVIEW.json',
          'prior_visual_receipt_sha256': sha('records/layout/ch03_checkpoint15/VISUAL_REVIEW.json'),
          'blocking_layout_defects': [], 'admitted_for_current_build': True,
          'pdf_sha256': {name: data['pdf_sha256'] for name, data in comparison['editions'].items()}}
with (root / visual_path).open('x') as f:
    json.dump(visual, f, indent=2); f.write('\n')
shutil.copy2(root / 'records/BUILD_REPORT.json', root / 'records/history/BUILD_REPORT_before_ch03_final_visual_gate.json')
for name, data in comparison['editions'].items():
    build[name].update(visual_review='passed at the recorded differential and carried-forward visual scope',
                       visual_review_receipt=visual_path, pdf_sha256=data['pdf_sha256'],
                       pages=data['pages_compared'])
(root / 'records/BUILD_REPORT.json').write_text(json.dumps(build, indent=2) + '\n')
with (root / 'INVENTORY.tsv').open(newline='') as f:
    inventory = list(csv.DictReader(f, delimiter='\t'))
with (root / 'CHECK_EVENTS.tsv').open(newline='') as f:
    events = list(csv.DictReader(f, delimiter='\t'))
open_labels = ['thm:ch03-surface-integral-degree', 'cor:ch03-surface-pg-zero-albanese',
               'thm:ch03-surface-chow-relation', 'cor:ch03-surface-tate-consequences']
for label in open_labels:
    rows = [r for r in inventory if r['printed_label'] == label]
    assert rows and all('open' in r['status'].lower() for r in rows)
assert len(inventory) == 9725 and len(events) == 18537
paths = ['INVENTORY.tsv', 'CHECK_EVENTS.tsv', 'LIBRARY_LINKS.tsv', 'NOTATION.md',
         'TOME.pdf', 'TOME_WITH_HIS_TEXT.pdf', 'records/BUILD_REPORT.json',
         'records/CH03_SCOPED_APPLICATION_APPLIED.json',
         'records/CH03_ROOT_SCOPED_APPLICATION_APPROVAL_V2.json',
         'records/CH03_EXACT_LABEL_EVENTS_APPLIED.json',
         'records/CH03_EXISTING_PROOF_ANCHOR_BINDINGS.json',
         'records/CH03_NOTATION_INTEGRATION.json',
         'records/CH03_NOTATION_METADATA_CORRECTION.json',
         'records/CH03_SOURCE_LABEL_CONCORDANCE.tsv',
         'logs/tome_done_ch03_admission_after_exact_labels.txt', visual_path]
paths += [str(p.relative_to(root)) for p in sorted((root / 'chapters').glob('03*.tex'))]
admission = {'at_utc': now, 'actor': actor,
             'decision': 'Chapter 3 admitted at the individually recorded proved, conditional, known-input and unresolved scopes; Chapter 4 drafting may now begin.',
             'coverage': {'canonical_clause_placements': 50, 'result_occurrences': 184,
                          'result_ids': 66, 'index_semantic_rows': 139, 'idea_occurrences': 51,
                          'idea_ids': 17, 'earlier_chapter_transfers': 72,
                          'later_label_placements': 17, 'notation_concordance_occurrences': 513},
             'count_limit': 'These overlapping occurrence and clause units are not a distinct-theorem total and do not close the whole-book census.',
             'master_application': {'amended_rows': 137, 'added_rows': 275,
                                    'imported_existing_evidence_events': 144,
                                    'supplemental_exact_label_bindings': 58,
                                    'library_backlink_placements': 62,
                                    'inventory_rows_after': 9725, 'events_after': 18537},
             'mathematical_gate': 'The scoped V2 approval incorporates the complete source dispositions, statement-first and exposed proof records, distinct methods, source-identity corrections and controls. The 58 final additions index previously existing checks; seven anchors point to existing complete derivations and change no proof tokens.',
             'unresolved_global_labels': open_labels,
             'unresolved_global_gate': 'Three strict statement-only global surface reconstructions remain unsuccessful. Later complete exposed comparisons found no identified surviving error, but do not discharge the independent complete-chain requirement. The entire argument is retained as proposed, with its precise verification boundary, in the final unresolved part. No counterexample to the global assertions is claimed.',
             'other_preserved_limits': ['General K3 all-power and determinant vanishing is not asserted beyond its printed equivalences and stable ranges.',
                                       'The conditional Kuga-Satake statements retain the initial actual-cycle or surface-cover existence premise; no Chow retraction follows merely from a Hodge identity.',
                                       'Unrestricted Chow decidability and classification remain unresolved.'],
             'build_gate': build, 'visual_gate': visual_path,
             'mechanical_checker': 'complete; this is a mechanical check of the present deliverables, not a whole-book completion certificate.',
             'hashes': {p: sha(p) for p in paths}, 'whole_tome_status': 'INCOMPLETE',
             'next_gate': 'Chapter 4: full Lefschetz/standard-conjecture census, inherited and incoming statement comparison, all distinct proofs, current primary sources and mathematical admission.'}
with (root / 'records/CH03_CHAPTER_ADMISSION.json').open('x') as f:
    json.dump(admission, f, indent=2); f.write('\n')
assert (root / 'REPORT.md').read_text().splitlines()[0] == 'INCOMPLETE'
text = f'''\n## {now} — Chapter 3 scoped admission\n\nThe approved V2 packet is applied: 137 existing rows amended, 275 rows added, 144 existing-evidence events imported and 62 library backlink placements recorded. The current inventory has 9,725 rows and the event ledger has 18,537 events after 58 further exact-label documentary bindings. All historical event bytes are preserved. The bindings correct an indexing defect exposed by the unmodified finish checker: secondary labels mentioned in an outcome do not satisfy its exact statement-id predicate. They are not new mathematical checks. Seven missing proof anchors now identify already written complete derivations. The source-label concordance contains 513 overlapping occurrence placements.\n\nBoth editions are rebuilt (335 and 340 pages). Each has zero overflow above 2pt, zero vertical overflow, zero missing characters and zero unresolved references. The 3 main and 4 reader horizontal overflows below 2pt remain unchanged. The label-only rebuild unexpectedly changed the spacing of one line on physical page 159 of the main edition and 164 of the reader edition. The all-pixel-identity assertion failed and is retained as such. All 675 extracted page texts are identical; the other 673 page images are identical. Root inspected both changed pages full size and the bounded current anchor sample; no blocking visual defect was found. Prior complete overflow-page and distributed sample views remain applicable by exact pixel identity.\n\nThe unchanged supplied checker now prints `complete`. Chapter 3 is admitted at its precise scopes, so Chapter 4 drafting may begin. The four global surface assertions remain OPEN in the separately headed final part, with their full argument and the unsuccessful strict reproof history retained. This admission does not settle those assertions or complete the tome. Exact hashes and scope: records/CH03_CHAPTER_ADMISSION.json.\n'''
with (root / 'REPORT.md').open('a') as f: f.write(text)
with (root / 'TOME_PLAN.md').open('a') as f:
    f.write(f'\n## Chapter 3 admission — {now}\n\nChapter 3 is admitted at the scopes in records/CH03_CHAPTER_ADMISSION.json, including the complete proposed surface argument with four global assertions explicitly OPEN. The dual build, visual review and exact-label event gate pass. Chapter 4 is now the sole active drafting chapter; its prior statement-only intake and independent proof work did not constitute an earlier draft. All later chapters remain pending.\n')
with (root / 'records/HOW_THE_RUN_WORKED.md').open('a') as f:
    f.write(f'\n## {now} — Admission by exact evidence, then the next chapter\n\nThe first post-application finish run exposed a real metadata mismatch: grouped checks had precise secondary-label scopes but the checker indexes only the exact statement_id. A separate read-only reconciliation traced all58 labels to existing mathematical checks or full exposed receipts. Root read each applicability rationale and applied an append-only supplement. Seven existing derivations also required explicit proof anchors. The ensuing pixel comparison disproved the expectation that invisible labels leave every pixel unchanged: the first line of one example moved slightly in each edition. Extracted text and every other page were identical; full-size inspection accepted the two changed pages. No mathematical claim was promoted by these repairs. The chapter admission retains four OPEN global statements and enables Chapter4 production work.\n\nBefore reading any inherited Chapter4 proof, root froze independent first derivations for five sanitized targets: an explicit integral string-algebra construction, the scheme-theoretic isogeny descent criterion, and a compact-support trace cancellation; the fixed-field surface reduction and general quaternionic positivity remained incomplete. A separate surface worker later completed a source-informed route after disclosing incidental project-paper snippets. A fresh worker has therefore been assigned the exact statement with strict source isolation; the exposed route is not relabelled independent. Quaternionic calculations remain controls, not a general proof.\n')
print(json.dumps({'chapter_admitted_utc': now, 'inventory': len(inventory), 'events': len(events),
                  'open_global_statements': open_labels,
                  'pdf_hashes': visual['pdf_sha256'], 'next_drafting_chapter': 4}, indent=2))
