# Statement-only re-proof packet: Cartier pairing corrections

Prepared 5 December 2026 by TOME_II_A architecture worker (GPT-6 Astra Pro; inherited effort setting not exposed). This packet deliberately contains statements and conventions only. It contains no source proof, proof outline, decisive step or proposed test. The requested independent worker must record its own derivation before reading the cited proof texts.

## Provenance and earlier checks

Canonical source: `draft/HEXAGON_SERIES_II_MOTIVES_2_checkpoint_26_20261205T1021Z/work/book/c_cartier_trace_pairing.tex` and its five findings in `NEW_FINDINGS_C_CARTIER_TRACE.md`. Its prior author records an independent same-model audit by Agent B, completed before the attached checkpoint, against source SHA-256 `342a31ae8236bcc78e9fcba9f8ad317c85fab8a03e68fdf3b33f55c3ba037240`; the inherited record reports 147 row judgments, 34 audit events and 25 bounded computations. This packet preserves that recorded status and makes no claim to have rerun those checks. The exact model-effort description must be recovered from the audit records before publication; it is not guessed here. The finding identifiers below are source finding IDs, not invented index eids. A direct eid mapping has not yet been established and remains a reconciliation task.

## CT9-1: the one-variable Cartier quotient pairing

Let p be a prime, Lambda a commutative F_p-algebra, a in Lambda, and B = Lambda[x]/(x^p-a). Regard Lambda as the subring of constant polynomials and set Q=B/Lambda. Let L be a free Lambda-module with distinguished basis ell. Identify the relative differential module Omega^1_(B/Lambda) with B dx, and define C:B dx -> L by

C((sum_(i=0)^(p-1) b_i x^i)dx) = b_(p-1) ell.

The formula beta(f mod Lambda,g mod Lambda)=C(f dg) is a well-defined, perfect Lambda-bilinear pairing Q x Q -> L. In the ordered basis e_i=x^i mod Lambda (1<=i<=p-1),

beta(e_i,e_j)=j delta_(i+j,p) ell.

For odd p it is alternating; for p=2 it is symmetric and beta(e_1,e_1)=ell. Its rank is p-1 over Lambda. The matrix condition i+j=p-1 appearing at cote 93, scan 183, is false with these basis conventions. The equality f dg+g df=0 as differential forms is false in general; its image under C is zero.

Historical locators: cote 93, scan 182 line 16; scan 183 lines 13 and 19–31. Source proposition label `prop:c-trace-quotient-pairing`.

## CT9-2: determinant, Pfaffian and normalized determinant line

Retain CT9-1 and assume p odd. Put r=(p-1)/2 and Delta=(-1)^((p+1)/2) in F_p. The determinant of the matrix of beta in the indicated basis, after identifying L with Lambda by ell, is Delta. Let delta_beta:(det_Lambda Q)^(tensor 2) -> L^(tensor(p-1)) be the determinant pairing. The standard Pfaffian convention is the coefficient convention associated with increasing indices in the exterior algebra; write

Pf(beta)=beta^(wedge r)/r!: det_Lambda Q -> L^(tensor r).

It is an isomorphism whose tensor square is delta_beta. With c_p=(-1)^r r!, the map psi=c_p^(-1)Pf(beta) satisfies

psi(e_1 wedge ... wedge e_(p-1))=ell^(tensor r),
psi^(tensor 2)=Delta^(-1)delta_beta.

In the geometric relative Cartier setting these local normalized maps are independent of the selected p-basis. More precisely: if A->B is of characteristic p, Lambda=A[B^p], B has a one-element p-basis x over Lambda, and Omega^1_(B/A)=B dx, use L=Omega^1_(B/A) tensor_(B,F_B) Lambda. Every other one-element p-basis y supplies e_i(y)=y^i mod Lambda and ell_y=dy tensor 1; the normalized map formed from that basis is the same map det Q->L^(tensor r). The statements that Delta is always +1 or always -1 are false. Normalization by ordered p-basis wedges and literal squaring to delta_beta are different requirements when Delta=-1.

Historical locators: cote 93, scan 183 line 31, scan 184 line 19, and scan 185. Source proposition label `prop:c-trace-pfaffian`.

## CT9-3: the characteristic-two theta line and its Frobenius twist

