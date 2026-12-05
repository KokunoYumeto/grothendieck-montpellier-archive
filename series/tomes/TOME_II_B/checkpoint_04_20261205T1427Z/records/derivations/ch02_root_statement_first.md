# Chapter 2: root derivation from extracted statements

Saved 5 December 2026 after reading the sixteen complete chapter statements
in STATEMENTS_ONLY_CH02.tsv and before reading their inherited proof bodies
or the separate worker's complete cylinder/sixfold/effective derivations.
Configuration: GPT-6 Astra (OpenAI), ChatGPT Pro mode, reasoning effort not
separately exposed, TOME_II_B/root. No model override.

## Exposure and limits

This is not a completely blind discovery record. Earlier worker messages
and continuation summaries already named the spreading/specialization
method for the cylinder theorem, Friedlander's fivefold and Walker's
morphic target for the sixfold, and several effective-construction bounds.
The root had not read the full proofs. The source statement extractor had
read them; that does not make this root reading a reset of its exposure.
The following arguments are written before comparison, with unverified
classical inputs and unresolved steps explicitly identified. An argument
here is not automatically admitted to the book.

## 1. The correspondence ideal and endpoints

Let N^i(X) be the sum of Z_*K_T, where T is smooth connected projective,
K_T is the degree-zero Albanese kernel, and Z is an integral Chow
correspondence. Every degree-zero cycle on connected T is algebraically
trivial: connect the finitely many supporting points by connected curves,
then normalize and use the degree-zero divisors on those curves. Thus
N lies in CH_alg. This uses the classical curve-generation description
of algebraic equivalence, to be opened and cited rather than reproved at
length in the book.

For a correspondence W from X to Y, W_*(Z_*v)=(W composed Z)_*v by the
Chow correspondence formula. Hence N is stable under correspondences.
Multiplication by beta on X is the diagonal correspondence with beta,
or directly (Z_*v) beta=(Z p_X^*beta)_*v by projection formula.
This proves the ideal property. Graphs and transpose graphs give proper
pushforward and the refined pullbacks between smooth varieties.

For codimension one, a divisor Z on T times X gives, after subtracting
its fibre at a base point, a morphism T to Pic^0_X,red. Its value on
degree-zero cycles factors through Alb_T by the universal property.
It therefore kills K_T, proving N^1=0. The reduction of Pic^0 is relevant
in positive characteristic; a statement using a nonreduced Picard scheme
as though it were an abelian variety needs repair.

In top codimension n=dim X, composition with alb_X sends Z_*v to a
homomorphism Alb_T to Alb_X applied to alb_T(v), so N^n is contained in
K_X. The diagonal correspondence with T=X gives the reverse inclusion.
The degree map splits after choosing a rational point; over the
algebraically closed field there is such a point. Albanese surjectivity
on CH_0^0 then gives CH_0/N=Z direct-sum Alb_X(k).

## 2. Rectangle, divisibility and tau-trivial factors

Write algebraically trivial alpha and beta as sums of parameter-fibre
differences. On parameter products S times T their product is the image
of the rectangle

  [(s,t)]-[(s,t0)]-[(s0,t)]+[(s0,t0)].

The Albanese of the product is Alb_S times Alb_T, and the rectangle maps
to zero in each factor. Its image therefore belongs to N. This proves
the square-zero statement without claiming that the product is rationally
zero. The group CH_alg is divisible over an algebraically closed field:
curve parameters factor through Jacobians, whose multiplication-by-m
maps are surjective on points. Its quotient P is divisible too.
For alpha algebraically trivial and m beta algebraically trivial, choose
gamma algebraically trivial with m gamma=alpha. Then alpha beta=
gamma(m beta) belongs to N. This uses divisibility in CH_alg itself,
not an unsupported division in the entire Chow group.

## 3. Necessary multiplier and abelian parameter

