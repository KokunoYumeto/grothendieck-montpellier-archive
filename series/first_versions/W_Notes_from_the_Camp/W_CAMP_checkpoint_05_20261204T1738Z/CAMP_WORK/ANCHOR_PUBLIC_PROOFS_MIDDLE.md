# Public proof reading: depth and henselian comparison

Read4December2026 by GPT-6 Astra after the complete manuscript reading. This is a preparatory proof audit, not a book section. The two full public TeX sources were read through the web reader. The initial direct download returned403. Subsequently the corresponding versioned TeX sources were recovered from the public GitHub workbench mirror, cached outside the deliverable, and hashed in records/FETCHED_SOURCES_MIDDLE.tsv; the mirror paths and read scopes are recorded there. They are **Hexagon identifiers**, not arXiv identifiers. Both source texts are CC0 and have blank author fields; their catalogue names Floris Alderliefste as contributor and declares AI authorship. Cite the work title/Hexagon identifier rather than inventing a human author attribution.

## Sources actually opened and read

- *Grothendieck's SGA2 questions on local cohomology and homotopical depth*, Hexagon2611.01476v2, PDF dated30November2026; version2,2December2026. https://hexagonmath.org/2611.01476v2 ; PDF https://hexagonmath.org/pdf/2611.01476v2 ; full TeX https://hexagonmath.org/api/v1/works/2611.01476v2/source?path=grothendieck_sga2_questions_local_cohomology_homotopical_depth.tex . All643source lines read. Web refs available to parent after reopening:turn557654815view2(record),turn216812132view2(PDF),turn555861419view0,turn720680784view0,turn921736691view1(source).
- *Grothendieck's henselian comparison question: closed points, proper components and a torsion counterexample*, Hexagon2612.00026v2, source dated3December2026(prepared1December, reviewed2December). https://hexagonmath.org/2612.00026v2 ; PDF https://hexagonmath.org/pdf/2612.00026v2 ; full TeX https://hexagonmath.org/api/v1/works/2612.00026v2/source?path=grothendiecks_henselian_comparison_question.tex . All1495source lines read, including the gap1031–1067 in an additional open. Web refs:turn557654815view3(record),turn216812132view3(PDF),turn720680784view1,turn265435716view0,turn220134703view0,turn921736691view0,turn541419918view0–1(source).

These are public posted proofs, **not refereed publications** and not formal proofs. Their claims to earlier checks are the papers' own provenance statements. The argument checks below are this reader's mathematical assessment; cited external results are distinguished from arguments actually present. They connect to cote66:004. They do **not** resolve the unrelated isolated Ext erratum in100:012 merely because both use the word depth.

## I. Finite conical depth: exact statements and proof

### TheoremA, pp.2,4–5

Let P be the finite two-dimensional simplicial complex on vertices1,…,6 with triangles

123,124,135,146,156,236,245,256,345,346.

Set L=ΣP, X=cL and Y={v}, the cone vertex. Then X is four-dimensional, the local cohomology sheaves with constant integral coefficients vanish below degree4, the local fundamental group of the complement is trivial, but the third local homotopy group is Z/2. Precisely, in the paper's shifted convention π_i^Y(X,v)=π_(i−1)(L), one has π_2^Y=0 and π_3^Y=Z/2, while H_Y^4(Z_X)_v=Z/2. Thus homotopical depth is not at least4.

**Proof checkpoints.** The1-skeleton is K6. Remove the spanning tree12,13,14,15,16. Its ten chord coordinates are(a,b,c,d,e,f,g,h,i,j)=(23,24,25,26,34,35,36,45,46,56). Triangle boundaries become

a,b,f,i,j,a−d+g,b−c+h,c−d+j,e−f+h,e−g+i.

Eliminate a,b,f,i,j; then g=d,h=c,c=d,e=−d,e=d. The remaining relation is2d=0 and the mod2assignment is nonzero. Hence H1(P)=Z/2. The10×10boundary map has finite cokernel and therefore is injective overQ; its integral kernel is zero, so H2(P)=0. No classification of surfaces is needed.

The suspension is simply connected by van Kampen and has only reduced homology H2(L)=Z/2. Hurewicz gives π2(L)=Z/2. Universal coefficients put its first integral cohomology in degree3, as Ext1(Z/2,Z)=Z/2; Hom(Z/2,Z)=0 hides the homology in degree2. Small cones Uε are contractible, Uε−v retracts toL, and local cohomology shifts reduced link cohomology byone. This proves every group in the statement. A nonsimply-connected homology sphere would **not** refute the original question because the simple-connectivity hypothesis matters.

