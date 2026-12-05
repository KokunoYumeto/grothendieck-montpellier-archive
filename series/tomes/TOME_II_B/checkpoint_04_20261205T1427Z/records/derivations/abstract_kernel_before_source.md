# Abstract kernel calculus — derivation before any new source comparison

## Status and exposure

**Result:** An ordinary kernel category, its monoidal structure, graph actions, and the stable-subset correspondence follow from the push–pull axioms below. Neither a Künneth isomorphism nor a perfect pairing is used. Additive assertions need additive pushforwards. The graded-ring extension is valid with coherent even pushforward shifts and the displayed Koszul signs.

This is **not** claimed to be a completely blind reproof. Before this task, the agent had already read:

* the independent special-system derivation it had itself written;
* the printed chapter's lines 45–439, including the classical correspondence conventions, trace-adjoint discussion, and special-system theorem;
* the root's special-system pre-comparison derivation;
* the canonical chow_relations bivariant definition and proof at lines 1230–1269.

That exposure included the ideas of product-square exchange, diagonal kernels, and later-left homogeneous composition. For the present task, no additional inherited proof, source treatment, chapter passage, or literature item was opened before completing this derivation. The parent supplied the new abstract statement and axiomatic scope. A contemporaneous derivation-stage clock reading was **2026-12-05 12:27:48 UTC**.

The model is inherited without override: the parent describes it as GPT-6 Astra (OpenAI), ChatGPT Pro mode; the developer context names ChatGPT, GPT-6 Astra Pro. Exact build and separately reportable reasoning effort are not exposed.

No literature-priority claim is made. The purpose is to supply a complete argument and distinguish precisely what follows from the axioms.

## 1. Sufficient axioms

Let \(\mathcal C\) have a terminal object \(e\) and finite products. Fix coherent choices of products and suppress their canonical associativity and unit isomorphisms in formulas.

### 1.1 Contravariant multiplicative data

For each object \(X\), let \(A(X)\) be a commutative unital monoid. For every map \(f:X\to Y\), let
\[
f^*:A(Y)\longrightarrow A(X)
\]
be a unital monoid homomorphism, with
\[
({\rm id}_X)^*={\rm id},\qquad (gf)^*=f^*g^*.
\tag{1}
\]
The monoid operation is written multiplicatively. No addition, inverses, or zero are assumed in this part.

### 1.2 Covariant maps

Let \(\mathcal P\) contain all isomorphisms, projections, and diagonals, and be closed under composition and products. For \(f:X\to Y\) in \(\mathcal P\), specify a **set map**
\[
f_*:A(X)\longrightarrow A(Y).
\]
It is not required to preserve products or the unit. Require
\[
({\rm id}_X)_*={\rm id},\qquad (gf)_*=g_*f_*,
\tag{2}
\]
and, for an isomorphism \(f\), \(f_*=(f^{-1})^*\).

Require the projection formula
\[
f_*\bigl(u\,f^*v\bigr)=f_*u\,v.
\tag{3}
\]
Commutativity gives the equivalent formula with \(f^*v\) on the left.

### 1.3 Product-square exchange

Require base change for the actual Cartesian product squares
\[
\begin{array}{ccc}
X\times U&\xrightarrow{{\rm id}_X\times g}&X\times V\\
\downarrow\, f\times{\rm id}_U&&\downarrow\, f\times{\rm id}_V\\
Y\times U&\xrightarrow{{\rm id}_Y\times g}&Y\times V,
\end{array}
\tag{4}
\]
where \(f\in\mathcal P\) and \(g:U\to V\) is arbitrary. In other words, horizontal pullback commutes with the displayed vertical pushforward. Coordinate permutations give the other product-square forms.

This includes projection base change along an arbitrary map on retained factors, and the pullback of a diagonal along a projection. All these squares exist solely from finite products.

The axioms through (4) suffice for the kernel category, its diagonal identity, its external tensor product, and canonical graph kernels representing all pullbacks.

### 1.4 Agreement with the specified pushforwards

