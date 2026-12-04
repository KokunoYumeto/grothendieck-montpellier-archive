# Independent audit of unit 015: incidence, thinness and flags

Auditor: `/root/read_quadratic`, GPT-6 Astra Pro, independent of writer `/root/read_maps`.
Audit date: 2026-12-04 UTC; edition date remains 2026-12-03.
Files: `chapters/015_flag_actions.tex` and `chapters/inserts/015_maps.tex`.

## Decision

**Mathematical and record coverage: PASS. Expert reading: PASS. Newcomer reading: PASS.**

This decision includes the complete insert on the 120 icosahedral flags and the general dihedral local stabilizer calculation. It is a section audit, not certification of the final combined book, bibliography, passage modules or two final PDFs. The cross-unit references shown as question marks in the standalone build must resolve in the combined book.

The final file hashes and the closure of the final terminology correction are recorded at the end. No other mathematical revision is outstanding. A separate exact certificate, authored independently from the writer's program, is saved as `checks/audit_015_flags_quadratic.py`, with successful output in `checks/audit_015_flags_quadratic.json`.

## What was actually reread

The auditor personally reopened the full French and corresponding English of all 24 assigned primary pages:

- 76/003–005;
- 70/057;
- 87/030, 031, 033–035, 037, 040–041;
- 86/010–017;
- 72/032, 034–036.

The complete primary text was read, including margins, cancellations and TikZ source. The additional context pages 87/028–029 and 036 were also reopened in full; their principal allocations remain later units on convex faces and flag geometries. They are not silently counted as obligations discharged wholly by 015.

Source diagrams were independently inspected visually for 87/031, 034, 040–041, 72/034, 86/016 and 70/057. The retained renders are the writer's transient render products, inspected directly by the auditor. In particular, the disconnected contours on 87/031 support the possibility of disconnected flag graphs, not an assertion that the drawn polygons themselves have the triangle and quadrilateral counts of the new worked example. The cancelled cone/interval drawings on 87/041 have not been used as a manifold recognition proof.

Every line of the completed chapter and the insert was read. All 13 pages of the standalone PDF were independently inspected visually. Pages 1–12 contain the exposition; page 13 is the build tool's temporary bibliography. The final combined bibliography is a separate integration obligation. The available build report records no overfull boxes or missing glyphs.

## Every assigned record

