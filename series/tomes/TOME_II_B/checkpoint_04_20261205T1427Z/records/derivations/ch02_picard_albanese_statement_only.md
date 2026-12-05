# Chapter 2: Picard–Albanese parameter equivalence, statement-only derivation

## 0. Assignment, exact packet, and exposure chronology

Worker: the existing /root/bivariant_reproof worker, with the same inherited
configuration recorded for Chapter 1: GPT-6 Astra (OpenAI), ChatGPT Pro mode,
reasoning effort not separately exposed. No model override was used.

The only Chapter 2 source opened before saving this derivation was
records/STATEMENTS_ONLY_CH02.tsv, SHA256
36ac97191bb446203978e9730c7c1e6fb82a614d689fe888e8e05cbb53b410cb.
The first whole-file read was output-truncated, so its label list and the
relevant complete rows were extracted from the same packet. No inherited
Chapter 2 proof, original chapter, related-paper proof, or new literature
treatment was opened during this derivation.

This worker has not previously worked on Chapter 2. There was incidental
earlier exposure to the separate cylinder-theorem summary in
DECISIVE_STEPS.md while preparing Chapter 1 records. That summary concerns
specialization and torsion, is outside the present assigned scope, and is
not used here. The proof-free packet itself contains statements from
other Chapter 2 areas; reading those statements is recorded rather than
represented as no exposure whatever.

The assigned core is:

- CH02-ST-prop:bce-ideal: the ideal, functoriality and Picard/zero-cycle
  endpoints;
- CH02-ST-prop:bce-parameter: one positive multiplier on the fixed
  Albanese parameter and invariance modulo tau-equivalence;
- the precise curve/Jacobian/abelian characterization of ordinary
  algebraic triviality, needed to distinguish integral assertions;
- supporting CH02-ST-prop:bce-squarezero;
- the miniversal-cycle clause of CH02-ST-prop:bce-regular, as a direct
  additional consequence, without claiming its bounded-dimension
  criterion has been re-proved.

The packet does not contain a separate theorem explicitly entitled
curve-versus-abelian parameter equivalence. Accordingly Section 2 states
the exact assertion derived here rather than silently attributing a
stronger statement to the packet.

The completeness worker is separately deriving thm-albanese-parameters,
open movement, divisibility, surface generators, nonproper/sheaf and
defect/support statements. We exchanged only scope information before
saving, with no inherited proof hints. This record supplies a definite
open-curve observation, not a purported proof of their whole theorem.

No literature-priority or facsimile claim is made.

## 1. Definitions and foundational inputs

Throughout, k is algebraically closed, in arbitrary characteristic.
All Chow groups are integral unless tensoring with Q is explicitly shown.
The target X and the projective parameters are smooth connected projective.

For a smooth connected projective T, let

  K_T = ker[alb_T:CH_0(T)^0 -> Alb_T(k)].

For Z in CH^i(T×X), its action on zero-cycles is

  Z_*v = (p_X)_*(Z · p_T^*v).

The definition of the Albanese parameter ideal is

  N^i(X) = sum_{T,Z} Z_*K_T.

Put P^i(X)=CH^i_alg(X)/N^i(X) and
A^i_Alb(X)=CH^i(X)/N^i(X).
After a basepoint is fixed, an abelian parameter A has

  u_Z(a) = [Z_a-Z_0] in P^i(X).

A tau-trivial cycle means a class some positive multiple of which is
algebraically trivial.

The derivation uses the following classical foundational inputs; their
precise primary locators still need verification after this record is saved.

F1. Integral Chow correspondences on smooth projective varieties compose
associatively, satisfy projection formula and refined pullback/base-change,
and preserve algebraic equivalence. Pullback by an arbitrary map between
smooth varieties is available in Chow cohomology. A finite list of
marked points in a smooth connected projective variety over an infinite
field can be joined by smooth connected projective curves, using Bertini
with prescribed points or a chain thereof.

