# Full reading of the Hua collection: root reader's allocation

Reader: GPT-6 Astra Pro, root; 4 December 2026. Source: the supplied
`field/hexagon/2611.00125v3/` tree. This record supplements the three other
readers' `hua_early.md`, `hua_middle.md`, and `hua_late.md`. The allocation
was expanded from the initially selected sections to the complete collection.
The earlier proposed targeted-reading exception is withdrawn.

I read the complete main `article.tex`, part 21 from its beginning through
the end of cote 77 (before cote 79), and all of parts 22, 23, and 24.
For the long parts I used a scratch reading copy that omits TikZ drawing
coordinates but retains all mathematical text, proofs, figure captions,
qualifications, and references. No theorem was accepted on the strength of a
search hit. These are notes on the supplied exposition, not a claim that I
compiled its Lean repository or independently checked every formal dependency.

## The collection's own scope and dates

The attached catalogue describes a collection covering 75 folders, whereas
the supplied article says 84 and includes updates through 23 November. We
record this discrepancy instead of silently assigning one date to all its
contents. The introduction explicitly separates the transcription, a modern
interpretation of it, the mathematical statement under written hypotheses,
and the formal proof. A successful formal proof does not establish that the
interpretation faithfully represents the manuscript.

Thirty-one proofs use Axiom's Stacks library, pinned in this article to
`f56a316`. The article says that much of this material lies in the
maintainer-unreviewed `StacksFrontier` portion. Its reports of other projects'
formalization are also reports: the collection did not compile the OpenAI
formalizations. The gate book uses the primary projects for those claims and
records their exact proof boundaries.

I read the complete introductory mapping of folders to subjects, the
bibliography, the thirteen open problems, and the seven concluding conjecture
discussions. The mapping is a routing aid, not a reason to import every
elementary lemma from another folder into this entrance volume.

## Main article: open problems and exclusions

1. **Mixed characteristic cohomological dimension.** The proposed global
   bound combines residue-field dimensions with a valuation term plus three.
   The example of the integers explains why a constant three can matter.
   The cited local excellent henselian theorem does not prove the global
   assertion. Route the full question to the cohomology volume.
2. **Fraction fields of local rings.** The suggested lower bound requires
   care about formally real fields and the distinction between regular,
   catenary, and Japanese hypotheses. It is not a theorem proved by the
   collection. Route to local algebra and cohomology.
3. **Deleted neighbourhoods and Hodge bounds.** The proposed range is
   `max(0,i-n+1) <= p,q <= min(i,n)`, with level bounded by
   `min(i,2n-1-i)`. The weight-spectral-sequence input is not verified there;
   the tempting gain by relative fibre dimension is false. Route the precise
   question to motives, retaining only the role of boundary topology here.
4. **Finite flat groups and Ext².** Breen's smooth-coefficient result does
   not settle the claimed finite-flat version with quasi-coherent
   coefficients. No such general vanishing is used in the book.
5. **The critical Lefschetz split.** The even-degree construction needs the
   extra cycle to come from a hyperplane section. A hyperplane section of
   the square has dimension `2n-1`; induction on the original dimension
   cannot simply be substituted. The odd-degree construction risks assuming
   the inverse Lefschetz correspondence it is meant to construct. This is
   a useful warning against circular proofs, not a new proof of a standard
   conjecture.
6. **An abelian-surface Picard torsor.** The Fourier--Mukai determinant
   calculation suggests the asserted cancellation for even Euler
   characteristic, but descent and sign conventions remain unreviewed.
   There is no canonical point supplied by the calculation alone.
7. **Kostant tori and opposite flags.** The proposed argument combines
   Kostant and Bălibanu; the count involves `|W|²/(hz phi(h))`. Some outer
   type-A cases have no fixed point. The formal coordinates for several
   classical types do not by themselves establish the general Borel-group
   translation. Excluded from the gate's selected claims.
8. **Classifying topoi.** The ultraproduct example distinguishes a chosen
   presentation from a presentation-independent coherence assertion. The
   countable-geometric-theory points theorem is a different statement.
9. **Foliation quotients.** The relevant later manuscript leaves are outside
   the attached page range, and one condition is textually uncertain.
   Monodromy and holonomy groupoids must be distinguished. Routed onward.