| Record | Treatment checked | Assessment |
| --- | --- | --- |
| READING 76/003 | Adjacent relations on disjoint rank sets generate the order. Downward extension identifies successive minima; upward extension ensures maximal chains reach the last level. Gaps in partial flags are filled using their comparability chains. | PASS after the explicit construction was added. |
| READING 76/004 | Thin rank-two intervals give unique switches; distant switches commute; quotient fibres are components of residues, with extension stated. | PASS. |
| READING 76/005 | Object recovery is separated from morphism equivalence. The order complex is explicitly defined by chains and face gluings, with empty and whole faces removed for a polytope boundary. | PASS after the construction was added. |
| READING 70/057 | Segment and loop are treated as boundary/occurrence cases outside the distinct-cell hypotheses. The cancelled valency checklist is not used as a general characterization. | PASS. |
| READING 87/030 | Open strata, closed convex faces and abstract order elements are distinguished; formal endpoints and open intervals have separate roles. | PASS. |
| READING 87/031 | Empty polytope, point and segment face orders are listed with the coincident-endpoint exception. The disjoint triangle/quadrilateral example is a thin lattice with flag components of sizes 6 and 8. Atomicity uses atoms, including the singleton join for an atom itself. | PASS; every one of the 256 ordered pairs in the worked lattice checked independently. |
| READING 87/033 | Flags are the vertex-edge/edge-face fibre product. The three twofold projections and the four flags over an edge yield the three switches and distant commutation. | PASS. |
| READING 87/034 | Endpoint and side doublets have the contracted product described in the text. All stated flag-product bijections follow. The digon has two orientations but only one successor transposition on its vertex set. | PASS, including the drawn cover diagram. |
| READING 87/035 | The full three-case bounded-meet criterion is given, including existence of a common edge when two faces share two vertices. Pairwise meets, adjoining endpoints and constructing joins are proved. | PASS. The incomplete compressed source checklist and the separate torus candidate are not promoted into book theorems. |
| READING 87/037 | Edge joins/meets and face/vertex reconstruction use the stated intersection hypotheses. Digons and valency-two vertices are excluded by those hypotheses, not by an assumed numerical equivalence. | PASS. |
| READING 87/040 | Pure thin orders supply the flag involutions and fixed-point-free products of pairwise distant switches. The tetrahedron is fully computed as 24 ordered vertex quadruples. | PASS. |
| READING 87/041 | Truncation preserves switches below the cutoff, forgets those above it and excludes the cutoff switch. Cancelled local drawings remain exploratory. | PASS. |
| READING 86/010 | Ranked vertex-edge-face incidence is instantiated in the 120-flag example. | PASS, including the completed insert. |
| READING 86/011 | Full/partial flags and their types are defined before using stabilizers or residue maps. | PASS. |
| READING 86/012 | Fibre products and twofold projections give the three switches and the four-element edge residue. | PASS. |
| READING 86/013 | Connected two-colour residues recover vertices, edges and faces; all-type residue connectivity is stated separately for general ranks. | PASS. |
| READING 86/014 | An automorphism fixing one flag propagates to all flags; the converse from equivariance requires the stated reconstruction hypotheses. Left geometric actions and right switch actions are kept distinct. | PASS. |
| READING 86/015 | The normalizer quotient is derived from the image of a base flag. Normality is exactly regularity; the cardinality criterion is restricted to finite flag sets. | PASS. |
| READING 86/016 | A connected polygonal residue has a regular dihedral action on its 2p flags. The residue criterion identifies its geometric stabilizer. The icosahedral vertex case has p=5 and order 10. | PASS. |
| READING 86/017 | Edge stabilizer is the Klein four group; the face stabilizer is D3=S3. The full and oriented groups give the same cell counts through stabilizer orders 10/4/6 and 5/2/3. | PASS. |
| READING 72/032 | Reflection recovery is distinguished from induction of a set action through an index-two subgroup. | PASS. |
| READING 72/034 | The even cartographic presentation, conjugation formulas and alpha/beta normalization are derived. The source's linear/projective extension question remains separate. | PASS. |
| READING 72/035 | Existence or uniqueness of an invariant projective quadric is retained as a source question. The conditional fixed-space calculation does not claim to solve it. | PASS. |
| READING 72/036 | Pair and triple normalized Gram determinants, norm units and the consequence that 2 is a unit are explained. Exact real matrices recover the middle reflecting line. | PASS, with the final wording explicitly calling the pair determinants normalized. |
| IDEAS I76-01 | The square supplies an actual eight-flag computation, followed by the general component-fibre description and reconstruction conditions. | PASS. |
| IDEAS M87-09 | Face conventions, endpoints, low-rank orders, order-complex construction and the disconnected contour warning are integrated mathematically. | PASS for this unit; the principal convex-geometric treatment of 028–029 remains assigned later. |
| IDEAS M87-10 | Orientation doublets, fibre products and the failure of vertex successors to distinguish the two orientations of a digon are worked out. | PASS. |
| IDEAS M87-11 | The complete intersection criterion and its consequences are proved. The broader geometry of 036 remains assigned to the next unit. | PASS for the allocated portion. |
| IDEAS M87-14 | Thin frames, involutions, distant products and truncation are explicit; no higher-dimensional manifold claim is inferred. | PASS. |
| IDEAS I86-switches | Switches, automorphisms, normalizers, residual connectivity and all three icosahedral local stabilizers are treated with examples and proofs. | PASS. |
| RESULTS_CITED REG-RESIDUE | Proposition `prop:flags-residue` includes thinness, flag connectivity, extension and a regular rank-preserving geometric action. Its proof identifies each fibre with residue components. The result is identified as classical, restated in the current own manuscript. | PASS after checking the actual current source proposition and proof. |
| LITERATURE Davis2008 | Appendix A.6 p.418 supplies the transverse face-figure construction; B.1–B.2 pp.421–425 supply chambers, adjacent links and regularity context. The sphere claim is restricted to convex face lattices. | PASS for this use; later Coxeter-theoretic allocations remain open. |
| LITERATURE Jones2013 | Section 2 gives the monodromy/centralizer and normal-subgroup dictionary for dessins. The chapter proves its own elementary group-action form. | PASS; enumeration and operations remain later assignments. |
| LITERATURE JonesOperations | Section 2 pp.45–47 supplies the cartographic group and the normalizer quotient. The present chapter states its additional incidence recovery hypotheses. | PASS; later operations are not certified here. |
| LITERATURE Schulte2017 | Sections 2–3, through Lemma 3.6, retain strong connectivity and derive stabilizers, intersections and coset incidence. This supports the chapter's distinction between local diamonds and residual connectivity. | PASS for the stated use; full generalized C-group characterization remains later. |
| LITERATURE SGA4IV | The actual ordinary-group examples are IV §§2.3 and 2.6; §2.7 extends to pro-groups. The corrected chapter identifies the ordinary action/presheaf topos precisely. | PASS after locator correction. |
| LITERATURE Stacks00VZ/03NP | Proposition 7.9.1 and the explanatory orbit calculation are used through evaluation on the regular action, fixed-point descent and decomposition into orbits. Left/right variance was checked. | PASS. |
| LITERATURE Voevodsky1990 | Section 1.3 p.2 identifies oriented cartographic sets with even-subgroup sets. The chapter proves the induced-set construction explicitly. | PASS for this exact scope; later normalization and branching remain separate. |
| LITERATURE Guillot2014 | Proposition 1.13/Theorem 1.14 support surface reconstruction, with multiplicities and boundary conventions. Lemmas 3.3–3.4/Proposition 3.5 support the centralizer and regularity statements. | PASS for this scope; no unrestricted continuous-map equivalence is claimed. |
| LITERATURE CMP2006 | Definition 3 and Theorems 1–3 are accurately identified as a combinatorial orthogonality/unique-chain criterion, with full development deferred to 016. | PASS for this contextual use, not a certification here of all later algorithmic claims. |
| FIELD | No FIELD row is allocated to 015. | PASS as an empty allocation. |

