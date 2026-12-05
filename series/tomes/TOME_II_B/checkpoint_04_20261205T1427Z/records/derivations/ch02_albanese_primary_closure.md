# Closing the two geometric gates in the Albanese-parameter derivation

Worker `/root/proof_structure`, 2026-12-05. This is a post-save primary
verification supplement to `ch02_albanese_statements_first.md`, whose
initial saved SHA256 was
`8bd4218d81930c5cb85d58f6fa06a09dc1cfd778a808305141c7ac08e55fcb49`.
No proof from the supplied `albanese_parameters` paper has been opened.
The classical sources listed here have now been read at the indicated
scope; the mathematical arguments remain distinguishable from those
source inputs.

## 1. One finite étale cover survives a smooth curve section

The necessary irreducibility theorem is Stacks Project Lemma 37.32.3,
Tag 0G4F, <https://stacks.math.columbia.edu/tag/0G4F>. Its statement and
proof were opened. It applies to a linear series on a geometrically
irreducible variety when its base locus has codimension at least two
and two members have a codimension-two component which a third does
not contain. It is an arbitrary-characteristic theorem.

Apply it to the pullback of a very ample system from a normal projective
compactification `\bar T` to the normalization `\bar V` in the function
field of the one specified connected finite étale cover `V→T`.
The normalization is finite because varieties over a field are
excellent. The pulled-back linear system is base-point-free. For
dimension at least two, choose two hyperplanes with a nonempty
codimension-two intersection on the base, and choose a third avoiding
a component. Finiteness preserves codimension, so the hypotheses of
0G4F hold on `\bar V`. They also hold on the base. Thus one may choose
a common hyperplane whose base section and pulled-back section are
geometrically irreducible. Repeat until dimension one.

At each step retain the open conditions of smoothness on the smooth
locus, given by Stacks Lemma 33.47.3, Tag 0FD6,
<https://stacks.math.columbia.edu/tag/0FD6>. The eventual base curve
can avoid the singular locus of the original normal compactification,
which has codimension at least two. The restriction over `T` is a smooth
affine curve and its inverse image in `V` is a nonempty open subset of
an irreducible curve, hence connected. Only finitely many open conditions
are intersected, and over every algebraically closed field their
intersection has a rational point. No uncountability hypothesis is used.

To ensure that its image generates the ordinary Albanese `A_T`, first
choose `\bar T` as the normalization of a projective closure of the
graph of `T→A_T`. Thus the map extends to `\bar T`. The selected curve
is a complete intersection of ample hyperplanes. If its image were
contained in a translate of a proper abelian subvariety, the resulting
nonconstant quotient map would be constant on the curve. An ample
divisor on that quotient can be chosen to avoid the constant point
and meet the nonconstant projective image. Its pullback is a nonzero
effective divisor disjoint from the complete-intersection curve,
contradicting positivity of its intersection with ample powers. This
argument works for every possible quotient simultaneously and does
not require selecting finitely many nontorsion points over `Fbar_p`.

This verifies the exact geometric lemma of Section4.2 of the saved
derivation. Consequently its finite-component-group proof establishes
`H_T[n]→A_T(k)[n]` surjective for **all** `n`, and then `K_T` divisible.
The argument remains separate from the weaker prime-to-characteristic
Rojtman comparisons.

## 2. Curves, norms, and boundary tori

The direct primary curve input has now been opened:
Suslin and Voevodsky (1996), *Singular homology of abstract algebraic
varieties*, Inventiones Mathematicae 123, 61–94, Theorem3.1, p.65,
<https://www.math.ias.edu/vladimir/sites/math.ias.edu.vladimir/files/singular_homology_published.pdf>.
Its relative Picard description gives the integral degree-zero Suslin
group of a smooth affine curve as its generalized Jacobian with reduced
boundary modulus. The statement and beginning of the proof were read.
No prime-to-characteristic restriction is imposed in this curve result.

Spieß and Szamuely, arXiv:math/0009017v1, §3 pp.4–5, explicitly construct
the finite-flat Albanese pullback by the degree-`d` symmetric product
and prove the commutative point-cycle transfer diagrams. Section4,
pp.7–9, identifies the character lattice of the boundary torus with
boundary divisors algebraically equivalent to zero. These passages
were read, including the distinction between these integral constructions
and the later prime-to-characteristic torsion theorem.

In the saved alteration argument, the family on the smooth projective
alteration is restricted to the finite-flat open. The norm is then
composed with its inclusion in that projective alteration. Thus the
formula `d h=h b u` is an equality on actual integral point groups.
Divisibility and a **fixed** exponent `d` force the relation image to
vanish; tensoring with `Q` is not used.

For movement of zero-cycles on an affine curve with fixed reduced
boundary modulus, a short direct argument is available. Given the
finite set of points to avoid, choose a large effective divisor
supported in the desired nonempty open. Riemann–Roch with prescribed
values along the reduced boundary represents any given relative Picard
class by a difference of two divisors in that open. The chosen values
are one, so the relation is a Suslin relation. Applying this separately
in affine neighbourhoods of the finitely many original points gives
the movement assertion on a separated smooth parameter.

