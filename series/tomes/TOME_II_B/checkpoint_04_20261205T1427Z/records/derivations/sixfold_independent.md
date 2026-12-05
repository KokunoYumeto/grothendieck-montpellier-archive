# Sixfold with an ordinary-cohomologically invisible elliptic family

## Status and chronology

**Statement-first reproof completed, conditional only on the identified published classical theorems.** The existential statement below is proved. No numerical degree is asserted in this derivation. In particular, the inherited effective degree-14 construction is a separate obligation, to be compared only after this record has been saved.

Date: 2026-12-05. Worker: `/root/proof_structure`. Model: GPT-6 Astra Pro, ChatGPT Pro mode; the numeric reasoning-effort setting is not exposed. This is a same-model independent derivation relative to the inherited sixfold proof, not an independent-model review and not a new novelty claim.

Before writing this record, the worker had read the general structural inventory, statement/status rows in the inherited cycle-equivalence results table, and the cylinder proof at `b_cycle_equivalence.tex` lines 513–610 **after** saving the cylinder reproof. The prior statement inventory exposed the intended shape “a degree-14 hypersurface of a split quadric sixfold, times an elliptic curve” and the words “full morphic Jacobian.” Those hints are acknowledged; the choice of a quadric is not presented as an unaided discovery. The inherited sixfold proof at lines 735 onward, its research proof, and BCE-SA06 E.3t/u have **not** been opened for this derivation.

The published papers of Walker and Friedlander listed below were opened and read, including the proofs of Walker's Theorem 6.2 and relevant functoriality and IMHS results. Thus the claim of independence is from the supplied sixfold proof, not from the classical literature. The proof below isolates the additional fixed-family and quotient arguments required by the precise statement.

## 1. Exact assertion and definitions

For a smooth projective complex variety \(V\), put

\[
K_T=\ker\bigl(\operatorname{alb}_T:CH_0(T)^0\longrightarrow\operatorname{Alb}_T(\mathbb C)\bigr),\qquad
N^i(V)=\sum_{T,W} W_*K_T,
\]

where \(T\) runs through smooth connected projective varieties and \(W\in CH^i(T\times V)\). Let

\[
P^i(V)=CH^i_{\mathrm{alg}}(V)/N^i(V).
\]

We prove that there exist a smooth projective complex sixfold \(X\), an elliptic curve \(E\), and \(Z\in CH^4(E\times X)\), with integral coefficients throughout, such that

\[
\operatorname{cl}_{\mathbb Z}(Z)=0,\qquad
u_Z\otimes\mathbb Q:E(\mathbb C)\otimes\mathbb Q\longrightarrow P^4(X)\otimes\mathbb Q
\quad\text{is nonzero},
\]

where \(u_Z(a)=Z_*([a]-[0])\bmod N^4(X)\).

## 2. Classical inputs actually used

| Input | Exact primary locator | Required content |
|---|---|---|
| Friedlander existence | Friedlander (2000), Conventions 1.2, p. 1075; Definition 3.1, p. 1081; **Theorem 3.4, p. 1082** | A sufficiently high-degree smooth hypersurface \(Y\) in a smooth complete intersection \(W\) of dimension \(2r+2\), with middle algebraic homology of rank at least two, has an integral cycle in \(S_rZ_r(Y)\) with non-torsion image modulo \(S_{r-1}Z_r(Y)\). |
| Countable IMHS and its Jacobian | Walker (2007), Definition 3.1, pp. 915–916; Proposition 3.3, p. 916, and its continuation p. 917 | The underlying abelian group is countable; Hodge filtrations are strict under morphisms; for weights at most zero, \(J(M)=M_{\mathbb C}/(F^0M_{\mathbb C}+\operatorname{im}M)\). |
| Lawson IMHS, weights, products | Walker (2007), Theorem 4.22, pp. 925–926, especially parts (2), (4), (5) and the external-product argument in its proof | \(L_rH_{2r+1}\) has weights in \([-1,0]\), correspondences act as morphisms of IMHSs, and cycle realization is compatible with exterior products. |
| Morphic Abel–Jacobi | Walker (2007), Definition 5.2 and Theorem 5.3, p. 927; Example 5.5, p. 928; Theorem 5.7(2),(4), pp. 930–931 | The map factors through Chow groups, is functorial for all correspondences between smooth projective varieties, and for zero cycles is the Albanese map. |
| Product/slant detector | Walker (2007), Theorem 6.2 proof, pp. 933–934 | Exterior product with \(H_1\) of a positive-genus curve can be contracted by a morphic degree-one class to give the \(s\)-map of the original cycle. We apply the displayed identity to one fixed cycle. |