**Attribution.** The paper explicitly credits Hamm–Lê(1990) with the earlier refutation; its finite construction is an exposition of the torsion mechanism, not a priority claim. P is the classical six-vertex triangulation ofRP², with Balagopalan credited for the facet list. No complex analytic realization of X is claimed.

### TheoremB, pp.2,5–6

For a **nonempty connected finite polyhedron** L and integer n≥3, put X=cL,Y={v}. Then hd_Y(X)≥n iff

1. π1(L)=0;
2. reduced H^j(L;Z)=0 for j<n−1;
3. H^(n−1)(L;Z) is torsion-free.

Equivalently: local simple connectivity, H_Y^i(Z_X)=0 for i<n, and torsion-freeness of H_Y^n atv. This is a finite-cone criterion, not a theorem about all nonconical pairs.

**Proof.** Cone/link comparison makes the left side equivalent to(n−2)-connectivity ofL. Universal coefficients give0→Ext1(H_(j−1),Z)→H^j→Hom(H_j,Z)→0. All homology groups are finitely generated. In degrees q≤n−3, two adjacent cohomology vanishings kill both the free and torsion parts ofH_q. H_(n−2) can remain finite torsion, and its Ext1is exactly the torsion subgroup ofH^(n−1), because the quotient Hom(H_(n−1),Z) is free. The final hypothesis kills it. Starting at simple connectivity, apply Hurewicz successively. Necessity follows from homology vanishing and the same exact sequence. For n=3, simple connectivity already gives everything. The finite-generation hypothesis is used at the conversion from Hom/Ext vanishing to vanishing of the group; it must remain explicit.

### Other statements in this paper

- **Lemma3.1,p.4:** the local shift formulas just used. The proof uses compactness ofL to obtain a uniform ε for any neighborhood of the cone vertex. Without that compactness the cofinal-neighborhood argument must be changed.
- **Theorem6.1,p.6(Eyral,2000,Thm2.4,p.828):** Hausdorff polyhedral pair(X,Y), countable base forX, n≥1; arbitrarily small local pairs(U,U−Y) that are(n−1)-connected imply the global pair(X,X−Y) is(n−1)-connected. This is quoted from Eyral, not reproved beyond an open-stars/excision outline. Application to second-countable Hausdorff finite-dimensional complex analytic spaces and closed analytic subspaces uses compatible triangulation. It does not repair the missing local homotopy in TheoremA.
- **Proposition7.1,pp.7–8:** for any fieldk, A=k[u,v,x,y], R=A/(ux−vy), I=(u,v), Hom_A(A/I,H_I²(R)) is not finite. The classes e_n=[x^n/(uv^(n+1))],n≥0, in R_uv/(R_u+R_v) are killed by(u,v,x,y) and linearly independent. Relations ux=vy show annihilation. EmbedR in k[a,b,c,d] byu=ac,v=ad,x=bd,y=bc; e_n becomes a^(−n−2)b^n c^−1d^−1. Every monomial ofR_u has d-exponent≥0, and every monomial ofR_v has c-exponent≥0. Distinct e_n survive and are independent. If the annihilator module were finite over noetherianA, its maximal-ideal socle would be finite-dimensional, contradiction. This is a polynomial form of **Hartshorne's** example, not a newly discovered failure of the old conjecture.
- **Proposition8.1,p.8:** a noetherian factorial local domain of dimension≥2 is parafactorial, citingSGA2XI3.10/3.13(i). Dimension cannot be omitted: overk[[t]], multiplication by t^−1 on the puncture does not extend, and multiplication byt is invertible only on the puncture.
- **Theorem8.2,p.8:** noetherian local complete intersections of dimension≥4 are parafactorial; if all B_p with dimB_p≤3 are factorial thenB is factorial. These are SGA2XI3.13(ii),3.14. Parafactoriality means equivalence of categories of line bundles **with all homomorphisms**, equivalently depth≥2 plus Picard group of the puncture zero in the specified local context.

The finite-cone and polynomial-socle arguments have been followed algebraically and no gap was found in the written argument. This is not a substitute for opening Eyral/SGA2/Hartshorne when their stronger results are used in a chapter.

