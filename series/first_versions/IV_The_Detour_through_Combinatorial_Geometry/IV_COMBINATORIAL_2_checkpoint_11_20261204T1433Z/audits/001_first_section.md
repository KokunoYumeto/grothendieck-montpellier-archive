# Independent audit of the first complete section

Auditor: `/root/read_maps`, GPT-6 Astra Pro, independent of the writer `/root`.
Date of this edition: 2026-12-03. Audit performed across 2026-12-04 01:02–01:15 UTC.
Section: `sec:icosahedron-from-a-flag`, `chapters/001_icosahedron.tex`.
Initial audited SHA-256: `d65021c86968b97847c1fa48a94a83c3fb54368b38583ce614c618d8a6c66793`.

## Current gate: PASS

**The independently revised first section passes Part E's first-section gate.**
Final audited SHA-256: `130a36cf926d516d542795dfd662df12d9e1b4598e9274caeb728e811b1ebcef` (286 lines).
The explicit re-audit below, completed at 01:16 UTC, supersedes the historical initial revision decision. All required revisions have been checked in the revised text and the extended exact certificate passes. Subsequent sections may now be drafted to this standard, subject to their own independent audits. This is a section gate, not a claim that the remaining book or Part D is finished.

## Initial gate decision

**REVISE, then re-audit.** The mathematical construction and every displayed numerical computation pass. The draft is a complete worked construction, not an abstract or a list of statements. Four concrete coverage/record revisions are required before the first-section gate can pass:

1. Define the six-point cap and explain its full orthogonal stabilizer, the dihedral group of order ten. The existing cyclic stabilizer argument supplies only the rotation half of the statement promised by READING 161-6/006. Reflection in the plane spanned by `u,v` sends `p_i` to `p_{-i}` and conjugates the cap rotation to its inverse. Its two cosets give the full stabilizer.
2. Explain the full orthogonal symmetry group as `G^+ × {±I}`, of order 120. This is expressly promised by the sole first-section assignment of READING 161-6/008. Central inversion preserves the set, reverses orientation in dimension three, commutes with every rotation and supplies the second component. The ordered-face action may be developed in the next section, where READING 009 is also assigned.
3. Correct the first reader plan in OUTLINE: it currently promises a half-turn exchanging an adjacent pair, whereas the draft correctly uses the manuscript's different cap rotation `gamma`. Retain the completed source calculation and update the plan to describe it. The discrepancy is an editorial plan mismatch, not an error in the displayed matrix.
4. Add an explicit archive locator for 75/031 at the programme discussion. Its conceptual transition is present, but this separately assigned primary page is not yet identified in the section's archive references.

The writer has been sent these revisions. No subsequent book section should be written until the revised first unit receives an explicit pass.

## Primary material personally reopened

The auditor reread every line in French beside the corresponding English for 161-6/002, 004–009, 018 and 75/031. The assigned extra page 009 was included because the global READING/OUTLINE rows share it between this unit and the next. Page 75/031 was included after inspecting the exact row assignment, although it was not named in the short audit request. STATUS marks all these English pages current; the differing physical line counts of 018 were respected rather than assuming numerical alignment.

The full TikZ content was read. Fresh source renders were then inspected visually for 161-6/004 (the tangent and spherical-triangle diagram), 161-6/018 (the tangent-plane/ray arrangement and the latitude sketches), and 75/031 (the two detached marks and the lower marginal shape, none of which asserts additional mathematics). The cover 002 has no mathematical figure. The render copies remain outside the deliverables.

The auditor also personally read Davis, Appendix B.1–B.3, printed pages 421–428, including the proofs of Lemmas B.1.3–B.1.5 and Theorems B.2.3/B.3.1, from `source/library/Davis2008/Davis2008.txt`. This rechecks the actual scope of the citation. No independent rereading of Davis §§6.3–6.5 is claimed here; root's separately documented proof reading covers those portions of the shared literature row.

## Every assigned record row

