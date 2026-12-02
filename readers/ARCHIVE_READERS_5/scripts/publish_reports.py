#!/usr/bin/env python3
"""Write the final README and typesetting report from completed audit receipts."""
from pathlib import Path
import collections,csv,hashlib,json,re
ROOT=Path(__file__).resolve().parents[1]
def rows(p):
 with Path(p).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def ranges(ns):
 ns=sorted(set(map(int,ns)));out=[]
 if not ns:return '—'
 start=end=ns[0]
 for n in ns[1:]:
  if n==end+1:end=n
  else:out.append(str(start) if start==end else f'{start}–{end}');start=end=n
 out.append(str(start) if start==end else f'{start}–{end}')
 return ', '.join(out)
def esc(s):return str(s).replace('|','\\|').replace('\n',' ')
P=rows(ROOT/'audit/PDF_AUDIT.tsv');B={r['book']:r for r in rows(ROOT/'audit/BASELINE_BOX_COUNTS.tsv')};counts=json.loads((ROOT/'audit/REPORT_COUNTS.json').read_text());verify=json.loads((ROOT/'audit/VERIFICATION.json').read_text());assert verify['errors']==[] and verify['sheet_bound_candidates']==0
assert len(P)==44
visual=[]
for scope in 'abc':
 p=ROOT/'audit'/scope/'PUBLICATION_VISUAL_COVERAGE.tsv'
 if not p.exists():raise SystemExit('Awaiting final visual coverage '+str(p))
 for r in rows(p):
  name=r['PDF'].removesuffix('.pdf');r['PDF']=name
  assert r['PDF SHA256']==sha(ROOT/(name+'.pdf')),('Stale visual receipt',scope,name)
  assert (ROOT/r['image']).exists(),('Missing reviewed image',r['image'])
  visual.append(r)
