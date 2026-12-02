# Editorial decisions and unresolved source questions

Decisions were made consistently to complete the requested edition without changing the manuscript readings. “Unresolved” below means that a scan or provenance check is still needed; it does not mean that a page was omitted from the deliverable.

## Scope

`records/BOOKS.tsv` supplies nine book sets covering ten cotes. Its concrete list governs over the prompt’s incidental reference to “six sets.” All 275 supplied page records belong in the books.

## D01: No change hunks

CHANGES_EN.tsv is header-only because changes/HUNKS.tsv has zero data rows; terminology and existing translation defects have their own logs.

## D02: Already-English metadata contradictions

Preserve every page with state already English unchanged, including residual French and mislabeled French pages, to honor the explicit immutability rule. Record the contradiction rather than silently translate.

## D03: Unattributed printed-looking sheets

Include every supplied PAGES row unless the supplied evidence identifies an excluded third-party printed sheet. Style alone does not establish authorship; unresolved sheets receive a provenance note.

## D04: Correspondent letter 53 scans017–020

Include and label as correspondence addressed to Grothendieck, not as prose authored by him. Signature alternatives remain unresolved.

## D05: Checker limitations

Preserve legitimate translated prose and prescribed word-sign expansions even where the supplied regex mistakes these for mathematical changes. Give exact page and line exceptions and an independent structural audit; never modify the original checker report.

## D06: Full-edition apparatus representation

The body typesets every manuscript mark and alternative; apparatus entries record literal diplomatic LaTeX for the manuscript passage and chosen reading alternative, retaining nested editorial markup. These snippets come from the per-scan input after documented layout repairs, so exact refers to the displayed variant notation, not byte identity with the original page file. The reading body applies all nested edition selections. This avoids executing graphic layout commands twice and keeps the entry notation recoverable. The apparatus format is disclosed in the prefaces.

## D07: Reading-edition link counts

A doubt contained entirely in a deleted passage or in an unchosen alternative has no visible reading-edition mark. Count visible marks separately and report all suppressed source marks; the full edition preserves them.

## D08: First-reading metadata conflict

Show first reading for all four pages whose state explicitly contains that phrase, while preserving the separately supplied French-base field in the provenance table.

## D09: Engine runtime

The installed LuaHBTeX binary has no configured format/font maps and lacks luaotfload. Bootstrap a local format and use standard Latin Modern Type 1 fonts with explicit maps, preserving LuaLaTeX compatibility and checking missing glyphs. No platform-specific font dependency is introduced.

## D10: Sources and copyright boilerplate

Use the supplied rights notice verbatim in English and a faithful French translation. The notice states the requested project position; it is not an independently verified legal determination.

## D11: Uncategorized diagonal strokes in 36_scan042

Retain the complete saved-box passage and its diagonal strokes in both forms. The transcription has no deletion wrapper or explicit cancellation comment identifying the whole block as canceled; with no scan, its omission would require a new reading. Record the ambiguity for the next scan pass. By contrast, explicit globally canceled blocks in 151_scan018 and the central column of 151_scan019 have source comments identifying their cancellation and receive edition variants.

## D12: Reading projection of canceled graphics

Remove an overlay together with its saved-box content when that content is entirely enclosed by explicit deleted markup. Preserve live neighboring material and full-edition strokes. This prevents a residual dot or slash from surviving as the only reading-edition content of a deleted drawing.

## D13: Wide source diagrams and local foldouts

Repair wide source diagrams in generated masters at their own locations, using line breaks, reduced inter-node gaps, rearranged labels, or a local landscape/A3 foldout. No whole-book shrink is applied. Retain at least 70 percent of natural formula/drawing size; resizebox scale telemetry and explicit coordinate changes are reported in TYPESETTING.md and the layout repair inventories.

## D14: Headings for typed pages and correspondence

Add a descriptive heading only where the supplied transcription or metadata establishes a typescript, prospectus, letter or reused printed letterhead. An incoming letter is labeled as addressed to Grothendieck; anonymous printed-looking sheets carry an unresolved-attribution label. All added headings and their evidence are recorded in records/page_headings.json.

## D15: Meaning of before and after layout counts