Theorem 3.4 is used as an established published theorem, rather than re-proved from Nori's connectivity theorem. The requested reproof concerns the sixfold statement and all additional deductions from these inputs. The derivation does not assume the standard conjectures, a finite-dimensional algebraic representative, a universal regular homomorphism, or injectivity of ordinary Abel–Jacobi on torsion.

### A source-number correction

Walker (2007), Theorem 6.1 on p. 933, prints the attribution **“Friedlander [Fri00b, 4.5]”**. His bibliography identifies Fri00b as the published AIF article. In that published article, **Theorem 3.4, p. 1082**, is the existence theorem used here. **Proposition 4.5, pp. 1089–1090**, constructs a relative characteristic class and is not the stated existence theorem. Both the printed Walker page and the published Friedlander statement have been opened; Friedlander's p. 1082 was additionally checked as a rendered image. Any chapter citation should point to Theorem 3.4, while preserving the original mismatched locator in the audit record.

## 3. A suitable smooth fivefold and a fixed Lawson class

Take the split smooth quadric

\[
W=Q^6=\{x_0y_0+x_1y_1+x_2y_2+x_3y_3=0\}\subset\mathbb P^7_{\mathbb C}.
\]

Its middle algebraic homology has rank at least two. This assertion can be checked directly, without appealing to a complete description of its Chow ring. Let \(A\) be the linear \(\mathbb P^3\) with all \(y_i=0\), and let \(B\) be the linear \(\mathbb P^3\) spanned by \(x_0,y_1,y_2,y_3\). They intersect only at \([x_0]\), and their tangent spaces are complementary in the six-dimensional tangent space of \(W\) there, so \(A\cdot B=1\). For either maximal linear \(\mathbb P^3\), the normal sequence gives

\[
c(N_{\mathbb P^3/W})=\frac{(1+h)^4}{1+2h}=1+2h+2h^2+0h^3\quad\bmod h^4.
\]

Hence \(A^2=B^2=0\). Their middle intersection matrix has determinant \(-1\), proving linear independence of their rational homology classes. The exact normal-Chern computation is independently checked in the accompanying code.

Apply Friedlander's Theorem 3.4 with \(r=2\), \(h=1\), and \(W=Q^6\), taking the nonempty smooth-hypersurface open locus as the étale parameter space. It gives a smooth projective hypersurface \(Y\subset W\) of dimension five and an **integral** two-cycle \(\gamma\) such that

\[
\gamma\in S_2Z_2(Y),\qquad \gamma\notin S_1Z_2(Y)\otimes\mathbb Q
\]

in the precise sense that its class in \((S_2Z_2(Y)/S_1Z_2(Y))\otimes\mathbb Q\) is nonzero. In Lawson notation this says

\[
\operatorname{cl}_{\mathbb Z}(\gamma)=0\in H_4(Y,\mathbb Z),\qquad
s\gamma\ne0\in L_1H_4(Y)\otimes\mathbb Q. \tag{3.1}
\]

The integral vanishing follows from membership in \(S_2\), not merely from a rational cycle-class statement. The cycle class lies in \(L_2H_4(Y)=CH_2(Y)/CH_2(Y)_{\mathrm{alg}}\); choose an integral Chow representative and keep the same notation. This is sufficient for the construction. No particular hypersurface equation or degree has been established here.