F2. For a smooth projective pointed curve (C,c_0),
CH_0(C)^0=Pic^0(C)(k)=J(C)(k), integrally. There is a normalized
Poincare line bundle P_C on J(C)×C whose fiber at a has divisor class a
and whose fiber at 0 is trivial.

F3. The reduced connected Picard scheme of a smooth projective variety
is an abelian variety. A line bundle on T×X defines the usual morphism
to the Picard scheme. The pointed Albanese is universal for pointed maps
to abelian varieties; its image generates the Albanese. Products have
product Albaneses. The Albanese of an abelian variety is the variety
itself with its identity basepoint.

F4. A rational map from a smooth variety to an abelian variety extends
to a morphism (the Weil extension property). The sum of a finite family
of zero-cycles in a smooth projective target defines its usual Albanese
map. These facts give the correspondence compatibility proved in Section 4.

F5. Poincare complete reducibility: if q:B->A is a surjective
homomorphism of abelian varieties, there are a homomorphism
j:A->B and an integer m>0 such that qj=[m]_A. This remains true in
positive characteristic, with no assertion that m is prime to the
characteristic.

F6. Multiplication [m] on an abelian variety is finite surjective for
each m>0. Since k is algebraically closed, it is surjective on k-points,
including when the characteristic divides m.

No resolution of singularities, alteration, Roitman torsion theorem,
cylinder theorem, or injectivity of an Abel–Jacobi map is used in the
proper-parameter proofs below.

## 2. Exact integral curve/Jacobian/abelian equivalence

### Proposition 2.1: algebraically trivial classes

For z in CH^i(X), the following are equivalent:

1. z is algebraically trivial.
2. z is a finite sum of differences Z_c-Z_c0 for cycles on smooth
   connected projective curves C×X.
3. z=W_a-W_0 for some abelian variety A, some integral
   W in CH^i(A×X), and a in A(k).

Moreover, W in (3) can be chosen so that a -> W_a-W_0 is a group
homomorphism to CH^i(X) itself, before taking the quotient by N.
One can take A to be a finite product of Jacobians.

Here the usual curve definition of algebraic equivalence may start
with open smooth curves. Completing a smooth curve and taking closures
of cycle representatives extends the family to a smooth projective
curve because k is perfect and X is projective. Restriction back to
the open curve preserves the fiber classes. Finite sums and curve
chains cover the usual equivalence relation. Thus (1) and (2) agree.

For (2)->(3), consider first one pointed curve C and
Z in CH^i(C×X). On J=J(C), form the integral cycle

  W = (p_JX)_*(p_JC^* c_1(P_C) · p_CX^* Z)
      in CH^i(J×X),                                          (2.1)

where the projections are from J×C×X.
The codimension is 1+i-dim(C)=i. For a in J(k), refined base
change gives the exact equality

  W_a = Z_*(D_a),   W_0=0,                                   (2.2)

where D_a is any degree-zero divisor class representing a.
For the Abel map j_C(c)=O_C(c-c_0),

  W_{j_C(c)}-W_0 = Z_c-Z_c0                                 (2.3)

in integral CH^i(X). No multiplier appears.

Since a -> D_a is the group isomorphism J(k)=CH_0(C)^0,
(2.2) is a group homomorphism into CH^i(X). For finitely many
summands, use A=product J(C_j), pull each W_j back to A×X,
and add. Evaluating at the tuple of the prescribed points gives z.

Conversely, an abelian variety is smooth connected projective, so
a difference of its fibers is algebraically trivial. This proves (3)->(1).

**Interpretation.** Curve-parametrized and abelian-parametrized ordinary
algebraic triviality agree integrally in every characteristic. The
positive multiplier in the later fixed-Albanese theorem concerns
realizing one entire prescribed map on Alb_T; it is not needed to
produce an abelian parameter for one algebraically trivial cycle.

### Rational version

Tensoring the preceding groups with Q gives the corresponding equality
with rational Chow coefficients. In particular, rationalization does
not create a gap between the curve and abelian descriptions.