| Record and row | Assessment against current section | Disposition |
| --- | --- | --- |
| READING 161-6/002 | Documentary cover only; no mathematical statement is invented from the lending annotation or uncertain names. | PASS as documentary assignment. |
| READING 161-6/004 | Oriented tangent flag, unique rotation between flags, both chord-square calculations and equal-chord reduction appear explicitly. The misleading source use of “doubly transitive” is not repeated. | PASS. |
| READING 161-6/005 | The noncollapsed condition is stated; the pentagonal angle gives `c=1/sqrt(5)`, `s=2/sqrt(5)`; all twelve vertices are written and proved distinct. Squared length and length are kept separate. | PASS. |
| READING 161-6/006 | The new cap and cyclic stabilizer are proved, but the claimed full dihedral stabilizer has not yet been explained and “cap” deserves an explicit definition. | REVISE R1. |
| READING 161-6/007 | Matrix columns agree with the primary page. Every positive vertex image is supplied, the remaining images follow by linearity, and the unfinished source column is completed correctly. | PASS. |
| READING 161-6/008 | The 30 edges, 20 triangular facets and regular action on 60 ordered adjacent pairs are proved. The additional promised full orthogonal stabilizer is absent. | REVISE R2. |
| READING 161-6/009, shared with `sec:icosahedral-symmetry` | The rotational order and ordered-edge argument are treated here. Ordered face triples, pointed frame quotient and graph-automorphism reconstruction are obligations of the next shared section unless explicitly added here. The next section is already assigned this same page. | PASS for current partial allocation; later shared obligations remain open and must not be silently counted complete. |
| READING 161-6/018 | The repeated chord calculation is integrated with 004–005. Correct pentagonal angles are used, rather than copying the isolated `pi/4` error. The margin's abandoned numerical inequality is not promoted into a claim. | PASS. |
| READING 75/031, shared with other later sections | The opening and ending explain the movement from real coordinates to combinatorics, five objects and arbitrary ground rings. The historical programme is not falsely presented as a proof or as a modern novelty claim. Add the missing page locator. | REVISE R4; mathematical scope otherwise appropriate. |
| IDEAS `I1616-tangent-icosahedron` | One tangent flag is used to construct the vertices; the complete distance table yields 30 edges and 20 facets; the cap move gives all 60 oriented-edge positions. The example is actually calculated. | PASS. |
| RESULTS_CITED | No row is assigned to this unit. It imports no purported new own theorem. | PASS, empty allocation rather than missing data. |
| LITERATURE `Davis2008`, shared | Appendix B.1 defines maximal flags/chambers and proves free automorphism action by adjacency propagation; B.2–B.3 connect regular convex polytopes to finite reflection groups by barycentric chambers and parabolic unions. The draft's contextual citation is accurate and stays within this scope. The direct cap proof does not rely on a false arbitrary-incidence realization theorem. Other shared applications and the detailed chamber treatment remain for later sections. | PASS for the contextual use in this unit. |
| FIELD | No individual field work is assigned to this unit. The final paragraph explicitly directs integral-model developments to their own later sections. It asserts no new unverified field theorem here. | PASS. |
| OUTLINE reader plan | The source cap move is fully performed, but the plan still describes a different half-turn. | REVISE R3. |

## Independent mathematical check

The separate exact certificate `checks/audit_001_icosahedron.py` was authored by the auditor from the displayed data and run successfully. Its output is in `checks/audit_001_icosahedron.txt`. It uses exact radicals and symbolic equality; its symmetry enumeration uses permutations of the actual twelve points.

1. **Local equation.** Cancelling `1-c` in the nonzero equal-chord equation gives `1=(1+c)(1-a)` and `c=a/(1-a)`. For `0<theta<=pi`, a noncollapsed Euclidean triangle requires `theta>pi/3`; the stated endpoint collapse is correct. The principal pentagonal values and the two positive squared chord lengths are correct. Their sum is 4 and product 16/5.
2. **Metric and adjacency.** Exactly 30 unordered pairs have inner product `c`, 30 have `-c`, and six are antipodal. Every vertex has five neighbors. The displayed neighbor lists agree with the exact pair table.
3. **Faces.** The displayed four five-element families are distinct and are exactly the twenty three-cliques of the short-edge graph. Each of the thirty edges occurs in exactly two listed triangles; each vertex link is a five-cycle. The corrected middle-belt family agrees with the geometry and avoids the wrong subscript on primary 008.
4. **Supporting planes and exhaustion.** For each listed face, its vertex sum has scalar product `1+2c` on the three vertices and at most `3c` on every other vertex. Since `c<1`, the support is strict. The set spans three-dimensional space. Facet adjacency of a convex polytope is connected (a generic boundary path crosses edges away from vertices), so the twenty faces form a closed nonempty union of components and exhaust the boundary. The argument does not misuse Euler's equality as a recognition theorem.
5. **Cap move.** The matrix is orthogonal with determinant one. The exact positive-image table is `u→p0`, `p0→−p2`, `p1→−p3`, `p2→p1`, `p3→u`, `p4→p4`. Its negatives are correct. The source's incomplete `gamma p1` line has not been copied uncorrected.
6. **Group action.** The two generated permutations have closure of size sixty. The orbit of `(u,p0)` has all sixty ordered short-edge pairs; its stabilizer is trivial. The rotation pole stabilizer has size five. Adding central inversion gives exactly 120 permutations, pole stabilizer ten, and a free transitive action on the 120 ordered face triples. The latter checks support required revision R2 and the next section; the current draft has not yet explained all of them.
7. **No premature exceptional-group conclusion.** The text correctly distinguishes order sixty from identification with `A5`. The five-object action is promised for the next section rather than inferred from cardinality.