## 4. The morphic invariant kills the exact denominator defining \(P\)

For any smooth projective \(V\) of dimension \(n\), Walker supplies

\[
\Phi^{\mathrm{mor}}_{n-i}:CH^i_{\mathrm{alg}}(V)\longrightarrow J^{\mathrm{mor}}_{n-i}(V).
\]

For \(W\in CH^i(T\times V)\) and \(\tau\in K_T\), functoriality and the zero-cycle normalization give

\[
\Phi^{\mathrm{mor}}_{n-i}(W_*\tau)
=W_*\Phi^{\mathrm{mor}}_0(\tau)
=W_*\operatorname{alb}_T(\tau)=0. \tag{4.1}
\]

The correspondence has dimension \(\dim T+n-i\), exactly the degree required to send zero cycles to \((n-i)\)-cycles. Theorem 5.7(4), not merely its equidimensional precursor, covers an arbitrary Chow correspondence. Equation (4.1) holds for each term and hence every finite sum defining \(N^i(V)\). Consequently there is an actual integral group homomorphism

\[
\overline\Phi^{\mathrm{mor}}_{n-i}:P^i(V)\longrightarrow J^{\mathrm{mor}}_{n-i}(V). \tag{4.2}
\]

This verifies the particular quotient in the theorem. A nonzero Griffiths class alone would not have justified this step.

## 5. A fixed elliptic family and its integral cohomology class

Let \(E\) be any complex elliptic curve with origin \(0\), and let \(X=Y\times E\). On \(E_{\mathrm{par}}\times E_{\mathrm{tar}}\), put

\[
\pi_1=\Delta_E-\{0\}\times E-E\times\{0\}\in CH^1(E\times E).
\]

Using the indicated permutation of factors, set

\[
Z=\gamma\boxtimes\pi_1\in CH^4(E_{\mathrm{par}}\times Y\times E_{\mathrm{tar}})
=CH^4(E\times X). \tag{5.1}
\]

The codimension is \(3+1=4\), and \(\dim X=5+1=6\). Since \(\pi_1\) acts as the identity on degree-zero zero cycles of \(E\),

\[
Z_*([a]-[0])=\gamma\times([a]-[0]). \tag{5.2}
\]

These cycles are algebraically equivalent to zero, since the elliptic factor varies in a connected curve. By multiplicativity of the **integral** cycle-class map and (3.1),

\[
\operatorname{cl}_{\mathbb Z}(Z)
=\operatorname{cl}_{\mathbb Z}(\gamma)\boxtimes\operatorname{cl}_{\mathbb Z}(\pi_1)=0. \tag{5.3}
\]

No division, isogeny, or torsion-killing multiple is hidden in this identity.

## 6. The Lawson cylinder of this fixed cycle is injective rationally

Write \(M=L_2H_5(X)\). The correspondence (5.1) induces the morphism of IMHSs

\[
f:H_1(E,\mathbb Z)=L_0H_1(E)\longrightarrow M,\qquad v\longmapsto\gamma\times v. \tag{6.1}
\]

For \(\alpha\in L^1H^1(E)_{\mathbb Q}=H^1(E,\mathbb Q)\), form the cap product with \(p_E^*\alpha\), then push along \(p_Y\). The morphic cap product lowers the Lawson cycle index by one. The product/projection identity is

\[
(p_Y)_*\bigl((\gamma\times v)\cap p_E^*\alpha\bigr)
=\langle v,\alpha\rangle\,s\gamma
\quad\text{in } L_1H_4(Y)\otimes\mathbb Q. \tag{6.2}
\]

Here \(\langle\ ,\ \rangle\) means the perfect pairing after the Poincaré-duality identification used in Walker's displayed product identity. Reversing both orientation conventions changes the same overall sign on the two sides and leaves the injectivity argument unchanged. The crucial point is that the right side is \(s\gamma\), **not** \(\gamma\); the index drop is indispensable.