For a smooth projective T, choose a smooth projective curve C mapping to
T such that J(C) to Alb_T is surjective. A complete-intersection curve
should supply this over an algebraically closed field; its exact
characteristic-independent source is to be checked. Poincare complete
reducibility gives an abelian subvariety B of J(C) mapping isogenously
to Alb_T. A quasi-inverse isogeny Alb_T to B composes to multiplication
by a positive integer m. The normalized Poincare divisor on J(C) times
C supplies the corresponding degree-zero zero-cycle class on C.
Compose it with Alb_T to J(C), then with C to T and finally Z.
The resulting W on Alb_T times X induces m phi_Z in P.

No assertion with m=1 follows from this argument: the quasi-inverse
requires an isogeny multiplier. A claimed integral universal cycle must
be checked separately. For tau-trivial D on T times X, the class of
p_T^*v for a degree-zero cycle v is algebraically trivial. The rectangle
result makes D p_T^*v vanish modulo N(T times X), and proper pushforward
makes D_*v vanish modulo N(X). Thus phi_Z depends only on the tau-class
of Z. The precise codimension of the composed parameter correspondence
must be checked in the source comparison.

## 4. Integral cylinder theorem: torsion and specialization route

The crucial auxiliary assertion is that Bloch's torsion class lambda_l
kills N^i intersect CH^i[l-infinity]. Suppose z=sum_j Z_j*v_j with
v_j in K_Tj and l^a z=0. The whole equality, the torsion relation and
the Albanese-zero relations must be spread together over a connected
finite-type base. It would be invalid to assume each summand is
l-primary torsion merely because their sum is.

At a suitable geometric closed point over a finite field, every
degree-zero Chow class on each smooth projective T_j is torsion. The
prime-to-characteristic Roitman theorem identifies its l-primary
torsion with the Albanese l-primary torsion. The spread Albanese map
need not be asserted universally to commute with base change. Instead
spread the actual map T_j to its abelian Albanese target and use the
H^1 isomorphism: smooth proper base change preserves that isomorphism,
so the induced l-adic Tate map remains an isomorphism and kills no
l-primary Albanese torsion. The specialized v_j then has no l-primary
part. Their pushforward sum has order prime to l; it is also killed by
l^a, hence is zero.

Compatibility of Bloch's lambda_l with this specialization, together
with the locally constant finite-coefficient proper-smooth cohomology,
should force lambda_l(z)=0 on the original geometric fibre. This step
requires the exact primary specialization statement. The Q_l/Z_l
target cannot simply be called a finite local system: choose a finite
coefficient representative, and use a later finite level to witness
vanishing. Local constancy of each finite level propagates that
vanishing. The exact definition and target of Bloch's map in arbitrary
codimension are unverified at this point and must be opened.

Now take a in A[l-infinity]. One must not assume [a]-[0] itself is
l-primary torsion in CH_0(A). Roitman supplies a torsion zero-cycle v
with alb_A(v)=a. Its difference from [a]-[0] is in K_A. Thus u_Z=0
integrally implies Z_*v lies in N, and it is l-primary torsion. The
lemma gives lambda_l(Z_*v)=0. Functoriality identifies this with the
cohomological correspondence applied to lambda_l(v). For zero-cycles,
the torsion-class identification with the Albanese torsion supplies the
entire group H^{2dim A-1}(A,Q_l/Z_l(dim A)). Duality therefore kills
the transpose cylinder into H^1(A,Z_l). The precise duality statement
must include its coefficient and degree conventions, rather than
cancel a torsion pairing informally.

Negative control: over an algebraic closure of a finite field, E(k) is
torsion, so the rationalized map E(k) tensor Q is zero even for the
diagonal divisor on E times E. Its cohomological cylinder is identity.
Consequently rationalized vanishing cannot replace the actual integral
homomorphism premise.

## 5. Morphic cylinder and sixfold construction

Assume the opened Friedlander input supplies a smooth projective
fivefold Y and gamma in CH_2(Y) with zero integral Betti class and
nonzero suspension s(gamma) in L_1 H_4(Y,Q). If the initial class is
only rationally homologically zero, multiplying by the order of its
integral Betti torsion makes the class integrally zero without killing
its nonzero rational Lawson image. The exact theorem and its degree
conventions remain to be checked.

