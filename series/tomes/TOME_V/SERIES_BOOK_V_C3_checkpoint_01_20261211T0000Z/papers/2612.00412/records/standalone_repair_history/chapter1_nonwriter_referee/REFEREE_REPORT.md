# Independent nonwriter review of Chapter 1 and its standalone revision

**Reviewer:** GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_V; chapter1_nonwriter_referee.  
**Review date:** 10 December 2026 UTC.  
**Verdict:** the reviewed Chapter 1 is mathematically suitable for admission at its printed scope. Gates 0, 3 and 5 pass with the source and check scopes recorded below. No blocking mathematical gap remains among its 69 printed statements. The standalone is suitable as a revision of the existing consolidated paper, after its final build and its own nine-gate record are attached. This report does not admit the remaining tome or certify the entire inventory.

## Scope and exposure

I read every one of the 18 Chapter 1 source files, including all proofs, definitions, unnumbered calculations and comparison paragraphs. I first read the chapter without the targeted writer checklist. I subsequently checked source passages and records, then reread all changes material to my findings, including the new numbered Quinn example, the source corrections for Beke and Hora, the Johnstone object classifier, the equation-numbering change, and the final Antokoletz and Bunge–Funk comparisons.

I did not write the submitted chapter or its paper. The resulting checks are **independent of the writers but exposed to the printed proofs**. They are not statement-only reconstructions. My suggested source-comparison paragraphs were subsequently written into the chapter by the parent after its own check; those two additions are therefore source-exposed mathematical repairs, not independent corroboration of themselves. The record distinguishes them from the preexisting chapter proofs and from the frozen independent proofs by other workers.

The 69 individual judgments are in `STATEMENT_REVIEW_FORMATTED.md` and `STATEMENT_REVIEW_FORMATTED.json`. Their unformatted originals are retained; `STATEMENT_FORMATTING_RECEIPT.json` records reversible mathematical typesetting substitutions and verifies reconstruction of every original summary. Where a Unicode expression needed TeX spelling or a subscript needed braces, the change is identified as typesetting beyond insertion of delimiters. No hypothesis or assertion changed.

`SOURCE_ACCESS.md` and its JSON counterpart record 37 source entries with the exact passages I read, the available hashes, and the limits of that access. Imported known theorems were checked at their statements; the nearest arguments for the chapter’s principal corrections were read through. This is not a claim to have re-proved every imported theorem or read every cited book in full. Existing source checks by the other workers retain their own attribution and scope.

## Main mathematical judgment

The principal descent conclusion is supported by a fully specified map. Let
\(A=\operatorname{colim}_{c\in\mathcal C}h_{U_c}\) and
\(a:A\to1\). Universal descent identifies the actual restriction functor with
\(a^*:\mathcal E\to\mathcal E_{/A}\). The counit on the terminal object recovers the augmentation, so full faithfulness already detects it. The stalk computation gives
\(x^*A\simeq|N\mathcal C_x|\), with the original indexing arrows retained.

For the explicit countable Hilbert-cube basis, every membership category is cofiltered. The displayed complement deformation proves the compact-support vanishing on each basis object. The Borel–Moore sheaf then gives the failed comparison
\(\operatorname{Map}(1,F)=\mathbf F_2\to\lim_cF(U_c)=*\).
The proof never replaces the computed equality \(F(U_c)=*\) with the stronger assertion that the restricted sheaf is terminal. The two-open cover computes the intersection value as \(K(\mathbf F_2,1)\), whose homotopy pullback recovers the two global components. This verifies ordinary open-cover descent for the same witness. The continuous identity from the discrete cube to the topological cube supplies the exact comparison between diagrams with identical membership data.

The finite-degree assertions retain their correct one-degree difference: the mapping test uses \(n\)-truncated data, and the classification of objects uses \((n+1)\)-truncated data. The pulled-back based-path family and boundary-sphere controls establish necessity and the sharp intersection bounds. Hypercompletion is related by its actual localization map, so the negative ordinary-unbounded example does not refute the inherited hypercomplete theorem.

For Hua’s question, the smaller normal map and its induced attaching morphism are printed. The cardinality and neighborhood calculations establish the obstruction directly. The uniform-tube criterion transports attaching maps through both base isomorphisms. Its Hawaiian-earring calculation computes the entire image of the comparison for every fiber set, then constructs the sheaf with the chosen attaching map. The source condition requiring a locally constant extension across the closed point is used exactly where the contradiction needs one common neighborhood.

