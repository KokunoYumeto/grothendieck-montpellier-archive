# A sufficient epsilon-signed graded-monoid kernel theory

## Status, chronology and exposure

**Result:** A coherent central sign element gives an addition-free graded-monoid kernel calculus with odd components and even pushforward shifts. Its tensor operation obeys epsilon-interchange. The full construction is an enriched graded tensor category, not an ordinary symmetric monoidal category after simply forgetting signs.

The parent supplied the candidate epsilon axioms. This derives a sufficient formulation; it does not reconstruct the uniquely intended missing manuscript axioms or assert literature priority.

Prior exposure is recorded in abstract_kernel_before_source.md and abstract_kernel_source_comparison.md. In particular, the agent has already read the supplied transcription of scan 11:019. No new inherited epsilon-monoid proof or source treatment was opened before saving this derivation. During this stage another agent sent a summary of a separate Hua special-target naturality result and a source locator. That file was not opened; the message is incidental exposure to a different result, not a premise here.

A contemporaneous clock reading was **2026-12-05 12:58:47 UTC**. The model was inherited without override. No chapter or master file was edited.

## 1. Complete sufficient axioms

A graded monoid is a family of sets \(A^i\), with associative products \(A^i\times A^j\to A^{i+j}\) and a unit in \(A^0\). Its total set is the disjoint union of the components. No additive operation is assumed.

Let \(\mathcal C\) have a terminal object \(e\) and finite products. Each \(X\) has such a graded monoid \(A(X)\), and every \(f:X\to Y\) has a functorial degree-zero unital multiplicative pullback \(f^*:A(Y)\to A(X)\).

Choose a central element
\[
\varepsilon\in A^0(e),\qquad \varepsilon^2=1,
\qquad \varepsilon_X=\pi_X^*\varepsilon.
\]
Require, for homogeneous elements,
\[
\boxed{ab=\varepsilon_X^{\,|a||b|}ba.}
\tag{1}
\]
The pulled-back sign is central and has square one. Functoriality gives
\[
f^*\varepsilon_Y=\varepsilon_X.
\tag{2}
\]
Exponents are read modulo two. Epsilon may act nontrivially on an even-degree component: swapping two odd factors acts on their even-degree product.

Let \(\mathcal P\) contain all isomorphisms, projections and diagonals, and be closed under composition and products. Choose even dimensions
\[
d_e=0,\qquad d_{X\times Y}=d_X+d_Y,\qquad d_X\in2\mathbb Z.
\]
For \(f:X\to Y\) in \(\mathcal P\), give a homogeneous set map
\[
f_*:A^i(X)\to A^{i+d_Y-d_X}(Y).
\]
Require identity and composition functoriality, and \(f_*=(f^{-1})^*\) for isomorphisms.

Require the right projection formula
\[
f_*(a f^*b)=(f_*a)b.
\tag{3}
\]
The useful explicit sign-coherence condition is
\[
f_*(\varepsilon_Xa)=\varepsilon_Y f_*a.
\tag{4}
\]
**Condition (4) follows from the full conditions (2)–(3):** take \(b=\varepsilon_Y\) in (3) and use centrality. Thus equivariance is a displayed coherence check, not an independent extra axiom in this presentation.

Require exchange for the actual independent-factor product squares:
\[
(\mathrm{id}_Y\times g)^*(f\times\mathrm{id}_V)_*
=(f\times\mathrm{id}_U)_*(\mathrm{id}_X\times g)^*
\tag{5}
\]
for \(f:X\to Y\) in \(\mathcal P\) and arbitrary \(g:U\to V\).

For agreement with specified pushforwards, also require the actual graph-diagonal square, for \(f\in\mathcal P\):
\[
(f\times\mathrm{id}_Y)^*\Delta_{Y*}(c)
=\Gamma_{f*}(f^*c).
\tag{6}
\]
Here \(\Gamma_f=(\mathrm{id}_X\times f)\Delta_X\) belongs to \(\mathcal P\). These equations have matching degrees. No arbitrary self-intersection exchange is imposed.

