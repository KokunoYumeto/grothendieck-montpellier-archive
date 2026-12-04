# Findings reserved for separate research

This file records arguments noticed during the commissioned exposition. They are not new claims made by the monograph. Priority and independent-check status are stated separately from validity. The archival corrections already present in prior research notes will be listed as such rather than counted as discoveries of this run.

## NF-UP-1 — A supersingular lift need not be a zero of a weight p−1 Hasse lift

Source: Bringmann, Guerzhoy, Kane, Mertens and Rolen, arXiv2606.14020v1, Lemma2.1, pp7–8. All19pages of the proposed proof were read; original images of pp7,8,13 were checked. The downloaded PDF has SHA25676da04d32794c8f5dbc9b556d5c171ae6953349fedb37e26a1558dfdf4ec527a.

The lemma asserts that an elliptic curve over Q with good supersingular reduction at p≥5 admits a holomorphic level-one modular form g of weight p−1, congruent to1 modulo p, which vanishes at its complex moduli point. The statement even allows algebraic Fourier coefficients; this does not repair the following example.

Take p=5 and E:y²=x³+5x+1. Its discriminant is −16(4·5³+27)=−8432=−16·527, a5-adic unit, and j(E)=864000/527 is nonzero. Its reduction y²=x³+1 has affine point counts2,0,2,0,1 for x=0,1,2,3,4, respectively, and one point at infinity. Thus #E(F5)=6, a5=0, and the good reduction is supersingular. But M4(SL2Z,Qbar)=Qbar·E4; a form congruent to1 modulo5 is nonzero, and its only interior zero has j=0. It cannot vanish at the point of E.

In the proposed proof, p=5 gives m=0,delta=1,epsilon=0. The forced supersingular factor j=0 is counted once in j^delta and again as the prescribed root. The resulting expression E4(j−j(E)) has a pole at the cusp and therefore is not the asserted holomorphic weight4 form.

Status: exact counterexample to the auxiliary lemma found by /root and independently checked against the source by /root/read_documents on4December2026. Full nonauthor record: audit/BRINGMANN_2026_INDEPENDENT.md. No priority claim is made. This does not refute Theorem1.1; a replacement overconvergent-embedding argument may exist, and the book reports that theorem as the source's preprint claim.

## NF-UP-2 — The classicality citation requires a cusp condition and a strict bound

The same preprint's Proposition2.4, p13, says that every form in its full overconvergent space of slope at most k−1 is a classical cusp form. Coleman's classicality theorem uses slope strictly less than k−1 and gives classical modularity, with cuspidality imposed separately. For k=4 and p≥5, the p-stabilized Eisenstein series E4−p³V_pE4 has U_p eigenvalue1 and nonzero constant coefficient1−p³. It is not a cusp form. This refutes the unqualified cusp conclusion independently of endpoint issues.

The preprint's main proof uses a strict cutoff below(k−2)/2, which is already below k−1; thus its endpoint error is not itself a refutation of that proof. /root/read_documents checked Coleman's original1995 statement and proof portions at pp333,346,352–353 and recorded exact source and hash. The source also switches a scaled projection r^D F to F without restoring the scalar and displays a stronger final exponent than its preceding remainder estimate; these are reading flags requiring correction, not independently established counterexamples to its final theorem.

## NF-FF-1 — Existence of the proposed least-residue Grothendieck constant

Source: K. Mahesh Krishna, *Finite Field Grothendieck Inequality, Finite Field Johnson–Lindenstrauss Flattening and Finite Field Bourgain–Tzafriri Restricted Invertibility Problems*, Hexagon2611.00124v1, the first finite-field problem. Directly read in the supplied complete LaTeX source on4December2026.

Let |a|_p be the unique representative of a in F_p in {0,...,p-1}; let ell(v)=(sum_i |v_i|_p²)^(1/2). Under exactly this convention, every expression B=sum_jk a_jk<u_j,v_k> in F_p satisfies

|B|_p <= (p-1) max_j ell(u_j) max_k ell(v_k).

Indeed, if either maximum is0, all vectors in that family vanish, so B=0. Otherwise each maximum is at least1, while |B|_p<=p-1. Thus the proposed existence question has an affirmative answer with K_p=p-1, and its scalar matrix hypothesis is unnecessary for that assertion. This argument does not assert optimality. Its significance is that the finite scalar range already supplies the requested upper bound; it does not recover the content of the usual real or complex Grothendieck inequality.

Status: elementary argument found in this run; independent check and prior-art search pending. Do not describe as an established new theorem of the edition in POST.tex.

