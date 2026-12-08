# Notation and normalization crosswalk

This crosswalk is being extended as the tome is written; it does not yet cover the whole supplied corpus. The mathematical chapter numbers follow TOME_PLAN.md. Labels are descriptive and remain stable when chapter order changes.

## Cartier and curve duality

| Source notation or choice | Tome notation | Convention |
| --- | --- | --- |
| \(X^{(p/S)},X^{(p)},X^{(1)}\) | \(X'\) | \(X\times_{S,F_S}S\), the relative Frobenius twist |
| \(f_{X/S},F_{X/S}\) | \(F:X\to X'\) | Relative Frobenius; \(F\) on rings sends \(b\otimes a\) to \(b^p a\) |
| Image of \(\mathcal O_{X^{(p/S)}}\) | \(\Lambda\) | \(A[B^p]\), the coefficient/image ring in a \(p\)-basis chart |
| Source \(Q\) | \(Q=B/\Lambda\), or \(F_*\mathcal O_X/\mathcal O_{X'}\) | Rank \(p-1\) over \(\Lambda\) or \(\mathcal O_{X'}\), not over the arbitrary base ring \(A\) |
| \(\widetilde C\), top Cartier | \(C\) | Top coefficient of bounded \(p\)-basis monomials |
| Source bracketed differential line | \(L\) | \(\Omega^1_{B/A}\otimes_{B,F_B}\Lambda\); coefficient map is Frobenius |
| \(\phi(f,g),b(f,g)\) | \(\beta\) or \(b\) | \(C(f\,dg)\), with \(f\) in the first position |
| \(e_i\) | \(e_i=x^i\bmod\Lambda\) | Indices \(1\) through \(p-1\) |
| Antidiagonal source index \(p-1\) | \(i+j=p\) | Derivative contributes exponent \(i+j-1\) |
| Source margins \(\Delta=\pm1\) | \(\Delta=(-1)^{(p+1)/2}\) | Odd \(p\); not a constant sign as \(p\) varies |
| Half-determinant | \(\operatorname{Pf}(b),\psi\) | \(r=(p-1)/2\); \(c_p=(-1)^r r!\); \(\psi=c_p^{-1}\operatorname{Pf}(b)\) |
| Normalized square | \(\psi^2=\Delta^{-1}\delta_b\) | \(\operatorname{Pf}(b)^2=\delta_b\) |
| \(B^j\) for boundaries | \(B_{\mathrm{ex}}^j\) | Avoid confusion with coefficient algebra \(B\) |
| Boundary pairing | \(b_i(d\alpha,d\beta)=C(\alpha\wedge d\beta)\) | Swap sign \((-1)^{i(n+1-i)}\) |
| \(H^{1,0},f_*\Omega^1\) | \(W\) | Rank-\(g\) Hodge subbundle |
| \(H^{0,1},R^1f_*\mathcal O\) | \(V\) | Rank-\(g\) coherent quotient |
| \(H^1_{\mathrm{DR}}\) | \(H\) | Relative degree-one de Rham cohomology, rank \(2g\) |
| Prime on \(W,V,H\) | \(W',V',H'\) | Frobenius pullback \(F_S^*\) |
| \(F\) on \(R^1f_*\mathcal O\) | \(F_V=q\alpha\) | Coherent Frobenius, possibly rank less than \(g\) |
| \(F_{H^1}\) | \(F_H=\alpha q'\) | Full de Rham Frobenius, rank \(g\) |
| Transpose of \(F_{H^1}\) | \(V_H=\iota'\beta\) | Adjunction uses \(z\mapsto\langle -,z\rangle\) |
| Total differential | \(D=\delta+(-1)^r d\) | \(r\) is Čech degree |
| Total product | Sign \((-1)^{s r'}\) | \(s\) is first form degree, \(r'\) second Čech degree |
| Serre pairing | \(S(v,w)\) | \(V\) precedes \(W\); \(\langle z,\iota w\rangle=S(qz,w)\) |

## Label map for the first verified unit

The existing descriptive source labels prop:c-trace-quotient-pairing, prop:c-trace-pfaffian, ex:c-trace-imperfect-conic, thm:c-trace-curve-sequences, prop:c-trace-curve-transpose and prop:c-trace-higher-boundaries are retained. The inline imperfect-field quantifier correction is given the stable label prop:c-trace-imperfect-quantifier. Source finding CT9 identifiers remain inventory provenance and are not printed as theorem numbers.

## Divided powers and coefficient rings

| Source notation or choice | Tome notation | Convention |
| --- | --- | --- |
| \(\Gamma^n(x),x^{[n]},\gamma_n(x)\) | \(\gamma_n(x)\), or \(x^{[n]}\) in a free algebra | \(\gamma_0(x)=1\); positive operations take values in the specified ideal |
| Free nonunital \(\Gamma(M)\) | \(\Gamma_R^+(M)\) | \(\Gamma_R(M)=R\oplus\Gamma_R^+(M)\) is the unital graded algebra |
| \(A_+\) in the Beck source | \(A_+=R\oplus A\) | \(A\) is nonunital here; multiplication is \((r,a)(s,b)=(rs,rb+sa+ab)\) |
| Repeated \(p\)-operation | \(\pi^i\) | Composition, not an ordinary power; \(\pi=\gamma_p\) |
| Factorial reconstruction coefficient \(c_n\) | \((p!)^{v_p(n!)}/n!\) | Used with iterated \(\pi\); a \(p\)-local unit |
| Digit reconstruction coefficient | \(u_n=\prod_i((p^i)!)^{a_i}/n!\) | Used with \(\gamma_{p^i}\); residue \(\prod_i(a_i!)^{-1}\) |
| Adjacent carry coefficient | \(c_i=(p^{i+1})!/((p^i)!)^p\) | \(v_p(c_i)=1\); distinct from the reconstruction coefficient |
| Source finite PD ring \(A\) | \(A_\nu\) | Free truncated algebra before setting \(\Lambda_0=p\) |
| Source truncated coefficient ring | \(W^{(\nu)}\) | Initial for the cutoff on the distinguished element \(p\); canonical-base PD compatibility is not automatic |
| \(\Lambda_i\) | \(\gamma_{p^i}(X)\) | Weight \(p^i\) before the coefficient quotient |
| \(\lambda_i\) | \(p^{p^i}/(p^i)!\) | Scalar in \(pW\); \(m_i=v_p(\lambda_i)\) |
| \(\Theta_i\) | \(\Lambda_i-\lambda_i\) | Translated basis variable |
| Scalar-annihilator exponent | \(C_\nu=\nu+p m_\nu\) | Exact exponent; not deduced from module length alone |
| First nonzero index | \(i(a)=\min\{i:a_i\ne0\}\) | For \(a\ne0\), the coefficient ideal of \((\Theta_0,\ldots,\Theta_r)\) is \(W\) when \(i(a)\le r\), and \((p^{i(a)-r})\) otherwise; the constant coefficient ideal is \((p^{C_\nu-r})\) |
| Further quotient index \(r\) | \((\Theta_0,\ldots,\Theta_r)\) | Ordinary quotient; PD stability requires a separate test |
| \(J^{[n]}\) | Ideal of products of total divided weight at least \(n\) | Different from exact weight \(n\) and from ordinary \(J^n\) |
| \(e_{p,t}(m)\) | \(tm-v_p(m!)\) | Exact-weight valuation; not assumed monotone in \(m\) |
| \(b_p(i)\) | \(\min_{n\ge i}(n-v_p(n!))\) | Exponent of the whole canonical tail ideal |
| Exponential/logarithm | \(\operatorname{Exp}(x)=\sum_{n\ge0}\gamma_n(x)\); \(\operatorname{Log}(1+x)=\sum_{n\ge1}(-1)^{n-1}(n-1)!\gamma_n(x)\) | Finite under pointwise eventual vanishing of divided powers; logarithm linear term \(+x\) |
| Coefficient prime operators | \(\phi_p\) | Additive, \(p\)-torsion, Frobenius-semilinear on \(R\), annihilate positive-algebra multiples |
| Ordinary PD-algebra differentials | \(\Omega_{A/R}\) with \(U(A)\)-action | Represents Beck derivations, including higher target operations |
| Crystalline-compatible differentials | Quotient with all \(\phi_p=0\) | \(d\gamma_n(a)=\gamma_{n-1}(a)\,da\) |
| Principal normalized sequence | \(d_n=\pi^{[n]},d_n=\pi b_n\) | Iteration is \(d_m b_n^m=\frac{(mn)!}{m!(n!)^m}d_{mn}\); no division by \(\pi\) |

## Principal parts and transport

| Source notation or choice | Tome notation | Convention |
| --- | --- | --- |
| Principal parts of order \(n\) | \(P^n_{A/R}\) | \((A\otimes_R A)/I^{n+1}\), with two scalar actions |
| Principal-parts module | \(P^n(M)=P^n\otimes_{A,\mathrm{right}}M\) | Its displayed \(A\)-module structure is the unchanged left action |
| Coordinate displacement | \(u=y-x\) | Transport from the second vertex to the first gives the positive connection sign |
| Taylor coefficient | \(\partial^{[\alpha]}\) | Hasse derivative; ordinary repeated derivative divided by \(\alpha!\) only when invertible |
| Stratification coefficients | \(D_\alpha\) | \(D_\alpha D_\beta=\binom{\alpha+\beta}{\alpha}D_{\alpha+\beta}\) |
| Higher diagonal with order \(n\) | \(P_n^q\) | \(q+1\) vertices; \(q\) is a cosimplicial index and \(n\) a truncation index |
| Coefficient extra vertex | \(Q_n^q(M)=P_n^{q+1}\otimes_{A,\mathrm{last}}M\) | \(q+1\) ordinary vertices plus one coefficient vertex |
| Contraction | \(s_q=(-1)^q h_q\) | \(h_q\) merges the last ordinary vertex into \(M\) |
| Order-\(r\) prolongation | \(P^{n+r}(M)\to P^n(N)\) | No same-index or final-scalar-linearity assertion |
| Sequence shift | \(X[r]_n=X_{n+r}\) | One uniform shift for every \(n\) |
| \(\operatorname{AR}(\mathcal C)\) | \(\operatorname{colim}_r\operatorname{Hom}_{\mathrm{Seq}}(X[r],Y)\) | Quotient by uniformly shift-zero systems; distinct from the usual pro-category |
| Ordinary \(\operatorname{Pro}(\mathcal C)\) | Usual pro-category in the indicated coefficient category | May allow cofinal reindexing not achievable by a fixed additive shift; arbitrary module sheaves need not be coherent |
| Cartesian base-change comparison | \(\beta_n:P_n^j\otimes_{P_n^i}Q_n^i(M)\to Q_n^j(M)\) | The monotone map fixes the additional coefficient vertex; scalars vary with the cosimplicial ring |
| Cartesian cofinal bound | \(2n\to n\) | Uniform on all affine charts; no quasi-compactness or coefficient flatness required |
| Derivative of coefficient systems | \(Q_{n+r}^q(M)\to Q_n^q(N)\) | One global differential-order bound \(r\); coefficient operators and induced cochains are \(R\)-linear |
| Adic completion | \(\widehat M=\varprojlim_n M/I^nM\) | Quotient recovery uses finitely generated \(I\); not arbitrary-system recovery |

The packet-to-current-label map is records/CHAPTER_01_PRINTED_LABELS.tsv. Original indexed labels, alternate source versions and exact source IDs remain in the row-specific inventory maps. The three original finite-ring labels and the two differently named reconstruction coefficients are never merged by typography alone.

## Infinitesimal sites, formalization and coefficients

| Source notation or choice | Tome notation | Convention |
| --- | --- | --- |
| Historical cris with ordinary thickenings | \((X/S)_{\mathrm{inf}}\) | Actual nilpotent closed immersions, without a PD structure; different from modern PD crystalline cohomology |
| Small ordinary test | \(U\to T\) | \(U\) is open in \(X\); \(T\) is an \(S\)-scheme, and \(U\to T\) is a nilpotent closed immersion |
| Big ordinary test | \((V,T)\) | \(V\) is an arbitrary \(X\)-scheme; the same nilpotent immersion and base conditions apply |
| Crystal transition | \(f^*E_T\to E_{T'}\) | Ordinary tensor pullback, required to be an isomorphism; coefficient flatness is a separate hypothesis or conclusion |
| Full crystalline test | Compatible PD ideal \(J\) with \(p\) locally nilpotent on \(T\) | A power of \(J\) need not vanish; literal ordinary forgetting applies only to the nilpotent-underlying subsite |
| Completed higher formalization | \(\widehat Q^a(M)=\varprojlim_n Q_n^a(M)\) | Actual inverse limit of sheaves; \(a+2\) vertices, with the last carrying coefficients |
| Prolonged order-\(r\) differential | \(Q_{n+r}^a(M)\to Q_n^a(N)\) | Fixes the \(a+1\) ordinary algebra vertices and acts on the last coefficient vertex |
| Formalization total differential | \(d_h+(-1)^a d_v\) | \(a\) is horizontal/cosimplicial degree; the vertical complex is bounded below |
| Vertical cohomology | \(W^{a,q}=H^q(\widehat Q^a(M^\bullet))\) | Cohomology sheaf of the actual completed complex |
| Initial vertical coefficient | \(V^q=W^{0,q}\) | Its ordinary stratification and completed pullback comparisons are extra data until proved |
| Completed stratum | \(C_{\mathrm{str}}^a(V)=\varprojlim_n(P_n^a\otimes_{A,0}V)\) | The coefficient is transported to vertex zero; no replacement by ordinary tensor with an arbitrary infinite limit |
| Finite projection kernel | \(\mathfrak a_n^a=\ker(\widehat P^a\to P_n^a)\) | The actual kernel, not an unproved identification with an ordinary ideal power |
| Universal wedge comparison | \(a_0e\otimes da_1\wedge\cdots\wedge da_a\) | No factorial factor; exterior algebra includes its torsion |
| Completed graph algebra | \(H^q=B\otimes_R A^{\otimes(q+1)},J_q=\ker(H^q\to B/I),C^q=\varprojlim_n H^q/J_q^n\) | Both vertex scalar actions are retained |
| Evaluation flatness | \(E_X\) flat over \(\mathcal O_X\) | Under locally Noetherian base and flat locally finitely presented \(X/S\), proved to imply all-test flatness |
| Horizontal \(\operatorname{Hom}\) | \(\operatorname{Hom}_{\mathrm{Strat}}(E_X,F_X)\) | Full ordinary stratification morphisms, not merely maps preserving the induced connection |
| Frobenius twists | \(X^{(n)}=X\times_{S,F_S^n}S\) | \(F_n:X^{(n)}\to X^{(n+1)}\) is relative Frobenius |
| \(F\)-divided coefficient | \((M_n,F_n^*M_{n+1}\simeq M_n)\) | The entire infinite sequence is data; one Frobenius descent is insufficient |
| Pure ring morphism | \(A\to B\) with \(N\to B\otimes_A N\) injective for every \(N\) | Module purity, not merely universal injectivity of spectra |
| Infinite test-detectable coefficient | \(V=\mathbb F_p[t,t^{-1}]/\mathbb F_p[t]\) | Every element has finite \(t\)-height; no uniform height is assumed |
| Ordinary de Rham complex of a singular ring | Full exterior \(\Omega^\bullet\) | Its degree-two torsion is retained; early truncation changes the complex |
| Legendre first-order basis | \(\omega=dx/y,\eta=x\,dx/y\) | Relative first-order simple-pole reduction uses only \(2\) as a denominator before characteristic-three curvature |
| Right hypersurface resolution | \(P=[D\xrightarrow{-L_f}D]\) in degrees \(-1,0\) | Right \(D\)-modules; multiplication is left multiplication on the chosen free modules |
| Degree \(-1\) endomorphism | \(a\mapsto-L_a\) | Gives \(d(a)=(fa,af)\) in degree zero |
| Degree \(+1\) endomorphism | \(c\mapsto L_c\) | Gives \(d(\alpha,\beta)=\alpha f-f\beta\) |
| \(H^1\) derived hypersurface operators | \(D/(fD+Df)\) | Additive quotient; no quotient algebra is asserted |

## Integral Witt cohomology

| Source notation or choice | Tome notation | Convention |
| --- | --- | --- |
| \(W,W_n\) | \(W(k),W(k)/p^n\) | \(k\) perfect; algebraic closure is stated separately when required |
| Absolute ordinary point | \((\operatorname{Spec}k/\operatorname{Spec}\mathbb Z)_{\mathrm{inf}}\) | Distinct from a point relative to \(k\) or \(W(k)\); its coefficient classification uses perfect Witt vectors |
| Elementary semiperfect chart | \(C=B[x_1^{1/p^\infty},\ldots,x_m^{1/p^\infty}]/(x_1,\ldots,x_m)\) | \(B\) perfect and \(m\) finite |
| Ordinary local test | \(\operatorname{Spec}(A_n/J^r),A_n=W_n(C^\flat),J=\ker(A_n\to C)\) | \(\operatorname{Spec}A_n\) itself need not be an ordinary nilpotent test |
| Perfection covering sheaf | \(h_Y(V,T)=\operatorname{Hom}_X(V,Y)\) | Depends on the closed part; not the representable ambient test \((Y,Y)\) |
| Perfection-cover topology | Auxiliary fpqc topology | Infinite presentation is allowed; it is not silently called fppf |
| Ordinary/crystalline comparison limit | \(R\varprojlim_F R\Gamma_{\mathrm{crys}}\) | A derived limit in \(D(\mathbb Z_p)\), with the Witt scalar twist stated explicitly |
| Witt action on an \(F\)-compatible sequence | \(a(m_r)=(\sigma^{-r}(a)m_r)\) | \(\sigma\) is the Witt Frobenius automorphism |
| Integral bijective-Frobenius summand | \(M^0\) | Constructed through finite-length Fitting summands, retaining \(p\)-torsion |
| Topologically nilpotent complement | \(N\) | For each \(n\), a high \(F\)-power kills \(N/p^nN\); \(F\) need not kill \(N\) itself |
| Continuous étale cohomology | \(R\Gamma_{\mathrm{et}}(X,\mathbb Z_p)=R\varprojlim_n R\Gamma_{\mathrm{et}}(X,\mathbb Z/p^n)\) | The possible \(\varprojlim^1\) term is part of the definition and checked at the top-degree endpoint |
| Dimension vanishing | \(H^i((X/\operatorname{Spec}W(k))_{\mathrm{inf}},\mathcal O)=0\) for \(i>\dim X\) | \(X\) smooth proper over any perfect field; no ordinarity; not a modern PD crystalline vanishing assertion |

The exact Chapter2 packet map is records/CHAPTER02_PACKET_LABEL_MAP.tsv. The legacy label question:witt-base-vanishing is retained as an alias of the resolved historical remark; its mathematics is now cor:ordinary-witt-dimension. All scope changes and physical source versions remain in the inventory records.

## Actual-sheaf comparison counterexample

| Object | Tome notation | Convention |
|---|---|---|
| Original differential | \(D=t\,d/dt+1\) | First-order \(\mathbb Q\)-linear, two rank-one free terms in degrees \(0,1\) |
| First ordinary vertex | \(x=t^{(0)}\) | Scalar action used for completed-complex cohomology |
| Final coefficient displacement | \(u\) | \(t^{(1)}-x\) at degree \(0\); \(t^{(2)}-x\) at degree \(1\) |
| Outer displacement | \(v=t^{(1)}-x\) | Degree \(1\) ordinary-vertex formal parameter |
| Actual coefficient sheaf | \(B=\mathcal O_X[[u]]\) | Sections on \(D(h)\) are \(\mathbb Q[x]_h[[u]]\); no quasi-coherent replacement |
| Prolonged differential | \(\mathcal D=(x+u)\partial_u+1\) | Equals \(\partial_u\) composed with multiplication by \(x+u\) |
| Completed comparison | \(\beta:W\to V[[v]]\) | Induced by finite outer projections; direction opposite the inverse \(\alpha\) when an isomorphism exists |
| Origin local ring | \(R=\mathbb Q[x]_{(x)}\) | \(\widehat R=\mathbb Q[[x]]\) |
| Common-neighborhood series | \(T=\bigcup_{h(0)\ne0}\mathbb Q[x]_h[[v]]\) | Coefficients have poles in a common finite set; denominator exponents may increase |
| Exact obstruction | \(R[[v]]/T\) | Nonzero, with \(v\) acting bijectively |
| Positive coefficient category | Arbitrary \(\mathcal O_X\)-module sheaves with ordinary finite stratification | Completed cohomology need not be quasi-coherent |

## Frobenius, Cartier, restricted PD sites and operator topoi

| Source symbol or construction | Tome notation | Fixed convention |
| --- | --- | --- |
| Relative twist and its projection | \(X^{(p/S)},\operatorname{pr}_1\) | Relative Frobenius is \(S\)-linear; \(\operatorname{pr}_1\) lies over \(F_S\) and need not be \(S\)-linear. |
| Frobenius power of an ideal | \(I^{\langle p^n\rangle}=(a^{p^n}:a\in I)\) | Distinct from ordinary \(I^{p^n}\) and divided-power \(I^{[m]}\); kernel-neighborhood comparison takes \(n\ge1\). |
| Image coefficient ring | \(\Lambda=A[B^p]\) | \(B'\to\Lambda\) can have a nonzero kernel outside the smooth case. |
| Cartier source over the image | \(E_\Lambda^\bullet=\Omega^\bullet_{B'/A}\otimes_{B',F}\Lambda\) | Graded exterior algebra; no quotient de Rham differential is asserted. |
| Basis size | Finite or arbitrary \(p\)-basis \(I\) | Infinite forms and monomials have finite support; the matrix algebra, dual tensor and projector use finite \(I\). |
| Restricted power | \(\xi^{[p]}=\xi\circ\cdots\circ\xi\), with \(p\) factors | Different from scalar \(p\)-linearity; the scaled derivation includes its Ore correction. |
| \(p\)-curvature | \(\psi(\xi)=\nabla_\xi^p-\nabla_{\xi^{[p]}}\) | Integrable connection; intrinsic additive Frobenius-semilinear map. |
| Tensor target | \(F_B^*\Omega^1\otimes\operatorname{End}(M)\) | Requires finite locally free cotangent module here; not the ordinary \(p\)th tensor power. |
| Horizontal projector | \(P=\prod_i\sum_{j<p}(-x_i)^jN_i^j/j!\) | Coefficient extraction, not substitution \(x_i=0\). |
| Relative fixed-form equation | \(C\omega=\kappa\omega\) | \(\kappa\) is Frobenius semilinear; it equals \(C_{\mathrm{abs}}\omega=\omega\) over a perfect reduced coefficient field. |
| Line variation | \(\psi_{\nabla_0+\omega}-\psi_{\nabla_0}=\iota(\kappa\omega-C\omega)\) | Flat reference connection; its own \(p\)-curvature need not vanish. |
| Positive local logarithm | \(\omega=d\log v\) for \(d-\omega\) | For \(d+\omega\) a horizontal unit \(u\) gives \(\omega=-d\log u\). |
| Picard \(p\)-torsion | \(\operatorname{Pic}(X)[p]\) | Group of line-bundle classes; not the whole possibly nonreduced torsion group scheme. |
| Finite-target differential | \(\Omega^f=\Omega/\bigcap\{\text{finite-target kernels}\}\) | Finiteness is an extra property; continuity does not identify it with unrestricted algebraic differentials. |
| Weighted cutoff | \(mJ^{[r]}=0\), equivalently some \(N!J^{[N]}=0\) | Distinct from eventual vanishing of every single divided-power operation. |
| Weighted quotients | \(D_N=D/(N!J^{[N]})\) | Use their actual differential modules; differentiation can lower the filtration. |
| Uniform operation cutoff | \(\gamma_m(z)=0\) for all \(m>N\) and all local \(z\in J\) | Polarization implies \(J^{N+1}=0\); this is the restricted DR-site convention. |
| Locally retracting test | \(\mathrm{DRst}\) | Existence of local \(S\)-retractions; no selected retraction in object data. |
| Higher diagonal | \(\Delta^{(\nu)}(i,j)\) | \(\nu+1\) vertices, ordinary diagonal order \(i\) and uniform PD-operation cutoff \(j\). |
| Global diagonal coefficient | \(E^\nu=\varprojlim_n\mathcal O_{\Delta^{(\nu)}(n,n)}\) | Actual Zariski sheaf limit; quasi-coherence is not inferred. |
| Parallel-arrow topos | \(\mathcal L(\alpha,\beta)\) | \(\theta:\alpha^*E\to\beta^*E\); \(\mathcal L^\times\) requires \(\theta\) invertible. |
| Outgoing universal datum | \(\phi:X\to Y,\alpha^*\phi^*\to\beta^*\phi^*\) | Inverse-image variance determines the corresponding geometric \(2\)-cell. |
| Single-operator category | \(\mathcal L_f=\mathcal L(f,1)\) | \(\theta:f^*E\to E\); exact free object is \(\bigoplus_{n\ge0}(f^*)^n A\). |
| Underlying direct-image mate | \(U_Yv_*\to g_{0*}U_X\) | Always defined; invertibility requires the stated single-operator/mate hypotheses. |
| Formal finite-order operators | \(\bigcup_d\varprojlim_r D_{\le d,r}\) | One order bound precedes the inverse limit; different from \(\varprojlim_r\bigcup_d\). |
| Rational operator coefficients | \(\mathcal O_{\mathrm{formal}}[1/p]\)-coherent modules | Distinct from coherence only over \(\widehat D\) or \(D^\dagger\). |
| Integral torsion example | \(Q_T=\mathcal O_T/p\) | Actual finitely presented crystal on every test; \(\operatorname{End}_{\mathrm{Inf}}(Q)=k\) and \(\operatorname{End}_{\mathrm{Crys}}(Q)=k[x^p]\) on \(\mathbb A^1_k\). |
| Frobenius transform | \(\zeta=dF/p;E=F^*E'\) | Chosen compatible lifts, complete coefficient category, quasi-nilpotence for equivalence/strict comparison. |
| Strict quasi-isomorphism | Reduction modulo every \(p^n\) is a quasi-isomorphism | Ogus Definition 7.2.2; not an unrestricted derived-complete replacement. |

Exact current label maps: records/CH03_CARTIER_SECTION_TARGET_MAP.tsv; records/CHAPTER03_CRYSTALLINE_FRAGMENT_LABEL_MAP.tsv; records/CHAPTER03_AP_FT_LABEL_TARGET_MAP.tsv. Physical source versions retain their separate identities in records/CHAPTER03_SOURCE_PHYSICAL_VERSIONS.tsv.

Chapter3 added crosswalk: Berthelot \(P^n_{X,(m)}\) and \(D^{(m)}\) retain fixed level \(m\) and all finite orders \(n\); their scalar directions are specified at rem:ch03-ct-fixed-level-operators. In ex:ch03-two-frobenius-lifts, angle brackets mean \(2\)-adic restricted series and double brackets the \(t\)-adic formal ring; \(T\) is the explicit coordinate \(2\)-connection operator, not a declaration of a stronger published quasi-nilpotence convention. In ex:ch03-ct-elliptic-two, \(\eta=dx/x,s=y+1\) at \((0,1)\), and \(u=X/Y,v=Z/Y\) at infinity.

## Chapter 4 scoped conventions — reviewed 7 December 2026

These additions are tied to the exact production and source receipts in the admitted Chapter4 snapshot20261207T175340Z. They do not replace earlier conventions.

| Object or convention | Exact meaning and printed locus |
|---|---|
| Contravariant Dieudonné module | \(F\) is \(\sigma\)-linear, \(V\) is \(\sigma^{-1}\)-linear, and \(FV=VF=p\). Integral adjoints are \((F^D\ell)(x)=\sigma(\ell(Vx))\) and \((V^D\ell)(x)=\sigma^{-1}(\ell(Fx))\); prop:ch04-integral-adjoints. |
| Historical covectors versus Oda/BBM | Historical stage \(W_n\) has scalar \(\sigma^{1-n}\); the Oda slot ending at \(u_{-1}\) has \(\sigma^{-n}\). Restriction through \(\sigma^{-1}\) accounts for the global twist. The actual comparison is \(M^\sigma=D\), with conventions stated in thm:ch04-btf-witt-comparison; no unqualified equality of normalizations. |
| Two left products in coefficient duality | The coefficient functional distinguishes the bimodule sides. The converted left action and twisted adjoints are the printed formulas in prop:ch04-coefficient-bimodule; a pair of left actions is not automatically a bilinear pairing. |
| Tate flatness versus scheme flatness | \(\Lambda_n=\mathbb Z/p^n\)-module-sheaf flatness is distinct from flatness of a representing group over \(S\). prop:ch04-tate-criterion; new level-two statements retain both hypotheses. |
| Two kernel notations | \(G[i]_p\) means \(\ker[p^i]\); Frobenius neighbourhood \(G[i]_F\) means \(\ker(F^i:G\to G^{(p^i)})\). Twists are part of the target; the \(n=1\) endpoint is separate. |
| Full extension, formal completion, Lie module | These occupy three different PD domains, including the \(p=2\) boundary. Use thm:ch04-btf-three-scopes and its actual Kummer-extension triple. |
| Sheaf \(\operatorname{Ext}\) and global \(\operatorname{Ext}\) | Local finite-group \(\operatorname{Ext}\) vanishing in the Witt-covector sheaf does not imply global \(\operatorname{Ext}\) vanishing. thm:ch04-we-finite-ext and cex:ch04-we-global-ext. |
| Finite and completed duals | Continuous dual of a sequential inverse limit of finite-dimensional \(k\)-spaces uses the inverse-limit topology; arbitrary inverse diagrams and finite-length \(W\) analogues are not supplied by that proof. prop:ch04-c43-continuous-sequence-dual. |
| Geometric points and rational points | The ordinary fixed-vector comparison is geometric and Galois-equivariant. Rational points are Galois invariants; no literal rational-point identity replaces the geometric comparison. thm:ch04-geometric-p-torsion. |
| Ordinary stratifications | The stratifications constructed from unit local systems are canonical for the ordinary \(F,V\) linear algebra. They are not identified with the Gauss–Manin/crystalline stratification of a nonisotrivial family. |
| Identity components | The ordinary finite-type identity component descends and commutes with field extension. A geometric reduced identity subgroup may fail to descend as an embedded subgroup over an imperfect field. Abstract forms and embedded subgroup descent differ. |
| \(V\) monic and \(F\) epic | Ambient finiteness and subgroup/quotient directions matter. \(V\) monic excludes \(V\)-nilpotent subgroups; \(F\) epic excludes \(F\)-nilpotent quotients. The broader statements require the precise finite-type or finite hypotheses in the C43 supplement. |
| Enriched co-Lie data | The declared ordinary saturated height-one category has its own proved equivalence and descent. Genuine affine enrichment is canonical at the stated normalization. Globally, a normalized \(\beta\) exists exactly when the printed Postnikov obstruction vanishes; its choices form the stated splitting torsor. Genuine nonzero examples for \(p\ge5\) and \(p=2\) refute universal split-middle comparison. Unspecified historical enhancements remain distinct. |
| Historical \(\Phi,C,u\) | These symbols retain the uncompleted source meaning on129/107–110. The written degeneration is not retroactively declared to be the unfinished historical example. |

## Chapter 5: deformation and explicit integral conventions

These conventions refer to the precise objects and hypotheses at the printed labels. A symbol used for two different objects in the source is distinguished here; the crosswalk does not complete an unspecified historical category.

| Object or convention | Exact meaning and printed locus |
|---|---|
| Derived co-Lie complex | \(\ell_G=Le_G^*L_{G/S}\) uses cohomological grading. A derived dual means \(R\operatorname{Hom}(-,\mathcal O_S)\). The finite-group complex \(\Delta_S(G)\) has amplitude \([0,1]\); its Hodge triangle is \(\ell_G[-1]\to\Delta_S(G)\to\ell_{G^D}^\vee\to\ell_G\). See thm:ch05-delta-all-bases. |
| Canonicity of \(\Delta\) | Extension of the specified abelian-presentation functor, including its chain maps and compositions, through the indicated local localization. Arbitrary base change is derived base change. This is not uniqueness among arbitrary objectwise assignments; thm:ch05-delta-all-bases. |
| Classical module versus finite-group de Rham complex | The co-Lie tensor formula uses the classical Dieudonné module \(M(G)\), with its printed twist. Substitution of \(\Delta(G)\) is a separate false assertion; cor:ch05-l6-whole-claim. |
| Complete base | \(A=\varprojlim_N A/p^N A\), with \(A_N=A/p^N A\); no noetherianity or bounded \(p\)-torsion assumption. \(P_A(G_0)=\varprojlim_N D(G_0)_{A_1,A_N}\) uses the canonical divided powers on \(pA_N\); def:ch05-hodge-pairs. |
| Hodge-pair variance | \(D\) is contravariant, but a morphism of Hodge pairs is oriented by its group map \(f_0:G_0\to H_0\), subject to \(D(f_0)(F_H)\subseteq F_G\). The functor from BT groups to the defined pair category is covariant; def:ch05-hodge-pairs. |
| Isogeny localization | \([1/p]\) localizes additive \(\operatorname{Hom}\) groups. It does not add unchosen lattices to objects. Integral full faithfulness has the exact dyadic exception in thm:ch05-complete-reconstruction. |
| Three PD scopes | For a PD ring \((B,I,\gamma)\) with \(p^N B=0\), the full BBM crystal gives deformation equivalence for geometrically connected groups, geometrically dual-connected groups, or all groups when some \(I^{[m]}\) vanishes locally. No canonical-\(p\) compatibility is imposed in this statement; thm:ch05-three-deformation-scopes. |
| Nil, nilpotent and PD-nilpotent | The preceding PD ideal is automatically nil, which does not imply a nilpotent ideal. Bounded PD filtration means eventual vanishing of \(I^{[m]}\); it is distinct from pointwise vanishing of operations. Dual-connected excludes a multiplicative subgroup part, not multiplicative quotients; thm:ch05-three-deformation-scopes. |
| Character group and its co-Lie complex | \(D(M)=\operatorname{Hom}(M,\mathbb G_m)\) for a locally constant abelian group sheaf; \(\ell_{D(M)/S}=\mathcal O_S\otimes_{\mathbb Z}^{L}M\). The general formula permits \(M\) not finitely generated; thm:ch05-gchar-general. |
| Coefficient-class hypotheses | For \(\Lambda=\mathbb Z/n\) the degree-two obstruction statement uses a finite locally free \(\Lambda\)-local system \(M\) and \(E=M\otimes_\Lambda\mathcal O_S\), with \(\mathcal O_S\) a \(\Lambda\)-algebra. The triangle \(E[1]\to\ell\to E\to E[2]\) needs no flatness of \(\mathcal O_S\) over \(\Lambda\); thm:ch05-gchar-nonflat. |
| Lift-defect sign | With chosen integral lifts \(A_g\) and conjugation coefficients, \(c_{\mathrm{lift}}(g,h)=((A_gA_h-A_{gh})/n\bmod n)\rho(gh)^{-1}\). The displayed positive Yoneda convention gives \(\kappa_\Lambda(M)=-[c_{\mathrm{lift}}]\); prop:ch05-gchar-lift-sign. |
| Representation obstruction and coherent obstruction | The class \(\kappa\) in group/topos cohomology maps to \(\xi\in\operatorname{Ext}_{\mathcal O}^2(E,E)\). Its nonzero image is part of the surface construction; full monodromy alone is insufficient. Prime-field \(\operatorname{GL}\) section exceptions are not an \(\operatorname{SL}\) list or an extension-field list; thm:ch05-colie-surface, prop:ch05-general-linear-sections, prop:ch05-colie-norm-threefold. |
| Representability test category | Local finite type is retained in the generic local-modularity repair. In the counterexample over \(\mathbb F_p[[t]]\), \(H(R)=\{x:x^p=0\text{ and }x=tax\text{ for some }a\in R\}\). Complete-adic continuity does not force generization of universal local data; ch05:repr-finite-type-repair, ch05:repr-H-counterexample. |
| Marked local families | Local abelian schemes include chosen isomorphisms for every generization, with identity and composition compatibilities. The base is reduced and locally noetherian and locally has a finite geometrically unibranch cover. The theorem does not assume finite normalization; ch05:repr-local-family-effectivity. |
| Entire extension, completion and Lie | An entire universal fppf extension, its formal completion and its Lie crystal are different comparison objects. Messing's canonical PD transport uses the specified exponential normalization; arbitrary maps with the same reduction are not thereby unique; prop:ch05-ue-pd-scope. |
| Vector group convention | \(\mathbb V(N)=\operatorname{Spec}\operatorname{Sym}(N^\vee)\), so its sections are \(N\). For an abelian scheme in characteristic zero, the coefficient of \(E(A)\) is \(W=(R^1f_*\mathcal O_A)^\vee=\omega_{A^\vee}\), and \(\operatorname{Lie}E(A)=H_{\mathrm{dR}}^1(A)^\vee\); prop:ch05-compound-coefficient-dual. |
| Linearity and rigidity | Preserving the vector subgroup does not imply that its induced morphism is linear over the base. For the stated BT-by-vector extension, fixing both endpoints gives rigidity; the universal-extension variant requires linearity on its vector kernel; prop:ch05-ue-nonlinear-automorphism, cor:ch05-ue-fixed-endpoint-rigidity. |
| Ordinary parameter lattice | With fixed split origins, \(T=T_p(M_0)\) is the étale lattice and \(U=T_p(N_0^D)\) the dual multiplicative lattice. Parameters are \(\operatorname{Hom}_{\mathbb Z_p}(T,\widehat N)=\operatorname{Hom}_{\mathbb Z_p}(T\otimes U,\widehat{\mathbb G}_m)\); the character lattice is \(T\otimes U\). A compatibility condition without origins is a torsor fibre, possibly empty; thm:ch05-ordinary-extension-parameters, cor:ch05-extension-compatibility-locus. |
| Weil–Barsotti coefficients | For an abelian scheme \(A\) and a finite-type group \(T\) of multiplicative type, \(\operatorname{Ext}_{\mathrm{fppf}}^1(A,T)=\operatorname{Hom}_{\mathrm{fppf}}(X^*(T),A^\vee)\). The locally constant character group is finitely generated and may have torsion. \(A^\vee\) represents \(\operatorname{Pic}^0\), not all of \(\operatorname{Pic}\); thm:ch05-weil-barsotti-multiplicative-coefficients, prop:ch05-picard-component-correction. |
| Integral versus isogeny splitting | In the bounded-kernel statement, the commutative kernel is killed by \(p^N\) and \([p^N]\) on the quotient is epimorphic. The resulting pullback splitting is not an integral splitting of the original extension. Finite locally free quotient torsion supplies the stated isogeny; prop:ch05-bounded-kernel-isogeny-splitting. |
| Lubin–Tate scalar copies | \(K/\mathbb Q_p\) is finite, \(A=\mathcal O_K,v_K(b)=1,e=v_K(p)\), and \(f=[k:\mathbb F_p]\). The acting uniformizer \(a=\pi\otimes1\) differs from the base uniformizer \(b=1\otimes\pi\); elementary exponents use \(v_K\). See ch05-lt-proof-0. |
| Integral coefficient dual | \(L=\operatorname{Hom}_{\mathbb Z_p}(\Omega,\mathbb Z_p)\), before any scalar identification. For \(\Omega=A\), a trace realization retains the inverse different. The rational comparison is normalized by the identity at the special parameter; ch05-lt-comparison. |
| Three ramification endpoints | Maximal-ideal ordinary divided powers preserve the ideal iff \(e\le p-1\); their finite quotients are nilpotent when \(e<p-1\), with failure at equality. The specified full lattice comparison agrees iff \(e\le p\), while the tangent exponent is zero for every \(e\); ch05-lt-pd, ch05-lt-smith. |
| Period weights and generators | Weight \(+1\) denotes \(C(1)\). Scalar period solutions form \(K^\times\)-torsors in the stated invariants field. Finite-level generators form \((A/\pi^m)^\times\)-torsors; compatible generators form an \(A^\times\)-torsor. The stated reciprocity convention sends a unit \(u\) to \([u^{-1}]\); ch05-lt-periods, ch05-lt-torsion. |
| Truncated co-Lie endpoints | \(n_G=H^{-1}(\ell_G)\) and \(\omega_G=H^0(\ell_G)\). Over \(p^N\mathcal O_S=0\), the assertions retain level \(n\ge N\), cross-map zero bound \(n-n'\ge N\), and the boundary identification at \(n\ge2N\); ch05-lt-colie. |
| Cyclic display | \(R=W(k),q=p^h\), and a nonempty proper type \(A\subset\mathbb Z/h\) has size \(m\) and complement size \(\ell=h-m\). Units \(u_i\) are arbitrary Witt units. The dual has type \(A^c\) and reciprocal \(u_i\) at the same starting vertex; prop:ch05-cyclic-model. |
| Display completion and coordinates | The specified Zink completion uses the displayed cokernel of \(F_1-1\) on nilpotent augmentation ideals, followed by the stated limits. A modified binary display convention is not silently substituted. Teichmüller coordinates and tangent-normalized invariant derivations are fixed; def:ch05-completion. |
| Weighted slopes and affine losses | \(s=1/(p-1),r_i=\sum_{a\in A}p^{[i-a]_h}/(p^h-1),c_i=s-r_i\). Here \([i-a]_h\) is the representative in \(\{0,\ldots,h-1\}\). The coefficientwise loss is \(\ell=h-m\); the Honda-dual mixed loss is one. These quantities refer to the specified coordinates; thm:ch05-cyclic-divisibility, thm:ch05-honda. |
| Poincaré frame and scalar | The primitive biextension frame is normalized on the axes and under the stated root-of-unity action. In the nonunit theorem, \(p\) is odd, \(h\ge3,\kappa=p^a\lambda\) with \(a\ge1\) and \(\lambda\) a unit, and \(j\) is the first unit index of the primitive direction. Integral prefactors satisfy a uniform bound; equality for every prefactor is not asserted; thm:ch05-poincare-nonunit. |
| Amitsur boundary | For \(I^2=0,J^q=IC^q,C_0=H^0(\overline C)\) and \(H=H^1(J)\), the additive and unit kernels are \(H/\delta(C_0)\) and \(H/\delta_{\log}(C_0^\times)\) respectively, where \(\delta_{\log}(u)=u^{-1}\delta(u)\); prop:amitsur-square-zero-boundary-comparison. |
| Elliptic analytic sign | \(\operatorname{Im}(\omega_2/\omega_1)>0,\zeta'=-\wp\), with quasiperiods \(\eta_i\). In the displayed row convention the period determinant is \(\omega_1\eta_2-\omega_2\eta_1=-2\pi i\); prop:ch05-compound-elliptic-periods. |
| Picard–Fuchs operator order | In \(P=\sum_j a_j\partial^j\), coefficients act on the left. The eliminating character uses the displayed Gauss–Manin pairing and is independent of the chosen universal-extension lift; thm:ch05-compound-picard-fuchs-character. |
| Joint \(F,V\) words | Over \(K_0=W(k)[1/p]\), \(F\) is invertible \(\sigma\)-linear and \(V=p^iF^{-1}\) for fixed \(i\ge0\). Boundedness means all finite joint words applied to one basis lie in one bounded lattice; separate single-operator orbit assertions are not substituted; prop:ch05-compound-joint-orbit. |
| Positive ordinary Kummer parameter | The pushout convention is \(1\mapsto q\). At \(N=p^n\), the \(i\)-th component has \(X_i^N=q^{-i}\), and multiplication has carry factor \(q\). The sign is part of the marked parameter convention; prop:ch05-compound-ordinary-kummer. |
| Genus-two Cartier/Frobenius matrices | On \(C:y^2=x^6-x^4-1\) in characteristic three, in the printed differential basis Cartier is \(\sigma^{-1}\)-linear with \(M=\operatorname{diag}(0,2)\). Coherent Frobenius is \(\sigma\)-linear with \(H=(M^\sigma)^t=M\); stable rank, rather than an unqualified matrix rank, is the general \(p\)-rank convention; ch05-genus2-mixed-matrices. |
| Product and formal comparison | The ordinary and supersingular quotients give an étale isogeny and an isomorphism of formal completions. The Jacobian is not an unpolarized elliptic product. Its existence does not establish the separate \(p\)-rank-zero formal-isogeny or open-simple-locus proposals; ch05-genus2-mixed-explicit, ch05-genus2-mixed-scope. |
