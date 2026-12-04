
### E_IB_01_FERMAT · A, thm-fermat-main

For odd n≥3 the everywhere locally point-or-cusp sections of Xⁿ+Yⁿ+Zⁿ=0 with XYZ removed, over ℚ, are exactly the three disjoint rational cusp packets, each a torsor under the power completion of ℚ×.

Prime ℓ≥5: the Tate class has residual constant 2⁻⁸ at a cusp. Twisting the residual representation gives conductor two and excludes an irreducible representation by refined modularity. An invariant ℓ-line and the two distinct rational 2-points give a cyclic 4ℓ-isogeny after a quotient by one of the 2-points. Finite abelian descent on X₀(4ℓ) forces finite support in every section neighborhood. The cubic uses the conductor-27 elliptic curve and odd composites descend by power maps. Stix separates the three packets. At ℓ=5, if R maps to the second nonzero 2-point under the dual 2-isogeny then 2R is the nonzero image of that point. Thus R has order four, and together with the 5-line supplies level 20.

### E_IB_01_FERMAT · B, thm-fermat-classical

For the classical signed Fermat equation Xⁿ+Yⁿ=Zⁿ all locally point-or-cusp sections on the affine complement are cuspidal for n≥3; there are three rational packets in odd degree and four in even degree.

Reduce by finite power maps to an odd prime or the quartic. The quartic maps via u=X/Z, v=(Y/Z)² to v²=1−u⁴ and then to X₀(32). Proper finite abelian descent and the finite-support argument control section neighborhoods; the rational boundary points index packets. Substitution x=2(v+1)/u², y=4(v+1)/u³ gives y²−x³−4x=−8(v+1)(u⁴+v²−1)/u⁶. The quartic's four boundary points are (0:±1:1) and (±1:0:1).

### E_IB_02_TANGENTS · A, thm-tangents-twohom

In the arithmetic tripod over a number field, a completed cusp class is an ordinary nonzero rational tangent precisely when two open maps over G_K from a common open subgroup carry one cusp section to it and act on inertia with degrees 1,2 in the specified common identification.

Open Hom reconstructs the two maps of curves. With expansions au+… and bu²+…, equality of packet coordinates gives aβ=bβ² multiplicatively, hence the common image is a²/b. Conversely use u and u²/t, then a marked Belyi map to put their common domain in a finite étale tripod cover. Taking t=3 yields P(u)=u,Q(u)=u²/3 with leading coefficients 1,1/3. The tangent 3 has common image 3.

### E_IB_02_TANGENTS · B, thm-tangents-finite

Requiring both open maps to be injective selects exactly the parameters ±16 over ℚ; over any number field unequal positive local degrees force the parameter into 16μ(K).

Riemann–Hurwitz identifies injective open Hom maps with finite étale covers. Uniformize at the modular λ cusp (first coefficient 16); eliminating two local widths forces a nonzero multiple of the common class minus κ(16) to be torsion. The torsion in the power completion consists of ordinary roots of unity. On the four-punctured line, 4u/(1+u)² with u² or u²/(u²−1) has constants (4,1) or (4,−1), giving 16 or −16.

### E_IB_02_TANGENTS · C, thm-tangents-unmarked

The constant tripod over Spec ℚ[t,t⁻¹], with marked inertia, constant normal basis and t=1 base section, has an automorphism of this profinite diagram fixing inertia and G_ℚ pointwise and taking its tangent tb₀ outside the global tangents.

The product decomposition lets a nonintegral profinite unit rescale only the base geometric Tate factor. It fixes the indicated zero sections but changes the Kummer exponent of t from 1 to the chosen unit, which is no integer. The units of ℚ[t,t⁻¹] have integral t-exponent. Choose profinite unit with component 1 at 2 and −1 at every odd prime. Its exponent cannot be an ordinary integer, so no global invertible function supplies it.

### E_IB_03_NILPOTENT · A, thm-nil-weights

At weight w=32+36j there are inequivalent pro-37 class-(w−1) tripod sections above the point 37 through class w−2 whose next obstructions are aΩ_w (a∈ℤ₃₇), of primitive order 37^v₃₇(B_w/w), unbounded in w.

Split the two adjacent integral central grades, and deform by an odd-weight primitive class. A Hall-word coefficient detects its cup against κ(37). McCallum–Sharifi's nonzero mod-37 cup lifts to a generator of the cyclic K-theoretic group; injective inflation preserves its order and Kellner's irregular-pair theorem makes it unbounded. At w=284 the order is 37², so a=37 fails to lift although its coefficient is divisible by 37. The undeformed point has a full tower.

### E_IB_03_NILPOTENT · B, thm-nil-allprime

For each R≥32, N≥1 and finite W of the allowed weights ≤R, an ordinary pair of infinite support in both coordinates lifts through R at every coefficient prime, agrees with point 37 modulo N, admits the separate 37-obstruction families at W, and may have an empty fiber at a bounded later class.

Prescribe private primes by Chebotarev and factorially small exponents. Strict localization of continuous cohomology retains the literal image of Frobenius minus one on null sequences; correcting these cochains through R yields continuity. At one new support prime cyclic Magnus words in a finite group algebra obstruct the entire later fiber. If e>0 is its chosen valuation, the first excluded pro-37 depth is at most 10(37^(v₃₇(e)+1)−1). The pair is chosen after R.

### E_IB_03_NILPOTENT · C, thm-nil-finite-invisible

For these weights the integral fixed-ramification inflation is injective but its following reduction to absolute H² with ℤ/37ⁿ coefficients vanishes for every n. The realized integral obstructions vanish locally and at every finite central exponent.

At 37 the dual twist 1−w has no invariants; unramified primes contribute no degree two. Finite global duality with the restriction kernel killed by Chebotarev yields zero reductions, and local finiteness identifies local integral H² inside their limit. Tame inertia gives injectivity before reduction. For w=32 the nonzero order-37 class gives a member of lim¹H¹(G_ℚ,ℤ/37ⁿ(32)); individual finite lifts cannot give a compatible sequence.

### E_IB_05_LEGENDRE · A, thm-legendre-density

For a noncuspidal Selmer section of the arithmetic tripod or a geometrically connected finite étale cover over a number field, ordinary integral centers have Dirichlet density one; for each n almost every ordinary boundary contact has multiplicity divisible by n.

Stix's dichotomy for a family with j-poles at every puncture gives contact divisibility and either density one or cofinite boundary reduction. The latter implies global cuspidality by Porowski Corollary 3.11; the Legendre poles pull back across finite covers. At 0 the displayed Legendre j has a pole of order two. A cover with local degree e gives a pole of order 2e, so the density argument still applies at that lifted cusp.

### E_IB_05_LEGENDRE · B, thm-legendre-realization

For a noncuspidal Selmer section of the tripod over ℚ, finite ramification of one Legendre V_ℓ for ℓ≥5 gives an ordered integral realization E_a of all Tate modules and cofinitely many ordinary integral localizations.

