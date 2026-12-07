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


# O10: bounded source diagnoses in the operations and powers chapter

Consolidated by `/root` on 5 December 2026 UTC after actually reading the
complete writer arguments and the independent review. The arguments below
were authored by `/root/audit_picard`; their independent mathematical review
was performed by `/root/audit_coalgebras`. Root's consolidation creates no new
original-source reading or page-view credit. Exact source versions, locators,
proof boundaries and source hashes are retained in the complete arguments.

These four diagnoses are reserved for separate research. Neither the new
surjection-contraction calculation, the printing diagnoses, the Heegaard
sign reconciliation nor the Horel auxiliary counterexample is a new result
claimed by the book. Horel's particular strict-realization comparison remains
unclosed; neither Proposition 3.9 nor Theorem 5.4 is asserted to be refuted.
The finite-component argument and the separately checked classical inputs
retain their respective scopes. Known source corrections are distinguished
from newly derived observations in the unit's earlier precision register.

The source for the following complete arguments is
`work/book/unit_a10/NEW_FINDINGS_O10.md`, SHA256
`0023fbb0a95d61366c7c4b24d01a14f0b50e81765f9b4997bcd0fa3508e32b18`.
The local R-numbering is preserved to match its repair and audit history.

### R1. Complete local surjection-contraction argument

**Exact original.** McClure and Smith, *Multivariable cochain operations and little n-cubes*, arXiv `math/0106024v3`, printed/PDF p. 10, the proof of Theorem 2.15(c) following Proposition 2.26. Actual PDF: `additional_sources/operations_powers/primary/McClureSmith2003v3.pdf`, SHA256 `fe4c9fc7cf3ea883af6844f8c44dfcb1c9ec88e2a6bd9770708a916295402685`. The writer originally read the whole source, reopened the relevant definitions and proofs after restoration, actually viewed this exact p. 10, and reread its complete text for this relocation. The independent reviewer separately viewed the same original page. No later version or separate correction is asserted to have been examined.

Use the source's oriented normalized surjection complex `S(k)`. A generator is a surjective word on the labels `1,...,k`, and a word with adjacent equal labels is zero. The differential deletes one position with the source's orientation sign, discarding nonsurjective or degenerate results. Let `s` prepend a label 1, with a degenerate result zero. Let `iota:S(k-1)->S(k)` increase every old label and prepend 1. Define `r:S(k)->S(k-1)` to be zero if the old word has more than one occurrence of 1; otherwise delete its unique 1, wherever it occurs, and decrease all other labels. A newly degenerate result is again zero.

The correct identity is

\[
\partial s+s\partial=\mathrm{id}-\iota r.
\]

To check it, expand the two differential sums before passing to the normalized quotient. Deleting the newly prefixed position gives the original word with positive coefficient. For a deletion of an old position, the term obtained by deleting after prefixing is paired with the term obtained by prefixing after deleting. The two orientation exponents differ by one because the inserted position precedes that deletion; their contributions cancel. A degenerate term vanishes in both paired expressions. The sole possible unpaired old-position deletion is deletion of the old unique 1: that deletion is nonsurjective before prefixing and therefore absent from `s partial`, but is surjective after prefixing. Its remaining word is exactly `iota r` and its sign is negative. If the old word has several occurrences of 1 there is no such exception. The same calculation descends when prefixing itself is degenerate. This accounts for every summand and proves the identity in every degree.

The two printed defects are logically separate. For the degree-zero word `12`, both `s(12)` and its boundary vanish; yet `iota r(12)=12`. Thus the printed plus would give `2(12)` over the integral complex instead of zero. Changing that sign alone does not repair the printed restriction of `r` to a unique *initial* 1. For the word `21`, that restricted map would be zero, whereas

\[
s(21)=121,\qquad \partial(121)=21-12,\qquad s\partial(21)=0.
\]

Deleting a unique 1 in any position gives `r(21)=1` and `iota r(21)=12`, exactly the required right side. These tests do not rely on reduction modulo a prime.

The map `iota` is a chain map and is injective on the indicated basis. The displayed identity then implies that `iota r`, and hence `r`, is a chain map. Moreover `r iota=id`. Therefore the maps `r` and `iota` exhibit a chain-homotopy equivalence between `S(k)` and `S(k-1)`. Induction ends at `S(1)=Z` in degree zero, so the augmentation is a quasi-isomorphism and positive homology vanishes. This is the limited acyclicity conclusion; the unaugmented complex is not asserted to have zero degree-zero homology.

This diagnoses one displayed local proof. It does not refute the coherent-action theorem. The in-book all-arity action is supported by the independently read Barratt–Eccles resolution, Berger–Fresse §§1.3–1.5 and 2.2, and McClure–Smith's full differential and substitution proofs in §§6–8. The latter compatibility arguments and the two orientation conventions remain explained in the chapter without importing this new repair as a theorem.

### R2. Complete normalization and Adem-printing comparison

**Exact original.** Steenrod and Epstein, *Cohomology operations*, the actual 1962 printing, PDF `additional_sources/operations_powers/primary/SteenrodEpstein1962.pdf`, SHA256 `705c5b49eef4e828a1770607a641353b85c8216e62eafbcae0b409968fb0b296`. Operative printed locators: VII.5.4 and VII.6.1, p. 112; VII.6.4–6.6, pp. 113–114; VIII.1.6, p. 119; VIII.1.9, pp. 121–122; the earlier VI axiom list, p. 77. These original pages were textually read and actually viewed within the already recorded writer scope. The independent reviewer separately viewed pp. 77, 112, 113, 121 and 122. A separately listed later erratum remains unrecovered. The following comparison is strictly about these exact bytes, with no novelty or absence-of-later-correction assertion.

For odd `p`, let `m=(p-1)/2` and let `u` have degree `q`. The source's oriented interval and product calculation gives

\[
D_{(p-1)q}u=a_q u,\qquad
a_q=(-1)^{m q(q+1)/2}(m!)^q.
\]

Consequently normalization to `P^0=id` requires multiplying this scalar by its inverse. More generally the source proofs use

\[
P^i u=(-1)^{i+m q(q+1)/2}(m!)^{-q}
 D_{(q-2i)(p-1)}u.
\]

The factorial is invertible because every factor is strictly smaller than `p`. Wilson's identity gives `(m!)^2=(-1)^{m+1}`, which verifies the top-power scalar; the tensor-product comparison verifies Cartan. These are standard sourced formulas and remain in the book at their existing classical home. The new diagnosis concerns only their mismatch with the positive factorial exponent printed in VII.6.1.

For the explicit literal test take `p=5`, `m=2`, `q=1` and a nonzero degree-one class `u` on the circle. The exponent `m q(q+1)/2` is even, so VII.5.4 gives `D_4 u=2u`. Multiplying by the printed `2` gives `4u`, which is not `u` in `F_5`. Multiplying by the inverse `2^{-1}=3` gives `6u=u`. Equivalently the erroneous scalar relative to the identity is `(m!)^{2q}=(-1)^{(m+1)q}`; the chosen example makes it minus one. The contradiction concerns the displayed definition, not the construction of the normalized powers.

The second issue is the range of the mixed odd-primary Adem formula. The proof of VIII.1.9 works for `a<=p b`, whereas the earlier axiom list prints the narrower `a<=b`. In the source proof's variables, put `k=a` and `c=b`. The first binomial sum can survive only when `p r<=k<=p c`, hence `r<=c`. The second sum can survive only when `p r<k<=p c`, hence `r<c`. The sentence on p. 122 reverses this last inequality; the ensuing displayed binomial expression and final formula use the correct direction. At the boundary `a=p b`, the term `r=b` in the first sum is allowed and the second sum still has `r<b`. Thus the proof supports the stated wider range, including equality. The new printing comparison and inequality diagnosis are findings-only; the standard relation with range `a<=p b` and its original proof mechanism remain in the chapter.

### R3. Complete Heegaard orientation/sign reconciliation

**Exact original.** Conway, Friedl and Herrmann, *Linking forms revisited*, author PDF dated 26 February 2018, `additional_sources/operations_powers/primary/ConwayFriedlHerrmann2016.pdf`, SHA256 `16b074956dd5341fec3adf9b9ce1dd3d79f9dabdb8d3b056f1c310f9b08b12f6`. Locators: Proposition 1.2, p. 2; Theorem 1.3, p. 3; §3.1/Lemma 3.1, p. 10; Proposition 3.4, p. 13; Theorem 3.5 and equations (3.5)–(3.8), p. 14. The full mathematical original and its operative proof were read historically, and the critical pages were actually viewed; the writer reread pp. 10, 13 and 14 for this relocation. The independent reviewer separately read the complete mathematical text and viewed pp. 2, 3, 10, 13 and 14. No journal-version comparison is claimed.

Write the gluing matrix as `R=[[A,B],[C,D]]` and the surface intersection matrix as `J=[[0,I],[-I,0]]`. For orientation-reversing gluing, `R^t J R=-J`. Hence

\[
R^{-1}=-J^{-1}R^{\mathsf t}J
=\begin{pmatrix}-D^{\mathsf t}&B^{\mathsf t}\\
C^{\mathsf t}&-A^{\mathsf t}\end{pmatrix}.
\]

The source's Lemma 3.1 uses the symplectic inverse instead. The extra global minus does not alter the relation subgroup `B^t Z^g`, and the off-diagonal relation `A B^t=B A^t` still holds. If `B` is invertible over `Q`, this relation says that `M=B^{-1}A` is symmetric.

The rational bounding-chain argument of Proposition 3.4 gives `theta(i_* Phi(v))=-Psi(Mv)`. In the source's stated convention, evaluation of Poincare duality is minus the surface intersection form. Directly from `J`,

\[
Q(\Psi(u),\Phi(w))=(0,u)^{\mathsf t}J(w,0)=-u^{\mathsf t}w.
\]

Combining these conventions, without inserting an additional sign into this matrix evaluation, gives

\[
\begin{aligned}
\lambda(i_*\Phi(v),i_*\Phi(w))
 &=-\operatorname{ev}\operatorname{PD}(\Psi(Mv))(\Phi(w))\\
 &=Q(\Psi(Mv),\Phi(w))\\
 &=-(Mv)^{\mathsf t}w=-v^{\mathsf t}B^{-1}Aw.
\end{aligned}
\]