## Independent mathematical verification

The certificate does not import or call the writer's `checks/015_flags.py`.

1. **Polygon links and the digon.** For p=2,3,4,5 the two switch permutations are explicitly constructed on `(i,epsilon)`. Each is a fixed-point-free involution, their product has exact order p, and their generated group has order 2p and is transitive. This checks the local dihedral proof, including the four-flag digon.
2. **Tetrahedron.** Enumerating the 24 ordered quadruples and swapping adjacent positions gives a group of order 24, adjacent product orders 3 and 3, and commuting distant switches whose product is fixed-point-free. The textual example and its order of composition agree.
3. **Disconnected thin lattice.** The 16 objects are constructed directly from the two disjoint polygon incidence relations plus bottom/top. Every pair has exactly one greatest lower bound and least upper bound. The two rank switches have flag components of sizes 6 and 8. This independently verifies the warning rather than assuming it from the illustration.
4. **Icosahedron.** A separate exact coordinate model uses `(0,±1,±phi)`, `(±1,±phi,0)` and `(±phi,0,±1)`. Squared distance four produces 30 edges; their three-cliques give 20 faces. Incidence then gives 120 flags and unique rank switches. Their generated permutation group has order 120; its even subgroup has order 60. The three local orbit decompositions are 12 residues of size 10, 30 of size 4 and 20 of size 6. Adjacent/distant products have exact orders 3,5,2. The insert's counts, local paths and stabilizer identifications agree.
5. **General residue proof.** This is verified by argument, not finite sampling. Under the regular identification `gc ↔ g`, switches are right multiplication by the unique `u_i`; allowed words form `P_T`. The flags over `gc_T` are `gK_T`, partitioned into `gkP_T`. Extension ensures all actual partial flags occur, while thinness and freeness give involutions. No equality `P_T=K_T` is assumed before connectedness is used.
6. **Normalizer and regularity.** An equivariant bijection of `H\Gamma` is determined by `Hn` and sends `Hg` to `Hng`. Well-definedness plus invertibility is precisely normalization. Its kernel is H. Transitivity of this action forces the normalizer to be all of Gamma, so normality and regularity agree. The free-action proof only uses transitivity of the original flag action.
7. **Intersection criterion.** The three pair types are exhaustive. Shared endpoints without a greatest edge or vertex give incomparable lower bounds; conversely each clause supplies the required greatest bound. A finite meet-semilattice with a top has joins by taking the meet of upper bounds. The edge and face reconstruction consequences use this result and the exclusion of two-sided faces. This is not a numerical-valency recognition argument.
8. **Even subgroup.** Taking the odd coset representative `s_1`, conjugation sends both `r_0` and `r_1` to their inverses. This preserves the relation `(r_0r_1)^2=1`: the inverted relation is conjugate to the original inverse relation. The semidirect reconstruction gives the three involutions and the distant commutation relation. Induction changes the set, so it does not solve the fixed-vector-space reflection problem.
9. **Reflection identities.** With symbolic polar Gram matrix having diagonal `2q_i`, off-diagonal entries `b_0,b_1` and zero corner entries, the certificate derives trace `beta_i−2`, determinant one and `det(rho_i−1)=4−beta_i` on each consecutive plane. Its normalized triple determinant is `8−2beta_0−2beta_1`. The numerical matrices and orders 4,3 are checked exactly; the orthogonal complement of the two fixed axes is the line `(1,1,0)`. The raw pair determinants are 4 and 12, while their normalized values are 2 and 3.
10. **Topos variance.** On the regular right action, equivariant automorphisms are left multiplications. Contravariant evaluation makes the resulting action a right action. For the orbit `H\G`, the fibre product of its regular cover decomposes into copies indexed by H, and the two restriction maps impose exactly H-fixedness. Orbit covers give products. This proves the precise action-topos statement used in the text.