The remaining substantial arguments have complete maps rather than an unsupported categorical contrast: the orbit equalizer, the doubled-cone diagonal test, the subdivision transition, the shape augmentation, the ordinary-topos pushout, the two finite linked-space endomorphism comparisons, the finite-set presentation functors, and the stable-graph contraction/cone maps. The statement ledger records the sensitive step in each.

## Concrete findings and their resolution

| Finding | Exact place | Repair and present outcome |
|---|---|---|
| Title exceeded the proved counterexample scope | Standalone title; `thm:membership-not-descent` | Changed the title to open diagrams. The theorem gives an arbitrary countable open diagram on the Hilbert cube; the chapter supplies no additional construction realizing it as the full archival tube datum. The revised title states exactly the established scope. |
| Hua title and all-finite credit needed exactness | Bibliography; `prop:all-finite-comparisons`; normal-map introduction | Uses Hua’s exact PDF title and sole authorship. Adds the unnumbered all-finite hypercover paragraph in §74, p.375, before the mixed-tube definition; Counterexample74.3 and its following question are p.376. |
| Punctured-plane comparison needed the nearest explicit example | `ex:punctured-plane-gluing` | Adds Volpe Example2.6 p.9 and Example3.20/Remark3.21 p.21 in v2, beside the explicit recollement and exit-category functors. Published AGT metadata is recorded, with the version-access limit retained. |
| Finite filtered-colimit locator was too broad | `prop:independent-finite-fibre-comparison` | Uses Stacks Tag002W, Lemma4.19.2, for the exact finite-limit assertion. |
| Ordinary-flat classification is a human stated result | `prop:b5-ordinary-flat` | Credits Beke Example3.3, cosimplicial-sets item, author PDF p.9. The text gives the exact Diaconescu/nerve identification on objects and natural transformations and treats the classification as known. |
| Symmetric-flat classification has an explicit classifier source | `prop:b5-symmetric-flat` | Credits Hora Examples4.7/4.9 p.10 and identifies the inhabited object through singleton evaluation and finite powers, including coordinate naturality. |
| Object-classifier locator omitted its exact instance | `prop-ordinary-bicategorical-comparison` | Adds Johnstone Example4.37(iv), pp.117–118, to Examples4.33/Theorem4.34, pp.113–115. Both reviewer and parent read the full paragraph. |
| Several page/type locators needed correction | Shape comparison, component loss, truncation, tame germ | HTT7.1.6.15 is a Remark, p.716; BS8.4 begins p.63, proof p.64, Remark8.5 pp.64–65; HTT5.5.6.16 is p.496 and5.5.6.28 p.500; HTT5.3.3.3 is pp.394–395; DI1.1 is p.667. Repairs applied. |
| Nearest finite-set presentation history needed one more comparison | Complete-presentation section | Adds Antokoletz Definition2.7 p.8, Theorem2.8 p.9 and proof pp.11–16, with inverse generator substitutions and explicit presentation functors. Grandis remains the direct source of the chapter’s complete elementary presentation. |
| Earring source history had a closely related human construction | Earring comparison/sheaf consequence | Adds Bunge–Funk Example9.1.8 pp.193–194. The printed coloring map of punctured étale spaces and diagonal subtraction connect its positive sheets exactly to the chapter’s arrays. The additional exact-image formula and specified source condition are identified. |
| Decisive-step record lacked the retained finite blocks | `DECISIVE_STEPS.md` | Adds the forest/equalizer, flatness/matching, sphere/component, all-arity permutation model, 56-arrow reduction, and altered-relation controls. I read the additions. |
| Working equation keys distracted from the mathematical presentation | Finite-set presentation section | Replaced by ordinary equation environments and cross-references; the frozen proof artifacts remain unchanged. |

The native scan evidence leaves the final subscript on cote151/005 ambiguous. This is not hidden by the text or by this review: both mathematical readings have complete consequences, and the earlier/revised middle relations have separate proofs. I inspected four corrected native crops, not all 75 native pages. The source receipt preserves that narrower evidence scope.

## Gate judgments

**Gate 0 — human provenance: pass at the recorded source scope.** The main result is explicitly built from Lurie and Macpherson, and the named problem is Hua’s. The paper title, abstract and introduction state those dependencies. Known flat-functor classifiers, Grandis’s presentation, Johnstone’s object classifier, Quinn’s example and Volpe’s punctured-plane model receive exact credit. The two late searches now have exact mathematical comparisons. AI results-library links remain records of AI material rather than human provenance. The source ledger does not upgrade an imported statement read to a full proof audit.