## II. Henselian comparison: definitions and exact scope

For i:Z→X closed, (H0) means Γ(X,F)→Γ(Z,i^−1F) is bijective for **every étale sheaf of sets**. Inverse image is on small étale topoi, not tensor-product pullback of modules. Torsion sheaves need not have a common annihilating integer. A henselian ring pair(A,I) includes I⊂Jac(A).

### TheoremA and closed-point criterion, pp.2,5–7

Let(A,I) be a henselian ring pair withA noetherian. LetX be **separated and finite type overA**, and Z=X×_A A/I. If every closed point ofX lies inZ, then H^q(X,F)→H^q(Z,i^−1F) is an isomorphism for every torsion abelian étale sheafF and q≥0. Under these fixed base/geometric hypotheses, the closed-point condition, (H0), and all-degree all-torsion comparison are equivalent. X need not be flat or proper;A need not be local, excellent, catenary or bounded-dimensional.

**Geometric core, local curve lemma.** In a noetherian local domain(B,m) and0≠h∈m, choose a parameter sequence forB/(h) of length at most dimB−1. A minimal primep over those parameters has height≤dimB−1, avoidsh, and B/p is one-dimensional with radical of(h) equal to its maximal ideal. The height theorem and principal ideal theorem suffice; no dimension formula or finite normalization is used.

For an integral horizontal componentY ofX, Nagata compactification gives a proper integral closureYbar. If the boundary is nonempty, its proper image contains a maximal idealn ofA, hence n⊃I. Choose a boundary closed pointz above it. InO_(Ybar,z), choose nonzero boundary equationg and nonzero imagef of an element ofI; apply the curve lemma toh=fg. The corresponding closureC is integral proper, has generic point inY−Z, and hasz isolated in its closed fiberC_I. Proper henselian connectedness saysC_I is connected, hence consists just ofz. ThenC∩Y is a nonempty closed subset ofY avoidingZ, and has a closed point, contradiction. Thus every horizontal component is proper.

LetW be the reduced closure ofX−Z. Its finitely many horizontal components are proper, henceW is proper. WithT=W×_XZ, the closed-cover sequence

0→F→a_*F_W⊕i_*F_Z→c_*F_T→0

is exact on geometric stalks. Closed pushforwards are exact and preserve injectives. Proper henselian comparison identifies all cohomology onW andT, so the long exact sequence reduces to the asserted comparison betweenX andZ. The same fiber-product sequence for sets gives(H0). Conversely a closed point outsideZ is detected by its complement as a subterminal sheaf, or by the pushed-forward constantZ/2sheaf.

**Additional corollaries.** Over a positive-dimensional noetherian henselian local base, flatness makes the horizontal part dense; under the closed-point condition X is itself proper. Positive dimension matters: A1over an artinian local base gives(H0) but is not proper. Without flatness, the affine line over the residue field gives another nonproper example. The main torsion theorem remains valid without flatness.

### TheoremB, pp.2,8–12: normal integral qcqs double

There exists a **normal integral qcqs**, nonseparated, nonnoetherian schemeX with a principal effective Cartier divisorZ satisfying(H0), such that for every n>1,

H1(X,Z/n)=0, while Z/n is a direct summand ofH1(Z,Z/n).

This does not settle every intermediate class obtained by imposing only separatedness or only noetherianity, and does not contradict Gabber's affine theorem.

**Input from Nagata.** LetK be an algebraic closure ofQ(t), w an extension of the t-adic valuation with value groupQ, andx transcendental. The paper uses Nagata's corrected intersectionN of Gauss valuations with weights λ∈[√2,2√2] and shifted valuations centered atx+e. Nagata1952plus1955correction is the external input thatN is completely integrally closed and has exactly one nonzero prime. Choose d=t^(1/4), a=t²/x and b=d^−7x. Thenab=d; at the two endpoint valuations,a andb have opposite signs, so neither fraction nor inverse lies inN. SinceN[1/d]=Frac(N), its henselizationR is a normal henselian local Goldman domain, withR[1/d]=Frac(R), and faithful flatness preserves the exclusions.

