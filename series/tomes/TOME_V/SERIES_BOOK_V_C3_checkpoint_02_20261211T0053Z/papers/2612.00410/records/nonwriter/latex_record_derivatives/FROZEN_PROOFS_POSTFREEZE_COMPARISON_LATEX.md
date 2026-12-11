# Full post-freeze comparison of the two statement-led singular-fibre proofs

Reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro mode; `/root/archive_inventory`.

This is a nonwriter comparison after both freezes, performed with extensive disclosed exposure to the main construction, the explicit five-dimensional predecessor, the human-source comparisons, the Cannon examples and the C5 consequences. It is not a new independent derivation by this reviewer. The frozen proof bytes have not been modified.

## 1. Exact inputs and actual coverage

The all-dimensional directory is `/home/agent/work_SERIES_BOOK_V_C2/statement_only_singular_all_dimensions/`.

| File | Bytes | Lines | SHA-256 |
|---|---:|---:|---|
| DERIVATION.md | 37417 | 665 | `4a50ef986e1ad5d1f502364c35705f2a4bf35688635be530125c1e692f40b595` |
| ASSIGNMENT.md | 2804 | 38 | `35030b13deae46160044624274f8e2225fa07a1defbbe09d3e4c498510c7e68a` |
| EXPOSURE.md | 2083 | 24 | `ad4304befee2e898b7bf5ed7a4a965b0bfcda5c3826d6151a0e7f6524641c7b2` |
| ATTEMPTS_AND_AUDIT.md | 7184 | 88 | `4388d761ab90675ccbbfbe38af4cae63a4a5a9f45709207362c9ff37326420bf` |
| IMPORTS.tex | 3526 | 69 | `2af90344b0c63a5ac64fb0039aca051543ad234bb7dd769ccf3bab44ffbf4e52` |
| FINAL_STATUS.md | 2149 | 34 | `a1e3a4ced357731e9eb6c7ccc34da980fe8f1351e226bdc86d48fd4d3d5a7701` |
| FREEZE_RECEIPT.tex | 1566 | 36 | `7fd0970a9a121ebd04b0c896488cfef0f1bee87a33f5789da7eb26a2c36a73ab` |
| MANIFEST_SHA256.json | 1147 | 37 | `9781b80c948777840d99547dfe08816909d9198c1ebf63588eef6ab8f5f494f3` |

Every file in this table was read entirely. The 665-line derivation was read in the ranges 1–180,181–355,356–530,531–665. Its freeze records **2026-12-10T18:01:50Z**. The exposure and assignment restrict its author to its own work and exact supplied import statements before that freeze. This reviewer checked those records and the actual hashes; it does not turn that record into a claim of a human-independent proof.

The low-dimensional directory is `/home/agent/work_SERIES_BOOK_V_C2/statement_only_low_dimensions/`.

| File | Bytes | Lines | SHA-256 |
|---|---:|---:|---|
| PROOF.md | 24617 | 377 | `48fff7a8cb2378aacb3742de559171e529f1495ae2e17bbce9df3456ce55139e` |
| ASSIGNMENT.md | 1699 | 26 | `d9f0a9b10e72f57e946edcca4f81b14a5a15af8afcb14d9d22522ae2081e0ad3` |
| EXPOSURE_LOG.md | 2382 | 23 | `e6a2e488408a5f826471b8849449bc9782314a60ef9f7bc5727473ddbbb7596f` |
| FROZEN_MANIFEST.md | recorded in file | recorded in file | `f77ca3f8716179e7fdfaed0f2202d02bb3abe84959b45226d7446adc4fa5c08a` |

Every low-dimensional file was read entirely. The proof was read in the ranges 1–205 and206–377. Its freeze is **2026-12-10T18:21:18.160732Z**. Its assignment starts from a **smooth** compact contractible page, in dimensions0–3. This review does not expand that assignment to arbitrary PL pages without an additional argument.

## 2. All-dimensional proof: checked steps and comparison

### Pages and standard sources