Density-one good elliptic traces and the Hasse bound give absolute irreducibility. Modularity supplies a weight-two eigenform whose traces are rational. Realize compatible lattices by isogeny, then use the four-torsion classes of a and 1−a to eliminate the quadratic twist and recover the ordering of E[2]. The volume version extends the starting coefficient prime to 2,3 using extra modularity input; for the prepared standalone result the displayed ℓ≥5 hypothesis remains.

### E_IB_05_LEGENDRE · C, thm-legendre-one-label

Cofinitely ordinary integral Selmer data over ℚ, with at least one ordinary localization and at most one cusp label among finite cuspidal localizations, give a rational point section.

Choose a unit with value one at the possible cusp. Its completed divisor has finite integral support and defines a rational element up to the finite unit signs. A cusp value would force that constant at an ordinary center too. With cusps excluded, Stix's adelic criterion recognizes the section. After relabeling a candidate cusp as 0, the unit 1−t has value 1 at this cusp but at no ordinary point of the tripod.

### E_IB_05_LEGENDRE · D, thm-legendre-all-contact

For an ordered integral realization E_a the simultaneous finite congruences of Theorem D at a candidate toric contact are necessary for cuspidality. If every dyadic branch reduces to a single possible cusp label then the section equals s_a.

A single determinant squareclass constrains all toric comparisons. Quantize valuations, regular-coordinate logarithms, Tate unit logarithms and good Frobenius traces using the same exponent tuple. An insoluble system excludes its cusp. Ordinary places fix their factor to one and strengthen the next test. For label 0 the two conditions are B_p=0 and 2A_p−8 log_p(2)=u_p D_p. The coefficient −8 is forced by the leading term 1/256. Solubility gives no section.

### E_IB_05_LEGENDRE · E, thm-legendre-rankone

For a realization E_a with dyadic height 1 or 3, suppose the Jacobian of aX³+(1−a)Y³=Z³ has rank one and T₃Sha=0. If a,1−a,−a/(1−a) are noncubes then the center at 3 is ordinary; one other possible label suffices for recognition.

Restrict the lifted section to the pointed cubic. An exceptional cusp would give a flex with incompatible Kummer class. Vanishing of T₃Sha makes the relevant class Mordell–Weil; rank one and the local logarithm make its free 3-adic localization injective. Apply the one-label argument after excluding this cusp. The paper treats 25/81 under the rank and Sha hypotheses. Its second cusp exclusion at 5 uses logarithmic valuations; those calculations alone do not establish the rank and Sha hypotheses.

### E_IB_06_ORDINARY · A, thm-ordinary-punctures

For every fixed finite S⊂ℚ of at least two marks there are classes of x−c in the power completion of ℚ×, realized simultaneously by an ordinary local x at each place, with infinitely many private nonzero integral valuations for each c.

Choose independent private anchor valuations, then use Chebotarev to add fresh primes compatible with all prior roots and congruences. Factorial exponents stabilize every finite-power quotient. A fixed small-prime Hensel neighborhood and a uniform large-prime bound yield ordinary local limits. An ordinary rational x has finitely many valuations in each coordinate; infinitely many private valuations already witness nonrationality for S={0,1}.

### E_IB_06_ORDINARY · B, thm-ordinary-finite-quotient

For every fixed finite arithmetic-stable geometric quotient Q of the tripod over ℚ the quotient joined with full geometric abelianization has a section projecting to s₃ in Q, with two infinitely supported abelian classes and joint ordinary local point classes everywhere.

Take the connected fiber product over the common abelian subcover through point 3. Preserve its local sheets while adding the two private supports, keeping the abelian intersection of radical and auxiliary fields fixed. Nested compact sets of geometric conjugators produce a single compatible joint conjugator locally. One may take A=3∏qⱼ^(N₀(j+4)!), B=−2∏rⱼ^(N₀(j+4)!) on disjoint supports. The pair varies with Q.

### E_IB_06_ORDINARY · C, thm-ordinary-density

For every everywhere ordinary completed tripod Kummer pair over ℚ its total boundary support has upper prime density zero; each label has bound φ(N)/N for squarefree N prime to a witness prime and nonzero witness valuation.

At the three boundary labels B,A,−A/B respectively become principal units. A nonzero integral valuation makes the radical Frobenius group a full affine group mod N. Counting fixed roots gives the bound; arbitrarily many prime factors drive it to zero. All-zero witness valuations reduce to special rational pairs. At a zero of positive multiplicity for A, the complement B≡1 in the residue field is automatically an Nth power for N prime to the physical prime.

### E_IB_07_PUNCTURES · A, thm-puncture-dyadic-recursion

The abelian field common to the factors of the fiber Zᵢⁿ=Dᵢ depends only on the 2-part of n. Its dyadic tower is unbounded exactly for a negative signed integral relation with zero valuation rows; otherwise it stabilizes by level 2^(a+2), where a is the maximal 2-adic valuation of a nonzero Smith invariant.

Intersect the abelian fields fixed by the root-tuple stabilizers. Odd radical translations lie in the commutator. At successive dyadic steps signed relation radicals supply precisely the elementary quadratic jumps when roots of unity are retained; the Smith form bounds the indices at which new relations can occur. For a single radicand −1 the valuation column is zero and the sign is negative. An odd relation exists, and the root field at level 2ʳ contains the primitive 2^(r+1)-th roots.

### E_IB_07_PUNCTURES · B, thm-puncture-finite-character-test

For 4∣n, an everywhere locally soluble radical cover and one extra puncture c, prescribed local points at the finite controlled places and infinity lift to an everywhere locally soluble augmented cover iff the product of local reciprocity elements for T−c is trivial on the common abelian fiber field.

Necessity is global class field reciprocity; outside the controlled set the evaluations vanish. Conversely give fresh primes Frobenius in the root stabilizers to solve the remaining ray-class condition, then use Hensel and a uniform Weil bound at the remaining primes. The bound for the controlled set may be taken above (2g+b+2)², with d=n^(k+1), 2g−2=−2d+(k+2)d(1−1/n), b=(k+2)nᵏ. For k=1,n=4 this gives g=3,b=12.

### E_IB_07_PUNCTURES · C, thm-puncture-local-constancy

For 4∣n, all rational twists and rational marks, the common-character evaluations of (T−c,χ) on ordinary local points are constant at every odd prime and over ℝ; the dyadic conclusion also holds for the harmonic and specified cubic configurations.

Kummer residue and norm conditions compare differences of evaluations at two local points; signed radicands and their common-character fields leave finitely many dyadic branches in the two indicated configurations. Purity extends these cyclic classes to the proper curves; their constant sum is a global obstruction. The two listed finite configurations are {0,1,1/2} and {0,1,2/3,−1/3}. The local constancy statement allows arbitrary rational twist coefficients.

### E_IB_07_PUNCTURES · D, thm-puncture-tripod-escaping