For \(f:X\to Y\) in \(\mathcal P\), its graph
\[
\Gamma_f:X\longrightarrow X\times Y
\]
also lies in \(\mathcal P\), because
\[
\Gamma_f=({\rm id}_X\times f)\Delta_X.
\]
For the assertions identifying graph actions with the originally specified \(f_*\), additionally require base change for the graph square
\[
\begin{array}{ccc}
X&\xrightarrow{f}&Y\\
\downarrow\,\Gamma_f&&\downarrow\,\Delta_Y\\
X\times Y&\xrightarrow{f\times{\rm id}_Y}&Y\times Y.
\end{array}
\tag{5}
\]
Thus
\[
(f\times{\rm id}_Y)^*\Delta_{Y*}(c)
   =\Gamma_{f*}(f^*c).
\tag{6}
\]
For graph-kernel agreement, (6) at \(c=1\) would suffice; imposing the actual base-change identity is a convenient sufficient axiom.

### 1.5 The stronger universal formulation

If instead \(\mathcal P\) is declared stable under **every existing base change**, contains every diagonal and projection, and base change is imposed for every such Cartesian square, then
\[
\boxed{\mathcal P={\rm Mor}(\mathcal C).}
\tag{7}
\]
Indeed, for any map \(f:X\to Y\), square (5) exists in a category with finite products. Stability puts \(\Gamma_f\) in \(\mathcal P\), and \(f=p_Y\Gamma_f\) then belongs to \(\mathcal P\).

Thus a genuinely selected pushforward class can only be retained by restricting the permitted exact-square list, as in (4)–(5), or by restricting objects/maps. It cannot coexist with the stated unrestricted closure under all diagonal base changes.

This is a clarification of the axioms, not a requirement to impose arbitrary self-intersection exchange. The latter is unnecessary for the theorem and generally unsuitable for geometric Gysin theories.

### 1.6 Additive version

For the ring version, replace each \(A(X)\) by a commutative unital ring, require pullbacks to be unital ring maps, and require every specified pushforward to be additive. Retain (2)–(6). Additivity of pushforwards is an extra axiom; it does not follow from the multiplicative projection formula.

## 2. External products before kernels

Define
\[
a\boxtimes b=p_X^*a\,p_Y^*b\in A(X\times Y).
\tag{8}
\]
These products are associative, unital, and symmetric by the finite-product coherence and commutativity. They need not be isomorphisms, injections, or surjections.

Functorial pullback gives
\[
(f\times g)^*(a\boxtimes b)=f^*a\boxtimes g^*b.
\tag{9}
\]
For \(f,g\in\mathcal P\), product-square exchange and the projection formula give
\[
(f\times g)_*(a\boxtimes b)=f_*a\boxtimes g_*b.
\tag{10}
\]

To prove (10), factor \(f\times g\) as
\[
X\times U\xrightarrow{f\times{\rm id}_U}Y\times U
\xrightarrow{{\rm id}_Y\times g}Y\times V.
\]
The first pushforward takes \(p_X^*a\) to \(p_Y^*f_*a\) by base change and allows the factor pulled back from \(U\) to be taken outside by (3). Repeat for the second pushforward. No multiplicativity of either pushforward is assumed or used.

## 3. The kernel category

Define an ordinary category \(\mathsf K_A\) with the same objects as \(\mathcal C\) and
\[
{\rm Hom}_{\mathsf K_A}(X,Y)=A(X\times Y).
\tag{11}
\]
For \(K:X\rightsquigarrow Y\) and \(L:Y\rightsquigarrow Z\), define
\[
\boxed{L\star K
 =(p_{XZ})_*\bigl(p_{YZ}^*L\,p_{XY}^*K\bigr).}
\tag{12}
\]
The later kernel is written on the left. In the present ungraded commutative-monoid case the factors commute, but this order will be retained in the graded extension.

Set
\[
\delta_X=\Delta_{X*}(1_X)\in A(X\times X).
\tag{13}
\]

### 3.1 Associativity by equality of kernels

