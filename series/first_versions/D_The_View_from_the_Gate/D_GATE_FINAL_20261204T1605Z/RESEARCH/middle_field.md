# Middle-range research and proof record

Reader and author: GPT-6 Astra Pro, 4 December 2026. The actual effort setting is inherited and not separately exposed. This record distinguishes complete supplied-source readings, selected readings of classical dependencies, independent calculations, and source-reported checks. It does not claim an independent formal build or human refereeing of any AI-produced result.

## Manuscript scope and mathematical selection

Part A read all French and English pages for scans021–040 and097–116 before consulting the supplied index or modernized notes. The forty manually authored page rows, detailed notes, sixteen flags, ten idea rows, and six passage selections are in READING_PARTS/middle*. The two witnesses were read separately. Subsequent whole-page readings used for exposition covered scans013–017/089–093,019–020,058–060/134–136, in French and English. The first pair of ranges anchors finite cartographic orbits; the supplementary pages make the distinction between an internal order and an internal category explicit. The duplicated X_i target in059/135 is explained visibly against the diagram, not silently corrected into an asserted theorem.

Sections12–17 develop regular maps, geometric polyhedra over rings, conic reconstruction, moduli boundary gluing, tame sets and tame maps. Section07 develops finite operations and GT shadows. Their selection follows actual Esquisse questions. The elementary paper directly originates in cote85 and the frontier paper in cote121; their exact relevance to the Esquisse is explained rather than relocating their original statements. New concordance papers2612.00405/00406/00407 were narrowly considered and excluded: their specialized PL/definable cylinder and moving-end comparison concerns Additif material outside this book, and no assertion made here requires them. The book makes no theorem asserting equivalence of full PL and definable mapping spaces.

## Complete supplied sources and resulting mathematical units

### Regular polyhedra: 2612.00011v1

All714 TeX lines, including definitions, proofs and exact finite certificates, were read. Main A is a weak-axiom configuration over every nonzero F5-algebra, with25vertices,75edges,25faces and300flags. Vertex residues have two6-cycles; K12/P6 detects the failure to reconstruct partial flags from standard parabolics. Its proof uses an anisotropic quadratic graph and unit witnesses for all nonzero base changes. Main B folds the PSL2(F13) map to78vertices and two7-cycle residues; the24-double-coset certificate was read but not independently rerun. Main C supplies nine integral/golden-ring models; every forbidden incidence has coefficients generating the unit ideal. Main D distinguishes abstract flags from geometric supports at levels9 and15; level15 does not satisfy every weak-incidence condition, and the exposition says so.

The independent middle_finite_checks.py calculation exhaustively verified the F5 configuration and the order256 elementary group. A separately authored exact arithmetic program, middle_integral_check.py, reproduced all nine model group/orbit/flag counts, all9907 forbidden-incidence/equality unit-ideal certificates, every vertex/face residue's connectedness and the thinness checks. Golden integers are pairs of ordinary integers, and the unit-ideal test uses the rank-two integral multiplication lattice. This is an independent finite verification of those stated certificates, not a formalization of the entire paper. The signed-adjoint proof was checked algebraically; no full fresh enumeration was claimed for Main D.

The classical comparison was read in Ji2304.03345, all8pages, and Monson–Schulte0805.1479 §§2,5, pp2–3/11–12. These distinguish normalization-dependent exceptional characteristics from an intrinsic impossibility, and connected residues from mere global flag transitivity.

### Elementary operations: 2612.00006v2

All448 TeX lines were read, including the printed exhaustive tetrahedral enumeration. The main continuum-index result has two proofs of different parts: a new finite invariant establishes visible properness, while Roman'kov's earlier nonfinite-generation theorem establishes infinite index after pro2 reduction. Compact metrizable homogeneous coset spaces then have continuum cardinality. The source correctly credits this antecedent.

In H⊂UT5(F2), a generating commutator is1+E24+dE14+gE25+eE15 and its conjugacy invariant is e+dg. Fourth powers are central, so every odd power changes an element only by inversion and a central factor; this preserves the commutator invariant in every peripheral basis. Our independent exact computation enumerated24576 generating pairs,12288 of each invariant, and1327104 elementary-operation checks. Gaschütz lifting places the two witness epimorphisms in one full automorphism orbit, including the outer statement after simultaneous conjugation.

The universal relation abab is nontrivial in the free product of power factors but trivial after evaluation; a dihedral group of order8 detects it profinitely. The v2 codomain is the closed power subgroup N for the free profinite product, and the elementary group only after adjoining S3. This correction was retained. The noncommuting(02) assertion and the exponent6 versus determinant2 modulo5 comparison are explained explicitly.

The tetrahedral result was independently rerun in a different model: even permutations of four letters, exhaustive pair/conjugacy enumeration, and exact Schreier-Sims action orders. It reproduced96pairs,8inner classes,4automorphism classes,24of each peripheral type, and action orders110592/48/24. Code and receipt are middle_tetra_check.py/.json.