This agrees with the source's stated Theorem 1.3 and its lens formula `-q/p`. The local inconsistencies are the unrestricted symplectic inverse for an orientation-reversing map, the orientation-preserving label in Theorem 3.5's formulation, the positive target written at the start of its proof, and the extra minus in its equation (3.8). The preceding calculation explains exactly which signs reconcile the intermediate discussion with the theorem. It does not refute the theorem or replace the bounding-chain construction with an unsupported convention choice.

For the in-book application, a homotopy equivalence of `L(5,1)` and `L(5,2)` would multiply a torsion generator by a unit `u` and the fundamental class by a sign `epsilon`. Naturality of the linking pairing would therefore require `2=epsilon u^2 mod 5`. The nonzero squares are `1,4`, and their negatives form the same set, which excludes 2. Thus the obstruction permits both global orientation signs. The standard linking theorem, its rational-chain proof mechanism and this signed-square example remain in the book; the newly derived intermediary-printing diagnosis remains only here.

### R5. Horel's universal Reedy-cofibrancy sentence and the exact remaining input

**Provenance and original.** Independent reviewer `/root/audit_coalgebras` first isolated this bounded issue during his actual complete operative reading. The writer `/root/audit_picard` then independently reread the exact current-author PDF pp. 5–10 and actually displayed p. 8. The original is `additional_sources/operations_powers/primary/HorelBinomialCurrent.pdf`, SHA256 `46fa06050815f7958c530fdb23fc81f1f9a1e8fee04044687fc7e8e272551c5e`. Theorem 3.1 and its projective-model proof begin on p. 5 and end on p. 6; Proposition 3.9 and its complete proof are on p. 8. This diagnosis is confined to those actual author-version bytes. It does not assert a comparison with an unread journal printing or with an unread later correction.

The source transports the projective model structure along Dold–Kan from nonnegative cochain complexes to cosimplicial abelian groups. Weak equivalences are quasi-isomorphisms and fibrations are degreewise epimorphisms. The proof of Proposition 3.9 concludes that ordinary enriched geometric realization is already derived because every simplicial diagram in this category is Reedy cofibrant. That last universal sentence fails in this model structure.

Here is the complete counterexample to the sentence. For an abelian group `M`, let `D^1(M)` be the nonnegative cochain complex with `M` in degrees 1 and 2, identity differential between them and zero elsewhere. The quotient map

\[
D^1(\mathbb Z)\longrightarrow D^1(\mathbb Z/2)
\]

is a degreewise epimorphism and a quasi-isomorphism, since both complexes are acyclic. It is therefore a trivial fibration in the stated model structure. Were `D^1(Z/2)` cofibrant, the square whose top map is `0 -> D^1(Z)` and whose bottom map is the identity of `D^1(Z/2)` would admit a lift. Such a lift would contain a homomorphism `Z/2 -> Z` whose composite with reduction modulo 2 is the identity. Every homomorphism `Z/2 -> Z` is zero: if `a` is the image of the residue class of 1, then `2a=0` in the torsion-free group `Z`, so `a=0`. A section is impossible. Thus this disk is not cofibrant.

Apply the inverse Dold–Kan equivalence `Gamma` and put `A=Gamma D^1(Z/2)`. Consider the constant simplicial diagram with value `A`, all its faces and degeneracies being identities. Its degree-zero latching object is the initial object `0`, so Reedy cofibrancy would require `0 -> A` to be a cofibration. The preceding lifting square excludes that. No calculation of higher latching objects is necessary. This is a counterexample to the claimed universal Reedy-cofibrancy property, not to Proposition 3.9 or to the main recognition theorem.

**What the additive total-complex argument does establish.** Let `C_p^q` be a simplicial diagram of nonnegative cochain complexes, with simplicial degree `p` and cochain degree `q`. Normalize in the simplicial direction and write `N_p C^q` for the resulting double complex. Its direct-sum total complex has degree `q-p`, not `q+p`:

\[
T^n=\bigoplus_{q-p=n}N_p C^q.
\]

If the vertical differential is `d_v` and the normalized horizontal differential is `delta`, one possible cochain convention is `d_T=d_v+(-1)^q delta` on an element of bidegree `(p,q)`. The simplicial and cochain structures commute; the sign makes the two cross terms cancel.

Suppose a map of such diagrams is a quasi-isomorphism at every simplicial level. Simplicial normalization is a direct-summand construction in the abelian category of cochain complexes. More explicitly, the Dold–Kan decomposition of level `m` is a finite direct sum of normalized levels indexed by surjections `[m] -> [j]`. Induction on `m`, or the corresponding split projection, therefore shows that the map on each normalized column is a quasi-isomorphism. Filter `T` by columns with `p <= m`. The horizontal differential lowers `p`, so these are subcomplexes. The quotient of consecutive filtration levels is the `m`th normalized column shifted in degree. Induction using the long exact cohomology sequence proves that the map of every finite filtration stage is a quasi-isomorphism. Every element of the direct sum lies in a finite stage; filtered colimits of abelian groups are exact, so passage to the union proves the same for `T`.

The good nonnegative cochain truncation has degree-zero term `T^0 / im(d:T^{-1}->T^0)`, zero terms below zero and the unchanged positive terms. Its nonnegative cohomology is that of `T`, so it also preserves the quasi-isomorphism just proved. This establishes the homotopy invariance of this explicit truncated total-complex construction. It does **not**, on its own, identify that construction with the particular strict enriched realization used in the source's Proposition 3.9.

The writer made one bounded primary-source lookup to check whether a ready original proof closed that exact comparison. Daniel Dugger's current author manuscript, *A primer on homotopy colimits*, retrieved from `https://pages.uoregon.edu/ddugger/hocolim.pdf`, has 109 pages, SHA256 `ee8f8c125bc2e1bc4d84beb68afce452bf58b8bf3eca5c4878c84247bb30320c`. The complete text of pp. 90–94 was actually read. Proposition 19.12 on p. 93 states the correctly truncated direct-sum-total model for homotopy colimits of nonpositively graded chain complexes. It gives no proof there and does not identify Horel's particular strict enriched realization on arbitrary noncofibrant objects. Therefore that source statement is not credited as closing the missing comparison. The historical numbering 16.12 in older search results is not silently applied to the actual current 19.12. No Dugger image view or whole-manuscript reading is claimed.

**Disposition.** The binomial recognition theorem remains a published/source-reported assertion with this exact additional unclosed realization input. Its original proof, the numerical-polynomial and bar arguments, and its named Eilenberg–Moore/bar–cobar foundations were actually read at their recorded scope; the separate foundational proofs are not newly credited. The A3.3 use of this recognition theorem carries the same boundary, while the writer's finite-component idempotent argument and the separate Mandell assertion keep their own checked scopes. The chapter adds only a neutral named-input qualification. The explicit noncofibrancy counterexample, the diagnosis of the proof sentence and the conditional total-complex argument remain only in this findings record. No new result ID, theorem-refutation claim or in-book research repair is introduced.

The complete 59-view pre-qualification candidate is preserved under `revisions/before_horel_scope_qualification_20261205/`; those views are historical after the six-line body addition. The final writer freeze must follow new builds and an actual complete final page pass. `HOREL_REALIZATION_REVIEW.json` records the exact extra source scope and the single newly displayed original page separately from the earlier 80 source-view receipts.


## Consolidation closure: final chapter and review identities

The future-build instruction at the end of the historical writer argument
above has since been satisfied. The final 2,128-line chapter has SHA256
`2798195f95358b6e86fd20375a35470cdd0c9a00103405321aa4145cd56bdf5e`.
The independent reviewer actually viewed all 29 ordinary and 30 historical
final pages. The ordinary PDF has SHA256
`06890ec76f6689c2bca7e9e0ac8952cc11024205941c8309a1e49b3918ca394a`,
and the historical PDF has SHA256
`744ba12d5179177b3c6ed30c2bc280786d03713929a15d32331cac7e165bd893`.
This closes the chapter's build/page gate at this revision, without changing
the mathematical source limits stated above. The independent report,
`work/book/unit_a10/audit_c_20261205/REPORT.md`, has SHA256
`ef17a3d85f331ad46794fb3841d6bf3cd4648149a336af9151d34a05b6b53344`.

## Complete independent findings review

The following is the independent reviewer's authored note, preserved in full
from `work/book/unit_a10/audit_c_20261205/NEW_FINDINGS_O10_AUDIT_C.md`,
SHA256 `c3e92d3f28612381aea805985011d44bd22ddb7a0cd4fc5c76931830fe37811c`.

# Bounded independent source-proof finding: Horel's Reedy-cofibrancy sentence

Author and reviewer provenance: `/root/audit_coalgebras`, GPT-6 Astra Pro. This is an independent finding recorded during the O10 original-source audit on 5 December 2026. It is not a new book result, a change to the writer's frozen packet, or an assertion that the recognition theorem is false. No canonical finding identifier is assigned here.

## Exact original and actual reading

The original is Geoffroy Horel, *Binomial rings and homotopy theory*, current author PDF, `additional_sources/operations_powers/primary/HorelBinomialCurrent.pdf`, SHA256 `46fa06050815f7958c530fdb23fc81f1f9a1e8fee04044687fc7e8e272551c5e`. The model is specified in Theorem 3.1 and Remark 3.2, printed pp. 5–6. The sentence at issue is the last sentence of the proof of Proposition 3.9, printed p. 8. The complete current-author original was read earlier in this audit; the actual text interval 230–380 was reopened and printed p. 8 was actually displayed on 5 December. The first attempt to display that page exceeded the available output context and receives no view credit. The separate successful image display, and only that display, supports the new page receipt.

Theorem 3.1 uses the projective model structure on nonnegative cochain complexes, transported through Dold–Kan, with quasi-isomorphisms as weak equivalences and degreewise epimorphisms as fibrations. In Proposition 3.9 the assertion that every simplicial diagram in this model category is Reedy cofibrant is too strong.

## Complete counterexample to the auxiliary sentence

For an abelian group M, let D^1(M) be the nonnegative cochain complex with M in degrees 1 and 2, identity differential between these two degrees, and zero elsewhere. The reduction map

    p : D^1(Z) -> D^1(Z/2)

is degreewise surjective, and both complexes are acyclic. Thus p is an acyclic fibration in the model specified in Theorem 3.1.

Suppose that D^1(Z/2) were cofibrant. The square whose left map is 0 -> D^1(Z/2), right map is p, lower map is the identity of D^1(Z/2), and upper map is zero would have a lift. In degree 1 this lift would be a group homomorphism Z/2 -> Z splitting reduction modulo 2. No such homomorphism exists: every map from Z/2 to the torsion-free group Z is zero. Therefore D^1(Z/2) is not cofibrant.

