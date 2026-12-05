# TOME II B — independent statement-only reproof

## Status, identity, and exposure record

**Result:** The stated equivalence and kernel calculus hold when external products are coherent isomorphisms of graded algebras, with the remaining hypotheses specified below. No specialness relation such as multiplication followed by its adjoint being the identity is needed or implied. The stated morphism category is larger than a category requiring trace preservation, cross-variance naturality, or preservation of the diagonal.

This derivation was made by an independently spawned agent with the same inherited model as the parent. The parent identified that model as **GPT-6 Astra (OpenAI), ChatGPT Pro mode**; the inherited developer context names **ChatGPT, GPT-6 Astra Pro**. No model override was requested or used. The exact deployed build and an independently reportable reasoning-effort setting are not exposed in this environment.

Exposure chronology:

1. The agent received the definitions and theorem statement in the parent task message, together with the instruction not to open any existing chapter, source proof, derivation, or audit.
2. The mathematical derivation below was developed from that message. No existing project file, external treatment, web source, literature proof, or other agent's derivation was opened.
3. An independent exact finite computation was executed. The contemporaneous clock reading returned **2026-12-05 12:07:58 UTC**. The computation used only code written from the statement and the derivation.
4. The parent was told that the proof uses external-product algebra isomorphisms, and was given the diagonal sign and two negative-control outcomes. No source comparison occurred.
5. The parent confirmed that the printed definition explicitly requires external-product algebra isomorphisms. That is a clarification of a hypothesis, not exposure to a proof. The weaker, vector-space-only interpretation is retained below solely as a diagnostic negative control.
6. This file is the completed derivation saved before any source comparison. No chapter or master inventory was written by this agent.

No literature was consulted during this statement-only stage. Consequently, references to Weil-cohomology properties below identify the prerequisites being used rather than reporting a new literature check.

## 1. Precise conventions and hypotheses

Work over a field \(R\) of characteristic zero. All tensor products, algebras, and linear maps are over \(R\). Gradings are integer gradings; the sign of a homogeneous element is determined by its degree modulo two. For tensor-product algebras,
\[
(a\otimes b)(c\otimes d)=(-1)^{|b||c|}ac\otimes bd.
\tag{1}
\]
The symmetry is \(\tau(a\otimes b)=(-1)^{|a||b|}b\otimes a\).

A graded Frobenius algebra here means a finite-dimensional graded-commutative unital algebra \(H\), together with a homogeneous functional
\[
\kappa:H\longrightarrow R,\qquad |\kappa|=-D,
\]
where \(D\) is even and \((a,b)\mapsto\kappa(ab)\) is a perfect pairing. Thus \(\kappa(a)\) can be nonzero only in degree \(D\). The trace is an actual chosen functional. There is no requirement that \(\kappa(1)=1\).

For the category of systems, external products must be coherent isomorphisms of graded algebras, compatible with the specified units, Koszul symmetry, traces, and structural maps. Equivalently for the argument below, they must satisfy the usual factorization
\[
a\times b=j_I^*(a)\,j_J^*(b)
\tag{2}
\]
for the two inclusions into \(I\sqcup J\), in addition to the stated coherence.

The empty-set trace is automatically the identity. Indeed, writing \(c=\kappa_\varnothing(1)\), perfection gives \(c\ne0\), whereas compatibility with the empty external product gives \(c=c^2\); hence \(c=1\).

Our adjoint convention, for a degree-zero algebra map \(\phi:X\to Y\) between Frobenius algebras, is
\[
\kappa_X\bigl(\phi^!(b)a\bigr)
  =\kappa_Y\bigl(b\phi(a)\bigr).
\tag{3}
\]
If their trace dimensions are \(d_X,d_Y\), then
\[
|\phi^!|=d_X-d_Y.
\tag{4}
\]
All dimensions used here are even, so every such adjoint is an even map. One can equivalently put \(a\), respectively \(\phi(a)\), on the left in (3); graded commutativity produces the same sign on both sides.

Either one fixes the same even \(D\) on both sides of the claimed equivalence, or one allows \(D\) to vary with the object. In the latter category, a morphism \(f^*:B\to A\) has adjoint
\[
f_!:A\to B,\qquad |f_!|=D_B-D_A.
\tag{5}
\]
Requiring that this adjoint have degree zero would impose an additional restriction not present in the question.