For every nonzero \(v\in H_1(E,\mathbb Q)\), perfect duality supplies \(\alpha\) with \(\langle v,\alpha\rangle=1\). Equation (6.2) and (3.1) imply \(f(v)\ne0\). Therefore

\[
f_{\mathbb Q}:H_1(E,\mathbb Q)\hookrightarrow M_{\mathbb Q} \tag{6.3}
\]

is injective. This is a statement about one fixed \(\gamma\); no selection of a cycle depending on \(v\) is being made.

## 7. Countable periods give non-torsion values on the fixed family

Here is the precise group-theoretic step, which prevents a nonzero rational cylinder from being silently identified with a nonzero rational point map.

**Lemma.** Let \(H=H_1(E,\mathbb Z)\) with its weight \(-1\) Hodge structure, and let \(M\) be a countable IMHS of weights at most zero. If \(f:H\to M\) is a morphism injective after tensoring with \(\mathbb Q\), then the induced homomorphism

\[
J(f):E(\mathbb C)=J(H)\longrightarrow J(M)
\]

has countable kernel, and the inverse image of the torsion subgroup of \(J(M)\) is countable.

**Proof.** Strictness of the Hodge filtration gives an injective complex-linear map

\[
\bar f:H_{\mathbb C}/F^0H_{\mathbb C}\hookrightarrow M_{\mathbb C}/F^0M_{\mathbb C}.
\]

The source is a one-dimensional complex vector space. By Walker's Proposition 3.3, \(J(M)\) is the target vector space modulo the image of the countable group \(M\). Thus the set of vectors in the source sent to periods is countable, because \(\bar f\) is injective. Passing from that set to the quotient by the source period lattice still gives a countable set: \(\ker J(f)\) is countable. For each integer \(n\ge1\), if \(J(f)(a)\) is annihilated by \(n\), then \(na\in\ker J(f)\). The multiplication map \([n]:E(\mathbb C)\to E(\mathbb C)\) has finite fibers, so this set of \(a\)'s is countable. Taking the union over \(n\) proves the second assertion. \(\square\)

The underlying group \(M=L_2H_5(X)\) is countable by the definition and construction of its IMHS, and its weights lie in \([-1,0]\) by Walker's Theorem 4.22(2). Apply the lemma to (6.3). The map \(J(f)\) is, by correspondence functoriality and the normalization of the zero-cycle morphic Abel–Jacobi map, precisely

\[
E(\mathbb C)\xrightarrow{u_Z}P^4(X)
\xrightarrow{\overline\Phi^{\mathrm{mor}}_2}J^{\mathrm{mor}}_2(X). \tag{7.1}
\]

Since \(E(\mathbb C)\) is uncountable, there exists \(a\) outside the countable inverse image of torsion. Then \(\overline\Phi^{\mathrm{mor}}_2(u_Z(a))\) is non-torsion; in particular \(u_Z(a)\) is non-torsion. Tensoring with \(\mathbb Q\) kills exactly torsion in any abelian group, so

\[
(u_Z\otimes\mathbb Q)(a\otimes1)\ne0.
\]

Together with (5.3), this proves the required theorem. In fact, all but countably many points of \(E(\mathbb C)\) have non-torsion image under \(u_Z\), and \(\ker u_Z\) is countable. Neither stronger assertion is needed for the existential conclusion.

## 8. Falsifiable checks and negative controls

The script `code/sixfold_independent_controls.py` was written independently of inherited proof/code. It checks the normal Chern coefficient, the rank-two intersection matrix, the Koszul signs giving the identity action of \(\pi_1\) on \(H^1(E)\), 224 exact rational contraction witnesses, and all dimensions and codimensions. Its output is `code/sixfold_independent_controls_output.json`. These are exact checks of finite algebraic identities, not computational verification of the classical existence or IMHS theorems.

