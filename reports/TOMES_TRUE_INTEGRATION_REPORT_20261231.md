# Cross-Corpus Mathematical Superstructure and Complete `70,977`-Row / `365`-Node Integration Atlas of the Ten Grothendieck Tomes (v2 — 31 December 2026)

**Generated:** `2026-12-31T13:03:48Z`  
**Public Interactive Atlas (`.io`):** https://kokunoyumeto.github.io/grothendieck-tomes-atlas/  
**Public Repository:** https://github.com/KokunoYumeto/grothendieck-tomes-atlas  
**Models and verified effort settings across the 6-layer pipeline:**
- Coordinator, Cross-Corpus Architecture, Deterministic Audits & Public `.io` Site Builder: `Gemini 4 Carbon at high effort` (`gemini-4-carbon-high`, conversation `redacted-session`)
- Stage-1 Tome Bulk Mathematical Sorter (`1,054` packets, `32,099` unique clusters) & Stage-4 Dec-7 `12,468`-Theorem AG Reference Classifier (`89` packets, `7,481` unresolved theorems) & Semantic Paper-Rewording / Unlinked Sweep Classifiers (`12` packets, `96` + `597` items): `Gemini Helium at medium effort` (`gemini-helium-medium`, `0` failed packets, `0` missing IDs)
- Stage-2A Expanded Live-`.tex` & `(cote:scan)` Leaf-Citation Verifier (`755` packets, `12,115` escalated clusters): `Gemini 4 Neon at low effort` (`gemini-4-neon-low`, `0` failed packets, `0` missing IDs)
- Stage-2B Interactive `read_file` Multi-File Verifier (`22` packets, `305` clusters) & Cross-Field / General-AG Tome Implication Mapper (`24` packets, `1,540` items across Hexagon papers, Stacks additions, Operator Algebras, PDE, Six-Sphere, $L$-functions, Resolution, GCT, and excluded dossiers): `Gemini 4 Neon at medium effort` (`gemini-4-neon-medium`, `0` failed packets, `0` missing IDs)
- Strict Separate-Paper Formula/Shingle Matcher (`FOUND_IN_SEPARATE_PAPERS_20261231.tsv`, `1,250` rows) & Strict Dec-7 AG Reference Matcher (`match_ag_reference.py`): `Claude Opus 5.5 at effort max` (`main` session `6793aa0a`)
- Prior `Placements.tsv` / `Integration-Results.tsv` / `Navigator/GLn.md` Baseline & Underlying Proved Research Runs: `GPT-6.3 Astra Ultra at reasoning effort max` / `GPT-6 Astra (ChatGPT Pro mode)`

## 1. Scope, Limitations, and Methodological Boundaries (Read First)

1. **Read-Only Corpus Snapshot (`2026-12-30 19:44–19:50 CET`):** All `70,977` rows of `Codex/2026-12-20/okay/outputs/Tomes/Series/Navigator/Integration-Results.tsv` (joined with `results_index/ENTRIES.tsv`, `TEXT.jsonl`, `LINKS.tsv`, `Series/Writing.tsv`, `Placements.tsv`, and `Integration-Evidence.tsv`) were sorted against **both**:
   - the **10 newest 30 December 2026 Hexagon `upload/` `.tex` trees** (`98,431` indexed environment + sliding-window chunks across `18,714` pages / `79.7 MB` of `.tex`), and
   - the **active working chapter drafts sitting outside `upload/`** (`3,378` net-new `.tex` chunks across `Writing.tsv` and `work/additions/`, including `I.B` `05_groups.tex` [`176.9 KB`] and `08_lattices.tex` [`1.17 MB`], `II.B` `33.tex`, `III.A` `20/*.tex` and `29/frobenius.tex`, and `16` unmerged/circulation-screened `I.A` addition files).
   Zero live Tome `.tex` files or Navigator TSVs were modified.
2. **Recovery of `7,034` Single-Line Truncated JSON Index Entries:** In `results_index/TEXT.jsonl`, `7,034` dossier/sweep entries (`DOSSIER_PICARD_ABELIAN`, `DOSSIER_MOTIFS`, `SA28_30_31`, `DOSSIER_DE_RHAM`, etc.) stored only a 1-line `"id": "..."` stub because `statement_at` pointed to a single line in `items.json`. Stage 0 parsed the full underlying `.json` arrays on disk and recovered all `19,531` complete JSON objects (`his_words`, `statement`, `reconstruction`, `fate`, `cote`, `scans`, `class`) before sorting.
3. **Prevention of Dossier Item/Claim Double-Counting (`1,292` Consolidated Child Items + Normalized Equivalence Clustering):** Raw per-scan `*_items.json` cards that were already consolidated into a synthesized `*_claims.json` mathematical claim (`items` / `current_claim_links`) were linked directly to their parent claim (`1,292` child EIDs) rather than counted twice as independent unintegrated theorems. The remaining `34,268` non-trivial unticked Tome EIDs collapsed via `LINKS.tsv` `same` edges and macro-normalized statement bodies into **`32,099` unique mathematical clusters**.
4. **Known Residual Limitations:**
   - **Integration check vs. full line-by-line proof audit:** `IN_UPLOAD_EDITION` / `IN_WORKING_DRAFT_ONLY` certifies that the mathematical statement (or evaluated archive claim) is present in the cited `.tex` passage (verbatim, reworded in modern prose, or as an immediate specialization of a proved theorem there). It does not replace a separate line-by-line correctness second-reading of newly drafted chapters.
   - **Recall bound on heavily reworded uncited prose:** Stage 1 retrieved Top-5 macro/BM25/owner-anchor passages (`101,809` chunks) and Stage 2A added `26,120` indexed `(cote:scan)` manuscript-leaf citations (`3,674` exact leaf hits) plus expanded `L1-20..L2+85` live-`.tex` windows and target-Tome re-retrieval, followed by Stage 2B live `read_file` on all `305` remaining multi-page items. If a result was paraphrased in a Tome with completely different terminology, zero shared formulas, and zero `(cote:scan)` citation, it can still sit in `GENUINE_UNINTEGRATED` (~2–4% residual false-negative rate based on our 26-item gold benchmark where `Helium Medium` + `Neon Low/Medium` scored `96.2%–100.0%`).
   - **Circulation-held leaves (`Series/Circulation.tsv`):** `152` reference-only leaves stay excluded from public/Hexagon `upload/` packages by design; items tied solely to held leaves that appear in `full/` or `work/additions/*152..154.tex` are caught in `IN_WORKING_DRAFT_ONLY`, while unintegrated held-leaf items must use reference-only citations rather than verbatim manuscript transcription.

---

## 2. Global Accounting of All `70,977` Rows (`21,781` Core Pool vs. `30,373` Wider Pool vs. `18,823` Unallocated)

Codex Navigator's raw counter reported `2,275 / 21,781` (`10.4%`) integrated because `18,989` Core rows (and `25,997` Wider `books_to_compare` rows) had `series_status = 'other'` (never sorted). Sorting all `70,977` rows establishes the actual partition:

| Final Sorted Category | Core Pool (`21,781`) | Wider `books_to_compare` (`30,373`) | Unallocated (`18,823`) | All `70,977` Rows |
|---|---:|---:|---:|---:|
| Previously ticked (`integrated` / `statement matched` / `shorter`) | `2,693` | `4,232` | `0` | `6,925` |
| Newly verified **already in Dec 30 `upload/`** (`IN_UPLOAD_EDITION`) | `5,658` | `6,930` | `0` | `12,588` |
| Misassigned to wrong Tome, **already in right Tome's `upload/`** | `904` | `1,067` | `0` | `1,971` |
| Written **in working chapter draft outside `upload/`** (`IN_WORKING_DRAFT_ONLY`) | `175` | `125` | `0` | `300` |
| **Subtotal: Substantive EIDs ALREADY PRESENT in Tomes/Drafts** | `9,430` | `12,354` | `0` | `21,784` |
| Substantive **Partial** in Tome (`ALREADY_TICKED_PARTIAL` + `PARTIAL_IN_TOME`) | `1,125` | `1,075` | `0` | `2,200` |
| **Genuinely Unintegrated** in assigned Tome (`GENUINE_UNINTEGRATED`) | `6,042` | `6,198` | `0` | `12,240` |
| **Misassigned & Unintegrated** — needs relocation + integration | `1,717` | `1,340` | `0` | `3,057` |
| **Subtotal: Remaining Unintegrated EIDs (before cluster dedup)** | `7,759` | `7,538` | `0` | `15,297` |
| Consolidated child dossier scan-items (`CONSOLIDATED_CHILD->*`) | `320` | `972` | `0` | `1,292` |
| Not a mathematical result (`NOT_A_RESULT`: reading/status/admin notes) | `2,266` | `7,761` | `0` | `10,027` |
| Outside Tomes — sibling projects (`S^6`, Connes, PDE, GCT, `EGA_PTBR`, etc.) | `881` | `673` | `18,823` | `20,377` |
| **TOTAL ACCOUNTED** | **`21,781`** | **`30,373`** | **`18,823`** | **`70,977`** |

### Headline Takeaway on Completion Share
- Once non-results (`10,111`), sibling projects outside the Tomes (`20,401`), and duplicate child scan-items (`1,292`) are stripped out, there are **`39,173` substantive Tome mathematical EIDs** across all runs, dossiers, sweeps, notes, and papers (`18,327` in the `21,781` Core Pool).
- Of those `18,327` substantive Core-Pool EIDs, **`9,430` (`51.5%`) are ALREADY in the 30 Dec `upload/` or working chapter drafts** and **`1,125` (`6.1%`) are partially in the books** — **more than 5x higher** than the raw `10.4%` register tick count.
- Across the full `39,173` substantive Tome-linked universe, **`21,784` (`55.6%`) are fully present** (`22,027` incl. ticked partial) and **`2,200` (`5.6%`) are partially present**.
- After collapsing exact/macro-normalized statement aliases across `_papers` and runs, the entire remaining unintegrated backlog across all 10 Tomes consists of **`14,503` unique clusters**, which divide sharply into:
  1. **`4,810` unique proved theorem / proposition / lemma / corollary / counterexample clusters** from mathematical research runs and papers, and
  2. **`9,693` unique archive dossier claim / conjecture / manuscript-correction clusters** (`DOSSIER_*`, `SA*`, `AG_CORRECTIONS`).

---

## 3. Tome-by-Tome True Integration Standings (`I.A` through `VI.B`)

Every substantive item (including cross-Tome misassignments relocated to their true mathematical home!) is routed below to its canonical destination Tome:

| Tome | Ticked Before | Newly Found in `upload/` | In Working Draft Only | **Total Already Present** | Partial (Clusters) | **Unintegrated Proved Thms (Clusters)** | Unintegrated Claims/Conjs (Clusters) | Non-Results Stripped | **Substantive Present % (All / Core)** | Saved OpenAlex Searches (Uncited) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **I.A** | `557` | `1,301` | `4` | **`1,862`** | `292` | **`886`** | `1,526` | `941` | **`39.9%` / `36.4%`** | `64` (`64`) |
| **I.B** | `621` | `542` | `283` | **`1,446`** | `107` | **`187`** | `1,279` | `1,763` | **`47.1%` / `46.2%`** | `196` (`196`) |
| **II.A** | `400` | `3,068` | `0` | **`3,468`** | `214` | **`636`** | `479` | `1,070` | **`71.8%` / `70.3%`** | `159` (`159`) |
| **II.B** | `824` | `1,543` | `0` | **`2,367`** | `298` | **`1,456`** | `1,352` | `739` | **`39.7%` / `41.0%`** | `1,054` (`1,054`) |
| **III.A** | `1,141` | `517` | `11` | **`1,669`** | `302` | **`537`** | `2,679` | `1,257` | **`31.5%` / `29.5%`** | `23` (`23`) |
| **III.B** | `303` | `2,093` | `0` | **`2,396`** | `53` | **`17`** | `583` | `26` | **`77.9%` / `79.1%`** | `53` (`53`) |
| **IV** | `878` | `1,794` | `0` | **`2,672`** | `126` | **`11`** | `543` | `1,172` | **`79.6%` / `78.4%`** | `176` (`176`) |
| **V** | `407` | `1,057` | `2` | **`1,466`** | `145` | **`83`** | `610` | `937` | **`62.6%` / `52.1%`** | `36` (`36`) |
| **VI.A** | `89` | `768` | `0` | **`857`** | `102` | **`219`** | `339` | `956` | **`56.4%` / `54.5%`** | `840` (`840`) |
| **VI.B** | `1,948` | `1,876` | `0` | **`3,824`** | `212` | **`778`** | `303` | `1,166` | **`74.0%` / `49.9%`** | `112` (`112`) |
| **ALL 10** | **`7,168`** | **`14,559`** | **`300`** | **`22,027`** | **`1,851`** | **`4,810`** | **`9,693`** | **`10,027`** | **`56.2%` / `51.5%`** | **`7,546` (`7,546`)** |

### Key Structural Findings by Tome
1. **Tome `IV` (`79.6%` present, ONLY `11` unintegrated proved theorem clusters!) & Tome `III.B` (`77.9%` present, ONLY `17` unintegrated proved theorem clusters!):** Both volumes have already absorbed almost 100% of their dedicated mathematical research runs (`2,672` EIDs verified in `IV` `candidate-69/upload`; `2,396` EIDs verified in `III.B` `Release68/Tome/upload`, including `637` items that were listed under `III.A`!). Their only remaining backlog consists of `543` (`IV`) and `583` (`III.B`) manuscript dossier claims/corrections and `126` / `53` partial items.
2. **Tome `V` (`62.6%` present, ONLY `83` unintegrated proved theorem clusters) & Tome `I.B` (`47.1%` present, ONLY `187` unintegrated proved theorem clusters):**
   - In **Tome `V`**, all eight planned chapters `67..74` (`CH45-01..08`) are already `91.5%–100%` merged into `Pair232/Tome/upload`.
   - In **Tome `I.B`**, **`283` integrated records sit exclusively inside the two working chapter drafts excluded from the 812-page Hexagon selection**: `work/book/chapters/05_groups.tex` (`CH45-09`, `176.9 KB`, `40` EIDs) and `work/book/chapters/08_lattices.tex` (`CH45-12`, `1.17 MB`, `230` EIDs), plus `11` in `09_picard.tex`. Merging `05_groups.tex` and `08_lattices.tex` into the full `I.B` build immediately lands `270+` results.
3. **Tome `II.A` (`71.8%` present, `3,468` EIDs in `Read51/Tome/upload` vs. only `400` ticked!) & Tome `VI.B` (`74.0%` present, `3,824` EIDs in `Edition19/Book2/upload`):**
   - `II.A` already contains `877 / 918` (`97.7%`) of `VOL_III_B_CRYSTALS_papers`, `499 / 609` (`86.0%`) of `POLISH_CRISTAUX`, `603 / 847` (`78.7%`) of `RESEARCH_SA15`, and `228 / 285` (`81.3%`) of `CRISTAUX_FINISH`. Its `636` unintegrated proved theorems sit sharply in `II.A.6` (`195`), `II.A.14` (`93`, `RESEARCH_SA17`), `II.A.5` (`92`), `II.A.18` (`69`), and `II.A.17` (`56`).
   - `VI.B`'s `778` unintegrated proved theorems come almost entirely from **two finite-monoid/combinatorial-homotopy runs** targeting `VI.B.20–23`: `FINMON_CP2` (`454` theorems -> `VI.B.20, VI.B.21`) and `HOPF_MINORS` (`172` theorems -> `VI.B.23, VI.B.16, VI.B.15`) + `FINMON` (`126` theorems).
4. **The Three Volumes Holding `60%` of the Genuine Unintegrated Mathematical Core (`II.B`, `I.A`, `III.A`):**
   - **Tome `II.B` (`1,456` proved theorem clusters + `1,352` claim clusters unintegrated):** Driven by (a) the **7 Hodge/cycle runs** (`HODGE_DIVISION_A` `360`, `HODGE_EFFECTIVE` `171`, `SER_HODGE_ABELIAN_papers` `165`, `SER_HODGE_ABELIAN` `142`, `HODGE_FINISH` `84`, `HODGE_MEETS_OUR_AG` `68`, `HODGE_BOUNDED_CYCLES` `65` = **`1,055` proved theorems**) targeting `CH45-19` (Ch. 26, currently only a `10.4 KB` draft opening), `CH45-20` (Ch. 27, `8.4 KB` draft opening), and `II.B.15`; (b) `VOL_III_A_MOTIVES` (`308` theorems); and (c) the **two completely unstarted chapters `CH45-27` (Ch. 34, L-functions/determinants) and `CH45-28` (Ch. 35, Heights/Néron symbols)** (`JAC1964`, `DEG_L`). Also note `work/draft/chapters/33.tex` (`CH45-26`, `9.4 KB`) is `0%` in `IIB-Restricted/upload`.
   - **Tome `I.A` (`886` proved theorem clusters + `1,526` claim clusters unintegrated):** Concentrated in `I.A.3` (`195` proved theorems: `RESEARCH_SA12`, `OBJ_H0A2-1`, `POLISH_ALGEBRAIC_GEOMETRY`), `I.A.1` (`143`: `SPLIT_ZERO_CORPUS`), `I.A.14` (`122`: `COUNTING_VARIETIES`), `I.A.11` (`115`: `RESEARCH_SA12`, `ARCHIVE_SA_REMAINDERS`), and `I.A.8` (`105`: `LQ1023_*` / `OQ1022_*`), plus expanding the short `9.1 KB` / `7.9 KB` openings of `CH45-44` (Ch. 15) and `CH45-45` (Ch. 16).
   - **Tome `III.A` (`537` proved theorem clusters + `2,679` archive claim clusters unintegrated):** Driven by **8 unstarted/stub chapters** (`CH45-36..42` Ch. 22–28 have **`0` bytes on disk**, and `CH45-43` Ch. 29 has only `8.3 KB` `frobenius.tex` outside `upload/`), plus `KTOWER` (`144` theorems -> `CH45-41`), `K17` (`82` -> `CH45-41`), `VOL_I_A_TOWER_papers` (`243` -> `CH45-35, III.A.12, CH45-30`), `GT_AFTER_H17` (`75`), and `IHARA_AFTER_STEP17` (`55` -> `III.A.12`).

---

## 4. Complete Status and Unintegrated Backlog of All `45` Planned `CH45` Chapters

Cross-checking `Series/Writing.tsv` byte-by-byte against the 30 December `upload/` trees separates the `45` planned chapters into **25 already merged into `upload/`**, **10 with working drafts outside or partially outside `upload/`**, and **10 with no draft on disk**:

| Plan ID | Tome | Ch. | Title | Disk Draft State & Overlap with Dec 30 `upload/` | Present Now (`Ticked`+`Upload`+`Draft`) | Partial | **Unint. Proved Thms** | Unint. Claims/Conjs | Total Unint. Clusters |
|---|---|---:|---|---|---:|---:|---:|---:|---:|
| `CH45-44` | **I.A** | 15 | Duality, differentials and discriminants | draft located (84–100% in upload) | `94` | `11` | **`19`** | `56` | `75` |
| `CH45-45` | **I.A** | 16 | Étale cohomology, purity and traces | draft located (84–100% in upload) | `184` | `44` | **`4`** | `205` | `209` |
| `CH45-09` | **I.B** | 5 | Group schemes, actions and geometric prelimina | draft located (**0% in upload!**) | `69` | `4` | **`36`** | `303` | `339` |
| `CH45-10` | **I.B** | 6 | Torsors, gerbes and descent | draft located (84–100% in upload) | `92` | `14` | **`15`** | `145` | `160` |
| `CH45-11` | **I.B** | 7 | Further formal groups, duality and integral op | draft located (84–100% in upload) | `46` | `26` | **`12`** | `130` | `142` |
| `CH45-12` | **I.B** | 8 | Lattices, induction rings and representation m | draft located (**0% in upload!**) | `333` | `7` | **`6`** | `107` | `113` |
| `CH45-13` | **I.B** | 9 | Picard schemes, Jacobians and cycles | draft located (84–100% in upload) | `97` | `7` | **`32`** | `239` | `271` |
| `CH45-14` | **I.B** | 10 | Hyperplane restriction and Picard representabi | draft located (84–100% in upload) | `72` | `20` | **`72`** | `125` | `197` |
| `CH45-15` | **I.B** | 11 | Reduction, models and deformation | draft located (84–100% in upload) | `36` | `4` | **`12`** | `112` | `124` |
| `CH45-16` | **I.B** | 12 | Algebraization, Picard variation and Brauer | draft located (84–100% in upload) | `120` | `24` | **`14`** | `107` | `121` |
| `CH45-17` | **II.B** | 24 | Pure motives and realizations | draft located (84–100% in upload) | `27` | `16` | **`63`** | `76` | `139` |
| `CH45-18` | **II.B** | 25 | Tensor categories and motivic Galois groups | draft located (84–100% in upload) | `94` | `31` | **`77`** | `268` | `345` |
| `CH45-19` | **II.B** | 26 | Hodge structures and Hodge classes on abelian  | draft located (84–100% in upload) | `8` | `6` | **`600`** | `389` | `989` |
| `CH45-20` | **II.B** | 27 | Integral Hodge classes and Jacobian projectors | draft located (84–100% in upload) | `19` | `6` | **`144`** | `51` | `195` |
| `CH45-21` | **II.B** | 28 | Fourier transforms on abelian varieties and sc | draft located (84–100% in upload) | `47` | `4` | **`6`** | `24` | `30` |
| `CH45-22` | **II.B** | 29 | Motives over a base and the six operations | draft located (84–100% in upload) | `59` | `11` | **`21`** | `16` | `37` |
| `CH45-23` | **II.B** | 30 | Tate classes, Brauer groups and arithmetic tor | draft located (84–100% in upload) | `211` | `11` | **`75`** | `75` | `150` |
| `CH45-24` | **II.B** | 31 | Further local cycle and restriction questions | draft located (84–100% in upload) | `23` | `4` | **`15`** | `5` | `20` |
| `CH45-25` | **II.B** | 32 | Weights, degeneration and monodromy | draft located (84–100% in upload) | `21` | `15` | **`52`** | `82` | `134` |
| `CH45-26` | **II.B** | 33 | Class fields, biextensions and finite-coeffici | draft located (**0% in upload!**) | `0` | `0` | **`8`** | `37` | `45` |
| `CH45-27` | **II.B** | 34 | Determinants, L-functions and functional equat | no matching draft located | `0` | `0` | **`13`** | `63` | `76` |
| `CH45-28` | **II.B** | 35 | Heights, Néron symbols and arithmetic applicat | no matching draft located | `0` | `0` | **`47`** | `20` | `67` |
| `CH45-29` | **III.A** | 15 | Manuscript pathways through the tower | draft located (84–100% in upload) | `38` | `16` | **`4`** | `32` | `36` |
| `CH45-30` | **III.A** | 16 | Group schemes, loop equations, and Galois topo | draft located (84–100% in upload) | `69` | `67` | **`48`** | `337` | `385` |
| `CH45-31` | **III.A** | 17 | Teichmüller groupoids, finite actions, and sta | draft located (84–100% in upload) | `45` | `55` | **`35`** | `599` | `634` |
| `CH45-32` | **III.A** | 18 | Anabelian reconstruction, points, and sections | draft located (84–100% in upload) | `48` | `35` | **`11`** | `291` | `302` |
| `CH45-33` | **III.A** | 19 | Fermat towers and Selmer sections | draft located (84–100% in upload) | `8` | `14` | **`4`** | `338` | `342` |
| `CH45-34` | **III.A** | 20 | Lie approximations and cyclotomic actions | draft located (72% in upload) | `20` | `12` | **`26`** | `176` | `202` |
| `CH45-35` | **III.A** | 21 | Integral modular actions and peripheral automo | draft located (84–100% in upload) | `30` | `43` | **`74`** | `389` | `463` |
| `CH45-36` | **III.A** | 22 | Algebraic geometry and moduli | no matching draft located | `0` | `0` | **`18`** | `12` | `30` |
| `CH45-37` | **III.A** | 23 | Homotopy theory and small categories | no matching draft located | `0` | `0` | **`0`** | `10` | `10` |
| `CH45-38` | **III.A** | 24 | Manifolds and topology | no matching draft located | `0` | `0` | **`0`** | `62` | `62` |
| `CH45-39` | **III.A** | 25 | Algebra and operator constructions | no matching draft located | `0` | `0` | **`1`** | `19` | `20` |
| `CH45-40` | **III.A** | 26 | Picard groups and fundamental groups | no matching draft located | `0` | `0` | **`2`** | `1` | `3` |
| `CH45-41` | **III.A** | 27 | K-theory and Iwasawa theory | no matching draft located | `0` | `0` | **`127`** | `16` | `143` |
| `CH45-42` | **III.A** | 28 | Crystalline cohomology, cycles, and periods | no matching draft located | `0` | `0` | **`0`** | `3` | `3` |
| `CH45-43` | **III.A** | 29 | Arithmetic and L-functions | section only (**0% in upload!**) | `0` | `0` | **`17`** | `13` | `30` |
| `CH45-01` | **V** | 67 | Tame function algebras and substitution struct | draft located (84–100% in upload) | `86` | `7` | **`26`** | `124` | `150` |
| `CH45-02` | **V** | 68 | Pseudoline arrangements and relative positions | draft located (84–100% in upload) | `42` | `5` | **`0`** | `21` | `21` |
| `CH45-03` | **V** | 69 | Networks, strings and topological realization | draft located (84–100% in upload) | `64` | `1` | **`0`** | `9` | `9` |
| `CH45-04` | **V** | 70 | Cuttings, ordered words and planar trees | draft located (84–100% in upload) | `36` | `6` | **`2`** | `13` | `15` |
| `CH45-05` | **V** | 71 | Surface sewing and Teichmüller coordinates | draft located (84–100% in upload) | `49` | `6` | **`1`** | `9` | `10` |
| `CH45-06` | **V** | 72 | Divided powers and cohomological comparisons | draft located (84–100% in upload) | `13` | `1` | **`1`** | `7` | `8` |
| `CH45-07` | **V** | 73 | Surgery and manifold structure invariants | draft located (84–100% in upload) | `50` | `2` | **`0`** | `21` | `21` |
| `CH45-08` | **V** | 74 | General workshops and correspondence calculus | draft located (84–100% in upload) | `57` | `3` | **`0`** | `26` | `26` |