If instead one imposes stability under every existing base change while including every diagonal and projection, then \(\mathcal P\) is all maps: every graph is a diagonal base change, and \(f=p_Y\Gamma_f\). A selected input class uses the restricted exact-square list (5)–(6).

## 2. Coherent degreewise involutions and both projection formulas

Define the global parity involution by
\[
\boxed{\sigma_X(a)=\varepsilon_X^{\,|a|}a.}
\tag{7}
\]
It preserves degree, squares to the identity, and is the identity on even components. It is multiplicative:
\[
\sigma_X(ab)=\varepsilon_X^{|a|+|b|}ab
=\sigma_X(a)\sigma_X(b).
\tag{8}
\]
This is a statement about the whole graded monoid; an individual component is not being treated as an internally closed monoid.

Pullback commutes with \(\sigma\), by (2). Pushforward does too, because its shift \(\delta=d_Y-d_X\) is even:
\[
f_*\sigma_X(a)=\varepsilon_Y^{|a|}f_*a
=\varepsilon_Y^{|a|+\delta}f_*a
=\sigma_Y(f_*a).
\tag{9}
\]

The left projection formula follows from (1), (3), and (4):
\[
\begin{aligned}
f_*(f^*b\,a)
&=f_*(\varepsilon_X^{|a||b|}a f^*b)\\
&=\varepsilon_Y^{|a||b|}(f_*a)b\\
&=\varepsilon_Y^{|a||b|+(|a|+\delta)|b|}b f_*a\\
&=b f_*a.
\end{aligned}
\tag{10}
\]
The last step uses evenness of \(\delta\). With an odd shift the same calculation leaves \(\varepsilon_Y^{\delta|b|}\); it cannot be discarded.

The supplied epsilon action is stronger data than an unspecified list \(\sigma^i\). For example, on an entirely even monoid all the involutions in (7) are identities, although epsilon itself can still act nontrivially. No equivalence with every possible completion of the unfinished degreewise-involution proposal is claimed.

## 3. Kernel category without addition

Put
\[
\operatorname{Hom}_{\mathsf K_A}^{\,r}(X,Y)
=A^{d_X+r}(X\times Y),
\]
and take the disjoint union of these sets for the total Hom set. Define
\[
\boxed{L\star K=(p_{XZ})_*(p_{YZ}^*L\,p_{XY}^*K),}
\qquad
\delta_X=\Delta_{X*}(1_X).
\tag{11}
\]
The later kernel is on the left. The identity kernel has internal degree \(d_X\), hence even parity and correspondence degree zero.

For three composable kernels, both parenthesizations equal
\[
(p_{XW})_*
\bigl(p_{ZW}^*M\,p_{YZ}^*L\,p_{XY}^*K\bigr)
\tag{12}
\]
on the fourfold product. To obtain either expression, use (5) to move the inner integration to that product, (3) or (10) to move the retained outside factor inside without changing the order \(M,L,K\), and pushforward functoriality. No odd kernels are interchanged. Thus there is no epsilon factor in associativity.

For the right unit, the pullback of \(\delta_X\) to \(X\times X\times Y\) is \((\Delta_X\times\mathrm{id}_Y)_*1\), by (5). The projection formula restricts the adjacent kernel to that diagonal, and projection from it is the identity. The left unit uses \(\mathrm{id}_X\times\Delta_Y\). Hence
\[
\delta_Y\star K=K=K\star\delta_X.
\tag{13}
\]
These are identities of kernels, not deductions from faithful actions.

Convolution has internal degree \(|L|+|K|-d_Y\), so correspondence degrees add. The total Hom sets therefore form an ordinary category with a grading. No addition, Künneth decomposition, perfectness, or action faithfulness has entered the argument.