Transport the complex to the cosimplicial abelian group A = Gamma D^1(Z/2). The Dold–Kan equivalence transports the lifting obstruction. Consider the constant simplicial diagram with value A. Its Reedy latching object in simplicial degree zero is the initial object, so its degree-zero latching map is 0 -> A. That map is not a cofibration. The constant diagram is therefore not Reedy cofibrant.

The use of the disk in positive cohomological degrees is deliberate. No claim about the cofibrancy of a cochain complex concentrated only in degree zero is needed.

## What the calculation does and does not decide

This calculation disproves the universal Reedy-cofibrancy sentence in the stated model. It is not a counterexample to Proposition 3.9's assertion about homotopy colimits, to Proposition 3.10, or to Theorem 5.4. Ordinary additive geometric realization can have stronger homotopy-invariance properties than this proof sentence establishes. A total-complex or an alternative-model argument is a possible way to supply the intended missing justification, but no such repair is certified by this note alone.

The O10 chapter does not reproduce the false Reedy-cofibrancy sentence. Its account of the binomial recognition theorem retains the exact original theorem and its Num, Eilenberg–Mac Lane, and bar-conservativity dependencies. This new explicit counterexample remains exclusively in this findings file. Its effect on the proof-reading certification must be resolved as a bounded proof-dependency judgment; it must not be converted into a new in-book research result or a blanket rejection of binomial recognition.

The exact issue and the limited conclusion have been sent to the writer and root for an independent bounded check. Their eventual response, if any, will be appended with its own provenance rather than silently altering this original note.

## Append-only disposition after independent writer check

The writer independently confirmed the disk/latching counterexample, and root authorized a neutral named-input qualification. The full conditional normalized-total-complex argument and its unclosed strict-realization comparison are now recorded in the writer’s NEW_FINDINGS_O10.md, R5; I independently read that complete argument and checked it. I also read the exact current Dugger original pp. 91–93, including Proposition 19.12, as a bounded statement/context check. That result does not close the required comparison. The revised chapter therefore retains Horel recognition as source-reported at this explicit input boundary. Neither the proposition nor the recognition theorem is declared refuted. The six-line addition, changed rows and preserved earlier candidates are independently documented in REPAIR_DELTA_REVIEW_C.md. Final PDF and freeze gates remain separate.


# BT: bounded Fontaine auxiliary-lemma diagnosis

The complete writer argument and independent review follow. Root actually read the identified original pages and the entire independent report before consolidation. This adds no book result and makes no claim that the classification theorem is false.

# BT findings reserved for separate research

These are bounded observations made while preparing the exposition. They
are not new results claimed by the monograph. The source version, argument,
independent check and precise limit of each diagnosis are retained here.

## NF-BT-01. The Artinian scope of Fontaine's auxiliary Fitting lemma

Writer: `/root`, GPT-6 Astra Pro. Independent reviewer:
`/root/jacobian_finish`. Date: 5 December 2026 UTC. Status: independently
accepted at the exact auxiliary-lemma scope stated below.

### Source, definitions and actual reading

Fontaine, J.-M. (1977). *Groupes p-divisibles sur les corps locaux*.
Astérisque, 47–48. The original PDF is
https://www.numdam.org/item/AST_1977__47-48__1_0.pdf , SHA256
`72f60fd449eb18610d105d807e7cd21b596b7035fa99ae0743b1775f266202c8`.
The relevant locators are I.3.4, printed p. 27; II.4.5, printed p. 93;
III.1.7 and Proposition 1.3, printed p. 130; and Lemma 1.4, printed p. 131.
Printed page n is physical page n+3 in this PDF.

Root actually viewed and read all these original pages, as well as the
complete classification and finite-duality argument on pp. 125–161 and
the covector-topology construction on pp. 90–95. The independent reviewer
actually viewed fourteen original pages, including the ring relations
on p. 82 and the precise definitions on pp. 27 and 93. Its complete
report is `FONTAINE_ARTINIAN_INDEPENDENT_REVIEW.md`, SHA256
`1ee9b47c6c36d50ea260a625ca7c065c74ffd20c9119bf1d50cce5af41fe8976`.
That independent task did not claim to read the rest of the classification
proof. Its image receipt and root's own view receipt keep the two scopes
separate.

The source explicitly distinguishes an Artinian module from a module
of finite length. A pro-Artinian module has Artinian discrete quotients
by its open submodules; a profinite module has finite-length quotients.
For an A[F]-pro-Artinian Dieudonné module, the underlying topological
A-module must be pro-Artinian and the open F-stable submodules must form
a basis at zero. The definition does not impose p-separatedness or
finite length. Lemma 1.4 is stated for an A[F]-module Artinian over A.
It claims the decomposition into the intersection of the images of
F^n and the locally F-nilpotent part. Proposition 1.3 extends this
decomposition to the stated pro-Artinian category.

### The complete counterexample

Choose k=F_p, so A=W(k)=Z_p and its Witt Frobenius sigma is the identity.
Let

\[
 M=\mathbb Q_p/\mathbb Z_p,\qquad F(m)=pm,\qquad V(m)=m,
\]

with the discrete topology. The relations
Fa=sigma(a)F, aV=Vsigma(a), and FV=VF=p hold. Thus M is an actual
left Dieudonné module, as well as an A[F]-module.

Every A-submodule of M is either M or one of the finite cyclic layers
M[p^n]=p^{-n}Z_p/Z_p. Indeed, an element of order p^n generates that
whole layer. If orders in a submodule are unbounded, it contains every
layer and is M; if they are bounded, choose a maximal order and the
submodule is the corresponding layer. A descending chain therefore
either remains at M or enters a finite-length layer and stabilizes.
Consequently M is Artinian. The ascending chain M[p^n] is strictly
increasing, so M does not have finite length.

The topology satisfies the source conventions. The discrete module is
separated and complete. Each element is annihilated by p^n for some n,
so the p-adic A-action is continuous at that element; F and V are
continuous. If one also equips D with its p-adic topology, p^nD
annihilates an element killed by p^n, giving the same joint-continuity
check. Every quotient by an open A-submodule is Artinian. The zero
submodule is open and F-stable, so the required basis of open
A[F]-submodules exists. Thus the example belongs to the stated
A[F]-pro-Artinian category. It is not profinite in the source's sense,
because the quotient by its open zero submodule has infinite length.

Multiplication by p on Q_p/Z_p is surjective. Hence

\[
 F^nM=M\quad(n\geq0),\qquad
 M^{\mathrm{et}}:=\bigcap_{n\geq0}F^nM=M.
\]

Every element has finite p-power order, and therefore

\[
 M^{\mathrm c}:=\bigcup_{n\geq0}\ker(F^n)=M.
\]

Both alleged direct-sum factors are the same nonzero module. Their
intersection is M, so the asserted direct-sum decomposition fails.
In the discrete topology, local F-nilpotence is exactly convergence
F^n m→0 for each m. Under III.1.7 this module is therefore both étale
and connected. The uniqueness assertion of the broad Proposition 1.3
also fails: both assignments (M,0) and (0,M) have the stated étale and
connected properties.

The precise failed step in the displayed proof is the passage from
stabilization of the descending image chain to identification of the
locally nilpotent part with one fixed kernel. Here the images stabilize
immediately, but ker(F^n)=M[p^n] never stabilizes. Artinianity supplies
the former chain condition and does not supply the latter.

### The valid finite-length and profinite scopes

For a finite-length A-module, choose n large enough that both the image
and kernel chains have stabilized. Then

\[
 M=\ker(F^n)\oplus\operatorname{im}(F^n).
\]

For completeness, if x is any element, stabilization of the image
gives y with F^{2n}y=F^n x. Thus x−F^n y is in ker(F^n). If an element
F^n y also belongs to ker(F^n), then y belongs to ker(F^{2n}), which
equals ker(F^n), and the element is zero. This proves both the sum and
its directness. Semilinearity causes no problem: sigma is an
automorphism, all kernels and images are A-submodules, and the
Frobenius twist preserves length. F is invertible on the stabilized
image and nilpotent on the stabilized kernel.

The decomposition is functorial for maps commuting with F. For an
A[F]-profinite module, apply it to the open F-stable finite-length
quotients. The two projection systems are compatible, so their inverse
limits split the original complete module. On the first limit F has
the compatible inverses from the finite quotients. On the second,
F^n x tends to zero because it eventually vanishes in every fixed
finite-length quotient. The exponent may depend on that quotient;
there is no uniform nilpotence assertion for the entire limit.
Commutation of V with F preserves the resulting summands where the
Dieudonné action is present. This is the finite-length/profinite scope
in which the Fitting argument used by the classification is valid.

### Exact disposition

The example disproves the literal Artinian Lemma 1.4 and the associated
broad pro-Artinian assertion of Proposition 1.3 in the identified PDF.
It does not disprove the main classification theorem, whose module
category on pp. 126–127 is A[F]-profinite and whose constructed modules
are p-separated. In the counterexample p^nM=M for every n, so its
p-adic intersection is nonzero and it is outside that category.
The actual covector decomposition of II.4.1 is proved there by its own
coordinate calculation; this diagnosis does not declare it false.
No assessment of every later use of the broad auxiliary proposition,
or of later errata and priority, is made here.

The book will state the established finite-length Fitting decomposition
and its profinite application with their hypotheses. The source
criticism, counterexample and this full bounded repair argument remain
in the separate findings record and its independent-review evidence.


## Complete independent review of NF-BT-01

The following independently authored note is preserved in full; its original-page reading scope belongs to that reviewer.

# Independent bounded review: Fontaine’s Artinian Fitting statement

Reviewer: `/root/jacobian_finish`. Decision: **ACCEPT the narrow source diagnosis**. This is a findings-only review requested by root, not an amendment to the chapter or a certification of the full classification theorem.

## Actual source and reading

Fontaine, *Groupes p-divisibles sur les corps locaux*, Astérisque 47–48 (1977), `additional_sources/bt_finite_dieudonne/Fontaine1977.pdf`. The accompanying receipt binds the actual PDF and every image viewed. I actually viewed printed pages 24–29, 82, 93–94, 125–127 and 130–131 (14 pages). In addition, the local PDF text extraction was displayed and read for printed pages 82–85, 88–91 and 93–94; that supplementary extraction was used to locate the convention, not to claim image reading of the additional pages. I have not independently read the rest of the original classification proof for this bounded task.

The decisive statements are:

- I.3.4, printed p. 27: a pro-Artinian module has Artinian discrete quotients by open submodules; a profinite module has finite-length such quotients. These are explicitly different conditions. Finite modules are separately required to have finite length.
- II.4.5, printed p. 93: an `A[F]`-pro-Artinian Dieudonné module is a topological Dieudonné module, pro-Artinian over `A`, with a basis at zero consisting of open `A[F]`-submodules. There is no additional finite-length or p-separated condition in this definition.
- III, printed p. 125: `k` is perfect, `A=W(k)`, and the Dieudonné ring has the usual relations. The relation display on printed p. 82 is `Fa=σ(a)F`, `aV=Vσ(a)` and `FV=VF=p`.
- III.1.7 and Proposition 1.3, printed p. 130: étale means `FM=M`; connected means that `F^n m` tends to zero for every `m`. The proposition is explicitly stated for `A[F]`-pro-Artinian modules.
- Lemma 1.4, printed p. 131: `M` is an `A[F]`-module Artinian as an `A`-module, and the claimed direct-sum factors are `intersection F^n M` and the locally F-nilpotent elements. Its proof uses stabilization of the images to assert stabilization of the kernels.
- III.1.2–1.4, printed pp. 126–127, treats the main classification in the narrower `A[F]`-profinite category; the construction on p. 126 also records p-separatedness of the modules arising from p-groups.

## Verification of the proposed example

Take `k=F_p`, hence `A=Z_p` and `σ=id`. Set

\[
 M=\mathbb Q_p/\mathbb Z_p,
 \qquad F(m)=pm,\qquad V(m)=m,
\]

and give `M` its discrete topology. Both semilinear relations reduce to ordinary linearity, and `FV=VF=p`. Thus this is an actual left Dieudonné module as well as an `A[F]`-module.

It is Artinian over `A`. Indeed, if a submodule contains elements of unbounded p-power order, it contains every subgroup `M[p^n]` and is all of `M`. Otherwise it is a subgroup of the cyclic module `M[p^n]` for some `n`, hence is one of the finite cyclic layers. A descending chain either stays at `M` or enters one finite-length layer and then stabilizes. The ascending chain of these layers does not stabilize, so `M` is not finite length.

The topological conventions do not exclude this module. It is separated and complete for its discrete topology. The action of the p-adically topologized Dieudonné ring is continuous: an element of order dividing `p^n` is annihilated by `p^n D_k`, and its singleton is an open neighbourhood in `M`. Every quotient by an open `A`-submodule is Artinian, as a quotient of an Artinian module. Finally, the zero submodule is open and `A[F]`-stable, so the required basis of open `A[F]`-submodules exists. In fact the same observation makes it `D_k`-pro-Artinian. It is not profinite in Fontaine’s sense because its quotient by the open zero submodule is not finite length.

Multiplication by `p` on `M` is surjective. Consequently

\[
 F^nM=M\quad\hbox{for all }n,
 \qquad\bigcap_{n\geq0}F^nM=M.
\]

Every element is killed by a power of `p`, so

\[
 \bigcup_{n\geq0}\ker F^n=M.
\]

The two alleged direct-sum factors therefore coincide with the same nonzero module. Their intersection is not zero. This contradicts the direct-sum assertion in the literal Artinian scope of Lemma 1.4. In the discrete topology local nilpotence also means `F^n m→0`, so the same module is both étale and connected under III.1.7. Thus the broad uniqueness/direct-sum assertion of Proposition 1.3 has the same counterexample. The two decompositions `M=M⊕0=0⊕M` already contradict uniqueness of the indicated étale and connected factors.

The exact gap in the displayed proof is the sentence identifying the locally nilpotent part with `ker F^m` solely from stabilization of `F^nM`. In this example the images stabilize from the beginning, while the kernels form the strictly increasing sequence `M[p^n]`. Artinianity controls the descending image chain; it does not control that ascending kernel chain.

## Established narrower repair and scope boundary

For an `A`-module of finite length the Fitting argument is valid. Choose an exponent at which both the image and kernel chains have stabilized. The restriction of `F` to the stabilized image is surjective; finite length and invariance of length under the Frobenius twist make it injective. The stabilized kernel and image then intersect trivially and sum to the module. Equivalently, the standard elementary Fitting proof applies to the semilinear endomorphism because the automorphism of `A` preserves lengths. This gives the required natural decomposition on each finite-length quotient.

For an `A[F]`-profinite module, apply that decomposition to its open `F`-stable finite-length quotients. The summands are functorial under the transition maps; taking their inverse limits gives the étale and topologically F-nilpotent parts. The limit projections provide an actual direct-sum decomposition. This is the appropriate finite-length/profinite scope of the stated argument.

The example is also not p-separated: `p^nM=M` for every `n`. It therefore supplies no counterexample to the p-separated or profinite main classification. Nor have I checked every downstream occurrence of the broad auxiliary proposition. The certified conclusion is exactly the failure of the literal Artinian Lemma 1.4 and the corresponding broadly stated Proposition 1.3, together with the valid finite-length/profinite repair just explained. Root should keep this diagnosis in the separate findings record and retain the precise finite-length hypotheses wherever the chapter invokes Fitting decomposition.


---

# BT finite Dieudonné: bounded graded-cohomology finding

The following complete root argument and complete independent review are retained at their exact stated scopes. No book theorem or canonical ledger has been changed by this consolidation.

# NF-BT-02 — Fontaine I.10.5: graded cohomology and graded cochains

Author of this bounded check: `/root`, GPT-6 Astra Pro. Date: 5 December
2026 UTC. The finding concerns the literal notation in one auxiliary
proposition. It is not a claim to have disproved the finite Dieudonné
classification, nor a priority or errata-history claim.

## Exact source and scope

Fontaine, J.-M. (1977). *Groupes p-divisibles sur les corps locaux*.
Astérisque, 47–48, Chapter I §10.5, printed pp. 68–69. Original PDF:
https://www.numdam.org/item/AST_1977__47-48__1_0.pdf ; SHA256
`72f60fd449eb18610d105d807e7cd21b596b7035fa99ae0743b1775f266202c8`.
Printed page n is physical page n+3. Root actually read both original
images in the continuous I.3–III.5 reading, and subsequently read the
PDF-extracted text of p. 68 to settle the exact definition. The original
defines H_r^n as the degree-r associated-graded part of H_0^n, whereas
the proof on p. 69 compares the associated graded cochain complexes.

For a general filtered complex, these two constructions need not agree.
Here that distinction already changes the degree-one assertion in the
finite-dimensional case. No infinite-variable or completion subtlety is
needed. In particular, the example below satisfies the printed coordinate
condition nu>=2, regardless of whether that lower bound was intended.

## An admissible finite connected group

Let k=F_p, for any prime p, and let G=mu_(p²). Its coordinate Hopf algebra is

\[
B=k[t]/(t^{p^2}-1)=k[u]/(u^{p^2}),\qquad u=t-1,
\]

\[
\Delta(t)=t\otimes t,
\qquad
\Delta(u)=u\otimes1+1\otimes u+u\otimes u.
\]

The equality of the two algebra presentations follows from
(t−1)^(p²)=t^(p²)−1 in characteristic p. B is an Artinian local algebra,
so G is a finite connected group and therefore a connected formal group
in the source's sense. The elementary presentation is
k[[X]]/(X^(p²)), with the sole coordinate exponent nu=2. All tensor
products and closed ideals in this finite example are ordinary finite
ones; no competing topological convention removes it.

## Actual first cohomology vanishes

The action in I.10 is trivial. Thus a degree-one Hochschild cocycle is
a primitive function f in B, and there are no degree-one coboundaries.
Equivalently, I.10.2 identifies H_0^1 with homomorphisms from G to the
completed additive group.

Write f=sum_(j=0)^(p²−1) a_j t^j. The elements t^j are a k-basis even
though t^(p²)−1 is inseparable. Hence the t^i tensor t^j form a basis
of B tensor B. If f is primitive, then

\[
\sum_j a_j t^j\otimes t^j
=\sum_j a_j(t^j\otimes1+1\otimes t^j).
\]

For every j>0, the coefficient of t^j tensor t^j is a_j on the left
and zero on the right, so a_j=0. The coefficient of 1 tensor 1 then
gives a_0=2a_0, hence a_0=0 in every characteristic, including two.
There are consequently no nonzero primitives. Any nilpotence condition
on a map into a completion at zero would only further restrict this
already zero space. Therefore

\[
H_0^1(G,\widehat{\mathbb G}_a)=0,
\qquad
\operatorname{gr}^{p}H_0^1(G,\widehat{\mathbb G}_a)=0.
\]

The literal degree-one assertion of Proposition 10.5(ii), however,
predicts a basis element x^(p^t) when nu>t. Taking t=1 and r=p gives
the nonzero predicted class u^p, since 2>1. This contradicts the
source's preceding definition as associated graded of actual cohomology.

## The associated graded cochain calculation

Filter the cochains by total degree in the augmentation ideal. The
extra term u tensor u in the coproduct has degree two, so the induced
graded coproduct is primitive on the class of u. Its p-th power is
also primitive in the graded algebra. Since p<p², u^p is nonzero, and
there are no positive-weight boundaries from C^0. Thus u^p does define
a nonzero element of

\[
H^1(\operatorname{gr}_{p} C^\bullet(G,\widehat{\mathbb G}_a)).
\]

In the original cochain complex, with the source's boundary convention,

\[
\delta(u^p)=1\otimes u^p-\Delta(u^p)+u^p\otimes1
=-u^p\otimes u^p\ne0.
\]

The defect has degree 2p. It disappears on the associated graded
piece of degree p but does not disappear from the original complex.
The primitive-basis argument above proves that no higher-degree
correction can produce a nonzero actual degree-one cocycle. This is
the explicit obstruction to replacing cohomology of the associated
graded complex by associated graded of cohomology in this statement.

## Bounded repair and consequences

The computation in the proof on p. 69 is a calculation of the graded
cochain complex. A formulation in terms of that complex correctly
distinguishes its leading cocycles from actual liftable cocycles.
Identifying its output with graded actual cohomology would require a
separate lifting or degeneration argument, which the example prevents
in this generality.

This finding refutes only the literal associated-cohomology degree-one
formulation. It does not independently certify all degree-two clauses
for arbitrary infinite-dimensional groups. The later construction of
primitive covectors in Chapter III §4 studies leading cochain defects
and corrects them degree by degree, with an additional Verschiebung
argument at p-power degrees. It can use the graded cochain calculation
without asserting that every graded class lifts to an actual cocycle.
No failure of that classification theorem follows from the present
counterexample. The exposition will formulate the needed graded
cochain statement directly, keeping this source criticism exclusively
in the findings document.