There is an ordinary infinite-support completed tripod pair, mod-four coordinates (3/4,1/4), for which the new mark −8 permits initialization at every finite level for any finite list of fixed centers, yet no rational squareclass supplies x_p+8 at every finite prime.

Build all old Kummer classes with cofinal exponents while imposing new odd valuations of x_p+8 at infinitely many fresh primes. The old construction kills each finite common-character obstruction. A single rational squareclass can have odd valuation at only finitely many primes. The datum x∞=3/4 meets the old real coordinates; each new controlled prime has to be accommodated only in the current finite extension, while their union is infinite.

### E_IB_07_PUNCTURES · E, thm-puncture-reciprocity-obstruction

There is an ordinary completed pair with Y_p=x_p−b units off a fixed finite set at every exponent, for b=−715208/36481, for which no global squareclass supplies these localizations.

Build the old coordinates and the local centers together while prescribing their quadratic norm residue. For d=18512174429 the Hilbert-symbol invariant of (Y_p,d) equals 1/2 at p=4679 alone; all other invariants, including the real place, vanish, contrary to global reciprocity. The resulting sum 1/2 in ℚ/ℤ excludes a compatible rational class already modulo squares despite the finite-support unit condition.

### E_IB_07_PUNCTURES · F, thm-puncture-compact-family

A geometric quotient of order 512 and nilpotency class six excludes prescribed local images at nine specified primes with a combined eighth-power class, and excludes a compact Cantor family of completed ordinary pairs.

The combined eighth-power class forces the section onto an index-eight cyclic cover. Killing the compactification meridians gives the proper abelian mod-two quotient. A quaternion with total local invariant 1/2 obstructs locally matching lifts there; preserving the same finite local requirements through a binary tree retains the obstruction on a compact family. The geometric kernel is F₂[τ]/τ⁶ ⋊ C₈, where the generator multiplies by 1+τ. Its order is 64·8, and iterated commutators produce successive powers of τ.

### E_IB_08_CUBIC · A, thm-cubic-family

Removing the nine flexes from the Fermat cubic gives an injective rank-24 integral family of pro-3 class-two section classes, unramified outside 3,17,∞ and locally equal to one fixed full class-two tangent section at 17. Every member lifts to class three; a rank-at-least-three congruence excludes class-four, metabelian and specified marked lifts for detected members.

Compute graph homology and tangent paths integrally. Drinfeld's relations restrict the residual central Frobenius correction to nine actions, all giving the same obstruction after quotient by changes of lift. Its ambient rank 24 and codimension-21 source restriction leave rank ≥3. Global localization supplies integral class-three lifts, while the tame relation at 17 applies to every prospective class-four lift. The paper's explicit witness (0,(1−C₂)b₀) projects to −3κ₃ on the proper exterior-square component. At least three members of any integral basis fail this test.

### E_IB_09_FINFERMAT · A, thm-ff-main-boundary

On the proper Fermat curve over F_Q, char∤3n, different coordinate components give different geometrically pro-3 point-section classes. In a nonempty component fibers are cosets of a common μ_h, h∣gcd(n,Q−1), 3∤h; if 3∣n then h=1.

An invariant path connecting equal section classes is unique. Equality across components would split the coordinate S₃-action. Pál identifies the two C₃-splittings with fixed points exchanged by the transposition, excluding an S₃ splitting. Diagonal symmetries give cosets; cusp divisor differences have exact order n by the smallest pole order. For n=5 with Q≡1 mod 5, d=5 and the alternatives are 15 distinct boundary classes or 3; the theorem does not select between these two cases.

### E_IB_09_FINFERMAT · B, thm-ff-main-depth

At a set of rational primes of natural density 1/10, including 11, the proper Fermat quintic's geometrically pro-3 quotient of class three has a single section class. The condition is q≡1 mod 5 and order-20 Frobenius on Jac(v²+v=u⁵)[3], q∤15.

Three degree-five quotients give the integral decomposition of first homology. The residual eigenvalue exponents 1,3,7,9 mod 20 have no zero sum of length at most three, hence Fr−1 is invertible on each of those lower-central layers. Kill a cocycle one central layer at a time, and count the Frobenius classes by Chebotarev. Over F₁₁ a nonzero fifth power is ±1 and a sum of three such terms cannot be 0. The only quintic points are the 15 coordinate points, all indistinguishable through class three.

### E:FLAGGED_149:G5 · galois-category

Some finite subgroups of a closed surface mapping class group cannot occur as deck stabilizers of a cover with that source.

The genus-two hyperelliptic involution has six fixed points. Even another free orientation-preserving involution on that surface would have orientable quotient of Euler characteristic −1, impossible. Finite Nielsen realization permits fixed points. The original is 142/008, misindexed as 149/008.

### E:FLAGGED_149:G7 · galois-category

The finite-index condition on arrow orbits does not make a raw contracted product Hausdorff or embed the completed stabilizer in the completed endpoint groups; take its image closure.

With endpoint groups ℤ and 1, the raw quotient ℤ∖Ẑ is non-Hausdorff because ℤ is properly dense. With source group ℚ acting on ℤ∖ℚ, the stabilizer ℤ has nonzero completion but the ambient ℚ has no finite quotient. Original 142/012,014.

### E:FLAGGED_149:G9 · galois-category

An injective stabilizer map into the completed endpoint group does not secure uniqueness of marked factorization unless its image is closed.

In the one-arrow ℤ example pick α∈Ẑ∖ℤ. The factorizations through 1 and α coincide after completion, and no integral stabilizer compares them. A closed embedded stabilizer contains every discrepancy in its closure. Original 142/014.

### E:FLAGGED_149:Z142c · galois-category

Geometric fundamental groups of affine curves in characteristic p need not be invariant after algebraically closed base extension. The proper or prime-to-p comparisons and characteristic-zero comparison survive.

Over k=F̄_p adjoin a transcendental t and algebraically close. The Artin–Schreier torsor yᵖ−y=tx on the tripod has reduced principal part tx at infinity. A coboundary with a pole has pole order divisible by p, so no class with coefficients in k can give this reduced simple pole. Original 142/015–016.

### E:FLAGGED_149:Z142e · galois-category

A path through composites of finite covers and puncture-filling immersions need not be a two-sided isotopy; fixed ramification data and fixed incidence partition suffice locally.

Square z³−3z+t and delete its branch preimages along a real interval. The finite critical values are 0,(t−2)²,(t+2)²; two coincide precisely at t=0, though source and target remain of types (0,20),(0,3). Endpoint compactification preserves the count of distinct values. When incidence is fixed, disjoint-disc isotopy and the covering homotopy property trivialize the family. Original 142/018–019.

### E:FLAGGED_149:res:B4 · faithfulness

A translation carrying a nonempty open part of a hyperbolic generalized Abel curve back into the curve is forced to be trivial except in type (1,1). Full setwise equality forces triviality also there.

On E:y²=x³−x take P=(0,0); translation by P preserves E minus {O,P}. In positive genus ≥2 a free translation quotient preserving H₁ contradicts Riemann–Hurwitz. With ≥2 punctures the kernels on the meridian module recover the missing subset; a one-point modulus loses its meridian.