10. **Symmetric Picard stacks.** The universal vanishing assertion was
    withdrawn in the later notes; a free case over a point does not remove
    the higher obstruction. No affirmative universal statement is imported.
11. **Ramification-domain morphisms.** The displayed full-faithfulness
    assertion is not proved in this collection.
12. **One-curve Galois reconstruction.** Lifting to all covers, preservation
    of kernels, and one common inertia multiplier are necessary conditions;
    sufficiency remains open in the stated one-curve setting. A theorem on
    a large category of higher-dimensional varieties cannot replace it.
13. **Normal-crossing deleted neighbourhoods.** The suggested homotopy
    colimit and low-codimension description require hypotheses about the
    end and its interior; these do not follow merely from the names of the
    strata.

The concluding discussions of the standard, Hodge, period, homotopy,
section, GT, and p-curvature conjectures were read in full. Their historical
or project-status summaries are not used in place of the newer primary
papers read for the book. In particular, the gate's treatment of Hodge,
sections, and weak groupoids uses those primary proof arguments and keeps
unproved comparisons visible.

## Part 21, through cote 77

### Cote 152: a ribbon graph and its contour

The two permutations are an edge reversal and a cyclic ordering. Passing to
the boundary contour composes the latter with the former; omitting that
composition is a genuine error. A one-face condition forces connectivity.
The three-edge star gives a six-dart contour and checks the convention. The
collection proves the object dictionary, not all the functorial assertions
one might want. This reinforces the dart conventions already used in the
dessin chapter; the full contour theory belongs later.

### Cote 88: involutions and regular maps

The flag operators on a torsor are simple involutions. The two-step product
has order twice the least common multiple of the relevant parameters; the
odd product reverses the order in the intermediate expression. The usual
`(p-2)(q-2)=4` division separates spherical, Euclidean, and hyperbolic types.
The source corrects the manuscript's numerical wording. These are useful
convention checks for the regular-map chapter; they do not justify merging
different notions of regularity.

### Cote 161-6: icosahedral axes

The angle inequality is strict. The correct trigonometric identities give
`cos(alpha)=1/sqrt(5)` and `cos(2 alpha)=-3/5`. The golden-ratio coordinate
model has six axes; its quadratic dot-product identities remain meaningful
in characteristic five, where isotropy appears. The proposed alternate
cosine is not a root of the same golden equation. Three nonisotropic axes
force a square root of five. An antipodal graph symmetry reverses
orientation, so a count of 60 rotations is not a count of every graph
automorphism. The finite coordinate checks do not automatically identify
all abstract graph models.

### Cote 73: polygons and consecutive triangle areas

I read and checked the quadrilateral proof, including the inverse formulas.
For edge vectors `u0+u1+u2+u3=0`, the four adjacent determinants obey
`mu0+mu2=mu1+mu3`. Their projective class is unchanged by a linear change
of coordinates. If `mu1` is nonzero, Cramer's rule gives
`mu1*u2 = -mu2*u0 + (mu3-mu2)*u1`; an inverse chart is
`u0=(m1,0)`, `u1=(0,1)`, `u2=(-m2,(m3-m2)/m1)`, followed by the closing
edge. A cyclic change covers the other charts. An edge collapses exactly
when its two adjacent area coordinates vanish. The four collapsed-edge
points form a projective frame. The book includes this concrete moduli
example, with a proof, while restricting the classification to fields.
Polynomial identities over every ring are not a proof of an integral
moduli-scheme isomorphism.

The remainder studies the multiplier equations for the area map. Adjacent
multiplier coordinates determine a solution, so their space has dimension
at most two. The special zero-coordinate solution is governed by partial
vertex sums and a symmetric-square identity. The two-dimensional exceptional
case is a periodically repeated triangle. Over a sufficiently large field,
the union-of-coordinate-hyperplanes argument separates the generic and
special cases. The source also gives a nine-gon example with one zero
multiplier. These finer singularity classifications are routed to the
polyhedra volume, not silently asserted as a complete geometric
classification in the gate.

### Cote 74: generalized cubic graphs