The reproducible before count comes from the earliest complete successful PDF compilation retained as logs/<book>.baseline.log; a failed early compile is separately retained as .initial.log and is not treated as a full-book baseline. Final counts use the last complete log. Visual inspection is recorded only for images actually viewed; rendered-only images are not represented as inspections.

## D16: Source IDs and apparatus line labels

Source IDs pair French and English mark kinds and their source ordinals, with explicit semantic-order mappings where translation changes word order. These IDs are the stable reference. The line labels in an apparatus refer to that generated per-scan input after documented layout repairs, so they can differ from raw-source line numbers; review TSVs use the original page-file lines.

## D17: Scope of mathematical checks

CHECK_EVENTS.tsv records only the targeted argument checks, computations and refutation actually performed. A translation review, a compiler pass, a source-link count or an inspection of a page image is not a proof check. The absence of a check event for another statement means it was not independently checked in this run; no claim of verification of all mathematics is made.

## Shared terminology decisions

Use **if and only if** for ssi/sss; **fiber product** for produit fibré; **final object** (and final sheaf) for objet final; **topoi** for the plural; **integrity** for intégrité in the supplied scheme/domain context, reserving integrality for integral dependence; retain the historical adjective **simple** without silently changing it to smooth. Preserve existing source English, including its original spelling. Every chosen term and each actual edit is recorded separately.

## Review-specific decisions

### ega_sga

# Review decisions — cotes 26, 48, 36

## Scope and evidence

All 97 supplied pages were read against their aligned English: cote 26, 10; cote 48, 5; cote 36, 82. The French remains the text of record. No scans were supplied and no reading has been settled from a scan. The applicable translation rules, all 107 archive glossary entries, family C glossary, three notation keys, audit and consistency report were consulted. `REVIEW_COVERAGE.tsv` records the individual pages. Part A has no hunks and no missing or older English pages in this scope.

The review changes translations and restores omitted or altered LaTeX in `english_new/`. It does not repair suspect mathematics in the French or English. In particular, mathematical checks are restricted to the local comparisons and calculations explicitly enumerated in `CHECK_EVENTS.tsv`; reading a theorem is not a proof check. `LOCAL_CHECK_CERTIFICATES.json` gives the concrete scalar, finite-cyclic and set examples used for three of those checks.

## Terminology and original English

Use **if and only if** for ssi/sss throughout the edition, as permitted by the supplied glossary. Use **inductive/projective limit** and **filtered** for this family. A fibré as a noun is a **bundle**; the adjective is **fibered**; a produit fibré would be a **fiber product**. The supplied audit distinguishes **integrity** (intégrité, integralness) from **integrality** (integral dependence). No occurrence of either disputed abstract noun required a change in these three cotes. Historical **simple** remains **simple**, rather than silently interpreting it as smooth. The two actual occurrences are 26_scan011:47 and 36_scan039. Ordinary abbreviations are expanded, including Chapter and number. Mathematical notation such as Ens, Pt, S-gr, pgcd and car stays as notation.

The source-English sheets 36_scan053, 055, 057 and 059 are preserved byte for byte. Restoring **fibre** in scans057/059 implements the explicit original-English rule; it is an exception to American spelling for translated prose. Two English transcription comments also retain source **centre/fibres** (26_scan011:54; 36_scan014:16). Cote26 scan009 is tagged **already English** in PAGES although its supplied text includes French. Options were to infer a metadata error and retranslate, or honor the explicit unchanged-page requirement. The latter was selected: the page remains byte identical, and the inconsistency is unresolved.

`GLOSSARY_SIDE_BY_SIDE.tsv` records the script search of every glossary row and its stated French forms across all assigned pages. The script searches both flattened prose and command-masked raw LaTeX, and includes inflections and observed abbreviations. Family restrictions are retained in the output. `GLOSSARY_RESOLUTIONS.tsv` individually resolves the remaining automatic candidates. Their absence of an English substring does not establish a translation fault: many are notation, partial words, Latin loc. cit., idioms or source-English material.