### E:FLAGGED_149:res:B7 · faithfulness

Prime-to-p Kummer on a semiabelian group over K finitely generated over F_p kills exactly the p-primary torsion. Distinct point sections of a hyperbolic once-punctured elliptic curve can have identical prime-to-p abelian images.

Intersect nG(K) over n prime to p. For y²=x³+3x+2 over F₅ there are precisely O and (1,±1),(2,±1), a group of order five. A single deleted origin contributes no geometric abelian meridian, so the two chosen rational points have the same prime-to-five Kummer classes.

### E:FLAGGED_149:res:B11 · faithfulness

An affine hyperbolic polycurve need not immerse in any semiabelian variety, even with both levels of genus zero.

Take the diagonal quotient by μ₃ acting on (z,w) by (ζz,ζw), with z on the degree-three pullback of the tripod and w on the sphere minus μ₃. On the product all units factor; the w-divisor of an invariant unit has equal coefficients on three punctures, hence degree zero forces all coefficients zero. Maps to the abelian quotient extend to ℙ¹×ℙ¹ and are constant. Every semiabelian map contracts the fibers.

### E:FLAGGED_149:res:B12 · faithfulness

The universal pointed semiabelian recipient of a reduced connected finite-type scheme can have different first ℓ-adic homology.

A nodal rational cubic normalizes to ℙ¹, so every map to a semiabelian variety is constant. Identifying the two preimages of the node adds a circle: cyclic chains of n copies give finite étale covers, yielding H₁=ℤ_ℓ although its semiabelian recipient is zero.

### E:FLAGGED_149:res:B13 · faithfulness

For positive genus a nonzero translation in the kernel J_D→J_C has disjoint generalized Abel image. For genus zero two such images can intersect in one point, with at most one for each nonidentity translation.

In positive genus the compact Abel map separates points. On the tripod α(t)=(t,t−1), a translate (a,b) requires s=at and s−1=b(t−1). If a≠b this forces t=(1−b)/(a−b); (a,b)=(2,3) gives s=4,t=2. Extra punctures impose their own linear equalities.

### E:FLAGGED_149:ZCF3 · faithfulness

Equality on geometric H₁ alone fails to distinguish maps into an elementary hyperbolic target, even when arithmetic pro-ℓ abelianization distinguishes them.

The two rational point maps 2,3 to the tripod have zero geometric homology map. The unit t reads arithmetic Kummer classes 2 and 3; v₂(3/2)=−1 prevents equality modulo any ℓⁿ.

### E:FLAGGED_149:ZCF4 · faithfulness

A nondominant closed immersion of a smooth surface in a product of three proper hyperbolic curves can induce an isomorphism of the full arithmetic fundamental groups.

Take C:y²=x⁵−x and pull the displayed trilinear form in ZCF4 back to C³. Its nonzero restrictions on fully branched tuples, invertible bilinear sections and ordinary gradient test give a smooth ample divisor. Étale Lefschetz gives π₁-isomorphism; its dimension is two. The open Hom theorem for hyperbolic curve targets has a different hypothesis.

### E:FLAGGED_149:F9.3 · faithfulness

Étale-topos fullness fails for arbitrary geometric morphisms over ℚ; even pinned fullness after universal homeomorphisms fails for smooth proper elliptic curves over ℂ.

A coefficient splitting at t=0 gives a point of the rational-line étale topos over ℚ landing at its generic point. Over ℂ conjugate a transcendental Legendre parameter λ to 2λ. This gives a pinned equivalence, while j(λ)≠j(2λ) excludes an algebraic isomorphism over ℂ.

### E:FLAGGED_149:F9.4 · faithfulness

Pinned fullness after universal-homeomorphism localization fails on the affine line over F₃.

An arbitrary γ∈Ẑ gives a relative base 2-automorphism of the identity. A perfected polynomial fixing every closed point must be an integral Frobenius power: counting roots of P(T)−T^(3^i) over F_(3^N) rules out every other polynomial. Closed points of every degree force any further base ambiguity to lie in ⋂n nẐ=0, leaving nonintegral γ unrealizable.

### E:FLAGGED_149:F10c · sections

For G_m over a characteristic-zero field, both rational cusp packets coincide with the entire set of section classes, including all ordinary points; affine hyperbolicity restores packet disjointness.

The pointed extension is T⋊G_K. At zero all of T occurs as inertia; at infinity the generator is inverted. Both local maps on classes therefore identify with H¹(K,T), and the ordinary point a has class κ(a).

### E:FLAGGED_149:ZCF7 · sections

Over F=ℚ(μ∞) the smooth proper normalization of z⁶+2y³+4=0 has genus four and an arithmetic section but no F-point, disproving the unrestricted extension to cyclotomic ground fields.

Map to X³+2Y³+4Z³=0. At 2 in any finite cyclotomic field the ramification degree is a power of two; the three valuations are distinct mod 3, so their minimum cannot cancel. The six tame branch points give genus four. The projectivity of G_F provides compatible lifts through characteristic finite geometric quotients.

### E:FLAGGED_149:F17.2 · generization

The proper curve y²=(x³−t⁶)(x³−1) over ℚ((t)) has bad reduction and nontrivial outer inertia but its monodromy is the identity even on every class-two geometric quotient.

Set x=t²X,y=t³Y on the inner chart. Its stable fiber has two smooth elliptic components joined at VW=t. The vanishing loop is the commutator [a₁,b₁]; twisting conjugates one side by it, and it is central modulo Γ₃.

### E:FLAGGED_149:F17.3 · generization

For ℙ¹ over ℚ((t)) minus 0,t,1,∞, marked reduction is bad and inertia is trivial on H₁ yet noninner on class-two pro-ℓ quotients at every prime.

The collision twists the two meridians a,b simultaneously by ab while fixing c. In class two an inner automorphism matching the a,b actions needs abelian coordinates (1,1,0), which adds [a,c][b,c] to the image of c. Thus it cannot match.

### E:FLAGGED_149:F17.4 · generization

For the same collision the coefficient splitting gives an outer residue action unrealizable by a smooth hyperbolic curve even after every finite extension of ℚ.

The annulus xz=t carries a fifth cyclotomically normalized inertia line, generated by ab alongside a,b,c,(abc)⁻¹. Their five distinct lines in rank-three homology would, by Nakamura's inertia criterion, require at least five punctures. An affine curve of free rank three has at most four.

### E:FLAGGED_149:F17.5 · generization

Bad reduction can coexist with a geometric residue action for every continuous splitting, even over ℚ itself.

The punctured elliptic curve y²=x³−t²x is the ramified quadratic twist of Y²=X³−X. Inertia acts by −1 on H₁, excluding good reduction. Restricting along any residue splitting gives an ordinary quadratic character of G_ℚ; its constant elliptic quadratic twist realizes the residue action.