V=collections.defaultdict(dict)
for r in visual:V[r['PDF']][int(r['physical page'])]=r
assert set(V)=={r['book'] for r in P},'All44 PDFs need visual coverage'
headers=['PDF','physical page','source pages','evidence','image','PDF SHA256','observation']
with (ROOT/'audit/PUBLICATION_VISUAL_COVERAGE.tsv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=headers,delimiter='\t',lineterminator='\n');w.writeheader()
 for name in sorted(V):
  for n in sorted(V[name]):w.writerow({k:V[name][n][k] for k in headers})
T=sum(int(r['PDF pages']) for r in P);links=sum(int(r['URI annotations']) for r in P);markers=sum(int(r['registered markers']) for r in P);nvisual=sum(len(x) for x in V.values());evidence=collections.Counter(r['evidence'] for rs in V.values() for r in rs.values())
report=['# Typesetting and publication verification\n',f'Build date: **2026-12-02**. The final set has **44 PDFs, {T:,} physical pages, 22 annotated masters and one shared style**. All figures and mathematical text are generated from the supplied transcription; no scan images are embedded.\n',
'## Verification result\n',
f'- The complete layout baseline has **{sum(int(r["overfull boxes"]) for r in B.values())} overfull boxes**, of which **{sum(int(r["overfull >2pt"]) for r in B.values())} exceed 2pt**. The final books have **zero boxes over 2pt**. Four 0.39999pt boxes remain in the four AR109 versions at source109_scan031, within the requested tolerance.\n',
'- All final logs report **zero missing characters**. Every final PDF was checked for text and drawing bounds against the physical sheet; no out-of-sheet candidates remain. Reviewers independently checked link rectangles as well.\n',
f'- The actual PDF annotation dictionaries contain **{links:,} archive URI annotations**. All URLs match the authoritative source viewer addresses. Every expanded visible doubt/illegible mark also has a non-scan text/drawing annotation; scan backstops are not used to conceal missing visible links. All **{markers:,} registered source markers** are represented; none is unlinked.\n',
'- The 1,086 scans appear once, in source order, in each language/form family:4,344 scan occurrences across the44 PDFs. All first-reading flags are inherited from the source record:246 per family,984 across the four forms.\n',
'- Every distinct `\\var` source ID represented in a master has a full apparatus entry. French/English ID inventories agree; all four variant kinds are covered.\n',
f'- **{nvisual:,} final physical pages** have recorded visual coverage. Exact-image or folio-only reconciliations refer to content already inspected by a reviewer; they are not described as new visual inspection. Final rechecks include the restored metadata-comment tails, localized headings/omission reasons and corrected109 margin note.\n',
'## What “before” means\n',
'The complete baseline is a separate build using the same final text, syntax repairs, source-mark handling and editorial labels, but without the43 source-local page-fit settings. It is not a partial failed build. Its logs and source-to-physical-page link tables are in `logs/before_layout_complete/`. Earlier developmental failures are retained in `logs/initial/` and `logs/before_layout/` as history. The final table below uses the complete baseline.\n',
'## Layout decisions\n',
'Twenty-four identified source pages use9.5pt text, thirteen use A4 landscape, and six use A3 landscape foldouts. All other pages use the normal11pt A4 design. No book is blanket-scaled. Pre-existing resize wrappers were removed and drawing scales below70% were raised to70%. The A3 foldouts preserve large diagrams without reducing their labels further. `scripts/page_layout.json` names every affected source page; `audit/LAYOUT_EDITS.tsv` records each exact presentation repair.\n',
'Long or unfit marginal notes are placed inline at their source position in small type with a label. The left-margin cancellation note at109_scan022 was found clipped in an early render and is now inline, with all source words and strokes retained. Landscape geometry reserves room for scan numbers and notes. The note/rule following34_scan205 may continue onto the adjacent physical page, complete and in source order; this was inspected and accepted.\n',
'The four metadata-comment tails at34_scan058:24,77_scan038:25,70_scan099:5 and83_scan092:13 are printed after removal of only their run-in metadata prefixes in the masters. Diplomatic page files are unchanged. French editorial headings and omission reasons are localized through the shared label map.\n',
'## Link accounting\n',
'The original source records count8,137 doubt/illegible marks. Five belong to excluded printed substrates on43_scan101,77_scan075 and109_scan006. The edition registers8,132 doubt/illegible marks per language, including scan-link coverage for omitted or zero-ink readings. The complete per-source accounting is in `audit/SOURCE_MARK_ACCOUNTING.tsv`.\n',
'A visible doubt or illegible run links to its scan. Doubts inside omitted deletions or nonselected alternatives remain represented by the scan-number link, without adding unwanted signs to the reading text. One mark can wrap into multiple linked runs, and one scan annotation can represent several omitted marks. Therefore raw URI annotation counts are not expected to equal source-mark counts. The PDF dictionaries, marker inventory, source URL and parent/nesting coverage were compared directly. Cached underline rules were prevented from contributing stale source IDs to annotation metadata.\n',
'## Per-PDF results\n',
'“Marks” includes scan marks, manuscript-page labels, doubts and illegibles. “D/I” is the represented doubt/illegible inventory. “Visual pages” counts distinct final physical pages, regardless of whether inspected directly or reconciled to an already inspected identical rendering.\n',
'| PDF | Pages | Boxes >2pt before → after | Max final pt | Missing glyphs | Scans / D-I / all marks | URI links | Visual pages |\n|---|---:|---:|---:|---:|---:|---:|---:|']
for r in P:
 name=r['book'];b=B[name]
 report.append(f'| {name} | {r["PDF pages"]} | {b["overfull >2pt"]} → {r["overfull >2pt"]} | {float(r["maximum overfull pt"]):.5f} | {r["missing characters"]} | {r["source scans"]} / {r["source doubts and illegibles"]} / {r["registered markers"]} | {r["URI annotations"]} | {len(V[name])} |')
report+=['\n## Rendered and inspected physical pages\n','Page numbers below are one-based PDF physical pages, not manuscript folios. The exact image path, PDF hash, evidence category and observation for every entry are in `audit/PUBLICATION_VISUAL_COVERAGE.tsv`; reviewer-specific reports retain raw-pixel comparisons and contact-sheet hashes.\n']
for r in P:
 name=r['book'];classes=collections.defaultdict(list)
 for n,v in V[name].items():classes[v['evidence']].append(n)
 report.append('### '+name+'\n')
 for typ,nums in sorted(classes.items()):report.append(f'- **{typ}:** {ranges(nums)}.\n')
report+=['## Reproducible checks and retained evidence\n',
'`scripts/verify_delivery.py` checks the English inventory and line counts, original-English protection, master/book identity, scan order, French/English source-ID parity, final logs, actual PDF URI annotations, marker coverage and whole-sheet text/drawing bounds. It writes `audit/PDF_AUDIT.tsv`, `audit/PDF_LINK_COVERAGE.tsv`, `audit/PDF_SHEET_BOUNDS.tsv`, `audit/PAGE_INTEGRITY.tsv` and `audit/VERIFICATION.json`. The final bounds table has its header and no findings.\n',
'`audit/APPARATUS_COVERAGE.tsv`, `audit/FIRST_READING.tsv`, `audit/BOOK_COVERAGE.tsv`, `audit/SOURCE_MARK_ACCOUNTING.tsv` and `audit/SOURCE_INTEGRITY.json` provide the corresponding structural receipts. `logs/publication_build.stdout` records all44 successful two-pass builds. The unmodified source checker’s42 lexical/parser flags concern translation validation, not missing PDF glyphs or layout failures; see REPORT_EXCEPTIONS.md.\n']
text='\n'.join(report)
for a,b in [('source109','source 109'),('four AR109','four AR109'),('family:4,344','family: 4,344'),('the44','the 44'),('record:246','record: 246'),('family,984','family, 984'),('corrected109','corrected 109'),('the43','the 43'),('use9.5pt','use 9.5pt'),('normal11pt','normal 11pt'),('below70%','below 70%'),('to70%','to 70%'),('at109','at 109'),('following34','following 34'),('at34','at 34'),(',77_scan',', 77_scan'),(',70_scan',', 70_scan'),('and83','and 83'),('count8,137','count 8,137'),('on43','on 43'),('and109','and 109'),('registers8,132','registers 8,132'),('all44','all 44'),('checker’s42','checker’s 42')]:text=text.replace(a,b)
(ROOT/'TYPESETTING.md').write_text(text)
# User-facing top-level guide.
bookrows=[]
sourcebooks=rows(ROOT.parent/'source/records/BOOKS.tsv')
byname={r['book']:r for r in P}
for b in sourcebooks:
 k=b['book'];bookrows.append(f'| {k} | {b["cotes"].replace(" ",", ")} | {b["pages"]} | '+ ' | '.join(byname[k+'_'+s]['PDF pages'] for s in ['FR_lecture','FR_complet','EN_reading','EN_full'])+' |')
readme=f'''# ARCHIVE_READERS_5 — completed edition

Build date: **2 December2026**. Author of the underlying archive manuscripts: **Alexander Grothendieck**.

This package completes the requested English review and reader editions for all **1,086 source pages in13 cotes**. It contains **246 newly written English pages**, **22 annotated masters**, and **44 compiled books totaling {T:,} PDF pages**. The supplied French transcription is the text of record. No scan was available, no manuscript reading was resettled, and no proposed suspect reading was silently substituted into the text.

## Completion counts

| Item | Final count |
|---|---:|
| Complete English page files | 1,086 |
| Newly written English pages | 246 |
| Physical lines in newly written pages | 7,343 |
| Source change hunks / CHANGES_EN rows | 0 / 0 |
| English/French line-count mismatches | 0 |
| Logged wording and terminology edit events | 296 |
| Additional terminology choices | 74 |
| Suspect-reading locations | 462 |
| Recorded targeted local check events | 401 |
| Source files verified against original manifest | 1,940 |
| Changed source files | 0 |
| Annotated masters / compiled book PDFs | 22 / 44 |
| Final PDF pages | {T:,} |
| Actual archive URI annotations | {links:,} |
| Registered source markers with no PDF coverage | 0 |
| Final overfull boxes above2pt | 0 |
| Missing PDF characters | 0 |
| Final physical pages with visual evidence | {nvisual:,} |

The unmodified supplied checker reports **42 pages to review**, each explicitly explained by page, line and exact difference in `REPORT_EXCEPTIONS.md`. These are required word-sign/abbreviation translations and lexical-parser boundary limitations, not42 undisclosed translation errors or42 alleged defects in the French. All genuine inherited mark/formula/layout differences found in review were restored to the supplied French. The original checker is not altered or repackaged.

## The books

Each row below has two annotated master files, ending `_FR_master.tex` and `_EN_master.tex`. The four reader stems are `_FR_lecture`, `_FR_complet`, `_EN_reading` and `_EN_full`; each has a `.tex` and `.pdf` file. Counts below are one-based PDF physical pages, including front and back matter.

| Book key | Cotes | Source pages | FR lecture | FR complet | EN reading | EN full |
|---|---|---:|---:|---:|---:|---:|
'''+ '\n'.join(bookrows)+f'''

The reading forms omit deletions, integrate insertions, print the first supplied alternative under a faint dotted underline and use a small `[...]` for an illegible place. Full forms retain every alternative, deletion, insertion, count and marginal note, with manuscript/text/kind apparatus entries. Both languages use matching source IDs, and each book is generated from its language master by the same `\\var` switch. `audit/APPARATUS_COVERAGE.tsv` and the master/book comparison certify that the variants do not drift.

Every book includes the requested title/author/archive dates, four-book guide, exact credits, native-language rights notice, scan/manuscript-page links, first-reading labels, omitted-material list and page-provenance table. Provenance wording comes from the supplied record. The246 first-reading labels mean those pages have not yet been checked a second time against their scans; this run does not claim that missing scan verification.

Twenty-four clearly identified printed sheets or substrates are excluded from the book bodies as instructed. Sixteen have linked placeholders only; eight preserve separately identified manuscript text or annotations. This is not a loss of records: every source scan retains its place and viewer link. The complete diplomatic English page remains in `english_new/`. Uncertain attribution is labeled rather than guessed. The original8137 doubt/illegible marks reconcile to8132 represented edition marks plus5 marks confined to excluded printed substrates; exact accounting is in `audit/SOURCE_MARK_ACCOUNTING.tsv`.

## Files and reports

| File or directory | Purpose |
|---|---|
| `english_new/<cote>/<page>.tex` | All1,086 complete English pages, including unchanged and original-English pages, with physical line counts matching French. |
| `CHANGES_EN.tsv` | Hunk reconciliation register. It has a header and0 data rows because the supplied hunk file has0 rows. |
| `TERMS_CHANGED.tsv` | Every logged wording/terminology correction, with source line, French, before/after English and rule. Repeated edits to one line remain separate historical events. |
| `TERMS_ADDED.tsv` | The74 additional French/English terminology choices, pages and reasons. |
| `REPORT.tsv` | Output of the unmodified supplied page checker for all1,086 pages. |
| `REPORT_EXCEPTIONS.md` | Exact explanations of all42 remaining lexical/parser flags, plus inherited source-syntax cases preserved in English. |
| `CHECK_EVENTS.tsv` | The401 explicitly recorded targeted local checks and small exact computations. No full theorem-proof or scan-verification claim is implied. |
| `OPEN_DECISIONS.md` | Resolved instruction conflicts, opaque alternatives, attribution choices, link policy, source-preserving syntax repairs and layout choices. |
| `SUSPECT_READINGS.tsv` | The462 places whose supplied wording or mathematics appears inconsistent, with proposed reading or `?`, classification and confidence. Proposals are not applied. |
| `EN_WRITTEN_HERE.tsv` | The246 missing pages written here and their physical line counts. |
| `TYPESETTING.md` | Complete before/after box counts, missing-character counts, links versus source marks and final visual evidence for every PDF. |
| `style.tex` | Shared typography and presentation of every mark in both languages/forms. |
| `scripts/` | Rebuild, merge, validation and packaging programs; exact layout patches, page-fit settings, localized editorial labels and Lua hyperlink/box audit. |
| `audit/` | Reviewer concordances, exact checker differences, source hashes, coverage, proof-event details, computations, PDF/mark/geometry receipts and visual-review records. |
| `logs/` | Final build logs and complete no-layout baseline, plus clearly separated developmental log history. |
| `qa/` | Rendered pages and contact sheets supporting visual review; final coverage is identified by final PDF hash in the publication coverage table. |
| `PACKAGE_MANIFEST.json` | Paths, sizes and SHA-256 digests of the ZIP members, written at packaging. |

## What was reviewed and what was checked

Three parallel review scopes cover all1,086 pages. Every supplied French page was read; every existing English page was reviewed, and all246 missing English pages were translated. The extra review of50 existing later cote83 pages and49 existing cote121 pages was consolidated by the owning reviewer; those findings/checks are not double-counted in the global tables.

Each scope searched all107 archive-glossary entries and all74 supplied family-glossary entries, including French forms and zero-hit terms, with French/English concordances. Context and grammatical use remain important: *fiber product*, *fibered* and *bundle* are not treated as interchangeable; the glossary’s EGA/SGA and category-family limit conventions remain distinct. American spelling applies to translations. The21 records explicitly marked already English, and additional wholly English source pages identified during review, retain their original wording and spelling. Opaque alternatives remain opaque rather than being silently normalized.

The462 suspect locations are a review list for the next scan pass. Confidence concerns the inconsistency in the supplied text; it does not claim confidence about unavailable handwriting. The401 mathematical check events are limited to the exact local statement, substitution, type/index comparison or small computation described in each row. Reading a statement is not counted as proving it. The exact-computation programs and results are retained in the reviewer audit directories.

No outside mathematical paper or scan was consulted. The source manifest was rechecked after all editorial work: all1,940 listed files still match. Only standard typesetting runtime packages were obtained to repair this execution environment; their names, URLs and hashes are documented in `audit/RUNTIME_SETUP.md` and `audit/runtime_packages.json`.

## Rebuild or compile

A complete standard TeX Live with LuaLaTeX is required. The style uses Latin Modern fonts, standard AMS mathematics, unicode-math, TikZ/tikz-cd, lua-ul, geometry, hyperref and the other standard packages listed in `audit/RUNTIME_SETUP.md`. Python3 and PyMuPDF are used for generation and verification; the existing books themselves compile directly without the source archive or Python.

From the package root, compile one book twice:

```sh
lualatex -interaction=nonstopmode -halt-on-error AR34_EN_reading.tex
lualatex -interaction=nonstopmode -halt-on-error AR34_EN_reading.tex
```

To regenerate all masters/books from the original supplied archive, provide its already extracted directory as `--source`:

```sh
python scripts/build_readers.py --source /absolute/path/to/source --generate --compile --passes 2 --jobs 4
```

Select a whole set with `--book AR34`, one language with `--language EN`, or a single cote with `--cote 21`. The generator reads the source records and the delivered `english_new/`; it never modifies the French. All four editions contain the generated master verbatim and differ only in the reading/full switch and their front-matter form label. The generator exits nonzero if any requested compilation fails.

To reproduce the supplied-checker report, use its original file from the input archive:

```sh
python /absolute/path/to/source/tools/check_pages.py /absolute/path/to/source/french english_new REPORT.tsv
```

For the PDF/coverage audit:

```sh
python scripts/verify_delivery.py --source /absolute/path/to/source
```

The reviewer scripts preserve the translation/edit audit trail; some are historical append-only work logs and should not be rerun onto existing audit tables without following their scope’s reproduction notes. The delivered `english_new/` is the authoritative completed English output.

## Source fidelity and presentation

The supplied French and diplomatic English page files retain malformed source formulas rather than silently correcting mathematics. Necessary compilation repairs appear only in the masters and are logged. Four run-in metadata comments that accidentally suppressed transcribed source text were removed from the master work at34_scan058:24,77_scan038:25,70_scan099:5 and83_scan092:13; all already supplied words/marks now print, without changing either page file.

Forty-three source pages receive local layout treatment; six of them use A3 foldouts. No book is blanket-scaled and no formula or drawing is newly reduced below70%. Long or unfit marginal notes move inline with a label. The final geometry, typography, source-mark linkage and rendered-page review results are in TYPESETTING.md.

The input attachments, unchanged source trees, scans, third-party fetched papers and earlier checkpoint ZIPs are not embedded in this ZIP. Requested complete English pages and derived editions are included, as required. The rights notice is reproduced as supplied; no additional rights or legal permission are claimed.
'''
for a,b in [('December2026','December 2026'),('in13','in 13'),('above2pt','above 2pt'),('not42','not 42'),('or42','or 42'),('The246','The 246'),('original8137','original 8,137'),('to8132','to 8,132'),('plus5','plus 5'),('All1,086','All 1,086'),('all1,086','all 1,086'),('and0','and 0'),('has0','has 0'),('The74','The 74'),('all42','all 42'),('The401','The 401'),('The462','The 462'),('of50','of 50'),('cote83','cote 83'),('and49','and 49'),('cote121','cote 121'),('all107','all 107'),('all74','all 74'),('The21','The 21'),('all246','all 246'),('The462','The 462'),('The401','The 401'),('all1,940','all 1,940'),('Python3','Python 3'),('at34','at 34'),(',77_scan',', 77_scan'),(',70_scan',', 70_scan'),('and83','and 83'),('below70%','below 70%')]:readme=readme.replace(a,b)
if (ROOT/'qa_bundle').is_dir():
 guide='''## Opening the package and reviewing images

All 44 PDFs, all TeX files, the complete English pages, reports, programs and logs are ordinary ZIP entries and can be opened immediately after extraction. To keep the requested single ZIP within the available transfer limit, the 2,876 rendered review-image paths are stored in the lossless `qa_bundle/` directory.

To restore the original PNG files to their original `qa/` paths, run from the extracted package root:

```sh
python scripts/restore_qa.py
```

To verify reconstruction without writing the images:

```sh
python scripts/restore_qa.py --verify-only
```

The restoration checks every original PNG SHA-256; the image pixels and encoded PNG bytes are unchanged. `qa_bundle/DELIVERY_RESTORATION_RECEIPT.json` and `audit/delivery_compression/` contain the verification evidence. `PACKAGE_MANIFEST.json` lists ordinary stored files separately from the losslessly encoded image paths. This packaging does not alter any PDF, TeX, translation or editorial reading. The transfer failures and packaging decision are recorded in `audit/DELIVERY_TRANSPORT.md`.

'''
 readme=readme.replace('## Completion counts\n',guide+'## Completion counts\n',1)
 readme=readme.replace('| `qa/` | Rendered pages and contact sheets supporting visual review; final coverage is identified by final PDF hash in the publication coverage table. |','| `qa_bundle/` → `qa/` | Losslessly stored rendered pages and contact sheets. The restoration script recreates every original PNG byte and path; final coverage remains identified by final PDF hash. |')
 readme=readme.replace('| `PACKAGE_MANIFEST.json` | Paths, sizes and SHA-256 digests of the ZIP members, written at packaging. |','| `PACKAGE_MANIFEST.json` | Paths, sizes and SHA-256 digests of stored ZIP members and losslessly encoded image paths, written at packaging. |')
 with (ROOT/'TYPESETTING.md').open('a') as f:f.write('\n## Storage of rendered evidence\n\nThe 2,876 original PNG paths are preserved in the lossless `qa_bundle/` payload. Run `python scripts/restore_qa.py` to expand `qa/`, or add `--verify-only` to check every reconstruction without writing images. Every original encoded PNG SHA-256 is verified; the rendered evidence and its existing hashes are unchanged. All PDFs, TeX files, logs and reports are directly accessible ordinary ZIP entries. See the restoration receipts and audit/DELIVERY_TRANSPORT.md.\n')
(ROOT/'README.md').write_text(readme)
summary={'PDFs':44,'PDF pages':T,'URI annotations':links,'registered markers':markers,'visually covered physical pages':nvisual,'visual evidence categories':dict(evidence),'counts':counts}
(ROOT/'audit/PUBLICATION_SUMMARY.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(summary,ensure_ascii=False,indent=2))