## NF-FF-2 — Diameter obstruction to the proposed flattening

In the same least-residue geometry, take X={0,(1,...,1)} in F_p^N. Its two points have distance sqrt(N). Every image vector in F_p^m has length at most(p-1)sqrt(m), regardless of whether the map is linear. Therefore any map preserving this pair to within multiplicative distortion1±epsilon, with0<epsilon<1, must satisfy

m >= (1-epsilon)² N/(p-1)².

Consequently a dimension bound depending only on epsilon and M=|X| cannot hold uniformly in N in the source's formulation. To negate its statement with an arbitrary proposed threshold C_p phi(epsilon,2), choose a fixed integer m above that threshold and then N>m(p-1)²/(1-epsilon)². This respects the source's universal target-dimension quantifier. The obstruction uses the bounded coordinate alphabet, not any delicate failure of a projection argument.

Status: elementary argument found in this run; independent check and prior-art search pending. A useful replacement question would need rescaling or a genuinely different metric/target model; no replacement theorem is asserted here.

## NF-FF-3 — Repeated-column obstruction to restricted invertibility

For d>=1 let T:F_p^d -> F_p^d send a=(a_i) to(sum a_i)e_1. Each column has least-residue length1. Its induced operator norm squared is min(d,p-1).

For the proof, write b_i=|a_i|_p and r=|sum a_i|_p. Then0<=r<=p-1 and r<=sum b_i. Since b_i²>=b_i,

r² <= (p-1)r <= (p-1)sum b_i².

Also r² <= (sum b_i)² <= d sum b_i². These inequalities give the upper bound. If k=min(d,p-1), choosing exactly k coordinates equal to1 gives r=k and sum b_i²=k, attaining ratio k. This calculation includes p=2.

If a selected set sigma contains two columns, the corresponding coefficient vector with entries1 and-1 lies in the kernel. Its squared coefficient length is1+(p-1)²>0 (for p=2 the two entries are both1). Thus no positive lower restricted-invertibility inequality is possible on any sigma with at least two elements. For any proposed c_p>0 and A_p>0, take d large enough that c_p d/(p-1)>1. The source's required cardinality then exceeds1, contradicting the preceding observation. Its common-column-length variant includes the example with common length1.

Status: elementary argument found in this run; independent check and prior-art search pending. The example concerns the source's exact operator norm and coordinate convention, not a theorem formulated with a different finite-field geometry.

## Editorial corrections requiring care

### NF-POL-1 — Individual adjoint positivity does not establish compatibility

Milne, Tannakian categories (November7,2026), VI Proposition4.5(b,c), printed p252, and Deligne–Milne, Tannakian categories (corrected February11,2022), Proposition4.6, pp40–42, assert an implication from two Weil forms of the same parity to compatibility. Both full definitions and proofs were read.

On V=C let h(z,w)=z conjugate(w) and h_minus=−h. Each has parity1 and adjoint u*=conjugate(u), so Tr(uu*)=|u|²>0. The relative endomorphism is alpha=−1, which is not a square in R[alpha]=R. On V⊕V with the form h⊕h_minus, the adjoint of E12 is −E21 and Tr(E12(−E21))=−1. Thus the forms are not compatible, despite both separate Weil tests.

In the converse proof of part(b), the adjoint-positivity expression contains both alpha and alpha^−1, which cancel for endomorphisms commuting with alpha; it cannot imply positivity of Tr(u²alpha). Part(c) uses the same-form adjoint in place of the mixed adjoint. The corrected characterization of compatibility for equal parity requires alpha to be totally positive. This is the intended positive-cone statement, not an implication from the individual Weil conditions.

Status: independently checked by /root/read_documents against the original PDF pages on4December2026, including both printed proof arguments. No priority claim is made. The monograph keeps compatibility in its hypotheses and presents the elementary sign example as explanatory linear algebra.

### NF-POL-2 — Ordinary neutrality does not require a central square root of the Tate parity

Milne, Tannakian categories (November7,2026), VI Remark12.6, printed p269, states that a polarizable Tate triple is neutral if and only if its parity epsilon=w(−1) is a square in Z0(R). The same necessity appears in the supplied public offprint119/068, Theorem2.4(c), with connected-or-abelian band. The full relevant definitions and classification proofs were read, and the original Milne PDF page was independently inspected.

Take C=Rep_R(GL2), w(s)=sI, and T=det^−1. Its character t=det^−1 satisfies t(w(s))=s^−2; hence G0=SL2 and epsilon=−I. The ordinary real forgetful fibre functor, together with a volume basis of its Tate line, is a neutral fibre functor in the exact source sense. The algebraic group GL2 is connected. But Z0(R)={I,−I} and both its elements square to I, so epsilon has no central real square root.

