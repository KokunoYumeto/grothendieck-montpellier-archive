# Incidental findings reserved for separate papers

These notes preserve bounded diagnoses met while writing the exposition.
They are not claims to new results of the monograph. Source version, exact
argument, scope of the diagnosis and independent check are stated below.
Other unit-level findings remain in their authored work notes and will be
consolidated in this file during the whole-book review.

# Lefschetz source diagnoses under D015

Reader: `/root`, GPT-6 Astra Pro. Actual reading: 5 December 2026 UTC.
These are bounded source diagnoses, not new theorems of the monograph.
Independent review by `/root/jacobian_finish` accepted the bounded
calculation and the separate classical descent route. The exact
pre-review inputs are preserved in the unit audit directory, and the
reader's full report is `INDEPENDENT_HILBERT_SQUARE_CHECK_B.md`.
No general published conclusion is refuted by the first example below.

## NF-BL-01: a wild tangent representation need not split after blowing up

**Source.** Biswas and Hogadi, *On the fundamental group of a variety with
quotient singularities*, arXiv:1311.6086v1, Proposition 3.1, Case (1),
actual pages 9–10. The actual file is
`additional_sources/lefschetz_algebras/BiswasHogadi2015.pdf`; published
2015 metadata must not be confused with the 2013 version actually read.
The whole 874-line extraction was read. The operative passage was then
read again in lines 395–491. Its displayed equivariant splitting implies
that one blow-up at the chosen invariant line strictly increases the
dimension of a maximal trivial direct summand of the tangent module.

Here is an explicit obstruction to that intermediate assertion. Over an
algebraically closed field of characteristic two, set

    sigma(x,y,z) = (x+y, y, z+x²+xy).

This is a faithful action of the cyclic group of order two on affine
three-space. Indeed q=x²+xy satisfies q(x+y,y)=q(x,y), so applying sigma
twice fixes all three coordinates. The origin is fixed. Its tangent
representation is J2 ⊕ 1: the x,y-plane is a nontrivial Jordan block and
the z-line is the maximal trivial direct summand. The line ell=k e_x in
that Jordan block is fixed, exactly as required by the source's choice.

Blow up the origin and take the chart x=u, y=uv, z=uw at the point of
the exceptional divisor determined by ell. The lifted action is

    u -> u(1+v),
    v -> v/(1+v),
    w -> w/(1+v)+u.

These formulas are regular near (0,0,0). Their linear parts are
(u,v,w) -> (u,v,w+u). The new tangent representation is again J2 ⊕ 1,
with a one-dimensional maximal trivial direct summand. The displayed
split representation in the source would instead be 1 ⊕ 1 ⊕ 1. In
particular, even existence of the asserted equivariant splitting fails;
this is more than failure of canonicity. The second-order term of the
original action survives in the tangent action on the blow-up.

This calculation refutes this intermediate splitting and induction step.
It does **not** refute the existence statement of Proposition 3.1, the
general fundamental-group theorem, or the Hilbert-scheme corollary.
The general wild theorem is not independently certified by this proof.
The book needs only the Hilbert square of a smooth surface. A separate
classical finite-cover descent argument for its Hilbert–Chow map is
written in `book/b_lefschetz_algebras/audit_root/HILBERT_SQUARE_REPAIR.md`
for independent review. No claim to priority is made for that argument.

**Version search.** On 5 December 2026 UTC, searches for the authors,
the title, Proposition 3.1, a correction, and tangent blow-ups returned
the arXiv v1, the publisher's article metadata and the institutional
repository record. No corrigendum was located by these searches. This
is a report of the search, not an assertion that no correction exists.

## NF-BL-02: the weight exponent in the approximate-moment bound

**Source.** Katz, *Larsen's alternative, moments, and the monodromy of
Lefschetz pencils* (2004), First Variant Lemma 2.1.5, printed pages
540–541. Root read the exact definitions and full operative argument
and actually viewed printed page 541, physical PDF22. The printed
error bound is C Q^(w−1/2), where Q is the extension-field size and
the sheaf is pure of weight w. This is not just an extraction error.

Let S=A1 over a finite field, and take the rank-one constant sheaf
F=Q_l(−1), pure of weight w=2 with Frobenius trace Q. Put phi(E,x)=Q.
The printed bound holds with C=1, since Q≤Q^(3/2). But for n=1 the
approximate normalized second moment is

    Q^(−dim(S)−w) · #S(E) · |Q+Q|²
      = Q^(−3) · Q · 4Q² = 4.

The geometric monodromy is trivial on a one-dimensional space, hence
M2=1. Thus the literal bound does not imply the stated approximation
lemma. The sufficient weight bound is C Q^((w−1)/2), which becomes
O(Q^(−1/2)) after normalization by Q^(w/2). The elementary expansion
of the fixed moment then tends to zero as asserted.

This is a bounded exponent correction. It does not alter Katz's
orthogonal recognition theorem, and the supplied AXES and book moment
arguments already use the correct normalized error. Independent reader
`/root/jacobian_finish` reread the operative extraction and checked this
example; the acceptance is appended to the same bounded audit report.

# Incidence and semistable graph diagnoses reserved for separate work

Author: `/root/jacobian_finish`. Relocated on 5 December 2026 at root's independent whole-chapter review. These are bounded, version-specific diagnoses arising during the writing and checking process. They are **not book results** and are excluded from the current book `RESULTS_CITED.tsv`. Independent root source review completed on 5 December 2026, as recorded in work/book/b_incidence_heights/audit_root/SUPPLIED_AND_GRAPH_SOURCE_READING_20261205.md. The chapter acceptance gate remains separate. No novelty relative to all literature is claimed.

The original writer body, its complete arguments and original result row are preserved byte-for-byte under `review_history/before_root_scope_repairs_20261205/`. Its body SHA256 is `3a8ff64f25436c809c2e93e4b1f5e72c83d8fc7a3704cc64bc8ce06218b7b146`; its frozen manifest SHA256 is `e173e5868b069e42badd6c7ea81798b45a7f1e015b5ea7fcc971690151067d09`. The preservation receipt binds all 283 original writer-owned files. The existing source-reading history is preserved, not reattributed. The precise operative text scopes were reopened for this relocation: 00332 current extraction 771–807; 00336 current extraction 2618–2702 and 2938–3004.

## NF-IH-01: The full congruence image over a field containing the fourth roots of unity

**Source and exact scope.** Shnidman and Sweeting (2026a), arXiv:2612.00332v1, proof of Theorem B, printed/PDF page 15. The proof passes from the scalar condition to a full-image assertion for a density-one set of parameters over the stated arbitrary number field. Write

\[
\Gamma(2)=\ker\bigl(\mathrm{GL}_2(\mathbb Z_2)\longrightarrow
                    \mathrm{GL}_2(\mathbb F_2)\bigr)
         =I+2M_2(\mathbb Z_2).
\]

For an elliptic curve over a number field \(K\), the Weil pairing identifies the determinant of the 2-adic representation with the 2-adic cyclotomic character. If \(i\in K\), the mod-4 cyclotomic character is trivial. Every matrix in the elliptic Galois image therefore has determinant congruent to 1 modulo 4. But

\[
\operatorname{diag}(1,3)\in\Gamma(2),\qquad
\det\operatorname{diag}(1,3)\equiv3\pmod4.
\]

Consequently the full image cannot equal \(\Gamma(2)\) over such a field, for any member of any elliptic family. The literal arbitrary-number-field full-image assertion in that proof thus needs a qualification. This does **not** rule out the scalar \(-I\), whose determinant is 1, and does not refute the stated nonvanishing conclusion for the paper's twisted family. A proof using the weaker scalar premise has to establish that premise by an argument appropriate to the ground field; this note makes no claim to have completed such an argument.

## NF-IH-02: The exact untwisted Legendre model in 00336 §13 excludes the scalar modulo four

**Source and exact scope.** Shnidman and Sweeting (2026b), arXiv:2612.00336v1, §13, printed/PDF pages 45–47. The section fixes

\[
 E_t:\quad y^2=x(x-1)(x-1+t),\qquad t\ne0,1,
\]

over the stated characteristic-zero field. Its Theorem 13.1 assumes that \(-I\) belongs to the 2-adic image of this \(E_t\); Theorem 13.2 assumes the full image \(\Gamma(2)\). The section also discusses the separate quadratic twist by \(4-t\) in identifying a genus-three Jacobian. The following calculation concerns the **displayed untwisted model** only.