### E:FLAGGED_149:F17.8 · generization

Individual nodes and branches need be invariant only under an open residue Galois subgroup, where the inertia action is cyclotomic.

The stable special fiber of y²=(x²+1)²(x²−2)+t has nodes at ±i with smooth normalization w²=x²−2. Conjugation exchanges the two node classes. Passing to a finite extension fixes both nodes and branches.

### E:FLAGGED_149:D6 · sections

Neither normalizer formula for inertia holds without qualifications: geometric normalizers can strictly exceed inertia and an arithmetic normalizer can strictly exceed the decomposition group of the chosen valuation.

The x-adic valuation on ℚ(x,y) has residual geometric extension √y. In three variables refine a divisorial valuation by a valuation of divisible group ℚ. The refinement leaves inertia unchanged, while its decomposition group shrinks; √(1+y) distinguishes prolongations.

### E:FLAGGED_149:D7 · sections

Trivial inertia detects the existence of a center for a DVR on a good elementary curve tower excluding fiber types (0,0),(0,1), but the converse fails for arbitrary valuations even on a product of tripods.

A center annihilates inertia by strict henselization. For DVRs apply the extension criterion stage by stage, using properness or Kummer theory in the allowed nonhyperbolic cases. A valuation of divisible value group centered at (0,2) on the compactified product has trivial inertia and no interior center; the infinity DVR on A¹ gives the omitted-type exception.

### E:FLAGGED_149:D9 · sections

For a decomposition splitting at the t-adic rational place of ℚ(t), the two function-field centralizers in (32)–(33) for the cyclotomic-kernel action equal nonzero inertia; on a hyperbolic model containing the point the corresponding fixed groups vanish.

The cyclotomic-kernel centralizer maps trivially in the arithmetic base, and its geometric part equals the compatible peripheral inertia in the cofinal open models. The cover √t detects it. Filling at zero kills this inertia and sends the splitting to the interior point of ℙ¹ minus 1,2,∞.

### E:FLAGGED_149:ZD4 · sections

Codimension-one valuations in the residue-transcendence sense are divisorial. For trdeg≥2 the Riemann–Zariski space has no nonempty affine open; contrary to scan 123 its model opens are closed under finite unions and intersections.

Lift independent residue generators and choose one element of positive value. The resulting finite field extension of a t-adic rational function field makes the valuation divisorial. Dominate finitely many models to take unions. A valuation at the exceptional divisor of a blowup and a proper refinement have the same contracted global prime but are distinct points, excluding an affine open about them.

### E:FLAGGED_149:ZD5 · sections

A section can normalize identical nontrivial inertia from distinct valuations of residue field exactly K; normalization alone does not put it in each decomposition group.

Refine the z-adic valuation of ℚ(z,x,y) by two divisible-group valuations on the residue field centered at x=0 or 1. Both yield the same Tate inertia. A splitting chosen along x=0 cannot lie in the second decomposition group: its sections at 0 and 1 would coincide on a hyperbolic model.

### E:FLAGGED_149:ZD6 · sections

A subgroup of D_v with open image in D_v/I_v need not centralize I_v. A cyclotomic-kernel condition is necessary even for the inclusion of inertia in its centralizer.

For the t-adic rational place take a decomposition splitting. The section lifts a residue-field complex conjugation, which conjugates an odd ℓ-adic meridian to its inverse. Restricting the section to ker χ removes that obstruction.

### E:FLAGGED_149:ZD7 · graphs

Even the commensurability classes of local boundary-inertia images are model-dependent, and distinct valuations can define equal inertia images.

Blow up the crossing at (0,0) in the product of compactified tripods. The new exceptional meridian maps diagonally a↦(a,a) into the two cusp factors. It has nontrivial projection to both and infinite index in their product, so is commensurable with none of the old local images.

### E:FLAGGED_149:E2 · graphs

The meridian map from a crossing in a smooth normal-crossings compactification of an elementary hyperbolic surface can have a full Tate kernel. Products of the proper curves instead give injective meridian maps and the terminal smooth normal-crossings compactification for a product of hyperbolic curves.

Blow up (0,2) in the compactified product of tripods. In x=uv,y=2+v both coordinate meridians contribute to x alone, giving (a,b)↦a+b. On the original product each branch maps to its own factor. The projections extend from other such compactifications: a base point for a map to a thrice-punctured sphere would require three distinct boundary branches at one smooth surface point.

### E:FLAGGED_149:E5 · graphs

The homotopy boundary from π₂ of a normal-crossings stratum to its branch torus need not vanish even in the compactification of a product of three tripods.

Blow up (0,2,2). The exceptional ℙ² and the transformed boundary meet along a whole ℙ¹. Their normal lines on it are O(−1) and O(1); the connecting map sends 1 to (1,−1) in the chosen order. The tube then has one independent meridian.

### E:FLAGGED_149:E6 · sections

A discrete valuation of a finitely generated field may have algebraic residue of infinite degree. In characteristic zero the map to the local group at its center is open exactly when residue degree and the kernel of the inertia character map ψ_v are both finite, and surjective precisely for trivial defects.

Embed ℚ(t,y) in Q̄((t)) by y=Σ√pⱼ t^(j+1). Its infinite coefficient Galois orbit ensures transcendence. The norm of y minus each finite truncation recovers the next square root after dividing by its leading power of t, giving the infinite multiquadratic residue. The local subgroup index is the residue index times the index on geometric inertia.

### Volume I-B, 01_selmer, 1.1 · thm-sel-realization

For a noncuspidal rational tripod Selmer section and any coefficient prime r, finite ramification of its rational Legendre representation, cofinite ordinary integrality, and marked integral realization at a unique rational a are equivalent. At most one prime of negative j-valuation forces the point section.

At coefficient three one uses full odd modularity; the dyadic implication invokes the stated modularity theorem for two-dimensional dyadic representations, including de Rhamness at cuspidal localizations. Hasse traces imply irreducibility, Hecke traces give a rational elliptic newform, and isogeny plus four-torsion fixes its ordered integral lattice. With only one bad prime the remaining local centers meet the one-label criterion.

### Volume I-B, 01_selmer, 1.2 · thm-sel-abelian

For any split finite marking on the line over ℚ or an imaginary quadratic field, an everywhere ordinary completed tuple has boundary reductions of natural density zero among finite places.

An integral valuation prime to a chosen squarefree exponent gives the full translation subgroup on radicals. Chebotarev counts the affine elements with a fixed root. The field has finitely many units, so tuples having zero divisor introduce no new positive-density support.

### Volume I-B, 01_selmer, 6.8 · thm-legendre-all-contact

In an ordered Legendre realization the common determinant squareclass couples simultaneous toric valuation, unit-logarithm and optional good-Frobenius trace congruences; exhaustion to one possible contact label in each dyadic branch implies s=s_a.

Use the same exponents in both Kummer coordinates and in every local equation. At dyadic height two retain all three possible valuation pairs (2,0),(0,2),(−2,−2). A failed equation forces ordinarity, setting that prime's factor to one in every subsequent test.