Put X=Y times E and let D=Delta_E-E times 0-0 times E. In the ordering
E_parameter times Y times E_target, take Z=gamma external D. It has
codimension 4, and its integral Betti class is zero. Its fibre difference
is gamma times ([a]-[0]). The Lawson cylinder is the external product
of gamma with H_1(E). To detect it, intersect with a dual H_1(E) class
and push to Y. The degree shift in the Lawson intersection on the
one-dimensional E produces s(gamma), multiplied by the intersection
number. This point must be checked in the precise Lawson product
formalism; it is not the ordinary Betti cylinder, which is zero.

Walker's morphic Abel-Jacobi map should kill N by correspondence
naturality: for zero-cycles on T its target is Alb_T, and hence the
parameter Albanese kernel maps to zero. It gives a map P to the
morphic Jacobian. For a family from A, its map is induced on generalized
Jacobians by the Lawson H_1 correspondence. A nonzero rational map
from pure weight -1 H_1(A) has nonzero map on the complex/F^0 quotient:
strictness makes its image a pure weight -1 sub-Hodge structure, which
cannot lie in F^0 and its complex conjugate at once. The image of a
nonzero complex line is uncountable, whereas the period subgroup and
its rational saturation are countable. Some family value is therefore
nontorsion. This proves nonzero u_Z tensor Q, provided the IMHS
Jacobian construction, strictness and naturality are exactly available.
Those are substantive primary inputs to be opened, not suppressed.

The same description gives zero morphic family iff zero Lawson
cylinder; it does not identify the morphic target with a finite-
dimensional abelian variety. Only the stated last Walker-to-ordinary
Jacobian arrow may be called an isogeny.

## 6. Bounded vector-bundle classes

Uniform regularity for a bounded family gives a common O(-n)^N
surjecting onto all its members and finitely many Hilbert polynomials.
Thus (i) implies (ii). Under (ii), the quotient families F and G lie in
a finite union of Quot schemes. The vector-bundle locus has universal
locally free quotients; kernels of the fixed O(-n)^N to G form another
bounded family. If E is this fixed source, xi+[E]=[F]+[ker(E to G)].
Uniform generation for the bounded direct-sum family gives a fixed B
surjecting onto every representative. This proves (iii), with finite
P_xi inherited from the finite polynomial sets. Conversely (iii) puts
all representatives of xi+[A] in a finite union of Quot(B,P) schemes,
and subtracting fixed A proves boundedness. The classical Quot and
relative-regularity inputs need exact citations; no compactness of an
unspecified moduli set is assumed.

## 7. Leading Chern class and rational pencil

The filtration/Chern identity is a known integral Riemann-Roch input:
c_j vanishes below support codimension and c_i[O_V]=
(-1)^{i-1}(i-1)![V]. Additivity follows because all lower terms vanish
in the Whitney formula. Together with surjectivity of the cycle map
to gr_F, the factorial identity gives a rational inverse. For a surface
F^3=0 and the factorial at i=2 is one up to sign, giving the integral
isomorphism. The identity itself will be cited, not presented as newly
proved from a rational Chern character that loses integral information.

For the pencil statement, localization makes CH^i(Bl_C X) surject onto
the generic fibre. The blow-up formula expresses it as the pullback
from X and exceptional terms. After restriction, every exceptional
term lies in alpha_eta* CH^{i-1}(C_{k(S)}). Since S is rational,
k(S) is a purely transcendental extension of k, and homotopy invariance
plus localization makes CH(C) to CH(C_{k(S)}) an isomorphism. Thus all
exceptional terms come from the asserted CH^{i-1}(C). One need not
assume an unjustified splitting of the tautological exceptional line
bundle: the whole Chow group over the rational function field descends.

## 8. Divisor criterion, higher codimension and quintics