The proof does address the case \(n=4\). It starts from the supplied Mazur handle description and proves that the attaching circle in the five-dimensional stabilized handle boundary can be moved to the standard degree-one circle. The parameterized immersion condition has bad-jet codimension4 over a two-dimensional source; the equal-time double-point condition has domain dimension3 and target codimension4. The relative endpoint collars and the uniform near-diagonal separation are included. The ambient isotopy transports the whole framed attaching neighbourhood, so the one transverse belt intersection invokes the stated Milnor cancellation theorem with its actual hypothesis. This yields \(W_4\times I\cong D^5\) without importing the higher-dimensional product theorem in dimension5.

The spin construction in all larger dimensions has the claimed contraction and boundary fundamental group. The explicit strong deformation of the page onto the chosen boundary disk, the gluing intersection and van Kampen maps have the required domains. The higher-dimensional stabilized disk uses the supplied Milnor result only in its permitted dimensions. The boundary collar map gives the double identification, rather than replacing a homeomorphism by an unproved diffeomorphism.

### Smooth local block

The frozen proof constructs its radial coordinates on the pre-existing rounded product block. Its inward field has height component \(-t\partial_t\); the exponential flow coordinate and \(r\longmapsto-\log r\) have the inverse and endpoint behavior written in the proof. In those coordinates the height is \(r\tau\). Replacing \(r\) by a positive strictly increasing flat function gives a function smooth at the cone origin, with all jets there zero. Away from that origin, either a tangential derivative of \(\tau\) is nonzero or the radial derivative is nonzero. The origin is exactly the one critical point. The exterior collar agrees with the unmodified projection, and the regular levels are identified with the outer sphere by the stated gradient-flow and collar maps.

These are the same prescribed quotient fibres as in the article: the quotient of the block by \(W\times\{0\}\) is identified by the radial flow with the cone on its boundary. Both constructions factor through that quotient and write actual inverse maps on its complement. The frozen route supplies a direct independent construction from the statement-level inputs; the published route additionally gives a chosen smooth-to-PL source conjugacy. The latter is reviewed in the article itself and is not silently attributed to the frozen assignment.

### Strong regularity and all four controls

The positive and zero levels inside a small block are compared by the maps denoted \(b_c\) and \(a_c\): on the cone, \(b_c([l,s])=C_c(\ell_c(l),1-s/R)\); on the target collar, \(a_c(l,t)=[\ell_c^{-1}(l),R(1-t/\gamma)]\), with the rest sent to the cone point. The seam values agree, so these are continuous on the displayed glued domains. Their composites agree with the identity on the boundary. Extension over the finite cells into the contractible local target supplies the two relative inverse homotopies. Each point and each entire homotopy track lies in the chosen small block, whose quotient diameter is less than the prescribed error. The outside map is the exact height flow. Consequently both maps and both inverse homotopies meet the four strong-regularity estimates, rather than only giving uncontrolled homotopy equivalences.

The finite family of disjoint base arcs causes no new overlap ambiguity: the block modifications agree with the original projection in their outer collars and all maps outside their union are the unchanged ones. The supplied Ferry statement then applies to compact ANR fibres with these controls. The complete selection-space proof of Ferry used by the article is a separate reviewed argument; the frozen proof properly treats Ferry's exact theorem as a registered import.

### PL block and all local charts

The frozen proof realizes its cone block by \(\kappa=\varphi^{-1}C(\varphi|_P)\) and agrees with the chosen standard ball map on the boundary. The regular affine interval chart is used only in its supplied scope. The weighted cone-coordinate formulas give affine barycentric coordinates on each cone simplex; division in a choice of representatives does not change the affine weighted coordinates.

At the cap-side corner, the map \((A,B,s)\longmapsto(A+s,B-s)\) has the written two-branch inverse. The branches meet at the same point on the common seam, cover an open product neighbourhood, and make the height a coordinate. The face-poset identification of each sliced polytope is replaced by the specified barycentric simplicial map, so the regular-fibre identification is PL and fixes the boundary. The outer collar rescaling has the displayed inverse and matches the exterior. The finite vertices converge as the level varies; on the shrinking collar the explicit rescaling tends uniformly to the identity. This proves the required small-displacement comparison, including the top and bottom cap regimes.

