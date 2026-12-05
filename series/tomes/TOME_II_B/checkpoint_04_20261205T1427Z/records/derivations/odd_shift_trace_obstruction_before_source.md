# Odd trace dimension: an exact obstruction to the unchanged kernel conventions

## Status, scope, and exposure chronology

This is a new derivation by the existing independent re-prover, saved before
any further inherited-source comparison for this task. It is not a new blind
reproof. The prior special-system proof, abstract-kernel proof, epsilon-monoid
proof, and their source comparisons are recorded in their respective files.
In particular, the inherited Chapter 1 left-test adjoint convention, the
ordinary tensor trace convention, and French cote 11:019 have already been
read during those earlier tasks.

The present task began from the parent's instruction to settle the
arbitrary-odd-pushforward gate by either a coherent sufficient convention or
an exact counterexample to the current convention. No additional inherited
chapter passage, source step, or literature treatment was opened before this
record was saved. The parent supplied a message identifying Bertram's
graded-set paper during this work; its PDF was not opened, and none of its
arguments is used here. That message is an incidental literature exposure,
not a source of the counterexample.

The result below is a counterexample to the **combined package**

1. ordinary scalar-valued tensor traces;
2. the printed left-test trace adjoints;
3. kernel-left action;
4. unchanged later-left convolution and the adjoint diagonal as identity;
5. the unsigned independent product-square exchange used in the even case.

It is not a universal nonexistence result for all possible odd-shift
theories. In fact, the input-left diagonal action works in the example,
demonstrating that the convention matters. No new literature-priority
claim is made.

All computations are over Q. A companion script solves each pushforward
from the trace-adjoint equation itself, rather than inserting the predicted
pushforward signs:
code/odd_shift_trace_obstruction_checks.py.
Its exact output is records/ODD_SHIFT_TRACE_OBSTRUCTION_CHECKS.json.

## 1. Conventions fixed before calculation

For a graded-commutative Frobenius algebra A_X, let its nonzero perfect trace
have degree -d_X. For a degree-zero algebra pullback f*:A_Y -> A_X, its
left-test adjoint f_!:A_X -> A_Y is defined by

  κ_Y(b f_!a) = κ_X(f*b a).                                      (1.1)

Thus |f_!|=d_Y-d_X. Tensor multiplication has the ordinary Koszul sign

  (a⊗c)(b⊗d)=(-1)^{|c||b|} ab⊗cd,

whereas the trace on the tensor product is the ordinary scalar product

  κ_{X×Y}(a⊗c)=κ_X(a)κ_Y(c).                                    (1.2)

The proposed unchanged action and convolution are

  T_K(a)=p_{Y!}(K p_X*a),
  L⋆K=p_{XZ!}(p_{YZ}*L p_{XY}*K),                               (1.3)

and the proposed identity kernel is δ_X=Δ_{X!}1.

The Hom degree of K∈A(X×Y) is |K|-d_X. All asserted failures below
use homogeneous elements. Odd *trace dimension* d_X and odd *Hom degree*
are distinct: the diagonal has Hom degree zero even when its raw degree
d_X is odd.

## 2. Three elementary consequences of the adjoint convention

### 2.1 Left and right projection formulas differ for odd shifts

The defining equation and perfectness give, for δ_f=d_Y-d_X,

  f_!(f*b a)=b f_!a,
  f_!(a f*b)=(-1)^{δ_f|b|}(f_!a)b.                              (2.1)

For the first identity, test both sides against c and use
f*(cb)=f*c f*b. For the second, move f*b through a before applying
the first identity, then move b past f_!a. The total exponent is
|a||b|+|b|(|a|+δ_f)=δ_f|b|.

Consequently, a theorem which retains the unsigned right projection
formula while allowing arbitrary odd adjoint shifts is already imposing
a different condition from the current left-test trace realization.
The counterexample does not purport to satisfy that false unsigned axiom.

### 2.2 Ordinary tensor traces force a signed tensor-adjoint formula

Let f*:B->A and g*:D->C have trace adjoints, and write
δ_f=d_B-d_A. For homogeneous a,c,

  (f×g)_!(a⊗c)
    =(-1)^{δ_f(d_C-|c|)} f_!a⊗g_!c.                            (2.2)

To prove this, test against b⊗d. The source pairing has Koszul factor
(-1)^{|d||a|}; the target pairing has factor
(-1)^{|d|(|a|+δ_f)}. When the trace term is nonzero,
|d|=d_C-|c|. Their ratio is exactly the displayed sign.
If the trace term vanishes, both tested expressions vanish.
Perfectness proves the formula.

For a projection which integrates the first factor, (2.2) reads

  p_{Y!}(a⊗c)
    =(-1)^{d_X(d_Y-|c|)} κ_X(a)c.                              (2.3)