## Independent review

`/root/jacobian_finish` independently read the exact definition, proposition
and proof, inspected the two original pages, and recomputed the primitive
and graded-cochain arguments. Its complete report is
`FONTAINE_GRADED_INDEPENDENT_REVIEW.md`, SHA256
`68f4e2a00d5b5c4c6634c62c1803ac75dac2eb40b45bd1c2fe2f7ed206953a3c`.
Root actually read that report in full before consolidation. The review
accepts precisely this degree-one diagnosis and expressly does not
certify every degree-two clause or all later III.4 applications.


## Complete independent report for NF-BT-02

# Fontaine I.10.5: associated cohomology versus cohomology of the associated complex

Reviewer: `/root/jacobian_finish`. Date: 2026-12-05. Decision: **ACCEPT the bounded degree-one diagnosis**. This is a separate findings-only review. It neither changes the prior Artinian-Fitting review nor certifies or rejects the classification theorem.

## Original and actual reading

Original: `additional_sources/bt_finite_dieudonne/Fontaine1977.pdf`, SHA256 `72f60fd449eb18610d105d807e7cd21b596b7035fa99ae0743b1775f266202c8`. Printed page n is physical PDF page n+3.

I actually read the PDF-extracted text of printed61–62,64–70, including the definition of Hochschild cochains and trivial action in I.10.2, the identification of H_0^1 with formal-group homomorphisms, the cochain description in I.10.4, all of I.10.5 and its proof, and the leading-degree correction in I.10.7. I additionally actually displayed and read both original images `Fontaine1977_rendered/printed_68.png` and `printed_69.png` in full. Only these two pages receive new original-image credit here. Their exact byte identities are in the accompanying JSON.

Printed68 explicitly defines H_r^n as the degree-r component of the associated graded of H_0^n(G,G_a-hat); it does not define it as H^n(gr_r C•). Printed69's proof instead constructs and compares the associated graded **complexes**, using the linear part of the coproduct. The literal degree-one assertion of10.5(ii) says that at r=p^t, the classes x_i^(p^t) with nu(i)>t form a basis. This distinction is material in the following example, which satisfies even the printed nu(i)>=2 condition.

## The finite connected example

Take k=F_p and G=mu_(p²). Its affine algebra and coproduct are

\[
B=k[t]/(t^{p^2}-1)=k[u]/u^{p^2},\qquad u=t-1,
\qquad\Delta(t)=t\otimes t,
\]

\[
\Delta(u)=u\otimes1+1\otimes u+u\otimes u.
\]

This is a commutative finite connected k-group scheme, hence an admissible connected formal group in the cited setup. Its affine algebra is Artinian local, all closures/completed tensor products in this example agree with the finite-dimensional ones, and the presentation is k[[X]]/(X^(p²)), with nu=2. Thus the example is not excluded by a completion or topology convention.

Under I.10.2, H_0^1(G,G_a-hat)=Hom(G,G_a-hat). A degree-one cocycle is a primitive element f of B; there are no degree-one coboundaries because the action is trivial. Write

\[
f=\sum_{j=0}^{p^2-1}a_jt^j.
\]

The t^i tensor t^j form a basis of B tensor B, even in characteristic p. Comparing the coefficient of t^j tensor t^j in Delta(f)=f tensor1+1tensor f for j>0 gives a_j=0. Comparing the coefficient of 1tensor1 then gives a_0=2a_0, hence a_0=0 in every characteristic. Thus f=0. Any additional nilpotence condition for a map into the formal additive group only reduces this already zero set. Therefore

\[
H_0^1(G,\widehat{\mathbb G}_a)=0,
\qquad \operatorname{gr}^p H_0^1(G,\widehat{\mathbb G}_a)=0.
\]

But the displayed10.5(ii), with r=p and t=1, predicts the basis element u^p because nu=2>1. That contradicts the preceding calculation under the source's literal definition on68.

## What the associated complex does compute

The maximal-ideal filtration makes the linearized coproduct of gr B additive. In degree p the element u^p is nonzero, because p<p², and its associated-graded differential is zero:

\[
(u\otimes1+1\otimes u)^p=u^p\otimes1+1\otimes u^p.
\]

There are no positive-degree boundaries from C^0. Consequently u^p does give a nonzero element of H^1(gr_p C•), exactly as the degree-one part of the proof on69 calculates. In the original complex its differential has the nonzero higher-degree term

\[
\delta(u^p)=-u^p\otimes u^p.
\]

This has total degree2p and is nonzero for every prime p, since each factor u^p is nonzero in B. The group-like-basis argument proves that no higher-order correction can turn this leading term into an actual nonzero primitive. Passing to the associated graded complex has therefore lost a genuine obstruction to lifting a cocycle. There is no general identification gr H^1(C•)=H^1(gr C•).

## Exact conclusion and repair boundary

The proposed distinction is correct and the example disproves the literal **degree-one associated-cohomology reading** of10.5(ii). The bounded repair is to identify the displayed leading-degree computation with the cohomology of the associated graded cochain complex, before making a separate assertion about lifting cocycles or degeneracy. In this review I independently computed that repaired degree-one assertion for the example; I have not independently proved every degree-two clause of10.5 for arbitrary infinite-dimensional formal groups.

The later leading-defect procedure can use an associated-complex cocycle and a homogeneous correction without asserting that every such class lifts to full cohomology. The text of I.10.7 on70 is of that form. I have not read or certified all later III.4 applications in this bounded review. Accordingly this report makes **no claim against the main Dieudonne classification**, no blanket declaration that the later argument fails, and no chapter or canonical-ledger edit. Any novelty assessment and consolidation into NEW_FINDINGS belong to root's separate review.


# O11: bounded scalar-linearity finding, independently reviewed

Consolidated after the complete root O11 audit. This is an external-source diagnosis kept outside the monograph. The following complete writer argument and separate independent report retain their authorship and exact version limits. Root additionally read both arguments, actual Carlson pages1–13 and the operative Borger–Wieland twisted-bialgebra passages, and reconstructed the quadratic-field represented comonad and intrinsic noncentral-scalar obstruction. No canonical book result is created, no counterexample over Q is claimed, and no corrected full classification theorem is asserted.

# Working findings from O11 — not part of the reference chapter

Author: GPT-6 Astra Pro, `/root/audit_coalgebras`, inherited effort.
This file follows the project rule that a newly derived diagnosis of an external source is kept outside the monograph. It records no priority claim. The first diagnosis below has the bounded independent source-level review recorded in the closing addendum; it is not a new accepted book result or a whole-unit audit.

## NF-O11-01. Ordinary versus twisted scalar linearity in Carlson v1

### Exact source and bounded reading

Magnus Carlson, *Classification of plethories in characteristic zero*, arXiv:1701.01314v1, submitted 5 January 2017, printed date 6 January 2017. The exact supplied public original is `additional_sources/operations_analyzers/Carlson2017v1.pdf`, SHA256 `c2d8072dfc88be96b2c72f9ab8d6634cb772a0c142afdc4e2199a46dc03bd5ff`, 200,616 bytes. All actual pages 1–13 were read; pages 7, 12, 13 were actually displayed. Positive-characteristic Section 5 was not read beyond its opening and is not diagnosed here. Imported Milnor–Moore, Brion and Milne proofs are not independently certified.

Theorem 1.1 on page 2 and Theorem 4.4 on page 13 state linearity over every field of characteristic zero. Definition 4.1 on page 11 takes an ordinary cocommutative k-bialgebra, forms its symmetric algebra, and uses its multiplication A tensor_k A→A. The bottom of page 12 attributes an ordinary cocommutative k-bialgebra structure on all additive primitives to Borger–Wieland. The proof on page 13 applies that assertion.

The actual Borger–Wieland source uses a **twisted** k-bialgebra: *Plethystic algebra*, §§9.1–9.2 and Proposition 10.3, author PDF pp. 24–26, SHA256 `34c86caee99d7491948574d8176de9fc4c2aa0d48745c1cc3a7e057cfdc28b03`; supplied original TeX `source/library/BorgerWieland2005/lambda.tex`, actual lines 2218–2306 and 2329–2460 read, all operative proofs included. The tensor-injectivity hypotheses hold over a field. Their §1.13, p. 9, allows base change only with a specified plethory action on the new scalars; §2.7(1) gives group-action plethories. Both were actually read. Thus scalar twisting is allowed by the very plethory definition Carlson adopts.

### Explicit example

Let k=Q(a), with a²=2, and let σ be its involution σ(a)=−a. Put P=k[x,y]. On this polynomial ring define θ by

\[
\theta(c)=\sigma(c),\quad \theta(x)=y,\quad \theta(y)=x.
\]

It is a semilinear ring automorphism with θ²=1. Define substitution by

\[
F\circ G=F(G,\theta G),\qquad e=x.
\]

This is additive and multiplicative in F and fixes constant coefficients. The identity θ(F∘G)=(θF)∘G follows by applying σ to coefficients and swapping the two variables. It gives

\[
(F\circ G)\circ H
 =F(G(H,\theta H),(\theta G)(H,\theta H))
 =F\circ(G\circ H).
\]

Both unit identities follow from θ(x)=y. Constants are exactly k, since composing with zero sends F to F(0,0).

Give x and y primitive coaddition and group-like comultiplication:

\[
\Delta^+x=x\otimes1+1\otimes x,
\quad\Delta^+y=y\otimes1+1\otimes y,
\qquad\Delta^\times x=x\otimes x,
\quad\Delta^\times y=y\otimes y.
\]

The additive counit sends both variables to 0, the multiplicative counit sends both to 1, additive inverse sends both to their negatives, and β(c) evaluates (x,y) at (c,σ(c)). The represented functor is

\[
W(R)=R\times R,
\]

with componentwise ring operations and scalar map c↦(c,σ(c)). This is a k-algebra functor: a k-algebra map R→S preserves the images of both c and σ(c). The counit is the first projection. Its comultiplication is

\[
(r,s)\longmapsto ((r,s),(s,r))\in W(W(R)).
\]

This is a k-algebra map: the image of scalar c in the target is precisely ((c,σ(c)),(σ(c),c)). The two counit identities and coassociativity are the coordinate identities for the two-element group. Thus W is a represented comonad and P is a genuine k-plethory in the Borger–Wieland convention. The resulting plethystic multiplication is the substitution displayed above. Equivalently, this is base change of the ordinary two-element-group action plethory along its nontrivial action on k.