Independent doubts cannot always be converted into a single idiom without changing their scope. At 26_scan011:32, the separate pr|par and exemple|courbes marks remain separate. The existing by|by and example|curves preserves those alternatives; no combined reading has been invented. Unresolved fragments/abbreviations including Ram.|Rau.|Rem. (26_scan003:13), xprés (26_scan003:48), qct (26_scan007:6), avrons (36_scan012:11), Xxest (36_scan012:27), p.c. (36_scan029:18), ps (36_scan031:7), finicielles (36_scan037:42), ft/expr (36_scan042:60–61), fou/rigi (36_scan052:47,76), c. (36_scan069:28), V. (36_scan075:16), and f.s. (36_scan083:34) are retained without a conjectural expansion. Clear source anomalies are separately listed in SUSPECT_READINGS.

## Document type and attribution

36_scan038 has a printed-style heading “-98-”, n°316 and Lie-algebra definitions 5–6. Scans066, 068, 070 and 072 have printed-style page labels, n°384 and text about Haar measures and subgroups. The records do not supply a contrary author attribution and the scans are absent. They cannot be excluded as somebody else's printed sheets merely from typography or subject. Include them in scan order, preserve their exact content, and identify their authorship as unspecified in the supplied records. Parent edition heading for scan038: “Text with definitions 5–6 (authorship not specified in the supplied records)”. The other four can be labeled “Text on Haar measures and subgroups (authorship not specified in the supplied records)”. The source-English sheets are likewise preserved without inferring their authorship from style.

## Structure, check exceptions and source identifiers

All 97 English pages now have exactly the French line counts. Restored source structure includes the missing display terminator at 36_scan032:64; missing drawing bounding-box commands at 36_scan052:71,81; altered drawing coordinates at 36_scan034:107 and 36_scan036:80; the doubled slash at 36_scan004:9; and terminal blank lines. These are translation-copy repairs, not changes to French readings.

The unmodified supplied checker reports zero issues for cotes26/48 and six formula candidates for cote36. `REPORT_EXCEPTIONS.tsv` names each exact location: hat/widehat-m word signs (008,031), escaped dollar misparsed as a math opener (032), optional spacing after row breaks misparsed as display openers (048,054), and the word-sign equals introducing the primed inclusion chain (081). Restoring an equals in the last case would incorrectly turn an ordinary word-sign into mathematics. A supplementary comparison fixes these lexical/parser limitations in memory, without modifying the supplied checker or page texts, and passes all97 pages; it is explicitly not substituted for the supplied REPORT.

`MARK_INVENTORY.tsv` inventories 6,796 marks across the two languages. The 308 multiple-mark lexical groups were examined for order changes, alongside exact-content candidates. `MARK_REORDER.tsv` records four two-way swaps: unsure exact/sequences and linear/representation in36_scan037; the deleted plural suffixes of fiber functor in48_scan004; and handwritten plural suffixes in m-th powers in36_scan023. The unique-exact-content candidate mapping French e to English e at36_scan023 is coincidental and rejected: the proper mapping is e→ese, es→e at their original ordinal positions. Source identifiers must follow the approved semantic swaps, not the incidental identical letters.

## Suspect-reading confidence

Confidence assesses the anomaly and proposed reading, not visual confirmation. “Transcription misreading” versus “pen slip” is a most-likely classification; without scans the distinction remains provisional. Source slips, including the minus sign in the general quadratic identity at36_scan056:72 and torsion-factor anomalies at36_scan062/071, stay unchanged in both language page files.

### Unresolved graphical cancellation on 36_scan042

The saved text block on this page is crossed by long diagonal strokes, but no supplied deletion wrapper or explicit transcription comment identifies the block as canceled. The alternatives were to omit the block in the reading edition or preserve the supplied semantic markup. Preserve it in both forms; retain the strokes, and check their meaning in the next scan pass. Inferring a new omission would decide a reading without the scan.

## Local reading-form graphics during typesetting

Visual PDF inspection found that the saved cancellation boxes at36_scan048 (both the marginal and body block) and36_scan051 became tiny dark specks when their wholly deleted contents were removed in the reading edition. Each entire textual box is explicitly enclosed in a supplied `\deleted` mark. The local typesetting plugin therefore omits those complete saved-box/cancellation-overlay units only in the reading form; the full form retains them unchanged. At36_scan052 it likewise omits the first, wholly deleted saved revision box from the reading form, and suppresses only the diagonal over the deleted lower line of the second box while retaining its surviving inserted words. These cases are distinguished from36_scan042, whose text has no enclosing deletion mark and remains in both forms. Original French and reviewed English files are unchanged by these layout repairs.


