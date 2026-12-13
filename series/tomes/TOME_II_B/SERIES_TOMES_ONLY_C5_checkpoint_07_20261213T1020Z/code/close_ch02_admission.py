"""Record the completed Chapter 2 gate without changing mathematical statuses."""
from pathlib import Path
from datetime import datetime, timezone
import json, hashlib, csv
R=Path(__file__).resolve().parents[1]
def sha(p): return hashlib.sha256((R/p).read_bytes()).hexdigest()
now=datetime.now(timezone.utc).isoformat()
build=json.loads((R/'records/BUILD_REPORT.json').read_text())
verification=json.loads((R/'records/CH02_METADATA_FINAL_VERIFICATION.json').read_text())
assert verification['structural_checker']['stdout'].strip()=='complete'
assert verification['inventory_sha256']==sha('INVENTORY.tsv')
assert verification['check_events_sha256']==sha('CHECK_EVENTS.tsv')
assert verification['library_links_sha256']==sha('LIBRARY_LINKS.tsv')
renders={}
for n in ('TOME','TOME_WITH_HIS_TEXT'):
    b=build[n]
    assert not any(b[k] for k in ('horizontal_overflows_above_2pt','vertical_overflows','missing_characters','unresolved_references'))
    assert b['auxiliary_bytes_stable']
    renders[n]=json.loads((R/f'records/layout/ch02_admission_final/{n}_render.json').read_text())
    assert renders[n]['sha256']==sha(n+'.pdf')
    assert len(renders[n]['rendered_pages'])==23
visual={'at_utc':now,'reviewer':'GPT-6 Astra (OpenAI), ChatGPT Pro; effort not separately exposed; root',
        'method':'Root actually viewed all six final contact-sheet parts: 23 stated rendered pages in each edition. Earlier 58-page review remains separately preserved at its earlier PDF hashes.',
        'result':'No clipping, overlap, missing glyph or margin intrusion observed. The reader edition has one 0.98972pt line within the 2pt threshold. Short chapter-ending and bibliography-ending continuation pages are intentional.',
        'limits':'A model layout review of the enumerated pages, not a human check or an independent mathematical reproof.','pdfs':renders}
(R/'records/layout/ch02_admission_final/VISUAL_REVIEW.json').write_text(json.dumps(visual,indent=2)+'\n')
paths=['INVENTORY.tsv','CHECK_EVENTS.tsv','LIBRARY_LINKS.tsv','TOME.pdf','TOME_WITH_HIS_TEXT.pdf','records/CH02_ROOT_ADMISSION_APPROVAL.json','records/CH02_MASTER_ADMISSION_APPLIED.json','records/CH02_PRIMARY_LABEL_METADATA_RECEIPT.json','records/CH02_LIBRARY_BACKLINK_REFRESH_RECEIPT.json','records/CH02_METADATA_FINAL_VERIFICATION.json']
paths += [str(p.relative_to(R)) for p in sorted((R/'chapters').glob('02*.tex'))]
receipt={'at_utc':now,'decision':'Chapter 2 admitted at the individually recorded scopes; Chapter 3 drafting may begin.',
 'coverage':'154 canonical occurrences; 61 families; 90 mathematical manuscript clauses, 202 links and 148 indexed IDs; 20 IDEA occurrences representing 10 literal IDs; 134 known-input atoms (131 exact-primary, three formal). Occurrence units overlap and are not a distinct-theorem total.',
 'master_admission':'255 rows appended and 237 existing rows amended by the approved mathematical packet; subsequent 126-row metadata correction changes only labels/reasons and preserves all labels in an annex. 9450 total rows; 17924 inherited and 411 current check events.',
 'mathematical_gate':'Full admitted Chapter 2 proofs, distinct source methods, exposed reviews, exact source comparisons and positive/negative controls are fixed in the referenced admission packet. The generating-curve H1 clause and all-intermediate-codimension defect application are closed. Five absent leaves and 38 editorial-only witnesses retain their evidential limits.',
 'unresolved':'Five leaf groups encode four remaining questions: general geometric inverses (035); the undefined integral K-bounded lift (066/069); whole-Chow representability (083); arbitrary-X rectangle converse (084). These are explicitly printed as unresolved, not promoted to proved.',
 'later_transfers':'17 families with 43 occurrence-family links and 31 mapped IDs remain obligations of later chapters; Chapter 2 admission does not discharge them.',
 'hashes':{p:sha(p) for p in paths},'build_gate':{n:{k:len(build[n][k]) for k in ('horizontal_overflows','horizontal_overflows_above_2pt','vertical_overflows','missing_characters','unresolved_references')} for n in build},
 'visual_gate':'records/layout/ch02_admission_final/VISUAL_REVIEW.json','mechanical_checker':'complete; not a whole-book completeness certificate.',
 'next_gate':'Chapter 3: all tautological diagonal and graph calculations, finite criteria and their earlier distinct forms, quotient/Albanese marks, geometric cases, surfaces and K3 results, with the full source and incoming-update census.'}
(R/'records/CH02_CHAPTER_ADMISSION.json').write_text(json.dumps(receipt,indent=2)+'\n')
with (R/'PROGRESS_LEDGER.md').open('a') as f:
 f.write(f'\n## {now} — Chapter2 admission\n\nMathematical movement: the individually approved Chapter2 packet is applied:255 appended and237 amended rows, with all17924 historical and411 current check events retained. Both137/141-page editions pass the layout gate, and46 final rendered pages have actually been viewed. The final H1 and all-intermediate-defect proofs are closed. The five unresolved leaf groups and all later transfers remain explicit obligations. Chapter3 drafting may now begin. This admission note does not replace the scheduled17:15UTC substantive review.\n')
with (R/'REFEREE.md').open('a') as f:
 f.write(f'\n## Final Chapter2 admission, {now}\n\nThe root approved the individual mathematical packet before applying it, then checked all metadata corrections,27 library backlinks, the complete structural checker and the final dual-edition layouts. The exact gate is recorded in records/CH02_CHAPTER_ADMISSION.json. Chapter2 is admitted with its explicitly unresolved questions retained; no whole-tome completion or human verification is claimed.\n')
p=R/'TOME_PLAN.md';t=p.read_text();i=t.index('The Chapter2 closing crosswalk now has')
t=t[:i]+'Chapter2 is now admitted at the exact scopes and hashes in records/CH02_CHAPTER_ADMISSION.json. Its134 known-input atoms, full individual source decisions, final H1 and defect applications,27 library backlinks and both final layouts are checked. The residual questions and all Chapter4/5 transfers remain pending. Chapter3 is now the sequential drafting gate; its statement-only derivations and primary-source closures preceded drafting.\n';p.write_text(t)
print(json.dumps(receipt,indent=2))
