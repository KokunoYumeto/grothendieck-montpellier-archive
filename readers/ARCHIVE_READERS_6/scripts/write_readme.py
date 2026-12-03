#!/usr/bin/env python3
"""Write the final reader-package guide only after the final validation gate."""
from pathlib import Path
import csv,json,collections

ROOT=Path(__file__).resolve().parents[1];SOURCE=ROOT.parent/'source'
def read(p):return list(csv.DictReader(p.open(),delimiter='\t'))
def main():
 gate=json.loads((ROOT/'qa/FINAL_VALIDATION.json').read_text())
 assert gate['passed'] and gate['edition_pdfs']==40,'Final gate has not passed'
 counts=json.loads((ROOT/'qa/REPORT_COUNTS.json').read_text())
 audits=json.loads((ROOT/'qa/ALL_PDF_AUDITS.json').read_text());by={r['stem']:r for r in audits}
 books=read(SOURCE/'records/BOOKS.tsv');pages=read(SOURCE/'records/PAGES.tsv');held=read(SOURCE/'records/HELD.tsv')
 omitted=collections.Counter(r['page'].split('_')[0] for r in read(ROOT/'THIRD_PARTY.tsv'))
 checks=collections.Counter(r['type'] for r in read(ROOT/'CHECK_EVENTS.tsv'))
 tables=[]
 for b in books:
  k=b['book'];tables.append('| '+ ' | '.join(map(str,[k,b['cotes'],b['pages'],sum(omitted[c] for c in b['cotes'].split()),by[k+'_FR_lecture']['pdf_pages'],by[k+'_FR_complet']['pdf_pages'],by[k+'_EN_reading']['pdf_pages'],by[k+'_EN_full']['pdf_pages']]))+' |')
 required=sum(r['required_source_links'] for r in audits);actual=sum(r['required_source_links_found'] for r in audits);raw=sum(r['raw_pdf_links'] for r in audits)
 maximum=max(r['log']['max_overfull_pt'] for r in audits)
 text=f'''# ARCHIVE_READERS_6 — final readers and English revision

The package is complete: **658 English page files, 20 annotated masters, and 40
compiled reader PDFs with their 40 edition TeX files**, covering all ten rows of
the supplied book table. The PDFs contain **{gate['physical_pdf_pages']:,} physical
pages**. The final inventories, source hashes, edition synchronization, PDF
links, compilation logs and page geometry pass the documented validation gates.

## Which files to read

For each book key `K`, `K_FR_lecture.pdf` is the French reading edition and
`K_EN_reading.pdf` is its English counterpart. They integrate insertions, omit
deletions and choose the first top-level alternative at a doubtful reading.
Doubts retain a faint dotted underline and illegible passages print as `[...]`.

`K_FR_complet.pdf` and `K_EN_full.pdf` retain alternatives, deletions and
insertions and include the apparatus for each scan. Their source identifiers
match those of the reading editions. Every volume begins with its own guide,
credits and rights notice, and ends with page provenance and held/omitted pages.

The ten book sets are:

| Key | Cotes | Source scans | Omission notices | FR reading pages | FR full pages | EN reading pages | EN full pages |
|---|---|---:|---:|---:|---:|---:|---:|
{chr(10).join(tables)}

The source inventory's **658 scan positions** are represented in every relevant
edition: **598** carry body text in transcription or translation, **one**
(`129_scan112`) carries an editorial notice because the supplied transcription
has no body text, and **59** carry a linked omission notice for documented
other-author or unrelated reused material. The notice for `129_scan112` does
not claim that the unseen manuscript scan is blank.
All 658 requested raw English files remain in `english_new/`, including those
59 pages. `THIRD_PARTY.tsv` records the evidence and decisions; unassigned
handwriting has not been silently attributed to Grothendieck. The supplied
`HELD.tsv` contains **{len(held)} additional pages outside this package**, listed
with their reasons in the appropriate books.

## English and terminology

The source archive contains **zero French-change hunks**. Accordingly,
`CHANGES_EN.tsv` contains its header and no hunk rows. Its emptiness is deliberate.

The **113** pages marked English missing now have complete English files and
appear in `EN_WRITTEN_HERE.tsv`. This includes source material already in English
and the file with no body text; where no translation was needed, the supplied
text was copied. All **658**
English files have exactly the same physical line count as the current French
source. All **36** pages explicitly marked authorial English are byte-identical
to that source. Existing authorial English within mixed pages is also preserved.

`TERMS_CHANGED.tsv` contains **{counts['changed_term_records']} records**: 342
reviewer translation/terminology records and 24 integration records for physical
line alignment or exact source fidelity. `TERMS_ADDED.tsv` contains **45
terminology-choice records**, with scope and reasons. Family and contextual
rules govern such distinctions as inductive/projective versus direct/inverse
limits. Mathematical notation is not standardized. Translated prose uses
American spelling; the author's own English is not respelled.

The supplied archive and family glossaries were searched alongside the French
and final English. `qa/GLOSSARY_COVERAGE.tsv` records every rule/form search,
including zero hits; `qa/GLOSSARY_OCCURRENCES.tsv` retains paired line evidence.
These files are concordances, not automatic semantic judgments. The worker
review records document the contextual decisions. `qa/FINAL_ENGLISH_DIFF.tsv`
reconciles every net change from the supplied English, and no diff hunk remains
unaccounted for in the change ledger.

## What the structural checker reports

`REPORT.tsv` is the actual output of the supplied, unmodified `check_pages.py`:
**622 pages are OK, 36 pages are flagged, and zero pages have a line-count
mismatch**. Every flagged page is documented by exact line and difference in
`REPORT_EXCEPTIONS.md` and the worker exception tables.

Those residual flags are limitations of the supplied comparison expressions:
for example, they confuse a TeX row break followed by optional spacing with a
display delimiter, fail to mask some ordinary-language diagram labels, or
classify written-out French shorthand as changed mathematics. Correct English
and unchanged mathematics have not been damaged to silence the checker, and
well-formed French is not described as malformed. This conflict and its
resolution are recorded in `OPEN_DECISIONS.md`. Independent checks cover source
hashes, line alignment, nested markers, edition synchronization and link targets.

## Suspect readings and actual checks

`SUSPECT_READINGS.tsv` contains **{counts['suspect_records']} suspected reading
problems**, with source page, line, exact text, rationale, possible reading,
likely origin and confidence. They are proposals for a later scan comparison.
**No manuscript scan was available or consulted, and no new reading was adopted
in the books.** Apparent source slips remain printed as supplied.

`CHECK_EVENTS.tsv` contains **{counts['actual_check_events']} actual event records**:
{checks['targeted proof check']} targeted local checks,
{checks['computation or formal certificate']} computation/certificate events,
and {checks['used and rechecked in this run']} explicitly rechecked uses. These
are event counts, not counts of independently proved theorems. In particular,
the integration run reproduced 16 algebra calculation records supporting 21
statement references already present in earlier local checks; the overlap is
explicit. Its result ledger was byte-identical and all script assertions passed.
Reading or typesetting a statement is not counted as checking it.
`qa/CHECK_COVERAGE.tsv` identifies pages with no recorded mathematical check.

## Typesetting, links and visual inspection

`TYPESETTING.md` gives the per-edition before/after diagnostics, source-mark and
PDF-link counts, scale measurements and the actual pages rendered and inspected.
Every final PDF has a current LuaLaTeX build receipt tying it to its exact edition
TeX and the common `style.tex`. No final horizontal overflow exceeds 2pt; the
largest recorded overflow is **{maximum:.5f}pt**. There are no missing-character
reports or content bounding boxes beyond the sheet, allowing only 0.01pt for
numeric coordinate roundoff.

The forty PDFs have **{required:,} required source-mark instances**, and all
**{actual:,}** are covered by verified PDF links with the exact supplied scan
URLs. There are **{raw:,} PDF links** in total. These are different counts:
one source mark can span multiple link rectangles or recur in the full
apparatus, and PDF navigation adds its own links. Suppressed doubts and empty
payloads are separately reported as scan-anchor-only; that coverage is not
misrepresented as a direct link on a visible word.

Wide material was repaired locally with spacing changes, mathematical line
breaks, text/math scopes or a landscape page. No blanket book scaling is used.
Every source `resizebox` call is measured; the accepted scale and effective
11pt-relative size meet the 70% floor. The small-node diagram on 152:3 was
raised to 8pt. Notes that do not fit the permitted short margin treatment move
into the text with a label. Source-specific TeX/presentation repairs live in
`scripts/*presentation_patches*.json`; they do not modify the raw French or
silently correct its mathematics.

The PDF files at the package root are the final editions. Images and logs in
folders named `baseline`, `layout_before` or `rendered_before` are retained
diagnostics, not alternate final editions. Actual visual inspection is recorded
separately from rendering; unchanged final raster images are tied back to the
versions inspected by image hashes.

## File guide

| File or directory | Purpose |
|---|---|
| `english_new/` | All 658 final line-aligned English page files. |
| `K_FR_master.tex`, `K_EN_master.tex` | Annotated masters with shared source IDs and edition variants. |
| `K_FR_lecture/complet.*`, `K_EN_reading/full.*` | The forty standalone edition TeX files and PDFs. |
| `style.tex` | Common typography, mark rendering, margin rules, source links and instrumentation. |
| `CHANGES_EN.tsv`, `EN_WRITTEN_HERE.tsv` | Empty source-hunk ledger and the 113 prepared-English pages. |
| `TERMS_CHANGED.tsv`, `TERMS_ADDED.tsv` | Actual change records and terminology decisions. |
| `REPORT.tsv`, `REPORT_EXCEPTIONS.md` | Unmodified checker output and every residual exception. |
| `SUSPECT_READINGS.tsv`, `CHECK_EVENTS.tsv` | Candidate reading faults and actual check events. |
| `PAGE_REVIEW.tsv`, `THIRD_PARTY.tsv`, `PAGE_KINDS.tsv` | Review coverage, omission evidence and evidence-based genre headings. |
| `OPEN_DECISIONS.md`, `TYPESETTING.md` | Editorial decisions and final reader QA. |
| `scripts/` | Reproducible build, audit, consolidation, reporting and packaging tools. |
| `qa/`, `logs/` | Integrity reports, exact input/output hashes, PDF diagnostics, source-link/scale inventories and rendered samples. |
| `review_*/` | Detailed worker evidence, calculations, exceptions, presentation history and visual inspection records. |

## Rebuilding and verifying

The original attached archive is deliberately not duplicated. Unpack it as
`source/` beside this deliverable directory. A complete standard TeX Live with
LuaLaTeX, Latin Modern fonts, TikZ/TikZ-cd, lua-ul and the packages named by
`style.tex` is required. The core build uses Python's standard library; PDF QA
uses PyMuPDF and Pillow, and the algebra certificates use SymPy. Exact versions
and downloaded dependency URLs/hashes are in `qa/TOOLCHAIN_VERSION.txt` and
`qa/TOOLCHAIN_DEPENDENCIES.json`.

From this deliverable directory:

```bash
python scripts/build_readers.py --source ../source --book AR147 --compile --jobs 1 --passes 2
python scripts/build_readers.py --source ../source --cote 152 --compile --jobs 1 --passes 2
python scripts/audit_integrity.py
python ../source/tools/check_pages.py ../source/french english_new REPORT.tsv
python scripts/audit_glossary.py
python scripts/verify_deliverable.py
```

Omit `--book` and `--cote` to regenerate all ten sets. Each generated edition can
also be compiled directly with LuaLaTeX alongside `style.tex`. The build script
limits combined parallel compilation to two processes and rejects a success
receipt if its inputs changed during compilation. `scripts/bootstrap_tex.py`
documents the repair of this session's incomplete TeX installation; it is not
needed with a complete standard installation and keeps downloads outside the
deliverable. Historical worker edit scripts document the review sequence; the
final English files, rather than replaying old incremental edits, are the build
inputs.

## Interruption and checkpoints

An execution failure required restoration from checkpoint 01 and reconstruction
of later work. The final review and QA were rerun, and the retained baseline
measurements are identified honestly. Checkpoint 01 was saved prematurely after
a timezone mistake; the immutable checkpoint and the timing error are recorded
in `OPEN_DECISIONS.md`. Subsequent checkpoint receipts are in
`qa/CHECKPOINT_LOG.json`. This final ZIP contains the current deliverables and
documentation, without nesting prior checkpoint ZIPs, the attached source ZIP,
scans, downloaded dependency packages or font caches.
'''
 (ROOT/'README.md').write_text(text)
 print('Wrote final README after passing gate.')

if __name__=='__main__':main()
