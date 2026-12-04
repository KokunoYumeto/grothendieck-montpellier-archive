# Independent audit of unit 012

Auditor: continuation maps_writer, GPT-6 Astra Pro, inherited effort; 4 December 2026. Writer: root. The auditor did not draft this unit.

## Decision: PASS after the two source-coverage repairs

The substantive frame and topos arguments pass the mathematical review. The first review requested two short source branches from scan 023: preservation of coproducts in the E argument as well as C, and the reduction of an arbitrary connected groupoid to BG. Both are now supplied and independently checked. The first uses coordinatewise diagrams and natural transformations in the product of the underlying categories. The second uses an object c, its automorphism group, and chosen transports, with independence up to natural isomorphism. These complete the source branches without changing the main theorem.

First reviewed chapter SHA-256: `4c571884ec8a9f623e187853fa8c20dbf25abf8d7ac400fd65bef30de911287e`.

Final reviewed chapter SHA-256: `808277df7460da682b8ed26ab894a7e8af3e34881a1bf103a7fd8c0da7123cc5`. Final PDF SHA-256: `5678b3157b9781bedde1b1dfe4dad1d174b8f7fee7b52c548cd63ecf1fe1dbd6`.

## Actual independent source consultation

Read the complete French and English of the four assigned leaves 161-6/013,014,016,023, rather than relying on writer rows. Inspected all five pages of the source-render selection, including 017 for its graphic transition to the following unit. The text of 017 contains long TikZ code, whose combined display was truncated; no complete reading of that code is claimed. Its complete rendered graphic page was viewed. It is not one of this unit's four assigned rows. The arithmetic work on 013 is assigned elsewhere and the chapter correctly cross-refers to it while treating the inverted lower-margin frame conditions here. The cancellation marks on the frame and topos drafts are explicitly retained as source status.

Independently read Pitts, *On product and change of base for toposes*, printed pp. 43–53 in the primary PDF/text at `external_sources/Pitts1985.*`, with all formulas and diagrams on pp. 45–53 checked visually on nine complete page renderings. In particular: Lemmas 1.1–1.2 and Corollary 1.3, the Yoneda/coend extension; Definition 1.4 and Proposition 1.5 with complete proof, factoring through sheafification exactly when covering sieves are inverted; Proposition 2.1, separate cocontinuity; Theorem 2.3 and full proof pp. 50–52, the product-site description and Fubini/coend argument; and the presheaf change-of-base diagram p. 53. The remainder of the paper was not read and is not used in this audit. Actual source URL and SHA agree with `work/012_Pitts_fetch.json`: https://www.numdam.org/item/CTGDC_1985__26_1_43_0.pdf , SHA-256 `0bd8ca7a0cde0f0cb6ba395183e98a221a0608e94d6fae5ddb1f6fd56c123ebe`.

## Mathematical checks

1. Rectangular generation forces the proposed extension uniquely. Distributing two joins and using the product of rectangles proves binary-meet preservation in both directions. The top rectangle gives the unit. Under the separation condition, restricting to each coordinate gives its prescribed map, and specializing to zero gives bottom preservation. The two coordinate maps are jointly epimorphic; the chapter correctly avoids the stronger individual claim in the source.

2. The simultaneous grid-refinement condition really is sufficient for arbitrary-join preservation: each rectangle summand under a cover splits into the grid, and each grid term is below a chosen image-cover term. Monotonicity supplies the opposite inequality. The chapter treats the unproved general refinement as a missing hypothesis verification, not a theorem proved by its extension formula.

3. Independently recoded the finite model with integer bitsets in `checks/audit_012_products.py`, rather than merely rerunning the writer's selected example. Enumerated all 1,296 pairs of coordinate maps from the four-set into the two-set and three-set, and all 64 inputs for each pair: 82,944 join-of-rectangles/inverse-image comparisons. Every comparison passes. There are exactly 1,296 different resulting universal maps. For the chapter's selected pair, all 16 output values have fibre size four and the worked two-cell value is {0,2}. The separate coordinate restrictions recover the original maps. This certificate checks the finite case only; the general proof is audited separately.

4. The finite-support cylinder construction preserves the empty meet and closes under binary intersection. In the infinite binary product, the all-zero singleton has empty interior, so the frame meet of the coordinate-zero opens is empty while their set intersection is not. This makes the source's finite support meaningful rather than cosmetic.

5. The functor between valued-presheaf topoi has the correct variance. Its right adjoint is Ran_(f^op) in E' after applying g_* objectwise. A map from g^* precomposition to X is successively adjoint to a map into g_*X and then into that Kan extension. The comma arrows are f(c)→c' in C', as written. Since g_* preserves limits, the alternate order with the E-valued Kan extension gives the same right adjoint. For an elementary check, evaluation at 0 in the arrow-presheaf category has right adjoint X→X, while evaluation at 1 has right adjoint X→1, exactly as the comma formula predicts.

6. Both projection adjunctions are correct: copowers of the terminal E-object versus objectwise global sections, and constant diagrams versus their limits. The limit of A1→A0 is A1. In the group case the limit is the fixed object; this uses all group actions, not merely torsors. The requested connected-groupoid sentence will explicitly connect that calculation to the complete source branch.

7. Currying is an equivalence on objects and natural transformations, with the two coordinate projections identified correctly. All four values and the four restrictions in the square are specified and its composites agree. Pitts' product-site theorem gives the general Grothendieck-topos result; trivial topology on C leaves exactly the sheaf condition in D. The proof source supports the asserted geometric product, not just an equivalence of bare diagram categories. Topos coproducts and products of underlying categories are distinguished correctly for the C decomposition; the analogous E decomposition is the other requested completion.

## Row and reader review

The six original assigned rows were checked individually, with decisions in `012_independent_rows.tsv`; the newly added Pitts citation is checked as an additional row. As an expert, I checked the frame extension, exact hypotheses, covariance, adjoints, and product-site theorem. As a newcomer to this topic, I followed the six-cell table, infinite-cylinder example, arrow diagram, group example, and commuting square in their stated order. Definitions precede their use, and the geometric product is explicitly distinguished from the underlying categorical product. The two omitted source branches are completeness repairs identified by the row audit.

All seven initial unit-PDF pages were viewed individually, and revised pages 4–7 were viewed again after the two additions. Equations, tables, and square diagram are readable, with no overflow or collision. The final seven-page wrapper has six prose pages (the last containing the concluding paragraph's two remaining lines) and the temporary bibliography; final book pagination is a separate assembly check. The standalone cross-reference to the existing cyclotomic section is expected to be unresolved in the wrapper. The fresh exact ten-word scan on the final hash reports zero matches. All six assigned rows and the added Pitts citation now pass.