## 4. Actions and graphs

For a homogeneous kernel,
\[
T_K(a)=(p_Y)_*(Kp_X^*a)
\tag{14}
\]
has degree \(|K|-d_X\). The ordered triple-product computation gives
\[
T_{L\star K}=T_LT_K,\qquad T_{\delta_X}=\mathrm{id}.
\tag{15}
\]
Again, the order of odd factors does not change.

For every \(f:X\to Y\), define
\[
G_f=(f\times\mathrm{id}_Y)^*\delta_Y.
\tag{16}
\]
Pulling \(K=K\star\delta_Y\) back in its source factor and applying (5) gives
\[
K\star G_f=(f\times\mathrm{id})^*K.
\]
It follows that \(G_g\star G_f=G_{gf}\). The analogous output-factor identity, or direct projection base change, gives \(T_{G_f^t}=f^*\). These graph kernels are even.

For \(f\in\mathcal P\), (6) at the unit identifies \(G_f=\Gamma_{f*}1\). Then
\[
T_{G_f}(a)
=p_{Y*}\bigl(\Gamma_{f*}1\,p_X^*a\bigr)
=p_{Y*}\Gamma_{f*}a=f_*a.
\]
For a map outside \(\mathcal P\), the canonical graph transfer still exists, but is not mislabeled as an originally specified pushforward.

## 5. Exterior products and every sign

For classes set \(a\boxtimes b=p_X^*a\,p_Y^*b\). Product exchange and the two projection formulas give
\[
(f\times g)_*(a\boxtimes b)=f_*a\boxtimes g_*b
\tag{17}
\]
for \(f,g\in\mathcal P\). Factor \(f\times g\) into the two maps acting on separate factors. Each retained factor is taken outside on its existing side, so no odd-degree push map crosses an element.

For kernels use the source-source-target-target order and multiply the first kernel before the second:
\[
K\boxtimes L=q_{XY}^*K\,q_{UV}^*L.
\]
Epsilon below denotes its pullback to the object containing the expression.

The full interchange law is
\[
\boxed{
(K_2\boxtimes L_2)\star(K_1\boxtimes L_1)
=\varepsilon^{|L_2||K_1|}
 (K_2\star K_1)\boxtimes(L_2\star L_1).
}
\tag{18}
\]
The left integrand is \(K_2L_2K_1L_1\). Moving \(L_2\) past \(K_1\) gives the displayed factor. Equivariance (4) transports it through integration; (17) then separates the convolutions. Since dimensions are even, these internal-degree parities equal correspondence-degree parities.

Similarly,
\[
\boxed{
T_{K\boxtimes L}(a\boxtimes b)
=\varepsilon^{|L||a|}
 T_K(a)\boxtimes T_L(b).
}
\tag{19}
\]
This moves \(a\) past \(L\) once. It is an identity on external-product inputs, not a spanning assertion.

For \(K^t=\tau^*K\),
\[
\boxed{
(L\star K)^t=\varepsilon^{|K||L|}K^t\star L^t.
}
\tag{20}
\]
Swapping the end factors leaves the opposite kernel order. One interchange gives the sign, and (4) transports it through the middle pushforward.

The symmetry graph obeys
\[
G_{\tau_{Y,V}}\star(K\boxtimes L)
=\varepsilon^{|K||L|}
 (L\boxtimes K)\star G_{\tau_{X,U}}.
\tag{21}
\]
Products of identities and graph kernels have the expected product formulas by (17). All coherence kernels are even. Transposition preserves parity, but its correspondence degree changes from \(r\) to \(r+d_X-d_Y\). No unqualified integer-degree-zero transpose functor is asserted when dimensions differ.

## 6. Scalars and enrichment