Choose \(s\) with \(s^2=t\) and put

\[
 P=(1+s,s(1+s)).
\]

Substitution gives

\[
 x(x-1)(x-1+t)=(1+s)s(s+s^2)=s^2(1+s)^2=y^2.
\]

The cubic is \(x^3+(t-2)x^2+(1-t)x\). Its tangent slope at \(P\) is \(1+s\): its derivative there is \(2s(1+s)^2\), while \(2y=2s(1+s)\). The usual addition formula then gives

\[
 x(2P)=(1+s)^2-(s^2-2)-2(1+s)=1,
\]

and

\[
 y(2P)=-s(1+s)+(1+s)((1+s)-1)=0.
\]

Thus \(2P=(1,0)\) and \(P\) has exact order four. The assumptions \(t\ne0,1\) ensure \(s\ne0,\pm1\), so its \(y\)-coordinate is nonzero.

If a Galois element acted as \(-I\) on \(E_t[4]\), it would carry \(P\) to \(-P\). Those two points have the same \(x\)-coordinate, so the element would fix \(1+s\), hence \(s\). It would then also fix \(s(1+s)\), and therefore fix \(P\), a contradiction. Hence \(-I\) is absent already from the mod-4 image of this exact untwisted curve. In particular the scalar premise in Theorem 13.1 and the stronger full-image premise in Theorem 13.2 are empty for that model.

This is a diagnosis of the displayed arithmetic premises. It does not invalidate the integral semistable comparison, establish finiteness of a geometric Griffiths group, or analyze the image of a nontrivial quadratic twist. On a twist the coordinate argument changes and must be checked separately. No replacement arithmetic theorem is asserted here.

## NF-IH-03: The graph projection and the full component term in Theorem 10.4

**Source and exact scope.** Shnidman and Sweeting (2026b), arXiv:2612.00336v1, Lemma 10.3 and Theorem 10.4, printed/PDF pages 38–41. Part (2) decomposes the target into a graph tensor cokernel, component \(H^1\)-tensor summands, and the nonprimitive terms. Part (3) uses the full element of Lemma 10.3. Part (4) displays a graph-only expression modulo the graph monodromy image. That expression is valid after projection to the graph summand; read as an equality for the full element in the target of part (2), it omits a component contribution.

The full expression has, in each of the three cyclic positions, the term

\[
 \sum_v [\Delta_{C_v}]_{1,1}\otimes p_v,
\]

where \(p_v\) is the class of the vertex relative to the degree-one marking in the graph Jacobian. If \(C_v\) has positive genus, the primitive diagonal \([\Delta_{C_v}]_{1,1}\) has a coefficient one in an integral symplectic basis. Its tensor with \(p_v\) consequently has the exact order of \(p_v\).

For a concrete test, let the dual graph have two vertices \(s,t\) joined by two unit edges, let the marking specialize to \(s\), and assume \(g(C_t)>0\). Work at \(\ell=2\) with residue characteristic different from two. The graph homology and cohomology each have rank one, its monodromy is multiplication by two, and its Jacobian is \(\mathbb Z/2\). The vertex class \(p_t\) is its nonzero element. Thus

\[
 [\Delta_{C_t}]_{1,1}\otimes p_t
\]

is a nonzero order-two element in a component summand of the direct decomposition. It cannot be removed by a boundary in the graph summand. Meanwhile the exterior graph space vanishes, since \(\bigwedge^2 H_1(\Gamma)=0\). This example separates the graph projection from the full Abel–Jacobi element.

The required textual repair is to qualify the graph-only display as its graph projection, or to append the component terms to a full-element formula. This bounded issue does not undermine the full formula proved through Lemma 10.3, the component-sensitive comparison in Theorem E, or the chapter's separate worked two-vertex example. The example remains in the book as an explanation of the correct component formula; this source-error diagnosis is confined to this findings note.

## Exact source identities

| Original | Bytes | SHA256 |
|---|---:|---|
| `additional_sources/chow/ShnidmanSweeting2612_00332.pdf` | 522149 | `38ce5dd7ca02d87b6ce5e0bc361ec6a70ca15c9bbff83b5111071c9fc264c291` |
| `additional_sources/chow/ShnidmanSweeting2612_00336.pdf` | 634466 | `422184f994994963a13cd7c9dd5c55b2289dd7beb99fdad3389819569cef7ee7` |

The current text extractions have SHA256 `bfd55286b98030289ce0862f861866d5fd6d5bf26c6b7d32abb18b58560ceda2` (00332, 982 lines) and `c76c0d8050602882faaad1351a81f25693fcd2d2ec5bc6e9bb2ea210fc3587bc` (00336, 3318 lines). Acquisition receipts, earlier exact reading scopes, and actual source-page-view limits are in SOURCE_IDENTITIES.json and the preserved writer records. Hash verification is not a new source-reading or page-view claim.

## References

Shnidman, A., & Sweeting, N. (2026a). *Griffiths non-vanishing in families of triple products of curves* (arXiv:2612.00332v1). https://arxiv.org/abs/2612.00332v1

Shnidman, A., & Sweeting, N. (2026b). *Nonvanishing of modified diagonal classes via semistable reduction* (arXiv:2612.00336v1). https://arxiv.org/abs/2612.00336v1


# P-curvature and triviality: consolidated bounded findings

The two complete authored records below retain their historical status and
provenance wording. Their later editorial and locator reconciliations govern
the corresponding earlier passages. The independent whole-unit reviewer read
all twenty-two findings at their declared scopes; its authorship limits remain
explicit in `work/book/c_pcurvature_triviality/audit_picard_20261205/FINDINGS_REVIEW_A.md`.
The distinct root review after these records closes the remaining independent
check of NF-C12-22. No source PDF, extracted original or source image is included
in this consolidation. These are separate findings, not new claims of the book.

# C12 working diagnoses under D015

Author and reader: `/root/audit_coalgebras`, GPT-6 Astra Pro, inherited effort. These are working source diagnoses and elementary checks for the local-triviality unit. They are **pending independent root review**. They are not announcements of new theorems, and no canonical status is changed by this file. The first three distinctions were already present in the inherited reading of cote93; the explicit genus-two certificate below supplies a worked example, not a claim to priority for the underlying distinction.

## NF-C12-01 — Cartier descent does not make a quasi-coherent module locally free

**Provenance.** The missing local-freeness qualification on93/189 and the example O/(x^p) were already identified in `deliverables/READING/93.md`, section10. Both supplied languages of93/189 were freshly read before the inherited notes. Katz1970, §5.1, is the operative original for the quasi-coherent Cartier equivalence.