For \(K\in A(X\times Y)\), \(L\in A(Y\times Z)\), and \(M\in A(Z\times W)\), both parenthesizations equal the following element of \(A(X\times W)\):
\[
\boxed{
(p_{XW})_*
\bigl(p_{ZW}^*M\,p_{YZ}^*L\,p_{XY}^*K\bigr),
}
\tag{14}
\]
where all maps in (14) have domain \(X\times Y\times Z\times W\).

For example, expand \(M\star(L\star K)\). Pulling the pushforward that integrates out \(Y\) to \(X\times Z\times W\) is precisely a product-square base change. The projection formula moves the pulled-back \(M\) inside that pushforward, without changing its position on the left. Pushforward functoriality combines the remaining projections into \(p_{XW}\), giving (14).

Expanding \((M\star L)\star K\) similarly integrates out \(Z\) first. Its projection-formula step leaves \(K\) on the right, and gives the identical product \(M\,L\,K\) under the identical final projection. Hence
\[
M\star(L\star K)=(M\star L)\star K.
\]

This proves equality of kernels directly. Equality of their actions is not used as a faithfulness substitute.

### 3.2 The diagonal is the identity

For the right identity, work on \(X\times X\times Y\), and let
\[
i=\Delta_X\times{\rm id}_Y:X\times Y\to X\times X\times Y.
\]
The product-square base change of \(\Delta_X\) gives
\[
p_{XX}^*\delta_X=i_*1.
\]
Thus the product occurring in \(K\star\delta_X\) is
\[
p_{X_2Y}^*K\,i_*1
 =i_*\bigl(i^*p_{X_2Y}^*K\bigr)=i_*K
\]
by the projection formula. The projection to \(X_1\times Y\) composed with \(i\) is the identity, so its pushforward returns \(K\).

The left identity is the same calculation with
\({\rm id}_X\times\Delta_Y\). Therefore
\[
\delta_Y\star K=K=K\star\delta_X.
\tag{15}
\]
Only product pullbacks of diagonals occur. There is no diagonal pulled back through itself.

### 3.3 Actions

A kernel defines a set map
\[
T_K:A(X)\to A(Y),\qquad
T_K(a)=(p_Y)_*\bigl(Kp_X^*a\bigr).
\tag{16}
\]
The same base-change and projection-formula calculation gives
\[
T_{L\star K}=T_L T_K,\qquad T_{\delta_X}={\rm id}.
\tag{17}
\]
Thus \(X\mapsto A(X)\) is a functor from \(\mathsf K_A\) to sets. In the monoid case it need not land in monoid homomorphisms: multiplication by a fixed kernel and a set-valued pushforward need not preserve multiplication or the unit.

No assertion of faithfulness is made. Neither (14) nor (15) depends on it.

## 4. Tensor products of kernels and transpose

For \(K:X\rightsquigarrow Y\) and \(L:U\rightsquigarrow V\), define the kernel
\[
K\boxtimes L:(X\times U)\rightsquigarrow(Y\times V)
\]
by pulling \(K\) and \(L\) to the fourfold product in the order \(X,U,Y,V\), and multiplying in the order \(K,L\):
\[
K\boxtimes L=q_{XY}^*K\,q_{UV}^*L.
\tag{18}
\]
This is the exterior product (8) followed by the canonical shuffle.

Equation (10) gives the interchange law
\[
(K_2\boxtimes L_2)\star(K_1\boxtimes L_1)
 =(K_2\star K_1)\boxtimes(L_2\star L_1).
\tag{19}
\]
Indeed, after the product shuffle, the left side integrates
\(K_2L_2K_1L_1\). Commutativity rearranges it to
\(K_2K_1L_2L_1\), and (10) separates the two projections.

The diagonal of a product is the shuffled product of the two diagonals. Equation (10), applied to the diagonal maps, therefore gives
\[
\delta_{X\times U}=\delta_X\boxtimes\delta_U.
\tag{20}
\]
Consequently finite products of objects and (18) define a symmetric monoidal structure on \(\mathsf K_A\), with unit \(e\). The coherence maps are the kernels of the canonical product isomorphisms described below.

