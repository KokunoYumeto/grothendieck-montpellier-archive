# Unit 022 writer audit

Status: **WRITER PASS — independent audit PASS closed.** Writer: GPT-6 Astra Pro, maps_writer, inherited effort. Date: 4 December 2026.

Frozen source: `chapters/022_dessins_cyclotomic_transport.tex`, SHA256 `2a8a9d085d5794d1f2ad7eb479cfc71b4f70b463d893253d6be0ba0d6a6dd5a7`.

Standalone PDF: `tmp/unit_builds/022_dessins_cyclotomic_transport/022_dessins_cyclotomic_transport.pdf`, SHA256 `2fb076b5d41913b713b42d78924ae255d5b7eaab98c1a9e7320136cb431bda78`, 11 pages, 194440 bytes. The parent integrates its bibliography and other-section cross-reference in the book; the standalone placeholder bibliography is intentional tooling output.

## Coverage and actual sources

The chapter covers all three original destinations (Jones2013, Guillot2014, FIELD2611.01472v1) and three added primary sources. `work/022_writer_rows.tsv` records a distinct substantive treatment for every row. The explicit reader-plan obligations are all met: both small polynomial obstructions, the full degree-twenty cover and seven classes, every model and exact field, core-free general-prime theorem, unique-transporter cocycle and descent, three different fibre constructions with a nonzero-transporter example, and the complete prime-seven enumeration. There are no assigned HIS leaves or passage hooks in this unit.

`work/022_source_reading.md` gives the actual used proof scopes and version boundaries. The full 889-line recent source was read, its actual posted PDF fetched and every used table/equation page viewed. The source remains explicitly unrefereed. The old unrun enumeration boundaries have actually been closed, without altering the original reader rows. Primary classical proof texts, including Jones's simple-product argument, Guillot's full invariant proof, the conditional Wilson theorem and the marked-point descent torsor proof, were consulted before writing. The external Völklein citation is not represented as a fresh original-proof reading. An unavailable Southampton PDF is recorded as unavailable; the actual paper text was read through its repository rendering.

## Expert proof review

The mathematical conventions are coherent: target marking fixed; coefficient conjugation acts on both curve and function; left cosets gH with left branch actions; S(e_i)=e_{i-1}; semilinear kappa relation; inverse exponent for forward local rotation transport; the sign in the unique transporter b(k); and separate domain and codomain for transported fibres. The normal-closure hypothesis precedes the quotient classification. The full fixed fields and the function t are recovered, rather than only birational equations for an unspecified curve.

The general-prime result is explained by valuation independence, full deck-group degree, core/normalizer calculation, uniqueness of b, its cocycle and function-field descent. Exactness of the field follows from lifting quotient isomorphisms to their common normal closure. The chapter excludes H=0 and nonzero stable subspaces where that proof fails. The distinction between tangential and ordinary rational fibres is supported by the elementary Eisenstein example t=2.

The characteristic-cover construction is supplied with an explicit descent justification. The nonabelian-simple product assertion is proved by maximal normal subgroups and induction, with no imported large-group classification. Both polynomial examples include critical-value normalization, nondegeneracy and an affine-normalization proof of nonisomorphism. The S6 outer-automorphism cycle-type obstruction is explained by its transposition stars and conjugacy-class sizes.

## Exact verification

`checks/022_transport_examples.py/.json` passes. It independently constructs the finite objects and verifies 14 degree-seven labelled pairs, 2 classes and 168 simultaneous-powering cases; 18 degree-six labelled pairs, 3 classes and three monodromy groups of order 720; 35 planes at five and 651 at seven; all 686 actual passports; 2258 transporter cocycle relations and 468992 P/Q coset group-law checks; 16 quotient-ring model identities and 7 annihilator bases. The general theorems also have prose proofs; these finite checks are not substituted for a proof over all primes.

The earlier polynomial assertion failure was a structural SymPy expression comparison, repaired by exact zero-difference comparison without relaxing a mathematical condition. The full certificate was then rerun successfully. The separately reported printed Bétréma–Zvonkin scalar slip is in `work/022_new_findings_amendment.md`, pending a second check; it is not promoted into a new chapter theorem.

## Reader and visual review

All terms needed for the examples are defined before use. The main table lists all seven subgroups, not only their genera; the six quadratic-field coefficient rows and the rational model are complete; the prime-seven table explains the difference between cyclic classes and Galois orbits. The three fibre maps are separated by their objects, and a shifted subgroup makes the distinction visible.

All eleven pages of the penultimate build were personally viewed. The final change widened the first model table's column spacing; final page 6 was then personally re-viewed. All other final pages are pixel-identical to the already viewed pages at the same 1.25 render scale, as recorded in `work/022_layout_final_comparison.json`. No clipped or overlapping content remains. The final build has no overfull boxes and no missing characters. The final exact ten-word scan gives zero matches.

## Handoff

Rings is the assigned independent auditor. The source is frozen while that review runs. Root receives the row, literature, field and search amendments for later integration; global inventories and OUTLINE have not been edited here.

## Independent-audit wording repair

The auditor correctly identified that gH denotes left cosets. The sheet-label sentence now says left cosets; all formulas and proofs are unchanged. The clean eleven-page rebuild was compared at 1.25 scale with the previous freeze: only page 9 changed. That page was personally viewed in its entirety, with no layout issue.

The final citation repair replaces the mutual-centralizer lemma locator by equation (2) and the proof of Theorem 1, pp. 519–520, for the local cyclotomic multiplier. Only page 2 changed; it was personally re-viewed after the clean rebuild. Rings independently closed PASS on these exact final source and PDF hashes.