Matsusaka's divisor criterion is classical and must have an opened exact
source. It is not to be reproved from numerical Riemann-Roch without
justifying algebraic equivalence of a multiple.

For the higher-codimension obstruction it suffices to find a threefold
over Qbar with a codimension-two numerically trivial but nontau class,
remaining nontau after extension to C. A merely very-general complex
example does not establish this arithmetic field claim. Given such
gamma on W, use W times P^{n-3} and gamma h^{i-2}; multiplication by
h^{n-i-1} and projection recover gamma. This proves the full range
2<=i<=n-1 once the base example is verified.

For the quintic, the classical infinite-dimensional Griffiths group
input is combined with Pic(V)=Z h, rational H^4(V)=Q h^2, and degree
classification of zero-cycles modulo algebraic equivalence. The class
h^2 splits the codimension-two cycle-class image. Thus A^2(V)=Q h^2
direct-sum Griff^2(V)_Q, while A^1 and A^3 have the stated rank-one
forms (deg h^3=5). For any smooth hyperplane section Y, NS(Y)_Q is
finite-dimensional, so its Gysin image is. Localization for cycles
modulo algebraic equivalence then leaves an infinite-dimensional
A^2(V minus Y). This last localization can be justified by closing an
algebraic-equivalence family from the open subset into the product
with V; any extra boundary fibres lie in the removed Y. Exact source
statements and the distinct very-general/Qbar scopes need checking.

## Next comparison gates

Open the exact primary inputs, then compare these saved steps with the
inherited arguments. The torsion specialization, Lawson product/IMHS
steps, miniversal-cycle and regular-representative dimension criterion,
and Galois torsor descent have not yet been fully checked here. The
torsor and representative arguments are left for separate derivation
before their inherited proofs are read. No Chapter2 proof is printed
by this note and no inherited status is downgraded by these current gates.

## 9. Subsequent statement-first derivation: regular representatives

This section was appended before the root read the inherited regular-
representative proof or the worker's new Picard/Albanese derivation.
The earlier source-map titles exposed that a miniversal-cycle argument
would be used; no proof step was supplied to the root for this part.

For a regular homomorphism rho:CH_alg^i(X) to B(k), images of individual
curve families lie in images of homomorphisms from their Jacobians.
The sum of finitely many such abelian subvarieties is an abelian
subvariety. Choose a finite sum of maximal dimension. Every additional
curve-family image is contained in it, since otherwise the dimension
would increase. Thus the image of rho is the full point group of this
abelian subvariety; no uncountability assumption on k is needed.

If rho is surjective, choose a finite product J of curve Jacobians
mapping onto B and carrying the summed normalized Poincare cycles.
Poincare complete reducibility gives g:B to J with f g=[m]_B for a
positive m. Pulling that summed cycle back along g gives a cycle on
B times X whose rho-valued map is [m]. This proves the miniversal
clause without asserting an integral universal cycle.

Assume dimensions of all surjective regular targets are bounded.
Choose a surjective rho:D to B of maximal dimension, and fix its
miniversal cycle W inducing [m]. For any other regular psi:D to C,
the image B' of (rho,psi) is an abelian subvariety of B times C.
Projection p:B' to B is surjective and, by maximal dimension, is an
isogeny. Every such regular lift rho':D to B' above rho satisfies a
uniform degree bound: evaluating rho' on W gives a morphism h:B to B'
fixing zero, hence a homomorphism, and p h=[m]_B. Therefore
deg(p) deg(h)=m^(2dim B), so deg(p) is bounded by that fixed integer.
This argument includes inseparable isogenies; scheme-theoretic degree
is the one used. A bound on dimensions alone does not immediately
remove a finite kernel, so this degree argument is essential.

Choose among all such regular lifts one rho_0:D to B_0 for which the
degree of B_0 to B is maximal. Given any regular target psi, form the
image of (rho_0,psi). Its projection to B_0 is an isogeny, and its
composition to B is another lift. Maximality of the degree forces this
projection to have degree one, hence be an isomorphism of abelian
varieties. Thus psi factors through rho_0. Uniqueness follows from
surjectivity on points. Conversely a universal abelian target bounds
the dimension of every surjective target by its own dimension.