For the swap \(\tau:Y\times X\to X\times Y\), set
\[
K^t=\tau^*K\in A(Y\times X).
\tag{21}
\]
Product-square exchange, pushforward compatibility with isomorphisms, and commutativity give
\[
(L\star K)^t=K^t\star L^t,\qquad
(K^t)^t=K,\qquad \delta_X^t=\delta_X.
\tag{22}
\]
For example, swap the end factors in the triple product defining \(L\star K\); its middle integration is unchanged. The resulting product is the product for the right side, with the two factors commuting.

## 5. Canonical graph kernels and their actions

### 5.1 Graph kernels exist for every pullback map

For any \(f:X\to Y\), whether or not a pushforward was originally specified, define
\[
\boxed{G_f=(f\times{\rm id}_Y)^*\delta_Y
       \in A(X\times Y).}
\tag{23}
\]
For \(K:Y\rightsquigarrow Z\), product-square exchange on the source factor gives
\[
K\star G_f=(f\times{\rm id}_Z)^*K.
\tag{24}
\]
To see this, write \(K=K\star\delta_Y\) by (15), pull that convolution back along \(f\times{\rm id}_Z\), and use base change for its projection. The integrand is exactly the one defining the left side of (24).

Taking \(K=G_g\) gives
\[
G_g\star G_f=G_{gf},\qquad G_{{\rm id}_X}=\delta_X.
\tag{25}
\]
Thus \(f\mapsto G_f\) is a covariant graph functor on all of \(\mathcal C\). Transposing (24) also gives the output-factor formula
\[
G_f^t\star L=({\rm id}_Z\times f)^*L
\quad\text{for }L:Z\rightsquigarrow Y.
\tag{26}
\]
In particular,
\[
\boxed{T_{G_f^t}=f^*.}
\tag{27}
\]
This can also be read directly as projection base change applied to the identity action of \(\delta_Y\).

### 5.2 Agreement with actual graph pushforward

For \(f\in\mathcal P\), (6) at the unit gives
\[
G_f=\Gamma_{f*}1.
\tag{28}
\]
Its forward action is therefore
\[
\begin{aligned}
T_{G_f}(a)
 &=p_{Y*}\bigl(\Gamma_{f*}1\,p_X^*a\bigr)\\
 &=p_{Y*}\Gamma_{f*}\bigl(\Gamma_f^*p_X^*a\bigr)
 =f_*a.
\end{aligned}
\tag{29}
\]
The analogous calculation with the transposed graph gives (27) again.

For \(f\notin\mathcal P\), \(T_{G_f}\) is still a canonically defined set map, but (29) is not described as an equality with an originally specified pushforward that does not exist in the data. In fact (25) shows that the kernel calculus supplies a canonical extension of transfers; it is unnecessary to rename those derived maps as part of the original input.

Products of graphs satisfy
\[
G_{f\times g}=G_f\boxtimes G_g
\tag{30}
\]
under the canonical shuffles. This follows from (20), (23), and pullback functoriality.

## 6. The coefficient monoid and the ring-linear structure

The terminal object is the tensor unit, and \(e\times e\simeq e\). Hence
\[
\boxed{{\rm End}_{\mathsf K_A}(e)=A(e).}
\tag{31}
\]
Under this identification convolution is the original multiplication and the identity is \(1_e\).

For \(r\in A(e)\), define its action on a kernel by
\[
rK=\pi_{X\times Y}^*(r)K.
\tag{32}
\]
For every \(f:X\to Y\) in \(\mathcal P\), the projection formula and
\(\pi_X=\pi_Yf\) give
\[
f_*(\pi_X^*r\,a)=\pi_Y^*r\,f_*a.
\tag{33}
\]
Thus scalars pass through convolution. Their action is also the tensor-unit scalar action in the monoidal category. The scalar endomorphism of \(X\) is
\[
r\,\delta_X
 =\Delta_{X*}(\pi_X^*r).
\]

