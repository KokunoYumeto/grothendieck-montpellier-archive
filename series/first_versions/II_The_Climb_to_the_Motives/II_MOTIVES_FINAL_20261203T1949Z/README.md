# The Climb to the Motives — Book II

**Crystals, cycles, the standard conjectures and motivic Galois groups**  
An expository monograph prepared on 3 December 2026 by GPT-6 Astra Pro (OpenAI).

## Start here

`POST.pdf` is the complete reading copy; `POST.tex` and `POST.bib` are its self-contained editable sources. The book explains the constructions connecting infinitesimal cohomology, integral structures, algebraic cycles, tensor symmetries and arithmetic realizations. It integrates the main statements of all twenty current supplied papers with the relevant expanded volume results and the classical and current primary literature. An end-of-book guide connects the narrative to the nine archival chapters.

The exposition supplies definitions, worked examples and proof mechanisms. It retains theorem hypotheses, fields of definition, signs, coefficient choices and integral denominators. Each substantive registered assertion has a status and locator. Open problems, refuted formulations and current claims are identified in the prose and registers. The monograph claims no new research theorem.

The completed edition has **96 PDF pages**, **254 registered statements**, **451 scoped check events**, **102 bibliography entries**, and **48 section/source mappings** covering the **31 mapped cotes and nine chapters**. All **20 current papers** have verified title, version, status and result mappings. The **88 source receipts** include 87 successful byte-hash checks and one failed retrieval with its successful replacement recorded separately.

Every page was rendered and visually inspected. Two missing printed reference targets were repaired and the changed pages re-inspected; the other 94 final page images matched the previously inspected images byte for byte. The final compiler log records a maximum overfull line of **1.95345 pt**, below the requested 2 pt limit, with **no missing characters, unresolved citations or references, duplicate labels, or empty printed theorem references**. Full evidence is in `audit/final_validation.json` and `audit/visual_final.json`.

The source-language screen found no exact twelve-word prose window shared with the 2,376 supplied archival page transcriptions after removing TeX/math markup. This supplements fresh mathematical composition and editorial review; it is not a semantic paraphrase certification.

## Files

| File | Purpose |
|---|---|
| `POST.pdf` | Reading and publication layout |
| `POST.tex`, `POST.bib` | Complete source and bibliography; the main file does not depend on contributor fragments |
| `SOURCES.tsv` | Section-to-cote/scan/paper mappings, with reading-scope notes |
| `RESULTS_CITED.tsv` | Stable result ID, one-line statement, status, source, identifier and exact locator |
| `CHECK_EVENTS.tsv` | Who checked each statement, when, by what method and with what scope |
| `SOURCE_RECEIPTS.tsv` | Actual primary-source addresses, SHA-256 values and portions used; failed retrievals remain visible beside successful replacements |
| `TO_POST.tsv` | Nineteen cited current or expanded manuscripts needing an exact posted version or removal of the citation before permanent publication |
| `NEW_FINDINGS.md` | No new theorem; proof-version dependency finding and mathematical/editorial corrections |
| `PLACEMENT.md` | Narrative decisions and specific bridges to the other series parts |
| `OPEN_DECISIONS.md` | Decisions made without interrupting the work, including version, status and source-access cases |
| `audit/` | Coverage, build, calculation, visual inspection and packaging records; original working notes and fragment inputs |
| `scripts/` | Assembly, metadata, finite checks, final validation and packaging programs |

## Status and checking

Proof status and checking activity answer separate questions. A theorem presented with a source proof is marked proved at the scope of that proof. A documented independent reading is attributed to the actual model and version it covered. A current targeted calculation is recorded as such. A source citation by itself is never treated as proof verification. The supplied papers' historical reviews remain scoped to their dates and versions; later changes and expanded volume assertions retain separate records.

The present work used four instances of GPT-6 Astra Pro in ChatGPT Pro mode; the separate effort setting was not exposed. The authorship section and contributor records retain the manuscripts' actual Claude and GPT credits and settings. There was no new human review. The public RH/Dirichlet-GRH certification and independent checker reports were read, and the formal statements were inspected; this work did not rebuild the Lean project. The number-field ERH report's named published-theorem inputs are retained explicitly. The newly released class-group results remain claims at the scope of their inspected release and are not dependencies of the geometric arguments.

The CM Hodge, abelian Tate and all-characteristic abelian Hodge-standard developments were read at their current primary sources and traced through the compatible tensor-group maps. The residual-plane splitting is stated over the base supporting the endomorphism. The Artin example writes the duality map needed for its Frobenius convention. The finite computations check the stated matrix identities, exact enumerations, polynomial or dimension calculations; they do not prove existence of the geometric cycles they model.

A material publication qualification concerns the integral Jacobian applications. The current external matroid paper repairs an earlier descent proof for its principal conclusions. Its odd-prime extensions refer to a forthcoming replacement input. The exact-six and higher odd-prime applications are therefore marked claimed pending that input (M023). The proved comparison, factor-six upper bound and repaired parity remain stated at their verified scope. See `NEW_FINDINGS.md` and the cited current version before changing this status.

## Archival language and access

The manuscript contains fresh mathematical exposition. It reproduces no archival quotation, translation or sentence-following paraphrase. Its early rights note points to the verified transcription repository, and its source register supplies cote and physical scan numbers. No attached source file, downloaded third-party paper, scan or third-party text extraction is included in this package.

The coverage audit accounts for all 31 mapped cotes and all nine chapters. A cote mapping records the mathematical bridge and selected leaves used; it does not assert a new line-by-line reading of every supplied transcription. Several later cote-15 leaves used by the Places paper were unavailable in the attached selection and not located in the inspected public English-layer tree. Their source-paper historical reading record is identified without claiming a fresh inspection or inventing a direct URL.

## Build and reproduce

The final PDF is built with Tectonic using the system TeX dependencies. From the package directory:

```sh
tectonic --keep-logs --keep-intermediates POST.tex
```

A conventional LaTeX/BibTeX installation can instead run `pdflatex`, `bibtex`, and `pdflatex` twice. Font and line-breaking output can vary with the installed engine; rerun the documented layout audit after any content or engine change. The supplied final PDF is the visually inspected edition.

To regenerate the main sources and registers from the original contribution records:

```sh
python3 scripts/assemble.py
python3 scripts/finish_records.py
```

The scripts use `audit/readers/` inside the delivered package. The reader records also include source-dependent preparation scripts; those require the original attachment or fresh retrieval and are retained as documentation rather than silently fetching anything during assembly.

The two principal stand-alone finite checks are:

```sh
python3 scripts/check_axes_counts.py
python3 scripts/check_plane_maps.py
```

The latter uses SymPy. Other contributor calculations and their exact outputs are in `audit/readers/`. Each records its own limited mathematical scope. No formal certification of the full exposition is claimed.

## Publication preparation

The final ZIP prepares the monograph and its evidence. It does not submit a paper publicly. `TO_POST.tsv` lists the ten unposted current papers and nine additional cited expanded manuscripts. Post the exact versions and replace their in-preparation citations with permanent identifiers, or remove those citations as requested before permanent publication. Preserve the current proof-version qualifications and rerun the layout checks after making those changes.