### The obstruction is intrinsic

In characteristic zero, the additive primitives of this P are exactly kx⊕ky. Indeed an additive polynomial F has F(2x,2y)=2F(x,y); its homogeneous components of degree d≠1 vanish because 2^d−2 is nonzero (and its constant component also vanishes). Conversely x and y are primitive.

Their multiplication is substitution. Scalars in that multiplication are the elements c e=cx. We have

\[
y\circ(cx)=\sigma(c)y,\qquad (cx)\circ y=cy.
\]

At c=a these are −ay and ay, which differ. Hence the scalar image is not central and the multiplication of primitives is not a k-bilinear map A tensor_k A→A. It is not an ordinary k-bialgebra multiplication.

This also rules out any plethory isomorphism to the free plethory S(B) on an ordinary cocommutative k-bialgebra B. The additive primitives of the symmetric Hopf algebra S(B) are B itself in characteristic zero: the same finite-polynomial homogeneous-degree argument applies after choosing a basis for each finite set of variables involved. Its composition multiplication is the ordinary multiplication of B, in which k is central. A plethory isomorphism preserves primitives, composition, the substitution identity and all scalars ce. It cannot identify a noncentral scalar action with a central one.

### Scope and possible correction

The literal ordinary-bialgebra assertion over **every** characteristic-zero field has this counterexample. The example is already over a quadratic number field. It does not refute a suitably **twisted** linearization statement and does not refute the assertion over Q, where this scalar-twisting obstruction is absent. No corrected full classification theorem is proved here. A possible additional hypothesis would require all additive operations to be k-linear in the inner input, but sufficiency for an unrestricted classification is not asserted without its own proof.

The reference chapter does not rely on Carlson's classification and does not contain this counterexample or an external-source refutation. Its FIELD entry records the source screen and the separate pending diagnosis. Independent review was requested from `/root/audit_picard`; acceptance has not yet been received at the time of writing this first version.

## Previously supplied manuscript diagnoses

The nonunital coaddition obstruction, finite 64-element analyzer, faithful field criterion and binomial/polynomial-law distinction are already proved in the supplied SA20 B.006/B.007/B.010/B.011 and SA09 A3.5 sources. They are not new findings of this chapter. Their complete operative arguments are explained in the book at those source locators.

## Independent-review addendum, 5 December 2026 UTC

The pending-review wording in the first version is preserved byte-for-byte under `revisions/before_carlson_independent_metadata_20261205/NEW_FINDINGS.md`, SHA256 `e5345b1334a5e0d9833117ef1e649d0abca58de3fe27a7b9e6ba460f4b78dcdc`. It describes the status when that argument was first written.

`/root/audit_picard` subsequently read all Carlson v1 pages 1–13 and the exact operative Borger–Wieland TeX ranges independently, actually viewed Carlson pages 9, 11, 12 and 13, and reconstructed both the represented comonad and the intrinsic obstruction to any ordinary-bialgebra symmetric presentation. The complete report is `independent_picard_carlson/REPORT.md`, SHA256 `617f2a2affbabe908f848df0422db6d322a11c6e1ad5c5bf8dc81fa378758499`. Its source-image identities and precise reading bounds are in the adjacent `SOURCE_VIEWS.json` and `REVIEW_MANIFEST.json`.

I have read the entire independent report and its manifest. Its decision is PASS for this exact v1 diagnosis only. It gives no whole-O11 acceptance, no counterexample over Q, no rejection of a twisted classification and no corrected full classification theorem. The argument remains findings-only, with no new chapter theorem, canonical result or changed source premise. No view by the independent reviewer is relabelled as a new writer view.


## Complete separate independent report for NF-O11-01

# Independent bounded review of NF-O11-01

Reviewer: `/root/audit_picard`, GPT-6 Astra Pro. Review date: 5 December 2026.

## Decision and boundary

**PASS for the bounded diagnosis in Carlson arXiv:1701.01314v1:** the literal classification by ordinary cocommutative k-bialgebras over every characteristic-zero field is incompatible with the adopted plethory definition. The explicit quadratic-field example is a genuine represented comonad, and scalar noncentrality prevents any isomorphism to the symmetric plethory of an ordinary k-bialgebra. This is a source-version-specific finding, not an audit of O11, not a rejection of a twisted classification, and not a counterexample over Q. No corrected full classification theorem is established here.

The reviewed writer finding was `deliverables/work/book/unit_a11/NEW_FINDINGS.md`, SHA256 `e5345b1334a5e0d9833117ef1e649d0abca58de3fe27a7b9e6ba460f4b78dcdc`. I read its entire NF-O11-01 statement and argument, including the represented-comonad construction and the intrinsic obstruction. No writer or canonical file was modified by this review.

## Actual independent source scope

1. Carlson, *Classification of plethories in characteristic zero*, arXiv:1701.01314v1, submitted 5 January 2017; displayed manuscript date 6 January 2017. Original PDF: `additional_sources/operations_analyzers/Carlson2017v1.pdf`, SHA256 `c2d8072dfc88be96b2c72f9ab8d6634cb772a0c142afdc4e2199a46dc03bd5ff`, 200,616 bytes. I independently read the actual text of every page 1–13. The operative passages are Theorem 1.1, p. 2; the biring/plethory definitions, pp. 8–10; Definition 4.1, p. 11; the assertion about primitives at the bottom of p. 12; and Theorem 4.4 with its full presented proof and Corollary 4.3, p. 13. I actually viewed page images 9, 11, 12 and 13, and confirmed that the ordinary tensor-product multiplication, field scope, and primitive assertion are printed in the original. Section 5 was not read beyond its opening on p. 13. Imported Milnor–Moore, Brion and Milne proofs are not certified by this bounded review.
2. Borger–Wieland, *Plethystic algebra*, supplied original TeX `source/library/BorgerWieland2005/lambda.tex`, SHA256 `f3cf8a5e8b1c0e4cba65d5b035e4e070d2793f682cdc6f830268f16db2a7dca5`. I independently read actual lines 927–951 (base change and the necessary action on new scalars), 1076–1092 (group-action plethories), 2218–2306 (twisted bialgebra definitions and operations), and 2329–2460 (the complete operative primitive/bialgebra propositions, proofs and flatness discussion). This is TeX reading credit only; no Borger–Wieland PDF images were viewed by me. The source explicitly uses the twisted category, and its relevant tensor-injectivity conditions hold over a field.

The initial attempt to display Carlson pages 9 and 11 was truncated before any image appeared. It has no image credit. The four receipts accompanying this report refer only to the subsequent successful displays, each of which was actually inspected.

## Independent reconstruction of the example

Let k=Q(a), a²=2, and let sigma be the involution with sigma(a)=-a. For every k-algebra R define W(R)=R×R with componentwise ring operations and structure map c↦(c,sigma(c)). A k-algebra map h induces W(h)=h×h. The functor is represented by P=k[x,y], since a k-algebra homomorphism P→R is specified by two arbitrary elements of R.

The counit is epsilon_R(r,s)=r. Define delta_R(r,s)=((r,s),(s,r)). The target W(W(R)) has the scalar image ((c,sigma(c)),(sigma(c),c)); hence delta_R is a k-algebra homomorphism. Both counit equations give (r,s). For coassociativity, both composites send (r,s) to

    (((r,s),(s,r)),((s,r),(r,s))).

Thus this is an actual represented comonad on k-algebras, within the definitions read in Carlson and Borger–Wieland. This verifies the plethory structure without relying only on a group-action slogan.

The biring structure on P has x and y primitive for addition and group-like for multiplication, additive counit 0, multiplicative counit 1, and beta(c) given by evaluation at (c,sigma(c)). If theta is the semilinear polynomial automorphism theta(c)=sigma(c), theta(x)=y, theta(y)=x, the associated substitution is

    F circle G = F(G, theta(G)),     e=x.

Its associativity follows directly from theta(F circle G)=(theta F) circle G and theta²=1. Both unit equations follow from theta(x)=y. This independently checks the writer's explicit composition formula as well as the represented-comonad construction.

## Why no ordinary-bialgebra presentation can exist

The additive primitives of k[x,y] are exactly kx⊕ky. For a primitive polynomial F, evaluation of the primitive identity at equal arguments gives F(2x,2y)=2F(x,y). In characteristic zero every homogeneous component except degree one vanishes. Conversely every linear form is primitive.

On these primitives composition satisfies

    y circle (c x) = sigma(c)y,       (c x) circle y = c y.

At c=a these are -ay and ay, so the distinguished scalar element a e is noncentral. The composition multiplication therefore cannot descend to an ordinary k-bilinear multiplication A tensor_k A→A.

This does not merely show that the displayed coordinates are inconvenient. If B is any ordinary cocommutative k-bialgebra, the additive primitives of the symmetric Hopf algebra S(B) are B: each polynomial uses finitely many basis elements, and the same homogeneous-degree argument applies. Composition of primitives in S(B) is the ordinary multiplication of B; all elements c·1_B are central. A plethory isomorphism preserves primitive elements, substitution, the substitution unit and the scalar elements c e. It would therefore preserve the centrality property just contradicted above. Consequently P is not isomorphic to S(B) for any such ordinary B.

The precise failure in the cited argument is the replacement of the twisted primitive algebra by an ordinary k-bialgebra at the bottom of p. 12, used in Theorem 4.4 on p. 13. The original Borger–Wieland formulation allows exactly the semilinear scalar behavior exhibited here. I do not infer a failure of their result, a failure over Q, or the sufficiency of any proposed replacement hypothesis.

## Disposition

Retain the full diagnosis in NEW_FINDINGS only. The O11 reference chapter does not need it as a theorem premise. This review adds a separate independent source/proof check and four actual original-page views; it gives no whole-section acceptance, no reading credit for uninspected references or Section 5, and no additional canonical theorem.


---

# Consolidated BT/Unit5 restricted-power placement finding

This is a rediscovery of the existing Unit5 calculation, consolidated here
without a new book-result claim. The following complete argument and
independent bounded report were actually read by root. The required Unit5
placement amendment remains pending and is tracked in continuation state.

# NF-BT-03 — Restricted powers in the added vector-group paragraph of SGA3 VIIA

Status: writer's complete bounded argument; independent review pending.
Author of this check: `/root`, 2026-12-05. This is a source-scope finding only.
It is not a theorem or result claimed by the book and is not an objection to
the height-one equivalence.

## Exact source and scope