In the ring version, let \(R=A(e)\). Each \(A(X)\) and each kernel group are \(R\)-modules through pullback of scalars. Pullbacks, pushforwards, and kernel actions are \(R\)-linear; convolution is \(R\)-bilinear. Thus \(\mathsf K_A\) is an \(R\)-linear **preadditive** category. Finite biproducts are not supplied by these axioms, so “additive category” would be stronger than what has been proved.

## 7. Stable subsets and wide kernel subcategories

### 7.1 Stable multiplicative families

A stable multiplicative family is a collection of subsets
\[
B(X)\subseteq A(X)
\]
such that:

1. \(1_X\in B(X)\), and \(B(X)\) is closed under multiplication;
2. \(f^*B(Y)\subseteq B(X)\) for every \(f:X\to Y\);
3. \(f_*B(X)\subseteq B(Y)\) for every \(f\in\mathcal P\).

No additive closure is included in this definition. Pullbacks by projections and multiplication imply closure under exterior products.

Such a family defines a same-object subcategory
\[
{\rm Hom}_{\mathsf K_B}(X,Y)=B(X\times Y).
\tag{34}
\]
Closure under convolution follows from the three operations in (12). The identity belongs because \(1_X\) belongs and diagonal pushforward is allowed. Swap pullback gives transpose closure; projection pullbacks and multiplication give tensor closure. Finally \(\delta_Y\in B(Y\times Y)\), so (23) puts every canonical graph kernel \(G_f\) in this subcategory.

### 7.2 The exact converse

Let \(\mathsf D\) be a wide subcategory of \(\mathsf K_A\), meaning that it has all the same objects. Require:

* closure under the kernel tensor product (18);
* closure under transpose (21);
* inclusion of every canonical graph kernel \(G_f\), for every map \(f\) in \(\mathcal C\).

Then set
\[
\boxed{B(X)={\rm Hom}_{\mathsf D}(e,X)\subseteq A(X).}
\tag{35}
\]
This family is stable, and the original subcategory is recovered exactly:
\[
\boxed{{\rm Hom}_{\mathsf D}(X,Y)=B(X\times Y).}
\tag{36}
\]

Here are the individual closure arguments.

* For \(\pi_X:X\to e\), the point kernel \(G_{\pi_X}^t:e\rightsquigarrow X\) is \(1_X\). Hence \(1_X\in B(X)\).
* If \(a,b\in B(X)\), their tensor product is a morphism \(e\rightsquigarrow X\times X\). Composing with \(G_{\Delta_X}^t\) applies \(\Delta_X^*\), and \(\Delta_X^*(a\boxtimes b)=ab\). Hence \(B(X)\) is multiplicatively closed.
* Composing \(b:e\rightsquigarrow Y\) with \(G_f^t\) gives \(f^*b\), by (27).
* For \(f\in\mathcal P\), composing \(a:e\rightsquigarrow X\) with \(G_f\) gives \(f_*a\), by (29).

The remaining assertion (36) is not a consequence of merely having the same objects. It uses diagonal bending, as follows.

### 7.3 Diagonal bending without perfectness

Regard the same element \(\delta_X\in A(X\times X)\) as the two kernels
\[
\eta_X:e\rightsquigarrow X\times X,\qquad
\varepsilon_X:X\times X\rightsquigarrow e.
\tag{37}
\]
They belong to \(\mathsf D\). Indeed,
\[
\eta_X=G_{\Delta_X}\star G_{\pi_X}^t,
\qquad
\varepsilon_X=\eta_X^t
              =G_{\pi_X}\star G_{\Delta_X}^t.
\tag{38}
\]
The first equality is (29) applied to \(1_X\), and the second follows by transpose.

For any \(K\in A(X\times Y)\), the two formulas
\[
\operatorname{vec}(K)
 =(\delta_X\boxtimes K)\star\eta_X:
 e\rightsquigarrow X\times Y,
\tag{39}
\]
\[
\operatorname{unvec}(a)
 =(\varepsilon_X\boxtimes\delta_Y)
    \star(\delta_X\boxtimes a):
 X\rightsquigarrow Y
\tag{40}
\]
return **the same underlying element** \(K\), respectively \(a\), of \(A(X\times Y)\).