The local triangle condition produces three sets with fixed-point-free
involutions and a quotient Latin-square pattern. An extra condition, read
from an uncertain margin, is needed for uniqueness of an upper triangle.
The trivial double-cover example over the two-element Latin square meets
the simpler conditions but has an edge in two triangles. In the group
model a product-preserving identity forces exponent two; this does not
prove that every Latin square is a group. The stated Klein-case count
also has a formalization boundary. Routed to combinatorial structures.

### Cote 76: separated generators

Commutation of nonadjacent generators lets a missing index separate the
left and right generated subgroups. Under the required ordering of the
index sets, the corresponding quotient map onto a fibre product is
surjective. This supports a vertex-transitive ordered or semisimplicial
construction. The stronger horn condition is not equivalent to
transitivity: a triangle boundary gives a counterexample. No homotopy
equivalence is inferred solely from this elementary quotient statement.

### Cote 77: quadratic forms and extension across two

For an odd-rank universal polar matrix the determinant is divisible by
two; the antisymmetric reduction proves divisibility, not a general
regularity assertion. In even rank the signed determinant is a square
modulo four. The proof compares with an antisymmetric matrix, uses a
determinant identity, and descends the square from the fraction field;
the hafnian expression records its reduction modulo two.

For pure quaternions the commutator identity has the factor `-4`, and the
orthogonal equal-norm construction has an explicit inverse. The source
formalizes field coordinates, not the entire Weil-restricted scheme.
For a unit vector, the reflection formula works also in characteristic
two. Isometries fixing its orthogonal hyperplane can vary over idempotent
components, so a connectedness hypothesis matters in a uniqueness claim.

The extension argument across two needs finite étaleness. A merely finite
extension obtained by adjoining a square root after inverting three is
not enough. With the stated normality, regularity, and étaleness
hypotheses, reduction modulo two and a divisibility argument yield a
discriminant of the form `b²-4c`. Uniqueness of compatible morphisms is
not existence of an isomorphism. These results belong to the quadratic
and local-algebra volumes.

## Part 22: orientation theories

I read all of the orientation-theory discussion. The axioms specify a
two-element orientation set and Stokes maps for hyperplanes, with opposite
normal directions giving opposite identifications. The determinant-sign
action follows from transvections, squares of diagonal entries, and a
reflection. Induction on dimension then gives the unique comparison
between two theories that already exist. The existence of such a theory,
the Koszul product rule, and the normalization of Stokes' formula are
explicitly outside the formalized result. This is a useful foundational
distinction; the full construction is routed to topology and cohomology.

## Part 23: ramification and a profinite exercise

The determinant test says that a rectangular integer matrix is invertible
over every `Z_l`, for `l` different from `p`, precisely when it is square
with determinant a signed power of `p`. The geometry identifying this
matrix with tame inertia is an additional input. A primitive degree
axiom system does not force uniqueness without a further axiom away from
the empty base: finite sets with a thickened degree bound give a
counterexample. With that axiom and universally epic trivializations,
the inductive diagonal-splitting proof characterizes degree `n` by local
splitting into `n` copies. The formal covering parameter is not itself
a theorem of effective descent.

The ramification-domain full-faithfulness assertion, the global central
extension whose class is a normal-bundle Chern class, the general
tame-cover/root-stack correspondence, and the infinite-discrete-group
torsor comparisons are reported with explicit gaps. They are not used
as proved theorems here. The local normal-crossing calculation is a
separate classical theorem.

The profinite exponent exercise has a short complete argument. In a
dihedral quotient of order `2N`, two reflections have an `N`-cycle as
their product. An odd compatible exponent leaves the reflections fixed,
and the imposed product relation forces its residue modulo `N` to be
one. Since this works for all `N`, the exponent is one. Only oddness is
needed, whereas exponent zero is an excluded counterexample. The related
GT relation reverses factor order; in that convention the trivial
associator has the two multipliers `+1` and `-1`. The collection does
not formalize the remaining reduction involving the six anharmonic
symmetries. This distinction agrees with the book's GT conventions.