The source is the official 13 October 2024 edition of SGA3, Expose VIIA,
`Exp7A-13oct24.pdf`, physical49, printed491, §7.2.3, the vector-group
paragraph marked as an editorial addition by footnote67. Exact PDF SHA256:
`d46db8c79d0385643b6eed4b96900613248375f9b73b4202478a4f57fd3e8522`.
The reader has read §§5–7 in full and viewed this actual page, not merely
its extracted text. No claim is made here about an unseen 2011 printing or
an author's other versions. The checked one-page errata dated13October2024
does not address this passage.

For a restricted Lie algebra L and the augmentation ideal J of U_p(L), the
passage asserts an exact sequence with kernel [L,L] for L→J/J². It then
identifies restricted Lie maps from L to a vector group with linear maps
from L/[L,L]. Those displayed assertions omit the restricted p-power
relations, even though the target p-operation is explicitly zero in the
preceding sentence. The preceding sentence also says that a functional
vanishes on J/J², where its ensuing formula requires vanishing on J²;
that wording issue is separate from the substantive missing relations.

## Complete rank-one check

Let k=F_p, let L=kx have zero bracket, and give it the restricted operation
x^[p]=x. This is a restricted Lie algebra: the bracket and adjoint
identities are automatic, and (a x)^[p]=a^p x=a x over F_p.

By the definition of the restricted enveloping algebra,

    U_p(L)=k[X]/(X^p−X),       epsilon(X)=0.

Its augmentation ideal J is generated by the image of X. Since p≥2 and
X=X^p in U_p(L), we have X∈J²; hence J⊆J². The reverse inclusion is an
ideal identity, so J=J² and J/J²=0. On the other hand [L,L]=0, so
L/[L,L]=L≅k is nonzero. The asserted exact sequence and the identification
of these two quotients therefore fail in this example.

Equivalently, let the target be the one-dimensional additive restricted
Lie algebra k with zero p-operation. A restricted map f:L→k must obey
f(x)=f(x^[p])=f(x)^[p]=0, so there is only the zero map. The ordinary
linear maps L/[L,L]→k form k. Thus the middle equality in the printed
equation(2) also fails, independently of the wording about J/J².

The group associated to L is mu_p. This identification is not needed for
the contradiction: the calculation occurs entirely in the explicitly
defined finite algebra. It agrees with the source's examples in §6.4.1
and XVII PropositionB.2.1(ii), where the canonical basis has p-operation
equal to itself.

## Correct limited algebraic calculation

Put K=[L,L]+span_k{x^[p]:x∈L}. Every bracket maps to zero in J/J² because
it becomes a difference of products, and every x^[p] maps to x^p, which
is in J². Hence L→J/J² factors through L/K.

To prove that the induced map is an isomorphism, let Q=L/K and consider
the augmented square-zero algebra k⊕Q. Its ideal Q has zero products,
zero commutators, and zero p-th powers. The quotient map L→Q is therefore
a restricted Lie map into the underlying restricted Lie algebra of
k⊕Q. The universal property of U_p(L) extends it uniquely to an augmented
algebra map U_p(L)→k⊕Q. It kills J² and induces J/J²→Q.
The composite L/K→J/J²→Q is the identity. Conversely J/J² is generated
by the image of L, because U_p(L) is generated as an algebra by L, and
all products of at least two augmentation generators vanish modulo J².
The other composite is therefore the identity as well. Thus

    J/J² ≅ L / ([L,L]+span_k{x^[p]:x∈L}).

In the rank-one example the p-power span is all of L, giving the computed
zero quotient. With this quotient, the vector-group Hom calculation has
the required restricted-power condition. This is a limited algebraic
repair of the displayed calculation, not a new proof of every functorial
statement of the source.

## Boundary of the conclusion

Theorem7.2(i), for group-scheme targets, is proved earlier in §§7.2.1–7.2.2
using actions, derivations, and right translations. The height-one
classification in7.4 uses that case and the PBW/cotangent construction.
Neither relies on the erroneous equality in this later vector-group
paragraph. The book will use those established constructions with their
stated hypotheses; it will not include this counterexample, this source
criticism, or an in-book claimed new correction.

## Independent review and provenance reconciliation

The complete argument and the actual printed491 image were independently
checked by `/root/audit_picard`; the bounded verdict is PASS, with no
whole-source reading claim. Root then read that complete report, including
its provenance append. Canonical reconciliation identified the same
calculation at the already accepted Unit5 row `HEIGHT1:INDECOMPOSABLES`.
This is a rediscovery of that earlier calculation, not a new theorem or
a second result home. Its complete argument is consolidated in the global
findings file. A controlled Unit5 placement repair is queued to remove
the source-correction paragraph from book prose and retire its book-result
use while preserving the actual earlier audit history. The established
`HEIGHT1:EQUIVALENCE`, `HEIGHT1:RESTRICTED_PBW`, and `HEIGHT1:ALPHA_MU`
homes remain valid and will be reused by finite Dieudonne and Tate–Brauer.


## Complete independent bounded review

# Independent bounded review of NF-BT-03

Reviewer: `/root/audit_picard`, 2026-12-05. This is a new, narrow review, not an independent audit of the finite-Dieudonne unit or of all of SGA3 VIIA.

## Actual source scope

I read the complete authored `NEW_FINDINGS_BT_SGA3.md` and actually displayed and read the original-page image `additional_sources/bt_finite_dieudonne/sga3_views_root/VIIA_2024_p49.png`. It is physical page 49, printed page 491, of the 13 October 2024 VIIA text. The image literally contains the asserted exact sequence with kernel `[L,L]` and equation (2) identifying restricted morphisms with ordinary linear maps out of `L/[L,L]`. Footnote 67 marks this paragraph as an editorial addition. This review does not extend the version claim to an unseen printing or to the original seminar text.

## Independent calculation

Take `k=F_p` and the one-dimensional abelian restricted Lie algebra `L=kx`, with `x^[p]=x`. The restricted enveloping algebra is the augmented algebra `U=k[X]/(X^p-X)`, with augmentation sending `X` to zero. Its augmentation ideal is `J=(X)`. Since `p>=2`, the equation `X=X^p` places its generator in `J^2`. Thus `J=J^2` and `J/J^2=0`. The ordinary commutator quotient is instead `L/[L,L]=L`, of dimension one. This directly contradicts the displayed quotient identification at this exact source scope.

A restricted homomorphism to a vector group with zero restricted power must send `x` to zero: `f(x)=f(x^[p])=f(x)^[p]=0`. In contrast every scalar gives an ordinary linear functional on `L/[L,L]`. This verifies the failure of the middle equality in (2) without using any group-scheme classification.

The proposed limited replacement is correct over a field. Set `K=[L,L]+span_k{x^[p]:x in L}`. The map to `J/J^2` kills brackets and restricted powers, and is surjective because `U` is generated by `L`. The quotient map `L -> L/K`, viewed in the square-zero augmented algebra `k direct-sum (L/K)`, is a restricted Lie map: both the commutator and the target restricted power vanish. The universal property of `U` therefore gives an inverse map `J/J^2 -> L/K`. On the generating image of `L` both composites are the identity. Consequently `J/J^2` is canonically `L/K`. This proves the stated replacement and accounts for both kinds of relations; it does not require the field to be perfect.

## Judgment and limits

PASS for the bounded source diagnosis and this limited algebraic correction. It is not a counterexample to the height-one equivalence. I have not read the complete actions/derivations proof of Theorem 7.2(i) in this narrow review and therefore do not claim a new independent audit of that dependency boundary. The explicit counterexample and replacement belong only in the findings records; no in-book source criticism or theorem status is changed by this receipt.

## Subsequent provenance reconciliation

After this receipt was written, root identified the accepted `HEIGHT1:INDECOMPOSABLES` calculation in Unit 5. Accordingly the source issue is a rediscovery, not new mathematical content or a new result home. My actual page view and independent verification remain as recorded. The preceding receipt binds the original report bytes; this append is preserved separately in the amendment receipt. The existing accepted height-one theorem homes, rather than a duplicate finite-Dieudonne theorem, will govern reuse.


---

# Independently checked bounded source-proof observations from O12

Reader and author of these observations: `/root`, GPT-6 Astra Pro, inherited effort. Status: mathematical arguments independently checked by /root/audit_coalgebras on5December2026; complete independent review in work/book/unit_a12/independent_root_extension_coalgebras/FINDINGS_REVIEW_C.md, bound by its frozen audit manifest. These observations are excluded from the book. They do not assert priority, a refutation of the cited theorems, or an assessment of the article beyond the specified proof steps.

Source: Bhargava, M. (1997). P-orderings and polynomial functions on arbitrary subsets of Dedekind rings. *Journal für die reine und angewandte Mathematik, 490*, 101–127. https://doi.org/10.1515/crll.1997.490.101. Original GDZ scan at https://gdz.p.sub.uni-goettingen.de/download/pdf/PPN243919689_0490/LOG_0009.pdf, SHA256 `b31c1e5b7a5a90d13954aa7c42c71d42c147faa1cdb06a5295adf68a65a1b1cc`. The relevant original pages were actually viewed.

## O12-NF-BHARGAVA-INDEX: the count in the proof of Lemma 3

Locator: printed page 106, physical PDF page 7, proof of Lemma 3. The proof relates the unit value of the kth P-sequence ideal to the existence of k elements in distinct residue classes. The product defining that ideal contains k differences from the kth selected element, so the needed count is k+1 elements, including that element.

For an explicit check, take the Dedekind domain Z, prime ideal P=(2), subset X={0,2}, and k=1<|X|. A set of one element with distinct residues exists vacuously. Either P-ordering starts with 0 and then 2, or with 2 and then 0. In both cases the first nonempty difference product is ±2 and ν_1(X,P)=(2), not the unit ideal. Thus the printed count cannot be the claimed equivalent condition.

The corrected equivalence is that ν_k(X,P)=D precisely when X has at least k+1 distinct residue classes modulo P. If those classes exist, the greedy construction can select a representative from a new class at each of its first k+1 stages, so every relevant difference is a unit at P. Conversely a unit difference product at stage k forces all k preceding differences from the selected kth element to be nonzero modulo P; the preceding greedy stages have likewise used distinct classes until they are exhausted. Equivalently, after all residue classes have occurred, every further product has a factor in P, and before that happens its minimum valuation is zero.

The finite-prime conclusion of Lemma 3 survives the correction: choose k+1 distinct elements of X. Outside the finite set of prime ideals dividing their finitely many nonzero pairwise differences, their residues are all distinct, and ν_k(X,P) is the unit ideal. This is a correction of a count inside a proof, not a counterexample to Lemma 3.