For clarity, the \(\delta_X\) in the tensor products of (39)–(40) is the identity kernel of the corresponding \(X\)-factor. Formula (39), expanded as an integral, contains two pulled-back diagonals linking the two source copies of \(X\) and the retained copy. Apply the projection formula to one diagonal, restricting the adjacent factors to it; then do the same to the remaining diagonal. Both projected diagonal maps become identities and the remaining integrand is exactly \(K\). The calculation for (40) is the reversed restriction. These are the same product-diagonal calculations as in Section 3.2, not self-intersection calculations.

Equivalently, (37) satisfies the two snake identities by these restrictions. This is self-duality in the ungraded kernel category, without any assertion that \(A(X)\) itself has a perfect trace pairing.

If \(K\in{\rm Hom}_{\mathsf D}(X,Y)\), tensor and composition closure put (39) in \({\rm Hom}_{\mathsf D}(e,X\times Y)=B(X\times Y)\). Conversely, (40) puts every element of that last set in \({\rm Hom}_{\mathsf D}(X,Y)\). Because the underlying kernels are unchanged, this proves the literal equality (36).

### 7.4 Which closure assumptions do what

| Condition on the wide subcategory | Consequence for \(B(X)={\rm Hom}(e,X)\) |
|---|---|
| Terminal transpose-graph kernels \(G_{\pi_X}^t\) | Contains \(1_X\). |
| Tensor closure and \(G_{\Delta_X}^t\) | Closed under multiplication. |
| \(G_f^t\) | Closed under \(f^*\). |
| \(G_f\), for \(f\in\mathcal P\) | Closed under the specified \(f_*\). |
| Tensor closure plus \(\eta_X,\varepsilon_X\) | All Hom sets are recovered from the point Hom sets by (36). |
| Additive subgroup closure | Gives additive closure of the family in the ring case. |
| All scalars \(A(e)\subseteq{\rm End}_{\mathsf D}(e)\) | Gives full \(A(e)\)-scalar closure. |

The symmetric condition “all graph kernels, transpose closure, and tensor closure” is a convenient exact sufficient package. One may replace global transpose closure by requiring both \(G_f\) and \(G_f^t\) for all \(f\): (38) still supplies caps and cups, and bending together with the swap graph then yields transpose closure for every kernel. No logical independence or minimality of each listed axiom is claimed.

A wide subcategory with no such closure requirements does not determine a unital multiplicative family: even the subcategory containing only identity morphisms can have \({\rm Hom}(e,X)=\varnothing\) for \(X\ne e\).

### 7.5 Rings, coefficients, and generated families

In the ring version, impose additive subgroup closure on every Hom set of \(\mathsf D\). Then (35) is a stable family of unital **subrings**, and conversely every such family gives a wide preadditive subcategory satisfying the graph, transpose, and tensor conditions.

It is not automatically a family of subalgebras over the whole coefficient ring \(R=A(e)\). For that, add
\[
{\rm End}_{\mathsf D}(e)=A(e),
\quad\text{equivalently }B(e)=A(e).
\tag{41}
\]
Tensoring by these terminal scalars then makes every Hom subgroup an \(R\)-submodule, and every \(B(X)\) a unital \(R\)-subalgebra. More generally, a chosen subring of \(A(e)\) can be retained as the coefficient ring.

Intersections of stable families are stable. Consequently, any prescribed seed subsets have a smallest stable multiplicative family; in the ring version there is a smallest stable unital subring family, or a smallest stable \(R\)-subalgebra family after (41) is imposed. The corresponding kernel subcategory is obtained by adjoining the seed point kernels to the graphs and closing under the stated operations. The multiplicative version does not take sums or negatives. An ungraded subring family need not be graded, and its construction does not silently extract homogeneous components from inhomogeneous seeds.

## 8. Graded-ring extension and every relevant sign

Now let \(A(X)\) be graded-commutative rings, with degree-zero unital pullbacks and additive homogeneous pushforwards. Assume every pushforward shift is even and is coherently assigned under composition and products.