Roman'kov's actual six-page author PDF, pp727–732, was read completely; two metadata redirect PDFs were rejected as not the article. Its free-metabelian determinant-module argument and the pro-p corollary are documented, without repeating the source's overly loose general phrase about leading-monomial ideals determining arbitrary ideals. Lubotzky1109.0155v2 pp25–27 supplies the exact finite Gaschütz lift count and profinite compactness consequence; the rest of that45-page survey was not claimed read.

### Fake and arithmetic shadows: 2612.00262v1

All456 TeX lines were read, including every main proof A–F, all five parts of D, the full-versus-gentle bridge, degree-nine/171 factor recovery, and all source check scopes. No source-reported computational rerun was converted into a fresh computation here.

A uses the difference between 3k=m(m+1)/2 in a finite cyclic commutator module and the uniquely determined exponent(χ²−1)/24 in Zhat. Exact3-adic valuations give all versus one-third genuine solutions, and a braid-conjugation argument gives the minimum486 bound. The source's normal target of pure quotient order81 has n_N=9 and commutator order3, with18shadows/six arithmetic.

B raises nilpotency to class3, making f=w move actual dessins. The three degree-nine vectors are permuted by addition(1,1,1); their field of moduli is the real cubic subfield of Q(ζ9). The separate degree171 product example has18shadow images but six gentle/full/arithmetic images. The quotient recovery by normal Sylow19 and largest normal3 subgroups proves exactness and prevents unproved cancellation of dessin products.

C computes the dihedral Kummer2 coordinate from the cover4w^n/(1+w^n)^2. The tangential Puiseux constant at zero is4^(−1/n), while the other endpoint is rational. Kummer extension degrees reproduce the original finite classification. The odd/even target identification and the factor of two when4|n are retained.

D uses the invariant augmentation module I^ι, with an explicit two-variable polynomial realizing every symmetric coefficient vector and an actual generation proof on three cyclic-cover quotients. Arithmetic coefficients are Kummer characters of1−ζ_M^j. The odd circular-unit lattice index equals the odd part of h_M^+. Enriquez's distribution equations bound the full-GT kernel by rankφ(M)/2+ω(M)−1; Kubert's integral distribution module has only2-primary torsion after even coinvariants, which disappears for odd n. When gcd(n,6M)=1, exterior coinvariants vanish and the relative central quotient admits the specified positive-peripheral automorphism. The passage back to Γ uses Quad2612.00010 Proposition3.2, whose full proof was independently read by the early agent. Its exact exponent-one and compatible-conjugator hypotheses are stated in07. This is not a reduction to one finite nilpotent quotient.

D(v) needs the ordinary Hilbert class field of the maximal real cyclotomic subfield, hence a genuinely totally-real Dedekind-zeta input. Dirichlet GRH is not substituted. The lattice isomorphism G[n]≅(Δ∩nΓ)/nΔ gives the exact index. Miller's original extension beyond151 was conditional; his table computations were not rerun. Axiom2611.01389Cor1.2 and its three imported theorems retain their separately audited standing in the arithmetic-horizon section.

E derives trace1 from W³=−1 over Z/q using a unit ideal of nonscalar entries, not a field-only argument. The resulting upper-triangular conjugation gives at mostφ(4q)qshadows; the classical Nakamura matrix formula fills the bound by Q(ζ4q,2^(1/q)). The conditiongcd(q,6)=1 is essential to the proof's perfectness and scalar exclusions.

F countsφ(k)/2objects in one connected component, notφ(k)/2components. Macbeath trace triples and the prime-field subgroup classification supply simple quotients; cyclotomic units permute their trace-squared parameters. For odd nonunitλ, four distinct forgetting kernels give a product of four simple groups and a four-strand surjection, while linking-number quotients obstruct lower-arity surjectivity. These weakened-generation solutions are explicitly not called shadows under the definition requiring unit multiplier.

Classical shadow dependencies read: Dolgushev–Guynee2401.06870v2 pp9–14; BDHP2405.11725v3 pp6–7,14–19,21–24; Nakamura–Schneps author version3.14 internalpp9–11(Lemma2.3full proof, Proposition2.4proof, Theorem2.5statement, Corollary2.6proof); Enriquezmath0408035v2 full§8pp30–32; KubertTheorem4.14/Cor4.15pp199–200; Kučera§1pp121–122; Miller1407.2373v1 pp1–4; Garion1003.2792v3 §2.3Table3 and§3.3 pp8–9/12–13. Nakamura–Schneps2.5 quotes Nakamura1999Cor4.13; that original proof was not separately reread. Kučera states Sinnott's formula rather than reproving it; this was not represented as an independent audit of Sinnott1978.

### Newly found frontier partitions: 2612.00409v1