## O12-NF-BHARGAVA-PRIMITIVE: a primitive denominator presentation need not exist

Locator: printed page 117, physical PDF page 18, converse proof of Theorem 12. The proof writes an integer-valued polynomial as (c_k T^k+...+c_0)/d with coefficient/denominator ideal (c_0,...,c_k,d)=D. That normalization is valid over a PID, but need not be available over a Dedekind domain with a nontrivial ideal class.

Let s=√−5, let D=Z[s], and let I=(2,1+s). This is the full ring of integers of Q(√−5), hence a Dedekind domain. The quotient D/I is F_2: reducing 2 to zero and s to −1 respects s²+5=0 and has exactly two residue classes. Thus the ideal norm of I is 2. If I were principal, I=(a+bs) with a,b integers, its norm would be a²+5b²=2. There are no such integers: b≠0 gives a²+5b²≥5, and b=0 would require a²=2. Hence I is not principal.

Put x=(1+s)/2 and take the infinite subset X=I of D. The polynomial F(T)=xT belongs to Int(X,D), since its values on the ideal generators are

    x·2=1+s,          x(1+s)=−2+s,

both in D; D-linearity then gives xI⊂D. Moreover

    D+xD = (1/2)(2,1+s) = I/2,

which is a nonprincipal fractional ideal: multiplying a principal generator by 2 would make I principal.

Suppose the indicated primitive presentation existed for this degree-one polynomial. Coefficient comparison in the fraction field would give F(T)=(cT+c_0)/d with c_0=0, c/d=x and (c,d)=D. It would follow that

    D+xD = d^(-1)(dD+cD) = d^(-1)D,

a principal fractional ideal, contradicting the preceding calculation. Therefore this F admits no presentation with the required unit coefficient/denominator ideal.

This counterexample is only to that normalization step. It does not refute the leading-coefficient fractional-ideal statement of Theorem 12. A local argument at each nonzero prime works over DVRs and avoids the unavailable global primitive representation. The book's operative use is precisely the DVR/PID Newton-basis specialization, so neither of these observations changes its proved basis calculation. Any broader corrected proof or publication claim must await the separate review.


Acceptance note: the independent review confirms precisely the corrected residue-class count and the failure of the unrestricted primitive-denominator proof step. It certifies no broader replacement proof, priority, or theorem refutation. The frozen original provisional note remains unchanged.


## O13-NF-HM-FINITE-TOWER — finite Witt kernels and the special-fiber limit

Status: independently checked bounded diagnosis and separate special-fiber repair. The author is /root/jacobian_finish; /root independently read the whole candidate, the exact HM and Toën source scopes and six original pages. The full independent report is work/research_b/hm_tower_independent_20261205/REPORT_ROOT.md, SHA256 bd10f6d8267b60a3158eb29ce3acf547b826993384cb4b2eade91cdce87a3a36. The historical candidate below is preserved verbatim, including its original pending-review wording; this overlay supplies the later acceptance. It does not refute the affineness or synthetic theorem, does not close the relative flatness/affine-stack imports, and is excluded from the book. O13 keeps the three dependent HM statements source-reported. No priority claim is made.

### Preserved complete candidate argument

# Findings-only independent source check: the finite Witt-kernel tower

Reviewer: `/root/jacobian_finish`. Status: independently authored diagnosis and proposed replacement of one intermediate step, awaiting a different-instance check. This is not an edit to O13, an accepted unit, or any canonical ledger. It does not claim a refutation of the affineness or synthetic base-change conclusions.

## Exact source and scope

Hedenlund–Moulinos, *The synthetic Hilbert additive group scheme*, arXiv:2411.17441v2 (23 June 2025; manuscript date 24 June 2025). Original `additional_sources/operations_numerical/primary/HM2025v2.pdf`, SHA256 `1bf07e124316e2a8a5931c500eec6593d9d4df94488803951b83988275a58b31`, 1,067,099 bytes, 42 pages. Actually read the operative text continuously through §§5–7 and the preceding definitions; actually viewed original printed/physical pp. 24–25 before writing this note. The page-25 image literally asserts that, on the characteristic-p special fiber t=0, the quotient tower is eventually constant and is W/Ker. This note addresses only that assertion in the proof of Lemma 5.16. The exact excerpt is text lines 1397–1407; the tower is defined in Construction 5.11, pp. 23–24, text1275–1288. The required conclusion is that W→lim_i(W/G_i) is an fpqc epimorphism on this special fiber, hence the lim^1 of G_i vanishes. Eventual constancy is stronger and unnecessary.

Here W is the big Witt additive group; its addition is multiplication of power series in 1+zA[[z]]. Its identity is therefore the series 1. Let p_1=2,p_2=3,... be the source's increasing list of primes. At t=0 the finite-stage subgroup is

    G_i = intersection_{j≤i} ker(F_{p_j}:W→W).

The transition G_{i+1}→G_i is inclusion. The quotient transition W/G_{i+1}→W/G_i is the map induced by the identity of W. Finite intersections of scheme-theoretic kernels commute with this base change.

## Explicit surviving element at every finite stage

Work over F_2 and put A=F_2[epsilon]/(epsilon^2). For every i≥1 choose the next prime q=p_{i+1}, and define

    w_q(z)=1−epsilon z^q ∈ W(A).

The elementary Witt-Frobenius identities on these series are, for primes ell distinct from q,

    F_ell(1−a z^q)=1−a^ell z^q,
    F_q(1−a z^q)=(1−a z)^q.

They follow either from F_ell V_q=V_q F_ell for coprime indices and F_q V_q=q, or directly by taking the product over the ell-th roots of unity and then writing the result in z^ell. These are identities of universal integral power-series polynomials, so the computation does not assume roots of unity in A.

Since epsilon^ell=0 for every prime ell, F_{p_j}(w_q)=1 for every j≤i. Thus w_q∈G_i(A). However,

    F_q(w_q)=(1−epsilon z)^q=1−q epsilon z=1−epsilon z ≠1

because q is odd. Hence w_q is not in G_{i+1}(A). Moreover, this nonzero image cannot become zero after a faithfully flat A-algebra extension: A injects into every such extension, so epsilon remains nonzero. Consequently the class of w_q gives a nonzero fpqc-sheaf element in the kernel of W/G_{i+1}→W/G_i. Every transition with i≥1 has nonzero kernel. The quotient tower is therefore not eventually constant, even as an fpqc sheaf tower.

This element is also a concrete surviving q-indexed p-typical coordinate, up to the conventional p-typical decomposition: all previously imposed prime kernels vanish on it, while the new q-Frobenius detects it. The series calculation above avoids assuming any accidental identification of an infinite product of p-typical factors with one factor.

## Proposed direct limit proof, kept separate from the printed proof

The following is a replacement of the particular special-fiber epimorphism step, not a claim that the source printed it. It uses the standard p-typical decomposition and Frobenius formulas stated in Toën (2020), pp. 6–8, actually read and viewed in this audit. Over F_p,

    W = product_{n≥1, p∤n} W_p,
    F_q((a_n))_n = a_{qn}  for q≠p,
    F_p((a_n))_n = Phi(a_n),

where Phi is p-typical Frobenius. In characteristic p it is coordinatewise p-th power. Put K=ker(Phi). Discard the finitely many stages before the prime p is included. For a remaining stage i, let

    I_i={n≥1: p∤n and no prime p_j≠p with j≤i divides n}.

Then the actual finite subgroup has coordinates K at indices in I_i and zero at indices outside I_i:

    G_i = product_{n∈I_i} K ⊂ product_{p∤n} W_p.

In particular, this finite-stage group retains all the indices whose prime factors have not yet occurred. It has not reduced to the n=1 factor.

The quotient Q_i=W/G_i is represented, as an fpqc sheaf, by

    Q_i = (product_{n∉I_i} W_p) × (product_{n∈I_i} W_p/K).

One can identify W_p/K with W_p via Phi. The quotient map is identity on the first group of coordinates and Phi on the second. This is faithfully flat: on the polynomial coordinate rings each Phi is the inclusion of p-th powers, a free faithfully flat map with the usual monomial basis of exponents less than p; any collection of such factors is the filtered colimit of finite tensor products of these faithfully flat maps. The transition Q_{i+1}→Q_i is the identity on coordinates whose status does not change; on a coordinate newly removed from I_i it is the quotient W_p→W_p/K.

The index 1 belongs to every I_i. Every other positive index coprime to p eventually leaves I_i, since it has a prime divisor different from p. Limits commute with products, and at each index n>1 the coordinate tower is eventually the identity tower on W_p. Therefore

    lim_i Q_i = (W_p/K)_{n=1} × product_{n>1,p∤n} W_p.

The induced W→lim_i Q_i is Phi at index1 and identity at every other index. It is faithfully flat by the preceding coordinate-ring argument. Its kernel is K in the n=1 factor, and zero elsewhere. This proves the actual special-fiber epimorphism needed for the lim^1 calculation, without eventual constancy of the full tower.

For completeness, over characteristic zero the ghost decomposition W=product_{n≥1}G_a makes F_q a shift. The same coordinate argument gives lim_i(W/G_i)=product_{n≥2}G_a and the natural map is projection, again faithfully flat. This is relevant only to the fieldwise test at t=0. The t=1 comparison, the flatness of the relative stages, the affine-stack foundations, and the rest of Lemma5.16/Proposition5.15 remain separate inputs. No blanket new affineness theorem is asserted by this note.

## Effect on the manuscript and existing reuses

The frozen O13 chapter already labels the HM conclusions as reported at the exact v2, with imported inputs. The literal result rows affected by this proof dependency are FIELD:HM2025:FILTERED-BAR and FIELD:HM2025:SYNTHETIC-BASE-CHANGE; FIELD:HM2025:ASSOCIATED-GRADED-SCOPE imports Proposition5.17(2) as well. This note does not change their frozen wording or status. Any direct replacement proof must be separately checked before it can receive independent-proof credit, and its novel diagnosis belongs only in findings.

A read-only exact search for Hedenlund, HM2025 and 2411.17441 in the current canonical RESULTS_CITED, LITERATURE and FIELD files found no accepted HM row. The unrelated occurrence of another paper's Lemma5.16 is not this dependency. The O13 exact-reuse candidate file contains no HM reference. Thus no already accepted-unit reuse depending on this lemma has been identified by that bounded search. This is not an exhaustive semantic audit of every accepted chapter.
