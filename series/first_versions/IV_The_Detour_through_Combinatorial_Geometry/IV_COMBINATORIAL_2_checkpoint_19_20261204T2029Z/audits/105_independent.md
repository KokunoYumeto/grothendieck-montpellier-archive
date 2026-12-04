# Independent audit of105: cyclic vertex descent and cyclotomic arithmetic

Auditor: root, GPT-6 Astra Pro, inherited effort. The auditor wrote neither the main exposition nor the rings contribution. Editorial date3 December2026; audit activity4 December2026UTC.

## Mathematical and coverage decision

**PASS: primary-source coverage, mathematical proof, expert reading, newcomer reading and standalone layout.** The21 individually written row decisions in105_independent_rows.tsv pass. Final PDF inspection and frozen hashes are recorded in the closure paragraph below. Whole-book assembly remains a separate obligation.

The independent certificate is checks/audit_105_descent.py and its JSON result. It imports no writer-check module. Its computations are finite controls on specific proof risks, not substitutes for the general arguments.

## Primary sources, drawings and literature

All14 assigned French and English pages were read in full:78/041–049 and126–130. The actual paired text was read before comparison with the complete mathematical notes K78-03, K78-04 and K78-09. The full current ring_descent.tex was read, together with the precise definition and Theorem F in the main regular_figures manuscript and the current closing-method status record. The latter distinguishes earlier checking records from those of the current version; none constitutes a human referee report or a formal proof-assistant verification.

All12 assigned graphical pages were personally viewed in fresh renders:042,044–049 and126–130. This includes the holomorph sequence, tentative recovery and classification statements, the root-of-unity swap matrix, the norm and free-basis calculations, and every branch-cover/fundamental-group/inertia diagram on130. A failed directory-listing output in an earlier context was not counted as visual inspection. These fresh PNGs are under unit_builds/105_polygon_descent/root_source_visuals, outside the deliverable package because they reproduce supplied sources.

The complete current primary statements and short proofs of Stacks Tags04GK,0BQL,033C,025P and0C22 were opened and read. Tag04GK recovers maps by tensor-product components and lifts finite separable residue extensions, supporting the finite-unramified splitting used here. Tags0C22 and033C explain normality through flatness, normal fibers and Serre's depth/codimension-one conditions;025P identifies the local étale use. Tag0BQL supplies context on connected finite étale covers of normal integral schemes, but no unsupported connectedness is imported into this unit's fiber-product conclusion. Earlier linked general algebra remains attributed background, not a claim to have reread every linked chapter.

## Torsors, the supplied correction and the field criterion

An automorphism of the retained cyclic torsor may act on its group. That gives the holomorph; demanding equivariance for the fixed group gives only translations. The splitting depends on a chosen vertex, and identifying the group with Z/n also needs a generator. The two transition equations are the actual affine group law. These conventions make the later descent category precise.

The first draft only alluded to the eight-point limitation. The auditor required its full statement and argument because it is a mathematical result already supplied in K78-03:M44. It is now an explicit example. For u(x)=x+1 and v(x)=5x+1 modulo8, v squared translates by6 and v acts regularly. An affine h(x)=ax+b with a odd conjugates v to5x+(a-4b), one of its odd powers. The common32-element holomorph therefore normalizes both regular cyclic groups, and the normalizer-order calculation proves equality. The independent program also tests all40320 permutations directly. This disproves recovery of a designated translation group from its embedded full holomorph, at the exact abstract scope of the supplied note. It makes no claim about a planar embedding. The separate characteristic-two square candidate discovered during this run remains only in the new-findings work record.

The valid largest-normal-cyclic assertion inside a specified dihedral group is proved separately. A normal subgroup containing a reflection also contains u squared. For odd degree this generates the full rotation group; for even degree the resulting reflection subgroup is still noncyclic, including the Klein four case. No normal cyclic subgroup can contain a reflection when n is at least3.

The second required addition restores source Proposition7 as a real equivalence. A point stabilizer in an abelian affine orbit fixes the entire orbit. Affine spanning makes it trivial. A normalizer element fixing the selected point and acting by inversion has square fixing every orbit point, so its square is the identity. Conversely the retained regular action and pointed inversion extend uniquely and recover the subgroup and orbit. The optional determinant-one condition is isolated, and the theorem does not require every unit multiplier to extend to the plane.

## Scheme-theoretic vertices and the exact existence proof

The finite étale definition keeps C and its torsor S, allows both to be nonsplit, and imposes geometric spanning and local affine inversion. Thus it covers the cubic torsor t cubed equals2 over Q, whose local root gives the displayed inversion even though no rational vertex exists.

The tame hyperbola model is closed because its first coordinate generates the coordinate algebra. The monic polynomial gives a free rank-n basis, its derivative is invertible when n is, and1,t,t inverse remain independent after all base changes. The diagonal action and coordinate swap have determinants1 and minus1. The source's placement of the swap in a determinant-one group is not perpetuated.

The integral finite-flat anchor uses the same basis and equations, with no inversion of n. At n=p in characteristic p the algebra has length p and one geometric point. Scheme-theoretic affine spanning is therefore not the same requirement as spanning by distinct geometric vertices. The exact anchor, status and publication/checking limitations are now explicit.