### Volume I-B, 01_selmer, 7.2 · thm-legendre-normalized

An ordered integral realization whose parameter is any cross-ratio transform of ±16pⁿ, with p odd and n≥1, determines the point section.

A normalized valuation excludes one marked contact. Another would place the small Tate nome on a rational Kummer line. Comparing nonzero integral valuations makes the ratio of powers rational, hence the nome algebraic, contrary to the p-adic modular transcendence theorem.

### Volume I-B, 01_selmer, 7.3 · thm-legendre-two-primes

For any set S of at most two rational primes an ordered integral realization with a and 1−a both S-units gives the point section.

Clear denominators to obtain a coprime S-smooth additive triple. Its disjoint supports reduce the cases to one label or to the normalized prime-power recognition. For S={2,3} the positive primitive shapes are (1,1,2),(1,2,3),(1,3,4),(1,8,9), giving 3+6+6+6=21 parameters.

### Volume I-B, 01_selmer, 7.4 · thm-legendre-five-fourteen

The marked integral parameter 5/14 and all its cross-ratio transforms are recognized.

Here 1−a=9/14. The possible contacts involve 3,5,7. The complete local unit-log equations at 3 and 5 exclude their cuspidal possibilities, and the surviving possible label at 7 is handled by the one-label theorem.

### Volume I-B, 01_selmer, 8.2 · thm-legendre-rankone

For dyadic height one or three the noncube hypotheses on a,1−a,−a/(1−a), together with rank one and vanishing T₃Sha of the auxiliary diagonal cubic, force ordinarity at three; only one other possible label implies point recognition.

The local center at an exceptional cusp would be a flex. Its Kummer class conflicts with the distinguished global nontorsion cubic point because the free rank-one completed Mordell–Weil group injects under the 3-adic logarithm; vanishing of the Tate module of Sha excludes non-Mordell–Weil lifts.

### Volume I-B, 01_selmer, 11.1 · thm-ordinary-punctures

For any rational finite marking of size at least two, finitely many nonempty prescribed local opens, a real component and H≥1, a Cantor family of ordinary tuples agrees with one common rational point modulo H-th powers globally, with infinite private integral support in every coordinate.

Start with a rational weak approximant carrying private anchors for the marks. Use signed radical intersections and Chebotarev to choose fresh private primes, clearing the same H throughout. Independent binary branches retain all initial open conditions, and the first different valuation distinguishes their limits.

### Volume I-B, 01_selmer, 12.1 · thm-ordinary-finite-quotient

For any arithmetic-stable finite geometric quotient Q the rational tripod admits a section of Q joined with full abelianization, matching point 3 in Q and ordinary locally in the joint quotient everywhere, with both coordinates infinitely supported.

The lifts are prescribed in one connected component over the common abelian subcover. Nested compact sets of local conjugators meet simultaneously, giving one compatible conjugacy for both coordinates at each prime.

### Volume I-B, 01_selmer, 13.2 · thm-sel-full-congruence

For given finite local opens, real component and M, an ordinary nonpoint Cantor family congruent modulo M-th powers to s_R has joint full-congruence/abelianization lifts projecting to s_R in congruence. Every such lift fails local point-or-cusp geometry at infinitely many primes.

Match the finite common abelian intersection using the mod-16 and mod-three quotients. At private primes the ordinary candidate has multiplicative inertia while the rational reference curve has good reduction; the cusp alternative has Frobenius trace incompatible with its Weil bound after finite extension.

### Volume I-B, 01_selmer, 14.2 · thm-puncture-dyadic-recursion

The abelian field common to all root-tuple factors is unchanged by odd exponent factors; the explicit dyadic character recursion is unbounded precisely for a signed negative integral valuation relation and otherwise stabilizes by the Smith threshold.

An odd translation is a commutator. At a dyadic step every possible new relation field is quadratic relative to its predecessor, and absence of the requisite roots of unity freezes the tower. A zero valuation relation of odd sign forces the next cyclotomic layer at every level.

### Volume I-B, 01_selmer, 14.8 · thm-puncture-finite-character-test

For 4 dividing n the extra puncture test over ℚ is exactly vanishing of the product of local reciprocity evaluations on the common abelian fibre field, for the actual prescribed controlled local points.

Character reciprocity proves necessity. For sufficiency choose fresh Frobenius elements fixing old-fiber root tuples in the required ray classes, then solve the remaining local conditions by Hensel and the uniform Weil bound.

### Volume I-B, 01_selmer, 15.1 · thm-sel-local-universal

Given p,n and distinct old and new rational marks, a terminating algorithm decides constancy of the common-character evaluation on ordinary local centers simultaneously for all rational twists. It computes each twist's exact image and returns certified witnesses for failure.

Repeated valuation rows give the same global radical information and can be compressed to finitely many primes. On bounded p-adic residue balls enumerate local rows; sufficiently deep puncture neighborhoods contribute only a single free coordinate or a diagonal. Compare stabilizers and local reciprocity on that finite list.

### Volume I-B, 01_selmer, 16.1 · thm-sel-512

The genus-three cyclic eighth-root compactification gives an arithmetic-normal geometric quotient of order 512, class six. Its combined eighth-power condition and nine specified local centers exclude every Selmer lift there, including a compact Cantor family of ordinary tuples.

On W⁸=t²(1−t)/(64a²) kill the three independent boundary relations in the mod-two abelianization of the index-eight group. The proper Jacobian descent has a quaternion of total invariant one half, obstructing the section. The resulting semidirect factors have orders 64 and eight.

### Volume I-B, 01_selmer, 17.1 · thm-sel-nil

Above the class-(w−2) image of 37, w=32+36j, the integral pro-37 obstruction has the full Bernoulli order, is locally zero, and survives no global finite-central reduction.

A primitive Hall coefficient extracts the cup with 37. McCallum–Sharifi supplies the mod-37 generator; the cyclic integral target has the Bernoulli order by K-theory. Restricted inflation is injective integrally, while local duality and finite descent kill each finite reduction.

### Volume I-B, 01_selmer, 18.1 · thm-nil-allprime

After R≥32, N and finitely many admissible weights ≤R are prescribed, an everywhere ordinary pair with two infinite supports lifts through R at every prime, matches point 37 in the finite Magnus quotient modulo N, has the indicated separate Bernoulli families, and may fail at a bounded later depth.

Choose one multiple for all denominators to depth R. Variable exponents preserve local inverse radii during the Chebotarev construction. At one new support prime the cyclic-word argument in a finite group algebra bounds the depth beyond which the fiber is empty.

### Volume I-B, 01_selmer, 19.1 · thm-nil-infinite

For each fixed finite R≥32 an ordinary two-infinite-support pair has a pro-37 lift to class R and a separate class-31 family above its class-30 projection, lifting to 32 exactly for parameters divisible by 37.