The terminal object gives \(\operatorname{End}_{\mathsf K_A}(e)=A(e)\) as a graded multiplicative monoid. For \(r\in A(e)\), let
\[
rK=\pi_{X\times Y}^*(r)K.
\]
The projection formula gives, for homogeneous elements,
\[
(rL)\star K=r(L\star K),\qquad
L\star(rK)=\varepsilon^{|L||r|}r(L\star K).
\tag{22}
\]
In particular, epsilon has degree zero and
\[
(\varepsilon L)\star K
=L\star(\varepsilon K)
=\varepsilon(L\star K).
\tag{23}
\]
The exterior kernel product has the analogous balancing property. Thus one global sign acts compatibly at every source and target. Degree-zero scalars are ordinarily central; arbitrary homogeneous scalars are epsilon-graded central. No additive module-linearity assertion is made.

For an epsilon-enriched stable subtheory, require its terminal submonoid to contain epsilon. Pullback and multiplication then make every component epsilon-stable. Without this requirement, a subcategory of the underlying category need not retain the sign enrichment.

Equation (18) is not unsigned interchange when epsilon acts nontrivially. The full tensor operation is therefore not an ordinary bifunctor after merely forgetting the signs. A precise addition-free enrichment is as follows.

Let \(\mathsf S_\varepsilon\) consist of graded sets with a degree-zero involution \(m\mapsto\varepsilon m\), and equivariant degree-zero maps. Define
\[
M\otimes_\varepsilon N
=(M\times N)/((\varepsilon m,n)\sim(m,\varepsilon n)).
\]
It has total degree and a residual epsilon action. Its unit is \(C_2\), concentrated in degree zero. On homogeneous elements define
\[
\beta([m,n])=\varepsilon^{|m||n|}[n,m].
\tag{24}
\]
The balancing relation makes this well defined. The square of the symmetry is the identity, and its hexagon is the elementary parity identity
\(|m|(|n|+|p|)=|m||n|+|m||p|\). Thus this is a symmetric monoidal category of graded signed sets, with no additive structure.

Each regraded kernel Hom set is an object of \(\mathsf S_\varepsilon\). Equation (23) makes composition a map out of the balanced tensor product. The enriched identity map from \(C_2\) sends its two elements to \(\delta_X\) and \(\varepsilon\delta_X\). Equations (12)–(13) give enriched associativity and units.

The exterior product is an enriched tensor operation; the enrichment's symmetry contributes precisely (18). Product-isomorphism graph kernels give object coherence, and (21) gives graded naturality. This is the precise epsilon-symmetric graded category statement.

Honest ordinary symmetric monoidal categories can instead be obtained by restricting to even correspondence-degree arrows, or by quotienting every Hom set by epsilon. In the first case all interchange signs are one; in the second they become equalities. These are modifications, not assertions about the full unsigned underlying structure.

## 7. A real positive model with tagged zeros

Take
\[
H=\Lambda_{\mathbb Q}(x,y),\quad |x|=|y|=1,\quad \kappa(xy)=1.
\]
Use \(H_n=H^{\otimes n}\), product traces of dimension \(2n\), finite-set coordinate pullbacks, and their trace-adjoint pushforwards. The even-trace tensor construction was proved in the earlier saved derivation. All pushforward shifts are even; product-square exchange follows by tensor adjunction.

Retain only homogeneous multiplicative data:
\[
A^q(n)=\{(q,a):a\in H_n^q\}.
\tag{25}
\]
Degree tags are part of the elements. Zero has a distinct tagged copy \(0_q=(q,0)\) in every degree, and \(0_p a_q=0_{p+q}\). Pullback sends \(0_q\) to \(0_q\), and a pushforward of shift \(\delta\) sends it to \(0_{q+\delta}\). Thus nilpotent products and zero outputs remain typed. No single ungraded zero is assigned incompatible degrees.

Set epsilon equal to \((0,-1)\) at the terminal scalar algebra. Its pullback is \(-1\) in every tensor power. Epsilon-commutativity is ordinary exterior-algebra graded commutativity; all linear pushforwards are epsilon-equivariant. Addition constructs and computes this model, but is not retained as an operation or used as an axiom of the monoid theorem.