The following negative controls delimit the proof.

1. **Wrong mixed Künneth sign.** Replacing the mixed diagonal class \(-a_1b_2+b_1a_2\) by \(a_1b_2+b_1a_2\) changes the action on \(H^1(E)\) from the identity to \(\operatorname{diag}(1,-1)\). The code detects this mutation.
2. **Only a Griffiths class, without \(s\gamma\ne0\).** If the right side of (6.2) is set to zero, every contraction vanishes. The code detects loss of this certificate. It does **not** infer that the original family vanishes; that would be an unsupported converse.
3. **A nonzero ordinary cycle class.** Replacing \(\operatorname{cl}(\gamma)=0\) by a nonzero class makes its tensor with the nonzero mixed projector class nonzero in the torsion-free formal Künneth model. The zero-cohomology premise is an independent required input.
4. **Replace \(E\) by \(\mathbb P^1\).** Then \(CH_0(\mathbb P^1)^0=0\), so the analogous family is already zero in the Chow group. Its \(H_1\) is also zero; there is no contraction witness.
5. **Replace \(\gamma\) by an algebraically trivial cycle.** Then the analogous elliptic family vanishes in \(P^4\). Indeed, write \(\gamma\) as a finite sum of curve-parametrized differences \(V_*([t]-[t_0])\). On \(T=C\times E\), the zero cycle \(([t]-[t_0])\times([a]-[0])\) has zero projections to both Albanese factors, so belongs to \(K_T\). The external-product correspondence \(V\boxtimes\Delta_E\) sends it to \(\gamma\times([a]-[0])\). This is an explicit element of the denominator, and shows why ordinary algebraic variation of \(\gamma\) cannot replace Friedlander's stronger class.

## 9. Scope remaining before any effective version

There is **no unresolved mathematical gate for the stated existential theorem** relative to the classical inputs above. An effective degree, a particular geometric generic fiber, and a particular restriction of the difference of the two quadric rulings have not been established in this record. The inherited “degree 14” construction requires a separate check of its effective connectivity bound and how that bound enters Friedlander's argument. It must not be marked checked by this existential proof.

No claim of a counterexample to universality of a finite-dimensional algebraic representative follows. The detector in (7.1) is the full morphic Jacobian, a countable-inductive mixed-Hodge quotient; replacing it by a finite Walker/ordinary intermediate Jacobian could erase the detected class.

## 10. Primary receipts and bibliography

- Friedlander, E. M. (2000). Relative Chow correspondences and the Griffiths group. *Annales de l'Institut Fourier, 50*(4), 1073–1098. https://doi.org/10.5802/aif.1785. Opened primary PDF: https://www.numdam.org/article/AIF_2000__50_4_1073_0.pdf. Local read copy: `tmp_sources/friedlander2000_relative.pdf`; SHA256 `9c75208c021bc0fe502fe7e3472f25615dd5e4524e8adc78ea371a1eb721c225`; 2,391,321 bytes. Relevant passages opened: pp. 1075–1076, 1081–1084; Theorem 3.4 checked from the rendered p. 1082.
- Walker, M. E. (2007). The morphic Abel–Jacobi map. *Compositio Mathematica, 143*(4), 909–944. https://doi.org/10.1112/S0010437X07002278. Opened primary PDF: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/4A44146CE680F4F3C857048FDEDD9F48/S0010437X07002278a.pdf/the-morphic-abel-jacobi-map.pdf. Local read copy: `tmp_sources/walker2007.pdf`; SHA256 `43bf7e882cb69d67f9b68230342b35d5e6e3bead944e5e11508e46d7245c6302`; 520,151 bytes. Relevant passages opened: pp. 915–917, 925–934; Theorem 5.7 checked from the rendered p. 930.

The original PDF copies are temporary research inputs and are not included as output deliverables. Printed page numbers, rather than PDF page numbers, are used throughout; the Numdam copy includes a leading cover page.