### groups_stacks

# Review decisions: cotes 53, 71, 75, 104

## Scope and completion

All 88 supplied page pairs were read line by line: 32 pages of cote 53, 10 of cote 71, 30 of cote 75, and 16 of cote 104. `REVIEW_COVERAGE.tsv` identifies every page and the SHA-256 of the French reviewed. There are no hunks and no older or missing-English pages in this assignment. Part A therefore requires no change row here. The French page files were not edited.

`glossary_audit.py` searches every one of the 107 archive glossary entries in all four cotes, including entries outside the applicable family, with explicit French inflections, observed abbreviations, and word signs. It retains side-by-side lines, zero-match entries, and family applicability. Families D, E, and F were read against the archive glossary and the notation keys. All 128 remaining applicable candidate rows were inspected; their contextual dispositions are in `GLOSSARY_CANDIDATE_REVIEW.tsv`. Expected-word indicators are screening aids, not proof of correct translation. Every page received the separate human-readable line-by-line comparison.

## Terminology and ordinary-language signs

- Use **if and only if** for ssi, sss, and the ss alternative where that expansion is established by its alternatives and sentence. This is the edition-wide choice allowed by the glossary note.
- Use **filtered** in cote 53 for filtrant. Its group-theoretic family uses **inductive limit / projective limit**. Cote 104 follows the stacks-family glossary, but original English passages remain untouched.
- Use **integrity** for intégrité, following `AUDIT_EN_20261122.md`, which distinguishes the property of being an integral scheme/domain from integral dependence. The adjective intègre remains **integral**.
- Expand VA/V.A in these French passages as **abelian variety / abelian varieties**. No instruction in this family authorizes retaining the prose abbreviation.
- Use **semidirect product** for produit semi-direct and the fractional word-sign ½ direct. Removing the fraction here is translating a word, not altering a factor in a formula.
- Use **pullback** for the inverse image of a group extension in 75_scan012–013; the following exact-sequence square identifies this construction. Inverse images of subsets keep their ordinary wording.
- Use **affine hull / linear hull** for the polygon construction's enveloppe affine / enveloppe vectorielle, consistently across the relevant pages.
- Expand ordinary sup, df/dfn, and the noun vect. as **supremum**, **definition**, and **vector space** in the identified contexts. Mathematical operator names and category subscripts remain notation.
- Translate ordinary French words inside formulas and drawing nodes. Keep object/category names such as `ens` as subscripts, `Hom`, `Isom`, `Aut`, `numérot`, `Préord`, and the author's mathematical symbols. **Maquette** remains the author's term, as the glossary requires.
- American spelling is used in translated prose: **coloring**, **center**, **fiber**, **neighborhood**, **disk**, and the relevant -ize forms. The original source-English passages remain verbatim.

Every change made during this review is in `TERMS_CHANGED.tsv` or `EDITS.tsv`. Sequential change events on one line are retained rather than falsely presenting intermediate versions as independent source states. Their final result is the page in `english_new/`.

## Uncertain readings and unexplained abbreviations

All alternatives remain, including identical English renderings when the French alternatives differ only in gender, spelling, or abbreviation. No uncertain source glyph has been resolved from mathematical plausibility. Unexplained fragments remain literal where context does not safely determine a word: for example `pr.` (53_scan003), `pf|f` (53_scan005), `Su` and `et cont.` (53_scan006), `re|ré` (53_scan008), `s.` (53_scan010), `ext.` (53_scan011), `Con` (53_scan012), `â` and `s.-` (53_scan015), `d.i.` and `discre` (53_scan016), `fon.` (53_scan024), `c.s.` and `pr.` (53_scan029), `s.` (53_scan030), `So` and `f` (53_scan033), `v.a.|v.ex.` (75_scan005), `is` (75_scan009), `stan|st` (75_scan018), `Al` (75_scan020), `cas.` (75_scan028), `rp|resp` (104_scan005), `plui` (104_scan007), `Don` and `stabilis` (104_scan009), `cel` (104_scan010), and `t.` (104_scan017). Their uncertainty marks are preserved. Source comments are retained as comments; they are not prose requiring terminology normalization.