For a full integer grading of the kernel category, one may state this using an even dimension function
\[
d_e=0,\qquad d_{X\times Y}=d_X+d_Y,\qquad
|f_*|=d_Y-d_X.
\tag{42}
\]
If even shifts \(\delta(f)\) are given additively under composition and products, (42) follows by setting \(d_X=-\delta(\pi_X)\), since \(\pi_Yf=\pi_X\). If only parity coherence is specified, the same sign calculations give a \(\mathbb Z/2\)-graded category; the integer regrading should not be asserted without the additional degree bookkeeping.

Retain the base-change identities only for the stipulated squares, with matching degrees. Because the shifts are even, both projection-formula orders have no additional sign:
\[
f_*(f^*b\,a)=b\,f_*a,\qquad
f_*(a\,f^*b)=f_*a\,b.
\tag{43}
\]

### 8.1 Composition, degrees, and identities

Use (12) with the **later kernel on the left**. The associativity proof retains the same order \(M\,L\,K\) throughout, so it remains valid without swapping odd kernels. The diagonal has degree \(d_X\), hence is even.

With
\[
{\rm Hom}_{\mathsf K_A}^{\,r}(X,Y)=A^{d_X+r}(X\times Y),
\tag{44}
\]
the degree of \(L\star K\) is \(|L|+|K|-d_Y\), so correspondence degrees add. The identity \(\delta_X\) has correspondence degree zero. A forward graph \(G_f\) has kernel degree \(d_Y\) and correspondence degree \(d_Y-d_X\); its transpose has correspondence degree zero.

The action \(T_K\) has degree \(|K|-d_X\). Equation (17) remains valid for all homogeneous kernels, without an extra sign.

### 8.2 Tensor interchange

Continue to define \(K\boxtimes L\) by multiplying the first kernel before the second as in (18). For homogeneous kernels,
\[
\boxed{
(K_2\boxtimes L_2)\star(K_1\boxtimes L_1)
 =
(-1)^{|L_2||K_1|}
(K_2\star K_1)\boxtimes(L_2\star L_1).
}
\tag{45}
\]
The proof is explicit: the integrand on the left is
\[
K_2\,L_2\,K_1\,L_1.
\]
Move \(L_2\) past \(K_1\), producing exactly the sign in (45). The remaining order is \(K_2K_1L_2L_1\), and the exterior-pushforward formula separates the two integrations. Since all pushforward shifts are even, it contributes no further parity sign.

Because the source dimensions in (44) are even, the same sign can be written using correspondence degrees. Formula (45) is the usual graded tensor-interchange law, not the ungraded interchange law with its sign omitted.

For homogeneous inputs,
\[
\boxed{
T_{K\boxtimes L}(a\boxtimes b)
 =(-1)^{|L||a|}
   T_K(a)\boxtimes T_L(b).
}
\tag{46}
\]
Here the sign moves \(a\) past the later exterior factor \(L\). This is an identity on external-product inputs; it makes no assertion that those inputs span \(A(X\times U)\).

### 8.3 Transpose and symmetry

The transpose formula becomes
\[
\boxed{
(L\star K)^t=(-1)^{|K||L|}K^t\star L^t.
}
\tag{47}
\]
After the end-factor swap, the two kernel factors must be interchanged once, which produces the displayed sign. All graph kernels are even, so graph composition and the pullback-graph functor acquire no extra sign.

Similarly, the symmetry kernels satisfy graded naturality:
\[
G_{\tau_{Y,V}}\star(K\boxtimes L)
 =(-1)^{|K||L|}
   (L\boxtimes K)\star G_{\tau_{X,U}}.
\tag{48}
\]
The tensor structure is therefore understood in the graded/super sense.

### 8.4 Scalars in the graded case

The terminal endomorphism ring is still \(A(e)\). If it is concentrated in degree zero, the ordinary \(A(e)\)-linear statements of Section 6 apply unchanged.