The later author's use of the corner formula after the freeze is recorded in its chronology. That use does not move the freeze or make the article's later formula an earlier independent derivation.

### Verdict at this exact assignment

The all-dimensional proof is complete for its stated smooth and PL constructions, all \(n\ge4\), every finite nonempty set of prescribed values, exact singular-point count, standard regular fibres and Hurewicz conclusion relative to its registered human imports. No remaining mathematical gap was found in this full read. It does not by itself claim the article's complete selection-space repair, complete source-comparison bibliography, or every additional consequence; those were separately reviewed.

## 3. Low dimensions: checked maps and exact scope

The proof derives the orientation of the contractible smooth page by the orientation double cover and a lifted contraction. The singular-prism contraction, pair long exact sequence and duality determine the integral homology of its boundary. The imported duality matches Hatcher Theorem3.43, printed p.254, with \(A=\varnothing\), \(B=\partial W\), \(R=\mathbb Z\), and degree \(k=n-i\); that primary statement has now been checked directly in text and native page image.

For \(n=1\), the boundary has two points. For \(n=2\), the connected closed one-manifold boundary is a circle. For \(n=3\), the orientable closed surface boundary has zero first homology. The proof gives an explicit nonzero cycle for every positive genus: a selected edge maps with winding1 to the circle, the paired attaching word extends, and the winding difference vanishes on two-boundaries. Thus its genus is zero. The use is only of the boundary classification, with no claim that an arbitrary contractible3-manifold has already been classified as a ball.

The double chart has the two collars glued with coordinates \(\pm t\), with actual inverse branches. The quotient relation is closed, and the chosen saturated neighbourhood gives a homeomorphism with the open cone on the boundary. For a sphere identification \(\theta:\partial W\longrightarrow S^{n-1}\), the final mutually inverse maps are

\[
\Phi(qc(b,t))=\frac{t}{\epsilon-t}\,\theta(b),
\]

and

\[
\Psi(v)=qc\!\left(\theta^{-1}\!\left(\frac v{\|v\|}\right),
\frac{\epsilon\|v\|}{1+\|v\|}\right),\quad v\ne0,
\qquad \Psi(0)=\ast.
\]

The uniform collar neighbourhood supplied by compactness of \(\partial W\) proves continuity at0; elsewhere the formulas are ordinary continuous inverses. The \(n=0\) double and quotient are treated separately: a two-point0-manifold is unchanged by collapsing its one-point half, and the relevant chart is \(\mathbb R^0\). The remaining quotient points lie in the interior of the other page. Hausdorffness and second countability are supplied, so the conclusion is a topological manifold, not merely a pointwise collection of charts without separation properties.

Verdict: the complete proof passes at its actual scope, smooth compact contractible pages in dimensions0–3 and their underlying quotient spaces. It is a control on the page-collapse construction. It does not classify all maps with low-dimensional singular fibres.

## 4. Relation to the manuscript's falsification controls

The reviewed manuscript also proves the disk-page control by an actual sphere quotient map, and the equatorial-band failure by an explicit wedge-of-two-spheres quotient. The latter has top-dimensional homology of rank2, whereas its nearby regular sphere has rank1. The written path-lifting transports for a Hurewicz fibration are homotopy inverse maps between these fibres, which would force their homology ranks to agree. This verifies the intended failure and does not infer it merely from a picture or from a claim that the fibres look different.

The complete article also proves the Cannon product chart and the smooth/PL regularity criteria. These are retained source clauses and separately read in full; the two isolated proofs are not presented as covering every one of those additional statements.

## 5. Review chronology and limits

This report is written after the actual bounded full reads and after the frozen hashes were rechecked. It preserves the earlier freezes and exposure logs. It records a favourable mathematical comparison at the exact scopes above. A final assembled-article hash, the final title/abstract/bibliography delta, the full PDF visual inspection, and the final gates0/3/5 receipt remain distinct checks and are not pre-certified by this report.