## Source status and prose boundary

The section's prose is freshly organized around a local-to-global construction. It does not quote the French or English, or follow their sentences. The exact ten-word normalization from the unmodified supplied `series_done.py` was applied to this chapter against all supplied French and English pages: **zero matching runs**. This check retains the validator's treatment of mathematical tokens and does not filter away inconvenient symbolic matches.

The source errors most relevant here are already in global READING_FLAGS: 004/15 (meaning of the orthogonal action), 005/34 (radius versus squared chord), 006/10 (new cap centre), 007/30 (missing transformed basis vector), 008/22 (mixed-face subscript), and 018/68 (`pi/4` versus `pi/5`). None contaminates the current displayed calculations. The source's graph-automorphism orientation error on 009/14 is not yet used; the next unit must use the full group there.

The isolated `\hispassage{icosahedron-tangent}` hook is appropriately placed after the local calculation. Its candidate row selects French 004/17–47, a complete passage with balanced display/TikZ boundaries, and the corresponding English was read. The actual module generation and two final PDF builds remain Part D work; this unit audit does not certify an as-yet-unbuilt GitHub version or a final global source merge.

## Expert and newcomer readings

**Expert reading:** the exact coordinates, supporting hyperplanes, permutation table and action counts are sound. All cancellation and orientation assumptions needed for the calculation are visible. A convex realization is established before symmetry is used; the calculation has no circular appeal to a pre-existing regular icosahedron.

**Newcomer reading:** the opening gives a concrete question; the sequence local frame → equal chords → twelve points → incidence → supporting planes → cap movement → free action is easy to follow for the intended algebraic geometer. The middle belt is explicitly explained. Definitions of the cap and its reflections will remove the only important terminology/coverage omission. The proof can be followed without a perspective figure, although an original schematic could later help readers; a figure is not a gate requirement.

An optional improvement is to replace “the familiar fifth-root identity” by the one-line trace calculation `t=zeta+zeta^{-1}`, `t^2+t−1=0`, with the positive real root chosen. The radical value is correct as written, so this is not a mathematical defect. The subsequent arithmetic sections should cite back to this trace mechanism rather than assume the same choice of positive square root over general rings.

## Re-audit log

At 01:16 UTC the auditor reread all 286 lines of the revised chapter, including the unchanged computations in their new narrative context. All four requirements are closed:

- R1: the six-point cap is explicitly defined. Its apex is recovered from the restricted graph by degree five versus degree three. Orthogonal cap symmetries therefore fix that apex; the reflection in the `u,v` plane reverses pentagonal indices and conjugates the fifth-turn to its inverse. The group is correctly identified as the dihedral group of order ten, with cyclic rotation subgroup of order five.
- R2: central inversion, its orientation sign in dimension three, its centrality and its disjointness from the rotation subgroup are stated. These give the direct product and order 120. The following section is explicitly identified as the place for the five-object/face-flag description.
- R3: the writer retained both the complete source `gamma` calculation and the half-turn originally promised by the plan. The half-turn matrix is symmetric, squares to the identity, has determinant one, fixes exactly the line through `u+p0`, and has the displayed six positive-vertex images. Thus the original OUTLINE promise is now fulfilled without changing the plan.
- R4: the course-programme paragraph now carries `archive{75}{031}`. Its final punctuation was checked in the frozen file.

The certificate now also verifies the half-turn's twelve images and its fixed axis, and the reflection's reversal of pentagonal indices. It again verifies every pair, triangle, incidence and action, and again reports zero ten-word matches against all supplied French/English pages. Its output SHA-256 agrees with the frozen chapter above.

**Final expert reading: PASS. Final newcomer reading: PASS. Record-to-text audit for this unit: PASS.** The shared obligations of 009 and Davis remain precisely identified for later units; none is falsely certified here. Parent's separate five-page layout inspection and final two-version integration remain outside this independent mathematical gate.