**Gate 1 — a result somebody wants: pass.** The negative ordinary-unbounded extension and the answer to Hua’s gluing question are stated as precise conclusions. The exact replacement criteria, finite bounds and uniform-image formula can be applied without recovering missing assumptions from the working records.

**Gate 2 — the idea: pass.** The chapter opening and the main theorem show the internal augmentation and the vanishing-basis witness. The source/target of each key comparison is visible; the controls explain the threshold and the need for a common neighborhood.

**Gate 3 — decisive step attacked: pass.** Existing statement-only freezes cover the principal descent, finite descent, normal-map/uniform-germ, stable-graph, higher-comparison, graded-nerve and finite-set blocks. I inspected their exposure and comparison records; I did not impersonate those derivations. The B5/B6/higher/graded hashes checked here all match their freezes. The chapter contains explicit controls that fail, and the finite graph enumeration below adds a separate computation by this reviewer. The decisive-step record now includes the finite-comparison and finite-presentation blocks.

**Gate 4 — exact scope: pass.** The manuscript retains the local hypotheses for covers, collars, exit comparisons, coefficient categories and shape. The normal-map extension requirement, the ordinary/hypercomplete comparison maps, the finite truncation degree, and the source readings of the finite-set relations are explicit. I found no unused hypothesis that can simply be deleted while preserving the given argument.

**Gate 5 — distance to known work: pass as a bounded search, with no priority claim.** `SEARCH_AND_DISTANCE.md` records the actual search families, inspected nearest arguments and comparison maps. The Hilbert-cube phenomenon, flat-functor classifications and elementary finite-set presentation are credited as known. The archival corrections and exact implementation claims are stated at their proved scope. No negative search result establishes that an earlier result does not exist.

**Gate 6 — usable statement and presentation: pass for content.** Definitions and quotable statements are present. The abstract is of ordinary length and leads with the resolved descent issue. The title is concrete and names the main dependencies and question. A final build/PDF-title check and the standalone’s own nine-gate file are release-record tasks to be completed by the parent; this report does not substitute for those files.

**Gate 7 — length: pass as a consolidated treatment.** The chapter is long because it contains the full finite-comparison, finite-presentation, uniform-neighborhood, exit and stable-graph arguments. The known foundational arguments have been shortened to statements, locators and the necessary translation. The review does not recommend splitting each correction into an additional post.

**Gate 8 — reader cost: pass for the consolidated revision.** The finding appears first, the scope is explicit, and the related corrections are kept together. The standalone is a revision of the already identified paper; no additional publication is requested by this verdict.

## Independent finite computation and check scope

I wrote `finite_graph_check.py` directly from weighted adjacency matrices, loops, leg assignments, the stability inequality, and single-edge contractions. It is a proof-exposed control by a nonwriter, not a blind derivation. Its ten exact results agree with the chapter:

| \((g,m)\) | Graphs | Incomparable pairs with a common refinement | Pairs without a meet |
|---|---:|---:|---:|
| \((0,3)\) | 1 | 0 | 0 |
| \((0,4)\) | 4 | 0 | 0 |
| \((0,5)\) | 26 | 15 | 0 |
| \((1,1)\) | 2 | 0 | 0 |
| \((1,2)\) | 5 | 1 | 0 |
| \((1,3)\) | 23 | 34 | 0 |
| \((1,4)\) | 163 | 1004 | 21 |
| \((2,0)\) | 7 | 3 | 0 |
| \((2,1)\) | 16 | 27 | 2 |
| \((3,0)\) | 42 | 260 | 25 |

The all-genus result rests on the printed reconstruction and obstruction proofs, which I read in full; these finite counts do not replace them. I did not rerun a formal proof assistant, claim human expert review, or infer the truth of any statement from a build succeeding.

## Limits of this admission judgment

This is a chapter admission recommendation for 69 printed statements and the corresponding consolidated paper content. It does not cover all worklist rows, the other seven paper dispositions, later chapters, the whole-tome validator, or the run’s stopping rule. Build and release status are the parent’s independently recorded responsibilities. No source-access record asserts access to bytes that were unavailable, and no bounded historical search is presented as an exhaustive novelty certificate.