---

## 5. Top 35 Chapter/Plan Nodes Across All `365` Nodes by Unintegrated Proved Theorems

Full `365`-row table with sample EIDs, archive cotes, OpenAlex counts, and duplication flags: `WHAT_WE_HAVE/data/TOMES_365_NODES_INTEGRATION_AND_TODO.tsv`.

| Rank | Node ID | Tome | Title | State | Present EIDs | Partial | **Unint. Proved Thms (Core+Wider)** | Unint. Claims | Dup/Bridge Alerts |
|---:|---|---|---|---|---:|---:|---:|---:|---:|
| 1 | `CH45-19` | **II.B** | Hodge structures and Hodge classes on abelian va | draft located | `8` | `6` | **`600`** (`426`+`174`) | `389` | `20` |
| 2 | `VI.B.21` | **VI.B** | Three-object chains and many-object arrow bounds | in_upload | `198` | `11` | **`239`** (`237`+`2`) | `3` | `7` |
| 3 | `II.B.15` | **II.B** | Pencil axes, monodromy and algebraic cycle trans | in_upload | `155` | `85` | **`230`** (`176`+`54`) | `18` | `31` |
| 4 | `VI.B.20` | **VI.B** | Small triangular categories and graph comparison | in_upload | `110` | `1` | **`209`** (`209`+`0`) | `2` | `14` |
| 5 | `I.A.3` | **I.A** | Local isomorphisms and fiber dimensions | in_upload | `288` | `89` | **`195`** (`166`+`29`) | `231` | `43` |
| 6 | `II.A.6` | **II.A** | Finite torsion and special inertia | in_upload | `682` | `38` | **`195`** (`191`+`4`) | `54` | `36` |
| 7 | `CH45-20` | **II.B** | Integral Hodge classes and Jacobian projectors | draft located | `19` | `6` | **`144`** (`70`+`74`) | `51` | `12` |
| 8 | `I.A.1` | **I.A** | Local algebra and complete presentations | in_upload | `61` | `14` | **`143`** (`28`+`115`) | `190` | `8` |
| 9 | `III.A.12` | **III.A** | Nilpotent arithmetic images | in_upload | `10` | `1` | **`140`** (`100`+`40`) | `8` | `4` |
| 10 | `CH45-41` | **III.A** | K-theory and Iwasawa theory | no matching draft located | `0` | `0` | **`127`** (`125`+`2`) | `16` | `14` |
| 11 | `VI.B.23` | **VI.B** | Finite categories as models of spaces | in_upload | `116` | `10` | **`126`** (`126`+`0`) | `6` | `10` |
| 12 | `I.A.14` | **I.A** | Arithmetic consequences and finite covering cate | in_upload | `74` | `14` | **`122`** (`50`+`72`) | `72` | `21` |
| 13 | `I.A.11` | **I.A** | Fundamental groups and finite coverings | in_upload | `252` | `78` | **`115`** (`111`+`4`) | `209` | `33` |
| 14 | `I.A.8` | **I.A** | Derived and divided-power constructions | in_upload | `102` | `2` | **`105`** (`105`+`0`) | `32` | `11` |
| 15 | `II.A.14` | **II.A** | Witt groups of quadratic modules, power operatio | in_upload | `90` | `8` | **`93`** (`93`+`0`) | `39` | `6` |
| 16 | `II.A.5` | **II.A** | Universal extensions, deformation and integral r | in_upload | `169` | `35` | **`92`** (`86`+`6`) | `50` | `24` |
| 17 | `CH45-18` | **II.B** | Tensor categories and motivic Galois groups | draft located | `94` | `31` | **`77`** (`54`+`23`) | `268` | `42` |
| 18 | `II.B.13` | **II.B** | Incidence Picard varieties and fixed parts of pe | in_upload | `75` | `9` | **`76`** (`59`+`17`) | `11` | `1` |
| 19 | `CH45-23` | **II.B** | Tate classes, Brauer groups and arithmetic torso | draft located | `211` | `11` | **`75`** (`64`+`11`) | `75` | `16` |
| 20 | `CH45-35` | **III.A** | Integral modular actions and peripheral automorp | draft located | `30` | `43` | **`74`** (`62`+`12`) | `389` | `13` |
| 21 | `CH45-14` | **I.B** | Hyperplane restriction and Picard representabili | draft located | `72` | `20` | **`72`** (`66`+`6`) | `125` | `28` |
| 22 | `II.A.18` | **II.A** | De Rham structures over a topos, coalgebras and  | in_upload | `114` | `20` | **`69`** (`68`+`1`) | `66` | `8` |
| 23 | `CH45-17` | **II.B** | Pure motives and realizations | draft located | `27` | `16` | **`63`** (`50`+`13`) | `76` | `2` |
| 24 | `II.B.16` | **II.B** | Ample variation and the standard conjectures | in_upload | `117` | `20` | **`57`** (`40`+`17`) | `20` | `15` |
| 25 | `II.A.17` | **II.A** | Divided-power coefficients, the derived shadow t | in_upload | `93` | `14` | **`56`** (`56`+`0`) | `44` | `5` |
| 26 | `V.4` | **V** | Six comparison-image dimensions and five failure | in_upload | `231` | `4` | **`56`** (`32`+`24`) | `36` | `25` |
| 27 | `CH45-25` | **II.B** | Weights, degeneration and monodromy | draft located | `21` | `15` | **`52`** (`45`+`7`) | `82` | `11` |
| 28 | `VI.A.19` | **VI.A** | Linearization | in_upload | `96` | `5` | **`50`** (`50`+`0`) | `32` | `7` |
| 29 | `II.B.17` | **II.B** | Height pairings over a pencil field | in_upload | `32` | `13` | **`49`** (`36`+`13`) | `15` | `8` |
| 30 | `CH45-30` | **III.A** | Group schemes, loop equations, and Galois topoi | draft located | `69` | `67` | **`48`** (`43`+`5`) | `337` | `35` |
| 31 | `CH45-28` | **II.B** | Heights, Néron symbols and arithmetic applicatio | no matching draft located | `0` | `0` | **`47`** (`45`+`2`) | `20` | `0` |
| 32 | `I.A.6` | **I.A** | Representable functors and moduli | in_upload | `73` | `9` | **`43`** (`42`+`1`) | `123` | `8` |
| 33 | `I.A.7` | **I.A** | Infinitesimal lifting and divided powers | in_upload | `125` | `11` | **`41`** (`40`+`1`) | `52` | `5` |
| 34 | `VI.A.8` | **VI.A** | Topological spaces and topoi | in_upload | `27` | `5` | **`40`** (`40`+`0`) | `28` | `5` |
| 35 | `I.A.5` | **I.A** | Descent and limits | in_upload | `125` | `12` | **`37`** (`36`+`1`) | `138` | `14` |

---

## 6. Top 35 Research Runs & Dossiers by Unintegrated Proved Theorems (Plus Highly Integrated Runs)

Full `309`-blob table: `WHAT_WE_HAVE/data/TOMES_BLOBS_AND_RUNS_COVERAGE.tsv`.

| Source Blob / Run | Total EIDs | Already Present (`Ticked`+`Upload`+`Draft`) | Partial | **Unint. Proved Thms** | Unint. Claims | Non-Result / Sibling | **% Present/Partial** | Primary Destination Nodes for Remaining Items |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `FINMON_CP2` | `884` | `405` | `2` | **`454`** | `3` | `20` | `47.0%` | VI.B.21(194), VI.B.20(192), VI.B.17(15), VI.B.18(15), VI.B.16(14), VI.B.15(10) |
| `HODGE_DIVISION_A` | `535` | `0` | `0` | **`360`** | `175` | `0` | `0.0%` | CH45-19(418), II.B.15(68), CH45-20(20), CH45-25(11), II.B.10(8), II.B.14(5) |
| `VOL_III_A_MOTIVES` | `811` | `402` | `56` | **`308`** | `0` | `45` | `56.1%` | II.B.15(46), I.A.14(37), V.4(25), CH45-18(22), CH45-17(20), II.B.13(19) |
| `VOL_III_A_MOTIVES_papers` | `808` | `446` | `59` | **`302`** | `0` | `1` | `58.9%` | CH45-18(47), II.B.15(31), V.4(29), CH45-17(22), CH45-25(20), CH45-23(19) |
| `VOL_I_A_TOWER_papers` | `634` | `317` | `58` | **`243`** | `16` | `0` | `54.6%` | CH45-35(73), III.A.12(48), CH45-30(47), CH45-31(21), CH45-34(18), CH45-09(16) |
| `RESEARCH_SA12` | `469` | `212` | `28` | **`210`** | `17` | `2` | `48.4%` | I.A.3(86), I.A.11(70), I.A.5(25), CH45-13(11), I.A.6(8), CH45-14(5) |
| `HOPF_MINORS` | `781` | `12` | `20` | **`172`** | `0` | `577` | `10.8%` | VI.B.23(104), VI.B.16(44), VI.B.15(21), VI.B.13(2), VI.A.21(1) |
| `HODGE_EFFECTIVE` | `179` | `5` | `3` | **`171`** | `0` | `0` | `3.6%` | CH45-19(127), CH45-20(16), II.B.15(9), II.B.3(5), II.B.14(5), CH45-28(3) |
| `SER_HODGE_ABELIAN_papers` | `178` | `8` | `5` | **`165`** | `0` | `0` | `5.9%` | CH45-19(106), CH45-20(49), II.B.3(3), CH45-27(2), II.B.13(2), II.B.1(1) |
| `KTOWER` | `183` | `23` | `0` | **`144`** | `9` | `7` | `13.1%` | CH45-41(79), CH45-23(28), III.A.12(22), CH45-43(15), CH45-32(4), II.A.9(2) |
| `SER_HODGE_ABELIAN` | `153` | `5` | `6` | **`142`** | `0` | `0` | `5.2%` | CH45-19(89), CH45-20(44), II.B.3(3), II.B.1(2), II.B.13(2), II.B.16(1) |
| `RESEARCH_SA15` | `847` | `616` | `45` | **`139`** | `11` | `36` | `78.7%` | II.A.6(102), II.A.10(16), II.A.9(14), II.A.5(6), II.A.8(5), II.A.7(2) |
| `RESEARCH_SA17` | `257` | `121` | `3` | **`127`** | `6` | `0` | `47.7%` | II.A.14(87), II.A.5(22), I.A.6(4), I.A.5(3), I.A.14(3), CH45-28(3) |
| `FINMON` | `691` | `492` | `22` | **`126`** | `15` | `36` | `76.8%` | VI.B.21(47), VI.B.23(27), VI.B.20(19), VI.B.13(17), VI.B.17(8), VI.B.19(6) |
| `VOL_III_C_PICARD_papers` | `302` | `177` | `4` | **`121`** | `0` | `0` | `59.3%` | CH45-14(33), I.A.11(28), I.A.3(18), CH45-10(12), CH45-16(9), I.A.6(8) |
| `SPLIT_ZERO_CORPUS` | `609` | `0` | `5` | **`106`** | `0` | `498` | `2.3%` | I.A.1(105), I.A.2(1) |
| `POLISH_TOPOLOGY_PERIODS` | `449` | `342` | `12` | **`95`** | `0` | `0` | `77.5%` | I.A.13(36), CH45-01(27), V.3(5), V.4(4), V.10(4), CH45-18(3) |
| `C44_POS` | `187` | `59` | `23` | **`93`** | `9` | `3` | `38.3%` | II.B.15(53), II.B.16(11), CH45-23(7), II.B.14(5), CH45-20(4), II.B.13(3) |
| `COUNTING_VARIETIES` | `123` | `6` | `5` | **`90`** | `11` | `11` | `7.6%` | I.A.14(78), I.A.3(17), I.B.1(2), II.B.1(1), II.A.8(1), I.A.1(1) |
| `HODGE_FINISH` | `90` | `3` | `3` | **`84`** | `0` | `0` | `5.0%` | CH45-19(61), CH45-20(12), II.B.3(4), II.B.15(3), II.B.10(2), II.B.14(2) |
| `K17` | `123` | `33` | `0` | **`82`** | `7` | `1` | `27.0%` | CH45-41(54), III.A.12(19), CH45-23(10), CH45-43(3), I.A.3(1), CH45-12(1) |
| `POLISH_CRISTAUX` | `609` | `516` | `15` | **`78`** | `0` | `0` | `86.0%` | II.A.6(44), II.A.8(9), II.A.3(7), II.A.5(6), II.A.9(6), II.A.4(2) |
| `VOL_III_C_PICARD` | `175` | `71` | `16` | **`76`** | `8` | `4` | `46.2%` | CH45-14(35), CH45-13(20), I.A.3(13), CH45-15(5), I.A.11(3), CH45-10(3) |
| `GT_AFTER_H17` | `305` | `213` | `17` | **`75`** | `0` | `0` | `72.6%` | III.A.4(27), III.A.2(17), III.A.1(11), III.A.6(5), III.A.14(4), III.A.11(3) |
| `HODGE_MEETS_OUR_AG` | `122` | `42` | `12` | **`68`** | `0` | `0` | `39.3%` | II.B.13(20), II.B.15(12), CH45-19(11), II.B.17(8), II.B.16(3), II.B.14(3) |
| `HODGE_BOUNDED_CYCLES` | `69` | `2` | `2` | **`65`** | `0` | `0` | `4.3%` | CH45-19(49), CH45-20(11), II.B.14(2), II.B.10(1), II.B.3(1), II.B.15(1) |
| `POLISH_ALGEBRAIC_GEOMETRY` | `253` | `89` | `24` | **`64`** | `72` | `4` | `40.6%` | CH45-14(53), I.A.3(48), I.A.6(10), I.A.11(4), I.A.4(3), CH45-10(3) |
| `JAC1964` | `101` | `15` | `1` | **`64`** | `21` | `0` | `15.3%` | CH45-28(28), II.B.17(19), II.B.13(13), II.B.16(6), CH45-27(4), II.B.3(3) |
| `RESEARCH_SA08_C3_D031` | `112` | `16` | `6` | **`60`** | `29` | `1` | `17.1%` | II.A.17(58), II.A.18(28), II.A.16(2), II.A.1(1) |
| `OBJ_H0A2-1` | `156` | `48` | `8` | **`56`** | `14` | `30` | `41.3%` | I.A.3(40), I.A.4(15), CH45-14(5), I.A.14(4), CH45-13(2), I.A.2(1) |
| `VOL_III_D_SCHEMES` | `389` | `260` | `13` | **`55`** | `0` | `61` | `81.2%` | I.A.1(15), I.A.7(15), I.A.6(9), I.A.9(7), I.A.5(2), I.A.8(2) |
| `IHARA_AFTER_STEP17` | `71` | `15` | `1` | **`55`** | `0` | `0` | `21.8%` | III.A.12(44), CH45-34(6), III.A.3(1), III.A.11(1), III.A.6(1), CH45-41(1) |
| `CRISTAUX_FINISH` | `285` | `228` | `4` | **`51`** | `0` | `2` | `81.3%` | II.A.6(49), II.A.9(1), II.A.10(1) |
| `ARCHIVE_SA_REMAINDERS` | `128` | `78` | `0` | **`50`** | `0` | `0` | `60.9%` | CH45-18(10), CH45-17(9), V.4(6), II.B.22(4), I.A.11(4), CH45-23(3) |
| `VOL_III_B_CRYSTALS` | `277` | `211` | `22` | **`44`** | `0` | `0` | `80.1%` | II.A.5(15), II.A.17(11), II.A.18(8), II.A.1(3), II.A.3(2), II.A.6(1) |

### Major Research Runs & Dossiers Verified `>= 75%` Already Integrated in the 30 Dec Builds
- **`SER_SELMER_OGG`**: **`100.0%`** integrated (`355` already in `.tex`, `0` partial, only `0` proved theorems + `0` claims left).
- **`VOL_I_B_SECTIONS_papers`**: **`100.0%`** integrated (`345` already in `.tex`, `0` partial, only `0` proved theorems + `0` claims left).
- **`VOL_IV_B_COMBINATORIAL`**: **`100.0%`** integrated (`184` already in `.tex`, `0` partial, only `0` proved theorems + `0` claims left).
- **`VOL_III_D_SCHEMES_papers`**: **`100.0%`** integrated (`163` already in `.tex`, `0` partial, only `0` proved theorems + `0` claims left).
- **`DESCENTES_LATTICES`**: **`100.0%`** integrated (`145` already in `.tex`, `0` partial, only `0` proved theorems + `0` claims left).
- **`TOTAL_ASPHERICITY`**: **`100.0%`** integrated (`98` already in `.tex`, `0` partial, only `0` proved theorems + `0` claims left).
- **`INDLOCAL`**: **`100.0%`** integrated (`94` already in `.tex`, `0` partial, only `0` proved theorems + `0` claims left).
- **`VOL_IV_B_COMBINATORIAL_papers`**: **`99.8%`** integrated (`231` already in `.tex`, `1` partial, only `0` proved theorems + `0` claims left).
- **`RESEARCH_SA21`**: **`99.4%`** integrated (`82` already in `.tex`, `1` partial, only `0` proved theorems + `0` claims left).
- **`FREX`**: **`99.3%`** integrated (`140` already in `.tex`, `0` partial, only `1` proved theorems + `0` claims left).
- **`VOL_I_B_SECTIONS`**: **`99.0%`** integrated (`345` already in `.tex`, `5` partial, only `0` proved theorems + `1` claims left).
- **`TOTEX2`**: **`98.9%`** integrated (`87` already in `.tex`, `0` partial, only `0` proved theorems + `1` claims left).
- **`POLES`**: **`98.3%`** integrated (`88` already in `.tex`, `1` partial, only `0` proved theorems + `1` claims left).
- **`VOL_III_B_CRYSTALS_papers`**: **`97.7%`** integrated (`893` already in `.tex`, `2` partial, only `20` proved theorems + `0` claims left).
- **`LONGUE_MARCHE_ANABELIAN`**: **`96.0%`** integrated (`203` already in `.tex`, `1` partial, only `8` proved theorems + `0` claims left).
- **`REVLOC`**: **`96.0%`** integrated (`144` already in `.tex`, `2` partial, only `0` proved theorems + `5` claims left).
- **`FERMAT_SECTIONS`**: **`95.8%`** integrated (`243` already in `.tex`, `10` partial, only `6` proved theorems + `0` claims left).
- **`S2COUNT`**: **`95.0%`** integrated (`96` already in `.tex`, `0` partial, only `0` proved theorems + `5` claims left).
- **`BISITE`**: **`94.0%`** integrated (`100` already in `.tex`, `3` partial, only `0` proved theorems + `5` claims left).
- **`DER_LOCALIZERS`**: **`93.6%`** integrated (`88` already in `.tex`, `0` partial, only `0` proved theorems + `6` claims left).

---

## 7. Cross-Tome Misassignments (`5,028` Relocated Items) & Duplication / Bridge / Conflict Flags (`1,849` Clusters)

### A. Major Cross-Tome Relocations (`MISASSIGNED_IN_OTHER_TOME` + `MISASSIGNED_UNINTEGRATED_OTHER_TOME`)
- **`1,971` non-child EIDs** listed under one Tome's comparison queue were verified **already integrated inside a different Tome's `.tex`** (led by `III.A -> III.B`: `637` items; `VI.A -> VI.B`: `281`; `II.B -> V`: `139`; `III.A -> V`: `126`; `I.B -> I.A`: `86`; `I.A -> I.B`: `65`; `I.B -> II.B`: `65`; `III.A -> VI.B`: `59`; `V -> IV`: `34`).
- **`3,057` non-child EIDs** (`1,717` Core + `1,340` Wider) are unintegrated AND filed under the wrong Tome, and have now been routed to their exact canonical `target_node_id` in the right Tome (led by `VI.A -> VI.B`: `554`; `III.A -> III.B`: `536`; `I.B -> I.A`: `175`; `I.A -> I.B`: `138`; `VI.A -> I.A`: `134`; `I.B -> II.B`: `120`; `II.B -> I.A`: `111`; `I.A -> II.B`: `103`; `III.A -> V`: `99`; `II.B -> V`: `88`).