For REG-F, the generic characteristic-zero barycenter makes the affine action linear. Faithfulness and the inverting reflection force two primitive reciprocal eigencharacters. Comparing their Galois transforms gives b=epsilon times the cyclotomic character; n>2 makes the sign unique. A finite étale group scheme over Z_p splits after a finite unramified extension, so inertia kills b.

The translated prime-power cyclotomic polynomial is Eisenstein, giving the full p-primary unit group as inertia image; prime-to-p roots are unramified. The image is therefore(v,1) in the Chinese remainder factors. Requiring this subgroup to lie in the two global signs leaves only the stated odd-prime and higher-two-power cases. It does not exclude n=2m with m odd, a gap that the exposition correctly fills separately. After unramified splitting, the reduced homogeneous affine3-by-3 matrix has three distinct eigenvalues among the mth roots, so its characteristic polynomial divides T to the m minus1. Its mth power is the identity, contradicting a free2m-cycle on distinct special-fiber vertices.

The independent inertia enumeration checks the actual unit subgroup, rather than only its order, in210 prime-divisor cases through degree120. Precisely the three stated wild pairs survive after the separate characteristic-two test. This agrees with the proof but is not presented as a proof of the unrestricted theorem.

All three exceptional affine models were checked as integer matrices, including u to the n, j squared, the inversion relation, the vertex cycle and the pointed reflection. Their first three vertices give determinant-one frames. Pairwise section differences generate the unit ideal for the triangle and square, and for the hexagon once2 is inverted. Chinese remainders therefore give an actual finite étale union of sections. Reduction at2,3,5,7 independently confirms the square at2 and the hexagon at3. The square's linear part has order2 in characteristic2 but its affine map has order4, exactly as explained. Local necessity and the explicit global constructions give the claimed Z[1/M] list without assuming an unstated gluing theorem.

## Integral trace arithmetic and normality

The Laurent ring is free on1,z over Z[U], with U=z+z inverse: subtracting its involuted relation proves linear independence before quotienting. The primitive trace identity then gives the rank-two integral cyclotomic presentation. Comparing conjugation-fixed coefficients uses2G=0 in the torsion-free integral trace ring; the exposition correctly warns that invariants need not commute with reduction at2.

For prime-power conductor q>2, the root parameter has norm p. Its top power is p times an integral element with norm1, whose multiplication matrix has integral inverse. This supplies the unit needed for the exact ramification ideal, not merely a divisibility. The unique principal maximal ideal makes the local ring a DVR; all other rational primes are treated by étaleness. For the trace parameter the norm is(-1)^d p, and the analogous multiplier has norm(-1)^(d squared). The factor p is essential. The fifth-root example independently verifies the quadratic relation, unit inverse and norm5.

The coprime tensor map is surjective by Bezout and injective by equal free ranks, so it is an integral statement. The independent computation additionally finds determinant plus or minus1 for23 tensor bases. Primitive mixed-conductor fibers use exponent phi(p^a), not p^a; the degree-eight fifteenth-root algebra has four factors of length2 modulo3. The independent certificate checks34 trace presentations,17 prime-power norm/unit computations and46 reduction identities.

Normality of the tensor product follows locally because one factor is étale at each rational prime. Induction from prime powers proves normality of the full cyclotomic ring, and invariants prove normality of the trace ring. The general scheme formulation assumes an open cover on which at least one map is étale. Normality then follows from an étale map to one of the normal factors. Connectedness and irreducibility remain separate requirements; the unfinished source130 diagrams are not promoted to a further theorem.

## Expert and newcomer readings

The expert reading follows every change of category: abstract torsor, retained affine action, finite étale scheme, finite flat length, generic Galois representation and integral order. All hypotheses needed by the obstructions and constructions are present. The newcomer reading uses the eight-point failure, the cubic without a rational point, the three exceptional integer models and the fifth-root norm calculation to make those changes concrete. Both missing source-coverage items were expanded and reread in full after revision.

The passage hook uses exactly the checked current French/English lines13–16 of78/048. It is balanced and occurs once. Final cross references and bibliography must still be checked in the assembled book; this report does not turn a temporary standalone build into a final-book approval.

## Final closure

Frozen main SHA256:676cdabdceac6730c8254f421e53b0d8d002f065ca2a20a5b402510ab1712abb. Frozen rings contribution SHA256:30a6f71a7b69b1e8f78f926a682e5fa154407a73f2b107fbd4f1b95e50b22571.

All13 fresh standalone PDF pages were personally viewed after the two coverage additions:11 mathematical pages, blank verso12 and temporary bibliography13. Equations, the exceptional-model table, case lists, norms and all new passages are legible and correctly positioned. The final build has zero overfull boxes and zero missing characters. The unchanged overlap checker was rerun on the final main and insert and reports zero ten-word matches. The21 independent row identifiers were compared against the actual21 writer allocation identifiers and agree exactly. Thirteen check events, including the final closure, are recorded separately. No unit-level blocker remains.