Integration of the second factor has no corresponding sign.

### 2.3 The independent product square acquires an orientation sign

For f:S->T and g:U->V, put δ_f=d_T-d_S and δ_g=d_V-d_U.
On tensor-power Frobenius realizations, (2.2) gives

  (id_T×g)* (f×id_V)_!
    =(-1)^{δ_f δ_g}
       (f×id_U)_! (id_S×g)*.                                  (2.4)

Indeed the signs on a⊗c are respectively
δ_f(d_V-|c|) and δ_f(d_U-|c|), and g* preserves |c|.
This proves the exact sign in this class of product squares.
It does not by itself supply all graph, diagonal, symmetry, or kernel
normalizations required for a general odd-shift theory.

## 3. A general symmetry obstruction

Suppose d is odd and κ:H->Q[-d] is nonzero. Choose homogeneous h of
degree d with κ(h) nonzero. On H⊗H, the Koszul flip τ satisfies

  τ(h⊗h)=-h⊗h,
  κ_2(h⊗h)=κ(h)^2≠0,
  κ_2(τ(h⊗h))=-κ(h)^2.                                       (3.1)

Hence the ordinary product trace is not invariant under the flip.
In characteristic different from two, nonzero ordinary tensor traces
and trace-preserving Koszul symmetry cannot both hold for an odd
self-tensor factor. Rescaling the trace cannot remove this contradiction.

In the same example, the trace adjoint of the flip is -τ rather than
τ^{-1}=τ. Thus a system requiring isomorphism pushforward to be inverse
pullback also cannot obtain that property from these ordinary traces.

This is an incompatibility of the specified scalar trace and symmetry
requirements. It does not rule out orientation-line-valued traces,
shifted duality, or changed coherence conventions.

## 4. The smallest perfect odd example

Let

  H=Λ_Q(x),  |x|=1,  x²=0,
  κ(1)=0,   κ(x)=1.                                           (4.1)

Its trace degree is -1. The trace pairing in the ordered basis (1,x)
has matrix [[0,1],[1,0]], hence is perfect.

On H⊗H use the ordered basis

  u=1⊗1,  a=1⊗x,  b=x⊗1,  c=x⊗x.                            (4.2)

The ordinary product trace satisfies κ_2(c)=1 and vanishes on u,a,b.
In particular ab=-c and ba=c.

Let p_2*:H->H⊗H be v↦1⊗v. Solving (1.1) gives

  p_{2!}(u)=p_{2!}(a)=0,
  p_{2!}(b)=-1,
  p_{2!}(c)=x.                                                (4.3)

For example, testing p_{2!}(b) against x gives
κ(x p_{2!}(b))=κ_2((1⊗x)(x⊗1))=-1.
Testing p_{2!}(c) against 1 gives 1.

Let μ:H⊗H->H be multiplication, the diagonal pullback.
Its adjoint is

  μ_!(1)=a-b,
  μ_!(x)=c.                                                  (4.4)

Indeed testing μ_!(1) against a and b gives respectively
κ_2(a(a-b))=1=κ(μ(a)) and
κ_2(b(a-b))=1=κ(μ(b)). Testing against u,c supplies the
remaining zero conditions; the same calculation gives μ_!(x)=c.

The exact matrices, with basis (u,a,b,c), are therefore

  [p_{2!}] = [[0,0,-1,0],
              [0,0, 0,1]],

  [μ_!] = [[ 0,0],
           [ 1,0],
           [-1,0],
           [ 0,1]].                                          (4.5)

Write δ=a-b for the adjoint diagonal.

## 5. The diagonal is not the kernel-left identity

Equations (4.3)–(4.4) give

  T_δ(1)=p_{2!}(δ)=1,
  T_δ(x)=p_{2!}(δ(x⊗1))
        =p_{2!}(-c)=-x.                                      (5.1)

Thus T_δ is the parity involution, not the identity.

This failure is not caused by a degenerate pairing, an inhomogeneous
kernel, or omitted Künneth data: the example is finite-dimensional,
perfect, homogeneous and an exact tensor-power model.

There is a useful diagnostic contrast. The input-left operation gives

  p_{2!}((a⊗1)δ)=a                                            (5.2)

for both basis inputs a=1,x. More generally, (5.2) follows directly
from the left projection formula
μ_!(a)=(a⊗1)μ_!1 and functoriality
p_{2!}μ_!=id. Therefore a coordinated change of conventions may
repair an odd theory; retaining all of (1.1)–(1.3) does not.

## 6. The diagonal is not a later-left convolution unit

For p_13:H³->H², its adjoint is

  p_{13!}(r⊗s⊗t)
     =(-1)^{1-|t|} κ(s) r⊗t                                (6.1)