`MARK_REORDER.tsv` gives exact semantic mappings where English adjective order changes the order of two occurrences of the same kind of mark. Ordinals are one-based within the page and mark kind. This keeps the bilingual masters' source IDs attached to the same manuscript reading rather than to a new positional neighbor.

## Already-English metadata and correspondence

The seven pages designated `already English` in this assignment were preserved byte-for-byte, in accordance with the explicit task rule. Three metadata discrepancies are recorded: 53_scan034 has French prose throughout; 71_scan007 has `ordonné` at line 10 in a canceled diagram; and 71_scan013 has `tel que` at line 29 in canceled mathematics. These were not silently translated by overriding the page-state instruction.

53_scan017–020 form an incoming letter addressed to Professor Grothendieck, dated June 15, 1973 (53_scan017, line 6). Its uncertain signature is at 53_scan020, line 53: `\unsure{F|T} \unsure{J|G} Se\unsure{rv|w}edi\unsure{o|s}`; the affiliation on line 54 is Dalhousie University, Halifax, N.S. It is included because it is explicitly in PAGES and is correspondence, not an excluded third-party printed sheet. The books must label it as a letter addressed to Grothendieck and must not attribute its words or uncertain signature to him.

104_scan006, line 9, is an original English typescript passage within a mixed-language page. Its wording, spelling, spacing error `amountsto`, and use of projective/direct limits remain unchanged under the original-English rule.

## Checker reconciliation

The supplied checker was run without modification. All 88 pages have exact line counts, matching transcription-mark counts, matching drawing skeletons, and matching total literal alternative bars. Every designated already-English page is byte-identical to the supplied English. Nineteen pages produce formula warnings; all are itemized by page and line in `REPORT_EXCEPTIONS.md` and `CHECKER_FINDINGS.tsv`.

The warnings concern ordinary-language superscripts and the half-sign, bare translated words in mathematical contexts, prose inside parboxes/minipages, or a regex mistaking the second backslash of a spaced row break for a display opener. Altering the English to suppress these warnings would violate the glossary or fail to translate the French. Their raw unmatched spans are saved in `CHECKER_DETAILS.tsv`; no unexplained checker failure remains. Layout repairs are applied later in generated masters, not to the diplomatic pages.

## Mathematical check scope

The suspect-reading file distinguishes apparent transcription misreadings from possible original pen slips and records confidence. No proposed reading is substituted into the French or English. Local checks actually performed—type/binder comparisons, cardinality calculations, boundary cases, explicit counterexamples, and the cone argument—are recorded separately in `CHECK_EVENTS.tsv`, using the allowed event types. Their outcomes describe exactly what was checked, including conditional conventions and limitations. The file does not claim independent re-proofs of all statements or blanket mathematical certification of any page. Merely reading the other statements is not counted as a mathematical check.

Particular findings include the incoming letter's counit domain, action-side inconsistencies in the torsor notes, small-cardinality restrictions on sign-torsor quotient identifications, and reversed/missing indices in the stacks construction. These are review targets for the next scan pass, not corrections to the manuscript.

## Typesetting handoff

After this review, the page files are frozen. Source-local TeX and layout repairs for AR53, AR71, AR75, and AR104 belong in `scripts/layout_plugins/groups_stacks.py` and the generated per-book repair logs. The parent builder integrates these review reports, correspondence headings, semantic mark mappings, and global link/coverage checks. Visual QA records are added as the reader builds are completed.

## Final typesetting signoff

The sixteen forms of AR53, AR71, AR75, and AR104 completed final two-pass builds on December 2, 2026. All 88 reviewed English hashes remain unchanged. `QA.md` explains the local layout repairs, scale audit, and manual inspection scope; `VISUAL_REVIEW.tsv` records 149 actually inspected physical pages, with 20 individual rechecks after the last spacing changes. The final builds have no overflow above 2 pt, no missing-character warnings, and no off-sheet text/vector candidates. The minimum measured resizebox factor is 0.8082718492; the former small notes at 75_scan027 and 104_scan006 now render at natural size. `TYPESETTING_SUMMARY.json`, `FINAL_PDFS.tsv`, and the QA tables retain the exact evidence and artifact hashes. No source-local layout issue or rebuild remains pending.


### topos_formal

