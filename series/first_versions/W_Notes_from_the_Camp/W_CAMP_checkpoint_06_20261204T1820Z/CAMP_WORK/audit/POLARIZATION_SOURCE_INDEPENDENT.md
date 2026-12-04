# Independent checks of polarization and Tate-triple source assertions

**Reviewer:** `/root/read_documents`, GPT-6 Astra Pro, inherited reasoning setting. **Date:** 4 December 2026. **Disposition:** both proposed counterchecks pass, with the precise scopes below. These are independent audits of root's findings, to be maintained in the separate `NEW_FINDINGS.md` research record; they are not new monograph theorems.

## Sources actually inspected

1. J. S. Milne, *Tannakian Categories*, title dated 7 November 2026, <https://www.jmilne.org/math/Books/tcbook.pdf>, local `CAMP_WORK/literature_cache/Milne_2026_Tannakian.pdf`, 3838819 bytes, SHA-256 `e5dcb9c7e796b3854ded30844165460f76f11f4ef146df3e02bb48a4c268600d`. For the first check I read VI pp.250–253, including the definitions, mixed-transpose convention, Proposition4.5 and its full proof, and Example4.7. For the second I read the relevant full text on pp.259–262 (classification statements, Hodge elements, Propositions8.1–8.2 and Lemma8.3), pp.264–269 (Tate-triple definition, neutral construction, quotient, graded polarization and Remark12.6/Proposition12.7), and the continuation through the nearby fibre-functor statements on pp.270–271. The source's deep referenced classification inputs are not claimed independently reproved. Printed pp.252 and269 were rendered and visually inspected. Their physical PDF pages are256 and273.
2. P. Deligne and J. S. Milne, *Tannakian Categories*, corrected online text dated 11 February 2022, <https://www.jmilne.org/math/xnotes/tc2022.pdf>, local `CAMP_WORK/literature_cache/Deligne_Milne_2022_Tannakian.pdf`, 765548 bytes, SHA-256 `a7ff08ac1404cee28675b45446c0c778b0bc32fb34d351087db0d0825f2c0c0e`. I read printed pp.39–42: sesquilinear forms, parity and transpose, Weil condition, compatibility, Proposition4.6 and its full proof, and Example4.8. Printed p.41 was rendered and visually inspected. I do not infer the wording of the original 1982 printed edition without inspecting it.
3. For the second check I also read all of raw `his_french/119/119_scan068.tex` beside its complete English counterpart. Its Theorem2.4(c) has the extra condition that the algebraic band be connected or abelian. That condition is satisfied by the example below. The raw leaf is an AI transcription; the corresponding literal central-square assertion is independently visible in Milne's original PDF.

## A. Weil forms of the same parity need not be compatible

### Exact counterexample

Work in the Tannakian category of finite-dimensional real vector spaces and its scalar extension to complex vector spaces. On X=C set

    h(z,w)=z conjugate(w),       h_minus(z,w)=−z conjugate(w).

Both have parity1 and are nondegenerate. On End(X)=C the adjoint for either form is u↦conjugate(u). Consequently, for every u≠0,

    Tr_X(u u*)=|u|²>0.

Thus **both are Weil forms according to the sources' definitions**. The second is h_alpha with alpha=−1, which is self-adjoint but is not a square in R[alpha]=R. This refutes the “only if” direction of MilneVI4.5(b) and Deligne–Milne4.6(b).

On X⊕X the direct-sum form has Gram matrix H=diag(1,−1). Its adjoint is A*=H^(−1) conjugate(A)^T H. For A=E12,

    A*=−E21,       AA*=−E11,       Tr(AA*)=−1.

Therefore h⊕h_minus is not a Weil form, and h,h_minus are not compatible. This refutes MilneVI4.5(c) and Deligne–Milne4.6(c). It also agrees with the very next simple-object example, which distinguishes two compatibility classes rather than one.

### Where the printed proof changes the required condition

For symmetric invertible alpha, the same-form adjoint is

    u^{h_alpha}=alpha^(−1) u^h alpha.

The Weil condition tests Tr(u alpha^(−1)u^h alpha)>0. If u lies in R[alpha], the alpha factors cancel, leaving Tr(u²)>0. It does **not** imply Tr(u²alpha)>0, as the printed converse asserts.

The compatibility test uses a **mixed** adjoint. For u from (X,h) to (X,h_alpha), define u^dagger by

    h_alpha(ux,y)=h(x,u^dagger y).

Since alpha is h-symmetric, u^dagger=u^h alpha. It is not the same-form adjoint alpha^(−1)u^h alpha substituted in part(c). At u=1,alpha=−1, the mixed trace is already negative.

### Correct scope of the positivity statement

With equal parity and h fixed, compatibility of h_alpha with h is equivalent to total positivity of the h-symmetric relative operator alpha. The direct proof uses the mixed trace Tr(u^h alpha u). If alpha=beta² with beta self-adjoint and invertible, this is Tr((beta u)^h(beta u))>0. Conversely R[alpha] is a product of real fields under the positive involution; its nonzero spectral idempotents e satisfy Tr(e)>0. If alpha has a negative eigenvalue lambda on such an idempotent, then Tr(e^h alpha e)=lambda Tr(e)<0. Invertibility excludes zero eigenvalues. Hence compatibility requires all these eigenvalues to be positive.

This supports the intended compatible-form parameterization in part(d), but not the stronger claims in parts(b,c). The audit identifies exact false implications, not a failure of the general notion of polarization.

## B. A neutral polarizable Tate triple with no central square root of its parity

### Exact source claim and hypotheses

