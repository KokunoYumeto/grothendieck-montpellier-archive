#!/usr/bin/env python3
"""Write the map's complete change ledger and bounded editorial decisions.

Called by build_map.py after inventory and evidence validation.
"""
from collections import Counter, defaultdict


def md(value):
    return str(value).replace('|', r'\|').replace('\n', ' ')


def table(headers, rows):
    return '\n'.join(['| ' + ' | '.join(headers) + ' |',
                      '|' + '|'.join('---' for _ in headers) + '|'] +
                     ['| ' + ' | '.join(md(v) for v in row) + ' |' for row in rows])


def write_reports(out, *, rows, names, original, cotes, units, flags, report, moves):
    cot_by={r['cote']:r for r in cotes}
    old_by={r['cote']:r for r in original}
    aggregates={r['cote']:r for r in rows if r['scans']=='all'}
    chapters={r['key']:r for r in names if r['kind']=='chapter'}
    old_chapters={r['chapter'].split()[0]:r['chapter'].split(' ',1)[1] for r in original}
    def ckey(c): return tuple(map(int,c.split('-')))
    sections=[
        '# Map changes and evidence\n\n'
        'This report records the editorial map produced for ARCHIVE_EDITION_1. '
        'It is a map of the author’s manuscripts and documentary witnesses, not a verification of their mathematical assertions. '
        'Source references are relative to the extracted attachment supplied as `--source-dir`; ranges following a colon are file lines. '
        'A reference to a `pages/fr/..._scanNNN.tex` file identifies that PDF scan. '
        'No outside edition has been newly fetched or collated in this map pass.\n\n'
        f'The finished inventory has **{report["inventory_cotes"]} cotes, {report["aggregate_rows"]} aggregate rows, '
        f'{report["range_rows"]} explicit range rows in {report["split_cotes"]} cotes, '
        f'{report["books"]} books and {report["chapters"]} chapters**. '
        f'All **{report["source_pages"]} supplied page records** receive exactly one effective MAP allocation. '
        'An effective allocation is an inventory allocation, including leaves subsequently excluded from the body by an explicit documentary policy. '
        'The page-level builder reports are the authority for inclusion in the delivered books.\n\n'
        'The reproducible inputs for these decisions are `scripts/map_names.tsv`, `scripts/map_titles.tsv`, '
        '`scripts/map_units*.tsv` and `scripts/map_text_flags.tsv`. '
        'Run `python scripts/build_map.py --source-dir INPUT --output-dir OUTPUT` to regenerate the two CSV files, '
        'this report, the decisions report and the map audit outputs. The generator reads the attached source in place; it does not copy it.',
        '## 1. Inventory, ranges and order\n\n'
        '- Every catalogue cote has exactly one `all` row. When explicit ranges exist for a cote, its `all` row is an inventory summary and is never selected as an additional text.\n'
        '- Ranges are inclusive **PDF scan numbers**, not the author’s pagination and not viewer/site numbers. For every split cote they partition scans 2 through `pages_online + 1`; the first PDF page is the archive wrapper rather than a manuscript leaf. This convention agrees with the supplied PAGES records.\n'
        '- Title pages, live separate titles, independently paginated packets and identifiable dated letters establish units. Internal theorem numbers, ordinary section headings, isolated dates on additions and paper-reuse dates do not automatically establish new works.\n'
        '- A physical scan belongs to one range only. Interleaved independently identified writings can create several ranges for one text; adjacent rows within a chapter with exactly matching titles may be coalesced by the builder while preserving scan order. Distinct witnesses retain distinct titles.\n'
        '- Uncharacterized supporting leaves stay in a stated surrounding packet or in an explicitly named intervening range. Such a range is an allocation device, not a claim that the author wrote a new independent work.\n'
        '- The original numerical reading rank is retained as the primary within-chapter ordering key. Moved material uses that inherited rank, with numerical cote and scan order as deterministic tie breakers. The visible `position` is a new consecutive integer within its final chapter. No chronology of composition is inferred from this ordering.\n'
        '- The `years` value is the catalogue’s dossier date unless the range has a supported specific date. A broad inherited date is not a date of composition for every leaf.\n'
        '- The old map has 179 rows, including cote **110**, whereas COTES and MANIFEST agree on 178 cotes and contain no 110. The orphan row is omitted; no catalogue cote is omitted. See `reports/MAP_VALIDATION.json`.\n'
        '- `archive_title` is copied as literal catalogue text and compared against MANIFEST for all 178 records. COTES is literal-tab text: its opening quotation marks are data, not CSV quoting. This preserves the initial quotes in cotes 51, 115 and 140-1.\n\n'
        '`changed = no` means no relocation or subdivision of the inherited cote placement. '
        'Bilingual edition headings, translated book/chapter names and normalized sequential positions are new fields for the whole edition; '
        'their complete ledgers appear below. The source CSV had no per-text edition-title column.',
        '## 2. Book structure\n\n'
        'The eight programme parts are retained. The workshop receives documentary material and separately identifiable reused authorial writings; '
        'it does not become a second copy of the mathematical books. The research-results volumes remain a separate editorial project. '
        'Their claims or proofs are not inserted into these editions.\n\n' +
        table(['Order','Key','French edition title','English edition title'],
              [(r['order'],r['key'],r['title_fr'],r['title_en']) for r in names if r['kind']=='book']) +
        '\n\nThree structural decisions preserve 47 live chapter keys:\n\n'
        '- **D.2 is retired.** Its two assigned texts are technical expositions: 161-3 concerns topoi and 161-4 flat descent. They move to VI.1 and I.VI respectively. Their former “popular presentation” catalogue labels are insufficient evidence of beginner-level exposition. The front door now contains the two Esquisse witnesses in D.1.\n'
        '- **W.3 is restored to the machine-readable names.** It is present as the CNRS candidature dossier in `map/PLACEMENT_EVERYTHING.md:499` but had no own aggregate row in the old CSV. The non-Esquisse parts of cote 119 are allocated there.\n'
        '- **III.8 is created after III.4.** Cote 149’s anabelian dossier receives its own chapter instead of being folded into the chapter on the boundary of curve moduli. Existing chapter identifiers are retained, so III.8’s numerical suffix does not prescribe its reading order. `NAMES.order` does.\n\n'
        'Cotes 140-1 through 140-4 and 157-1 through 157-5 remain in III.3 and VI.6 as references to their independent editions. '
        'The nine archival parts are not reset in these programme books. Their flag policy is `independent_edition`.',
        '## 3. Complete chapter-name ledger\n\n'
        'The bilingual titles name the actual programmes and described contents. Catalogue wording survives separately in every MAP row. '
        '“Annotated” is removed from the front-door heading because this edition supplies no editorial commentary on the author’s text.\n\n' +
        table(['Book / order','Key','Old chapter label','French edition title','English edition title'],
              [(r['book']+' / '+r['order'],r['key'],old_chapters.get(r['key'],'New key' if r['key']=='III.8' else 'Prose map only: CNRS dossier'),r['title_fr'],r['title_en'])
               for r in names if r['kind']=='chapter']) +
        '\n\nRetired label: **D.2 — Two presentations in his explaining voice**. Its texts remain in the edition under the technical chapters specified above.',
        '## 4. Whole-cote relocations\n\n'
        'These seven aggregate placements change on evidence of content. Splitting a mixed cote can additionally move particular ranges without changing its aggregate’s primary programme home.\n\n' +
        table(['Cote','Old chapter','New chapter','Reason and source'],
              [(c,old_by[c]['chapter'].split()[0],moves[c][1],moves[c][2]+' Evidence: '+moves[c][3]) for c in sorted(moves,key=ckey)]),
    ]
    partial=[]
    for r in rows:
        if r['scans']!='all' and r['chapter']!=old_by[r['cote']]['chapter'].split()[0]:
            partial.append((r['cote'],r['scans'],old_by[r['cote']]['chapter'].split()[0],r['chapter'],r['title_en'],r['why']))
    sections.append('## 5. All range-level relocations\n\n'
                    'This table includes documentary pointers as well as authorial text. It makes every change of chapter at range level explicit. '
                    'A repeated destination for all ranges of a wholly moved cote records that whole-cote decision.\n\n' +
                    table(['Cote','PDF scans','Old chapter','New chapter','Edition title','Reason and evidence'],partial))
    sections.append('## 6. Complete subdivision ledger\n\n'
                    f'The following {len(units)} ranges are the entire set of explicit selections. '
                    'Their allocation is nonoverlapping and complete over the catalogue extent of each split cote. '
                    'Counts are counts of selection ranges, not claims that every range is a distinct composition. '
                    'The evidence states when a range is a cover, supporting interval, fragment, repeated witness or packet whose internal limits are not established.\n\n' +
                    table(['Cote','PDF scans','Book / chapter','Position','French title','English title','Years as recorded','Reason and evidence'],
                          [(r['cote'],r['scans'],r['book']+' / '+r['chapter'],r['position'],r['title_fr'],r['title_en'],r['years'],r['why'])
                           for r in sorted([r for r in rows if r['scans']!='all'],key=lambda x:(ckey(x['cote']),int(x['scans'].split('-')[0])))]))
    sections.append('## 7. External documents and independent editions\n\n'
                    '`reports/MAP_TEXT_FLAGS.tsv` is a sidecar to the requested MAP schema. It gives the builder an explicit pointer policy '
                    'for positively identified other-author documents, received editorial witnesses, held correspondence and the two independent editions. '
                    'These entries must not appear as promises to typeset a foreign article when its pages arrive. '
                    'The supplied-page exclusions remain separately auditable in PAGE_DISPOSITIONS. '
                    'An unknown author is not silently assigned to Grothendieck; uncertain cases are described in the decisions report.\n\n' +
                    table(['Cote','PDF scans','Policy','French reason','English reason','Evidence'],
                          [(r['cote'],r['scans'],r['policy'],r['reason_fr'],r['reason_en'],r['evidence']) for r in flags]))
    sections.append('## 8. Complete aggregate edition-title ledger\n\n'
                    'All 178 catalogue records receive French and English edition headings. '
                    'These are bibliographic/editorial headings; they do not amend any word in a transcription or translation. '
                    'Where source descriptions establish a better subject, the edition heading names it. Where they do not, the heading remains conservative. '
                    'The archive’s wording, punctuation and quotation marks remain separately reproducible.\n\n' +
                    table(['Cote','Archive title, unchanged','French edition title','English edition title','Final aggregate chapter','Placement/subdivision status'],
                          [(c,cot_by[c]['archive_title'],aggregates[c]['title_fr'],aggregates[c]['title_en'],aggregates[c]['chapter'],aggregates[c]['changed'])
                           for c in sorted(cot_by,key=ckey)]))
    no_details=[]
    for c,r in aggregates.items():
        if 'No supplied page or indexed mathematical content description' in r['why']:
            no_details.append((c,r['chapter'],r['title_en'],r['why']))
    sections.append('## 9. Retained placements without a described mathematical content basis\n\n'
                    'These cotes retain their inherited placement because the available page/notes inventory does not establish a more specific mathematical placement. '
                    'A catalogue label, or a filename alone, has not been turned into a newly asserted content discovery.\n\n' +
                    table(['Cote','Chapter','Edition heading','Recorded reason'],sorted(no_details,key=lambda x:ckey(x[0]))) +
                    '\n\nOther unchanged cotes have indexed descriptions, but no supported relocation was established. '
                    'Their individual `why` fields identify the source index or content-unit lines. '
                    'The 3,020 entries in the inherited draft-unit table are argumentative/topic subdivisions; many overlap. They were not imported as a work catalogue.')
    sections.append('## 10. Verification and limits\n\n'
                    f'- Exactly {report["inventory_cotes"]} catalogue identities and literal titles match the archive manifest.\n'
                    f'- Exactly {report["aggregate_rows"]} `all` rows exist; all {report["range_rows"]} ranges resolve to valid book/chapter keys.\n'
                    f'- All {report["split_cotes"]} split cotes partition their catalogue scan extent without overlaps or holes.\n'
                    f'- All {report["source_pages"]} supplied source page records have exactly one effective allocation.\n'
                    f'- All {len(flags)} pointer policies resolve to an exact MAP row.\n'
                    '- Referenced input files and stated line endpoints are checked by the generator; semantic placement remains an editorial judgment recorded beside the source.\n'
                    '- `reports/MAP_VALIDATION.json`, `MAP_PAGE_COVERAGE.tsv`, `MAP_EVIDENCE_CHECK.tsv` and `map_check_events.tsv` give reproducible evidence.\n'
                    '- No theorem, lemma, conjecture or proposed correction in the manuscripts has been proved or refuted by this map work. Mathematical checks reported by earlier note authors remain background and are not credited to this run.\n\n'
                    'For underdetermined internal boundaries, date/attribution limits, page reuse and the exact options chosen, see `reports/MAP_DECISIONS.md`. '
                    'Those decisions are part of the current map, not promises of unrecorded completed verification.')
    sections.append('## Final review refinement: cote 12, scan 119\n\n'
                    'The former 96–142 range is split into **96–118, 119 and 120–142**, all in II.6 and in unchanged scan order. '
                    'Scan 119 has its own printed *Local Cohomology* title and explicitly credits a seminar by A. Grothendieck and notes by R. Hartshorne. '
                    'It is retained as a distinct documentary title/proof leaf, without an autograph claim. '
                    'The printed 1967 date and 20.3.68 correction stamp concern that leaf and do not date its neighboring manuscript. '
                    'The following mathematical range is labeled as a continuation. '
                    'Evidence: pages/fr/12/12_scan119.tex:1–19; notes/notes/SP140_RD_12_checkpoint_09_20261126T2355Z_unzipped__SP140_RD_12_notes.md:78–84,203–207; notes/math_notes/K12-08__K12-08_mathnotes.md:67. '
                    'See MAP-16 in reports/MAP_DECISIONS.md and reports/RETENTION_12_119.md. '
                    'This adds two range rows; all existing book/chapter allocations and every supplied scan identity remain unchanged.')
    (out/'MAP_CHANGES.md').write_text('\n\n'.join(sections)+'\n',encoding='utf-8')
    decisions='''# Map decisions for the edition’s decision register

These decisions are applied in MAP.csv and its sidecars. They concern bibliographic evidence and allocation, not emendation of the author’s text. The parent edition’s OPEN_DECISIONS.md may incorporate or link this register.

## MAP-01 — Aggregate rows and selectable children

**Case.** The requested map needs one row per cote and one per independently identified text; selecting both would duplicate pages. **Options.** Duplicate the aggregate, omit aggregates, or treat aggregates as inventory summaries. **Decision.** Keep exactly one `all` row for each of the 178 catalogue cotes. If any ranges exist, only the range rows are selectable. **Reason.** This satisfies the inventory requirement while making the selection a partition. The generator checks both conditions.

## MAP-02 — An orphan old cote

**Case.** PLACEMENT_EVERYTHING.csv includes 110; COTES.tsv and MANIFEST.json do not. **Options.** Invent a 179th catalogue item, silently renumber, or record the discrepancy and follow the two inventories. **Decision.** Omit the orphan 110 and retain every catalogue identity verbatim. **Reason.** The user explicitly requires the 178 catalogue cotes. This is not a decision to discard an identified manuscript.

## MAP-03 — Work boundaries and internal headings

**Case.** The draft contains overlapping argumentative units; every theorem, date on an addition or internal section could be mistaken for a work. **Options.** Import all draft units, split on every heading, or require evidence of a separate textual packet. **Decision.** Use live covers, explicitly independent titles, pagination/counts, dated letters and witness structure. Internal sections in 149, 151 and 156-3/4/5 remain sections. The fully cancelled reused covers within 43 are not new live works. **Reason.** A list of arguments is not a list of compositions. The full range ledger records all accepted splits and supporting evidence.

## MAP-04 — Cover and intervening ranges

**Case.** A cover or uncharacterized leaf can interrupt positively identified texts, and the available notes do not describe every scan. **Options.** Drop the leaf, invent a work, or allocate an explicit supporting interval. **Decision.** Preserve complete nonoverlapping PDF-scan coverage. Attach supports to their surrounding packet where that is coherent; otherwise name an intervening leaf as such. **Reason.** Coverage is reproducible without manufacturing authorship, titles or text. Example: 134-2 scan91 is the positively identified foreign seminar programme; scan92 is separately retained as an intervening leaf before the letter opening at93. No foreign-sheet policy is inferred for scan92.

## MAP-05 — Underdetermined internal letter boundaries

**Case.** Some sources identify several letters but give only a collective range. Examples are Deligne’s packet in23 (56–65), the conjugacy/letter packet in123 (15–23), the three dated Breen letters in134-2 (38–78), and the later French copies in134-2 (146–185). **Options.** Guess exact internal boundaries from topic or date, duplicate physical scans, or preserve the evidenced collective packet. **Decision.** Preserve the collective packet and name the identified contents; do not fabricate separate scan limits. **Reason.** The surviving summaries support multiple texts but not every exact boundary. These ranges remain explicit and qualified, and can be subdivided mechanically when their page evidence is supplied. This is a declared bibliographic precision limit, not a claim that these letters constitute one composition.

## MAP-06 — PDF scans, site pages and manuscript pagination

**Case.** Earlier audit notes use viewer/site pages; later mathematical notes use PDF scans. The author’s pagination is a third numbering. **Options.** Copy all numbers as written or reconcile by the source’s stated convention. **Decision.** Convert site n to PDF n+1 where the audit explicitly says so (EXISTING_EDITIONS_CHECK:9). Thus the Esquisse witnesses are119/3–60 and119/79–136; the second Quillen-letter witness is134-2/93–115. Newer notes confirm the letter opens at93 and closes at115. **Reason.** These sources agree after conversion. No universal conversion is applied to every notes file. In119’s later packet, some editorial boundaries include one preceding uncharacterized support; their notes report the actual typed witness, not a claim that the support is a title sheet.

## MAP-07 — Cote119’s non-Esquisse documents

**Case.** The old CSV assigns all of119 to the front door even though its prose describes a CNRS dossier. The supplied audit and typescript notes identify two Esquisse copies, offprints, an activity report, teaching materials, repeated work accounts, a received Ronnie letter, a typescript on Galois groups/trace forms and duplicate CV/publication sequences. **Options.** Put all313 leaves in D.1, invent every document’s exact title/author, or preserve the two precise Esquisse witnesses and descriptive documentary packets. **Decision.** Route only3–60 and79–136 to D.1; route the remaining ranges to restored W.3. Preserve duplicate physical witnesses separately. **Reason.** The known documents have distinct purposes and pagination. Unknown titles/authors remain unknown. The exact date of the CNRS letter is not selected between the conflicting readings recorded in the source. The Galois-groups typescript is not attributed to Grothendieck on the basis of its location.

## MAP-08 — Manuscript date versus dossier dates

**Case.** The catalogue’s broad years may belong to a letter, offprint or paper support. **Options.** Assign the same exact composition date to all children or preserve provenance. **Decision.** Inherit the catalogue date as a dossier range unless a child has direct date evidence. Preserve the apparently inconsistent Coates date “6.1.1966” as written, rather than silently regularizing it to1967. Dates embedded in reused Récoltes et semailles leaves or corrections do not date the mathematical text on the other side. **Reason.** Bibliographic convenience cannot resolve a manuscript date.

## MAP-09 — Mixed physical scans and repeated witnesses

**Case.** Some scans contain more than one text layer; interleaved verso typescripts can interrupt mathematics. **Options.** Duplicate the scan, cut away content, or allocate the scan once and qualify the heading. **Decision.** Each scan has one effective allocation. Pure separately identifiable own typescripts are routed by subject; mixed leaves stay with their principal mathematical text. For83, pure Récoltes et semailles faces go toW.2, while mixed scan200 remains inIV.4. Distinct repeated own witnesses remain distinct. **Reason.** Scan-level selection cannot divide a mixed sheet without additional textual markup, and duplication would violate coverage.

## MAP-10 — Printed foreign text and received editorial material

**Case.** A dossier can contain a printed article, an outside translation, received comments or correspondence; such a row must not become an authorial “to come” promise. **Options.** Delete the inventory entry, typeset everything as Grothendieck, or preserve explicit documentary pointers. **Decision.** `MAP_TEXT_FLAGS.tsv` marks positively identified external documents as `external_pointer`. This includes the Delzant and Ladegaillerie offprints, the Tate/Deligne formulary, Marcus Wanderley’s paper, outside comments and correspondence, and Brown’s historical translation witnesses. Supplied-page inclusion remains independently recorded by PAGE_DISPOSITIONS. **Reason.** Their location in an author’s papers establishes custody, not authorship. Unknown attribution is explicitly described and is not converted into a positive exclusion solely from a conjectured identity. Held75/30 is a pointer to the excluded-leaf record, with no inferred authorship.

## MAP-11 — Titles and uncertainty

**Case.** An editorial heading may need to name a packet whose cover reading is uncertain. **Options.** Present a doubtful transcription as certain, copy unreadable titles verbatim, or use a descriptive edition heading. **Decision.** Use readable descriptive French and English edition headings while retaining the verbatim archive_title and an explicit uncertainty in why. For45/28–80, Hyperalgèbres is the prior reading’s leading candidate, not an emended source word. **Reason.** An edition heading is navigation, not a new diplomatic transcription. No body text is changed by this map pass.

## MAP-12 — D.2 and technical introductions

**Case.** The old map’s front door classifies161-3/4 as accessible presentations by their catalogue labels. Content notes identify products of topoi, bifaisceaux, universal properties and faithfully flat descent. **Options.** Keep the catalogue-based front door, duplicate texts in technical books, or move them and retain the evidence. **Decision.** Move161-3 toVI.1 and161-4 toI.VI, retire the now-empty D.2, and keep D.1 for the two Esquisse witnesses. **Reason.** “Introduction” does not establish beginner suitability. These texts remain fully inventoried for future supply.

## MAP-13 — Independent editions

**Case.** Cotes140 and157 are split into nine archival identifiers, while the user names the two complete works. **Options.** Reset each archival part, collapse their identities, or preserve the identities with pointers. **Decision.** Keep140-1..4 inIII.3 and157-1..5 inVI.6, all marked `independent_edition`. **Reason.** The user explicitly preserves their separate editions; the programme books need a reference, not another typesetting.

## MAP-14 — What the map checks prove

**Case.** Earlier notes contain proof discussions, test computations and proposed counterexamples. **Options.** Carry their check claims into this run’s certificate or separate bibliography from current verification. **Decision.** Record the map’s executed inventory/partition/name/evidence checks as computations, and mathematical statement checking as `none`. **Reason.** Reading a prior proof discussion while choosing a chapter does not recheck its mathematics. The map pass did not prove, disprove or independently re-prove those statements.

## MAP-15 — Machine-readable format

**Case.** The requested outputs are exact-schema CSV/TSV files, not a styled numerical workbook. **Decision.** Use UTF-8 CSV with real CSV quoting for MAP and NAMES, and explicit TSV configurations. Read source COTES as literal tabs to preserve opening quotation marks. **Reason.** Spreadsheet presentation conventions would interfere with deterministic ingestion; the requested fields and verbatim identifiers take priority. The final titles are checked against the manifest, not guessed from a parser’s dequoted output.

## MAP-16 — Local Cohomology title/proof leaf in cote 12

**Case.** Final book review identified scan 119 as an explicitly titled publication leaf interposed between the weight/level calculations. **Options.** Leave it in the larger mathematical range, exclude it as another person's work, or retain a distinct documentary unit in its actual scan position. **Decision.** Split the former 96–142 interval into 96–118, 119 and 120–142, all in II.6. Name scan 119 as the Local Cohomology proof title leaf, preserving its explicit seminar credit to A. Grothendieck and notes credit to R. Hartshorne; mark the following mathematics as a continuation. **Reason.** Its own title identifies a separate documentary text. The explicit seminar credit supports retention as a witness of Grothendieck's work without making Hartshorne's wording, the printer's cover or the correction mark autograph. The printed 1967 date and 20.3.68 proof stamp concern this leaf and do not date neighboring manuscripts. Evidence: pages/fr/12/12_scan119.tex:1–19; notes/notes/SP140_RD_12_checkpoint_09_20261126T2355Z_unzipped__SP140_RD_12_notes.md:78–84,203–207; notes/math_notes/K12-08__K12-08_mathnotes.md:67. The revision changes two range counts and subsequent II.6 positions, but no book/chapter allocation or source-page order.
'''
    (out/'reports/MAP_DECISIONS.md').write_text(decisions,encoding='utf-8')