Let X be a smooth proper geometrically connected curve over a field k of characteristic 2, of genus g. Put X'=X x_(Spec k,F_k) Spec k, let F:X->X' be relative Frobenius, and set Q=F_*O_X/O_X'. Then Q is a line bundle on X' with a canonical isomorphism Q^(tensor 2) ~= omega_(X'/k), and deg Q=g-1.

The replacement of X' by X is false over arbitrary imperfect fields. Specifically, over k=F_2(s,t), the smooth projective conic

X^2+XY+sY^2+tZ^2=0

has no k-rational point and its canonical line bundle has no square root on that conic. Its relative Frobenius twist has equation

X'^2+X'Y'+s^2Y'^2+t^2Z'^2=0,

has a k-rational point, and carries the canonical square root just described. Over a perfect field the projection X'->X is an isomorphism of schemes, so the line can be transported through that projection.

Historical locator: cote 93, scan 184 lines 8–12. Source finding CT9-3; the source treatment occurs after `prop:c-trace-pfaffian`.

## CT9-4: imperfect fields do not always admit a pointless smooth conic

Let k be a separable closure of F_2(t). Then k is imperfect, but every nonempty smooth variety of finite type over k has a k-rational point. In particular every smooth projective conic over k has a k-rational point. Thus the assertion that every imperfect field of characteristic 2 has a pointless smooth conic is false.

Historical locator: the final phrase of cote 93, scan 184 line 12. Source finding CT9-4. No identification of the example tentatively attributed on the manuscript page is included.

## CT9-5: two Frobenius ranks for a family of curves

Let f:X->S be a smooth proper morphism of relative dimension one with geometrically connected fibres of genus g, where S is a noetherian scheme of characteristic p. Write X'=X x_(S,F_S) S, f':X'->S, F:X->X'; put

W=f_*Omega^1_(X/S), V=R^1 f_*O_X, H=H^1_dR(X/S).

A prime on W,V,H denotes Frobenius pullback F_S^*, identified with the corresponding vector bundle for X'/S. There are natural exact sequences of vector bundles

0 -> W --iota--> H --q--> V -> 0,
0 -> V' --alpha--> H --beta--> W' -> 0.

If F_V:V'->V is coherent Frobenius and C_W:W->W' is Cartier, then q alpha=F_V and beta iota=C_W. With the cup-product pairing H tensor H->O_S and Serre pairing V' tensor W'->O_S, use the convention identifying H with H^vee by z |-> <-,z>. Then

<alpha a,z>=<a,beta z>_Serre.

Let F_H=alpha q':H'->H and V_H=iota' beta:H->H'. These satisfy

<F_H z',z>=<z',V_H z>,
F_H V_H=0=V_H F_H,
ker F_H=im V_H=W',
ker V_H=im F_H=im alpha.

In particular F_H has fibrewise rank g, while F_V may have smaller rank. F_V and C_W are transposes under Serre duality. Their invertibility is equivalent to transversality of the Hodge and conjugate subbundles in H.

For E_o/F_2: y^2+xy=x^3+1 and E_s/F_2: y^2+y=x^3, the coherent Frobenius ranks are respectively 1 and 0, while the de Rham Frobenius rank is 1 for both curves.

Historical locators: cote 93, scans 180–181 and 186. Source labels `thm:c-trace-curve-sequences` and `prop:c-trace-curve-transpose`.

## PD-FINITE: exact additive normal form of a finite PD coefficient ring

This is attached known-source material, credited by the earlier draft to Hua 2026, part 17, version 3 of 24 November 2026. A re-proof must not be used to call it new. The source's reported formal check is an inherited report, not a certificate execution by this run.

Let p be a prime, W a characteristic-zero integral domain which is a Z_(p)-algebra with p not invertible, and nu>=0. Set

c_i=(p^(i+1))!/((p^i)!)^p,
A_nu=W[Lambda_0,...,Lambda_nu]/(Lambda_i^p-c_i Lambda_(i+1) for i<nu, Lambda_nu^p),
lambda_i=p^(p^i)/(p^i)!,
m_i=p^i-(p^i-1)/(p-1),
Theta_i=Lambda_i-lambda_i,
C_nu=nu+p m_nu.

The box monomials Theta^a with 0<=a_i<p are a W-basis of A_nu. For a nonzero multi-index let i(a) be its least nonzero index. For 0<=r<=nu put R_(nu,r)=A_nu/(Theta_0,...,Theta_r). As W-modules,

R_(nu,r) ~= W/(p^(C_nu-r)) direct-sum [direct-sum over a != 0, 0<=a_i<p, a_0=...=a_r=0 of W/(p^(i(a)-r)) Theta^a].

In particular W^(nu)=R_(nu,0) has scalar annihilator ideal (p^C_nu) in W. If W is a discrete valuation ring with uniformizer p, length_W W^(nu)=p^(nu+1).

The canonical divided powers on the positive-weight ideal of A_nu descend to W^(nu), but the arbitrary-r quotients here are asserted only as ordinary rings; their PD descent requires a separate stability test. The ring W^(nu), with that descended ideal and structure, is initial among W-algebras B with a PD ideal J containing p such that gamma_n(p)=0 for all n>=p^(nu+1). The positive-weight ideal is understood with Lambda_i corresponding to X^[p^i] in the truncated free divided-power algebra on X. Its structure is not asserted compatible with a preselected canonical PD structure on (p) in W.

Historical locators: cote 5 scans 005–009. Source: `03_divided_power_algebra.tex`, equations `eq:pd-truncated-free-algebra`, `eq:pd-coefficient-normal-form`, `eq:pd-coefficient-length`, and its following arbitrary-r paragraph. Likely index claim leads include `E:DOSSIER_CRISTAUX_DESCENTES:CL-SA15-005` and `E:DOSSIER_CRISTAUX_DESCENTES:CL-SA15-006`; exact row reconciliation remains to be judged.