# Decisions for cotes 141, 39, and 151

Review completed on 2026-12-02 by GPT-6 Astra (ChatGPT Pro mode), effort setting not exposed; run AR4-20261202-topos-formal. All 90 pages were read line by line in French and English. Four missing translations were written. No scans were available.

## Pages labeled already English

Honor the explicit unchanged rule for every page with state already English, even when residual French prose is present. In particular 141_scan011 contains French headings and prose; it remains byte-identical to the supplied page, and the metadata inconsistency is reported rather than silently translated.

## First-reading state conflict

The four newly translated pages all carry the first-reading warning because their state field explicitly says a first reading, even though 151_scan002,037,051 have base Claude second pass. Keep both metadata facts in the book provenance table.

## Residual French in already-English diagram pages

151_scan005 includes a French diagram label (pour g in G_3) but has state already English. Like 141_scan011, it is retained byte-for-byte under the explicit unchanged rule; no silent metadata correction is made.

## Unresolved barred-vu alternative at 151_scan054:L11

Translate the first alternative (barred m = même) as even, but retain the second barred-vu glyph exactly. The latter is not a settled word-sign in the notation key; no expansion is guessed. Both alternatives and the doubt mark remain.

## Unresolved abbreviation en. at 151_scan065:L12

The source says ce diagramme est en. (19). The abbreviation is not settled by the supplied glossary or notation key, so en. is retained in English instead of guessing exactly, in, or another expansion. It awaits a scan check.

## Already-English residual French extended

141_scan010, 141_scan011, 141_scan015, 151_scan005, 151_scan018, and 151_scan019 retain their supplied bytes exactly. The latter diagram pages also include French prose; metadata and explicit unchanged instruction take precedence over translating those fragments.

## Terminology scope

Family H applies to 141 and family I to 151. No family glossary explicitly assigns 39, so its formal-algebra vocabulary follows the archive-wide terms, with EGA/SGA family C consulted for contextual algebra terminology. The archive allows family-specific direct/inverse versus inductive/projective limits.

## Resolved lexical choices

Use if and only if for ssi/sss; antiderivative and antidifferentiation for primitive/primitivation; fiber product for produit fibré; externally for extérieurement in isomorphism statements, and outer for the action/group terms. These were coordinated with the other reviewers.

## Glossary search false positives

All 107 archive entries and all 233 entries in family C/H/I files were searched across all 90 pages. Side-by-side hit listings include unit pt, TikZ node names fibre/top, category names Ens/Equiv/Top, can as a named arrow, and words split over line boundaries; these are not untranslated prose. The locutions donner lieu, avoir lieu, and figure pas do not take locus or figure.

## Formula and diagram parser exceptions

The unmodified supplied checker reports five pages. Four flags arise from its handling of superscript word signs or a line-break spacing command; one from a nonrecursive TikZ regex stopping at an inner picture and treating translated node words as drawing code. Exact exceptions are listed; faithful translations take precedence over these parser false positives.

## No source mathematical emendation

Every suspect is a proposal for a later scan comparison, never an alteration of the French or the mathematical English. CHECK_EVENTS records only explicit local consistency, typing, counterexample, or tuple calculations, not a proof review inferred from reading. Manuscript scans were unavailable.

## Exact formula whitespace

Restored the single aligned formula span in 39_scan019:L15 that differed only by omitted source whitespace. The restoration script only acts on identical mathematical characters modulo whitespace and excludes author-English pages.

## Line-count convention

EN_WRITTEN_HERE and coverage use the supplied checker/records convention, `len(text.split("\n"))`, including the empty final segment after the terminating newline. Thus the four new pages have 34, 12, 39, and 34 lines for 39_scan020, 151_scan002, 151_scan037, and 151_scan051 respectively.

## Review outputs

The full manual ledger is state.json. TERMS_CHANGED contains terminology/sign-expansion changes; EDITS contains alignment, translation-fidelity, and formula-whitespace changes. GLOSSARY_SIDE_BY_SIDE preserves every hit of each glossary entry, and GLOSSARY_CANDIDATE_REVIEW explains all lexical flags. The six records in MARK_REORDER map source meanings across the two language orders. Custom graphical cancellations are recorded separately and handled only by the reader-generation plugin.