## 2. Adjoint facts needed in the proof

Perfection gives existence and uniqueness of (3): for each \(b\), the right-hand side is a linear functional on \(X\), hence is represented by a unique element of \(X\). Homogeneity gives (4).

### 2.1 Composition

If \(\phi:X\to Y\) and \(\psi:Y\to Z\), then
\[
(\psi\phi)^!=\phi^!\psi^!.
\tag{6}
\]
For \(c\in Z\) and \(a\in X\), successive applications of (3) give
\[
\kappa_X(\phi^!\psi^!(c)a)
 =\kappa_Y(\psi^!(c)\phi(a))
 =\kappa_Z(c\psi\phi(a)).
\]
Uniqueness proves (6). The adjoint of the identity is the identity.

### 2.2 Projection formula

For homogeneous \(a\in X\), \(b\in Y\),
\[
\phi^!(b\phi(a))=\phi^!(b)a.
\tag{7}
\]
Pair both sides with an arbitrary \(c\in X\). The respective traces are both
\[
\kappa_Y(b\phi(a)\phi(c))
 =\kappa_Y(b\phi(ac)).
\]
Perfection proves the identity. The version with \(\phi(a)\) and \(a\) on the left follows by graded commutativity; the degree shift of \(\phi^!\) is even.

### 2.3 Tensor products