Two standard input locators have been identified but still require their
own opened passage in the final primary receipt: Milne, *Abelian
Varieties* (1986), Theorem3.1, p.106, for extension of a rational map
from a nonsingular variety to an abelian variety; and de Jong (1996),
*Smoothness, semi-stability and alterations*, Theorem4.1 and Remark4.2,
for the smooth projective alteration over a perfect field. Their
identified exact statements fit the use above; they are not being
substituted for the just-proved all-`n` torsion assertion.

## 3. Integral Albanese isomorphism for high-degree smooth sections

The supplied LaTeX source exists and is the working primary text:

`source/latex_sources/SGA2_EN/02_SGA2_EN_COMPLETE_READER.tex`

SHA256
`dd4c7483c1ed9cfbde1a614452cbbf6473fc09e9b530b22eaad1d1a01fb0a774`.
The passages at lines7813–7885 were read in full. The exact labels are
`XII.3.5` at line7844 and `XII.3.6` at lines7853–7860.

The official publication was opened first, before this supplied version
was located; this ordering is recorded rather than concealed. The
publication agrees with the supplied text. Its precise locators are
SGA2, Exposé XII, Corollaries3.5–3.6, original pp.152–154; in the
Laszlo recomposition arXiv:math/0511279v1, pp.120–121, PDF pages128–129.
The web extraction incorrectly rendered several `≥` signs as `>`;
the downloaded publication text and supplied LaTeX confirm the
inclusive inequalities.

Let `X` be smooth connected projective of dimension `d≥3`, and let
`H` be ample. Choose `m` sufficiently large that, for every `q≥1`,

\[
 H^1(X,O_X(-qmH))=H^2(X,O_X(-qmH))=0.
\]

This follows from Serre duality and Serre vanishing, since `d−1` and
`d−2` are positive. Choose a smooth `D∈|mH|`. From

\[
 0\to O_X(-(q+1)D)\to O_X(-qD)\to O_D(-qD)\to0
\]

one gets `H^1(D,O_D(-qD))=0` for every `q≥1`. Corollary XII.3.6
therefore gives **integral** injectivity `Pic(X)→Pic(D)`.

The sequence with `q=0` shows that
`H^1(X,O_X)→H^1(D,O_D)` is an isomorphism. In particular the map
of reduced Picard varieties has injective differential, so its kernel
has zero tangent space. Its kernel is finite because injectivity on
`k`-points excludes a positive-dimensional abelian kernel; zero tangent
space makes it étale, and point injectivity then makes it trivial.

It remains to show that the two Picard varieties have the same
dimension. Corollary XII.3.5 applies to smooth `X` of dimension at
least three and gives `π_1(D)≃π_1(X)` for the full étale fundamental
groups. For any prime `ℓ≠char(k)`, the Kummer sequence identifies the
rank of `H^1_et(-,Z_ℓ(1))` with twice the dimension of the reduced
Picard variety. The ranks are equal, and hence the Picard varieties
have the same dimension. The injective homomorphism just proved is
therefore an isomorphism. Dualizing gives

\[
 \operatorname{Alb}_D\xrightarrow{\sim}\operatorname{Alb}_X.
\]

This proves an isomorphism of varieties and integral point groups,
including the characteristic-primary part. The argument does not infer
that conclusion from equality of prime-to-characteristic Tate modules
alone. Nor does it assume that the full Picard scheme is reduced.

## 4. Prescribed points and reduction to surfaces

The divisor `D` can contain an arbitrary prescribed finite set of
smooth points. Stacks Lemma33.47.1 in Section0FD4 proves that a high
power of the ample bundle with those imposed vanishing conditions
gives an immersion away from the set. Lemma33.47.3 gives smoothness
there. At the finitely many points, Serre vanishing makes the map to
first jets surjective, so nonzero independent linear terms can be
imposed. These are finitely many further nonempty open conditions.

Choose successive high-degree smooth sections through the support of
the original zero-cycle, until a smooth projective surface `S` remains.
At each stage the preceding section theorem gives an actual Albanese
isomorphism. A point sum with zero Albanese on the original parameter
therefore has zero Albanese on `S`; the restricted correspondence
evaluates it identically. Curves contribute zero Albanese kernel, and
surfaces already have the required dimension. This closes the exact
all-characteristic, integral surface-generator statement from the packet.

## 5. Walker divisibility receipt

Achter, Casalaina-Martin and Vial, *The Walker Abel–Jacobi map descends*,
arXiv:2101.07506v2 (3 September2021), Theorem2.3 (Suzuki), printed p.12,
was opened with its complete proof. It states divisibility of the
Walker kernel and initiality among lifts along isogenies. This closes
the substantive known input in Section8 of the saved defect derivation.
The same paper's introduction, p.2, cites Murre (1985), TheoremC, for
ordinary Abel–Jacobi universality in codimensions `1,2,dim X`; this
implies equality with Walker in precisely those degrees. The Murre
passage itself has not yet been opened by this worker.

## 6. Status

The single-cover curve-selection gate and the integral high-degree
surface-section gate are now mathematically closed by the preceding
arguments with opened primary inputs. The integral equality of parameter
classes follows from the saved alteration/norm proof, with its remaining
standard extension/alteration citations explicitly identified. No source
proof comparison or final chapter admission is implied by this record.