on homogeneous simple tensors. This is obtained either by testing
against a⊗b directly or by applying (2.2) with the second projection
on the first two factors.

In H³ the later-left product of the two diagonal pullbacks is

  (1⊗1⊗x - 1⊗x⊗1)
  (1⊗x⊗1 - x⊗1⊗1)
   = -1⊗x⊗x + x⊗1⊗x - x⊗x⊗1.                              (6.2)

Applying (6.1) gives

  δ⋆δ=-1⊗x+x⊗1=-δ.                                          (6.3)

Therefore δ is not an identity for the proposed convolution.
The failure occurs on the degree-zero morphism δ itself.

The proposed action also fails to represent this convolution:
T_δ∘T_δ=id but T_{δ⋆δ}=T_{-δ}=-parity. Their values on 1
are respectively 1 and -1.

## 7. The unchanged later-left convolution is not associative

The failure is stronger than an incorrectly chosen unit.
For basis kernels K=x^i⊗x^j and L=x^k⊗x^ell, with indices in {0,1},
the convolution vanishes unless k+j=1. In that case,

  L⋆K
    =(-1)^{(k+ell)i+ell j+1-ell} x^i⊗x^ell.                    (7.1)

The first two terms in the exponent are the Koszul sign in
p_23*L p_12*K; the last term is precisely (6.1).
In particular, for u=1⊗1 and b=x⊗1,

  b⋆u=-u,  b⋆b=b.                                            (7.2)

Bilinearity now yields

  b⋆(b⋆u)=u,
  (b⋆b)⋆u=-u.                                                (7.3)

Since u is nonzero over Q, this is a genuine associativity
counterexample. The Hom degrees are |b|-1=0 and |u|-1=-1.
The pushforward shift in (6.1) is -1.

Among all 64 triples of basis kernels in this example, the exact
script finds 8 nonassociative triples. The single witness (7.3)
already proves the claim without relying on that enumeration.

## 8. The required unsigned product exchange fails explicitly

Consider the square formed by the two projections H×H->H over the
terminal object. Let π_!=κ. Base change in the even convention would
require

  p_{2!}p_1*(x)=π*π_!(x).

The left side is -1 by (4.3), whereas the right side is 1.
Both dimension changes are odd, so (2.4) correctly predicts this
minus sign. Thus the usual even-sign abstract theorem is not
applicable to this odd trace model.

This point prevents a misleading conclusion: the counterexample is
not a model of all the even axioms which somehow disproves the
abstract associativity proof. Rather, it proves that the requested
unchanged odd extension of those axioms and its ordinary-trace
realization are incompatible.

## 9. Falsifiable exact verification and even control

The companion program uses rational coefficients and bit-mask
exterior multiplication. For every required pullback it determines
the unique left-test adjoint from all basis trace-pairing equations.
It then exhaustively verifies those adjoint equations.

The program confirms all ten positive checks, including the displayed
matrices, δ⋆δ=-δ, parity action, input-left identity, and (7.3).
It also explicitly tests six false extension claims, all of which
must fail:

- ordinary product trace preserved by the odd flip;
- unsigned projection-square base change;
- kernel-left diagonal action equal to identity;
- diagonal as a later-left unit;
- associativity of the unchanged later-left convolution;
- representation of convolution by the unchanged kernel-left action.

For a positive control the identical implementation takes
H=Λ_Q(x,y), both generators of degree 1, κ(xy)=1, so d=2.
It verifies the diagonal action on all four basis vectors,
both diagonal unit laws on all sixteen basis kernels, and
associativity on all 16³=4096 basis triples. Bilinearity makes
these exhaustive basis checks sufficient in that finite model.

No previous computation file or result was overwritten.

## 10. Final mathematical scope supplied by this derivation

The already-proved Chapter 1 package remains valid with **even trace
dimensions / even pushforward shifts** and arbitrary homogeneous
kernel degrees. Its epsilon-monoid version handles odd kernel
components without addition under the stated coherent epsilon data.

Removing the even trace-dimension hypothesis while retaining ordinary
scalar tensor traces, current left-test adjoints, kernel-left action,
unchanged later-left convolution, and the same diagonal identity is
**false**, as (3.1), (5.1), (6.3), and (7.3) show.

An arbitrary-odd-shift extension therefore requires an explicitly
different coherent package of projection formulas, product exchange,
trace symmetry, action, and composition. Formula (2.4) identifies one
necessary orientation sign in the ordinary-tensor finite-perfect
model, but does not assert a universal nonperfect monoid theory.
The inherited source's unfinished request for such general axioms
must not be silently promoted to an already proved universal theorem.

This record closes the naive-extension question by a proof of
incompatibility at the actual printed conventions. It leaves open
only the choice and scope of a genuinely changed convention.