For degree-zero maps \(\phi,\psi\) between such algebras,
\[
(\phi\otimes\psi)^!=\phi^!\otimes\psi^!.
\tag{8}
\]
For homogeneous simple tensors, the sign in the product pairing is
\((-1)^{|b'||a|}\). The same sign occurs after applying the maps, because the pullbacks preserve degree and the adjoints preserve parity. The even traces introduce no tensor-map sign. Thus the two sides of (8) satisfy the same adjoint identity.

In particular, structural pushforward functoriality, its projection formula, and its exterior-product compatibility are forced by the corresponding pullback facts and trace adjunction. They are consistent axioms, rather than independent choices of extra data.

## 3. Reconstruction from one Frobenius algebra

Given \((H,\kappa)\), set
\[
A_H(I)=\bigotimes_{i\in I}H,\qquad A_H(\varnothing)=R.
\tag{9}
\]
Use indexed tensor products, or choose orders and identify different orders by the Koszul symmetry. Set
\[
\kappa_I\left(\bigotimes_{i\in I}a_i\right)
 =\prod_{i\in I}\kappa(a_i).
\tag{10}
\]
The degree is \(-D|I|\). The pairing is perfect because tensor products of finite-dimensional perfect pairings are perfect. It is well defined under reordering: a nonzero product of traces has every \(a_i\) of degree \(D\), so the reordering sign is \(1\).

Let \(\alpha:I\to J\). Its pullback multiplies factors in each fiber and inserts a unit for each empty fiber. For ordered \(I=\{1,\ldots,m\}\) and \(J=\{1,\ldots,n\}\), its complete sign formula is
\[
\alpha^*(a_1\otimes\cdots\otimes a_m)
 =
(-1)^{\sum_{\substack{i<k\\\alpha(i)>\alpha(k)}}|a_i||a_k|}
\bigotimes_{j=1}^n
\left(\prod_{\substack{i\in\alpha^{-1}(j)\\i\ {\rm increasing}}}a_i\right).
\tag{11}
\]
An empty product is \(1\).

The regrouping is a graded-algebra isomorphism. The multiplication
\(\mu_r:H^{\otimes r}\to H\) is a graded-algebra map: for \(r=2\), the sign in (1) is exactly the sign required to move the middle factors past one another in \(H\). The cases of arbitrary \(r\) follow by iteration, and \(r=0\) is the unit map. Thus (11) is a degree-zero unital algebra map.

The maps compose. One direct way to see every sign is to start with the original ordered factors and move them into fibers for a composite map. Doing the regrouping in two stages gives the same permutation of homogeneous factors up to permutations within a final fiber. Each internal permutation is absorbed by graded commutativity of that fiber's product. The Koszul sign is multiplicative under the successive permutations. The resulting formula is exactly (11) for the composite.

Define \(\alpha_!\) to be the adjoint of (11). It has degree
\[
|\alpha_!|=D(m-n).
\tag{12}
\]
More concretely, after grouping the input factors according to the fibers of \(\alpha\), it is the tensor product of the maps \(\mu_r^!\), followed by the inverse grouping permutation. A fiber of size zero contributes \(\kappa:H\to R\), a fiber of size one contributes the identity, and a larger fiber contributes the corresponding iterated coproduct. All these maps have even degree \((r-1)D\), so tensoring them introduces no additional map-degree signs.

The structural covariance, contravariance, projection formula, and exterior compatibility now follow from (6)–(8).

### 3.1 Product-square exchange

For \(\alpha:I\to J\) and \(\beta:K\to L\), the relevant exchange identity is
\[
(\alpha\sqcup{\rm id}_K)^*
({\rm id}_I\sqcup\beta)_!
 =
({\rm id}_J\sqcup\beta)_!
(\alpha\sqcup{\rm id}_L)^*.
\tag{13}
\]
Both sides are maps \(A(I\sqcup L)\to A(J\sqcup K)\). Under the exterior-product identifications, both are simply
\[
\alpha^*\otimes\beta_!.
\]
The two operators act on separate factors and are even; hence no interchange sign occurs. This proves exchange for the stipulated product squares. No assertion concerning arbitrary self-intersection squares has entered the construction.

## 4. Every stated system has this reconstruction

Let \(A\) be a system and let \(H=A(\{*\})\). For each \(i\in I\), the unique bijection from \(\{*\}\) to \(\{i\}\), followed by exterior product, gives an isomorphism
\[
\Phi_I:H^{\otimes I}\xrightarrow{\ \sim\ }A(I).
\tag{14}
\]
Coherence and Koszul symmetry make this independent of the order used to express the indexed tensor product. By hypothesis it is an algebra isomorphism and preserves the trace.

It remains to show that the structural pullbacks transported by (14) are exactly (11). Write \(j_i:\{i\}\to I\). The images \(j_i^*a_i\) generate \(A(I)\) as an algebra because
\[
\Phi_I\left(\bigotimes_i a_i\right)=\prod_i j_i^*(a_i)
\tag{15}
\]
in the chosen order. Functoriality gives
\[
\alpha^*j_i^*=(\alpha j_i)^*.
\tag{16}
\]
Thus \(\alpha^*\) sends the \(i\)-th singleton factor to the factor indexed by \(\alpha(i)\). Its multiplicativity forces multiplication within each fiber. Reordering the factors into those fibers produces precisely the sign in (11). Unitality forces the units in empty fibers.

For example, the fold \(\{1,2\}\to\{*\}\) must be the given internal multiplication of \(H\): its restrictions to \(H\otimes1\) and \(1\otimes H\) are the identity, and it is an algebra map. This explicitly identifies the multiplication recovered from structural maps with the algebra multiplication already supplied at a singleton.

The traces agree under (14) by exterior compatibility. Consequently, the adjoints agree by uniqueness. Therefore \(\Phi\) identifies the original system with the reconstructed one in all the stated data.

## 5. Morphisms: full faithfulness and extension

Let \(A,B\) be systems. A morphism has maps
\[
f_I^*:B(I)\longrightarrow A(I).
\]
Exterior compatibility and the empty-unit condition force
\[
f_I^*=(f_{\{*\}}^*)^{\otimes I}
\tag{17}
\]
under (14). Thus a coherent morphism is determined by its singleton pullback. Its adjoints are then determined as well.

Conversely, let \(f^*:B\to A\) be any degree-zero unital algebra map between the singleton Frobenius algebras. Define \(f_I^*=(f^*)^{\otimes I}\). Because \(f^*\) preserves products and units, it commutes with every fiberwise multiplication and every inserted unit in (11). Because it is degree zero, it commutes with the Koszul regroupings. Hence
\[
\alpha_A^*f_I^*=f_J^*\alpha_B^*.
\tag{18}
\]
Define \(f_{I!}\) to be its trace adjoint. Equation (8) gives
\[
f_{I!}=(f_!)^{\otimes I},
\qquad
|f_{I!}|=(D_B-D_A)|I|.
\tag{19}
\]
Taking adjoints of (18) yields
\[
f_{I!}\alpha_{A!}=\alpha_{B!}f_{J!}.
\tag{20}
\]
This is exactly the required compatibility of the adjoints with structural pushforwards. Thus that compatibility imposes no extra restriction on the singleton algebra map.

Identity pairs extend to identity morphisms. If \(f:A\to B\) and \(g:B\to C\), then
\[
(g f)^*=f^*g^*,\qquad (g f)_!=g_!f_!,
\tag{21}
\]
by (6). Therefore the extension is functorial.

Evaluation at a singleton is fully faithful by (17)–(20), and essentially surjective by Section 3. Its quasi-inverse is the tensor-power construction. The natural isomorphism from reconstruction after evaluation to the original system is (14).

The orientation of morphisms is the one in the question: an arrow \(A\to B\) carries an algebra map \(B\to A\). This is not a claim about a different, implicitly trace-preserving category of Frobenius algebras.

## 6. The diagonal and its exact sign

Let \(F\) be any of the Frobenius algebras under discussion, with even trace dimension \(d\), and let
\[
\mu:F\otimes F\to F,\qquad
\Delta_F:=\mu^!(1).
\tag{22}
\]
It is determined uniquely by
\[
(\kappa_F\otimes\kappa_F)
\bigl(\Delta_F(a\otimes b)\bigr)=\kappa_F(ab).
\tag{23}
\]
Its degree is \(d\). There is no independent diagonal datum.

Take a homogeneous basis \((e_i)\), with right trace-dual basis \((e^i)\) defined by
\[
\kappa_F(e_i e^j)=\delta_i^j,
\qquad |e^i|=d-|e_i|.
\tag{24}
\]
Because \(d\) is even, \(e_i\) and \(e^i\) have the same parity. The correct formula is
\[
\boxed{\displaystyle
\Delta_F=\sum_i(-1)^{|e_i|}e_i\otimes e^i
       =\sum_i e^i\otimes e_i.}
\tag{25}
\]

Here is a direct verification of the first formula, including its signs. Duality gives, for every \(a\in F\),
\[
a=\sum_i\kappa_F(e_i a)e^i.
\tag{26}
\]
Pair the first expression in (25) with \(a\otimes b\). The result is
\[
\sum_i(-1)^{|e_i|+|e^i||a|}
\kappa_F(e_i a)\kappa_F(e^i b).
\tag{27}
\]
Whenever the first trace is nonzero, \(|e_i|+|a|=d\), so the exponent in (27) is even. Equation (26) now reduces (27) to \(\kappa_F(ab)\), proving (23).

The diagonal is invariant under the graded flip, because multiplication is invariant under that flip and adjunction is unique. Applying the flip to the first formula in (25) cancels the displayed sign, giving the second formula.

For the structural fold \(I\sqcup I\to I\), (22) is exactly its pushforward applied to the unit. This follows from Section 4 and therefore is not an additional imposed compatibility.

## 7. Kernel action and composition

Let \(F=A(I)\), \(G=A(J)\), with trace dimensions \(d_F=D|I|\) and \(d_G=D|J|\). A kernel \(K\in F\otimes G\) acts by the stipulated kernel-left convention:
\[
T_K(a)=p_{J!}\bigl(Kp_I^*a\bigr).
\tag{28}
\]
For a homogeneous simple kernel \(K=x\otimes y\),
\[
\boxed{\displaystyle
T_{x\otimes y}(a)
 =(-1)^{|y||a|}\kappa_F(xa)y.}
\tag{29}
\]
The sign comes from multiplying \(x\otimes y\) by \(a\otimes1\). Integration over the \(F\)-factor contributes no further sign because its trace has even degree. A kernel of degree \(k\) defines an operator of degree \(k-d_F\).

### 7.1 Every operator has a unique kernel

The map
\[
\Theta_{F,G}:F\otimes G\longrightarrow {\rm Hom}_R(F,G),
\qquad K\longmapsto T_K
\tag{30}
\]
is a graded linear isomorphism with the degree shift just described. An explicit inverse on a homogeneous linear map \(T:F\to G\) of degree \(t\) is
\[
K_T=({\rm id}\otimes T)\Delta_F
   =\sum_i(-1)^{(1+t)|e_i|}e_i\otimes T(e^i).
\tag{31}
\]
The first equality uses the ordinary graded tensor convention
\[
({\rm id}\otimes T)(u\otimes v)=(-1)^{t|u|}u\otimes T(v).
\]
Substituting (31) into (29), the exponent for the \(i\)-th term is
\[
(1+t)|e_i|+(|e^i|+t)|a|.
\]
If \(\kappa_F(e_i a)\ne0\), the two relevant parities are \(|e_i|\equiv|e^i|\equiv|a|\), and this exponent is even. Equation (26) then gives \(T_{K_T}(a)=T(a)\). The domain and codomain in (30) have the same finite dimension, so this right inverse proves bijectivity.

In particular,
\[
T_{\Delta_F}={\rm id}_F.
\tag{32}
\]

### 7.2 Later kernel on the left

Let \(H=A(L)\), \(K\in F\otimes G\), and \(M\in G\otimes H\). In the triple product, write \(p_{IJ}^*\), \(p_{JL}^*\), and \(p_{IL!}\) for the structural maps corresponding to the indicated factor inclusions. Define
\[
\boxed{\displaystyle
M\star K
 =p_{IL!}\bigl(p_{JL}^*M\;p_{IJ}^*K\bigr).}
\tag{33}
\]
The later kernel \(M\) is on the left.

To verify all signs, write \(K=x\otimes y\) and \(M=u\otimes v\). The product inside (33) is
\[
(1\otimes u\otimes v)(x\otimes y\otimes1)
 =
(-1)^{(|u|+|v|)|x|+|v||y|}
x\otimes uy\otimes v.
\]
Thus
\[
M\star K
 =
(-1)^{(|u|+|v|)|x|+|v||y|}
\kappa_G(uy)\,x\otimes v.
\tag{34}
\]
Integration of the middle factor has no extra sign: whenever its trace is nonzero, that factor has even degree \(d_G\).

On the other hand, (29) gives
\[
T_M(T_K(a))
 =
(-1)^{|y||a|+|v||y|}
\kappa_F(xa)\kappa_G(uy)v.
\tag{35}
\]
Applying (29) to (34) adds \(|v||a|\) to the exponent in (34). If both traces are nonzero, then \(|x|\equiv|a|\) and \(|u|\equiv|y|\). The exponent consequently reduces to that in (35). If either trace is zero, both expressions are zero. By linearity,
\[
\boxed{T_{M\star K}=T_M\circ T_K.}
\tag{36}
\]
Its degree is
\[
|M\star K|=|M|+|K|-d_G,
\]
which corresponds to the sum of the two operator degrees.

Associativity of (33) follows from (36), associativity of ordinary composition of graded linear maps, and injectivity of (30). There is no extra sign in ordinary composition. Likewise, (32), (36), and injectivity give
\[
\Delta_G\star K=K,\qquad K\star\Delta_F=K.
\tag{37}
\]
This proves associativity and the diagonal identity entirely from the stated structural calculus.

## 8. Gauge changes show why the excluded morphism conditions matter

Choose any nonzero Frobenius algebra \((H,\kappa)\) and \(c\in R^\times\), \(c\ne1\). Let \(A\) use \(\kappa\) and \(B\) use \(c\kappa\), with the same underlying algebra and trace dimension.

The identity algebra map
\[
f^*:B\to A
\]
has adjoint \(f_!=c^{-1}{\rm id}\). On \(n\) factors,
\[
f_n^*={\rm id},\qquad f_{n!}=c^{-n}{\rm id}.
\tag{38}
\]
For \(\alpha:I\to J\), with \(m=|I|\) and \(n=|J|\), the structural adjoints satisfy
\[
\alpha_{B!}=c^{n-m}\alpha_{A!}.
\tag{39}
\]
This follows immediately by comparing the two adjunction equations, whose source and target traces scale by \(c^m\) and \(c^n\).

The required pushforward naturality holds:
\[
f_{m!}\alpha_{A!}
 =c^{-m}\alpha_{A!}
 =\alpha_{B!}f_{n!}.
\tag{40}
\]
Thus (38) defines an allowed morphism; in fact it is an isomorphism in the category of adjoint pairs. A chosen gauge remains part of each object's data even though distinct gauges can be isomorphic in this category.

Now impose the additional, excluded condition that \(f^*\) commute with structural pushforwards. For the map \(\varnothing\to\{*\}\), this would require
\[
\kappa_B=\kappa_A,
\]
which says \(c\kappa=\kappa\), a contradiction.

The other excluded cross-variance condition, requiring \(f_!\) to commute with structural pullbacks, would for the same map require
\[
c^{-1}1=1,
\]
again a contradiction.

Finally, the diagonal changes by
\[
\Delta_B=c^{-1}\Delta_A.
\tag{41}
\]
Indeed, its defining adjoint has two tensor factors on one side and one on the other, so (39) gives \(c^{-1}\). Therefore
\[
(f^*\otimes f^*)(\Delta_B)\ne\Delta_A.
\tag{42}
\]
The smallest exact example is \(H=R\), concentrated in degree zero, \(\kappa={\rm id}\), and \(c=2\). The three failures are respectively \(2\ne1\), \(1/2\ne1\), and \(1/2\ne1\).

This proves that any one of the proposed added requirements changes the category by excluding an existing morphism.

## 9. Two exact sign controls

Take
\[
H=\Lambda_R(x,y),\qquad |x|=|y|=1,\qquad \kappa(xy)=1,
\]
with the trace zero on \(1,x,y\). Its trace dimension is \(D=2\).

For the ordered basis \(1,x,y,xy\), the right dual basis is \(xy,y,-x,1\). Formula (25) gives
\[
\Delta=1\otimes xy-x\otimes y+y\otimes x+xy\otimes1.
\tag{43}
\]
Its kernel action is the identity matrix.

**Negative control 1: omit the odd-basis signs.** The resulting tensor is
\[
\Delta_{\rm wrong}
 =1\otimes xy+x\otimes y-y\otimes x+xy\otimes1.
\]
Its action is
\[
{\rm diag}(1,-1,-1,1),
\tag{44}
\]
the parity operator. In particular it sends \(x\) to \(-x\), so it fails the diagonal identity in characteristic zero.

**Negative control 2: reverse the product order in convolution.** Take the two odd kernels
\[
K=1\otimes x,\qquad M=y\otimes1.
\]
The correct later-left product gives
\[
M\star K=-1\otimes1,
\]
whose action sends \(xy\) to \(-1\). Direct composition does the same: \(T_K(xy)=x\) and \(T_M(x)=-1\). Putting the earlier kernel on the left inside the same convolution expression gives \(+1\otimes1\), which sends \(xy\) to \(+1\) and is wrong.

The exact computation used integer arithmetic for this exterior algebra and rational arithmetic for the gauge checks. Its observed output was:

~~~text
Correct diagonal action: [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
Unsigned-diagonal control: [[1, 0, 0, 0], [0, -1, 0, 0], [0, 0, -1, 0], [0, 0, 0, 1]]
Later-left composition kernel: {(0, 0): -1}
Earlier-left control kernel: {(0, 0): 1}
Composition matrix: [[0, 0, 0, -1], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]
All exact positive checks passed; both deliberate sign controls failed identity/composition as required.
Gauge example: cross-push 2 != 1; cross-pull 1/2 != 1; diagonal 1/2 != 1.
~~~

For reproducibility, the algebra basis was encoded by bit masks \(0,1,2,3\) for \(1,x,y,xy\). Multiplication vanishes for overlapping masks; otherwise its sign counts inversions between generator indices. Tensor multiplication adds the Koszul inversion count between factors. Here is the executed computational core:

~~~python
from fractions import Fraction

def deg(mask):
    return mask.bit_count()

def exterior_mul(a, b):
    if a & b:
        return None, 0
    inversions = sum(
        1 for i in range(2) for j in range(2)
        if (a >> i) & 1 and (b >> j) & 1 and i > j
    )
    return a | b, (-1) ** inversions

def tensor_mul(a, b):
    s = (-1) ** sum(
        deg(a[i]) * deg(b[j])
        for i in range(len(a)) for j in range(i)
    )
    out = []
    for ai, bi in zip(a, b):
        c, t = exterior_mul(ai, bi)
        if not t:
            return None, 0
        out.append(c)
        s *= t
    return tuple(out), s

def mul_terms(A, B):
    C = {}
    for a, ca in A.items():
        for b, cb in B.items():
            c, s = tensor_mul(a, b)
            if s:
                C[c] = C.get(c, 0) + ca * cb * s
    return {c: v for c, v in C.items() if v}

def action(K):
    T = [[0] * 4 for _ in range(4)]
    for a in range(4):
        for (u, v), coeff in mul_terms(K, {(a, 0): 1}).items():
            if u == 3:
                T[v][a] += coeff
    return T

def convolution(M, K, later_left=True):
    M3 = {(0, u, v): c for (u, v), c in M.items()}
    K3 = {(u, v, 0): c for (u, v), c in K.items()}
    product = (
        mul_terms(M3, K3) if later_left else mul_terms(K3, M3)
    )
    C = {}
    for (u, v, w), c in product.items():
        if v == 3:
            C[(u, w)] = C.get((u, w), 0) + c
    return {k: v for k, v in C.items() if v}

def matmul(A, B):
    return [
        [sum(A[i][k] * B[k][j] for k in range(4)) for j in range(4)]
        for i in range(4)
    ]

Delta = {(0, 3): 1, (1, 2): -1, (2, 1): 1, (3, 0): 1}
wrong_delta = {(0, 3): 1, (1, 2): 1, (2, 1): -1, (3, 0): 1}
identity = [[int(i == j) for j in range(4)] for i in range(4)]
parity = [
    [((-1) ** deg(i)) * int(i == j) for j in range(4)]
    for i in range(4)
]
assert action(Delta) == identity
assert action(wrong_delta) == parity
assert action(wrong_delta) != identity
K = {(0, 1): 1}
M = {(2, 0): 1}
C = convolution(M, K)
C_wrong = convolution(M, K, later_left=False)
assert C == {(0, 0): -1}
assert C_wrong == {(0, 0): 1}
assert action(C) == matmul(action(M), action(K))
assert action(C_wrong) != matmul(action(M), action(K))
for m, n in [(0, 1), (2, 1), (1, 3), (3, 2)]:
    c = Fraction(2)
    assert c ** (-m) == c ** (n - m) * c ** (-n)
assert Fraction(2) != Fraction(1)
assert Fraction(1, 2) != Fraction(1)
~~~

These are sign controls with predetermined failing outcomes. They do not purport to replace the general proof.

## 10. Why arbitrary self-intersection exchange is outside the result

Adjunction and the projection formula give
\[
\mu\mu^!(a)=e_Fa,\qquad e_F:=\mu(\Delta_F).
\tag{45}
\]
The element \(e_F\) is not forced to be \(1\). Consequently, a purported self-intersection exchange axiom that forced \(\mu\mu^!={\rm id}\) would exclude valid examples.

For an example with no degree mismatch, take
\[
F=R[\epsilon]/(\epsilon^2),\quad |\epsilon|=0,\quad
\kappa(1)=0,\quad \kappa(\epsilon)=1.
\]
Then \(D=0\),
\[
\Delta_F=1\otimes\epsilon+\epsilon\otimes1,\qquad
e_F=2\epsilon,
\]
so \(\mu\mu^!(1)=2\epsilon\ne1\). The tensor-power construction still satisfies every stated axiom. Thus the adjective “special” cannot be read as an unprinted requirement \(\mu\mu^!={\rm id}\). It is only a name for the explicitly defined scope.

## 11. Diagnostic for weakening external products to linear isomorphisms

This diagnostic is excluded by the parent's clarification that the printed external-product maps are algebra isomorphisms. It records why that hypothesis matters.

Allow arbitrary integer gradings and take
\[
H=\Lambda_R(x,y),\qquad |x|=1,\quad |y|=-1,\qquad \kappa(xy)=1.
\]
This has trace dimension \(D=0\). On the ordinary vector spaces \(H^{\otimes n}\), retain the standard traces, standard finite-set pullbacks, standard trace adjoints, and standard linear external-product maps.

Choose nonzero scalars \(c_k\) for all integers \(k\), with
\[
c_0=c_1=c_{-1}=1,\quad c_2=2,\quad c_{-2}=1/2,\quad
c_{-k}=c_k^{-1}.
\]
For example, take all the remaining positive-index scalars to be \(1\). Replace the internal multiplication on homogeneous elements of total degrees \(p,q\) by
\[
a*b=\frac{c_pc_q}{c_{p+q}}\,ab.
\tag{46}
\]
This is an associative unital graded-commutative product: it is the conjugate of the original product by the degreewise linear automorphism \(a\mapsto c_{|a|}a\).

Every standard structural pullback remains an algebra map, because it preserves total degree. The trace pairing is unchanged: a nonzero trace requires \(p+q=0\), when the factor in (46) is \(c_pc_{-p}/c_0=1\). Thus every structural adjoint is unchanged, and all linear exterior compatibilities and product-square exchanges remain unchanged.

At a singleton the algebra itself is unchanged, since the nonzero products only involve degrees \(0,\pm1\), for which the relevant factors are \(1\). But at two factors,
\[
(x\otimes1)*(1\otimes x)=\tfrac12x\otimes x,
\]
whereas the product in the tensor product of singleton algebras is \(x\otimes x\). Therefore the retained linear external product is not an algebra map. The identity map on singleton algebras cannot extend to a morphism between this construction and the ordinary system: exterior coherence would force the identity in every arity, which fails to be an algebra map in arity two.

Hence the theorem would be false with “coherent vector-space isomorphisms” alone. This is a precisely scoped integer-graded, trace-dimension-zero diagnostic, not a counterexample to the actual algebra-isomorphism hypothesis.

## 12. Weil-cohomology realization and final scope check

Let \(X\) be a smooth projective variety of pure dimension \(d\), equipped with a Weil cohomology theory over a characteristic-zero coefficient field \(R\). Use its finite-dimensional cohomology, graded-commutative cup product, Künneth isomorphisms, and perfect Poincaré trace. Set
\[
A(I)=H^*(X^I),\qquad D=2d.
\tag{47}
\]
For \(\alpha:I\to J\), define
\[
g_\alpha:X^J\to X^I,\qquad
(x_j)_{j\in J}\longmapsto(x_{\alpha(i)})_{i\in I},
\]
and take \(\alpha^*=g_\alpha^*\). These maps have exactly the stated indexing covariance. Under Künneth, they are the maps (11): a repeated coordinate gives cup multiplication, a missing coordinate inserts a unit, and coordinate permutations give the Koszul signs.

The Poincaré adjoints are the structural pushforwards. Their degree is
\[
2d(|I|-|J|).
\]
The exterior traces multiply, and Künneth and Poincaré duality supply the coherent algebra isomorphisms and perfect traces required in Sections 3–4. Therefore this is a system at precisely the stated scope. No arbitrary self-intersection exchange is needed.

If the cohomology theory retains Tate lines in its target, either formulate the result with those lines explicitly or fix a compatible trivialization of the relevant Tate line before identifying the trace with an \(R\)-valued functional. This is part of choosing the trace gauge. Pure dimension is needed for one homogeneous degree \(2d\); the assertion should not be silently extended to a disconnected smooth projective scheme whose components have different dimensions.

### Remaining doubts and qualifications

* There is no unresolved mathematical gap in the equivalence under the clarified algebra-isomorphism hypothesis.
* “Product-square exchange” is used in the ordinary sense of independent-factor squares, explicitly given by (13). A stronger intended meaning would have to be stated and checked separately; (45) explains the excluded self-intersection case.
* The morphism statement allows adjoints of the degree forced by the two traces. If the category is restricted to fixed \(D\), that degree is zero.
* The signs in (25), (29), (31), and (33) depend on the specified kernel-left convention and right-dual-basis convention. Different conventions can be consistent, but they must be changed together.
* The abstract equivalence uses finite dimensionality, perfect traces, algebraic external products, and the even trace degrees. Characteristic zero is more than the abstract proof itself needs, but it makes the displayed negative controls \(1\ne-1\) and \(2\ne1\) unambiguous and matches the stated Weil-cohomology setting.
* This record is a statement-only mathematical reproof. It makes no claim to have checked citations, a source chapter, or any proposed application beyond the prerequisites explicitly identified above.

**Completed independent conclusion:** Evaluation at a singleton gives the claimed equivalence with the stated category of graded-commutative Frobenius algebras and bivariant adjoint pairs. The diagonal is determined by multiplication and trace, the later-left structural convolution is associative with that diagonal as identity, and the trace-gauge example proves that the excluded naturality and diagonal-preservation conditions would define a different category.