One must distinguish the image of CH_alg⊗Q from the larger informal
phrase “a class becomes algebraically trivial after multiplication.”
The preimage of CH_alg⊗Q in CH is the tau-trivial subgroup.
Torsion is killed by rationalization; it is not therefore zero
integrally.

### Divisibility

CH^i_alg(X) is divisible. Each of its elements is a finite sum of
images of J(C)(k), and each J(C)(k) is divisible by F6. For a fixed
positive m, divide the finitely many Jacobian inputs separately.
Any quotient, in particular P^i(X), is also divisible.

This proof includes m divisible by char(k): no separability of [m]
is needed for its surjectivity on points over an algebraically
closed field.

## 3. Formal ideal and correspondence properties

Let Gamma be a correspondence X->Y of the codimension required to
map CH^i(X) into CH^j(Y). For a generator Z_*v of N^i(X),

  Gamma_*(Z_*v) = (Gamma composed with Z)_*v
      in N^j(Y).                                             (3.1)

All cycles and compositions here have integral coefficients.
Thus N is stable under every such correspondence.

Multiplication by a class xi of CH^r(X) is the action of the
diagonal correspondence Delta_X*xi. Consequently N is an ideal.
Graphs and their transposes give the asserted proper pushforwards
and pullbacks between the smooth projective varieties in scope.
This also gives the appropriate codimension shift for pushforward.

Every degree-zero zero-cycle on a smooth connected projective T is
algebraically trivial: write it as a sum of point differences and
join the points by projective curves. Hence K_T is contained in
CH_0,alg(T), and correspondence preservation of algebraic
equivalence gives

  N^i(X) ⊂ CH^i_alg(X).                                      (3.2)

This makes P^i and A^i_Alb well-defined with the stated exact
coefficient convention. No saturation of N is inserted.

## 4. Integral Picard and zero-cycle endpoints

### 4.1 Divisors: N^1(X)=0

A class Z in CH^1(T×X)=Pic(T×X) defines a morphism

  T -> Pic(X),   t -> [Z_t-Z_t0].

Its image is in the reduced identity component Pic^0_X,red:
the source is reduced and connected, and the map is based at zero.
This reduced identity component is an abelian variety even when
the full Picard scheme is nonreduced in positive characteristic.

By the Albanese universal property the map factors through a
homomorphism

  h_Z:Alb_T -> Pic^0_X,red.

For a degree-zero zero-cycle v=sum n_j[t_j], therefore,

  Z_*v = h_Z(alb_T(v)) in Pic(X).                             (4.1)

It is zero if v belongs to K_T. Since all generators vanish,
N^1(X)=0 integrally. Thus

  A^1_Alb(X)=Pic(X),   P^1(X)=Pic^0_X,red(k).                  (4.2)

### 4.2 Correspondence compatibility of the zero-cycle Albanese

For Z in CH^n(T×X), n=dim X, the map

  t -> alb_X(Z_t-Z_t0)                                       (4.3)

is induced by a morphism T->Alb_X. To justify the regularity used
here, work first on a dense open where the horizontal cycle
components are finite flat over the parameter; the finite-cycle
Albanese construction gives a morphism there. Weil extension
extends it over the smooth T. Restriction to projective curves
through a prescribed point and the good open verifies its value
at every point: on such a curve horizontal components are finite,
and vertical components have zero fiber class because the normal
line of a point in the parameter restricts trivially to the fiber.
The family description and the extension consequently agree.

Its pointed version factors uniquely through a homomorphism

  h_Z:Alb_T -> Alb_X.

Linearity on zero-cycles gives

  alb_X(Z_*v)=h_Z(alb_T(v))   for deg v=0.                     (4.4)

This is the standard integral Albanese functoriality for
zero-cycle correspondences; the argument indicates precisely
which regularity prerequisite is needed.

### 4.3 Zero-cycles: N^n(X)=K_X

Equation (4.4) implies Z_*K_T⊂K_X for every parameter, so
N^n(X)⊂K_X. The opposite inclusion is immediate from the parameter
T=X and cycle Z=Delta_X, whose action is the identity. Therefore

  N^n(X)=K_X.                                                (4.5)