The image-as-subvariety and Jacobian-family construction must be cited
or explained with their exact regularity hypotheses. The above is a
candidate complete algebraic proof of the dimension criterion, pending
the primary-source comparison. It is not labelled a new result.

## 10. Subsequent statement-first derivation: the family torsor

For the Galois-equivariant regular rho over K^s, choose t_0 in T(K^s).
Smooth nonempty T has such a point over the separably closed field.
Regularity supplies f:T_(K^s) to B_(K^s) with
f(t)=rho(Z_t-Z_t0). Define

  c_sigma=rho(Z_(sigma t0)-Z_t0).

Galois equivariance of rho gives c_(sigma tau)=c_sigma+sigma c_tau.
The point and the finitely many values defining its finite orbit have
finite fields of definition, so this cocycle is continuous. The
semilinear action y maps to sigma y+c_sigma descends B_(K^s) to a
B-torsor P_Z. The identity

  f(sigma t)=sigma f(t)+c_sigma

makes f descend to a K-morphism T to P_Z. A change of t0 changes the
cocycle by a coboundary and the trivialization by the corresponding
translation. Effective descent for the proper torsor and for the map
is a classical input to cite exactly.

For two families, choose their base points and use the product base
point. The cocycle of the sum is c_Z+c_W. This is precisely Baer sum
of B-torsors, and the descended family map is induced by addition of
the two trivialized maps. Surjectivity of rho is unnecessary for this
argument. The method is a direct cocycle derivation, saved before the
inherited torsor proof is opened.

## 11. Distinct characteristic-zero route: comparison gate

The inherited cylinder comparison reports a separate characteristic-
zero Abel-Jacobi argument. The user's method-retention rule requires
that argument as well as the uniform specialization proof when both
survive checking. Its candidate mechanism is: the ordinary Abel-Jacobi
map kills every correspondence image of a parameter Albanese kernel,
and Bloch's Proposition3.7 identifies its restriction to the relevant
torsion cycles with the torsion cycle map. The exact subgroup and
integral-cohomology torsion in that comparison must be checked before
claiming lambda vanishes. It would be insufficient merely to identify
the rational intermediate-Jacobian lattice and ignore a finite torsion
summand. No completed proof of this separate route is claimed here yet.

### Characteristic-zero route after its exact primary statement was supplied

At 13:46 UTC the primary-source worker reported a fresh visual reading of
Bloch1979 Proposition3.7, printed pp116–117, including its proof. Its
domain is l-primary torsion cycles with zero integral homology class.
It identifies lambda_l with the torsion Abel-Jacobi map, embedded through
the torsion-free integral lattice into Q_l/Z_l cohomology. It does not
identify that torus torsion with all torsion-coefficient cohomology.

For z in N intersect CH[l-infinity], algebraic triviality gives zero
integral Betti class, so the precise domain condition holds. The
correspondence functoriality of Abel-Jacobi, and its equality with
Alb_T on zero-cycles, kill each image Z_*K_T and hence their finite sum.
Thus AJ(z)=0. Proposition3.7 then gives lambda_l(z)=0 inside the full
cohomology target through its specified embedding. Finite torsion in
the integral cohomology does not invalidate this argument: the actual
lambda class of z lies in the embedded torus-torsion subgroup.

For an arbitrary algebraically closed characteristic-zero k, descend
the finite expression for z, its torsion rational-equivalence witness
and its Albanese-zero witnesses to a finitely generated field F.
Embed an algebraic closure of F into C and into k. Invariance of etale
cohomology under algebraically closed field extension, with naturality
of lambda, transports the complex vanishing to k. It is not necessary
to embed the entire possibly very large field k into C. This completes
the separate characteristic-zero proof, subject to the exact cited
Abel-Jacobi functoriality and base-change inputs. It will be retained
alongside the uniform specialization method.