MilneVI Remark12.6, printed p.269, concludes that the polarizable Tate triple in question is neutral if and only if epsilon=w(−1) is a square in Z0(R). The supplied1971 leaf119/068, Theorem2.4(c), makes the same implication under its connected-or-abelian band hypothesis. We test ordinary neutrality as defined in MilneVI11.1: a real fibre functor plus a trivialization of the one-dimensional Tate-object fibre.

Take

    G=GL2_R,       w(s)=s I,       t(g)=det(g)^(−1),
    T=det^(−1),    G0=SL2_R,       epsilon=−I.

Then t(w(s))=s^(−2), so T has weight−2 and this is a Tate triple. The real forgetful fibre functor is exact, faithful and tensor. Choosing the usual volume basis trivializes its Tate line, giving the required unit structure. Thus the Tate triple is neutral in the exact source sense, not merely after a field extension.

The algebraic group GL2 is connected: its coordinate ring R[a,b,c,d,1/(ad−bc)] is a domain. The two connected components of GL2(R) as a real Lie group do not violate the raw theorem's algebraic connectedness condition.

The centre of G0 is mu2; hence Z0(R)={I,−I} and Z0(R)^2={I}. In particular epsilon=−I has no central real square root.

### A Hodge element and compact inner form

Set

    J = [[0,−1],[1,0]].

Then det(J)=1 and J²=−I=epsilon. On SL2_C, the semilinear involution

    tau(g)=J conjugate(g) J^(−1)

has fixed group SU2. Indeed its fixed matrices have the form

    [[a,b],[−conjugate(b),conjugate(a)]],  |a|²+|b|²=1,

which is the compact unit-quaternion group. Thus SL2_R is an inner form of a compact real group and its band has the required compact representative.

### Polarization on every homogeneous representation

This verification does not merely check the standard representation. Let V be any finite-dimensional complex algebraic representation of GL2 homogeneous of weight n, and let J_V be the action of J. Restrict V to SU2 and average a positive-definite Hermitian form over this compact group to obtain an invariant form h. Its algebraic invariance extends to

    h(gv,tau(g)w)=h(v,w),       g in SL2(C).

Define

    psi(v,w)=h(v,J_V^(−1)w),

with values in the one-dimensional line det^n=T^(−n), after choosing its standard real basis. Since J_V²=(−1)^n and J_V is h-unitary,

    psi(v,J_V w)=h(v,w),

and psi has parity (−1)^n. For real g in SL2, tau(g)=JgJ^(−1)=J^(−1)gJ, so the displayed invariance gives psi(gv,gw)=psi(v,w). For a real positive scalar rI, homogeneity gives psi(r^n v,r^n w)=r^(2n)psi(v,w), the character det(rI)^n. Thus psi is GL2-equivariant with this target on the positive-determinant real component. Both sides are algebraic in the matrix entries and det^(−1), and that component is Zariski dense, so the same equivariance holds on **all** GL2(R), including determinant-negative matrices, and hence is the required algebraic morphism.

For an explicit standard-module check, with e1∧e2 identifying det with C,

    psi(v,w)=v1 conjugate(w2)−v2 conjugate(w1),
    psi(v,Jw)=v1 conjugate(w1)+v2 conjugate(w2).

The sign of det(g) on the other real component is absorbed by the target det, so it is not an obstruction.

Take Pi(V) to be all such J-positive invariant forms. They define a graded polarization, with all source axioms checked:

- The adjoint of a G-endomorphism for psi equals its adjoint for h, because that endomorphism and its adjoint commute with J_V. Thus the categorical trace Tr(u u*) is the ordinary positive Hilbert–Schmidt trace for u≠0, so every chosen form is Weil.
- Direct sums of equal weight and tensor products remain J-positive: their J-transforms are respectively the orthogonal sum and tensor product of positive Hermitian forms. The mixed Hom traces therefore give compatibility as required.
- The family on each V is an entire compatibility class, not merely a set of pairwise compatible forms. Relative to one chosen psi, every form of the same parity is psi_alpha for a psi-self-adjoint G-automorphism alpha. It commutes with J, so its psi-adjoint is its h-adjoint. The compatibility criterion proved in part A is exactly positivity of all eigenvalues of alpha, which is exactly positive definiteness of (psi_alpha)^J.
- Complex conjugation preserves the family, since J is a real matrix and conjugation preserves positive Hermitian forms and the real target identifications.
- On T=det^(−1), J acts as1. The distinguished multiplication pairing T⊗conjugate(T)→T² is J-positive, fulfilling the Tate-object axiom.

This also follows from the construction in MilneVI8.1/8.3 and12.1/12.7, whose relevant proofs were read, but the preceding argument checks it for every representation and does not rely on the disputed neutral-if-central-square assertion.

### Why the central test is too restrictive

In the compact presentation, the descent data have tau as above and c=epsilon=−I. The allowed noncentral change m=J gives

    tau(m) c m = J(−I)J = I,
    tau composed with Int(m) = ordinary complex conjugation.

It therefore neutralizes the data, producing the split real form, despite the absence of a central square root. A central real square root would provide a sufficient neutralization preserving the compact reference form, but ordinary neutrality permits this noncentral change. The counterexample does not challenge the separate compact-inner-form or Hodge-element criteria.

## Final audit status

- **NF-POL:** PASS of the sign counterexample and precise compatibility correction, against both original PDFs.
- **Tate central-square necessity:** PASS of the GL2 counterexample, including every homogeneous representation, the target Tate twists, conjugation, sum/tensor compatibility, real fibre functor and connected-band hypothesis.
- No inference is made here about all other classification assertions in the cited chapters, the uninspected1982 printed wording, or any unavailable original scan beyond the supplied transcription.