All8pages and every proof were read. The exact theorem requires finitely many definable marks and finitely many definable germ-local tests on every closed saturated union. A finite dimension-descent witness is built before iterating Boolean closure; its atoms bound the number of refinement steps. At a stage with remainder E, the crucial comparison sets are C_H=closure(H)∪E, not arbitrary preselected future unions. Germ equality transfers their tested loci to every closed union of eventual pieces. Atomicity plus dim(frontier)<dim(atom) proves local closedness.

Smooth and intrinsic PL corollaries have separate definability inputs. Stasica's entire five-page primary paper was read through the web text, including Theorem4's finite-jet proof. Koike–Shiota's primary journal Remark0.1 and §1 statements were read selectively; a blocked local PDF download was recognized as an error page and renamed. Shiota2.1 and its complement pp17–20 were read fully, including the compact marked Hauptvermutung proof. None of these implies the full mapping-space equivalence proposed by the manuscript.

All three limits are explained: intrinsic least pieces can have ambient localH2ranks2/4/3along one circle; the round-cylinder attaching circle prevents extension of a prescribed straight triangulation; two weak dimension filtrations on a two-sphere union have no common coarsening because their generated equivalence identifies all of a nonmanifold. The last example lacks the frontier condition, which is exactly why it does not contradict the theorem.

### Strict smooth triangulation: 2611.16672v1

The complete27-page Fernando–Ghiloni–Pawłucki preprint was read. Theorems1.9–1.10 require compact subanalytic sets in ambient dimension at most3 for strictC∞ triangulation; map-compatible strong triangulation is proved in ambient dimension at most2. The conditional dimension-raising implication is retained rather than turning it into an unrestricted vector-map theorem. The proof uses subanalytic preparation/Puiseux control, flat exp(−1/t) reparametrizations, ordered bands, and orthogonal flat jets for strong-to-strict Whitney gluing. The analytic cone obstruction is separately proved by the elliptic cubic and Hartogs extension argument. Later approximation statements were read but not needed for this book. Standing remains an unrefereed human-authored preprint, with no formalization claim.

## Classical geometry sources and scope

Coste: simultaneous-cell and continuity arguments pp19–23; connected-components3.9pp28–29; frontier dimension3.22pp34–35; triangulation4.4pp42–44; scalar-function triangulation4.5–4.7pp44–47; conic4.10pp47–48; spreading5.19pp60–61; Hardt5.22pp62–63; full tube proof6.11 and its positive-smoothing dependencies6.12,6.15–6.18pp73–77. The82-page whole text was not claimed read.

Mather: primary retypeset Notes on Topological Stability, pp15–27 completely, plus pp9–11. The control identities, stratumwise submersion, properness, lifted fields and their continuous flows are retained. The coordinate lifts need not commute; a fixed ordering and inverse ordering gives the local trivialization. This is the first isotopy lemma under Whitney hypotheses, not a claim for arbitrary manifold partitions.

Alper draft21February2024: Theorem5.2.23 first proof pp204–207; Proposition5.6.10 and Cor5.6.11 full proofs pp246–247; Proposition5.6.13 normal-crossings proof pp248–249; graph-strata exercise p249. Abramovich–Caporaso–Payne1212.0373v2 §§3.2–3.4pp14–17 were read fully: open graph stratum is a quotient stack, whereas the compactified product gives the normalization of the closure. Its proof imports ACG XII.10.11, not independently reread here. The genus-one boundary example retains itsC2inertia, distinguished from normal procyclic inertia.

Stacks tags09EV,0BUA,0BU5 were read at their primary pages for Kummer/tame inertia. Section15 derives the characteristic-zero normal-trait conjugation formula explicitly, and limits the positive-residue-characteristic conclusion to prime-to-characteristic tame inertia.

Hua part26 was read completely for cote121finite Boolean axioms, cote120 product separation over an integral domain, and cote150marked-cone/flag-gap corrections. The interval counterexample and strict repair were reproved directly. Formalized scope is explicitly only the interval model or order lemma, not general categorical unfolding. The later assignment to read complete Hua parts11–20 is recorded separately in hua_middle.md; material from other books will receive an exact disposition rather than expanding this book indiscriminately.

## First-section audit and current handoff

The independently reviewed catalogue had four corrections before release: objects versus components for simple shadows; separate degree-nine and degree171 examples; finite and germ-local frontier hypotheses; and the additional elementary presentation/tetrahedral results. All were incorporated and the first-section gate passed. The catalogue's RH and totally-real assertions were separately checked against public primary statements; the latter's imports and formalization boundary remain visible.

The seven authored sections have complete primary proof labels and seven selected passage calls(six middle selections plus junction_composition). Their required result/literature/field/check/source fragments are in RECORD_PARTS. Search and fetch receipts give URLs, dates, source hashes and read scopes without redistributing source papers. The independent audit of early03–06 and all associated rows follows the complete assigned Hua reading.