Graph exchange can be checked directly, so the positive model does not depend on assuming arbitrary Cartesian exchange. Let \(\phi:B\to A\) be a degree-zero algebra pullback between these tensor powers, and choose a homogeneous right-dual basis \((e_i),(e^i)\) of \(B\). The diagonal is
\[
\Delta_B=\sum_i(-1)^{|e_i|}e_i\otimes e^i.
\]
Pair \((\phi\otimes\mathrm{id})\Delta_B\) against \(a\otimes b\) on the left. The product sign is \((-1)^{|b||e_i|}\), and the displayed diagonal sign is \((-1)^{|e_i|}\). On the support of \(\kappa_B(b e^i)\), \(b\) has the parity of \(e_i\), so the signs cancel. The pairing is
\[
\sum_i\kappa_A(a\phi(e_i))\kappa_B(b e^i)
=\kappa_A(a\phi(b)).
\]
This is exactly the adjunction defining the graph pushforward of the unit. Thus canonical and actual graph kernels agree. The full graph-square formula follows by the projection formula.

This is a nontrivial model of all the stated axioms, including epsilon action on even nonzero elements.

## 8. Positive checks and falsifiable controls

In the model, \(\sigma(a)=(-1)^{|a|}a\) is involutive, even-fixed and multiplicative. It commutes with pullback and even pushforward. Degree tags distinguish \(x^2=0_2\) from a zero in a different degree and send \(\kappa(0_2)\) to \(0_0\).

For the odd kernels
\[
F=\tfrac23(1\otimes x),\qquad G=\tfrac57(y\otimes1),
\]
the positive identities include
\[
(G\star F)^t=-\tfrac{10}{21}(1\otimes1),\qquad
F^t\star G^t=+\tfrac{10}{21}(1\otimes1).
\]
Equation (20) holds because epsilon acts as minus one. Its unsigned control fails. The interchange control likewise differs by a nonzero factor of \(-1\).

If epsilon is replaced by the identity action while the exterior products are retained, (1) already fails on \(x,y\), because \(xy=-yx\ne0\). Choosing epsilon independently as \(+1\) on \(H\) and \(-1\) on the scalar algebra also fails pullback compatibility.

For a deliberately non-equivariant integration, replace the trace on \(H^2\) by
\[
\kappa_{\rm bad}(c\,xy)=|c|,
\]
and use the correctly tagged zero elsewhere. It still has even degree, but
\[
\kappa_{\rm bad}(\varepsilon xy)=1
\ne-1=\varepsilon\kappa_{\rm bad}(xy).
\tag{26}
\]
It necessarily also fails the full projection formula at the scalar \(b=\varepsilon\), because (3) implies equivariance. This is a fault-injection control, not a counterexample satisfying all remaining axioms while violating an independent equivariance requirement.

Using absolute-value middle integration on the two simple kernels above changes \(G\star F\) to \(+\frac{10}{21}(1\otimes1)\). The reversed transposed convolution is also positive, while epsilon times it is negative. The signed transpose law therefore fails. This detects exactly the illicit movement of a sign through a non-equivariant pushforward.

The exact finite checks will be saved with explicit degree tags, together with all positive results and these required failing controls.

## 9. Completed scope

The explicit global epsilon supplies a concrete sufficient completion of the odd-component, even-pushforward monoid problem. It gives the desired coherent degreewise parity involutions, kernel composition, units, graph actions, scalar compatibility, and every displayed epsilon sign without an additive axiom.

It is stronger data than an unspecified list of degreewise bijections, and is not claimed to be the unique historical completion. Odd pushforward shifts remain a separate gate: (10) already displays a residual sign, and compatible tensor/base-change conventions would have to be fixed as well.

This derivation is saved before any further source comparison of the epsilon formulation.