The other displayed claims were also read: the Teichmüller--Galois
category, several-parameter tame monodromy, dominant faithfulness,
local complete-intersection asphericity, reconstruction from one curve,
and cusp specialization. Their caveats are substantial. Higher-dimensional
polycurve arguments cannot assume a semi-abelian embedding; the universal
elliptic curve minus zero supplies an obstruction. The one-curve conjecture
is not replaced by Topaz's sufficiently large category or Pop's
higher-dimensional tripod theorem. The book keeps this distinction.

## Part 24: integral icosahedra and pseudo-reflections

I read the full proofs and qualifications for cotes 70, 86, and 72.

For cote 70, the universal ring is `Z[a]/(a²+a-1)`. Three affine
reflections permute twelve explicitly given vertices. Units among the
coordinates and two-by-two minors prove distinctness, absence of three
collinear vertices, and absence of an unrelated vertex in a face plane
over every nonzero algebra over this ring. The proof transports to a
small set of representative pairs and faces using finite permutation
tables. This is stronger than checking several residue fields.

In characteristic five the centered vertices and their doubles give
the 24 nonzero isotropic vectors. The six vertex directions, fifteen
edge directions, and ten face directions exhaust the 31 projective
points. The two tangency types explain the split into 60 and 40
nonisotropic vectors. The group has order 120 over every nonzero base
ring by comparing the kernels of the free-group actions on affine
coordinates and on the vertex indices. The formal result does not
alone identify this group with the Coxeter presentation.

The invariant quadratic function is unique because a nine-by-nine
minor is a unit. Its ternary half-discriminant is one, and its polar
determinant is two. The homogenized discriminant has norm five; away
from five the derivative matrix is invertible, while in characteristic
five its kernel is the line through the cone vertex. The claimed
scheme smoothness still uses the usual geometric translation of this
coordinate calculation.

The higher-rank universal reflection formulas give involutions and
commutation at separated indices. On the adjacent two-plane the
product has trace `a` and determinant one, so its annihilating
polynomial is `(t-1)(t²-at+1)`. Orders three, four, and five have
integral criteria valid even in the corresponding small
characteristics. For arbitrary order the general criterion is
divisibility by that cubic. In characteristic zero, the reciprocal
cyclotomic identity converts it to the minimal polynomial of
`2 cos(2 pi/p)`; separability is essential in that last step.

Cote 86 reconstructs five triples of opposite edge directions from
the icosahedral adjacency graph. Every flag determines an automorphism,
giving 120 of them. Their action on the five triples has image `A5`
and kernel generated by the antipodal involution. Numbering the five
triples gives 60 oriented numberings for the hemi-icosahedral flags.
The two printed flag dictionaries differ by conjugating one
involution, and the mislabeled product has order two rather than
three. The full category-theoretic faithfulness assertion and an
orientation-based direct-product splitting are not part of this
formalization.

Cote 72 computes a deformation between additive and multiplicative
groups: `u*v=u+v+rho*u*v`, with `1+rho*u` invertible. The centralizer
of the specified pseudo-reflections is scalar plus a single rank-one
operator; invertibility gives the product with this deformation
group. The source proves a statement on points over all rings,
not all its asserted projective group-scheme consequences.
The invariant-subspace list has extra terms when a neighbouring
parameter vanishes. Irreducibility on the distinguished hyperplane
also requires the center to lie outside it; omitting `rho != 0` is
an error. A basis pinned by a starting vector rigidly classifies
the normalized representation by its parameters.

Finally, independence over a ring is weaker than being a direct
summand. The example over the integers with starting vectors
`e0` and `e0+2e1` has independent vectors but nonunit transition
coefficient two. The corrected strong-freeness statement has an
inductive triangular proof. Existence over a local ring uses
surjectivity and one of three candidate vectors, including over
the two-element residue field; it is not a global trivialization
of an arbitrary locally free module.

## Disposition for the entrance volume

The book uses selected results that explain its manuscript themes:
quadrilateral moduli, polygon topology, tame-stratification limits,
finite integral polyhedra, and the distinction between a formal
statement and an interpreted archival assertion. The nine dedicated
project papers receive their main-result treatment separately. The
rest of this large collection is read and routed, not promoted to
additional unproved conclusions in the gate. Its coordinate examples
support later Books IV and VI; its local-algebra, cohomological, and
motivic material belongs to the corresponding later volumes.