The Albanese map CH_0(X)^0->Alb_X(k) is surjective.
For example, the finite product of Jacobians constructed in
Section 6 maps onto Alb_X, and its divisor classes push to
zero-cycles on X. Surjectivity on points follows over k.

Choose x_0 in X(k). Degree and [x_0] split CH_0(X) into Z and
its degree-zero subgroup, hence

  A^n_Alb(X) ≅ Z ⊕ Alb_X(k),   P^n(X) ≅ Alb_X(k).             (4.6)

The splitting depends on x_0; the degree-zero identification does not.

## 5. Rectangles, square zero, and tau-trivial factors

For pointed projective curves (C,c_0),(D,d_0) and points c,d,
the rectangle zero-cycle

  v=[c,d]-[c,d_0]-[c_0,d]+[c_0,d_0]                           (5.1)

has degree zero and zero Albanese in
Alb(C×D)=J(C)×J(D). Thus v belongs to K_{C×D}.

Given cycles Z on C×X and W on D×X, pull both to C×D×X,
multiply, and view the result as a correspondence from C×D to X.
Its value on (5.1) is exactly

  (Z_c-Z_c0)(W_d-W_d0).                                      (5.2)

By Section 2 and bilinearity, products of two algebraically
trivial cycles belong to N.

Now let alpha be algebraically trivial and let beta be tau-trivial,
so m beta is algebraically trivial for some m>0.
Choose algebraically trivial alpha' with m alpha'=alpha, using
divisibility. Then

  alpha beta = alpha' (m beta) ∈ N.                          (5.3)

This proves all clauses of prop:bce-squarezero: divisibility of P,
square-zero products of algebraically trivial classes, and the
algebraically-trivial times tau-trivial assertion. No cancellation
of an integer in P is used.

## 6. The map on a fixed Albanese and its positive multiplier

For T,Z as in prop:bce-parameter, the homomorphism

  CH_0(T)^0 -> P^i(X),   v -> [Z_*v]

kills K_T by definition. Surjectivity of alb_T therefore defines
a unique group homomorphism

  phi_Z:Alb_T(k)->P^i(X).                                    (6.1)

### 6.1 A surjective product of Jacobians

Write A=Alb_T. There are finitely many pointed projective curves
f_j:(C_j,c_j0)->(T,t_0) such that their induced homomorphisms give
a surjection

  q:B=product J(C_j) -> A.                                   (6.2)

Here is a construction avoiding a stronger Lefschetz claim.
The image of T generates A. Starting with an abelian subvariety
A' properly contained in A, choose t with a_T(t) outside A',
and a curve through t_0,t. The image of its Jacobian is not
contained in A'. Adding that image strictly increases the
dimension of the connected abelian subvariety generated so far.
After finitely many steps the image is all of A.
This argument also proves the needed surjectivity of the Albanese
map on degree-zero cycles.

### 6.2 An integral correspondence lifting [m]_A

For each j, pull the normalized Poincare divisor on J(C_j)×C_j
back to B×C_j, then push it by id_B×f_j to B×T.
Sum these cycles to obtain

  R_B ∈ CH^{dim T}(B×T).

For b=(b_j),

  alb_T((R_B)_*([b]-[0]))=q(b).                               (6.3)

By Poincare complete reducibility, choose j:A->B and m>0 with

  qj=[m]_A.

Pull R_B back along j×id_T to obtain
R_A∈CH^{dim T}(A×T). Refined pullback and the fiber formula give

  alb_T((R_A)_*([a]-[0]))=m a.                                (6.4)

Now compose correspondences:

  W=Z composed with R_A ∈ CH^i(A×X).                         (6.5)

For every a∈A(k), (6.1) and (6.4) imply the exact integral identity

  W_*([a]-[0]) = m phi_Z(a) in P^i(X).                        (6.6)