To check the missing hypothesis of polarizability on every object, put J=[[0,−1],[1,0]]. The semilinear involution tau(g)=J conjugate(g) J^−1 on SL2(C) has compact fixed group SU2. On any homogeneous complex representation V of weight n, average a positive Hermitian form h over SU2 and let J_V denote the action of J. Define psi(v,w)=h(v,J_V^−1 w), valued in det^n=T^−n. Then psi(v,J_V w)=h(v,w), and J_V²=(−1)^n gives parity(−1)^n. The compact-form invariance implies SL2_R equivariance. Positive real scalars give the required det^n character; Zariski density of the positive-determinant component extends this algebraic identity to GL2, including negative determinants. For the standard module this is simply psi(v,w)=v1 conjugate(w2)−v2 conjugate(w1), whose J-transform is the positive standard Hermitian form.

The chosen class consists of all J-positive invariant forms. Its endomorphism adjoints agree with those for h, so the trace test is positive; compatible classes correspond exactly to positive relative operators. Equal-weight sums, tensor products and conjugation preserve J-positivity, and the distinguished Tate pairing is positive because J acts trivially on det^−1. These verify all graded-polarization axioms, rather than only testing the standard module.

The compact descent data (tau,epsilon) can be neutralized by the noncentral change m=J: tau(J)(−I)J=I and tau composed with Int(J) is ordinary conjugation. Thus a central square root is a sufficient special way to neutralize the compact presentation, but ordinary neutrality permits noncentral changes. This does not refute the separate criterion for the existence of a symmetric polarization, or the compact-inner-form classification.

Status: independently checked on4December2026 by /root/read_documents, including every homogeneous representation, the target Tate twists, the connected-band hypothesis and the precise fibre-functor definition. Full argument and inspected-page provenance: audit/POLARIZATION_SOURCE_INDEPENDENT.md. No priority claim is made; the book uses the GL2 example to distinguish neutrality, symmetric positivity and a compact-compatible fibre functor without announcing a new theorem.

Cote119/072: a rigid tensor category cannot be replaced by an arbitrary internally closed category without checking that the fibre functor preserves internal Hom. Finite-dimensional nonnegative graded vector spaces give a monoid reconstruction rather than a group; an internal-Hom construction exists but forgetful preservation fails. This is a hypothesis distinction, not a claimed discovery about Tannakian duality.

Cote119/179: connectedness of an intersection of images of two paths does not follow from the parameter-grid construction. The usual homotopy proof is repaired by matching primitives along the shared parameter edge. Cote119/192: subtracting residues alone need not remove higher poles, as z^-2 shows; contour excision or subtraction of complete principal parts repairs the proof. These are local proof audits of the supplied transcription, pending the manuscript scans where applicable.

## NF-REYNOLDS-1 — The odd three-column monomial is anti-invariant

Maithani, *Splitting the difference: Computations of the Reynolds operator in classical invariant theory*, Bulletin of the London Mathematical Society 58(1), e70175 (2026; first online 11 September 2025), Conjecture 7.4, arXiv:2412.18841v2 p.11, asks whether the SL2 Reynolds projection of (a1 a2 a3 b1 b2 b3)^(2n+1) is zero for every n≥0. The whole 19-page arXiv version, including the defining action (R1), was read by /root/read_documents.

Let g=[[0,1],[-1,0]] in SL2. Under (R1), g sends each ai to bi and each bi to −ai. Hence P=a1 a2 a3 b1 b2 b3 satisfies g(P)=−P, and g(P^(2n+1))=−P^(2n+1). For a G-equivariant projection R to the invariants, R(gf)=R(f); linearity therefore gives R(f)=−R(f). Since the source assumes characteristic zero, 2 is invertible and R(f)=0. The same calculation works in any characteristic other than two whenever such an equivariant projection exists. It does not assert existence of a Reynolds projection in positive characteristic.

Status: elementary argument found by /root/read_documents on 4 December 2026; independently checked by /root after reading the primary PDF pp3–4 and9–13, including the exact conjecture. Root reports checked PDF SHA-256 9827370961ae03d94103fab7571273a46079076b481e4d00f839e575e4e960b2; our arXiv-v2 cache is separately hashed in DOCUMENTS_FETCHED.tsv. The targeted current search found the original conjecture and no claimed resolution; that negative search does not establish priority. This observation is reserved here for separate treatment, and is not announced as an original theorem of the monograph.