Let k have characteristic p, A=k[x], and E=A/(x^p). The formula ∇[f]=[f']dx is well-defined because d(x^p)=0. On the affine line the ordinary curvature is zero. For ∂=d/dx, both ∂^p on A and ∇_∂^p on E vanish, so ψ(∂)=0. Writing A^(1)=k[y] and F(y)=x^p, this is exactly F*(A^(1)/(y)) with its canonical connection. Thus the Cartier-descended module is supported at the origin; descent is working correctly.

At the origin E is nonzero x-torsion. A faithfully flat étale local extension B of A_(x) preserves the nonzero module and preserves x as a non-zero-divisor of B, while x^p kills E⊗B. Consequently E⊗B cannot be a nonzero free B-module. Every pullback of a k-vector space is free. No étale neighborhood of the origin makes E a pullback from Spec k. This disproves the unrestricted quasi-coherent equivalence with the manuscript's base-triviality condition.

For a finite locally free E, smooth relative Frobenius is finite faithfully flat locally. The Cartier-descended N is finite locally free by faithfully flat descent. A Zariski local frame of N pulls back to a horizontal frame of E. This is the precise vector-bundle correction. It does not restrict the quasi-coherent Cartier theorem itself.

## NF-C12-02 — Finite analytic monodromy needs the regular-singular boundary

**Provenance.** The d−dx example and the qualification of93/194 were inherited, not discovered here. The fresh original reading is Deligne1970, complete II§5.1–5.9 (actual PDF94–101), and Katz1970, §13 (actual52–56, in the larger recorded reading).

For ∇=d−dx on A1_C, e^x is a nowhere-zero entire horizontal section. The analytic local system is constant. An algebraic horizontal section f would satisfy df/f=dx in a finite extension of C(x). On the compact normalization of that extension, let x have a pole of order m>0 at a point. In characteristic zero dx has a pole of order m+1, whereas the logarithmic derivative of any nonzero meromorphic f has at most a simple pole. This is impossible. It also excludes an algebraic horizontal frame on a nonempty étale neighborhood.

At infinity, z=1/x changes the connection to d+z^(-2)dz. Its double pole cannot be removed by a rank-one algebraic gauge, which adds only a logarithmic derivative. Thus it is irregular. Deligne's equivalence of regular algebraic connections and analytic local systems does not apply. In characteristic p the same model has ψ(∂)=(∂−1)^p−∇_(∂^[p])=−1. The example does not satisfy the arithmetic conjecture's hypothesis.

## NF-C12-03 — An actual curve separates fixed-space dimension from eigenvalue multiplicity

**Provenance.** The Jordan-block objection to the count on93/204 was already in `READING/93.md`; both actual primary languages were reread. The following explicit curve and point counts are a new worked certificate of that inherited diagnosis.

Over F3 let C be the smooth projective model of y²=f(x), with f=x⁵+x⁴+x²+1. Its degree is5 and gcd(f,f')=1, so C has genus2 and one point at infinity. With ω0=dx/y and ω1=x dx/y, the identity 1/y=f/y³ and the characteristic-three Cartier coefficient rule give

    C(ω0)=ω0+ω1,   C(ω1)=ω1.

The column matrix is [[1,0],[1,1]]. It is invertible; its characteristic polynomial is (T−1)², but ker(C−1)=F3·ω1 has dimension1. Thus algebraic multiplicity2 does not count fixed vectors.

Direct enumeration gives #C(F3)=5 and #C(F9)=11, with F9=F3[t]/(t²+1). The corresponding genus-two Weil polynomial, using the standard curve/Jacobian trace formula, is T⁴+T³+T²+3T+9, reducing to T²(T−1)² modulo3. Its value at1 is15, so J(F3)[3] is cyclic of order3. These additional calculations make the mismatch with the count of unit Frobenius roots concrete. The exact computations, including all field elements, will be serialized in the C12 calculation certificate; the standard trace theorem is cited separately, not credited as an elementary enumeration result.

## NF-C12-04 — A scalar removed in characteristic zero must also be removed before the finite-prime test

**Source and immutable literal text.** Fürnsinn and Pannier, arXiv:2510.00892v3, submitted10November2026, actual PDF3 (Theorems1.2–1.3),5–7 (Propositions2.3–2.5, proof of1.3, Remark2.7),18–19 (§5 normal form and Algorithm3). The complete literal theorem and surrounding conventions are preserved unaltered in `additional_sources/pcurvature_triviality/FurnsinnPannier2026v3.pdf`, SHA256 `88615bd48cbef066c6e842d02998c2b7715ab4e957d97c6cfa8543f55e54274d`. That original PDF is outside the deliverable tree. The mathematical hypotheses are restated below without replacing the literal source. All actual pages1–21 were freshly read, including the whole operative §4 proof of the effective Kronecker bound.

### Exact scope of the printed formulation

Theorem1.3 writes u=c·a/b, with primitive a,b∈Z[x], c∈Q, coefficient bound H for a,b, R(w)=res_x(b,a−wb')=r_nw^n+…+r_0, and Δ_b=|res_x(b,b')|=|r_n|. Subject to b square-free and deg a<deg b, it asserts equivalence between a nonzero algebraic solution of y'=uy and vanishing of its p-curvatures for every p<σ with p∤Δ_b. The alternative degree/pole case is assigned no nonzero algebraic solution. The displayed test does not additionally exclude primes dividing the numerator of c. Theorem1.2 defines Δ_R by the square-free part of R, δ=∏_(p|Δ_R)p^(1/(p−1)), M=ceil(2.826 r_n³δ³), N=ceil(6.076 BM), σ=(2M+1)N+2M, with B a bound for the absolute values of the complex roots. The counterexample uses positive leading coefficient and B=1, so it also satisfies the B≥1 condition used in Proposition4.12's proof.

The §2 discussion of exceptional primes treats degree drop of b and collision of its simple poles; these are excluded through Δ_b. It contains no additional exclusion of primes dividing numerator(c). For our integer c, every coefficient is reducible at every prime; at an odd prime b remains square-free and of degree2. Having c≡0 is an admissible reduction of the original connection, not a pole or a denominator failure. If one instead declares every p|c to be bad, the prescribed test set can be empty, so that change alone cannot justify the same finite bound.

The proof on PDF7 first removes c by rational powers of a solution. This preserves characteristic-zero algebraicity for **nonzero** rational c. The §5 conventions then explicitly work with primitive coprime a,b and u=a/b, and Algorithm3 computes this normal form before the p-curvature tests. The normalized algorithm must be distinguished from the literal theorem if its phrase 'its p-curvatures' is interpreted as those of the unnormalized original u. The zero equation c=0 is also to be handled separately.

### Concrete test

Take a=1, b=x²+1. Then R=4w²+1, Δ_b=4, Δ_R=64 and δ=2. Choose B=1. Exact rational arithmetic gives

    M=1447,   N=8792,   σ=25,455,734.

Define the nonzero integer c=σ!, without attempting to expand it. For every prime p<σ with p∤4, p divides c. On Spec F_p[x,1/(x²+1)] the reduction of u=c/(x²+1) is zero. Therefore its connection is d and its p-curvature vanishes. Every displayed finite-prime test for the original u passes.

Over characteristic zero the residues at i and −i are c/(2i) and −c/(2i), both irrational. A logarithmic derivative of an algebraic function has rational residues on the base curve: after ramification of index e the residue becomes an integer, hence the original residue lies in (1/e)Z. Consequently y'=uy has no nonzero algebraic solution.

The contradiction concerns the finite test applied to **the original scaled equation**. It does not contradict testing the normalized equation y'=(1/(x²+1))y, whose characteristic-zero algebraicity is equivalent to that of the scaled equation. Nor does it reject the effective Kronecker theorem. Remark2.7 already gives a related factorial example showing that an uncontrolled polynomial term cannot be ignored; the present check applies the same elementary principle to the rational scalar.

**Provisional-number history.** A preliminary calculation used B=1/2 and obtained σ=12,729,314. The present record deliberately uses B=1 to meet the explicit B≥1 proof convention as well as the theorem's root-bound condition. The argument works with either size, but only the conservative B=1 version is proposed for the chapter and independent review.

**Book treatment.** Report the revised preprint and its normalized effective method as a source claim with this exact normalization boundary. Do not announce an original theorem, alter the original PDF, claim that the general p-curvature conjecture is solved, or treat the linked DOI as a verified publication without a successfully checked primary publisher record.

## NF-C12-05 — Uniqueness of extensions is only an isomonodromic uniqueness

**Sources.** Esnault–Groechenig, arXiv:2606.16873v1, actual PDF12–13, Theorem7.1(2) and its proof; all14 actual pages were freshly read. Esnault–Kerz, author's `152_non_ab_Hodge.pdf`, actual3 Theorem1.4, actual8–12 Theorem4.1 and its complete proof, especially Proposition4.6 (actual9) and Lemmas4.8–4.9 (actual10), plus the geometric reduction in §6.2 (actual17). The actual1–4 context was also read. Original sources remain unaltered outside deliverables.

The literal extension-uniqueness clause in EG7.1(2) says that two extensions become isomorphic after a finite étale cover, without repeating the algebraic-isomonodromy qualification. EK1.4 explicitly gives uniqueness for extensions in condition(c), namely algebraically isomonodromic extensions; it does not give uniqueness for arbitrary extensions from condition(b). EK4.1(i) says the same. In the absolutely simple case a finite determinant is the additional condition converting an extension into an algebraically isomonodromic one. In the proof of EK Proposition4.6 the ratio of two simple extensions is a scalar character; finite determinants force that character to have finite image. Without that hypothesis the last step is unavailable.

For an explicit check take X=P1_C×G_m,C, S=G_m,C, and f the projection, with its evident section. This is smooth projective over an Artin K(pi,1) base. On a fibre P1 take the trivial rank-one Q-local system. Its fixed-determinant rank-one moduli space is a point, so it satisfies the privileged condition with trivial determinant. One extension to X is the trivial system. Another is pulled back from the Q-character π1(G_m)=Z→Q× sending1 to2. Both restrict to the same trivial fibre system. Every connected finite étale cover of G_m corresponds to nZ for some n≥1; the second character then sends a generator to2^n and stays nontrivial. The extensions do not become isomorphic after any such cover.

The second extension has connected algebraic monodromy G_m while the fibre has trivial monodromy. It is excluded by EK's algebraic-isomonodromy condition and by a finite-determinant condition. Thus the correction is a precise restoration of the qualification in the invoked original theorem. The canonical finite/isomonodromic extension and the main privileged-local-system statement are not refuted by this example. The book will preserve their preprint-claim status and avoid the unqualified uniqueness clause.

## NF-C12-06 — A recent foliation reformulation does not remove the same regularity boundary

Xu's arXiv:2507.22056v1 was read in all six actual pages. Its introductory setting allows a normal quasi-projective variety; the forward direction of Proposition5 (actual2) then invokes projectivity to algebraize a trivial analytic local system. The inherited example in NF-C12-02 shows why that argument cannot be applied to an arbitrary irregular connection on a quasi-projective base. Its horizontal foliation on A1×A1 is generated by ∂_x+y∂_y and its nonzero leaves y=c exp(x) are not algebraic, although the analytic monodromy is trivial. The restricted-Lie-algebra identity relating p-closure to p-curvature is valid for the fibre-linear horizontal lifting of an actual linear connection; it does not prove the general conjecture. This source is recorded as a bounded reformulation, not as a new unconditional resolution.

## NF-C12-07 — The standalone Verschiebung condition on93/198 does not force torsion

**Primary scope.** Scan93/198 asks whether a section P of an abelian scheme over an integral finite-type Z-base dominating Spec Z is torsion when every closed specialization lifts through Verschiebung. This condition remembers only the underlying abelian point. It is strictly weaker than the existence of one fixed characteristic-zero line connection whose specializations all have zero p-curvature, and weaker than the condition on a section of the universal vector extension on93/197(c).

**Classical input.** Katz1972, §7.5.1–7.5.2, printed112 (actual PDF113), proves that for an elliptic curve with a nontrivial rational point of order2, the group E(F_p) has order prime to p for every sufficiently large good prime p (p>7 suffices). The argument is Hasse's bound plus parity, not an unproved density statement. Katz's whole §7 was read in the actual original, with the relevant formula pages additionally viewed. The original PDF is `additional_sources/pcurvature_triviality/Katz1972_algsoln.pdf`, SHA256 `bc428a0280a71c5237ca99db058ca9117f045bf640660e69ba30a1d97759b836`.

Take E/Q given by y²=x³−2x and P=(2,2). Its discriminant is512, so it is an elliptic scheme over S=Spec Z[1/210]. The section T=(0,0) has order2. For every closed point of S, its residue field is F_p with p>7. The reduced point T_p is still nonzero of order2, hence #E(F_p) is even. Hasse gives

    0 < #E(F_p) ≤ p+1+2√p < 2p.

An even positive integer in this interval cannot be divisible by the odd prime p. Thus multiplication by p is bijective on E(F_p). For any P_p choose Q_p∈E(F_p) with pQ_p=P_p. The relative Frobenius F_p:E_p→E_p^(p) is bijective on finite-field points and V_p∘F_p=[p], so F_p(Q_p) is a rational Verschiebung lift of P_p. The manuscript's hypothesis holds at **every** closed point of the chosen S.

The original P is not torsion. Direct counts at the two good primes3 and5 give #E(F3)=4 and #E(F5)=10. Prime-to-p torsion injects under good reduction: in the formal group at the origin, multiplication by n prime to p has expansion nz+O(z²), so cannot kill a nonzero parameter z∈pZ_p. Hence the 3-primary torsion is ruled out by reduction at5, the5-primary torsion by reduction at3, every other odd-primary component by the two counts, and the2-primary order divides gcd(4,10)=2. Thus E(Q)_tors has order at most2. Since y(P)=2≠0, P is neither the identity nor a point of order2 and has infinite order. Although3 and5 are removed from S, they are good reduction primes of E/Q and are legitimately used only to establish this characteristic-zero non-torsion assertion.

This refutes the standalone implication on93/198 as stated. It does not refute the rank-one p-curvature theorem: choosing a new zero-p-curvature connection on each reduced underlying line does not supply one characteristic-zero connection with all those reductions. Katz1972 §7.5.7–7.5.9 makes exactly that additional connection datum visible. The example is recorded as a routine consequence of classical elliptic arithmetic and a precise historical diagnosis, with no novelty claim. Independent root review is pending.


# C12: preserved source diagnoses after restoration

Author of this consolidation: `/root/audit_coalgebras`, GPT-6 Astra Pro, inherited effort, 5 December 2026 UTC. This file is append-only relative to `NEW_FINDINGS_C12.md`, whose seven existing IDs and arguments remain unchanged. It records complete bounded arguments and their actual provenance under D015. These are working source corrections, not claims of priority or announcements of new theorems. Final independent review of the freshly completed C12 packet is pending. Earlier independent reports certify only their own stated scope, not the new chapter or its final rows.

## Corrections to the metadata and scope of existing entries

NF-C12-04 concerns **arXiv:2510.00892v3**, revised 10 November 2026, originally submitted 1 October 2025; 10 November is not the original submission date. The PDF itself is dated 11 November. The related Mathematics of Computation publication has DOI 10.1090/mcom/4258 and an indexed electronic-publication date of 23 September 2026. The journal version of record was not recovered or read; no equivalence with its mathematical text is asserted. The complete literal formulation, coefficient normalization, prime set and factorial counterexample retained in NF-C12-04 are specific to the inspected v3. Fresh reading of all33 PDF pages and actual images3,7,18,19,24,25 confirms that p dividing the numerator of c is not excluded in the printed theorem and that c=0 modulo p is an admissible reduction when the denominator remains good. The operative algorithm uses a normalized coprime primitive input. The zero rational scalar must be separated before the rational-power equivalence; cancellation must precede the pole test. None of these diagnoses is a blanket rejection of the normalized algorithm or the effective Kronecker theorem.

NF-C12-05 is confirmed against the exact official EG v1 and EK v5 originals. In EG7.1 the fixed determinant convention is genuinely ambiguous as to total versus fibre data, while its proof explicitly invokes EK1.4(c),(i). The preferred repair says **algebraically isomonodromic extension**. For an absolutely irreducible fibre, finite global determinant is a sufficient alternative for essential uniqueness. Merely fixing a determinant on the fibre does not exclude a base character. Full original-context analysis and the independent Schur calculation survive in `work/book/c_pcurvature_triviality/audit_root/independent_EG_extension_coalgebras/REVIEW.md` with the original authorship and prior six-page image scope. The new writer reading covers all14 EG and all24 EK pages and is separately recorded.

NF-C12-06 remains bounded to the connection-induced foliation and the regularity hypothesis. Xu's note was posted 29 July 2025 but was written and last polished in September2021. Its opening quasiprojective setup does not itself supply the projectivity used inside Proposition5. No converse for arbitrary foliations is inferred from its Corollary14.

## Published correction retained as background, without a new finding ID

André2004, §11.4 and Remark11.4.2, printed90–91, explicitly corrects the sign printed in Katz1972. With psi(D)=nabla_D^p−nabla_(D^[p]) and inverse Cartier C^-1(dx^(p))=[x^(p−1)dx], the graded comparison is

    psi_i c_i = −(1 tensor c_(i−1)) F_S^*(theta_i).

It is uniformly anticommutative. Katz3.4.1.5 represents theta by (−1)^b times the contraction cocycle;3.4.3.1 subtracts (−1)^(b+1) times its Frobenius pullback, so the zero class is psi c+cF*theta. A submodule requires the corresponding Cartier-related Hodge-side submodule. Hodge horizontality alone yields extra conjugate-filtration lowering, not automatically psi=0. This is an already-published correction, not an original discovery. Fresh exact André and Katz source readings and images are in the writer's source journal.

## NF-C12-08 — The endpoint Delta=1 in a printed elementary estimate

**Source.** Fürnsinn–Pannier2510.00892v3, Lemma5.16, actual/printed24–25, exact PDF SHA88615bd48cbef066c6e842d02998c2b7715ab4e957d97c6cfa8543f55e54274d.

The displayed bound for delta(Delta)=product over p dividing Delta of p^(1/(p−1)) is stated for Delta in the natural numbers and uses 4(log Delta)^2/(log2)^2. At Delta=1 the product is empty and equals1, whereas that right side is0. Thus the literal endpoint fails. Likewise the prime-index estimate invoked at the first endpoint must not be applied with log1 in a denominator or zero bound. Restrict to Delta≥2 and handle Delta=1 separately, or use max(2,Delta) consistently in a suitable valid upper bound. This is an elementary endpoint correction, independent of the scalar-normalization issue, and does not refute the normalized algorithm. Root's separately authored `c12_fp_lemma516_boundary_note.json` records the same check; fresh source text and page24–25 images confirm its scope.

## NF-C12-09 — Frobenius on arbitrary local units is not Teichmuller lifting

**Source.** Esnault–Groechenig2606.16873v1, §4.1, printed8; PDF SHA030486f4dabb5865441c9f15e941456dfc77e0297bb086ef0e58b5e343136da1.

The broad description of the chosen local Frobenius action on units by the Teichmuller lift of the inverse-Frobenius residue cannot hold for every unit. Take K=Q, an odd prime p, and lambda=1+p in Q_p. The local automorphism is identity on Q_p, so it sends lambda to1+p. The residue is1, whose Teichmuller lift is1. These are unequal. For the prime-to-p roots of unity actually used in Lemma4.1 the formula is valid: reduction identifies that finite root group with its residue-field image, the Teichmuller lift is its inverse, and Frobenius acts by the corresponding residue-field automorphism. The diagnosis narrows the preparatory wording to that root-of-unity subgroup. It supplies no objection to Lemma4.1's application or to the main privileged-system theorem.

## NF-C12-10 — Essential equality of endomorphisms needs a finite-index restriction

**Source.** Esnault–Kerz2408.13910v5, Lemma4.4 and the subsequent essentially-twisted reduction, printed8–10; PDF SHAa68143cade7233cfd255dfae051dce8d31ffdc93d3d9327d955c87ad3f6e0c13.

An admissibility condition on a semisimple G-representation relative to H does not give literal End_G(V)=End_H(V). Let G=Z, H={1}, and V be the direct sum of the trivial character and the sign character over a characteristic-zero field. Each G-simple summand restricts to a simple H-module and has finite determinant. End_G(V) consists of diagonal matrices, whereas End_H(V)=M_2. Restriction to2Z makes both characters trivial and restores equality.

The repair needed in the proof is **essential** equality after a subgroup of finite index containing H. For H-isomorphic absolutely simple G-summands, their intertwining discrepancy is a scalar character of G/H. Finite determinants imply that a power of this character has finite image, hence the character itself is finite. There are finitely many summands and pairs, so one finite-index subgroup kills all such characters. The H-isotypic and restricted-G-isotypic decompositions then match, giving the endomorphism equality required by the subsequent reduction. The argument concerns the inspected reduction step and does not refute the main fixed-part theorem. The whole v5 source was freshly read; no imported general Hodge theorem is newly certified here.

## NF-C12-11 — Saturated flag loci need not be projective

**Source.** Esnault–Kerz v5, AppendixA, printed19–21: the ambient flag definition requires all E/F^i torsion-free, whereas A.2(1) claims projectivity of fixed-rank-and-degree pieces. The later saturation argument anticipates torsion in a limit.

Take a smooth projective complex genus-two curve C. Its surface group surjects onto D8: send both handle pairs to(r,s), with r of order4 and srs=r^-1. The two commutators are r², and their product is1. The standard matrices R=[[0,−1],[1,0]], S=diag(1,−1) give an irreducible integral unitary rank-two representation: the two R-eigenlines are exchanged by S. Let E be its flat bundle. It has degree0, since a finite étale cover trivializes it.

Choose a line bundle L sufficiently negative so V=E tensor L^-1 is globally generated and N=h0(V)≥3. The incidence of(x,[s]) with s(x)=0 has dimension at most1+(N−3)=N−2, whereas P H0(V) has dimension N−1. Properness of C makes its image closed. It is proper but nonempty: evaluation at a point has a nonzero kernel. Hence there are both nowhere-zero sections and nonzero sections with a zero. A pencil joining them has saturated image L→E at general parameters and a nonsaturated image at a special parameter.

Every nonzero section gives an injection of sheaves on the integral curve. The quotient in the pencil is flat with constant Hilbert polynomial. Locally over a parameter t, if t[e]=0 in the quotient, write te=s(l). Injectivity in the special fibre gives l=t l1; torsion-freeness of E over the parameter then gives e=s(l1). Thus the quotient has no t-torsion. The two-step flag F0=E,F1=image L,F2=0 always satisfies Griffiths transversality, and all ranks and degrees are fixed.

If the saturated-quotient locus were projective, the good pencil over the punctured parameter curve would extend there. Forgetting to the separated Quot scheme forces its special value to equal the explicit nonsaturated flat quotient. This is impossible. Equivalently, compactness in the complex topology contradicts uniqueness of the limit in the separated Quot space.

The natural ambient projective flag scheme must permit torsion quotients; the subbundle and polarized-Hodge conditions then define the appropriate distinguished locus G0. This does not certify every other step of the repaired AppendixA and does not contradict compactness of the intended polarized-Hodge locus. The independent note `audit_root/independent_EK_flag_coalgebras/REVIEW_20261205T045705Z.md` contains the same full argument at its original outage-time HTML scope; the fresh writer pass adds actual PDF images19–21, not retrospective image credit to that note.

## NF-C12-12 — Finite determinant calls for a different central cover

**Source.** Esnault–Kerz v5, AppendixB, PropositionB.2, printed21–23, especially22. The asserted SL_r lifting obstruction need not restrict to zero on H when det rho_H is only finite.

Use G=H=D8 and the absolutely irreducible R,S above. Their determinants are1 and−1, so determinant is finite. A homomorphic SL2-valued lift of the same projectivization would send S to aS. The relation S²=1 forces a²=1, but det(aS)=−a²=−1. This remains impossible after every coefficient extension. It disproves the particular SL lifting step, while rho_H itself is already the finite-determinant extension required by the theorem in this example.

Here is the corrected step. Choose m killing det rho_H. Enlarge the local coefficient field E to a finite Galois E' containing the needed rth roots and rmth roots of unity. Such an enlargement is finite because E^times/(E^times)^r is finite: the valuation contributes Z/r and the deep-unit logarithm reduces the remaining quotient to a finite quotient of a finite-rank Z_l-module. Put D_m={A in GL_r(E'):det(A)^m=1}. After this enlargement its projective image is PSL_r(E') and its scalar kernel is mu_rm. Thus the finite central extension

    1 → mu_rm → D_m → PSL_r(E') → 1

has the required lift rho_H on H already. Its obstruction therefore restricts to zero on H.

The kernel of H²_cont(G,mu_rm)→H²_cont(H,mu_rm) has the Hochschild–Serre filtration with pieces coming from H¹_cont(G/H,H¹_cont(H,mu_rm)) and H²_cont(G/H,mu_rm). The H¹(H,mu_rm) module has a continuous discrete quotient action: uniform continuity of conjugation on compact H gives an open stabilizer of any fixed finite character. A normalized continuous1-cocycle vanishes near identity, hence on some open subgroup. After killing that particular component, a normalized continuous2-cocycle is zero on U×U for a smaller open U. This kills the particular remaining obstruction, not the entire cohomology groups.

A lift to D_m then exists after an open restriction containing H. Its scalar discrepancy from rho_H is a finite G-invariant character of H with values in mu_rm. Its transgression dies after another open restriction by the same argument. Inflation-restriction extends the discrepancy to G, and correcting the lift yields the prescribed rho_H with finite determinant. Essential uniqueness is the Schur finite-character argument. Applying it to finitely many coefficient-Galois conjugates gives descent to E as in the source.

This is the full bounded repair in Picard's independent `audit_root/independent_EK_B2_picard/REPORT.md`; that report also includes an exact64-product D8 certificate and actual original page22 viewing. Its authorship and scope are preserved. The new writer read the whole source and actually viewed21–23. No claim is made that the false intermediate SL assertion refutes PropositionB.2 or the main theorem.

## NF-C12-13 — A lambda-connection respects the scaled bracket

**Source.** Lam–Litt2601.07933v1, Proposition3.1.4 and Definition3.3.1, printed10 and14 (Atiyah-algebroid convention on9–10); PDF SHAf62348a9e5d52c4bbfddaef301f507072241aacaf91eeb7d7bdd6277ff49e8a3.

Let X=Spec Q[x,y], E=O, lambda=2, and gamma=2d. This is a flat lambda-connection. Its associated q sends a vector field v to the differential operator2v. For v=partial_x,w=x partial_y,

    [q(v),q(w)]=4 partial_y,     q([v,w])=2 partial_y.

Thus q is not a morphism for the ordinary Lie brackets used by At(E). For lambda constant over the base, flatness gives instead

    [q(v),q(w)] = lambda q([v,w]),     anchor(q(v))=lambda v.

The appropriate source Lie algebroid has anchor lambda id and bracket lambda times the ordinary bracket. This also repairs the corresponding lambda-lifting wording. A variable lambda needs its own anchor/bracket convention and is not silently covered. The example concerns the stated algebroid dictionary, not the main nonabelian p-curvature theorem. The earlier independently retained reviewer note is `audit_root/independent_LamLitt_bracket_coalgebras/REVIEW.json`; root independently viewed the same printed statements. The fresh whole-paper writer reading adds its own page10/14 views.

## NF-C12-14 — The zero-Chern conclusion needs a zero-Chern input

**Source.** Lam–Litt v1, §§2.2–2.4, especially Theorem2.4.1, printed8–9. The earlier definitions permit arbitrary tau and do not impose a general zero-Chern condition; §5.1.1 later does impose one in its own setup.

Let X=P1×P1 over C, H=O(1,1), E=O(1,−1) direct sum O(−1,1), and theta=0, tau=0. Each line summand has H-slope0; their H-Hilbert polynomials are equal, since chi(O(m+1,m−1))=(m+2)m and the reversed summand has the same polynomial. E is therefore polystable for either the slope or Gieseker convention. It has determinant O. If h1,h2 are the two divisor classes, h1²=h2²=0 and

    c2(E)=−(h1−h2)²=2h1h2 ≠0.

The scaled Higgs family is constant because theta=0. Any extension as a vector bundle on X×A1 has the same Chern numbers on its fibres, by restriction of its Chern classes along the homotopic fibre inclusions (or the projective flat-family Hilbert/Chern invariance). Consequently its central fibre cannot have the asserted zero rational Chern classes. A zero-Chern restriction on the initial class is necessary. This is not a proof of every part of a repaired degeneration theorem, nor a refutation of the main theorem whose relevant later setup explicitly has that restriction. Earlier independent review: `audit_root/independent_LamLitt_chern_coalgebras/REVIEW.json`.

## NF-C12-15 — Taylor transport is multiplicative before subtracting identity

**Source.** Lam–Litt v1, §3.8, printed24–26, especially the full Taylor sum on26. Root's independently checked repair is retained in `continued_reading_20261205/c12_lamlitt_taylor_augmentation_independent_review.json`.

The zero multi-index in a Taylor transition is the identity operator. Thus the full transition g is not valued in the diagonal ideal and cannot literally be an additive ideal-valued Cech cocycle; restriction to the diagonal gives Id, not0. Use g−Id before projecting to the stated divided-power quotient Q=Ibar/(I+Ibar^[p+1]). Products of two surviving positive terms have divided-power degree at least2p≥p+1, so they vanish in Q. The multiplicative cocycle g_ij g_jk=g_ik therefore becomes the additive cocycle for g_ij−Id in this quotient. The degree-p coefficient used in the p-curvature comparison is unchanged by subtracting identity. This repairs the local augmentation/cocycle language and does not refute the eventual comparison formula.

## NF-C12-16 — A radial extension direction disappears after forgetting the framing

**Source.** Lam–Litt v1, the alternative argument in §6.1.2, printed40. Its claimed tangent injection from extension classes to the unframed flat-bundle stack fails on the following family.

On a smooth projective curve of genus at least2 choose a nonzero holomorphic one-form eta, set N=[[0,1],[0,0]], and take the flat connection d−N eta on O². Vary it to d−(1+epsilon)N eta over C[epsilon]/epsilon². The extension class has changed by the nonzero radial vector eta. But

    g=diag(1+epsilon/2,1−epsilon/2),  det g=1,
    g N g^-1=(1+epsilon)N.

The deformation is therefore an infinitesimal gauge transformation of the same unframed flat bundle and gives zero tangent class there. Symmetric powers give the analogous determinant-one gauge in the higher-rank nilpotent construction. The failed injection is not needed for the separate argument in §6.1.1 using the Hitchin quadratic differential, Serre duality and the Hamiltonian comparison. No refutation of that proposition or of the final isotriviality theorem follows from this alternative-proof issue. Root's independent exact matrix certificate and Picard's reviewer note survive under `continued_reading_20261205/c12_lamlitt_radial_*` and `c12_lamlitt_radial_tangent_independent_review.json`.

## NF-C12-17 — The formal PD band cannot be replaced by an ordinary vector group

**Source.** Barz2604.20054v1, Remark2.31, Proposition3.12, Proposition4.10 and formula5.13 (printed10,12,16,19), compared with the completed band in §3.5, Definition4.1 and5.14. PDF SHA7294ec1cfa19c2daeaca7dc0559ab4b1a7e7b56549ebc3df40055a7d374b779f.

The source defines G_a^(#,completion)(A) by nilpotent divided-power sequences(a0=1,a1,a2,...). In particular, a_i^m=((mi)!/(i!)^m)a_(mi). For each i>0 the right side is zero when m is sufficiently large because the PD sequence is eventually zero. Thus a_i is nilpotent. If A is a field, every a_i for i>0 is zero. The completed PD group consequently has exactly one A-valued point, while the ordinary additive group has all of A.

At the zero Hodge parameter on A1 with a trivial grading line, the explicit cone construction gives automorphism group G_a^(#,completion), not G_a. An equivalence with the ordinary additive-band gerbe would identify the automorphism groups of corresponding objects, which is impossible over a nontrivial field. The formal divided-power completion must therefore remain in the band. The printed proof itself retains BG_a^(#,completion);5.14 explicitly retains the decoration for X while5.13 abbreviates it for S. Tangent/cotangent duality and the Frobenius/grading bases must likewise be kept as specified by the construction.

This diagnoses the inconsistent abbreviated displays, not the main formal prestack comparison. In particular Warning1.9 explicitly withholds an immediate identification with Lam–Litt3.6.4, and Remark5.5 does not assert fpqc descent for the mapping prestack. Picard's full independently authored `audit_root/independent_Barz_picard/REPORT.md` supplies the same bounded check, source scope and actual images. The writer freshly read all20 pages and viewed3,6,10,12,16,19,20.

## NF-C12-18 — Three elementary local formulas in the same formal construction

**Source.** Barz v1, actual/printed6 and16, visually confirmed in the fresh writer pass. This entry is newly consolidated and awaits the independent C12 reviewer.

1. The displayed action on A1 is written a.b=a1*b for the PD sequence a. The identity sequence has a1=0, so this formula sends every b to0 and fails the action identity. The preceding groupoid has arrows x→y given by a PD structure on y−x; its translation action is b↦b+a1. Addition of a1 agrees with the first component of the convolution group law, so this is the required repair.
2. The last line of Theorem2.9's proof prints nabla(xs)=s+nabla(s). Its immediately preceding coefficient calculation is x2*s+x2*(x2−x1)*nabla(s) compared with x1*s+(x2−x1)*nabla(xs). Modulo (x2−x1)^[2], equality gives nabla(xs)=s+x*nabla(s). The missing x is a local Leibniz typo, not a defect in the Taylor equivalence after correction.
3. Remark4.12 considers an increasing filtration G_i preserved by a connection with zero p-curvature on gr_i. This means psi(G_i) is contained in G_(i−1). The printed Gi+1 is weaker than mere preservation and cannot express the claimed improvement. Replacing it by Gi−1 matches the stated degree−1 graded action. This elementary index correction does not independently certify any higher formal construction.

## NF-C12-19 — An almost-all-places saturation cannot discard infinitely many split primes

**Source.** Grabowski2609.00974v1, Definition4.4, Example4.6 and Corollary4.7, printed12–13; PDF SHA442cc9a3374878e301bbd3a219a383472cb23dad89b5623a39493bf929a6b7ab. The official retrieved bytes match the hash of Picard's earlier mirror reading; the earlier record is not relabeled as an official download.

Let a=sqrt2, K=Q(a)(x,y), D=x partial_x+a y partial_y, and F=KD. At every sufficiently good rational prime split in Q(a), a^p=a, so D^p=D and the characteristic-p restricted closure of F has rank1. There are infinitely many such primes: if a finite list of odd primes were all of them, choose a product P including that list; any odd prime divisor q of2P²−1 lies outside the list and makes2 a square, because (2P)²≡2 mod q. Finitely many additional bad primes can be included in P.

Suppose E=A partial_x+B partial_y lies in the source's saturation, which tests all places above almost every rational prime. At all sufficiently good split primes, the restricted closure is only the D-line, so xB−a yA reduces to zero. Clear denominators. A nonzero algebraic integer coefficient has only finitely many prime divisors of its nonzero norm. Thus all coefficients of xB−a yA vanish and E belongs to KD. Conversely every multiple of D belongs to the tested restricted closure at every good place. The saturation is exactly KD, hence rank1.

There is no nonconstant rational first integral. Write one as coprime P/Q with P,Q in Q(a)[x,y]. The equation D(P)Q=P D(Q) and unique factorization force P|D(P), Q|D(Q). The derivation preserves total degree, so these quotients are constants and equal. Its monomial eigenvalues are i+a j; irrationality of a makes them pairwise distinct. Each eigenpolynomial is one monomial, and equality of eigenvalues makes P,Q have the same exponent pair. Their quotient is constant. The same proof works after algebraic extension of constants.

Thus rank(saturation)=1<n=2 but no first integral exists, contradicting the literal Corollary4.7 and its claimed computation. At inert primes D^p=x partial_x−a y partial_y is independent from D; the hypothesis of main Theorem4.1, requiring p-closure at all places above almost every prime, fails. The counterexample therefore does not refute that main theorem. Full independent report: `audit_root/independent_Grabowski_picard/REPORT.md`, with root's separately retained confirmation. No replacement universal saturation theorem is asserted.

## NF-C12-20 — A conjugate factorization must retain the leading scalar

**Source.** Grabowski v1, Lemma5.6, printed14–15. The statement permits arbitrary separable irreducible f but demands f=g*gbar in the quadratic-residue-field case. The proof itself adds “if f is monic”.

Take k=Q, f=−(x²+1), h=1. The residues at i and−i are i/2 and−i/2, so the generated field is L=Q(i), of degree2. If f=g*gbar, its leading coefficient would be a norm from Q(i), hence a positive rational number, whereas f has leading coefficient−1. Such a factorization is impossible.

Put a=lc(f) and take g monic with the roots having the first residue c; its conjugate has the remaining roots. Then the correct formulas are

    f=a*g*gbar,
    h=a*(c*g'*gbar+cbar*g*gbar').

At a root of g, the ratio h/f' is c; at a root of gbar it is cbar. The difference from h has degree below deg f and vanishes at every simple root, hence is zero. This proves the corrected formula. Equivalently normalize both f and h by a before applying the monic statement. The degree-one residue-field case h=c f' already retains the scalar. Main Theorem4.1 does not use the later lemma, and the explicit rational-coefficient classification can choose monic denominator factors. This is a normalization repair, not a main-theorem refutation.

## NF-C12-21 — The Jacobian trace proof has a reciprocal factorial

**Source.** Milne, Jacobian Varieties, author version12June2021, Lemma11.3 and proof of Proposition11.2, printed36–37; SHA36c3f09c7462dbbd4ae1f8b81a02bd9ff84f03c5a346351d7d5d78fc3f173486.

Lemma11.3 gives Tr(alpha)=g(Theta^(g−1).D_Theta(alpha))/(Theta^g). Since Theta^g=g!, the coefficient is1/(g−1)!. The subsequent proof multiplies by(g−1)! instead. For alpha=id and g=3, D_Theta(id)=2Theta, so the printed product gives2!*12=24. The preceding diagonal equality gives1−(2−2g)+1=6. Division gives12/2!=6 and restores agreement.

This is an intermediate normalization typo. The trace theorem and the independent formula #A(F_q)=deg(1−F_q)=P(1) are not refuted. The genus-two numerical example does not detect the typo because1!=1; the general proof and genus-three check do. Root and jacobian_finish independently checked the same statement and actually viewed the same source36–37; `continued_reading_20261205/c12_milne_factorial_independent_review.json` preserves that provenance. The writer now freshly read the full§11 and viewed36–37. No unrelated Milne statement or inaccessible book edition is certified.

## Resolved questions and limits that are not promoted to findings

Lam–Litt's local Frobenius lift setup in §4.1 is inherited coherently by its later construction; a smooth characteristic-zero spread supplies the local W2-lifts, and pulled-back zeta/h maps handle the Artin base changes. No new missing-lift counterexample is asserted. The difference between t*H0(T) and H0(Lt*T) remains a base-change caution; no concrete counterexample in the paper's specified moduli problem was established. Questions about twistor actions or singular coarse tangent spaces are not reported as refutations. Source-only theorem reporting and clearly named classical imports remain distinct from proof certification of every dependency.


## NF-C12-22 — Literal auxiliary Padé identity in FP v3 (new bounded source diagnosis)

**Status:** pending final independent C12/root review. This is a failure of one displayed auxiliary identity, not a counterexample to the effective Kronecker theorem, not a repaired effective bound, and not a novelty claim. The chapter retains only the exact-version source-claim status and the unclosed dependency; the countercalculation below is confined to this findings file and source-review evidence.

**Origin and source.** The issue was first supplied in the fresh independent source reading by `/root/audit_picard`, in `c_pcurvature_triviality/audit_picard_20261205/FP_LITERAL_PADE_DIAGNOSTIC_A.md` (SHA256 `279c4fe97b6bf67aefda62ee4880df22a00da4df1d2c1653ba8f966b2b726191`). I then reread and actually viewed FP v3 physical/printed page 11, recomputed the specialization by hand, and confirmed the rational identity exactly. My earlier whole33-page text reading had not detected it; that historical scope is preserved rather than relabelled as an earlier detection. Source: Fürnsinn–Pannier, arXiv:2510.00892v3, equations(4)–(5), https://arxiv.org/pdf/2510.00892v3, PDF SHA256 `88615bd48cbef066c6e842d02998c2b7715ab4e957d97c6cfa8543f55e54274d`,691775 bytes. The journal version has not been compared.

The source takes positive integers M,N and sigma=(2M+1)N+2M, and asserts that the sum of P_i(z)(1−z)^((i−1)A), for i=1,…,2M+1, begins with `(N!)^(2M+1) z^sigma/sigma!`. Its displayed coefficients are

`p_(i,h)=binom(N,h) / product_(j!=i) binom((j−i)A+N−h−1,N)`.

Set M=N=1, so sigma=5. The literal three polynomials are

- `P_1(z)=1/(2A²)+z/((A−1)(2A−1))`;
- `P_2(z)=−1/A²−z/((A−1)(A+1))`;
- `P_3(z)=1/(2A²)+z/((A+1)(2A+1))`.

All denominators are nonzero when A is irrational. Their constant coefficients sum to zero. The linear contribution from the three binomial powers is `sum_(i=1)^3 (i−1)A p_(i,0)=0`, whereas the sum of their three linear polynomial coefficients is

`3 / ((A²−1)(4A²−1))`.

At A=sqrt(31), this equals1/1230. The claimed right side begins with z^5/120 and therefore has zero linear coefficient. The displayed identity is false at these permitted positive integer parameters. Moreover R(w)=w²−31 is square-free over Q, has positive leading coefficient1, and splits modulo2,3,5 (roots1 modulo2; ±1 modulo3 and5), so the earlier small-prime splitting assumption for sigma5 is also satisfied. This is not a test at the much larger final parameter choices in Theorem1.2.

**Consequence and unresolved dependency.** Section4’s proof route depends on both high-order vanishing and its first nonzero coefficient to compare denominator and archimedean norm estimates. Its source citation to Jager ChapterIV, Theorem3.1.1 and equation3.1.9 does not by itself provide a corrected formula. That original has not been read in this pass, and neither the corrected expression nor the compatibility of a correction with the later numerical estimates is established here. Thus the displayed proof route is unclosed. The effective theorem may survive a corrected argument. No rejection of the normalized algorithm follows solely from this local identity defect.

**Evidence.** Picard’s exact script/output identities and original page image are bound in the separate independent report. The writer confirmation is `writer_recompletion_20261205/computations/FP_PADE_WRITER_CONFIRMATION.json`. The new writer page image is outside deliverables at `additional_sources/c12_restored_originals/source_views/fp_fresh_additional_p11.png`; its SHA is recorded in SOURCE_PAGE_VIEWS_FRESH.jsonl. The prior completed build/body and rows were preserved under `revisions/before_pade_dependency_disclosure_20261205/` before adding only the source-status/dependency sentence to the book.

## Editorial placement reconciliation: NF-C12-04 and NF-C12-22

2026-12-05, fresh C12 writer completion, /root/audit_coalgebras. At root direction implementing the user’s no-new-claims rule, the independently derived scalar-normalization critique and complete worked c=25,455,734! calculation are removed from the reference chapter. The full argument, exact theorem/normalization/good-prime conventions, admissibility of c=0 reductions, and non-refutation of the normalized algorithm remain in NF-C12-04 of the unchanged NEW_FINDINGS_C12.md. Its earlier statement proposing the example for the chapter is historical and is superseded solely as an editorial placement decision by this paragraph. The old chapter and all corresponding records/PDFs are preserved under c_pcurvature_triviality/revisions/before_scalar_diagnosis_removal_20261205/.

The final chapter records the source’s literal finite-prime theorem, Algorithm3’s normalized input, and the exact unclosed v3 equations(4)–(5),p11 dependency. It contains neither the scalar countercalculation nor the independently derived M=N=1 Padé countercalculation. The prior book result C-PCT:FACTORIAL-SCALAR-COUNTEREXAMPLE is removed from the current per-unit book ledger, without deleting its historical row or findings record. C-PCT:EFFECTIVE-NORMALIZATION is now an exact source-convention row rather than a newly proved source critique. No mathematical content or provenance of either findings argument is changed.

## Editorial placement reconciliation: NF-C12-05 and NF-C12-17

2026-12-05, root-directed final scope correction following Picard’s independent review. The explicit product-family/base-character counterexample from NF-C12-05 and the A1 reduced-field automorphism test from NF-C12-17 are removed from the reference chapter. Their complete arguments remain in the original findings sections; no mathematical or provenance content is deleted. The book retains the source-backed algebraic-isomonodromic/global-determinant hypotheses and EK Proposition4.6 Schur proof, and Barz’s completed nilpotent PD band, Proposition3.12/formula5.14, Remark5.5 and Warning1.9. The two corresponding book rows now record exact source conventions instead of independently derived diagnostic examples. The previous114 frozen payloads and both freeze records are preserved byte-for-byte under revisions/before_secondary_diagnostic_relocation_20261205/.

Two accompanying precision repairs are separate from these relocations. Actual LL headers and p41 main proof were reopened: construction is §§2.3–4.2,pp10–33; energy/main proof is §§5.1–6.3,pp33–41. The proper-smooth-curve block now explicitly assumes a noetherian characteristic-p base, matching the accepted trace/transpose proof home (c_cartier_trace_pairing.tex,382–385 and966–976). No general-base approximation is claimed; finite-field applications are unchanged.

## Exact-source locator reconciliation: NF-C12-13 through NF-C12-15

2026-12-05, /root/audit_coalgebras, after Picard's independent literal-source check. This append preserves the earlier historical notes above and corrects only their printed-page locators. The controlling Lam–Litt original is arXiv:2601.07933v1, PDF SHA256 `f62348a9e5d52c4bbfddaef301f507072241aacaf91eeb7d7bdd6277ff49e8a3`; physical and printed page numbers agree in these intervals. The writer reopened the exact source bytes, relevant page headings and statement paragraphs on pages13,14,19,25–27. This is a bounded locator reconciliation, not another full-paper reading or new page-image credit.

- **NF-C12-13:** Proposition3.1.4 is on printed14; Definition3.3.1 is on printed19. The Atiyah setup occupies printed13–14. The earlier `printed10 and14` and `convention on9–10` locators are superseded. The actual fresh image journal separately records views of pages9,10,13,14,19,24,26,31,32,34,40. In particular, its page14 observation identifies Proposition3.1.4 and its page19 observation identifies Definition3.3.1. The earlier phrase `page10/14 views` does not accurately locate both statements; the existing individual image receipts, without any added view credit, govern.
- **NF-C12-14:** Theorem2.4.1 is on printed13, with the relevant definitions in §§2.2–2.4 on printed9–13. The earlier `printed8–9` locator is superseded. The theorem's exact text and the zero-Chern diagnosis are unchanged.
- **NF-C12-15:** Section3.8 occupies printed25–27, beginning with Proposition3.8.1 on25 and ending with the comparison proof and Remark3.8.2 on27. The full Taylor sum is on26, as already recorded correctly. The earlier section range `printed24–26` is superseded by25–27. No argument, source-claim status or main-theorem conclusion changes.

No book body, bibliography or PDF changes arise from this reconciliation. The original statements and historical reading receipts remain unaltered; only the controlling locator interpretation is corrected here.


# Root independent acceptance of NF-C12-22

Reader: `/root`, GPT-6 Astra Pro. This is a distinct review of the diagnosis
originated by `/root/audit_picard` and separately confirmed by the C12 writer,
`/root/audit_coalgebras`. It is not a new whole-paper reading.

I read the complete diagnostic, its complete exact Python certificate and JSON,
the writer's confirmation, the full NF-C12-22 argument and its editorial
reconciliation. I reopened actual/printed page 11 of the exact FP v3 original
both as extracted text and as the actually displayed complete page image.
PDF: `additional_sources/c12_restored_originals/88615bd48cbef066c6e842d02998c2b7715ab4e957d97c6cfa8543f55e54274d_fp2510_00892v3.pdf`,
SHA256 `88615bd48cbef066c6e842d02998c2b7715ab4e957d97c6cfa8543f55e54274d`.
Image: `additional_sources/c12_restored_originals/audit_picard_views_20261205/FPv3-p011.png`,
SHA256 `24dfa877d5cef5c30cc5aaaa9d41e5c83a4d0c74390c72e9c7cb83448752d52e`.
This adds exactly one actual root source-page view, not a final chapter view.

## Independent algebra

For M=N=1 the source's sigma is 5. Its three constant coefficients are
1/(2A^2), -1/A^2, 1/(2A^2). Their sum vanishes, and the contribution to the
linear term from differentiating the binomial powers is
-A(-1/A^2)-2A(1/(2A^2))=0.

Take D=(A-1)(A+1)(2A-1)(2A+1). The three linear polynomial coefficients,
put over this common denominator, have numerator

(A+1)(2A+1) - (2A-1)(2A+1) + (A-1)(2A-1)
= (2A^2+3A+1) - (4A^2-1) + (2A^2-3A+1) = 3.

Thus their sum is 3/D. At A=sqrt(31), D=30*123=3690, so the literal left
side has coefficient 1/1230 in degree one. The literal right side begins
with z^5/120. All six denominators are nonzero. The irrational root's
annihilating polynomial w^2-31 is square-free in characteristic zero and
has positive leading coefficient one. Modulo 2 it is (w-1)^2; modulo 3
and 5 its roots are respectively 1,2 and 1,4. Hence the same page's
small-prime splitting assumption through sigma=5 is satisfied, including
its allowance of repeated modular roots. The much larger final choices
of M and N are not being tested by this bounded example.

The complete source image confirms the indices N-h-1 and lower binomial
entry N in equation (5), and the exponent sigma in (4). This is not an OCR
or transcription inference. I also executed the already-read exact script;
all mathematical output fields agree with the preserved certificate.

## Decision and exact limit

PASS for the failure of the literal auxiliary identity (4)–(5) at the
stated permitted parameters. This does not refute the effective Kronecker
theorem, prove a corrected formula, establish a replacement effective bound,
or determine the normalized algorithm's correctness. The cited Jager
original and the journal version have not been compared in this review.
The high-order-vanishing route and its downstream denominator/norm estimates
remain an explicitly unclosed dependency at this exact source version.
The complete calculation stays only in NEW_FINDINGS.md and its authored
evidence, while the book retains source-claim status and the dependency.

This record closes the independent-review condition for NF-C12-22. It does
not supersede the identities or scope of either earlier review.