This is the first assertion of prop:bce-parameter, in arbitrary
characteristic. The proof provides a positive integer; it makes
no prime-to-characteristic assertion and no unjustified claim m=1.

### 6.3 What rationalization and divisibility actually permit

With rational coefficients, W/m realizes phi_Z after tensoring
the target with Q. Thus the fixed-Albanese map is represented
by a rational cycle without a remaining multiplier.

Integrally, (6.6) does not license cancellation of m in P, since
a divisible group need not be torsion-free or uniquely divisible.

There is nevertheless an exact integral statement about the
*image*: for any a choose a' with m a'=a in A(k). Then

  phi_Z(a)=m phi_Z(a')=u_W(a').                              (6.7)

Thus im(phi_Z) is contained in the image of the actual integral
abelian family W. This does not produce a canonical division
of the family map on the same parameter.

## 7. Tau-equivalence invariance of the fixed-Albanese map

Suppose R=Z-Z' is tau-trivial on T×X.
For v∈CH_0(T)^0, the class p_T^*v is algebraically trivial.
By (5.3),

  R · p_T^*v ∈ N(T×X).

The ideal is stable under proper pushforward by Section 3, so

  R_*v ∈ N^i(X).                                             (7.1)

Thus phi_Z=phi_Z' integrally. This proves the second assertion
of prop:bce-parameter. The argument does not infer a uniform
annihilator from pointwise torsion, and does not divide in P.

## 8. Abelian family additivity and the miniversal-cycle consequence

For an arbitrary integral cycle Z on A×X with A abelian, the
map a -> Z_a-Z_0 need not be additive in CH^i(X).
It is additive in P^i(X), because

  [a+b]-[a]-[b]+[0] ∈ K_A                                   (8.1)

and applying Z_* kills this relation in the quotient.
This proves the asserted definition of u_Z as a group
homomorphism without any coefficient change.

If rho:CH^i_alg(X)->B(k) is a surjective regular homomorphism,
Section 2 gives Jacobian families whose images generate the
domain. Composing with rho gives homomorphisms of abelian
varieties J(C)->B: regularity supplies morphisms, and group
additivity supplies the homomorphism law.

Finitely many such images generate B, by the dimension-growth
argument used above. Their sum gives a surjective homomorphism
q:A->B from a product of Jacobians and an integral cycle V on
A×X inducing q after rho. Choose j:B->A with qj=[m]_B.
Then W=(j×id_X)^*V satisfies

  rho(W_b-W_0)=[m]_B(b).                                     (8.2)

This proves the miniversal-cycle clause of prop:bce-regular.
It does not prove that proposition's bounded-dimension criterion
for existence of a universal algebraic representative. The latter
needs its own argument controlling possible isogenies and universality.

Likewise every regular homomorphism to an abelian variety kills N:
for each parameter T, regularity makes t->rho(Z_t-Z_t0) a pointed
morphism T->B, hence it factors through Alb_T and annihilates K_T.
Therefore P is a necessary intermediate quotient for such maps.
No representability of P itself follows from this observation.

## 9. Determinate open-curve statement and nonproper boundary

Let C be a smooth connected nonproper curve, let Cbar be its smooth
projective completion, and let Z∈CH^i(C×X).
Choose closures of cycle representatives to obtain
Zbar∈CH^i(Cbar×X). For a degree-zero zero-cycle v supported on C,

  Z_*v=Zbar_*v.                                              (9.1)

The ordinary abelian Albanese of C is J(Cbar). Therefore if its
ordinary Albanese sum is zero, v is zero in CH_0(Cbar)^0 by
the curve Abel theorem, and (9.1) vanishes in CH^i(X).
A zero semiabelian Albanese sum also has zero ordinary sum.
Consequently **open-curve parameter kernels contribute zero**
for either convention when the target is projective.

This does not prove the full equality of parameter ideals for
arbitrary affine, quasiprojective or separated smooth T.
That is precisely the separate thm-albanese-parameters assignment.