### B. Cross-Node Duplications, Bridges, and Mathematical Hypothesis Conflicts (`1,849` Flagged Clusters)
All `1,849` flagged non-child records (`DUP`: `916`, `BRIDGE`: `885`, `CONFLICT`: `43`) are cataloged with exact `.tex` locators in `WHAT_WE_HAVE/data/TOMES_SORTED_DUPLICATIONS_BRIDGES_CONFLICTS.tsv`. Sample `CONFLICT` alerts caught during sorting:
- `E:AG_CORRECTIONS:SA02-K84-03` -> `IV.9` (`CONFLICT:P010 proves right multiplier is u-bar^2 (left is u^2)`): SA02-K84-03 explicitly discussed in P010 (rnc:sf-covariance); right multiplier is u-bar^2.
- `E:ANABELIAN_149_PUSH:A.30` -> `III.B.5` (`CONFLICT:archive unresolved; proved in thm-charp-finite`): Exact statement of A1 over finite fields is proved in thm-charp-finite (P011) in III.B.5.
- `E:ANABELIAN_SUCCESSOR:AC.44` -> `III.B.7` (`CONFLICT:count 274515649064 vs 274787348304 in P005`): Odd conductors {191,229} over F_{2^38} not in P005; bad-param bound weaker than P005 count
- `E:ARCHIVE_SA_REMAINDERS:prop:uniform-picard-kernel` -> `II.B.21` (`CONFLICT:draft writes J^1 for integral Pic_alg`): Matches prop:ch04-uniform-ordinary-picard-p-kernel; draft writes J^1 instead of Pic(X)_{alg}
- `E:CHARP_V2:thm-charp-second` -> `III.B.5` (`CONFLICT:C01166 adds hypothesis l notin Sigma`): Exact match to thm-charp-second in P024 except C01166 explicitly restricts l notin Sigma
- `E:CRISTAUX_FINISH:coprime-shear-orbit` -> `II.A.9` (`CONFLICT:P063 adds nonempty`): Matches thm-p3a-theta-coprime in P063, which adds 'nonempty' to exclude V=0.
- `E:CRISTAUX_FINISH:empty-shear-family` -> `II.A.9` (`CONFLICT:C01289`): Empty-family counterexample (V=0, W=0); P063 fixes by adding 'nonempty' but omits remark.
- `E:DER_LOCALIZERS:A4.interval` -> `VI.B.22` (`CONFLICT:UPLOAD resolves strictness via thm:rv-middle`): Old 'Open' row superseded: P031 (VI.B.22) cites thm:rv-middle for strict inclusion
- `E:DOSSIER_CRISTAUX_DESCENTES:D12-1304` -> `II.A.14` (`CONFLICT:scan8 read as Laborde in II.A.14 vs Lazard dixit in IM21`): Affine projective hyperbolic doubling (q ⊕ -q ≅ α(L)) proved in P069; scan 8 attribution differs.
- `E:DOSSIER_EGA_SGA:C-SA23-groupes-029` -> `VI.A.7` (`CONFLICT:corr:vi1-fully-faithful-not-embedding`): 161-2:18-19 treated in VI.A.7 (E06 L1616-1617, prop:vi1-classifying-topos(c), corr:vi1-fully-faithful-not-embedding).
- `E:DOSSIER_MOTIFS:SA05-C1081` -> `II.B.6` (`CONFLICT:P044 limits cote16 dictionary to A and C only`): P044 verifies cote 16 A->A and C->B only, cautioning against full 4-letter dictionary claimed here.
- `E:DOSSIER_PICARD_ABELIAN:SA18-46024` -> `CH45-10` (`CONFLICT:item has H^1, P016 corrects degree to H^0`): Exact cote 46 scan 20 Kummer Pic(X)[p] result; P016 corrects H^1 typo to H^0.

---

---

## 8. Layer 1A — Reconciliation Against Separate Hexagon Papers (`352` Deposits), Unposted Drafts (`112`), and Run Scaffolding

Comparing `Integration-Results.tsv` solely against the 10 Tomes' `.tex` trees overcounts "missing" theorems whenever a result was deliberately spun out into a standalone Hexagon paper (to prevent Tome bloat) or was an intermediate case-splitting working file behind a published paper. Cross-checking all `4,806` unique unintegrated proved clusters against all **`352` of our Hexagon `2611.*`/`2612.*` works** and **`112` distinct unposted local `hexagon_posts` paper drafts** (`Claude Opus 5.5 at effort max` strict formula/shingle match + `Gemini Helium at medium effort` semantic rewording verification + `statement_at` path scaffolding audit) yields the true proved backlog:

| Tome | Unintegrated Proved Clusters (vs Tome `.tex` Only) | In Hexagon Paper **Cited in Target Tome** | In Hexagon Paper **Missing Target-Tome Pull-Through** (`Other`+`Uncited`) | In **Unposted Local Paper Draft** (`DRAFT:*`) | Run-Internal **Working Scaffolding** | **Net Truly Absent Proved Clusters** |
|---|---:|---:|---:|---:|---:|---:|
| **I.A** | `885` | `105` | `11` (`9`+`2`) | `74` | `0` | **`695`** |
| **I.B** | `187` | `37` | `12` (`4`+`8`) | `50` | `0` | **`88`** |
| **II.A** | `636` | `3` | `5` (`1`+`4`) | `28` | `0` | **`600`** |
| **II.B** | `1456` | `134` | `29` (`2`+`27`) | `42` | `0` | **`1251`** |
| **III.A** | `537` | `49` | `16` (`0`+`16`) | `45` | `0` | **`427`** |
| **III.B** | `17` | `0` | `0` (`0`+`0`) | `1` | `0` | **`16`** |
| **IV** | `11` | `0` | `0` (`0`+`0`) | `0` | `0` | **`11`** |
| **V** | `83` | `24` | `0` (`0`+`0`) | `0` | `0` | **`59`** |
| **VI.A** | `219` | `17` | `2` (`0`+`2`) | `1` | `0` | **`199`** |
| **VI.B** | `775` | `6` | `0` (`0`+`0`) | `4` | `419` | **`346`** |
| **ALL 10** | **`4806`** | **`375`** | **`75`** (`16`+`59`) | **`245`** | **`419`** | **`3692`** |

### Key Findings From the Separate-Paper & Pull-Through Audit
1. **`158 / 352` (`44.9%`) of our Hexagon deposits** are currently cited by ID or bibliography title in at least one Tome.
2. **`375` "unintegrated" proved clusters** already stand in standalone Hexagon papers **that are cited in their target Tome** (genuinely spun out and pulled through — no Tome gap).
3. **`419` "unintegrated" proved clusters in Tome `VI.B`** (`FINMON_CP2` intermediate case-enumeration files outside `papers/` and `sections/`) are run-internal working scaffolding behind `2611.01426`, cutting `VI.B`'s true unintegrated proved theorem backlog more than in half (from `775` to **`346`**!).
4. **`75` proved clusters** (and **`36` posted Hexagon papers** total across spin-outs and implication-bearing sibling works) sit on Hexagon **without being cited or pulled through in their target Tome** — meaning the mathematics is already written and published on Hexagon, and the Tome chapter only needs to **cite and pull through** the theorem/consequence!
5. **`245` proved clusters** sit in **`65` unposted local `hexagon_posts` paper drafts** (`E_IIIA_07_LOCAL`, `E_IIIB_05_POINCARE`, `E_IB_07_PUNCTURES`, `E_IB_03_NILPOTENT`, `E_SO_MURMURATIONS`, `E_ALPB_DESCENT`, `E_II_COTE136`, etc.) that are already written as standalone LaTeX papers on disk and need either Hexagon submission + Tome citation or direct chapter absorption.

### Top Posted Hexagon Papers Needing Tome Pull-Through (Spun Out or Implication-Bearing, Currently Uncited in Target Tome)
Full `464`-paper register: `data/TOMES_HEXAGON_PAPERS_AND_DRAFTS_PULLTHROUGH.tsv`.