**Two branches.** Take the projective conic AB′=dC² and the reduced closureY of[a:b:1]. Normal-base connectedness givesΓ(Y,O)=R and connected special fiber. Becausea,b are not regular global functions, the special fiber must contain both infinity points, hence both projective lines. Normalize inK; this may be infinite. Express the normalization as an inverse limit of finite integral birational approximations. Each has connected special fiber, so the limitT is connected by descent of idempotents. The inverse images of the two punctured lines are nonempty disjoint quasi-compact opens; their complement lies over three points and is profinite. Connectedness forces their closures to meet over the node. At such a point a normal local overringB has primesp,q below its maximal ideal with b∈p,a∉p and a∈q,b∉q. Put h=a+b. InB_h/dB_h,

e=a/(a+b), e²−e=−ab/(a+b)²=0,

and e has values1and0on the two branch primes. ThusD(h)∩V(d) is disconnected. Strict henselizationA=B^sh preserves normality, integrality, A[1/d]=Frac(A), and nonemptiness of both pieces by faithful flatness.

**The double and the actual cohomology.** Glue two copiesS_i=SpecA alongU=D(h), and setZ=V_X(d). Its closed overlapT0=U∩V(d) is disconnected, whereasU is integral. Sections on a strictly local chart or its closed quotient are the closed geometric stalk. A section onZ lifts uniquely chartwise. The equality locus of the two lifts onU is open and containsT0; its only possible omitted point is the generic point becauseA[1/d] is a field, but any nonempty open of integralU contains that point. Hence the lifts agree everywhere and(H0) holds.

Higher cohomology on the four strictly local charts vanishes. Mayer–Vietoris gives H1(X,Λ)=coker(Λ²→Λ)=0 and H1(Z,Λ)=Γ(T0,Λ)/Λ for every abelian groupΛ. A clopen partitionT0=T1⊔T2 yields a split copy ofΛ: use the functionλonT1and0onT2, with retraction the difference of evaluations at one point of each piece. Nonseparatedness follows because the two mapsS→X agree on a dense proper open but disagree at the closed point. Nonnoetherianity follows from the existence of nonzero nonmaximal branch primes together with A[1/d] being a field: ifA were noetherian, prime avoidance and the principal ideal theorem would produce a height-one prime avoidingd, contradiction.

## III. Further propositions in the henselian paper that must not be dropped if the paper is used