Null sequences of residual exponents give continuous inertia cochains. Kill the strict localization image and then the remaining finite fixed-support cohomology at each stage up to R. Twisting class 31 extracts the primitive order-37 cup, leaving the zero twist equal to the original projection.

### Volume I-B, 01_selmer, 20.1 · thm-nil-later

For each R≥32 and m,N≥1, the infinite-support pair can match point 37 modulo 37ᵐ in the finite Magnus quotient and modulo global N-th powers, yet its least empty pro-37 class r satisfies R<r≤10(37^(v₃₇(e)+1)−1) for a positive private valuation e.

Make the old comparison before choosing the new prime. Project the tame Frobenius relation at that prime to cyclic words in the finite exponent group algebra; the integral inertia exponent survives there at the indicated augmentation length.

### Volume I-B, 01_selmer, 22.2 · thm-nil-fixed-fibre

For one literal continuous abelian cocycle a, its integral pro-ℓ class-r lifts form a compact space continuously parametrized by a closed subset of a finite power of ℤ_ℓ, with polynomial Hall coordinates, even when a has infinite support.

Fix the lower cocycle and express higher lifts by fixed cochains and finite-type higher cocycle differences. Crossed-homomorphism identities impose closed polynomial conditions. Compact projections then give compatible lifts if every depth for this same a is nonempty.

### Volume I-B, 02_fermat, A · thm-fermat-combined

For odd n≥3 sharing a prime factor with 231, every local witness at three of a locally ordinary-or-cusp Fermat section preserving pro-3 abelianization has one of the three distinct rational cusp centers. At exponent 11 compact Selmer localization is injective at each coefficient prime, with rank six at three.

Apply the proper cyclic quotients in adjacent coordinates, then use the affine units to separate centers whose compact Jacobian classes can coincide. At eleven the rational rank and the analytic input give finite Sha and rank-one logarithms on the isogeny factors establish integral injectivity.

### Volume I-B, 02_fermat, B · thm-p3-unrestricted-main

For n=3ʳ the full geometric pro-3 group and each quotient retaining abelianization and torsion-free lower-central grades have exactly three point-or-cusp Selmer packets, each parametrized by H¹(ℚ,ℤ₃(1)); localization at 3 on H¹(ℚ,T₃J_n) is injective.

Start with the unique rational cusp detected by its abelian Kummer coordinates. The local arithmetic generators detect the next graded difference; Frobenius weights and torsion-freeness kill it. Continuing over all grades determines the full section, with no finite-ramification condition on its cusp parameter.

### Volume I-B, 02_fermat, C · thm-p3-restricted-main

At n=3ʳ any abelianization-preserving pro-3 quotient has three packets among sections whose full cocycle is unramified outside S and whose localization at 3 admits a full geometric witness, for S={3},{3,7}, or {3,q} with q≡2,5 mod 9.

For these sets the local arithmetic group at three generates the required finite-ramification pro-three source. Agreement with the cusp there thus determines the cocycle globally, even if higher grades have torsion. The allowed packet parameters are the sums of the ℤ₃ Kummer lines of the primes in S.

### Volume I-B, 02_fermat, D · thm-p3-arbitrary-main

At each n=3ʳ there are continuum many distinct sections unramified outside 3 that are neither ordinary nor cuspidal at 3. One family has infinite-order compact elliptic classes and another has zero compact Jacobian class and valuations (1,b), b in 3+9ℤ₃.

The local pro-three source supplies independent cocycles; reading the elliptic quotient separates the first family and the two affine units separate the second. An ordinary point with v₃(x)=1 on xⁿ+yⁿ=−1 must have v₃(y)=0. The pair (1,b) violates this and the cusp valuation lines.

### Volume I-B, 02_fermat, E · thm-ce-main

The proper exponent-eleven Fermat Jacobian has rank six and finite whole Sha. At every coefficient prime ℓ its compact integral Selmer group injects into local H¹ at ℓ; at three it is free of rank six.

Decompose the Jacobian into its arithmetic isogeny factors. Use the order of the individual Hilbert coefficient L-function and an enclosed central integral in the Gross–Zagier and Kolyvagin input. Rank-one local logarithms detect the free parts; checking torsion before undoing the isogeny retains injectivity at eleven as well.

### Volume I-B, 02_fermat, F · thm-local-main

For an odd Fermat exponent, local cuspidality at three already holds in every pro-3 quotient retaining abelianization if 3 divides the exponent or if a divisor d≥5 prime to three has vanishing compact 3-Selmer for Jac(v²+v=uᵈ).

Push the section along two cyclic maps using adjacent coordinates. Vanishing on their compact Jacobians forces the special Kummer fibers; their intersection leaves only the three rational coordinate points, and each full witness must have such a center.

### Volume I-B, 02_fermat, G · thm-separation-main

Over ℚ₃ the three Fermat rational cusp packets are disjoint in pro-3 abelianization at every odd exponent, even though the compact cusp Kummer classes coincide when 3∤n. The tripod's three local packets are pairwise disjoint and miss all ordinary points in its pro-3 metabelian quotient.

Take ratios of adjacent coordinates as affine units and compare their classes in each cusp chart. The resulting conditions are incompatible across centers. In the tripod pass to a finite abelian covering before applying the same local unit test, which is available inside the metabelian quotient.

### Volume I-B, 02_fermat, H · thm-relative-main

For n=dm, m>1 prime to ℓ, the map to the level-d geometric pro-ℓ group is onto; in homology its relative summand M has rank n²−d². For every finite set of places of a number field, its H¹ localization kernel contains a closed product of countably many ℤ_ℓ.

The cover transfer divided by its prime-to-ℓ degree splits homology integrally. Choose private splitting primes and relation-compatible global classes vanishing at the specified places. Successively isolating their private coordinates recovers every coefficient of the convergent sum, embedding the compact product as a closed subgroup.

### Volume I-B, 02_fermat, I · thm-cubic-family

For the punctured Fermat cubic all 24 independent parameters yield integral class-three lifts. A necessary class-four condition on their reductions has rank exactly eight, also obstructing metabelian lifts and one marked peripheral quotient; at least eight members of every basis are excluded.

Solve the integral rank-24 parameter graph before mod-three reduction. Quotient the degree-four errors by lift indeterminacy in all nine allowed Frobenius actions; the 21 graph coordinates vanish mod three. The last 24 columns have an 8-row minor of determinant two and sixteen independent null vectors. This certifies exact rank eight, without a converse on the kernel.

### Volume I-B, 02_fermat, J · thm-ff-main-boundary

For the proper Fermat curve in characteristic prime to 3n the three boundary components are separated by pro-3 sections. Each component is partitioned into cosets of μ_h for h dividing gcd(n,Q−1) prime to 3; h=1 if 3 divides n.

An invariant path between equal sections is unique. A cross-component collision would split the S₃-action, but a transposition interchanges the two C₃-splittings identified by Pál. The diagonal group then forces equal within-component coset sizes, and a pole-order calculation gives exact order n of each relevant cusp difference.