| Hexagon ID | Target Tome & Node | Matched Items | Title | Implication Tier | What the Tome Gains by Pulling It Through |
|---|---|---:|---|---|---|
| `2612.01940` | **I.B** (`CH45-12`) | `78` | Symmetric-group lattices detect regularity for local algebras of rank at most  | `DIRECT_TOME_THEOREM_OR_SPINOUT` | Answers Grothendieck's induction-ring regularity question for local mixed-characteristic algebras of rank at most f |
| `2611.01439` | **II.B** (`II.B.7`) | `41` | Thakur's descent bound and the minimum field of a geometric isogeny class | `STRENGTHENS_EXTENDS_OR_COUNTEREXAMPLE_FOR_TOME` | Determines the minimum field of definition of a CM abelian variety up to geometric isogeny and disproves Thakur's b |
| `2612.01515` | **I.B** (`CH45-09`) | `30` | Every Borel pair through Kostant's tori in apposition is opposite exactly in t | `DIRECT_TOME_THEOREM_OR_SPINOUT` | Answers Grothendieck's variable-Borel apposition question: every Borel pair is opposite exactly in types A_{p-1} (p |
| `2612.01497` | **III.A** (`CH45-34`) | `21` | Arithmetic classes exhaust the normalizer quotients of spherical point pushing | `DIRECT_TOME_THEOREM_OR_SPINOUT` | Proves grt exhausts the spherical point-pushing normalizer through degree 6 and the elliptic geometric Lie normaliz |
| `2611.01016` | **I.B** (`CH45-09`) | `20` | Every Borel pair through Kostant's tori in apposition is opposite exactly in t | `DIRECT_TOME_THEOREM_OR_SPINOUT` | Answers Grothendieck's variable-Borel apposition question completely, classifying when all Borel pairs through Kost |
| `2612.00003` | **II.B** (`II.B.13`) | `16` | Murre's integral incidence condition admits no autoduality for a generic genus | `DIRECT_TOME_THEOREM_OR_SPINOUT` | Disproves integral autoduality for Murre's incidence correspondence on the generic genus-3 hyperelliptic Jacobian i |
| `2612.00162` | **I.A** (`I.A.6`) | `6` | Stable bundles on simply connected Kähler surfaces have a quadratic discrimina | `FOUNDATIONAL_CROSS_FIELD_BRIDGE_WORTH_CITING` | Proves a quadratic Bogomolov–Gieseker discriminant gap for stable sheaves on simply connected Kähler surfaces, cont |
| `2612.01159` | **VI.A** (`VI.A.6`) | `4` | Arrowwise base change does not imply levelwise base change on Illusie's second | `DIRECT_TOME_THEOREM_OR_SPINOUT` | Refutes Illusie's Prop. VI.6.3.2 on arrowwise-to-levelwise derived base change for the second total topos via a cou |
| `2612.02991` | **II.B** (`II.B.13`) | `2` | Grothendieck's signed incidence divisor polarizes, in every characteristic, th | `DIRECT_TOME_THEOREM_OR_SPINOUT` | Proves Grothendieck's signed incidence divisor polarizes the variable part of generic hyperplane sections in all ch |
| `2612.01949` | **II.B** (`II.B.18`) | `1` | Quartics with one completed cusp realize every divisor class rank from zero to | `STRENGTHENS_EXTENDS_OR_COUNTEREXAMPLE_FOR_TOME` | Realizes every local divisor class rank 0..9 for one completed quartic cusp, refining formal-to-ordinary local Pica |
| `2612.01791` | **I.A** (`I.A.1`) | `1` | Resolution of singularities: the complete proof. Paper 1: Valued fields, subst | `REMOVES_HYPOTHESIS_OR_ANSWERS_OPEN_TOME_PASSAGE` | Provides the maximal valued ambient field, substitution rings, and ground frames underlying positive-characteristic |
| `2612.01324` | **VI.B** (`VI.B.67`) | `1` | Jackowski–Kahn detection distinguishes every nontrivial joint kernel of a fini | `DIRECT_TOME_THEOREM_OR_SPINOUT` | Characterizes when replacing link groups by joint images preserves the homotopy type of Grothendieck's Artin-gluing |
| `2612.00988` | **I.A** (`I.A.8`) | `1` | Bounded derived categories of DG modules need not embed fully faithfully: a ne | `REMOVES_HYPOTHESIS_OR_ANSWERS_OPEN_TOME_PASSAGE` | Refutes Illusie's full-faithfulness question for bounded derived categories of DG modules when positive degrees occ |
| `2612.00470` | **II.A** (`II.A.8`) | `1` | Every finite Artin–Mazur height occurs on an explicit Calabi–Yau hypersurface  | `DIRECT_TOME_THEOREM_OR_SPINOUT` | Realizes every finite Artin–Mazur formal-group height on explicit Calabi–Yau hypersurfaces over each prime field, e |
| `2612.11264` | **II.B** (`CH45-25`) | `0` | Oscillatory integrals do not decay faster than \(\tau^{-n/2}\) at critical poi | `FOUNDATIONAL_CROSS_FIELD_BRIDGE_WORTH_CITING` | Applies the mixed Hodge structure on vanishing cohomology of isolated singularities to prove sharp tau^(-n/2) lower |
| `2612.05055` | **III.B** (`III.B.3`) | `0` | Finite prime sums enclose the leading coefficient of an elliptic L-function un | `FOUNDATIONAL_CROSS_FIELD_BRIDGE_WORTH_CITING` | Supplies an RH-conditional finite-prime-sum certificate for elliptic analytic rank and central leading-coefficient  |
| `2612.04460` | **I.B** (`CH45-15`) | `0` | Reduction detects containment up to a multiple in an abelian subvariety of a s | `STRENGTHENS_EXTENDS_OR_COUNTEREXAMPLE_FOR_TOME` | Proves reduction at closed fibres detects up-to-multiple containment of a section in an abelian subvariety of a sem |
| `2612.02053` | **III.A** (`CH45-41`) | `0` | A rank-two elliptic curve with no new points and a relative p-primary BSD form | `FOUNDATIONAL_CROSS_FIELD_BRIDGE_WORTH_CITING` | Supplies a verified rank-two elliptic curve example of a relative p-primary BSD formula across 167 cyclotomic tower |
| `2612.01514` | **I.B** (`CH45-09`) | `0` | The inner classes of Grothendieck's quadruples for split groups form a union o | `DIRECT_TOME_THEOREM_OR_SPINOUT` | Identifies the integral scheme of inner classes of Grothendieck's Borel quadruples on Kostant tori as a union of cy |
| `2612.01513` | **I.B** (`CH45-09`) | `0` | Coprime factorizations classify symplectic torus pairs in projective appositio | `DIRECT_TOME_THEOREM_OR_SPINOUT` | Classifies symplectic torus pairs in projective apposition by coprime factorizations and resolves Grothendieck's 19 |
| `2612.01512` | **I.B** (`CH45-09`) | `0` | Grothendieck's split normalizer for Kostant's tori in apposition has a power o | `DIRECT_TOME_THEOREM_OR_SPINOUT` | Classifies conjugacy classes of multiplier sections and splitting obstructions for Grothendieck's normalizer of Kos |
| `2612.01511` | **III.A** (`CH45-34`) | `0` | The integral Galois pieces of Grothendieck's signed modular filtration have th | `DIRECT_TOME_THEOREM_OR_SPINOUT` | Identifies the arithmetic graded pieces of Grothendieck's signed modular filtration as free profinite modules of De |
| `2612.01508` | **III.A** (`CH45-35`) | `0` | Three strict translations form an integral basis at Grothendieck's second Ferm | `DIRECT_TOME_THEOREM_OR_SPINOUT` | Shows cusp and elliptic-point translations form an integral basis of the rank-three inner kernel at Grothendieck's  |
| `2612.01507` | **III.A** (`III.A.9`) | `0` | Modular and octahedral lifts on Grothendieck's first Fermat boundary module ha | `DIRECT_TOME_THEOREM_OR_SPINOUT` | Computes sharp maximal central dimensions (9 modular, 7 octahedral) and splitting obstructions on Grothendieck's fi |
| `2612.01326` | **II.B** (`II.B.19`) | `0` | A holomorphic form of degree at least two forces a continuum-dimensional forma | `STRENGTHENS_EXTENDS_OR_COUNTEREXAMPLE_FOR_TOME` | Shows any nonzero holomorphic q-form (q>=2) forces a continuum-dimensional formal K_0 algebraization cokernel over  |

### Top Unposted Local Research Paper Drafts on Disk (`hexagon_posts`) Bearing Directly on the Tomes
| Draft Key | Target Tome & Node | Matched Items | Title | Mathematical Role in Target Tome |
|---|---|---:|---|---|
| `DRAFT:E_IIIC_03_GENUS` | **I.B** (`CH45-14`) | `213` | Genus bounds for Kweon's Picard restriction question | Establishes strict genus and adjoint-system obstructions to nontrivial order-p Picard restriction kernels on hyperp |
| `DRAFT:E_HODGE_BOUND` | **II.B** (`CH45-19`) | `120` | The Hodge conjecture for abelian varieties as a uniform bound over finite fiel | Reformulates the Hodge conjecture for abelian varieties as a uniform degree bound at good reductions of CM points,  |
| `DRAFT:E_IIIA_07_LOCAL` | **II.B** (`II.B.18`) | `90` | Grothendieck's local Lefschetz conjectures\newline for algebraic cycles | Proves rational 1-cycle vanishing, char-p restriction kernels, and smooth-cone top-cycle vanishing for Grothendieck |
| `DRAFT:E_IB_05_LEGENDRE` | **III.B** (`III.B.8`) | `67` | Recognizing Selmer sections of the thrice-punctured line, after Stix | Proves density-one integrality and finite elliptic-realization tests recognizing Selmer sections of P^1\{0,1,infty} |
| `DRAFT:E_ALPB_APPOSITION` | **I.B** (`CH45-09`) | `53` | Grothendieck's questions on Kostant's tori in apposition | Answers Grothendieck's questions to Kostant on tori in apposition, proving the fiber-product normalizer formula and |
| `DRAFT:E_IIIB_05_POINCARE` | **I.B** (`CH45-11`) | `44` | Denominators and exact radii of Poincare splittings on Honda formal groups, af | Determines exact denominators and convergence radii of Poincaré biextension splittings on Honda formal groups via d |
| `DRAFT:E_IB_07_PUNCTURES` | **III.B** (`III.B.12`) | `37` | Finite puncture tests for Grothendieck's section problem, after Schinzel and S | Determines common radical-fibre abelian fields and finite puncture-adjunction tests with local constancy at odd pla |
| `DRAFT:E_IB_03_NILPOTENT` | **III.B** (`III.B.10`) | `26` | Unbounded integral obstructions in Grothendieck's tripod section problem After | Constructs nilpotent tripod sections with unbounded Bernoulli-order integral obstructions via McCallum–Sharifi, dir |
| `DRAFT:E_SO_MURMURATIONS` | **III.B** (`III.B.17`) | `25` | Frobenius trace murmurations on prime lines in the quartic and cubic twist fam | Computes Gaussian and Eisenstein prime-line murmuration profiles for quartic and cubic CM twist families with power |
| `DRAFT:E_ALPB_DESCENT` | **II.B** (`CH45-17`) | `25` | Descent multiplicities for Honda--Tate isogeny classes and abelian motives | Determines the full descent multiplicity monoid of geometric simple Honda–Tate abelian motives over finite fields v |
| `DRAFT:E_IB_08_CUBIC` | **III.B** (`III.B.30`) | `23` | Class-three sections of the punctured Fermat cubic without class-four lifts, a | Constructs a rank-24 family of class-3 sections of the punctured Fermat cubic obstructed at class 4 modulo 3, sharp |
| `DRAFT:E_IIIA_08_CHOW` | **II.B** (`II.B.3`) | `21` | Finite tests for Grothendieck's\protect point-and-diagonal Chow relations | Reduces lifting all rational point-and-diagonal cohomology relations to Chow groups to a computable finite power bo |
| `DRAFT:E_II_COTE136` | **II.A** (`II.A.18`) | `20` | Grothendieck's conjectures on divided-power de Rham theories | Separates strict from simplicial-homotopy equalization of divided-power de Rham theories and identifies integral de |
| `DRAFT:E_IIID_19_EQUIVARIANT` | **I.A** (`I.A.10`) | `20` | The derived Hom comparison in Illusie's equivariant diagram cohomology [0.6em] | Proves both simplicial-topos nerves preserve derived Hom without flatness or two-sided base change, strengthening e |
| `DRAFT:E_IB_06_ORDINARY` | **III.B** (`III.B.9`) | `16` | Ordinary local points and finite quotient tests for Grothendieck's section con | Constructs ordinary completed unit pairs surviving arbitrary finite quotients of P^1\{0,1,infty} with zero-density  |
| `DRAFT:A6_PI1` | **I.A** (`I.A.11`) | `16` | Finite generation of the etale fundamental group of open varieties in characte | Settles Grothendieck's Montpellier original-boundary finite-generation question for projective compactifications an |
| `DRAFT:E_II_SMALLMONOIDS` | **VI.B** (`VI.B.13`) | `15` | Finite monoids of least order modelling $S^2\vee S^4$ and small spheres, and l | Determines minimal monoid orders for S^2 vee S^4 and small spheres and proves linear order bounds 2k+1 and 4n+5 for |
| `DRAFT:E_IB_01_FERMAT_v4b` | **III.B** (`III.B.27`) | `15` | E_IB_01_FERMAT_v4b_20261217 | Proves global cuspidality of all Selmer sections on punctured Fermat curves over Q via Steklov's method and Stoll's |
| `DRAFT:E_IIID_22_COFINITE` | **I.A** (`I.A.4`) | `14` | Failure of quotient stability for Hom-cofinite modules, after Grothendieck [0. | Completes Grothendieck's SGA 4 counterexample to quotient stability of Hom-cofinite modules without Noetherian hypo |
| `DRAFT:E_IB_09_FINFERMAT` | **III.B** (`III.B.5`) | `14` | Fermat boundary sections over finite fields: separation and class-three collap | Separates coordinate-line sections on Fermat curves over finite fields via Pál's theorem while proving class-3 coll |

---

## 9. Layer 1B — Transcription `Notes.tsv` (`5,411` Files) & `SweepUnits.tsv` (`21,952` Units) Audit

During the Montpellier manuscript transcription, large quantities of notes were recorded and subsequently organized by Claude's horizontal and vertical sweeps:
1. **`Series/Notes.tsv` (`5,411` files, `0` orphan files unaccounted for):**
   - `629` note files are tracked directly in `Navigator/Integration-Notes.tsv` (`3,738` draft-integration rows),
   - `130` note files link directly to indexed dossier records in `ENTRIES.tsv`, and
   - `4,652` note files were absorbed into `Series/SweepUnits.tsv` (`21,952` sweep units).
2. **`Series/SweepUnits.tsv` (`21,952` units):**
   - `320` units already carry explicit `Master`/book IDs in `Integration-Results.tsv`,
   - `6,218` units are diplomatic/OCR reading doubts,
   - `13,708` units are expository/context sweep summaries, and
   - **`1,706` unlinked theorem/proof/conjecture-bearing sweep units** (grouped into **`597` file-topic groups**) lacked an `ENTRIES.tsv` link. Classifying all `597` groups on `Gemini Helium at medium effort` (`0` missing IDs) yields:
     - **`68` groups (`THEOREM_OR_COUNTEREXAMPLE_NEEDS_INTEGRATION`)**: explicit proved propositions, refutations, or counterexamples recorded during sweeps that were never promoted to a research run or Tome chapter;
     - **`447` groups (`CONJECTURE_OR_PROBLEM_LEAD_FOR_TOME`)**: substantive open manuscript statements and repair problems mapped to their exact `365`-node Tome chapters;
     - **`82` groups (`EXPOSITORY_OR_DIPLOMATIC_CONTEXT_ONLY`)**: empty-snippet or purely administrative headers.

### Representative Unlinked Sweep Theorems & Counterexamples (`THEOREM_OR_COUNTEREXAMPLE_NEEDS_INTEGRATION`)
Full table: `data/TOMES_NOTES_SWEEPS_AND_SIBLING_IMPLICATIONS.tsv`.

| Sweep Group ID | Archive Cotes | Target Tome & Node | Mathematical Theorem / Counterexample Found in Sweep |
|---|---|---|---|
| `SWEEP:MPL_105#8` | `105` | **VI.B** (`VI.B.24`) | Flags overstrong reverse-excision and homology-only claims, factorization smallness hypothesis, Lawvere-object obligation, and Rel |
| `SWEEP:MPL_106+107#1` | `106|107` | **VI.A** (`VI.A.21`) | Contains telescope counterexample verification, replacement/cancellation criteria, separate surjectivity proof, and exact rectific |
| `SWEEP:MPL_108+112+113+114+115#60` | `108|112|113|114|115` | **VI.A** (`VI.A.15`) | Multiple explicit counterexamples (finite-rank, cube obstruction under Loc4, exponent independence, additive extension) and exact  |
| `SWEEP:MPL_116+117#3` | `116|117` | **VI.A** (`VI.A.15`) | Records Miller's cohomological bound theorem, failure of XII Theorem 2 for W_infty, Isbell-Mitchell Thm 3 notice, and 1983 Relativ |
| `SWEEP:MPL_118#3` | `118` | **VI.A** (`VI.A.16`) | Applies infinite-products counterexample, completes cross-Hom proof for open-closed square, and checks aspherical- and presheaf-fi |
| `SWEEP:MPL_11_002-042#3` | `11` | **II.B** (`II.B.16`) | Exact inverse-map calculation, lowering-operator rescaling, local cancellation in faithful-rep proof, plus Tits-centre conjecture  |
| `SWEEP:MPL_11_043-058+56#1` | `11|56` | **II.B** (`II.B.16`) | Exact proof of sorted-weight cone calculation, exact cokernel for factor of two, Oda comparison for cote 54, and maximality equiva |
| `SWEEP:MPL_121_001-048#4` | `121` | **V** (`CH45-01`) | Strictness proof, Propositions A-D with corollaries/diagrams, and comparison question between Grothendieck's tame theories and Shi |
| `SWEEP:MPL_121_049-073+153+155#6` | `121|153|155` | **V** (`CH45-01`) | Graph proof of effective epimorphisms, finite closed-cover descent by graph unions, stronger joint PL theorem, and inseparability  |
| `SWEEP:MPL_12_099-149#22` | `12` | **II.B** (`CH45-25`) | Elliptic-curve counterexample to Cor 5.4 level bound, SNC counterexample to type bound, weight obstructions, and one-prime indepen |
| `SWEEP:MPL_12_150-168+15_002-033#1` | `12` | **II.B** (`CH45-17`) | Tate counterexample to effective internal Hom preservation, real non-neutrality obstruction over F_p, and weight-zero valuation de |
| `SWEEP:MPL_133#2` | `133` | **II.A** (`II.A.14`) | Counterexample to factoring through exact K0, equivariant obstruction at 2, and multiple counterexamples/obstructions on split vs  |
| `SWEEP:MPL_136_002-046#8` | `136` | **II.A** (`II.A.15`) | Prime-local route for tail-rigidity theorem, refutation of Hua's explanatory equality on coefficient alternation, and Kunneth/Ext  |
| `SWEEP:MPL_136_047-094#4` | `136` | **II.A** (`II.A.16`) | Counterexample to arbitrary-presheaf reading of flagged step, commutative-cochain obstruction hypotheses, and comparison-cube proo |
| `SWEEP:MPL_136_235-281#7` | `136` | **II.A** (`II.A.17`) | Exact ideal formula at 2, non-left-exactness counterexample, uniform binomial-rigidity proof, and elementwise-negligibility extens |
| `SWEEP:MPL_136_282-327#6` | `136` | **II.A** (`II.A.16`) | Prop 1 universal construction from simplices, functorial commutativity obstruction, and nonzero-degree obstruction for split holom |
| `SWEEP:MPL_137_002-044#6` | `137` | **II.A** (`II.A.1`) | Additive proof of tensor-product closure, explicitly false nonlinear stability extension, direct divided-square obstruction, and L |
| `SWEEP:MPL_137_045-086#3` | `137` | **II.A** (`II.A.1`) | Direct proof of restricted filtered bridge, tensor-unit proof under stronger assumptions, factorization route, and withdrawn proof |

---

## 10. Layer 2A — Complete Audit of Our AI-Integrated Stacks & Algebraic Geometry Corpora (`12,468` Dec-7 AG Reference + `24,315` Dec-3 Results Stack)

Two distinct Stacks-format algebraic geometry repositories hold general AG extensions and EGA/SGA/FGA/archive theorems that were only partially indexed into `Integration-Results.tsv`:

### A. December 3 Results Stack (`stacks_format_library/results_stack_repo`: `92` Chapters, `24,315` Results)
- **Part I (`67` Stacks Project Addition chapters, `0` results anchored to Stacks Project tags):** `0` already in the Tomes, `0` in separate Hexagon papers, `0` in the Tome unintegrated queue, and **`0` proved results outside the Tome queue** (such as `SPLIT_ZERO_AFTER_FGJM` Hecke-word descent anchored to `stacks:00DX`, all audited in Layer 2B).
- **Part II (`25` Subject-Area chapters, `24,317` results):** `6,305` already in the Tomes, `517` in separate Hexagon papers, `6,685` in the Tome unintegrated queue.

### B. December 7 Full AI-Integrated AG Reference (`stacks_edition_build_20261207/cut/extensions`: `82` Chapters, `12,468` Proved Results, `11,650` `"ours"`)
Because `7,846` (`62.9%`) of the `12,468` proved theorems in the Dec-7 AG Reference had **no `index_eid` in `ENTRIES.tsv`**, they were completely invisible to `Integration-Results.tsv`. Strict matching against all 10 Tomes (`Claude Opus 5.5 at effort max`) and all 842 `hexagon_posts` folders (`Gemini 4 Carbon at high effort`), followed by per-theorem reading of every single one of the **`7,481` unresolved proved theorems** across `89` packets (`Gemini Helium at medium effort`, `0` missing IDs), establishes the complete `12,468 / 12,468` (`100.0%`) disposition:

| Final Disposition of All `12,468` Proved Results in Dec-7 AG Reference | Theorem Count | Share | Action Needed |
|---|---:|---:|---|
| `ALREADY_IN_TOME` (verified in Dec 30 Tome `.tex` / drafts) | `3,365` | `27.0%` | Already in Tome |
| `IN_SEPARATE_PAPER_CITED_IN_TOMES` | `717` | `5.8%` | Already on Hexagon & cited in Tomes |
| `IN_SEPARATE_PAPER_NEEDS_PULL_THROUGH` | `38` | `0.3%` | Cite & pull through existing Hexagon paper |
| `IN_SEPARATE_PAPER_UNPOSTED_DRAFT` | `471` | `3.8%` | Post local paper draft & cite in Tome |
| `PARTIAL_IN_TOME_NEEDS_COMPLETION` | `152` | `1.2%` | Complete partial Tome treatment |
| **`INTEGRATE_INTO_TOME`** (direct Grothendieck/Tome theorem missing from Tome & papers) | **`2,203`** | **`17.7%`** | **Integrate directly into target Tome chapter** |
| **`PACKAGE_AS_HEXAGON_PAPER_AND_CITE_IN_TOME`** (uncited AG theorem of ours bearing on Tome) | **`2,454`** | **`19.7%`** | **Package into standalone Hexagon paper & cite in Tome** |
| **`CITE_AS_STACKS_EXTENSION_IN_TOME`** (technical Stacks-tag machinery useful to Tome) | **`1,457`** | **`11.7%`** | **Keep in AI-integrated Stacks edition & cite from Tome** |
| `GENERAL_STACKS_EXTENSION_NO_TOME_NEEDED` | `1,367` | `11.0%` | Standalone Stacks Reference extension (orthogonal to Tomes) |
| `KNOWN_LITERATURE_BACKGROUND_LEMMA` (`origin="known"`) | `244` | `2.0%` | Standard literature lemma |
| **TOTAL PROVED RESULTS IN DEC-7 AG REFERENCE** | **`12,468`** | **`100.0%`** | `data/TOMES_AG_REFERENCE_12468_DECISIONS.tsv` |

### Top 25 Candidate Standalone Hexagon Papers From Our Uncited `12,468` AG Reference Blob
Full ranked cluster list: `data/TOMES_AG_REFERENCE_HEXAGON_PAPER_CANDIDATES.tsv`. Packaging these coherent archive clusters as standalone Hexagon deposits allows the Tomes (`II.B`, `III.A`, `III.B`, `VI.B`, `II.A`, `I.B`, `I.A`) to cite and build on `2,454` proved AG theorems without bloating the Tome volumes:

| Rank | Source Archive | Package as Paper (Thms) | Integrate in Tome (Thms) | Primary AG Reference Chapters | Target Tomes | Top Target `365`-Nodes | Suggested Paper Topic Slugs | Sample Theorem & Tome Implication |
|---:|---|---:|---:|---|---|---|---|---|
| 1 | `HodgeDivisionAReturns` | **`198`** | `2` | `moduli-curves-additions`(189), `curves-additions`(8), `algebra-additions`(3) | **II.B**(200) | `CH45-19`(182), `II.B.15`(14), `CH45-25`(2) | `weil-sixfold-cover-sources`, `weil-sixfold-tensor`, `weil-sixfold-alternating` | algebra-additions:lemma-sf-e842a: Invertibility criterion from a socle pair in a local complex Artinian algebr |
| 2 | `IntegralModularEnvelopes2026` | **`69`** | `7` | `groupoids-additions`(52), `topology-additions`(21), `brauer-additions`(1) | **III.A**(73), **I.B**(3) | `CH45-35`(72), `CH45-09`(3), `III.A.13`(1) | `integral-modular-envelopes`, `mu2-central-extensions`, `dicyclic-galois-lifts` | brauer-additions:theorem-vol-i-a-tower-papers-thm-lm1-constant-dicyclic-lifts: Characterizes quadratic fields  |
| 3 | `HodgeMeetsOurAG2026` | **`68`** | `1` | `weil-additions`(45), `groupoids-additions`(22), `crystalline-additions`(2) | **II.B**(69) | `II.B.15`(17), `II.B.16`(15), `CH45-23`(8) | `primitive-incidence-hodge`, `abelian-odd-incidence-cycles`, `threefold-primitive-abelian-factors` | crystalline-additions:lemma-hodge-meets-our-ag-basicsteps: Filtered crystalline–de Rham comparison steps for a |
| 4 | `HopfBalancedMinors2026` | **`65`** | `29` | `simplicial-additions`(56), `cohomology-additions`(18), `sites-cohomology-additions`(12) | **VI.B**(94) | `VI.B.13`(47), `VI.B.15`(41), `VI.B.65`(3) | `monoid-balanced-minor-divisibility`, `hopf-balanced-minors`, `monoid-balanced-minors` | algebra-additions:proposition-hopf-minors-cochain: Represents H^2(BM) via balanced pairings on a rectangular-b |
| 5 | `GhostsBSDRunBSelmer2026` | **`64`** | `3` | `groupoids-additions`(45), `etale-cohomology-additions`(22) | **III.B**(66), **II.B**(1) | `III.B.21`(23), `III.B.22`(17), `III.B.25`(13) | `cubic-isogeny-ct-pairings`, `cubic-selmer-rank2-bases`, `cubic-twist-selmer-density` | etale-cohomology-additions:proposition-ghosts-and-bsd-runb-brauer-distinction: Distinguishes Brauer invariants |
| 6 | `HodgeEffectiveArchive` | **`60`** | `18` | `moduli-curves-additions`(24), `equiv-additions`(19), `weil-additions`(10) | **II.B**(78) | `CH45-19`(63), `II.B.15`(4), `II.B.3`(3) | `weil-class-semiregularity`, `weil-eightfold-cover-obstructions`, `gaussian-eightfold-obstructions` | algebraization-additions:lemma-cor-formal-perfect-analytic-jet: Formal perfect analytic jet lift for Dolbeault |
| 7 | `CristauxWildTorsionIndex2026` | **`50`** | `0` | `crystalline-additions`(50) | **II.A**(50) | `II.A.6`(50) | `wild-torsion-index-bounds`, `wild-torsion-index-shift`, `wild-ramification-torsion-index` | crystalline-additions:lemma-cristaux-finish-adaptive-quotient-index-upper-bound: Adaptive quotient index upper |
| 8 | `LocalLefschetzExpanded2026` | **`42`** | `24` | `chow-additions`(62), `spaces-perfect-additions`(3), `weil-additions`(1) | **II.B**(66) | `II.B.20`(14), `II.B.21`(14), `II.B.19`(12) | `local-lefschetz-cycle-restriction`, `local-lefschetz-cones`, `local-lefschetz-torsion` | chow-additions:lemma-vol-iii-a-motives-papers-cor-local-all-abelian-deformations: Handles abelian-variety defo |
| 9 | `SA17Archive` | **`39`** | `118` | `algebra-additions`(46), `examples-stacks-additions`(28), `etale-cohomology-additions`(24) | **II.A**(91), **I.B**(52), **I.A**(8) | `II.A.14`(61), `CH45-12`(50), `II.A.5`(21) | `split-wg-orthogonal-lambda`, `sa17-cyclotomic-c3-lattices`, `symmetric-group-induction-ring` | algebra-additions:lemma-research-sa17-allrings-injectivity: Injectivity of theta_R: Z[h_1,...]->R_R(S_*) direc |
| 10 | `DividedInvariant2026` | **`37`** | `0` | `crystalline-additions`(33), `coherent-additions`(3), `groupoids-additions`(1) | **I.B**(34), **II.B**(2), **III.A**(1) | `I.B.2`(18), `I.B.1`(12), `CH45-11`(3) | `cyclic-display-bounds`, `katz-invariant-derivatives`, `invariant-derivative-bounds` | coherent-additions:theorem-dp-mult-dp60: Divided-invariant Poincare bundle theorem on the Q(zeta_7)-CM Jacobia |
| 11 | `PicardRestrictionGenus2026` | **`35`** | `0` | `pic-additions`(35) | **I.B**(35) | `CH45-14`(35) | `picard-restriction-genus`, `picard-restriction-charp` | pic-additions:lemma-vol-iii-c-picard-papers-corollary-p3-albanese-curve-excess: Bounds Albanese curve excess f |
| 12 | `ResearchSa12Archive` | **`34`** | `104` | `pione-additions`(54), `etale-cohomology-additions`(25), `resolve-additions`(16) | **I.A**(132), **I.B**(5), **II.A**(1) | `I.A.11`(63), `I.A.3`(45), `CH45-45`(7) | `etale-cohomological-dimension`, `surface-algebraization-char-p`, `tame-surface-representations` | algebra-additions:proposition-d-scaled-separable-action-newton: Newton lifting for scaled-separable projective |
| 13 | `AxesCompleteIntersectionReview2026` | **`33`** | `1` | `weil-additions`(23), `crystalline-additions`(6), `chow-additions`(5) | **II.B**(34) | `II.B.15`(28), `CH45-23`(4), `II.B.14`(1) | `pencil-axes-complete-intersection`, `pencil-axes-complete-intersections`, `axes-complete-intersection` | chow-additions:lemma-vol-iii-a-motives-papers-cor-axes-unrestricted-markings: Removes marking restrictions for |
| 14 | `TotalAsphericityExactColimits2026` | **`32`** | `5` | `categories-additions`(25), `simplicial-additions`(10), `etale-cohomology-additions`(1) | **VI.B**(37) | `VI.B.2`(18), `VI.B.5`(6), `VI.B.4`(3) | `total-asphericity-exact-colimits`, `exact-colimit-profiles`, `ramsey-exact-colimits` | categories-additions:lemma-vol-ii-homotopy-cor-col-prescribed-profile: Realizes every subset E of Spec Z as th |
| 15 | `GRHNight2026` | **`32`** | `0` | `groupoids-additions`(15), `weil-additions`(9), `algebra-additions`(4) | **II.B**(16), **III.A**(7), **I.B**(5) | `II.B.4`(13), `III.A.8`(7), `I.B.1`(4) | `frobenius-degree-chow-projectors`, `cm-formal-group-bounds`, `formal-group-invariant-derivatives` | algebra-additions:proposition-grh-night-ag-fg-exp: Formal exponential estimate for height-h 1-d formal group o |
| 16 | `FiniteFieldGerbeDecember2026` | **`31`** | `0` | `stacks-additions`(22), `brauer-additions`(9) | **II.B**(31) | `CH45-18`(31) | `finite-field-motivic-gerbe` | brauer-additions:theorem-vol-iii-a-motives-papers-thm-gerbe-all-weights-uniform: Exhibits uniform CM coefficie |
| 17 | `IntegralWeilAbelian2026` | **`31`** | `0` | `relative-cycles-additions`(17), `groupoids-additions`(8), `weil-additions`(3) | **II.B**(31) | `CH45-19`(29), `CH45-20`(2) | `integral-weil-hodge-classes`, `integral-weil-classes`, `integral-weil-abelian` | etale-cohomology-additions:proposition-ser-hodge-abelian-papers-prop-w-schoen-homogeneous-index: Computes homo |
| 18 | `GhostsArchive` | **`29`** | `1` | `chow-additions`(25), `weil-additions`(3), `coherent-additions`(1) | **II.B**(29), **II.A**(1) | `CH45-19`(24), `CH45-23`(4), `II.A.5`(1) | `eisenstein-weil-cycles`, `eisenstein-weil-fourfold-bounds`, `arithmetic-cycle-specialization` | chow-additions:lemma-ghosts-p08: Constructs explicit Weil-plane cycle data on the Eisenstein abelian fourfold  |
| 19 | `FinMonArchive` | **`28`** | `109` | `simplicial-additions`(77), `topology-additions`(41), `homology-additions`(12) | **VI.B**(137) | `VI.B.23`(53), `VI.B.21`(14), `VI.B.13`(12) | `finite-category-cp2-models`, `three-object-category-bounds`, `finite-monoid-cp2-obstructions` | categories-additions:lemma-f-type-contraction: Refines Grothendieck's derivators type contraction via categori |
| 20 | `DescentesLattices2026` | **`27`** | `3` | `algebra-additions`(24), `derived-additions`(6) | **I.B**(30) | `CH45-12`(30) | `integral-lattice-generic-kernels`, `integral-lattice-k0-kernels`, `factorial-quadric-lattices` | algebra-additions:lemma-descentes-lattices-dyadic-inflated: Induction-ring map Phi_B from symmetric functions  |
| 21 | `PicardRestrictionBoundary2026` | **`25`** | `0` | `pic-additions`(25) | **I.B**(25) | `CH45-14`(25) | `picard-restriction-charp`, `picard-restriction-boundary` | pic-additions:lemma-vol-iii-c-picard-characteristic-three-rational-residual: Analyzes the char-3 rational resi |
| 22 | `PDTheoryComparisons2026` | **`24`** | `0` | `dpa-additions`(14), `simplicial-additions`(10) | **II.A**(24) | `II.A.15`(14), `II.A.17`(10) | `admissible-pd-theory-comparisons`, `pd-theory-comparisons` | dpa-additions:lemma-ser-alpoge-ii-l-functions-lem-pd-local-path: Local path lemma for admissible simplicial st |
| 23 | `EtaleReconstructionRankTwo2026` | **`23`** | `6` | `etale-cohomology-additions`(29) | **III.B**(29) | `III.B.6`(25), `III.B.4`(4) | `etale-topos-reconstruction`, `etale-reconstruction-rank-two`, `wild-inertia-kummer` | etale-cohomology-additions:lemma-longue-marche-anabelian-algebraicdescent: Descends pinned étale-topos reconst |
| 24 | `HeckeDivArchive` | **`23`** | `0` | `chow-additions`(19), `weil-additions`(3), `relative-cycles-additions`(1) | **II.B**(23) | `CH45-19`(20), `CH45-20`(2), `CH45-28`(1) | `weil-cycle-degree-bounds`, `uniform-hodge-cycle-bounds`, `eisenstein-weil-cycles` | chow-additions:proposition-m10b: Gives explicit multiplier and degree bounds for integral effective cycles rep |
| 25 | `GhostsBSDFrickeRunB2026` | **`21`** | `1` | `groupoids-additions`(21), `curves-additions`(1) | **III.B**(22) | `III.B.18`(22) | `fricke-twists-rational-points`, `fricke-twists-bsd`, `hyperelliptic-small-torsion` | curves-additions:lemma-ghosts-and-bsd-runb-small-torsion: Rules out nontrivial torsion order <= g for [P-iota( |

---

## 11. Layer 2B — Cross-Field & General Mathematical Results With Direct Implications for the Tomes

Evaluating all `1,540` cross-corpus items (`Gemini 4 Neon at medium effort`, `0` missing IDs) across our sibling research programs — **Operator Algebras & Connes/Bost–Connes**, **PDE & Distributions / Nuclear Kernels / Oscillatory Integrals**, **Six-Sphere ($S^6$)**, **$L$-Functions & Split-Zero / Alpöge**, **Positive-Characteristic Resolution of Singularities**, **GCT / GIT**, **Homotopy & Categories**, and excluded `ENTRIES.tsv` dossiers — separates **`468` genuinely orthogonal sibling items** (`NO_TOME_ACTION_NEEDED`) from **`1,072` items with concrete mathematical implications for the Tomes** (`491` direct Tome/spin-out items, **`86` items that remove a hypothesis or answer an open Tome passage**, **`368` items that strengthen/extend or supply a counterexample for a Tome chapter**, and **`127` foundational cross-field bridges worth citing**):

| Item ID | Sibling Field / Run | Implication Tier | Target Tome & Node | Recommended Action | Concrete Mathematical Implication for the Tome Chapter |
|---|---|---|---|---|---|
| `EXCL_ENTRY:E:OBJ_H037:source-blr1990` | `OBJ_H037` | `FOUNDATIONAL_CROSS_FIELD_BRIDGE_WORTH_CITING` | **I.B** (`CH45-15`) | `INTEGRATE_DIRECTLY_IN_TOME_OR_STACKS` | External literature reference in OBJ_H037 (BLR 7.1 Thm 5, 7.5, 10.1 Prop 4) for Néron models, prolongation, and abelian-schem |
| `EXCL_ENTRY:E:OBJ_H037:source-brionhom` | `OBJ_H037` | `FOUNDATIONAL_CROSS_FIELD_BRIDGE_WORTH_CITING` | **I.B** (`CH45-09`) | `INTEGRATE_DIRECTLY_IN_TOME_OR_STACKS` | External literature reference in OBJ_H037 (Brion) for representability and rigidity of Hom-schemes between algebraic group sc |
| `EXCL_ENTRY:E:R93_SOURCE:R93_Alberca201` | `R93_SOURCE` | `STRENGTHENS_EXTENDS_OR_COUNTEREXAMPLE_FOR_TOME` | **II.A** (`II.A.11`) | `INTEGRATE_DIRECTLY_IN_TOME_OR_STACKS` | Flags the characteristic-not-two obstruction for Lie-algebraic structures underlying projective-connection arguments in II.A. |
| `EXCL_ENTRY:E:R93_SOURCE:R93_Andre2004` | `R93_SOURCE` | `REMOVES_HYPOTHESIS_OR_ANSWERS_OPEN_TOME_PASSAGE` | **II.A** (`II.A.11`) | `INTEGRATE_DIRECTLY_IN_TOME_OR_STACKS` | Establishes the rank-one and solvable cases (4.3.5–4.3.6) of the Grothendieck–Katz p-curvature conjecture for connection disc |
| `EXCL_ENTRY:E:RESEARCH_SA22:A1-Earle-Ma` | `RESEARCH_SA22` | `STRENGTHENS_EXTENDS_OR_COUNTEREXAMPLE_FOR_TOME` | **V** (`CH45-05`) | `INTEGRATE_DIRECTLY_IN_TOME_OR_STACKS` | Supplies the explicit Earle–Marden holomorphic plumbing coordinate identification to align surface-sewing charts with Teichmü |
| `EXCL_ENTRY:E:RESEARCH_SA22:A1-Earle-Si` | `RESEARCH_SA22` | `STRENGTHENS_EXTENDS_OR_COUNTEREXAMPLE_FOR_TOME` | **IV** (`IV.34`) | `INTEGRATE_DIRECTLY_IN_TOME_OR_STACKS` | Identifies zw=t plumbing with analytic boundary welding and normal tensor t d_z tensor d_w for sewing domains in IV.34. |
| `EXCL_ENTRY:E:RESEARCH_SA22_run2:A:Birm` | `RESEARCH_SA22_run2` | `STRENGTHENS_EXTENDS_OR_COUNTEREXAMPLE_FOR_TOME` | **III.A** (`CH45-31`) | `INTEGRATE_DIRECTLY_IN_TOME_OR_STACKS` | Records the exact chi(S)<0 hypothesis and closed-torus exception for the Birman point-pushing sequence in the Teichmuller tow |
| `EXCL_ENTRY:E:RESEARCH_SA22_run2:A:Earl` | `RESEARCH_SA22_run2` | `STRENGTHENS_EXTENDS_OR_COUNTEREXAMPLE_FOR_TOME` | **V** (`CH45-05`) | `INTEGRATE_DIRECTLY_IN_TOME_OR_STACKS` | Identifies the local Earle-Marden plumbing and Hubbard-Koch marked deformation germs modulo Dehn twists near nodal surfaces. |
| `EXCL_ENTRY:E:SA32:C-SRC-DwyerKan1980Ca` | `SA32` | `STRENGTHENS_EXTENDS_OR_COUNTEREXAMPLE_FOR_TOME` | **VI.B** (`VI.B.51`) | `INTEGRATE_DIRECTLY_IN_TOME_OR_STACKS` | Cite Dwyer–Kan 1980 (§2.1, Prop 3.1, §4.1) for simplicial localization calculations underlying canonical comparison of replac |
| `EXCL_ENTRY:E:SA32:C-SRC-GabrielZisman1` | `SA32` | `STRENGTHENS_EXTENDS_OR_COUNTEREXAMPLE_FOR_TOME` | **VI.B** (`VI.B.63`) | `INTEGRATE_DIRECTLY_IN_TOME_OR_STACKS` | Cite Gabriel–Zisman 1967 (I.1.1–1.2) for calculus-of-fractions criteria governing when factorizations survive localization in |
| `EXCL_ENTRY:E:STACKS_EXT_01:remark-deri` | `STACKS_EXT_01` | `STRENGTHENS_EXTENDS_OR_COUNTEREXAMPLE_FOR_TOME` | **II.A** (`II.A.2`) | `INTEGRATE_DIRECTLY_IN_TOME_OR_STACKS` | Bridges infinitesimal crystals to compatible derived data on the formal diagonal nerve via Jiang's theorem and derived comple |
| `EXCL_ENTRY:E:STACKS_EXT_01:remark-nilp` | `STACKS_EXT_01` | `STRENGTHENS_EXTENDS_OR_COUNTEREXAMPLE_FOR_TOME` | **II.A** (`II.A.2`) | `INTEGRATE_DIRECTLY_IN_TOME_OR_STACKS` | Removes boundedness and finiteness hypotheses on nilpotent ideals when comparing derived and ordinary infinitesimal crystals. |
| `EXCL_ENTRY:E:STACKS_EXT_01_LIBRARY:Ben` | `STACKS_EXT_01_LIBRARY` | `STRENGTHENS_EXTENDS_OR_COUNTEREXAMPLE_FOR_TOME` | **II.A** (`II.A.2`) | `INTEGRATE_DIRECTLY_IN_TOME_OR_STACKS` | Gives the first descent comparison for infinitesimal crystals and stratifications along singular morphisms in Ben-Zvi–Nevins. |
| `EXCL_ENTRY:E:STACKS_EXT_01_LIBRARY:Ben` | `STACKS_EXT_01_LIBRARY` | `STRENGTHENS_EXTENDS_OR_COUNTEREXAMPLE_FOR_TOME` | **II.A** (`II.A.2`) | `INTEGRATE_DIRECTLY_IN_TOME_OR_STACKS` | Gives the complementary descent statement for stratified modules and differential operators in Ben-Zvi–Nevins Prop 2.11(2). |
| `EXCL_NS:HUA_FINDINGS` | `HUA_FINDINGS` | `STRENGTHENS_EXTENDS_OR_COUNTEREXAMPLE_FOR_TOME` | **IV** (`IV.4`) | `INTEGRATE_DIRECTLY_IN_TOME_OR_STACKS` | External findings register on cote 85 PGL2 moduli and a refuted D_infty claim; independently verify for Tome IV.4 and cite on |
| `EXCL_NS:HUA_FINITE_EQ_2611.01019v1` | `HUA_FINITE_EQ_2611.01019` | `STRENGTHENS_EXTENDS_OR_COUNTEREXAMPLE_FOR_TOME` | **I.A** (`I.A.5`) | `ALREADY_ON_HEXAGON_NEEDS_PULL_THROUGH_IN_TOME` | Hua (2611.01019v1) constructs a dim-15 (16 in char 2) local Artin algebra with non-effective finite closed equivalence relati |
| `EXCL_NS:HUA_HEXAGON_2611.00125v3` | `HUA_HEXAGON_2611.00125v3` | `STRENGTHENS_EXTENDS_OR_COUNTEREXAMPLE_FOR_TOME` | **V** (`V.9`) | `ALREADY_ON_HEXAGON_NEEDS_PULL_THROUGH_IN_TOME` | Hua (2611.00125v3, §85) gives sharp counterexamples showing both hypotheses in the lower-set order-map lemma are necessary; c |
| `EXCL_NS:REF_DOSSIER_COMBINATORIAL_2` | `REF_DOSSIER_COMBINATORIA` | `STRENGTHENS_EXTENDS_OR_COUNTEREXAMPLE_FOR_TOME` | **IV** (`IV.4`) | `INTEGRATE_DIRECTLY_IN_TOME_OR_STACKS` | Reference audit of 211 modern citations (Beauville, Faber, Nakamoto, Cotner) for cote 85 PGL2/combinatorial claims; incorpora |
| `SIBLING_RUN:ALP_CONNES` | `ALP_CONNES` | `FOUNDATIONAL_CROSS_FIELD_BRIDGE_WORTH_CITING` | **III.B** (`III.B.21`) | `NEEDS_STANDALONE_HEXAGON_PAPER_SO_TOME_CAN_CITE` | Links Bost-Connes twisted traces and radical arithmetic observables on E_p/Q(omega) to cubic norm congruences, bridging NCG t |
| `SIBLING_RUN:ALP_MACHINE` | `ALP_MACHINE` | `STRENGTHENS_EXTENDS_OR_COUNTEREXAMPLE_FOR_TOME` | **II.B** (`CH45-19`) | `NEEDS_STANDALONE_HEXAGON_PAPER_SO_TOME_CAN_CITE` | Constructs stable Hodge lattices, normalized CM eigenbases, and compact unitary theta lifts from primitive CM Jacobians, exte |
| `SIBLING_RUN:AN_GRH` | `AN_GRH` | `REMOVES_HYPOTHESIS_OR_ANSWERS_OPEN_TOME_PASSAGE` | **III.B** (`III.B.5`) | `NEEDS_STANDALONE_HEXAGON_PAPER_SO_TOME_CAN_CITE` | Settles the Kummer covering/point-section equivalence over finite fields, refutes the theta-density inference, and proves A1  |
| `SIBLING_RUN:BEYOND_DIRICHLET` | `BEYOND_DIRICHLET` | `FOUNDATIONAL_CROSS_FIELD_BRIDGE_WORTH_CITING` | **III.A** (`CH45-41`) | `NEEDS_STANDALONE_HEXAGON_PAPER_SO_TOME_CAN_CITE` | Supplies Euler-specialization lemmas for torsion Iwasawa Lambda-modules and main-conjecture cohomology comparisons at split p |
| `SIBLING_RUN:CHARP_V2` | `CHARP_V2` | `REMOVES_HYPOTHESIS_OR_ANSWERS_OPEN_TOME_PASSAGE` | **III.B** (`III.B.5`) | `NEEDS_STANDALONE_HEXAGON_PAPER_SO_TOME_CAN_CITE` | Proves positive-characteristic section-map theorems for hyperbolic curves over finite and finitely generated fields with cofi |
| `SIBLING_RUN:CLAUDE_NOTES_1115` | `CLAUDE_NOTES_1115` | `FOUNDATIONAL_CROSS_FIELD_BRIDGE_WORTH_CITING` | **III.B** (`III.B.6`) | `INTEGRATE_DIRECTLY_IN_TOME_OR_STACKS` | Maps G_{K^ab}-invariant H_1(Y,Q_l) of hyperbolic curve covers via Kummer/CM mechanisms and bridges local Euler factors to Con |
| `SIBLING_RUN:CLAUDE_NOTES_1117` | `CLAUDE_NOTES_1117` | `FOUNDATIONAL_CROSS_FIELD_BRIDGE_WORTH_CITING` | **II.B** (`CH45-22`) | `INTEGRATE_DIRECTLY_IN_TOME_OR_STACKS` | Frames the AGKRRV axiomatic constructible-sheaf-theory model as a cross-realization template for six-functor motivic statemen |
| `SIBLING_RUN:CONNES_AFTER_RH` | `CONNES_AFTER_RH` | `FOUNDATIONAL_CROSS_FIELD_BRIDGE_WORTH_CITING` | **III.A** (`CH45-43`) | `NEEDS_STANDALONE_HEXAGON_PAPER_SO_TOME_CAN_CITE` | Gives unconditional arithmetic Gram control, finite-packet formulas, and endpoint criteria in Connes's spectral approach to L |
| `SIBLING_RUN:CONNES_REVISION` | `CONNES_REVISION` | `FOUNDATIONAL_CROSS_FIELD_BRIDGE_WORTH_CITING` | **II.B** (`CH45-27`) | `NEEDS_STANDALONE_HEXAGON_PAPER_SO_TOME_CAN_CITE` | Establishes spectral eigenvalue-limit realizations and adelic idèle-class-group trace frameworks for Dirichlet, number-field, |
| `SIBLING_RUN:CUE_GCT` | `CUE_GCT` | `STRENGTHENS_EXTENDS_OR_COUNTEREXAMPLE_FOR_TOME` | **I.B** (`CH45-12`) | `NEEDS_STANDALONE_HEXAGON_PAPER_SO_TOME_CAN_CITE` | Supplies SGA 3/6 representation-ring counterexamples showing terminal exterior powers are necessary in special lambda-rings a |

---

## 12. Layer 3 — External 2026 Mathematical Blobs & `constantterm/gln` (`grandRiemann` + 29 Target Theorems) Tome Bridges

Tertiary to our own corpus (and preserving `FALSE_MODULO_HIGHEST_EFFORT_CHECK` on every negative high-effort audit verdict), `data/TOMES_TIER3_GLN_AND_EXTERNAL_BLOBS_BRIDGES.tsv` (`1,455` rows) maps:
1. **`constantterm/gln` (`commit 2e2c0bfdd88e`, `29` `Results.*` target theorems + `1,149` Tome-bearing statements from the `143` completed topic walkthroughs):**
   - `Results.grandRiemann`, `riemann_hypothesis_standard_and_pairs`, `riemann_hypothesis_automorphic_and_sato_tate`, and `hasse_weil_theorem` -> **Tome `II.B` `CH45-27` (Ch. 34, Determinants, $L$-functions and functional equations)**;
   - `Results.galois_to_automorphic` & `automorphic_to_galois` -> **Tome `II.B` `CH45-18` (Ch. 25, Tensor categories and motivic Galois groups)**;
   - `Results.weight_monodromy_theorem` -> **Tome `II.B` `CH45-25` (Ch. 32)**; `Results.section_conjecture_theorem` (55 clauses) -> **Tome `III.B` `III.B.13`**; `Results.p_curvature_theorem` -> **Tome `II.A` `II.A.6`**; `Results.de_rham_for_arithmetic_representations` -> **Tome `I.A` `CH45-45` (Ch. 16)**.
2. **External 2026 Massive Math Blobs (`117` high-effort audited items):** Includes the 2 unpatched `Commutator-IO` catches in Tome `V` Ch. 66 (`fv:smallest` & `Comb.not_c4`), `RoaminS/sga3-group-scheme-exponent-lean4` for Tome `I.B`, `AxiomMath/Weil` (Stacks Tag `03VH`) for Tome `II.A`/`II.B`, and Buffalo/Motifs errata for `I.A`/`I.B`/`II.A`.
3. **Vincent Liu (`alienmuse.space`, `160` high-effort audited items):** Isolates the verified/salvageable results (`TLGram`/`MUTArthur` Goren–Oort positivity & `CylinderScalarCI` Fano complete-intersection fourfold cylinder scalars for Tome `II.B`; `BG-I/III` closure & sheaf-repair bounds for Tomes `IV`/`V`/`VI`) for concise citation without importing raw unedited text.

| Bridge ID | External Source | Target Tome & Node | Verdict / Kind | Tome Bridge & Citation Note |
|---|---|---|---|---|
| `GLN_RES:Results.words` | `constantterm/gln (commit 2` | **II.B** (`CH45-27`) | `challenge_theorem` | Challenge target theorem in constantterm/gln (2e2c0bfdd88e); compare definitions in Challenge.lean. |
| `GLN_RES:Results.cusp_forms_are_cov` | `constantterm/gln (commit 2` | **II.B** (`CH45-27`) | `challenge_theorem` | Challenge target theorem in constantterm/gln (2e2c0bfdd88e); compare definitions in Challenge.lean. |
| `GLN_RES:Results.ramanujan_selberg` | `constantterm/gln (commit 2` | **II.B** (`CH45-27`) | `challenge_theorem` | Challenge target theorem in constantterm/gln (2e2c0bfdd88e); compare definitions in Challenge.lean. |
| `GLN_RES:Results.riemann_hypothesis` | `constantterm/gln (commit 2` | **II.B** (`CH45-27`) | `challenge_theorem` | Standard & Rankin-Selberg L-function zero-free region and RH route. |
| `GLN_RES:Results.base_change_induct` | `constantterm/gln (commit 2` | **II.B** (`CH45-27`) | `challenge_theorem` | Challenge target theorem in constantterm/gln (2e2c0bfdd88e); compare definitions in Challenge.lean. |
| `GLN_RES:Results.purity_and_riemann` | `constantterm/gln (commit 2` | **II.B** (`CH45-17`) | `challenge_theorem` | Challenge target theorem in constantterm/gln (2e2c0bfdd88e); compare definitions in Challenge.lean. |
| `GLN_RES:Results.eigenvalue_one_qua` | `constantterm/gln (commit 2` | **II.B** (`CH45-27`) | `challenge_theorem` | Challenge target theorem in constantterm/gln (2e2c0bfdd88e); compare definitions in Challenge.lean. |
| `GLN_RES:Results.cusp_forms_equiv_i` | `constantterm/gln (commit 2` | **II.B** (`CH45-27`) | `challenge_theorem` | Challenge target theorem in constantterm/gln (2e2c0bfdd88e); compare definitions in Challenge.lean. |
| `GLN_RES:Results.functoriality_all_` | `constantterm/gln (commit 2` | **II.B** (`CH45-27`) | `challenge_theorem` | Challenge target theorem in constantterm/gln (2e2c0bfdd88e); compare definitions in Challenge.lean. |
| `GLN_RES:Results.galois_to_automorp` | `constantterm/gln (commit 2` | **II.B** (`CH45-18`) | `challenge_theorem` | GL_n Langlands reciprocity (Galois -> automorphic) for arithmetic/motivic Galois representations. |
| `EXT_BLOB:CH66-01` | `GrothendieckArchivesProofs` | **I.A** (`CH45-44`) | `CONFIRMED` | Keep as-is; optionally cite GAP neutrally. |
| `EXT_BLOB:CH66-02` | `GrothendieckArchivesProofs` | **V** (`CH45-01`) | `PROSE_MISSING_HYPOTHES` | Add remark/corollary after fv:smallest stating the boundedness completeness condition for full ateliers Fig(M) and quali |
| `EXT_BLOB:CH66-03` | `GrothendieckArchivesProofs` | **V** (`CH45-01`) | `EXAMPLE_FAILS_C4` | Patch Ch. 66 comb example to include common face a below x and all y_n (so C1-C8 all hold) and note that without a C4 fa |
| `EXT_BLOB:ISS1-01` | `GrothendieckArchivesProofs` | **V** (`CH45-01`) | `CONFIRMED` | Keep Tome V statements; cite GAP neutrally where helpful. |
| `EXT_BLOB:ALD-01` | `GrothendieckArchivesProofs` | **IV** (`IV.1`) | `CONFIRMED_PARTIAL` | None required. |
| `EXT_BLOB:ALD-03` | `GrothendieckArchivesProofs` | **IV** (`IV.1`) | `CONFIRMED_SUBSTANTIAL` | None required. |
| `EXT_BLOB:ALD-04` | `GrothendieckArchivesProofs` | **II.B** (`CH45-17`) | `CONFIRMED_SUBSTANTIAL` | None required (optional: note Hensel lift works uniformly for p=3). |
| `EXT_BLOB:ALD-05` | `GrothendieckArchivesProofs` | **IV** (`IV.1`) | `CONFIRMED_PARTIAL` | None required. |
| `VLIU:S1-001` | `Vincent Liu (AHM-V)` | **II.B** (`CH45-17`) | `PRIOR_ART_OR_EXPOSITIO` | Standard restatement of the classical fact that the Lefschetz lowering class [Lambda] is a Tate class on X x X, so Lef(X |
| `VLIU:S1-003` | `Vincent Liu (AHM-V)` | **II.B** (`CH45-17`) | `FLAWED_OR_GAP_OR_SKELE` | Standard (N+1)-dimensional irreducible sl2 model (H^*(P^N)); its geometric transfer to AHM II Shimura targets is conditi |
| `VLIU:S1-004` | `Vincent Liu (AHM-V)` | **II.B** (`CH45-17`) | `FLAWED_OR_GAP_OR_SKELE` | Conditional slogan restating Lef(X) as the algebraicity of a putative canonical unipotent section s_Lambda = exp(Lambda) |
| `VLIU:S1-007` | `Vincent Liu (AHM-V)` | **I.B** (`CH45-09`) | `FLAWED_OR_GAP_OR_SKELE` | Unproved slogan attempting to equate HSC positivity with the Lefschetz obstruction class via the flawed/conditional Thm. |
| `VLIU:S1-008` | `Vincent Liu (AHM-V)` | **II.B** (`CH45-17`) | `GENUINE_CONDITIONAL_ME` | Honest conditional dependency summary (R1=LUP => R2=LTP=Lef(X), and LUP + AHM II positivity => HSC + Lef + D via Kleiman |
| `VLIU:S1-010` | `Vincent Liu (AHM-V)` | **II.B** (`CH45-17`) | `FLAWED_OR_GAP_OR_SKELE` | AHM V Sec. 17 reproduces AHM II's valid p=3,5 quaternionic Shimura fourfold Brandt/Temperley-Lieb HSC computation, but w |

---

## 13. Canonical Deliverable Files, Public GitHub Atlas, `.io` Website & Synchronization Map

1. **`data/TOMES_FULL_70977_SORTED_MASTER.tsv.gz`** (`70,977` rows, `100.00%` accounting of `Integration-Results.tsv` with v2 columns `separate_paper_status`, `separate_paper_key`, `pulled_through_in_tome`, and `is_run_scaffolding`).
2. **`data/TOMES_365_NODES_INTEGRATION_AND_TODO.tsv`** (`365` canonical Tome chapters/appendices/`CH45` plans enriched across all 6 layers: working-draft status, archive cotes, saved OpenAlex searches, reconciled unintegrated proved clusters, uncited Hexagon spin-outs to pull through, unlinked sweep theorems/leads, Dec-7 `12,468` AG Reference integration/paper/citation counts, sibling-field implications, and Tier-3 `constantterm/gln`/external bridges).
3. **`data/TOMES_HEXAGON_PAPERS_AND_DRAFTS_PULLTHROUGH.tsv`** (`352` Hexagon works + `112` unposted local research paper drafts with Tome citation audit, matched Tome/AG-Reference theorem counts, and `Gemini 4 Neon at medium effort` mathematical implication mapping).
4. **`data/TOMES_AG_REFERENCE_12468_DECISIONS.tsv`** (`12,468` rows — `100.0%` per-theorem disposition of `stacks_edition_build_20261207/cut/extensions`) & **`data/TOMES_AG_REFERENCE_HEXAGON_PAPER_CANDIDATES.tsv`** (ranked standalone Hexagon paper clusters from our uncited AG blob).
5. **`data/TOMES_NOTES_SWEEPS_AND_SIBLING_IMPLICATIONS.tsv`** (`597` unlinked sweep-note groups covering `1,706` `SweepUnits.tsv` units + all general AG, Stacks additions, excluded `ENTRIES.tsv`, Operator Algebras, PDE, Six-Sphere, $L$-functions, Resolution, GCT, and sibling-run Tome implications).
6. **`data/TOMES_TIER3_GLN_AND_EXTERNAL_BLOBS_BRIDGES.tsv`** (`1,455` bridges from `constantterm/gln`, external 2026 math blobs, and Vincent Liu).
7. **`data/TOMES_BLOBS_AND_RUNS_COVERAGE.tsv`** (`309` research runs/dossiers) & **`data/TOMES_SORTED_DUPLICATIONS_BRIDGES_CONFLICTS.tsv`** (`1,849` `DUP`/`BRIDGE`/`CONFLICT` alerts).
8. **Public GitHub Atlas & Interactive `.io` Navigator:**
   - Dedicated public repository: https://github.com/KokunoYumeto/grothendieck-tomes-atlas
   - Interactive GitHub Pages `.io` navigator: https://kokunoyumeto.github.io/grothendieck-tomes-atlas/
   - Synchronized report in Montpellier Archive repository: https://github.com/KokunoYumeto/grothendieck-montpellier-archive/blob/main/reports/TOMES_TRUE_INTEGRATION_REPORT_20261231.md

*Supersedes v1 single-layer `TOMES_TRUE_INTEGRATION_REPORT_20261231.md` (`02:30Z`), `TOMES_STATUS_REPORT_20261225.md`, `TOMES_SOURCES.tsv` (23 Dec `.tex` baseline), and raw unticked `series_status='other'` counts in `Integration-Results.tsv`.*

---

## 8. Layer 1A — Reconciliation Against Separate Hexagon Papers (`352` Deposits), Unposted Drafts (`112`), and Run Scaffolding

Comparing `Integration-Results.tsv` solely against the 10 Tomes' `.tex` trees overcounts "missing" theorems whenever a result was deliberately spun out into a standalone Hexagon paper (to prevent Tome bloat) or was an intermediate case-splitting working file behind a published paper. Cross-checking all `4,806` unique unintegrated proved clusters against all **`352` of our Hexagon `2611.*`/`2612.*` works** and **`112` distinct unposted local `hexagon_posts` paper drafts** (`Claude Opus 5.5 at effort max` strict formula/shingle match + `Gemini Helium at medium effort` semantic rewording verification + `statement_at` path scaffolding audit) yields the true proved backlog:

| Tome | Unintegrated Proved Clusters (vs Tome `.tex` Only) | In Hexagon Paper **Cited in Target Tome** | In Hexagon Paper **Missing Target-Tome Pull-Through** (`Other`+`Uncited`) | In **Unposted Local Paper Draft** (`DRAFT:*`) | Run-Internal **Working Scaffolding** | **Net Truly Absent Proved Clusters** |
|---|---:|---:|---:|---:|---:|---:|
| **I.A** | `885` | `105` | `11` (`9`+`2`) | `74` | `0` | **`695`** |
| **I.B** | `187` | `37` | `12` (`4`+`8`) | `50` | `0` | **`88`** |
| **II.A** | `636` | `3` | `5` (`1`+`4`) | `28` | `0` | **`600`** |
| **II.B** | `1456` | `134` | `29` (`2`+`27`) | `42` | `0` | **`1251`** |
| **III.A** | `537` | `49` | `16` (`0`+`16`) | `45` | `0` | **`427`** |
| **III.B** | `17` | `0` | `0` (`0`+`0`) | `1` | `0` | **`16`** |
| **IV** | `11` | `0` | `0` (`0`+`0`) | `0` | `0` | **`11`** |
| **V** | `83` | `24` | `0` (`0`+`0`) | `0` | `0` | **`59`** |
| **VI.A** | `219` | `17` | `2` (`0`+`2`) | `1` | `0` | **`199`** |
| **VI.B** | `775` | `6` | `0` (`0`+`0`) | `4` | `419` | **`346`** |
| **ALL 10** | **`4806`** | **`375`** | **`75`** (`16`+`59`) | **`245`** | **`419`** | **`3692`** |

### Key Findings From the Separate-Paper & Pull-Through Audit
1. **`158 / 352` (`44.9%`) of our Hexagon deposits** are currently cited by ID or bibliography title in at least one Tome.
2. **`375` "unintegrated" proved clusters** already stand in standalone Hexagon papers **that are cited in their target Tome** (genuinely spun out and pulled through — no Tome gap).
3. **`419` "unintegrated" proved clusters in Tome `VI.B`** (`FINMON_CP2` intermediate case-enumeration files outside `papers/` and `sections/`) are run-internal working scaffolding behind `2611.01426`, cutting `VI.B`'s true unintegrated proved theorem backlog more than in half (from `775` to **`346`**!).
4. **`75` proved clusters** (and **`36` posted Hexagon papers** total across spin-outs and implication-bearing sibling works) sit on Hexagon **without being cited or pulled through in their target Tome** — meaning the mathematics is already written and published on Hexagon, and the Tome chapter only needs to **cite and pull through** the theorem/consequence!
5. **`245` proved clusters** sit in **`65` unposted local `hexagon_posts` paper drafts** (`E_IIIA_07_LOCAL`, `E_IIIB_05_POINCARE`, `E_IB_07_PUNCTURES`, `E_IB_03_NILPOTENT`, `E_SO_MURMURATIONS`, `E_ALPB_DESCENT`, `E_II_COTE136`, etc.) that are already written as standalone LaTeX papers on disk and need either Hexagon submission + Tome citation or direct chapter absorption.

### Top Posted Hexagon Papers Needing Tome Pull-Through (Spun Out or Implication-Bearing, Currently Uncited in Target Tome)
Full `464`-paper register: `data/TOMES_HEXAGON_PAPERS_AND_DRAFTS_PULLTHROUGH.tsv`.

| Hexagon ID | Target Tome & Node | Matched Items | Title | Implication Tier | What the Tome Gains by Pulling It Through |
|---|---|---:|---|---|---|
| `2612.01940` | **I.B** (`CH45-12`) | `78` | Symmetric-group lattices detect regularity for local algebras of rank at most  | `DIRECT_TOME_THEOREM_OR_SPINOUT` | Answers Grothendieck's induction-ring regularity question for local mixed-characteristic algebras of rank at most f |
| `2611.01439` | **II.B** (`II.B.7`) | `41` | Thakur's descent bound and the minimum field of a geometric isogeny class | `STRENGTHENS_EXTENDS_OR_COUNTEREXAMPLE_FOR_TOME` | Determines the minimum field of definition of a CM abelian variety up to geometric isogeny and disproves Thakur's b |
| `2612.01515` | **I.B** (`CH45-09`) | `30` | Every Borel pair through Kostant's tori in apposition is opposite exactly in t | `DIRECT_TOME_THEOREM_OR_SPINOUT` | Answers Grothendieck's variable-Borel apposition question: every Borel pair is opposite exactly in types A_{p-1} (p |
| `2612.01497` | **III.A** (`CH45-34`) | `21` | Arithmetic classes exhaust the normalizer quotients of spherical point pushing | `DIRECT_TOME_THEOREM_OR_SPINOUT` | Proves grt exhausts the spherical point-pushing normalizer through degree 6 and the elliptic geometric Lie normaliz |
| `2611.01016` | **I.B** (`CH45-09`) | `20` | Every Borel pair through Kostant's tori in apposition is opposite exactly in t | `DIRECT_TOME_THEOREM_OR_SPINOUT` | Answers Grothendieck's variable-Borel apposition question completely, classifying when all Borel pairs through Kost |
| `2612.00003` | **II.B** (`II.B.13`) | `16` | Murre's integral incidence condition admits no autoduality for a generic genus | `DIRECT_TOME_THEOREM_OR_SPINOUT` | Disproves integral autoduality for Murre's incidence correspondence on the generic genus-3 hyperelliptic Jacobian i |
| `2612.00162` | **I.A** (`I.A.6`) | `6` | Stable bundles on simply connected Kähler surfaces have a quadratic discrimina | `FOUNDATIONAL_CROSS_FIELD_BRIDGE_WORTH_CITING` | Proves a quadratic Bogomolov–Gieseker discriminant gap for stable sheaves on simply connected Kähler surfaces, cont |
| `2612.01159` | **VI.A** (`VI.A.6`) | `4` | Arrowwise base change does not imply levelwise base change on Illusie's second | `DIRECT_TOME_THEOREM_OR_SPINOUT` | Refutes Illusie's Prop. VI.6.3.2 on arrowwise-to-levelwise derived base change for the second total topos via a cou |
| `2612.02991` | **II.B** (`II.B.13`) | `2` | Grothendieck's signed incidence divisor polarizes, in every characteristic, th | `DIRECT_TOME_THEOREM_OR_SPINOUT` | Proves Grothendieck's signed incidence divisor polarizes the variable part of generic hyperplane sections in all ch |
| `2612.01949` | **II.B** (`II.B.18`) | `1` | Quartics with one completed cusp realize every divisor class rank from zero to | `STRENGTHENS_EXTENDS_OR_COUNTEREXAMPLE_FOR_TOME` | Realizes every local divisor class rank 0..9 for one completed quartic cusp, refining formal-to-ordinary local Pica |
| `2612.01791` | **I.A** (`I.A.1`) | `1` | Resolution of singularities: the complete proof. Paper 1: Valued fields, subst | `REMOVES_HYPOTHESIS_OR_ANSWERS_OPEN_TOME_PASSAGE` | Provides the maximal valued ambient field, substitution rings, and ground frames underlying positive-characteristic |
| `2612.01324` | **VI.B** (`VI.B.67`) | `1` | Jackowski–Kahn detection distinguishes every nontrivial joint kernel of a fini | `DIRECT_TOME_THEOREM_OR_SPINOUT` | Characterizes when replacing link groups by joint images preserves the homotopy type of Grothendieck's Artin-gluing |
| `2612.00988` | **I.A** (`I.A.8`) | `1` | Bounded derived categories of DG modules need not embed fully faithfully: a ne | `REMOVES_HYPOTHESIS_OR_ANSWERS_OPEN_TOME_PASSAGE` | Refutes Illusie's full-faithfulness question for bounded derived categories of DG modules when positive degrees occ |
| `2612.00470` | **II.A** (`II.A.8`) | `1` | Every finite Artin–Mazur height occurs on an explicit Calabi–Yau hypersurface  | `DIRECT_TOME_THEOREM_OR_SPINOUT` | Realizes every finite Artin–Mazur formal-group height on explicit Calabi–Yau hypersurfaces over each prime field, e |
| `2612.11264` | **II.B** (`CH45-25`) | `0` | Oscillatory integrals do not decay faster than \(\tau^{-n/2}\) at critical poi | `FOUNDATIONAL_CROSS_FIELD_BRIDGE_WORTH_CITING` | Applies the mixed Hodge structure on vanishing cohomology of isolated singularities to prove sharp tau^(-n/2) lower |
| `2612.05055` | **III.B** (`III.B.3`) | `0` | Finite prime sums enclose the leading coefficient of an elliptic L-function un | `FOUNDATIONAL_CROSS_FIELD_BRIDGE_WORTH_CITING` | Supplies an RH-conditional finite-prime-sum certificate for elliptic analytic rank and central leading-coefficient  |
| `2612.04460` | **I.B** (`CH45-15`) | `0` | Reduction detects containment up to a multiple in an abelian subvariety of a s | `STRENGTHENS_EXTENDS_OR_COUNTEREXAMPLE_FOR_TOME` | Proves reduction at closed fibres detects up-to-multiple containment of a section in an abelian subvariety of a sem |
| `2612.02053` | **III.A** (`CH45-41`) | `0` | A rank-two elliptic curve with no new points and a relative p-primary BSD form | `FOUNDATIONAL_CROSS_FIELD_BRIDGE_WORTH_CITING` | Supplies a verified rank-two elliptic curve example of a relative p-primary BSD formula across 167 cyclotomic tower |
| `2612.01514` | **I.B** (`CH45-09`) | `0` | The inner classes of Grothendieck's quadruples for split groups form a union o | `DIRECT_TOME_THEOREM_OR_SPINOUT` | Identifies the integral scheme of inner classes of Grothendieck's Borel quadruples on Kostant tori as a union of cy |
| `2612.01513` | **I.B** (`CH45-09`) | `0` | Coprime factorizations classify symplectic torus pairs in projective appositio | `DIRECT_TOME_THEOREM_OR_SPINOUT` | Classifies symplectic torus pairs in projective apposition by coprime factorizations and resolves Grothendieck's 19 |
| `2612.01512` | **I.B** (`CH45-09`) | `0` | Grothendieck's split normalizer for Kostant's tori in apposition has a power o | `DIRECT_TOME_THEOREM_OR_SPINOUT` | Classifies conjugacy classes of multiplier sections and splitting obstructions for Grothendieck's normalizer of Kos |
| `2612.01511` | **III.A** (`CH45-34`) | `0` | The integral Galois pieces of Grothendieck's signed modular filtration have th | `DIRECT_TOME_THEOREM_OR_SPINOUT` | Identifies the arithmetic graded pieces of Grothendieck's signed modular filtration as free profinite modules of De |
| `2612.01508` | **III.A** (`CH45-35`) | `0` | Three strict translations form an integral basis at Grothendieck's second Ferm | `DIRECT_TOME_THEOREM_OR_SPINOUT` | Shows cusp and elliptic-point translations form an integral basis of the rank-three inner kernel at Grothendieck's  |
| `2612.01507` | **III.A** (`III.A.9`) | `0` | Modular and octahedral lifts on Grothendieck's first Fermat boundary module ha | `DIRECT_TOME_THEOREM_OR_SPINOUT` | Computes sharp maximal central dimensions (9 modular, 7 octahedral) and splitting obstructions on Grothendieck's fi |
| `2612.01326` | **II.B** (`II.B.19`) | `0` | A holomorphic form of degree at least two forces a continuum-dimensional forma | `STRENGTHENS_EXTENDS_OR_COUNTEREXAMPLE_FOR_TOME` | Shows any nonzero holomorphic q-form (q>=2) forces a continuum-dimensional formal K_0 algebraization cokernel over  |

### Top Unposted Local Research Paper Drafts on Disk (`hexagon_posts`) Bearing Directly on the Tomes
| Draft Key | Target Tome & Node | Matched Items | Title | Mathematical Role in Target Tome |
|---|---|---:|---|---|
| `DRAFT:E_IIIC_03_GENUS` | **I.B** (`CH45-14`) | `213` | Genus bounds for Kweon's Picard restriction question | Establishes strict genus and adjoint-system obstructions to nontrivial order-p Picard restriction kernels on hyperp |
| `DRAFT:E_HODGE_BOUND` | **II.B** (`CH45-19`) | `120` | The Hodge conjecture for abelian varieties as a uniform bound over finite fiel | Reformulates the Hodge conjecture for abelian varieties as a uniform degree bound at good reductions of CM points,  |
| `DRAFT:E_IIIA_07_LOCAL` | **II.B** (`II.B.18`) | `90` | Grothendieck's local Lefschetz conjectures\newline for algebraic cycles | Proves rational 1-cycle vanishing, char-p restriction kernels, and smooth-cone top-cycle vanishing for Grothendieck |
| `DRAFT:E_IB_05_LEGENDRE` | **III.B** (`III.B.8`) | `67` | Recognizing Selmer sections of the thrice-punctured line, after Stix | Proves density-one integrality and finite elliptic-realization tests recognizing Selmer sections of P^1\{0,1,infty} |
| `DRAFT:E_ALPB_APPOSITION` | **I.B** (`CH45-09`) | `53` | Grothendieck's questions on Kostant's tori in apposition | Answers Grothendieck's questions to Kostant on tori in apposition, proving the fiber-product normalizer formula and |
| `DRAFT:E_IIIB_05_POINCARE` | **I.B** (`CH45-11`) | `44` | Denominators and exact radii of Poincare splittings on Honda formal groups, af | Determines exact denominators and convergence radii of Poincaré biextension splittings on Honda formal groups via d |
| `DRAFT:E_IB_07_PUNCTURES` | **III.B** (`III.B.12`) | `37` | Finite puncture tests for Grothendieck's section problem, after Schinzel and S | Determines common radical-fibre abelian fields and finite puncture-adjunction tests with local constancy at odd pla |
| `DRAFT:E_IB_03_NILPOTENT` | **III.B** (`III.B.10`) | `26` | Unbounded integral obstructions in Grothendieck's tripod section problem After | Constructs nilpotent tripod sections with unbounded Bernoulli-order integral obstructions via McCallum–Sharifi, dir |
| `DRAFT:E_SO_MURMURATIONS` | **III.B** (`III.B.17`) | `25` | Frobenius trace murmurations on prime lines in the quartic and cubic twist fam | Computes Gaussian and Eisenstein prime-line murmuration profiles for quartic and cubic CM twist families with power |
| `DRAFT:E_ALPB_DESCENT` | **II.B** (`CH45-17`) | `25` | Descent multiplicities for Honda--Tate isogeny classes and abelian motives | Determines the full descent multiplicity monoid of geometric simple Honda–Tate abelian motives over finite fields v |
| `DRAFT:E_IB_08_CUBIC` | **III.B** (`III.B.30`) | `23` | Class-three sections of the punctured Fermat cubic without class-four lifts, a | Constructs a rank-24 family of class-3 sections of the punctured Fermat cubic obstructed at class 4 modulo 3, sharp |
| `DRAFT:E_IIIA_08_CHOW` | **II.B** (`II.B.3`) | `21` | Finite tests for Grothendieck's\protect point-and-diagonal Chow relations | Reduces lifting all rational point-and-diagonal cohomology relations to Chow groups to a computable finite power bo |
| `DRAFT:E_II_COTE136` | **II.A** (`II.A.18`) | `20` | Grothendieck's conjectures on divided-power de Rham theories | Separates strict from simplicial-homotopy equalization of divided-power de Rham theories and identifies integral de |
| `DRAFT:E_IIID_19_EQUIVARIANT` | **I.A** (`I.A.10`) | `20` | The derived Hom comparison in Illusie's equivariant diagram cohomology [0.6em] | Proves both simplicial-topos nerves preserve derived Hom without flatness or two-sided base change, strengthening e |
| `DRAFT:E_IB_06_ORDINARY` | **III.B** (`III.B.9`) | `16` | Ordinary local points and finite quotient tests for Grothendieck's section con | Constructs ordinary completed unit pairs surviving arbitrary finite quotients of P^1\{0,1,infty} with zero-density  |
| `DRAFT:A6_PI1` | **I.A** (`I.A.11`) | `16` | Finite generation of the etale fundamental group of open varieties in characte | Settles Grothendieck's Montpellier original-boundary finite-generation question for projective compactifications an |
| `DRAFT:E_II_SMALLMONOIDS` | **VI.B** (`VI.B.13`) | `15` | Finite monoids of least order modelling $S^2\vee S^4$ and small spheres, and l | Determines minimal monoid orders for S^2 vee S^4 and small spheres and proves linear order bounds 2k+1 and 4n+5 for |
| `DRAFT:E_IB_01_FERMAT_v4b` | **III.B** (`III.B.27`) | `15` | E_IB_01_FERMAT_v4b_20261217 | Proves global cuspidality of all Selmer sections on punctured Fermat curves over Q via Steklov's method and Stoll's |
| `DRAFT:E_IIID_22_COFINITE` | **I.A** (`I.A.4`) | `14` | Failure of quotient stability for Hom-cofinite modules, after Grothendieck [0. | Completes Grothendieck's SGA 4 counterexample to quotient stability of Hom-cofinite modules without Noetherian hypo |
| `DRAFT:E_IB_09_FINFERMAT` | **III.B** (`III.B.5`) | `14` | Fermat boundary sections over finite fields: separation and class-three collap | Separates coordinate-line sections on Fermat curves over finite fields via Pál's theorem while proving class-3 coll |

---

## 9. Layer 1B — Transcription `Notes.tsv` (`5,411` Files) & `SweepUnits.tsv` (`21,952` Units) Audit

During the Montpellier manuscript transcription, large quantities of notes were recorded and subsequently organized by Claude's horizontal and vertical sweeps:
1. **`Series/Notes.tsv` (`5,411` files, `0` orphan files unaccounted for):**
   - `629` note files are tracked directly in `Navigator/Integration-Notes.tsv` (`3,738` draft-integration rows),
   - `130` note files link directly to indexed dossier records in `ENTRIES.tsv`, and
   - `4,652` note files were absorbed into `Series/SweepUnits.tsv` (`21,952` sweep units).
2. **`Series/SweepUnits.tsv` (`21,952` units):**
   - `320` units already carry explicit `Master`/book IDs in `Integration-Results.tsv`,
   - `6,218` units are diplomatic/OCR reading doubts,
   - `13,708` units are expository/context sweep summaries, and
   - **`1,706` unlinked theorem/proof/conjecture-bearing sweep units** (grouped into **`597` file-topic groups**) lacked an `ENTRIES.tsv` link. Classifying all `597` groups on `Gemini Helium at medium effort` (`0` missing IDs) yields:
     - **`68` groups (`THEOREM_OR_COUNTEREXAMPLE_NEEDS_INTEGRATION`)**: explicit proved propositions, refutations, or counterexamples recorded during sweeps that were never promoted to a research run or Tome chapter;
     - **`447` groups (`CONJECTURE_OR_PROBLEM_LEAD_FOR_TOME`)**: substantive open manuscript statements and repair problems mapped to their exact `365`-node Tome chapters;
     - **`82` groups (`EXPOSITORY_OR_DIPLOMATIC_CONTEXT_ONLY`)**: empty-snippet or purely administrative headers.

### Representative Unlinked Sweep Theorems & Counterexamples (`THEOREM_OR_COUNTEREXAMPLE_NEEDS_INTEGRATION`)
Full table: `data/TOMES_NOTES_SWEEPS_AND_SIBLING_IMPLICATIONS.tsv`.

| Sweep Group ID | Archive Cotes | Target Tome & Node | Mathematical Theorem / Counterexample Found in Sweep |
|---|---|---|---|
| `SWEEP:MPL_105#8` | `105` | **VI.B** (`VI.B.24`) | Flags overstrong reverse-excision and homology-only claims, factorization smallness hypothesis, Lawvere-object obligation, and Rel |
| `SWEEP:MPL_106+107#1` | `106|107` | **VI.A** (`VI.A.21`) | Contains telescope counterexample verification, replacement/cancellation criteria, separate surjectivity proof, and exact rectific |
| `SWEEP:MPL_108+112+113+114+115#60` | `108|112|113|114|115` | **VI.A** (`VI.A.15`) | Multiple explicit counterexamples (finite-rank, cube obstruction under Loc4, exponent independence, additive extension) and exact  |
| `SWEEP:MPL_116+117#3` | `116|117` | **VI.A** (`VI.A.15`) | Records Miller's cohomological bound theorem, failure of XII Theorem 2 for W_infty, Isbell-Mitchell Thm 3 notice, and 1983 Relativ |
| `SWEEP:MPL_118#3` | `118` | **VI.A** (`VI.A.16`) | Applies infinite-products counterexample, completes cross-Hom proof for open-closed square, and checks aspherical- and presheaf-fi |
| `SWEEP:MPL_11_002-042#3` | `11` | **II.B** (`II.B.16`) | Exact inverse-map calculation, lowering-operator rescaling, local cancellation in faithful-rep proof, plus Tits-centre conjecture  |
| `SWEEP:MPL_11_043-058+56#1` | `11|56` | **II.B** (`II.B.16`) | Exact proof of sorted-weight cone calculation, exact cokernel for factor of two, Oda comparison for cote 54, and maximality equiva |
| `SWEEP:MPL_121_001-048#4` | `121` | **V** (`CH45-01`) | Strictness proof, Propositions A-D with corollaries/diagrams, and comparison question between Grothendieck's tame theories and Shi |
| `SWEEP:MPL_121_049-073+153+155#6` | `121|153|155` | **V** (`CH45-01`) | Graph proof of effective epimorphisms, finite closed-cover descent by graph unions, stronger joint PL theorem, and inseparability  |
| `SWEEP:MPL_12_099-149#22` | `12` | **II.B** (`CH45-25`) | Elliptic-curve counterexample to Cor 5.4 level bound, SNC counterexample to type bound, weight obstructions, and one-prime indepen |
| `SWEEP:MPL_12_150-168+15_002-033#1` | `12` | **II.B** (`CH45-17`) | Tate counterexample to effective internal Hom preservation, real non-neutrality obstruction over F_p, and weight-zero valuation de |
| `SWEEP:MPL_133#2` | `133` | **II.A** (`II.A.14`) | Counterexample to factoring through exact K0, equivariant obstruction at 2, and multiple counterexamples/obstructions on split vs  |
| `SWEEP:MPL_136_002-046#8` | `136` | **II.A** (`II.A.15`) | Prime-local route for tail-rigidity theorem, refutation of Hua's explanatory equality on coefficient alternation, and Kunneth/Ext  |
| `SWEEP:MPL_136_047-094#4` | `136` | **II.A** (`II.A.16`) | Counterexample to arbitrary-presheaf reading of flagged step, commutative-cochain obstruction hypotheses, and comparison-cube proo |
| `SWEEP:MPL_136_235-281#7` | `136` | **II.A** (`II.A.17`) | Exact ideal formula at 2, non-left-exactness counterexample, uniform binomial-rigidity proof, and elementwise-negligibility extens |
| `SWEEP:MPL_136_282-327#6` | `136` | **II.A** (`II.A.16`) | Prop 1 universal construction from simplices, functorial commutativity obstruction, and nonzero-degree obstruction for split holom |
| `SWEEP:MPL_137_002-044#6` | `137` | **II.A** (`II.A.1`) | Additive proof of tensor-product closure, explicitly false nonlinear stability extension, direct divided-square obstruction, and L |
| `SWEEP:MPL_137_045-086#3` | `137` | **II.A** (`II.A.1`) | Direct proof of restricted filtered bridge, tensor-unit proof under stronger assumptions, factorization route, and withdrawn proof |

---

## 10. Layer 2A — Complete Audit of Our AI-Integrated Stacks & Algebraic Geometry Corpora (`12,468` Dec-7 AG Reference + `24,315` Dec-3 Results Stack)

Two distinct Stacks-format algebraic geometry repositories hold general AG extensions and EGA/SGA/FGA/archive theorems that were only partially indexed into `Integration-Results.tsv`:

### A. December 3 Results Stack (`stacks_format_library/results_stack_repo`: `92` Chapters, `24,315` Results)
- **Part I (`67` Stacks Project Addition chapters, `0` results anchored to Stacks Project tags):** `0` already in the Tomes, `0` in separate Hexagon papers, `0` in the Tome unintegrated queue, and **`0` proved results outside the Tome queue** (such as `SPLIT_ZERO_AFTER_FGJM` Hecke-word descent anchored to `stacks:00DX`, all audited in Layer 2B).
- **Part II (`25` Subject-Area chapters, `24,317` results):** `6,305` already in the Tomes, `517` in separate Hexagon papers, `6,685` in the Tome unintegrated queue.

### B. December 7 Full AI-Integrated AG Reference (`stacks_edition_build_20261207/cut/extensions`: `82` Chapters, `12,468` Proved Results, `11,650` `"ours"`)
Because `7,846` (`62.9%`) of the `12,468` proved theorems in the Dec-7 AG Reference had **no `index_eid` in `ENTRIES.tsv`**, they were completely invisible to `Integration-Results.tsv`. Strict matching against all 10 Tomes (`Claude Opus 5.5 at effort max`) and all 842 `hexagon_posts` folders (`Gemini 4 Carbon at high effort`), followed by per-theorem reading of every single one of the **`7,481` unresolved proved theorems** across `89` packets (`Gemini Helium at medium effort`, `0` missing IDs), establishes the complete `12,468 / 12,468` (`100.0%`) disposition:

| Final Disposition of All `12,468` Proved Results in Dec-7 AG Reference | Theorem Count | Share | Action Needed |
|---|---:|---:|---|
| `ALREADY_IN_TOME` (verified in Dec 30 Tome `.tex` / drafts) | `3,365` | `27.0%` | Already in Tome |
| `IN_SEPARATE_PAPER_CITED_IN_TOMES` | `717` | `5.8%` | Already on Hexagon & cited in Tomes |
| `IN_SEPARATE_PAPER_NEEDS_PULL_THROUGH` | `38` | `0.3%` | Cite & pull through existing Hexagon paper |
| `IN_SEPARATE_PAPER_UNPOSTED_DRAFT` | `471` | `3.8%` | Post local paper draft & cite in Tome |
| `PARTIAL_IN_TOME_NEEDS_COMPLETION` | `152` | `1.2%` | Complete partial Tome treatment |
| **`INTEGRATE_INTO_TOME`** (direct Grothendieck/Tome theorem missing from Tome & papers) | **`2,203`** | **`17.7%`** | **Integrate directly into target Tome chapter** |
| **`PACKAGE_AS_HEXAGON_PAPER_AND_CITE_IN_TOME`** (uncited AG theorem of ours bearing on Tome) | **`2,454`** | **`19.7%`** | **Package into standalone Hexagon paper & cite in Tome** |
| **`CITE_AS_STACKS_EXTENSION_IN_TOME`** (technical Stacks-tag machinery useful to Tome) | **`1,457`** | **`11.7%`** | **Keep in AI-integrated Stacks edition & cite from Tome** |
| `GENERAL_STACKS_EXTENSION_NO_TOME_NEEDED` | `1,367` | `11.0%` | Standalone Stacks Reference extension (orthogonal to Tomes) |
| `KNOWN_LITERATURE_BACKGROUND_LEMMA` (`origin="known"`) | `244` | `2.0%` | Standard literature lemma |
| **TOTAL PROVED RESULTS IN DEC-7 AG REFERENCE** | **`12,468`** | **`100.0%`** | `data/TOMES_AG_REFERENCE_12468_DECISIONS.tsv` |

### Top 25 Candidate Standalone Hexagon Papers From Our Uncited `12,468` AG Reference Blob
Full ranked cluster list: `data/TOMES_AG_REFERENCE_HEXAGON_PAPER_CANDIDATES.tsv`. Packaging these coherent archive clusters as standalone Hexagon deposits allows the Tomes (`II.B`, `III.A`, `III.B`, `VI.B`, `II.A`, `I.B`, `I.A`) to cite and build on `2,454` proved AG theorems without bloating the Tome volumes:

| Rank | Source Archive | Package as Paper (Thms) | Integrate in Tome (Thms) | Primary AG Reference Chapters | Target Tomes | Top Target `365`-Nodes | Suggested Paper Topic Slugs | Sample Theorem & Tome Implication |
|---:|---|---:|---:|---|---|---|---|---|
| 1 | `HodgeDivisionAReturns` | **`198`** | `2` | `moduli-curves-additions`(189), `curves-additions`(8), `algebra-additions`(3) | **II.B**(200) | `CH45-19`(182), `II.B.15`(14), `CH45-25`(2) | `weil-sixfold-cover-sources`, `weil-sixfold-tensor`, `weil-sixfold-alternating` | algebra-additions:lemma-sf-e842a: Invertibility criterion from a socle pair in a local complex Artinian algebr |
| 2 | `IntegralModularEnvelopes2026` | **`69`** | `7` | `groupoids-additions`(52), `topology-additions`(21), `brauer-additions`(1) | **III.A**(73), **I.B**(3) | `CH45-35`(72), `CH45-09`(3), `III.A.13`(1) | `integral-modular-envelopes`, `mu2-central-extensions`, `dicyclic-galois-lifts` | brauer-additions:theorem-vol-i-a-tower-papers-thm-lm1-constant-dicyclic-lifts: Characterizes quadratic fields  |
| 3 | `HodgeMeetsOurAG2026` | **`68`** | `1` | `weil-additions`(45), `groupoids-additions`(22), `crystalline-additions`(2) | **II.B**(69) | `II.B.15`(17), `II.B.16`(15), `CH45-23`(8) | `primitive-incidence-hodge`, `abelian-odd-incidence-cycles`, `threefold-primitive-abelian-factors` | crystalline-additions:lemma-hodge-meets-our-ag-basicsteps: Filtered crystalline–de Rham comparison steps for a |
| 4 | `HopfBalancedMinors2026` | **`65`** | `29` | `simplicial-additions`(56), `cohomology-additions`(18), `sites-cohomology-additions`(12) | **VI.B**(94) | `VI.B.13`(47), `VI.B.15`(41), `VI.B.65`(3) | `monoid-balanced-minor-divisibility`, `hopf-balanced-minors`, `monoid-balanced-minors` | algebra-additions:proposition-hopf-minors-cochain: Represents H^2(BM) via balanced pairings on a rectangular-b |
| 5 | `GhostsBSDRunBSelmer2026` | **`64`** | `3` | `groupoids-additions`(45), `etale-cohomology-additions`(22) | **III.B**(66), **II.B**(1) | `III.B.21`(23), `III.B.22`(17), `III.B.25`(13) | `cubic-isogeny-ct-pairings`, `cubic-selmer-rank2-bases`, `cubic-twist-selmer-density` | etale-cohomology-additions:proposition-ghosts-and-bsd-runb-brauer-distinction: Distinguishes Brauer invariants |
| 6 | `HodgeEffectiveArchive` | **`60`** | `18` | `moduli-curves-additions`(24), `equiv-additions`(19), `weil-additions`(10) | **II.B**(78) | `CH45-19`(63), `II.B.15`(4), `II.B.3`(3) | `weil-class-semiregularity`, `weil-eightfold-cover-obstructions`, `gaussian-eightfold-obstructions` | algebraization-additions:lemma-cor-formal-perfect-analytic-jet: Formal perfect analytic jet lift for Dolbeault |
| 7 | `CristauxWildTorsionIndex2026` | **`50`** | `0` | `crystalline-additions`(50) | **II.A**(50) | `II.A.6`(50) | `wild-torsion-index-bounds`, `wild-torsion-index-shift`, `wild-ramification-torsion-index` | crystalline-additions:lemma-cristaux-finish-adaptive-quotient-index-upper-bound: Adaptive quotient index upper |
| 8 | `LocalLefschetzExpanded2026` | **`42`** | `24` | `chow-additions`(62), `spaces-perfect-additions`(3), `weil-additions`(1) | **II.B**(66) | `II.B.20`(14), `II.B.21`(14), `II.B.19`(12) | `local-lefschetz-cycle-restriction`, `local-lefschetz-cones`, `local-lefschetz-torsion` | chow-additions:lemma-vol-iii-a-motives-papers-cor-local-all-abelian-deformations: Handles abelian-variety defo |
| 9 | `SA17Archive` | **`39`** | `118` | `algebra-additions`(46), `examples-stacks-additions`(28), `etale-cohomology-additions`(24) | **II.A**(91), **I.B**(52), **I.A**(8) | `II.A.14`(61), `CH45-12`(50), `II.A.5`(21) | `split-wg-orthogonal-lambda`, `sa17-cyclotomic-c3-lattices`, `symmetric-group-induction-ring` | algebra-additions:lemma-research-sa17-allrings-injectivity: Injectivity of theta_R: Z[h_1,...]->R_R(S_*) direc |
| 10 | `DividedInvariant2026` | **`37`** | `0` | `crystalline-additions`(33), `coherent-additions`(3), `groupoids-additions`(1) | **I.B**(34), **II.B**(2), **III.A**(1) | `I.B.2`(18), `I.B.1`(12), `CH45-11`(3) | `cyclic-display-bounds`, `katz-invariant-derivatives`, `invariant-derivative-bounds` | coherent-additions:theorem-dp-mult-dp60: Divided-invariant Poincare bundle theorem on the Q(zeta_7)-CM Jacobia |
| 11 | `PicardRestrictionGenus2026` | **`35`** | `0` | `pic-additions`(35) | **I.B**(35) | `CH45-14`(35) | `picard-restriction-genus`, `picard-restriction-charp` | pic-additions:lemma-vol-iii-c-picard-papers-corollary-p3-albanese-curve-excess: Bounds Albanese curve excess f |
| 12 | `ResearchSa12Archive` | **`34`** | `104` | `pione-additions`(54), `etale-cohomology-additions`(25), `resolve-additions`(16) | **I.A**(132), **I.B**(5), **II.A**(1) | `I.A.11`(63), `I.A.3`(45), `CH45-45`(7) | `etale-cohomological-dimension`, `surface-algebraization-char-p`, `tame-surface-representations` | algebra-additions:proposition-d-scaled-separable-action-newton: Newton lifting for scaled-separable projective |
| 13 | `AxesCompleteIntersectionReview2026` | **`33`** | `1` | `weil-additions`(23), `crystalline-additions`(6), `chow-additions`(5) | **II.B**(34) | `II.B.15`(28), `CH45-23`(4), `II.B.14`(1) | `pencil-axes-complete-intersection`, `pencil-axes-complete-intersections`, `axes-complete-intersection` | chow-additions:lemma-vol-iii-a-motives-papers-cor-axes-unrestricted-markings: Removes marking restrictions for |
| 14 | `TotalAsphericityExactColimits2026` | **`32`** | `5` | `categories-additions`(25), `simplicial-additions`(10), `etale-cohomology-additions`(1) | **VI.B**(37) | `VI.B.2`(18), `VI.B.5`(6), `VI.B.4`(3) | `total-asphericity-exact-colimits`, `exact-colimit-profiles`, `ramsey-exact-colimits` | categories-additions:lemma-vol-ii-homotopy-cor-col-prescribed-profile: Realizes every subset E of Spec Z as th |
| 15 | `GRHNight2026` | **`32`** | `0` | `groupoids-additions`(15), `weil-additions`(9), `algebra-additions`(4) | **II.B**(16), **III.A**(7), **I.B**(5) | `II.B.4`(13), `III.A.8`(7), `I.B.1`(4) | `frobenius-degree-chow-projectors`, `cm-formal-group-bounds`, `formal-group-invariant-derivatives` | algebra-additions:proposition-grh-night-ag-fg-exp: Formal exponential estimate for height-h 1-d formal group o |
| 16 | `FiniteFieldGerbeDecember2026` | **`31`** | `0` | `stacks-additions`(22), `brauer-additions`(9) | **II.B**(31) | `CH45-18`(31) | `finite-field-motivic-gerbe` | brauer-additions:theorem-vol-iii-a-motives-papers-thm-gerbe-all-weights-uniform: Exhibits uniform CM coefficie |
| 17 | `IntegralWeilAbelian2026` | **`31`** | `0` | `relative-cycles-additions`(17), `groupoids-additions`(8), `weil-additions`(3) | **II.B**(31) | `CH45-19`(29), `CH45-20`(2) | `integral-weil-hodge-classes`, `integral-weil-classes`, `integral-weil-abelian` | etale-cohomology-additions:proposition-ser-hodge-abelian-papers-prop-w-schoen-homogeneous-index: Computes homo |
| 18 | `GhostsArchive` | **`29`** | `1` | `chow-additions`(25), `weil-additions`(3), `coherent-additions`(1) | **II.B**(29), **II.A**(1) | `CH45-19`(24), `CH45-23`(4), `II.A.5`(1) | `eisenstein-weil-cycles`, `eisenstein-weil-fourfold-bounds`, `arithmetic-cycle-specialization` | chow-additions:lemma-ghosts-p08: Constructs explicit Weil-plane cycle data on the Eisenstein abelian fourfold  |
| 19 | `FinMonArchive` | **`28`** | `109` | `simplicial-additions`(77), `topology-additions`(41), `homology-additions`(12) | **VI.B**(137) | `VI.B.23`(53), `VI.B.21`(14), `VI.B.13`(12) | `finite-category-cp2-models`, `three-object-category-bounds`, `finite-monoid-cp2-obstructions` | categories-additions:lemma-f-type-contraction: Refines Grothendieck's derivators type contraction via categori |
| 20 | `DescentesLattices2026` | **`27`** | `3` | `algebra-additions`(24), `derived-additions`(6) | **I.B**(30) | `CH45-12`(30) | `integral-lattice-generic-kernels`, `integral-lattice-k0-kernels`, `factorial-quadric-lattices` | algebra-additions:lemma-descentes-lattices-dyadic-inflated: Induction-ring map Phi_B from symmetric functions  |
| 21 | `PicardRestrictionBoundary2026` | **`25`** | `0` | `pic-additions`(25) | **I.B**(25) | `CH45-14`(25) | `picard-restriction-charp`, `picard-restriction-boundary` | pic-additions:lemma-vol-iii-c-picard-characteristic-three-rational-residual: Analyzes the char-3 rational resi |
| 22 | `PDTheoryComparisons2026` | **`24`** | `0` | `dpa-additions`(14), `simplicial-additions`(10) | **II.A**(24) | `II.A.15`(14), `II.A.17`(10) | `admissible-pd-theory-comparisons`, `pd-theory-comparisons` | dpa-additions:lemma-ser-alpoge-ii-l-functions-lem-pd-local-path: Local path lemma for admissible simplicial st |
| 23 | `EtaleReconstructionRankTwo2026` | **`23`** | `6` | `etale-cohomology-additions`(29) | **III.B**(29) | `III.B.6`(25), `III.B.4`(4) | `etale-topos-reconstruction`, `etale-reconstruction-rank-two`, `wild-inertia-kummer` | etale-cohomology-additions:lemma-longue-marche-anabelian-algebraicdescent: Descends pinned étale-topos reconst |
| 24 | `HeckeDivArchive` | **`23`** | `0` | `chow-additions`(19), `weil-additions`(3), `relative-cycles-additions`(1) | **II.B**(23) | `CH45-19`(20), `CH45-20`(2), `CH45-28`(1) | `weil-cycle-degree-bounds`, `uniform-hodge-cycle-bounds`, `eisenstein-weil-cycles` | chow-additions:proposition-m10b: Gives explicit multiplier and degree bounds for integral effective cycles rep |
| 25 | `GhostsBSDFrickeRunB2026` | **`21`** | `1` | `groupoids-additions`(21), `curves-additions`(1) | **III.B**(22) | `III.B.18`(22) | `fricke-twists-rational-points`, `fricke-twists-bsd`, `hyperelliptic-small-torsion` | curves-additions:lemma-ghosts-and-bsd-runb-small-torsion: Rules out nontrivial torsion order <= g for [P-iota( |

---

## 11. Layer 2B — Cross-Field & General Mathematical Results With Direct Implications for the Tomes

Evaluating all `1,540` cross-corpus items (`Gemini 4 Neon at medium effort`, `0` missing IDs) across our sibling research programs — **Operator Algebras & Connes/Bost–Connes**, **PDE & Distributions / Nuclear Kernels / Oscillatory Integrals**, **Six-Sphere ($S^6$)**, **$L$-Functions & Split-Zero / Alpöge**, **Positive-Characteristic Resolution of Singularities**, **GCT / GIT**, **Homotopy & Categories**, and excluded `ENTRIES.tsv` dossiers — separates **`468` genuinely orthogonal sibling items** (`NO_TOME_ACTION_NEEDED`) from **`1,072` items with concrete mathematical implications for the Tomes** (`491` direct Tome/spin-out items, **`86` items that remove a hypothesis or answer an open Tome passage**, **`368` items that strengthen/extend or supply a counterexample for a Tome chapter**, and **`127` foundational cross-field bridges worth citing**):

| Item ID | Sibling Field / Run | Implication Tier | Target Tome & Node | Recommended Action | Concrete Mathematical Implication for the Tome Chapter |
|---|---|---|---|---|---|
| `EXCL_ENTRY:E:OBJ_H037:source-blr1990` | `OBJ_H037` | `FOUNDATIONAL_CROSS_FIELD_BRIDGE_WORTH_CITING` | **I.B** (`CH45-15`) | `INTEGRATE_DIRECTLY_IN_TOME_OR_STACKS` | External literature reference in OBJ_H037 (BLR 7.1 Thm 5, 7.5, 10.1 Prop 4) for Néron models, prolongation, and abelian-schem |
| `EXCL_ENTRY:E:OBJ_H037:source-brionhom` | `OBJ_H037` | `FOUNDATIONAL_CROSS_FIELD_BRIDGE_WORTH_CITING` | **I.B** (`CH45-09`) | `INTEGRATE_DIRECTLY_IN_TOME_OR_STACKS` | External literature reference in OBJ_H037 (Brion) for representability and rigidity of Hom-schemes between algebraic group sc |
| `EXCL_ENTRY:E:R93_SOURCE:R93_Alberca201` | `R93_SOURCE` | `STRENGTHENS_EXTENDS_OR_COUNTEREXAMPLE_FOR_TOME` | **II.A** (`II.A.11`) | `INTEGRATE_DIRECTLY_IN_TOME_OR_STACKS` | Flags the characteristic-not-two obstruction for Lie-algebraic structures underlying projective-connection arguments in II.A. |
| `EXCL_ENTRY:E:R93_SOURCE:R93_Andre2004` | `R93_SOURCE` | `REMOVES_HYPOTHESIS_OR_ANSWERS_OPEN_TOME_PASSAGE` | **II.A** (`II.A.11`) | `INTEGRATE_DIRECTLY_IN_TOME_OR_STACKS` | Establishes the rank-one and solvable cases (4.3.5–4.3.6) of the Grothendieck–Katz p-curvature conjecture for connection disc |
| `EXCL_ENTRY:E:RESEARCH_SA22:A1-Earle-Ma` | `RESEARCH_SA22` | `STRENGTHENS_EXTENDS_OR_COUNTEREXAMPLE_FOR_TOME` | **V** (`CH45-05`) | `INTEGRATE_DIRECTLY_IN_TOME_OR_STACKS` | Supplies the explicit Earle–Marden holomorphic plumbing coordinate identification to align surface-sewing charts with Teichmü |
| `EXCL_ENTRY:E:RESEARCH_SA22:A1-Earle-Si` | `RESEARCH_SA22` | `STRENGTHENS_EXTENDS_OR_COUNTEREXAMPLE_FOR_TOME` | **IV** (`IV.34`) | `INTEGRATE_DIRECTLY_IN_TOME_OR_STACKS` | Identifies zw=t plumbing with analytic boundary welding and normal tensor t d_z tensor d_w for sewing domains in IV.34. |
| `EXCL_ENTRY:E:RESEARCH_SA22_run2:A:Birm` | `RESEARCH_SA22_run2` | `STRENGTHENS_EXTENDS_OR_COUNTEREXAMPLE_FOR_TOME` | **III.A** (`CH45-31`) | `INTEGRATE_DIRECTLY_IN_TOME_OR_STACKS` | Records the exact chi(S)<0 hypothesis and closed-torus exception for the Birman point-pushing sequence in the Teichmuller tow |
| `EXCL_ENTRY:E:RESEARCH_SA22_run2:A:Earl` | `RESEARCH_SA22_run2` | `STRENGTHENS_EXTENDS_OR_COUNTEREXAMPLE_FOR_TOME` | **V** (`CH45-05`) | `INTEGRATE_DIRECTLY_IN_TOME_OR_STACKS` | Identifies the local Earle-Marden plumbing and Hubbard-Koch marked deformation germs modulo Dehn twists near nodal surfaces. |
| `EXCL_ENTRY:E:SA32:C-SRC-DwyerKan1980Ca` | `SA32` | `STRENGTHENS_EXTENDS_OR_COUNTEREXAMPLE_FOR_TOME` | **VI.B** (`VI.B.51`) | `INTEGRATE_DIRECTLY_IN_TOME_OR_STACKS` | Cite Dwyer–Kan 1980 (§2.1, Prop 3.1, §4.1) for simplicial localization calculations underlying canonical comparison of replac |
| `EXCL_ENTRY:E:SA32:C-SRC-GabrielZisman1` | `SA32` | `STRENGTHENS_EXTENDS_OR_COUNTEREXAMPLE_FOR_TOME` | **VI.B** (`VI.B.63`) | `INTEGRATE_DIRECTLY_IN_TOME_OR_STACKS` | Cite Gabriel–Zisman 1967 (I.1.1–1.2) for calculus-of-fractions criteria governing when factorizations survive localization in |
| `EXCL_ENTRY:E:STACKS_EXT_01:remark-deri` | `STACKS_EXT_01` | `STRENGTHENS_EXTENDS_OR_COUNTEREXAMPLE_FOR_TOME` | **II.A** (`II.A.2`) | `INTEGRATE_DIRECTLY_IN_TOME_OR_STACKS` | Bridges infinitesimal crystals to compatible derived data on the formal diagonal nerve via Jiang's theorem and derived comple |
| `EXCL_ENTRY:E:STACKS_EXT_01:remark-nilp` | `STACKS_EXT_01` | `STRENGTHENS_EXTENDS_OR_COUNTEREXAMPLE_FOR_TOME` | **II.A** (`II.A.2`) | `INTEGRATE_DIRECTLY_IN_TOME_OR_STACKS` | Removes boundedness and finiteness hypotheses on nilpotent ideals when comparing derived and ordinary infinitesimal crystals. |
| `EXCL_ENTRY:E:STACKS_EXT_01_LIBRARY:Ben` | `STACKS_EXT_01_LIBRARY` | `STRENGTHENS_EXTENDS_OR_COUNTEREXAMPLE_FOR_TOME` | **II.A** (`II.A.2`) | `INTEGRATE_DIRECTLY_IN_TOME_OR_STACKS` | Gives the first descent comparison for infinitesimal crystals and stratifications along singular morphisms in Ben-Zvi–Nevins. |
| `EXCL_ENTRY:E:STACKS_EXT_01_LIBRARY:Ben` | `STACKS_EXT_01_LIBRARY` | `STRENGTHENS_EXTENDS_OR_COUNTEREXAMPLE_FOR_TOME` | **II.A** (`II.A.2`) | `INTEGRATE_DIRECTLY_IN_TOME_OR_STACKS` | Gives the complementary descent statement for stratified modules and differential operators in Ben-Zvi–Nevins Prop 2.11(2). |
| `EXCL_NS:HUA_FINDINGS` | `HUA_FINDINGS` | `STRENGTHENS_EXTENDS_OR_COUNTEREXAMPLE_FOR_TOME` | **IV** (`IV.4`) | `INTEGRATE_DIRECTLY_IN_TOME_OR_STACKS` | External findings register on cote 85 PGL2 moduli and a refuted D_infty claim; independently verify for Tome IV.4 and cite on |
| `EXCL_NS:HUA_FINITE_EQ_2611.01019v1` | `HUA_FINITE_EQ_2611.01019` | `STRENGTHENS_EXTENDS_OR_COUNTEREXAMPLE_FOR_TOME` | **I.A** (`I.A.5`) | `ALREADY_ON_HEXAGON_NEEDS_PULL_THROUGH_IN_TOME` | Hua (2611.01019v1) constructs a dim-15 (16 in char 2) local Artin algebra with non-effective finite closed equivalence relati |
| `EXCL_NS:HUA_HEXAGON_2611.00125v3` | `HUA_HEXAGON_2611.00125v3` | `STRENGTHENS_EXTENDS_OR_COUNTEREXAMPLE_FOR_TOME` | **V** (`V.9`) | `ALREADY_ON_HEXAGON_NEEDS_PULL_THROUGH_IN_TOME` | Hua (2611.00125v3, §85) gives sharp counterexamples showing both hypotheses in the lower-set order-map lemma are necessary; c |
| `EXCL_NS:REF_DOSSIER_COMBINATORIAL_2` | `REF_DOSSIER_COMBINATORIA` | `STRENGTHENS_EXTENDS_OR_COUNTEREXAMPLE_FOR_TOME` | **IV** (`IV.4`) | `INTEGRATE_DIRECTLY_IN_TOME_OR_STACKS` | Reference audit of 211 modern citations (Beauville, Faber, Nakamoto, Cotner) for cote 85 PGL2/combinatorial claims; incorpora |
| `SIBLING_RUN:ALP_CONNES` | `ALP_CONNES` | `FOUNDATIONAL_CROSS_FIELD_BRIDGE_WORTH_CITING` | **III.B** (`III.B.21`) | `NEEDS_STANDALONE_HEXAGON_PAPER_SO_TOME_CAN_CITE` | Links Bost-Connes twisted traces and radical arithmetic observables on E_p/Q(omega) to cubic norm congruences, bridging NCG t |
| `SIBLING_RUN:ALP_MACHINE` | `ALP_MACHINE` | `STRENGTHENS_EXTENDS_OR_COUNTEREXAMPLE_FOR_TOME` | **II.B** (`CH45-19`) | `NEEDS_STANDALONE_HEXAGON_PAPER_SO_TOME_CAN_CITE` | Constructs stable Hodge lattices, normalized CM eigenbases, and compact unitary theta lifts from primitive CM Jacobians, exte |
| `SIBLING_RUN:AN_GRH` | `AN_GRH` | `REMOVES_HYPOTHESIS_OR_ANSWERS_OPEN_TOME_PASSAGE` | **III.B** (`III.B.5`) | `NEEDS_STANDALONE_HEXAGON_PAPER_SO_TOME_CAN_CITE` | Settles the Kummer covering/point-section equivalence over finite fields, refutes the theta-density inference, and proves A1  |
| `SIBLING_RUN:BEYOND_DIRICHLET` | `BEYOND_DIRICHLET` | `FOUNDATIONAL_CROSS_FIELD_BRIDGE_WORTH_CITING` | **III.A** (`CH45-41`) | `NEEDS_STANDALONE_HEXAGON_PAPER_SO_TOME_CAN_CITE` | Supplies Euler-specialization lemmas for torsion Iwasawa Lambda-modules and main-conjecture cohomology comparisons at split p |
| `SIBLING_RUN:CHARP_V2` | `CHARP_V2` | `REMOVES_HYPOTHESIS_OR_ANSWERS_OPEN_TOME_PASSAGE` | **III.B** (`III.B.5`) | `NEEDS_STANDALONE_HEXAGON_PAPER_SO_TOME_CAN_CITE` | Proves positive-characteristic section-map theorems for hyperbolic curves over finite and finitely generated fields with cofi |
| `SIBLING_RUN:CLAUDE_NOTES_1115` | `CLAUDE_NOTES_1115` | `FOUNDATIONAL_CROSS_FIELD_BRIDGE_WORTH_CITING` | **III.B** (`III.B.6`) | `INTEGRATE_DIRECTLY_IN_TOME_OR_STACKS` | Maps G_{K^ab}-invariant H_1(Y,Q_l) of hyperbolic curve covers via Kummer/CM mechanisms and bridges local Euler factors to Con |
| `SIBLING_RUN:CLAUDE_NOTES_1117` | `CLAUDE_NOTES_1117` | `FOUNDATIONAL_CROSS_FIELD_BRIDGE_WORTH_CITING` | **II.B** (`CH45-22`) | `INTEGRATE_DIRECTLY_IN_TOME_OR_STACKS` | Frames the AGKRRV axiomatic constructible-sheaf-theory model as a cross-realization template for six-functor motivic statemen |
| `SIBLING_RUN:CONNES_AFTER_RH` | `CONNES_AFTER_RH` | `FOUNDATIONAL_CROSS_FIELD_BRIDGE_WORTH_CITING` | **III.A** (`CH45-43`) | `NEEDS_STANDALONE_HEXAGON_PAPER_SO_TOME_CAN_CITE` | Gives unconditional arithmetic Gram control, finite-packet formulas, and endpoint criteria in Connes's spectral approach to L |
| `SIBLING_RUN:CONNES_REVISION` | `CONNES_REVISION` | `FOUNDATIONAL_CROSS_FIELD_BRIDGE_WORTH_CITING` | **II.B** (`CH45-27`) | `NEEDS_STANDALONE_HEXAGON_PAPER_SO_TOME_CAN_CITE` | Establishes spectral eigenvalue-limit realizations and adelic idèle-class-group trace frameworks for Dirichlet, number-field, |
| `SIBLING_RUN:CUE_GCT` | `CUE_GCT` | `STRENGTHENS_EXTENDS_OR_COUNTEREXAMPLE_FOR_TOME` | **I.B** (`CH45-12`) | `NEEDS_STANDALONE_HEXAGON_PAPER_SO_TOME_CAN_CITE` | Supplies SGA 3/6 representation-ring counterexamples showing terminal exterior powers are necessary in special lambda-rings a |

---

## 12. Layer 3 — External 2026 Mathematical Blobs & `constantterm/gln` (`grandRiemann` + 29 Target Theorems) Tome Bridges

Tertiary to our own corpus (and preserving `FALSE_MODULO_HIGHEST_EFFORT_CHECK` on every negative high-effort audit verdict), `data/TOMES_TIER3_GLN_AND_EXTERNAL_BLOBS_BRIDGES.tsv` (`1,455` rows) maps:
1. **`constantterm/gln` (`commit 2e2c0bfdd88e`, `29` `Results.*` target theorems + `1,149` Tome-bearing statements from the `143` completed topic walkthroughs):**
   - `Results.grandRiemann`, `riemann_hypothesis_standard_and_pairs`, `riemann_hypothesis_automorphic_and_sato_tate`, and `hasse_weil_theorem` -> **Tome `II.B` `CH45-27` (Ch. 34, Determinants, $L$-functions and functional equations)**;
   - `Results.galois_to_automorphic` & `automorphic_to_galois` -> **Tome `II.B` `CH45-18` (Ch. 25, Tensor categories and motivic Galois groups)**;
   - `Results.weight_monodromy_theorem` -> **Tome `II.B` `CH45-25` (Ch. 32)**; `Results.section_conjecture_theorem` (55 clauses) -> **Tome `III.B` `III.B.13`**; `Results.p_curvature_theorem` -> **Tome `II.A` `II.A.6`**; `Results.de_rham_for_arithmetic_representations` -> **Tome `I.A` `CH45-45` (Ch. 16)**.
2. **External 2026 Massive Math Blobs (`117` high-effort audited items):** Includes the 2 unpatched `Commutator-IO` catches in Tome `V` Ch. 66 (`fv:smallest` & `Comb.not_c4`), `RoaminS/sga3-group-scheme-exponent-lean4` for Tome `I.B`, `AxiomMath/Weil` (Stacks Tag `03VH`) for Tome `II.A`/`II.B`, and Buffalo/Motifs errata for `I.A`/`I.B`/`II.A`.
3. **Vincent Liu (`alienmuse.space`, `160` high-effort audited items):** Isolates the verified/salvageable results (`TLGram`/`MUTArthur` Goren–Oort positivity & `CylinderScalarCI` Fano complete-intersection fourfold cylinder scalars for Tome `II.B`; `BG-I/III` closure & sheaf-repair bounds for Tomes `IV`/`V`/`VI`) for concise citation without importing raw unedited text.

| Bridge ID | External Source | Target Tome & Node | Verdict / Kind | Tome Bridge & Citation Note |
|---|---|---|---|---|
| `GLN_RES:Results.words` | `constantterm/gln (commit 2` | **II.B** (`CH45-27`) | `challenge_theorem` | Challenge target theorem in constantterm/gln (2e2c0bfdd88e); compare definitions in Challenge.lean. |
| `GLN_RES:Results.cusp_forms_are_cov` | `constantterm/gln (commit 2` | **II.B** (`CH45-27`) | `challenge_theorem` | Challenge target theorem in constantterm/gln (2e2c0bfdd88e); compare definitions in Challenge.lean. |
| `GLN_RES:Results.ramanujan_selberg` | `constantterm/gln (commit 2` | **II.B** (`CH45-27`) | `challenge_theorem` | Challenge target theorem in constantterm/gln (2e2c0bfdd88e); compare definitions in Challenge.lean. |
| `GLN_RES:Results.riemann_hypothesis` | `constantterm/gln (commit 2` | **II.B** (`CH45-27`) | `challenge_theorem` | Standard & Rankin-Selberg L-function zero-free region and RH route. |
| `GLN_RES:Results.base_change_induct` | `constantterm/gln (commit 2` | **II.B** (`CH45-27`) | `challenge_theorem` | Challenge target theorem in constantterm/gln (2e2c0bfdd88e); compare definitions in Challenge.lean. |
| `GLN_RES:Results.purity_and_riemann` | `constantterm/gln (commit 2` | **II.B** (`CH45-17`) | `challenge_theorem` | Challenge target theorem in constantterm/gln (2e2c0bfdd88e); compare definitions in Challenge.lean. |
| `GLN_RES:Results.eigenvalue_one_qua` | `constantterm/gln (commit 2` | **II.B** (`CH45-27`) | `challenge_theorem` | Challenge target theorem in constantterm/gln (2e2c0bfdd88e); compare definitions in Challenge.lean. |
| `GLN_RES:Results.cusp_forms_equiv_i` | `constantterm/gln (commit 2` | **II.B** (`CH45-27`) | `challenge_theorem` | Challenge target theorem in constantterm/gln (2e2c0bfdd88e); compare definitions in Challenge.lean. |
| `GLN_RES:Results.functoriality_all_` | `constantterm/gln (commit 2` | **II.B** (`CH45-27`) | `challenge_theorem` | Challenge target theorem in constantterm/gln (2e2c0bfdd88e); compare definitions in Challenge.lean. |
| `GLN_RES:Results.galois_to_automorp` | `constantterm/gln (commit 2` | **II.B** (`CH45-18`) | `challenge_theorem` | GL_n Langlands reciprocity (Galois -> automorphic) for arithmetic/motivic Galois representations. |
| `EXT_BLOB:CH66-01` | `GrothendieckArchivesProofs` | **I.A** (`CH45-44`) | `CONFIRMED` | Keep as-is; optionally cite GAP neutrally. |
| `EXT_BLOB:CH66-02` | `GrothendieckArchivesProofs` | **V** (`CH45-01`) | `PROSE_MISSING_HYPOTHES` | Add remark/corollary after fv:smallest stating the boundedness completeness condition for full ateliers Fig(M) and quali |
| `EXT_BLOB:CH66-03` | `GrothendieckArchivesProofs` | **V** (`CH45-01`) | `EXAMPLE_FAILS_C4` | Patch Ch. 66 comb example to include common face a below x and all y_n (so C1-C8 all hold) and note that without a C4 fa |
| `EXT_BLOB:ISS1-01` | `GrothendieckArchivesProofs` | **V** (`CH45-01`) | `CONFIRMED` | Keep Tome V statements; cite GAP neutrally where helpful. |
| `EXT_BLOB:ALD-01` | `GrothendieckArchivesProofs` | **IV** (`IV.1`) | `CONFIRMED_PARTIAL` | None required. |
| `EXT_BLOB:ALD-03` | `GrothendieckArchivesProofs` | **IV** (`IV.1`) | `CONFIRMED_SUBSTANTIAL` | None required. |
| `EXT_BLOB:ALD-04` | `GrothendieckArchivesProofs` | **II.B** (`CH45-17`) | `CONFIRMED_SUBSTANTIAL` | None required (optional: note Hensel lift works uniformly for p=3). |
| `EXT_BLOB:ALD-05` | `GrothendieckArchivesProofs` | **IV** (`IV.1`) | `CONFIRMED_PARTIAL` | None required. |
| `VLIU:S1-001` | `Vincent Liu (AHM-V)` | **II.B** (`CH45-17`) | `PRIOR_ART_OR_EXPOSITIO` | Standard restatement of the classical fact that the Lefschetz lowering class [Lambda] is a Tate class on X x X, so Lef(X |
| `VLIU:S1-003` | `Vincent Liu (AHM-V)` | **II.B** (`CH45-17`) | `FLAWED_OR_GAP_OR_SKELE` | Standard (N+1)-dimensional irreducible sl2 model (H^*(P^N)); its geometric transfer to AHM II Shimura targets is conditi |
| `VLIU:S1-004` | `Vincent Liu (AHM-V)` | **II.B** (`CH45-17`) | `FLAWED_OR_GAP_OR_SKELE` | Conditional slogan restating Lef(X) as the algebraicity of a putative canonical unipotent section s_Lambda = exp(Lambda) |
| `VLIU:S1-007` | `Vincent Liu (AHM-V)` | **I.B** (`CH45-09`) | `FLAWED_OR_GAP_OR_SKELE` | Unproved slogan attempting to equate HSC positivity with the Lefschetz obstruction class via the flawed/conditional Thm. |
| `VLIU:S1-008` | `Vincent Liu (AHM-V)` | **II.B** (`CH45-17`) | `GENUINE_CONDITIONAL_ME` | Honest conditional dependency summary (R1=LUP => R2=LTP=Lef(X), and LUP + AHM II positivity => HSC + Lef + D via Kleiman |
| `VLIU:S1-010` | `Vincent Liu (AHM-V)` | **II.B** (`CH45-17`) | `FLAWED_OR_GAP_OR_SKELE` | AHM V Sec. 17 reproduces AHM II's valid p=3,5 quaternionic Shimura fourfold Brandt/Temperley-Lieb HSC computation, but w |

---

## 13. Canonical Deliverable Files, Public GitHub Atlas, `.io` Website & Synchronization Map

1. **`data/TOMES_FULL_70977_SORTED_MASTER.tsv.gz`** (`70,977` rows, `100.00%` accounting of `Integration-Results.tsv` with v2 columns `separate_paper_status`, `separate_paper_key`, `pulled_through_in_tome`, and `is_run_scaffolding`).
2. **`data/TOMES_365_NODES_INTEGRATION_AND_TODO.tsv`** (`365` canonical Tome chapters/appendices/`CH45` plans enriched across all 6 layers: working-draft status, archive cotes, saved OpenAlex searches, reconciled unintegrated proved clusters, uncited Hexagon spin-outs to pull through, unlinked sweep theorems/leads, Dec-7 `12,468` AG Reference integration/paper/citation counts, sibling-field implications, and Tier-3 `constantterm/gln`/external bridges).
3. **`data/TOMES_HEXAGON_PAPERS_AND_DRAFTS_PULLTHROUGH.tsv`** (`352` Hexagon works + `112` unposted local research paper drafts with Tome citation audit, matched Tome/AG-Reference theorem counts, and `Gemini 4 Neon at medium effort` mathematical implication mapping).
4. **`data/TOMES_AG_REFERENCE_12468_DECISIONS.tsv`** (`12,468` rows — `100.0%` per-theorem disposition of `stacks_edition_build_20261207/cut/extensions`) & **`data/TOMES_AG_REFERENCE_HEXAGON_PAPER_CANDIDATES.tsv`** (ranked standalone Hexagon paper clusters from our uncited AG blob).
5. **`data/TOMES_NOTES_SWEEPS_AND_SIBLING_IMPLICATIONS.tsv`** (`597` unlinked sweep-note groups covering `1,706` `SweepUnits.tsv` units + all general AG, Stacks additions, excluded `ENTRIES.tsv`, Operator Algebras, PDE, Six-Sphere, $L$-functions, Resolution, GCT, and sibling-run Tome implications).
6. **`data/TOMES_TIER3_GLN_AND_EXTERNAL_BLOBS_BRIDGES.tsv`** (`1,455` bridges from `constantterm/gln`, external 2026 math blobs, and Vincent Liu).
7. **`data/TOMES_BLOBS_AND_RUNS_COVERAGE.tsv`** (`309` research runs/dossiers) & **`data/TOMES_SORTED_DUPLICATIONS_BRIDGES_CONFLICTS.tsv`** (`1,849` `DUP`/`BRIDGE`/`CONFLICT` alerts).
8. **Public GitHub Atlas & Interactive `.io` Navigator:**
   - Dedicated public repository: https://github.com/KokunoYumeto/grothendieck-tomes-atlas
   - Interactive GitHub Pages `.io` navigator: https://kokunoyumeto.github.io/grothendieck-tomes-atlas/
   - Synchronized report in Montpellier Archive repository: https://github.com/KokunoYumeto/grothendieck-montpellier-archive/blob/main/reports/TOMES_TRUE_INTEGRATION_REPORT_20261231.md

*Supersedes v1 single-layer `TOMES_TRUE_INTEGRATION_REPORT_20261231.md` (`02:30Z`), `TOMES_STATUS_REPORT_20261225.md`, `TOMES_SOURCES.tsv` (23 Dec `.tex` baseline), and raw unticked `series_status='other'` counts in `Integration-Results.tsv`.*