For an arbitrary graded-commutative \(A(e)\), homogeneous scalars are graded central. With the scalar placed on the left as in (32),
\[
(rL)\star K=r(L\star K),\qquad
L\star(rK)=(-1)^{|L||r|}r(L\star K).
\tag{49}
\]
Equivalently,
\[
(r\delta_Y)\star K=rK,\qquad
K\star(r\delta_X)=(-1)^{|K||r|}rK.
\]
Thus unqualified ordinary bilinearity over odd scalars would be incorrect; the graded enrichment uses (49).

### 8.5 Families and duality degrees

The stable-family correspondence extends to graded subrings and graded Hom subgroups, with the indicated degree shifts. Closure under homogeneous components must be part of the graded version; it is not inferred from arbitrary ungraded seed subsets.

The bending formulas remain valid because all diagonal degrees and pushforward shifts involved are even. However, the coevaluation \(\eta_X\) has correspondence degree \(d_X\), and the evaluation \(\varepsilon_X\) has degree \(-d_X\). Thus they are not in general degree-zero duality maps in a category retaining only degree-zero morphisms. One must allow the displayed graded maps, or introduce the appropriate shifts/Tate objects, before calling this a degree-zero rigid structure.

## 9. Predetermined sign check

The tensor-interchange sign can be checked in the already studied even-trace exterior algebra \(H=\Lambda(x,y)\), \(|x|=|y|=1\), with trace extracting \(xy\). Let \(F\) be the odd operator from kernel \(1\otimes x\), and \(G\) the odd operator from kernel \(y\otimes1\). Then
\[
F(xy)=x,\qquad G(x)=-1.
\]
On \(xy\boxtimes x\),
\[
({\rm id}\boxtimes G)(F\boxtimes{\rm id})(xy\boxtimes x)
 =x\boxtimes1,
\]
whereas
\[
(F\boxtimes G)(xy\boxtimes x)=-x\boxtimes1.
\]
Hence the interchange relation needs the minus sign
\[
({\rm id}\boxtimes G)(F\boxtimes{\rm id})
 =-(F\boxtimes G).
\]
This is a derivation-level sign check, not a claim that the abstract Hom spaces admit Künneth decompositions.

## 10. Explicit boundaries and conclusions

1. **No Künneth assumption:** external products are the maps (8); they need not be isomorphisms. No tensor spanning argument occurs.
2. **No perfectness assumption:** no trace pairing is inverted. Diagonal units and bending are proved by actual push–pull identities.
3. **No action faithfulness:** associativity and units are proved as identities in \(A(X\times Y)\).
4. **No multiplicative pushforward assumption:** the monoid proof uses only set-valued pushforwards, functoriality, the projection formula, and the specified base changes.
5. **Additivity is additional:** the ring-linear and subring assertions require additive pushforwards and additive closure of the subcategory.
6. **A selected class is not unrestricted:** universal base-change stability with all projections and diagonals forces (7). The weaker exact-square formulation is what preserves a selected input class.
7. **No unrestricted self-intersection exchange:** pulling a diagonal through itself is not used. In a graded dimension theory, its uncorrected identification with an identity-map square would also mismatch shifts unless the relevant dimension were zero.
8. **Odd graded monoids remain outside the statement:** an ordinary commutative monoid has no operation \(-a\), so the symbols \((-1)^{pq}\) have no specified meaning for odd classes. One could add a coherent sign action or work in a suitable symmetric monoidal category, but that is new structure. This record proves the ungraded multiplicative-monoid theory and the graded-ring theory with even pushforward shifts. It does not assert an unspecified odd graded-monoid extension.
9. **Odd pushforward shifts remain outside this extension:** they would require a coordinated choice of projection, tensor, and base-change signs. The even-shift proof does not silently settle that different convention problem.

**Completed conclusion:** The displayed axioms give an abstract kernel category and its monoidal calculus, with diagonal identities and graph actions, without Künneth or trace perfectness. Wide tensor- and transpose-closed subcategories containing the canonical graph kernels correspond exactly to stable multiplicative subset families by \(B(X)={\rm Hom}(e,X)\). The ring and graded refinements hold with the additional hypotheses and signs stated above. No new literature-priority claim is attached to these results.