- **Affine comparison:** (SpecA,SpecA/I) satisfies(H0) iff(A,I) is henselian; Gabber gives all-degree torsion comparison(Stacks09ZH,09ZI,09XI). TestingH0on allF2-vector-space sheaves suffices via pushforwards of the constant two-element sheaf along every finite morphism.
- **qcqs finite-clopen criterion:** (H0) iff Clop(Y)→Clop(Y_Z) is bijective for every finiteY→X(Hall–Rydh,Prop5.4/Def5.5). The global-section pair is henselian(Pippi,Lemma8).
- **Proper comparison:** properY over any henselian ring pair gives(H0) and all torsion comparison(Haine–Holzschuh–Wolf,Cor2.34). Pippi's proper-pair theorem assumes a noetherian base and properX with(H0), without needing the original base pair itself henselian.
- **Proper or affine closed fiber:** separated finite type over a henselian pair with proper closed fiber plus(H0) forces properness; quasi-separatedX with affineZ plus(H0) forces affineness, using an affine étale neighborhood and extension of its section.
- **Jacobian-radical overlap variant:** a double of a strictly localA along connectedSpecA_h works whenIA_h⊂Jac(A_h) andSpec(A_h/IA_h) is disconnected; no domain assumption is needed. The proof uses clopen finite covers and symmetric differences.
- **Conditional dimension-two input:** a normal local two-dimensional Goldman domain with two distinct height-one primes supplies a disconnected punctured fiber. The actual constructed ring is not asserted to have dimension exactlytwo.
- **Supported obstruction:** without qcqs,(H0) implies full faithfulness on finite étale covers, injectivity onH1for every group sheaf, andH0(X,j_!G)=H1(X,j_!G)=0. All torsion comparison is equivalent toHq(X,j_!G)=0 for every torsionG onX−Z andq≥2. Cohomological dimension≤1 therefore suffices.
- **First obstruction tested by cyclic torsors:** for qcqsX under(H0), vanishingH2(X,j_!G) for all torsionG is equivalent to surjectivity onH1for all torsionF, equivalently lifting every constant cyclic prime-power torsor onY_Z for every finiteY→X. Finite presentation ofY→X suffices. The proof builds an acyclic torsion over-sheaf from I[r!] inside an injective sheaf and uses filtered-colimit cohomology, then the citedSGA4low-degree criterion.
- **Henselized cover:** finitely many affine opens coveringZ also coverX under(H0); their affine henselizations form an fpqc andv-cover, and torsion étale cohomology obeys its Čech descent. This does **not** imply all intersections stay henselian.
- **Explicit failed intersection:** characteristic-zeroA=k[[x,t]], B=(A[1/x])^h_(t), C=B⊗_AB. A Hensel rootu²−u=t/x gives e=(u⊗1−1⊗u)/(2u⊗1−1), with e²=e, e≠0,1, but e=0modt. ThusH0fails onSpecC and henselizingC loses an entire clopen component; that map is neither av-cover nor an arc-cover. The discriminant(x+4t)/x has odd valuation at(x+4t), ensuring the second embedding used to detecte. Earlier tensor-product failure is credited to Moret-Bailly(Stacks0FWU).
- **Testing one sheaf is insufficient:** X=SpecC[s,s^−1],Z={s=1},μ_n has the same sections butH1(X,μ_n)=Z/n andH1(Z,μ_n)=0, detected by r^n=s.
- **Constant integer coefficients are insufficient:** completeC[x,y] along f=y²−x²(x+1). The completion is regular connected integral and satisfies(H0), butH1(X,Z)=0 andH1(V(f),Z)=Z. Normalize the node by z↦(z²−1,z(z²−1)); the two preimages±1give the exact sequence whose branch-difference map is zero on global constants. All torsion comparison still holds here by Gabber. CreditČesnavičius as reported byAlper–Hall–Halpern-Leistner–RydhExample3.1.
- **Additive structure coefficients:** for R=C[[t]],B=(R[x])^h_(t), the affineXhasH1(X,O_X)=0 butH1(A1_C,i^−1O_X)≠0. The coefficient is notO_Z. A two-open Čech quotient uses c=1+2w,w²+w=t/[x(x−1)],w≡0modt. Its nonvanishing is an external theorem ofGongyo–Kato–Uchiba; the translation to the small étale site is proved in the paper. Earlier structure-sheaf nonvanishing is credited todeJong andDevadas.
- **Punctured completion:** for a henselian(A,I) withI finitely generated, U=SpecA−V(I) andUhat=SpecAhat−V(IAhat), torsion cohomology agrees, with no noetherian/common-exponent assumption(Bhatt–MathewThm6.11,Fujiwara–Gabber).
- **Nonabelian forms:** proper henselian and suitable punctured-completion comparison hold for truncated filtered colimits of constructible π-finite sheaves of spaces(Haine–Holzschuh–WolfCor2.34,2.36), giving profinite étale homotopy equivalences. The paper does not assert a nonabelian extension of its nonproper finite-type TheoremA.

## Outstanding external validation

The full two public arguments have been read. The decisive external inputs still requiring separate primary-source openings before their proofs are explained are: Nagata's corrected ring theorem; proper henselian comparison/connectedness; Eyral's theorem andSGA2scope; the additive nonvanishing result; precise low-degreeSGA4criteria. These should be recorded as credited inputs, never as new work of this monograph. No mismatch between the stated finite-type/henselian hypotheses and the written reduction was found in this reading. Generalization beyond the stated categories is unwarranted.


## Primary-source completion for the written section

The m32 draft now explains both main theorems of each recovered source. Nagata1952 Theorem1 was read with all four pages of the1955 correction. The first correction page was also visually inspected: case2 prints w_e(d prime)>w_sigma(d prime) when r<s; the correct sign is <, since the two values are (r−s)sigma prime and (r−s)sigma. This is a local sign slip, and the induction requires the corrected sign. Eyral conventions/sections1–2 and complete direct proof section4 were read; SGA2 XI section3 proofs were read with formal Lefschetz left as a named classical input. HHW definitions and gerbe/Postnikov argument plus comparison corollaries were read, as were Bhatt–Mathew formal gluing and Theorem6.11. GKU2609.30851v2 sections1–6, including the current main theorem proof, were read; the affinoid theorem is not imported. Pippi Lemmas7–8 and proper comparison deduction were read. AHHR section3 proof and nodal example were read; its separate Artin-algebraization input remains explicit. Exact URL/hash/read-scope records accompany these sources. No human or formal verification claim is made.
