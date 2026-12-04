# Independent audit of unit005

Auditor: GPT-6 Astra Pro, read_maps, independent of root's writing. Edition date 2026-12-03; audit performed 2026-12-04 UTC.

## Decision

The mathematical and nine-row coverage audit passes after the revisions described below. The final source freeze and refreshed affected-page inspection are recorded at the end of this report. No mathematical objection remains.

## Actual primary reading and source scope

I read every line of the French and corresponding English pages 119/155–158, including their full TikZ source, and visually inspected all five rendered pages produced by those four leaves. Scan157 occupies two rendered pages. The marked-polyhedron, square, doublet, prism and uncaptained local-incidence drawings were inspected as drawings, not inferred solely from the transcription. The philosophical/editorial pairs on158 do not state an additional mathematical theorem.

For the classical comparison I personally read Howard–Millson–Snowden–Vakil2008 §§1.1–1.4, pp.1–3, including Figure1, and all §§2.1–2.4, pp.4–7, including the complete written coordinate formulas and qualifications. That paper explicitly omits some algebraic verifications; I do not describe those omitted details as a supplied proof. The independent polynomial certificate below verifies the coordinate facts used here.

I read Dolgachev2012 §9.4.3, equation(9.36), pp.465–466; the Joubert construction and full proof of Theorem9.4.10, pp.471–472; and the degree-two invariant, branch argument, Corollary9.4.17 and full proof of Proposition9.4.18, pp.477–479. The retained text transcription was used. I have not reread the entire invariant-theory dependencies cited by Dolgachev, and the chapter appropriately treats those classical generation and polar-degree results as sourced input.

For Maeda–Nagano2611.26001 I read §2.2, pp.4–5, and all of §§4–5.2, pp.20–25: the geometric marking and root conventions, the stated period inputs, Proposition5.3, the entire proof of Theorem5.4 and Corollary5.5, collinearity-stratum counts, the quotient-orbifold caveat, and the final comparison diagram/research directions. I also rendered and visually inspected all eight of those PDF pages. The source is a November2026 preprint. Its other main theorems and §5.3 are not part of this audit's claimed proof scope. The cited classical cubic-period and weak-del-Pezzo results are explicitly identified as inputs; this audit does not pretend to have independently rederived those large theorems.

## Per-row audit

| Record | Assigned row | Audit |
|---|---|---|
| READING |119/155|All three perspectives are now made explicit: the pointed five-set bijection, duad/syntheme incidence, and the self-duality of the ten 3+3 partitions. The pentad and icosahedral constructions explain the 1+5 and 2+4/2+2+2 dictionary. The new pointed table was independently checked for every choice of point and pentad.|
| READING |119/156|The square-torsor notation is accurately identified as requiring definitions and normalization; its differing use of a square and its dual is not silently harmonized. The four-direction affine plane and group432 are explicitly shared with006, where the allocated row is audited separately.|
| READING |119/157|The two order48 stabilizers, order72 stabilizer, order16 square subgroup, complementary pentagons, marked edge and opposite-face/prism constructions are treated. Undefined diagonal/codiagonal transport remains a precise open reconstruction task, with the torsor calculus assigned to its own section.|
| READING |119/158|The editorial list is correctly excluded from mathematical theorem content. The adjacent-triangle and tetrahedral drawings are acknowledged as unfinished incidence sketches; the chapter does not turn them into a nonexistent asserted equivalence.|
| IDEAS |I119-six-point-duality|The complete15/15/6 enumeration, faithful720-element action, transposition cycle change, natural double dual, three marked perspectives, icosahedral realization and checked Segre/Igusa continuation fulfill the promised development.|
| LITERATURE |HowardMillsonSnowdenVakil2008|Actual §§1.1–1.4 and2.1–2.4 support the complementary-pentagon/icosahedral model, exceptional coordinates, both polar formulas, Gale association and determinant of conic incidence. Its omitted symbolic verifications are supplemented by the independently authored certificate below.|
| LITERATURE |Dolgachev2012|The exact printed theorem, proposition and equation locators agree with the claims. The bracket-generation input, alternating-cubic proof, quartic polar-degree argument and branch determinant have their stated classical scope. The book's table is independently enumerated and does not inherit apparent printing errors in source tables.|
| LITERATURE |MaedaNagano2026|The complete relevant comparison proof is represented in its actual order: anticanonical map, root-curve analysis, converse blow-down, algebraic family, normalization, quasi-finite birational map and Zariski's Main Theorem. Distinctness, no four collinear and exclusion of complementary triples are all retained.|
| FIELD |arXiv:2611.26001|November2026 preprint status is explicit. The result is the common-open-subset comparison of Theorem5.4/Corollary5.5, with the coarse-variety versus orbifold distinction and unresolved automorphic/toroidal directions preserved. The final paragraph was narrowed so it does not accidentally describe this current comparison as classical.|