### Volume I-B, 02_fermat, K · thm-ff-main-depth

At rational primes q≡1 mod 5, q∤15, with order-20 Frobenius on Jac(v²+v=u⁵)[3], every pro-3 class-three section of the proper quintic is conjugate to one point section. These primes have density 1/10 and include 11.

The four Frobenius eigenweights have no zero-sum word of length at most three. Invert Frobenius minus one grade by grade; its inverse is polynomial in Frobenius, preserving stable quotient kernels. At eleven all fifteen points lie on the boundary. A length-four zero sum prevents extending this proof to the next class.

### Volume I-B, 02_fermat, 13.1 · thm-fermat-regular-packets

At an odd regular prime p, exponents pʳ have exactly three locally geometric packets in the full pro-p group and in abelianization-preserving quotients with torsion-free grades. For odd multiples of p the same holds in finite derived and maximal prosolvable quotients, with full completed tangent parameters.

Regularity controls primary units; saturation rules out divisible preimages in the second-case local annihilator. At five intersect all six coordinate translates before counting their orbits. Having fixed a compatible center in every local disc, build the global cusp parameter and apply the local-global theorem.

### Volume I-B, 02_fermat, 14.1 · thm-fermat-mixed-primary

For a=5 or 7 and r≥1 the curves of exponent a·3ʳ have exactly three pro-3 packets under the same torsion-free-grade hypothesis. At r≥0 localization at three injects on compact 3-Selmer and on the indicated finite-ramification compact nonabelian cohomology.

The local arithmetic source must generate globally with both coefficient and auxiliary primes allowed. Maximal-order ideal tests certify the class tower and explicit-formula discriminant bounds rule out remaining residue extensions. This verifies the generation needed by the central-series induction.

### Volume I-B, 02_fermat, 15.1 · thm-fermat-thirteen-split-prime-descent

A generating obstruction for proper X/ℚ comes from a nonconstant map to A with finite A(ℚ), curve image not a torsion translate of an elliptic subvariety, and vanishing T_ℓSha at almost all primes fully split in one finite Galois extension: then finite abelian descent leaves precisely X(ℚ).

The split coefficient primes test the divisible intersection on the image after base change. Non-elliptic image bounds the torsion intersection; the resulting finite support descends to rational points, with real connected components tracked on return.

### Volume I-B, 02_fermat, 15.2 · thm-fermat-thirteen-thirteen-selmer-intro

At exponent thirteen a generating fourfold quotient P has P(ℚ) cyclic of order 13, with central L-value strictly between 2.632 and 2.636 and vanishing rational Selmer and T_pSha at almost all completely split primes of the specified degree-eight field. Finite abelian descent succeeds for every multiple of thirteen.

Take the nontrivial part under coordinate cycling on A⁴B+B⁴C+C⁴A=0. Ordinary local flags and auxiliary twists allow specialization of the one-character Euler-system bound on its CM integral lattice. The proper descent criterion uses this split-prime bound; other coefficient primes and the entire Sha remain undecided by it.

### Volume I-B, 02_fermat, 16.1 · thm-fermat-nineteen-descent

For a positive multiple of nineteen the modified adelic points of the proper Fermat curve surviving finite abelian descent are precisely the rational points, for both signs. A generating sixfold at exponent nineteen has rank zero and finite whole Sha.

Use the sixfold isogeny factor and check the simple central zero of the specified Hilbert coefficient form with the unitary normalization; Gross–Zagier-type consequences and the arithmetic comparison give the requisite rank and Sha. Pull the point-support assertion back by the power map. The even all-plus model also has empty real locus.

### Volume I-B, 02_fermat, 17.2 · thm-fermat-thirtyone-height

At exponent 31, E₁₆,E₁₈ lift from λ³ but fail from λ⁴; E₂₈ is the rational torsion Kummer line. E₂₂ and E₂₄ lift from λ¹⁵, and any first loss must occur simultaneously in grade k≡16 mod 30. Ruling out E₂₄ at one finite level would imply rank zero for the remaining factor.

The order-three eigenspaces pair by the alternating derived Cassels–Tate pairing. Compute their low-level unit reductions with the inverse-action weight convention. At higher levels dual characters enforce paired losses in the specified congruence. The level-16 pairing has not been evaluated.

### Volume I-B, 02_fermat, 25.3 · thm-cubic-frobenius-word

At norm 289 the normalized Frobenius word equals m⁶[n,[n,m]] modulo the fourth Zassenhaus group P⁹(γ₂P)³γ₄P, for every allowed conjugate normalization.

Reduce the signed local Frobenius action in the normalized free pro-three generators and compute its Hall coefficients through degree three. The two surviving terms have precisely the displayed linear-power and iterated-commutator coefficients; changing the allowed conjugation preserves the coset.

### Volume I-B, 02_fermat, 31.4 · thm-alternative-cubic-seven

A second, independent-of-action necessary lifting test on the rank-24 punctured cubic family is onto a seven-dimensional space over F₃. Seven named graph parameters map to independent vectors; its kernel has dimension 17.

Remove the 13-dimensional cubic-lift ambiguity and 34-dimensional fourth-degree-word ambiguity, of joint rank 40. Adding the seven graph directions raises rank to 47, uniformly in all nine actions. Their reductions have indices 1,2,3,4,5,7,8 in the integral graph basis.

### Volume I-B, 02_fermat, 5.4 · thm-p3-restricted3

For a finite ramification set S containing 3 satisfying the arithmetic local-source generation criterion, a restricted n=3ʳ section as in Theorem C is globally cuspidal from its full witness at 3 alone.

The source criterion identifies the local arithmetic image as a generating subgroup of the finite-ramification source. A fixed matching cusp thus has identical globally determined cocycle; the S-unit Kummer group gives its parameter.

### Volume I-B, 02_fermat, 6.5 · thm-p3-power-abelian

At each three-power exponent, the pro-3 abelian Selmer sections themselves already form three disjoint packets, with no global nonabelian lift required. Every full local representative at 3 has the matching global parameter.

The two independent marked units identify the rational cusp and its Kummer parameter. Away from three the tame inertia exponent is its valuation at the physical prime; this comparison takes place in the images of the full local point or tangent maps.

### Volume I-B, 02_fermat, 6.13 · thm-p3-power-all-derived

For three-power exponent every finite-derived or finite lower-central quotient and the full pro-3 group have exactly three packets with completed pro-3 parameters.

Apply the abelian classification, then the higher graded induction to each torsion-free lower-central factor of these particular quotients. A compatible tower of representatives gives the full class.

### Volume I-B, 02_fermat, 12.5 · thm-ce-eleven-compact-selmer

For the proper exponent-eleven Jacobian compact integral localization is injective including at the isogeny prime 11; its 3-adic compact Selmer group is free of rank six.

On the arithmetic factors finite whole Sha identifies compact Selmer with completed rational points. The local logarithm is injective on each rank-one free direction; compare lattices and torsion integrally across the isogeny.
