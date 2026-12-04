# Independent newcomer check after the typography repairs

**Reviewer:** GPT-6 Astra Pro / read_late.  
**Outcome:** PASS for the checked source snapshot. Replacement-page visual review remains separate.  
**Review completed (UTC):** 2026-12-04T15:56:07.793425+00:00

This addendum follows my complete, sequential newcomer reading of sections 00–26, recorded in `newcomer_late.tsv` and `newcomer_late.md`. I have not edited the book, bibliography, assembly code or PDFs in this review.

## What I actually read and checked

I read every before-and-after span in `typography_repair.json`, including its surrounding sentence where needed: 76 changed lines across eleven section files. The distribution is 2 in section 03, 5 in 04, 8 in 06, 22 in 07, 2 in 12, 3 in 13, 7 in 14, 7 in 15, 11 in 16, 8 in 17 and 1 in 23. These changes separate citations from the preceding word or punctuation, separate locator labels from their numbers, and keep page abbreviations with their locators.

I then compared all 76 logged `after` strings with the actual current lines. All matched. A character-level comparison confirmed that these logged changes insert only 108 ordinary spaces and 13 literal LaTeX nonbreaking spaces (`~`); they contain no deletion or replacement. Citation keys, locator numbers and ranges, mathematical expressions, and the wording of mathematical assertions are unchanged by this batch. The inserted `~` characters occur in page locators, where their nonbreaking behavior is appropriate.

I separately read the additional manual repair in section 07, line 242, together with the surrounding arithmetic argument. It changes `Theorem2.5` to `Theorem 2.5`. This is one further ordinary space. Reversing this one recorded insertion in the current file reproduces the SHA-256 recorded for section 07 immediately after the original batch. The final section 07 hash matches the additional-edit record. Thus the original 76-line batch and this additional line are both accounted for.

## Hoshi–Minamide–Mochizuki citation

I read the corrected section 06 paragraph about nine marked 3-torsion points on the torus, the quotient with eight marked points, and the higher configuration-group reconstruction. Its citation now specifies Corollary C and **Corollaries 2.6 and 2.8**. I checked the primary text's Corollary C statement and read Corollary 2.6, Definition 2.7 and Corollary 2.8, including the displayed statements and the printed proofs of both numbered corollaries, on printed pages 29–32 of the RIMS revised author version.

The correction is accurate. Item 2.7 is a definition of the pro-Σ Grothendieck–Teichmüller group, not a corollary. Corollary 2.6 supplies the outer-automorphism/permutation decomposition under its stated hypotheses, and Corollary 2.8 identifies the generalized-fibre-preserving factor for the tripod with the appropriate GT group. The book expressly limits the statement to these higher configuration groups; it does not identify all outer automorphisms of the free profinite group of rank two with GT. I found no new scope problem in the corrected paragraph. This rereading does not claim a fresh recursive verification of all external results cited in HMM's proofs.

Primary-file checksums:

- `research/early_sources/HMM_rims1870revised.pdf`: `c41635d9aa06bf7c0df971e0432eba5f8f44751455a9acf58e16c581660a7850`
- `research/early_sources/HMM_rims1870revised.txt`: `e8b92334465b1bac8e027be219a6f51e603ba7e55f94861464403a1c6cb29e7c`

## Bibliography capitalization

I read the `bib_entries` and `preserve_title_case` functions and the assembly loop in `tools/assemble.py`. The title routine locates the actual `title` field, scans balanced braces while respecting escaped characters, and inserts one brace layer around the entire existing title body. It does not modify the title's content. The assembly loop applies the routine to the first occurrence of each key in the sorted research fragments, so each fresh assembly starts from the authored source entries.

I extracted only these function definitions for a read-only comparison; I did not execute the assembly module. All **94 generated entries** exactly matched `POST.bib`. A separate balanced-brace check verified, for each of the 94 title fields, that the output consists of the original entry with exactly two added braces around the original title body. I inspected the actual protected entries for Ribet, Wiles, HMM, the Axiom report and van Hoften–Sempliner, and read the generated `POST.bbl` output for Ribet and representative names including Riemann, Dirichlet, Lean, Grothendieck and Teichmüller.

Ribet's generated entry now retains `\overline{\mathbb{Q}}/\mathbb{Q}` with capital Q in both occurrences. The protected output also preserves the supplied proper-name capitalization. This resolves the source-level cause of the defective glyph I observed on original companion page 176. It is not a substitute for inspecting the replacement page image.

## Exact checked section snapshot

The hashes below were computed from the current file bytes after the additional section 07 repair. All other section hashes matched the original typography record directly.

| Section file | Logged changed lines | Current SHA-256 |
|---|---:|---|
| `sections/03_moduli.tex` | 2 | `6dd5a4cd6d40c620e069ee49eb061fdbb03c77db1692262751abf7cdc166f2b4` |
| `sections/04_tower.tex` | 5 | `8f205b14d6c54fcc87850e73669021360150953cc2dfaf628f61bb18383cd565` |
| `sections/06_gt.tex` | 8 | `a5d65434be23f8a8dcf9f0c1f5c1187786e667ab7694960461def4cfd09d65a8` |
| `sections/07_finite_quotients.tex` | 22 + 1 manual | `7fd278da2e7ddd573fbe2ad0bb0d46677a203ac3592551f860ac27140639de37` |
| `sections/12_regular_maps.tex` | 2 | `c3777ac1bf8e7074b1451806eba9f418ae486b1c15666fda65ad551e6ea1050f` |
| `sections/13_polyhedra.tex` | 3 | `393f0ebb218084428ae791fcbe7ebf71b855f76710c01b9bea7f61af82310906` |
| `sections/14_strata.tex` | 7 | `f0f43caf13ba06508c355292602648cb3cd598f12832ba546b6858f5f83dd674` |
| `sections/15_boundary.tex` | 7 | `a2f24d47df90ac604fe7bfce5417ddf977e68af29ef53249a29c282558d39094` |
| `sections/16_tame.tex` | 11 | `ea2f7a57568adf22fdceb9f47ba9fd4ad23a925b90ca2ac171a346127a876a1d` |
| `sections/17_tame_maps.tex` | 8 | `bea7f8cc90774b091b4b3f47ef497fcf113aebd33ef3eee6691f9b5df36d802a` |
| `sections/23_motives.tex` | 1 | `9aa54d96de39d563ec1fed43478f661257edb8f8822a7ae097a0c9266358469d` |

## Supporting snapshot hashes

| File | SHA-256 |
|---|---|
| `AUDIT/typography_repair.json` | `e2f37e33a7c56409ff9bad5392aaf56f07e5d5dec4c616a3ab16c350c9a8c7c8` |
| `tools/assemble.py` | `d34fd2ed9c85e590f7206596bf131592be81138fbdc76987da3f5eca227f65c0` |
| `POST.bib` | `5e66bc2bab03ac7cc1fe32106e0697bf8f6289142a82f8428a82da19999eef9a` |
| `POST.bbl` | `b51693fb3f796c2570e26fef9629ddd0972a0f01ddb4f42766f5053024d570d0` |

## Remaining visual step

My original fixed-run review remains unchanged: 87 assigned companion pages were actually inspected, with 86 passes and the Ribet-title defect on page 176 recorded as `FIX_REQUIRED`. That record preserves its original PDF and raster hashes. I will inspect the assigned replacement rasters before reporting the changed pages as passed; only pixel-identical pages may inherit their previous visual observation. There is no open source-level issue from this typography addendum.