No RESULTS_CITED row is allocated to this unit.

## Independent exact mathematical certificate

The separately authored `checks/audit_005_six_sets.py` reconstructs the finite objects from definitions and does not import the writer's code. Its saved JSON result is PASS.

It enumerates all15 duads, all15 disjoint perfect matchings, and all6 decompositions into five matchings. The printed A–O and P1–P6 tables are exactly those sets. Every syntheme belongs to two pentads; every pair of pentads meets in one syntheme. All720 permutations induce different permutations of the pentads. The displayed images of(12),(123),(456), and the four synthemes E,I,K,M are correct.

The certificate constructs every dual matching and all six double-dual pentads. For each of the36 choices(s,P), the pointed map sends the other five points bijectively to the other five pentads. The printed example gives2→P2,3→P6,4→P5,5→P4,6→P3. All ten3+3 partitions yield two three-element orbits; the correspondence is equivariant under every one of the720 permutations. The stabilizer orders72,48,48 follow from the actual actions.

For the geometric model, exact golden-ratio coordinates give12 vertices,30 edges and20 triangular faces. Antipodal labeling yields12 distinct ten-triple face systems and six complementary pairs. The stabilizer of each pair fixes exactly one pentad, which supplies an independent equivariant identification. This checks the geometric interpretation without an inference based only on equal cardinalities.

The six signed face-system polynomials have a coefficient matrix of rank5. After the uniquely determined sign normalization their sum is zero; direct sparse polynomial multiplication proves that their sum of cubes is identically zero. Their span equals the rank5 span of the fifteen matching-bracket polynomials. This independently checks the specific Joubert-coordinate mechanism used in the chapter while leaving the full invariant-ring generation theorem as the stated classical input.

The rational polar example checks every printed entry, the quartic equation, sum of squares2932/3, and the exact reverse-polar scalar1440. A Vandermonde4×6 example verifies all fifteen four-column minors and all fifteen complementary2×2 kernel minors. A separate rank4 matrix with a zero kernel column demonstrates why the earlier rank-only hypothesis was insufficient; the corrected projection proof excludes exactly that failure.

Finally all twenty3×3 minors of the four-line example are computed, with vanishing set precisely123,145,246,356. The36 displayed root pairs all have square−2 and are orthogonal to the canonical class. The four indicated root curves have pairwise zero intersections. An exhaustive check of five-element collections of triples confirms that no five pairwise meet in exactly one label; the four-line example realizes the maximum four.

## Revisions and their closure

1. The original Gale sentence assumed only rank4. This permits a zero column in the2×6 kernel matrix. Root replaced it by the open condition that every four original columns are independent and supplied the correct kernel-projection proof. I reread that proof and checked its hypothesis and conclusion independently.
2. The manuscript's first pointed perspective was implicit. Root added the exact(s,P) construction and a five-entry table. Both the proof and every table entry pass the independent certificate.
3. A final sentence referred broadly to the preceding moduli descriptions as classical. Root narrowed it to the six-set duality and Segre–Igusa descriptions, keeping the November comparison's preprint status unambiguous.

## Expert and newcomer readings

Expert reading: the action conventions, exceptional cycle types, natural double dual, distinction between a chosen identification and a natural one, and stabilizer identifications are correct. The Gale construction now has the needed open hypothesis. The polar maps are stated as rational and do not claim an everywhere-defined inverse across singular strata. The plane-point comparison retains every geometric exclusion needed for a nodal anticanonical model and distinguishes the arithmetic quotients as coarse varieties from their incompatible generic stabilizer orders2and3. No new archival reconstruction or current preprint result is silently upgraded to a classical theorem.

Newcomer reading: the finite tables and the worked transposition make the exceptional action concrete before moduli spaces appear. The pointed example explains the manuscript's first question in a directly usable way. The explicit rational polar vector and six plane points prevent the algebraic-geometric continuation from being only a list of names. The current comparison is clearly separated and states its large classical inputs. Undefined square operations are explained as missing data rather than left as unexplained notation.

I visually inspected all seven temporary chapter PDF pages after the pointed and Gale revisions. The tables, formula blocks and long proof paragraphs are legible and unclipped; the fresh build has zero overfull boxes and zero missing characters. The temporary bibliography and unresolved references to future sections are wrapper limitations, to be resolved by the final global build.


## Final frozen PASS

**PASS.** All three substantive revisions and the final spacing corrections are closed. I reread the corrected source sentences, inspected refreshed PDFpages3and6 after the status/spacing edits, and inspected page3again after the last order16spacing correction. No mathematical or coverage issue remains. The unchanged ten-word normalizer gives zero matches against all French/English source pages. Frozen source SHA256: `5fe8789fe83d5fa0cb662e97cfb929c541d706852603f1b36bf1f9d1681e97ce`. All seven temporary PDFpages are covered at this source state;the final build remains free of overfull boxes and missing characters.