## Exact secondary-source scope

These are proof-scope checks, not claims to have reread complete books.

- **Davis:** `source/library/Davis2008/Davis2008.txt`, A.6 p.418 and B.1–B.2 pp.421–425 were read, including Lemmas B.1.3–B.1.5 and their proofs. Additional B.2.3/B.3 pages were viewed in the same read but are not needed for the interval claim. No all-thin-order sphere theorem is attributed to this source. The chapter uses the combinatorial face-figure identification, not a claim that arbitrary affine sections of a cone are affinely equivalent.
- **Schulte:** `source/library/Schulte2017/main.tex`, sections 2–3 through the proof of Lemma 3.6, personally read. Strong connectivity is used in the stabilizer-generation proof; the converse and generalized C-group realization are later dependencies, not assumed here.
- **Jones:** actual supplied `Jones2013/main.tex` §2 and `JonesOperations.txt` §2 pp.45–47 read. No Belyi theorem proof or dessin enumeration is independently certified by this audit.
- **Guillot:** actual `definitions.tex`, Proposition 1.13, Theorem 1.14 and the displayed orbit/gluing proof, plus its morphism corollary, read. Proposition 1.13 leaves its surface-neighborhood test as an exercise; the chapter explains the two-colour-link mechanism instead of claiming the source contains a further long proof. `regularity.tex`, Lemmas 3.3–3.4, Proposition 3.5 and their proofs read. The abstract Gamma action in the chapter need not be faithful; the source's faithful cartographic permutation group makes normal stabilizers trivial, a stronger formulation not copied indiscriminately.
- **SGA4:** supplied Expose IV §§2.3 and 2.6 read. The mathematical object/variance is recoverable despite the supplied extraction's corrupted mathematical glyphs: the prose explicitly identifies one-object presheaves with right monoid actions, and specializes to groups by inversion. No pro-group assertion is needed here.
- **Stacks:** current official Tags [00VZ](https://stacks.math.columbia.edu/tag/00VZ) and [03NP](https://stacks.math.columbia.edu/tag/03NP) opened on 2026-12-04 UTC, with the entire proof of Proposition 7.9.1 and the orbit equalizer calculation read. The chapter deliberately uses the right-action version of the official left-action convention.
- **Voevodsky:** official [four-page note](https://www.math.ias.edu/Voevodsky/other/Voevodsky1990.pdf) opened, with §1.3 p.2 personally read for this audit. Its explicit two-copy induction is equivalent to the chapter's balanced product. This audit does not rely on the unrelated presentations or pseudomanifold statements elsewhere in the note.
- **Cardoze–Miller–Phillips:** `source_reading_maps/external/CardozeMillerPhillips2006.txt`, Definitions 1–5 and Lemmas 1–6 through Theorems 1–3, pp.6–10, read. Commutation splits low/high words; orthogonality forces uniqueness of the containing chamber. The converse uses the equality of full cell chains. This is the scope used contextually in 015; the complete criterion/algorithm exposition belongs to 016.
- **Current regular-figures manuscript:** actual proposition `prop-poly-residue` and proof, lines 311–318 of `VOL_IV_B_COMBINATORIAL_papers_regular_figures.tex`, read after primary pages. The current proof has the same hypotheses and left/right action identification as the chapter. It is explicitly classified as classical in both.

## Corrections requested and checked

The audit requested three missing concrete constructions and two locator corrections; the writer supplied them before this pass:

1. Adjacent-incidence construction, with distinct downward and upward extension roles.
2. Definition of the order complex and geometric gluing before interval topology.
3. Empty order, point and segment examples, with the coincident-endpoint convention explicit.
4. Davis A.6 p.418 added to the exact face-figure citation.
5. Ordinary action-topos locator changed from IV §2.7 to IV §§2.3 and 2.6.

Three occurrences of `P^circ` were corrected to `P^{\circ}` early in the audit. The final numerical wording correction identifies the two plane determinants as normalized. None of these changes imports a new discovery into the book. The separate double-suspension and torus candidates remain in research/audit notes.

The independent ten-word scan includes **both the chapter and its insert** and uses the supplied `series_done.py` normalization unchanged. It found zero matching ten-word runs against every supplied French and English page. The result and source hashes are in `checks/audit_015_ten_words_quadratic.txt`. This verifies the mechanical boundary; the actual read also confirms that the exposition is freshly organized around constructions and examples rather than following source sentences.

## Two readings

**Expert reading.** Hypotheses are sufficient and visible. In particular, connected residues are not inferred from global flag connectivity, faithful geometric symmetries are not confused with monodromy, all-type reconstruction is not inferred from single-object quotients, normalized Gram determinants are not used in characteristic two, and a pre-existing nondegenerate form is required for the reflection-recovery calculation. The own result is correctly presented with classical provenance. The optional source omissions and manuscript questions are not converted into theorems.

**Newcomer reading.** The eight square flags make the abstract operators concrete. The construction of the order from adjacent relations now explains where the ranks come from; the tetrahedron, disconnected lattice and icosahedron then separate three different issues. The local orientation doublets explain the cover diagram in ordinary finite-set terms. The reflection example gives all matrices rather than only an invariant formula. The closing topos argument is sufficient for an algebraic geometer to see why the full category, including disconnected and infinite actions, is being used. The flow is coherent and every unfamiliar mechanism has either a worked example or a short construction.

## Final hash and re-audit record

Final hash recording follows the last one-word normalization clarification. The audit's PASS concerns the source version whose hashes are recorded in the accompanying independent ten-word check; no later unreviewed semantic changes are covered.

At 01:56 UTC the auditor reread the final sentence, confirmed the actual file hashes and reran the combined ten-word scan. Final main SHA-256: `174aa9e08a8b7af0d06c23abc20276e0e47fdad074cd68496e8233239e7e5bff`. Final insert SHA-256: `59994f91b4b352d7e331b044d8dedcdc9264ef035f4c6e4aa1957ab2a226de1c`. Both files have zero ten-word matches. The final wording now says “two normalized plane determinants,” closing the sole remaining precision request. **Final independent gate: PASS.**