Nor may one replace Suslin homology by ordinary CH_0 for a
nonproper parameter without explanation. For example, on G_m,
the divisor of t-a is the single point [a], because its pole
at infinity is outside G_m. Thus [a]=0 in ordinary CH_0(G_m)
although its naive degree is 1. The usual degree map, and hence
the notation CH_0(G_m)^0 with that intended meaning, is not
available. The packet appropriately specifies Suslin H_0 in
its nonproper statements.

## 10. Falsifiable controls and precise failure modes

1. **Positive curve control.** Take X=C and Z=Delta_C. Construction
   (2.1) is the normalized Poincare divisor. Its fiber at
   j_C(c) is [c]-[c_0] integrally. The fixed-Albanese construction
   has m=1 in this case.

2. **The Albanese-kernel condition is essential.** For an elliptic
   curve E, N^1(E)=0. The diagonal sends [a]-[0] to the nonzero
   line bundle O_E(a-0) when a is nonzero. Allowing all degree-zero
   parameter cycles instead of K_E would therefore contradict
   the divisor endpoint.

3. **Curves cannot replace parameters in the definition of N.**
   For every smooth projective curve C, K_C=0. All images of
   curve Albanese kernels vanish. The ordinary algebraic-equivalence
   result of Section 2 is consequently not an equality asserting
   that N is generated by curve kernels. Any nonzero higher
   Albanese kernel distinguishes these formulations.

4. **A multiplier cannot be cancelled by divisibility alone.**
   Q/Z is divisible and has nonzero elements killed by m.
   Moreover, if E/C has End(E)=Z, the surjection [m]:E->E,
   m>1, admits no homomorphism j with [m]j=id.
   This is a control on the splitting step, not a claimed example
   proving that every possible cycle realization of a particular
   phi_Z necessarily needs m>1.

5. **Properness/degree warning.** The G_m calculation in Section 9
   falsifies use of the naive proper Chow degree argument for
   nonproper parameter schemes. It does not falsify the packet's
   Suslin-homology formulation.

6. **No automatic CH-level additivity.** Relation (8.1) belongs to
   the Albanese kernel, not necessarily to rational equivalence.
   The proof therefore uses it only in P. For a surface with
   nonzero holomorphic two-forms, asserting additivity of
   a->[a]-[0] on its abelian parameter would imply a bounded
   degree-one zero-cycle description in cases where Mumford's
   theorem forbids it. That is a separately cited known
   obstruction, not used as an input to the positive proofs above.

These are mathematical controls. No finite computation has been
substituted for the general geometric arguments.

## 11. Exact claims proved and inputs still to locate

| Packet statement or derived clause | Outcome of this derivation |
|---|---|
| prop:bce-ideal, ideal and functoriality | Proved integrally by correspondence composition |
| prop:bce-ideal, algebraic containment | Proved by curve generation of degree-zero cycles |
| prop:bce-ideal, divisor endpoint | Proved integrally using Picard and Albanese universal properties |
| prop:bce-ideal, zero-cycle endpoint and split full quotient | Proved integrally; the full splitting uses a chosen point |
| prop:bce-squarezero, all three clauses | Proved by Jacobian divisibility and rectangles |
| prop:bce-parameter, multiplier | Proved over every algebraically closed field; m may contain characteristic factors |
| prop:bce-parameter, tau-invariance | Proved integrally without integer cancellation |
| Ordinary curve/Jacobian/abelian algebraic triviality | Precise integral equivalence proved; rational version distinguished |
| prop:bce-regular, miniversal cycle | Proved; bounded-dimension criterion not claimed |
| thm-albanese-parameters | Only its open-curve special case addressed; full theorem assigned separately |
| Nonproper divisibility, sheaf, surface and defect statements | Not claimed here |

After saving, the exact inherited proof passages for these rows may
be compared. Primary-source verification is still needed for F1–F6,
especially normalized Poincare families, integral correspondence
compatibility of Albanese, and Poincare complete reducibility in the
stated arbitrary-characteristic scope. No exact contemporary theorem
number is invented in advance of opening those sources.

