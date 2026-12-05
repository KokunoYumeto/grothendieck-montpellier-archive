# Ordinary crystals: independent statement-only reconstruction

Checkpoint date: 5 December 2026.

Worker: /root/cohomology_reproof, a separate worker inheriting the
parent's GPT-6 Astra model. There is no independent-model claim and no
claim that a numerical effort setting was exposed.

## 0. Exposure statement, exact inputs, and status vocabulary

This reconstruction was made without reading original source proofs,
current book chapters, parent derivations, older referee proofs, source
TeX bodies, or outside references. No internet search was performed.

Its statement inputs were:

- BLIND_STATEMENTS_CHAPTER_02_ORDINARY.md, SHA-256
  9fabdf7bc074913a3e517a00b751794b84aa1db85ae35b72f70a71e3ebd9edde.
  The entire OC-1–OC-16 statement-only subpacket was read.
- The subsequently released BLIND_STATEMENTS_CHAPTER_02.md, SHA-256
  3ba0b2cacddf6cc6a2a70882a32ce364938186e4ca2e2cfa7d6ddb0187394520.
  Its statement-only text was read in a tool output that was truncated;
  DD-3 and OC-17 were then read explicitly and completely.
- The permitted TR-5/TR-6/CI-1–CI-6 excerpt and CQ packet already
  identified, with exact hashes, in
  COHOMOLOGY_STATEMENT_ONLY_REPROOF.md.

The earlier CI reconstruction was frozen before the ordinary packet was
read, with SHA-256
ffc65e1c8abd278b58158b6efd344d0893881ac5242dd1939276a527e38f97b3.
It was this worker's own earlier derivation, not another proof source.

“Reconstructed” below means that an argument is supplied from these
statements and explicitly named standard algebraic facts. It is not a
claim that every standard theorem used has itself been reproved.
“Conditional” identifies an exact missing theorem or implication.
In particular, no full proof of OC-2's automatic-flatness assertion is
claimed at this checkpoint.

## 1. Algebra used, and the two principal unresolved inputs

The arguments use these standard algebraic facts at their ordinary
scopes:

1. Noetherian adic completion is flat, and completion is exact on finite
   modules. Local completion is faithfully flat. Finite modules over a
   complete Noetherian ring are complete.
2. Flatness, finite presentation, and finite local freeness descend
   along faithfully flat ring maps. Quasi-coherent modules have
   effective faithfully flat descent.
3. Nilpotent Nakayama: if I^c=0 and N/IN is finitely generated, then N
   is finitely generated, without a prior finite-generation assumption.
4. A pure exact sequence with finitely presented cokernel splits.
5. The usual nilpotent flatness criterion and the infinitesimal lifting
   criterion for smooth or étale morphisms.

Two additional completion facts are useful in the arbitrary-flat
construction. They require their standard Noetherian scope:

- Completion of a flat module over a Noetherian ring is flat, and
  reduction of that completion modulo a fixed ideal power recovers the
  original finite quotient.
- Derived completed tensor products have the usual associativity and
  completion-idempotence properties. A bounded finite module over a
  complete Noetherian ring is derived complete. For flat coefficients,
  derived reduction is ordinary reduction.

One route to the flat-completion statements is to resolve each finite
test module by finite free modules, use Artin–Rees to make the positive
Tor systems pro-zero, and pass to the derived inverse limit. This
explains the required Noetherian and finite-test hypotheses; it is not
an assertion of exactness of arbitrary inverse limits.

Two larger scope boundaries remain:

**F-flat.** An arbitrary ordinary crystal whose value on X is flat is
flat-valued on every nilpotent test, under the geometric hypotheses of
OC-1. The construction below produces flat-valued crystals from flat
stratified modules and explains the comparison among such objects,
but does not complete the converse automatic-flatness implication for
an arbitrary pre-existing crystal.

**Pure-descent.** Every pure ring map is an effective descent morphism
for arbitrary modules. A direct proof is supplied below for split ring
maps, which covers finite-presentation pure maps. The full arbitrary
pure-map theorem is retained as a named algebraic input for OC-9's
non-finitely-presented scope.

A third named standard algebraic input, used for OC-10, is bounded
relative Frobenius factorization of a finite universal homeomorphism
of finite presentation. Its precise statement appears in Section 10.
Its full non-Noetherian proof is not reconstructed here.

DD-3 is not silently used to fill F-flat. It concerns a derived
de Rham-stack category on underived finite-type separated tests with
derived pullback, subject to finite-Tor-amplitude geometric hypotheses.
It does not, as stated in the packet, supply the needed assertion
about all classical tests and ordinary pullback, or its discreteness
and flatness consequences.

## 2. OC-5: completed augmented Čech exactness

Use the notation of OC-5. Every D^q is Noetherian: B is Noetherian
and A is finitely presented over R. It is flat over B because A is
flat over R. Hence its J_q-adic completion P^q is flat over B.

Reduction commutes with completion on the finite module D^q/ID^q:

\[
P^q/IP^q
\simeq
\widehat{(C\otimes_R A^{\otimes_R(q+1)})}_{\bar J_q}.
\tag{2.1}
\]

After this reduction there is an actual C-algebra map A→C, namely a.
Evaluating the last A factor by a gives maps from degree q to q−1,
including degree zero to C. These maps preserve the graph ideals
and commute with all adic truncations. With the alternating signs
they give the last-vertex contraction of the augmented completed
Čech complex over C.

For any module L annihilated by I, tensoring this C-linear contraction
with L proves exactness of

\[
0\longrightarrow L\longrightarrow P^0\otimes_B L
\longrightarrow P^1\otimes_B L\longrightarrow\cdots.
\]

For arbitrary N, filter it by the finite sequence I^rN. Since every
P^q is B-flat, the complexes preserve the short exact sequences of
this filtration. Each subquotient is annihilated by I, so induction
proves exactness for N. This proves OC-5, including its equalizer,
for every B-module N.

The contraction is used only after reduction to C. No map A→B
lifting a is assumed. Completion flatness and finite nilpotence
replace that nonexistent lift.

A useful further observation is that P^0 is faithfully flat over B.
It is flat, and P^0→C is surjective; because I is nilpotent,
Spec C→Spec B is surjective.

## 3. Formal graph descent and OC-1

Work locally with R Noetherian and A flat and finitely presented.
For a Noetherian test B→C=B/I and a:A→C, use the completed graph
rings P^q of Section 2.

Each P^q is flat over P^0 through every vertex. To see this,
replace the corresponding D^0 factor by its completion and then
complete P^0⊗_R A^{⊗q} along the graph ideal. This does not change
P^q, because the first graph ideal maps into the final graph ideal.
The uncompleted tensor is Noetherian and flat over P^0; its
completion is flat as well.

### 3.1. A finite-module formal descent lemma

Suppose N^0 is finite over P^0 and is supplied with an isomorphism
between its two pullbacks to P^1, satisfying the cocycle on P^2.
Let N^q be its corresponding cosimplicial modules.

If I=0, evaluation A→B gives a section P^0→B. Pull the descent
isomorphism back along evaluation of one vertex. This identifies

\[
N^0\simeq P^0\otimes_B V,\qquad
V=B\otimes_{P^0}N^0.
\tag{3.1}
\]

The same construction identifies all N^q with P^q⊗_B V and the
cosimplicial maps with their standard ones. The augmented
cosimplicial complex contracts by the section.

For nilpotent I, filter N^0 and every N^q by I^r. Flatness of P^q
over P^0 makes these filtrations exact under pullback. Each
associated quotient has descent data over P^q/IP^q and is covered
by the preceding section argument. Write V_r for its descended
C-module.

The positive cosimplicial cohomology of each quotient vanishes.
The long exact sequences therefore give, with
E_r=H^0(I^rN^\bullet),

\[
0\longrightarrow E_{r+1}\longrightarrow E_r
\longrightarrow V_r\longrightarrow0.
\tag{3.2}
\]

These are finite modules. The canonical multiplication maps

\[
P^0\otimes_B E_r\longrightarrow I^rN^0
\]

are isomorphisms on the associated quotients by (3.1); induction
through the finite filtration proves they are isomorphisms.
In particular,

\[
N^0\simeq P^0\otimes_B E_0.
\tag{3.3}
\]

The construction and the section argument also identify all descent
maps. Full faithfulness is the equalizer from OC-5. This proves
effective formal graph descent for finite modules.

### 3.2. Constructing the coherent crystal

Let M be a finite A-module with ordinary stratification.
The finite-order transports extend to the completed graph terms

\[
N^q=P^q\otimes_A M.
\]

The extension exists because these modules are finite over the
complete Noetherian P^q, and the diagonal ideal maps into the
graph ideal. The finite-order cocycle gives the completed cocycle.
Apply Section 3.1 to define E_B. It is finite over B and satisfies

\[
P^0\otimes_B E_B\simeq P^0\otimes_A M.
\tag{3.4}
\]

A morphism of tests gives the corresponding map of completed
graphs. Both the proposed ordinary pullback of E_B and the module
constructed on the new test have the same completed descent data.
Full faithfulness of Section 3.1 identifies them. Thus these
values form a crystal on the Noetherian tests.

Conversely, if a crystal has finite value M on X, then E_B/IE_B is
the pullback of M to C, hence finite. Nilpotent Nakayama makes E_B
finite, since B is Noetherian. Its finite graph restrictions are
identified by the crystal with the restrictions of M. Finite-module
completion yields (3.4), compatibly with descent. The equalizer
recovers E_B, so the two constructions are inverse.

### 3.3. Arbitrary tests, both sites, and nonseparated X

The extension beyond Noetherian tests is a finite-presentation
argument about the geometry, not an assertion that arbitrary tests
are Noetherian.

For a big affine test B→B/I and A→B/I, choose lifts to B of
finitely many algebra generators of A. A finite-type R-subalgebra
B_0 containing those lifts is Noetherian. Enlarge it as needed and
take I_0=B_0∩I. This is finitely generated and nilpotent; the
finitely many defining relations of A lie in I_0, so A→B_0/I_0
is defined. The test receives a morphism to this Noetherian model.
Any two such choices admit a common refinement. Define values by
ordinary tensor pullback from the models.

For a small affine test with U=Spec A, choose a presentation
A=P/J with P polynomial over R. Lift its generators to B.
If I^c=0, the resulting map kills J^c, so the test maps to
Spec(P/J^c), which is a Noetherian small test with reduction U.

Every pre-existing crystal is already the pullback of its value on
any such model. Thus the comparison is fully faithful and
essentially surjective on all tests. Values are locally finitely
presented, since they are pulled back from finite modules over
Noetherian rings. They are coherent on Noetherian tests.

The constructions agree under localization. Open descent glues
them; separatedness is not used. This reconstructs OC-1 at its
stated scope.

## 4. OC-2 and OC-3: what is reconstructed, and the exact flatness gap

### 4.1. From flat stratified modules to flat-valued crystals

For arbitrary flat M, replace the finite module in Section 3 by

\[
N^q=
\varprojlim_n
\bigl((D^q/J_q^n)\otimes_A M\bigr).
\tag{4.1}
\]

This is the completion of a flat D^q-module. The Noetherian flat
completion facts of Section 1 make it flat over P^q and over B.
Its completed descent maps are induced from the finite
stratification maps. No equality with the generally incomplete
module P^q⊗_A M is asserted.

If I=0, the graph section gives the compatible completed
identifications with V=C⊗_A M and a contraction in all positive
cosimplicial degrees, with H^0=V.

For nilpotent I, use the finite filtration by I^rN^q.
Flatness makes its associated quotients

\[
(I^r/I^{r+1})\otimes_C(N^q/IN^q).
\]

The tensor with the finite C-module I^r/I^{r+1} commutes with the
relevant flat completions, by the Noetherian completion facts.
The reduced section contracts these quotient complexes.
Writing E_r for their successive H^0 filtrations gives

\[
E_r/E_{r+1}\simeq
(I^r/I^{r+1})\otimes_C V.
\tag{4.2}
\]

The natural multiplication map onto each quotient shows,
by descending induction using nilpotence, that E_r=I^rE_0.
Thus E_0/IE_0=V is flat over C and the graded multiplication
maps in (4.2) are isomorphisms. The nilpotent flatness criterion
makes E_0 flat over B.

Completed pullback of E_0 recovers N^0: this is true modulo I by
the section, and then on every associated quotient by flatness;
the finite filtration proves the assertion. Completed
base-change compatibility, using the flat completion facts,
gives the crystal maps. Noetherian models extend the construction
to all tests.

This is the flat-valued construction and its recovery from
completed graph data.

### 4.2. The unresolved implication is not being hidden

For a pre-existing arbitrary crystal F, flatness of F_X gives
flatness of F_B/IF_B. It does not by itself give flatness of F_B.
Nilpotent Nakayama supplies no finite-generation bound here, and
the usual flatness criterion still requires a Tor or graded
compatibility assertion.

The argument in Section 3.2 for coherent values used finite-module
completion. That step cannot simply be repeated for arbitrary
F_B. In particular, completion of an arbitrary induced module
must not be identified with the uncompleted tensor product.

The implication F-flat from Section 1 is therefore unresolved
in this reconstruction. OC-2 in its full “flat on X” formulation
is conditional on this implication and the corresponding
recovery of an arbitrary such crystal from its completed graph
data. The finite locally free restriction is already covered by
the coherent argument: (3.4), faithful flatness of P^0/B, and
flatness of M imply flatness of E_B.

### 4.3. OC-3 with coherent target and unrestricted source

Let F_X be coherent, so Section 3 makes F_B finite on every
Noetherian test. A horizontal map h_X:E_X→F_X need not have
coherent source.

For e∈E_B, pull it to every finite graph neighbourhood, use the
crystal identifications, apply h_X, and return to the corresponding
restriction of F_B. The compatible images define an element of

\[
\varprojlim_n(D^0/J_0^n)\otimes_B F_B
=P^0\otimes_B F_B,
\]

where equality uses finite F_B. Horizontality makes this element
an equalizer element for the two cofaces. OC-5 identifies that
equalizer with F_B. This defines a B-linear h_B.

The construction is natural in tests and returns h_X on X.
If h_X=0, all finite graph images vanish, so h_B=0. Thus
evaluation is faithful and the horizontal Hom map is bijective,
with unrestricted source, for coherent target. Models extend
this to all tests on both sites.

For a target already known to be flat-valued, the same argument
uses completed graph terms, the reduced section, and the
nilpotent filtration from Section 4.1 to identify its completed
equalizer with F_B. The packet's formulation requiring only
flatness of F_X remains conditional on F-flat.

## 5. OC-4: local freeness over every field

Let M be coherent and stratified on a locally finite-type k-scheme.
After extending the field, choose a rational point x with residue
field K. On every infinitesimal neighbourhood of x, the pair
(identity, constant x) factors through a finite diagonal
neighbourhood. Pulling back the stratification gives

\[
M_x/\mathfrak m_x^{n+1}M_x
\simeq
(\mathcal O_{X,x}/\mathfrak m_x^{n+1})
\otimes_K M(x).
\tag{5.1}
\]

The isomorphisms are compatible in n. Completion yields

\[
\widehat M_x\simeq\widehat{\mathcal O}_{X,x}^{\,r},
\qquad r=\dim_KM(x)<\infty.
\]

The local ring is Noetherian; faithful flatness of its completion
makes M_x finite free.

For any original point one may extend k to an algebraic closure
of its residue field and use the resulting rational point above
it. Flatness descends along this faithfully flat local field
extension. Hence M is locally free everywhere. Neither smoothness,
reducedness, perfection, nor Frobenius purity entered the argument.

By OC-1, coherent crystals correspond to these modules. Their
Noetherian test values satisfy (3.4), whose right side is now flat
over P^0. Faithfully flat descent makes E_B finite flat, hence
finite locally free. The same holds on arbitrary tests by models.
This proves all assertions of OC-4 without invoking the unresolved
arbitrary-rank part of OC-2.

## 6. OC-6: the completed graph Tor calculation

Write I_1=p_1(I)C and put D=C/I_1. In coordinates,

\[
C\simeq Q[[u_1,\ldots,u_d]],
\qquad
D\simeq A[[u_1,\ldots,u_d]]
\]

through the first vertex. Thus D is faithfully flat over A.
Both maps Q→C are flat by Noetherian completion flatness.

Through the second vertex D is flat over Q. Indeed D is the
completion along the graph ideal of A⊗_R Q. This ring is
Noetherian and flat over Q because A is flat and finitely
presented over R; its graph completion is flat over Q.

Use the given isomorphism p_1^*N≅p_2^*N and tensor it derivedly
with D over C. Through p_2 the result is concentrated in degree
zero, because D is Q-flat. Through p_1 it is

\[
D\otimes_A^{\mathbf L}
       (A\otimes_Q^{\mathbf L}N).
\]

Since D is faithfully flat over A, every negative cohomology
group of A⊗_Q^L N vanishes. Its degree-zero cohomology is N/IN.
This proves OC-6. No cocycle was used.

## 7. OC-7: exact objects and the derived-completion boundary

Every intrinsic completed diagonal ring Q_q is flat over A
through each vertex: the tensor ring is A-flat because A/R is
flat, and its Noetherian completion is flat.

For finite M, define K_q=Q_q⊗_A M. It is finite and derived
complete. Associativity gives, for an appropriate simplicial
ring map,

\[
Q_j\otimes_{Q_i}^{\mathbf L}
     (Q_i\otimes_A^{\mathbf L}M)
\simeq Q_j\otimes_A^{\mathbf L}M
=Q_j\otimes_A M.
\]

The ordinary stratification supplies the changes of vertex.
Compatibility and cocycles pass to the complete finite modules.
Their ordinary reductions give exactly P_n^q⊗_A M.

For flat M, the specified object is

\[
K_q=L\Lambda_{J_q}(Q_q\otimes_A M)
=R\varprojlim_n(P_n^q\otimes_A M).
\tag{7.1}
\]

The finite-level terms have no derived Tor contribution because
M is flat. On affine rings the transition maps are surjective,
so (7.1) is concentrated in degree zero and is the indicated
inverse limit. The Noetherian flat-completion lemma makes it
flat, with its expected ordinary reductions.

Define pullback between these categories by completed derived
tensor product. Its associativity and completion-idempotence
give the compatible cartesian identifications of the K_q.
This reconstructs the explicit derived complete data and
preserves morphisms.

For finite nonflat M, ordinary reduction must not be changed
to a claim that every derived finite-order reduction is
discrete. The packet only asks for ordinary recovery, which
is what has been shown.

This argument constructs the data on the intrinsic completed
nerve. It does not establish a new equivalence between that
derived category and all classical ordinary crystals. DD-3's
precise scope is recorded in Section 1.

## 8. OC-8: crystals and relative Frobenius division

Let R have characteristic p and A=P/J be finitely presented over R,
with P=R[t_1,…,t_d] and J finitely generated. Put

\[
B_n=P\otimes_{P^{(n)}}A^{(n)}
=P/J^{[p^n]}.
\tag{8.1}
\]

The second equality means the ideal generated by p^n-th powers
of elements of J. Polynomial relative Frobenius is finite free
of rank p^{nd}; hence B_n is finite free over A^{(n)}.

The map B_n→A is a nilpotent thickening. If J has c generators,
then

\[
J^{\,c(p^n-1)+1}\subset J^{[p^n]}.
\]

The Čech powers of Spec B_n over Spec A^{(n)} are also
nilpotent thickenings of Spec A. Their diagonal ideals are
generated by the nilpotent J-parts and the finitely many
coordinate differences, whose p^n-th powers vanish.

A crystal E supplies a module E_{B_n} and descent isomorphisms
on those Čech powers. Faithfully flat descent gives a unique
M_n on A^{(n)}. For n=0 this is E_X.

The closed transition Spec B_n→Spec B_{n+1} satisfies

\[
g_{n+1}|_{\operatorname{Spec}B_n}=F_n g_n.
\]

The crystal maps therefore descend to
F_n^*M_{n+1}≅M_n, with their composition compatibilities.

Conversely, given an F-divided sequence and a test U↪T with
ideal H, choose n with H^{p^n}=0 locally. Relative Frobenius
of T factors through U^{(n)}, giving a canonical map

\[
g_n:T\longrightarrow U^{(n)}\longrightarrow X^{(n)}.
\]

Define E_T=g_n^*M_n. Increasing n gives the same module by
F-division. The construction is functorial and glues.

To recover an arbitrary crystal, locally lift the polynomial
generators of P to T. For n sufficiently large this gives a
map T→Spec B_n. The crystal property identifies its value
with the preceding construction. Independence of presentations
follows by using a common polynomial presentation and this
intrinsic recovery. This proves the equivalence on both sites,
all classical nilpotent tests, and arbitrary coefficients,
without Noetherianity or flatness of X/R.

### 8.1. The purity refinement uses a split descent argument

Relative Frobenius for a finitely presented algebra is finite
and finitely presented as a module map. Explicitly, after
adjoining the finite coordinate generators, the relations
t_i^p−t_i^{(1)} give a finite free spanning module, and the
finitely many presentation relations give finitely many
module relations.

A pure such map A^{(n+1)}→A^{(n)} splits as a module map.
Purity is stable under every base change, so the first pure
relative Frobenius gives pure successors and pure iterates.

Here is effective module descent for a split map A→B.
Choose an A-linear s:B→A with s(1)=1. Express descent data
as a B-linear coaction

\[
\rho:M\longrightarrow B\otimes_A M
\]

with multiplication counit and coassociativity. Put
N={m:ρ(m)=1⊗m} and t=(s⊗1)ρ. Coassociativity gives t(M)⊂N
and t|_N=1. It also gives

\[
(1\otimes t)\rho=\rho.
\]

Consequently
\((1\otimes t)\rho:M\to B\otimes_A N\) is inverse to
multiplication B⊗_A N→M. This proves effective descent and
its morphism statement.

A stratification restricts to the finite nilpotent Čech
relations of each iterated relative Frobenius. The split
descent argument gives M_n and the F-division maps.
Conversely, on every finite diagonal neighbourhood, a
sufficiently high Frobenius identifies its two vertex maps.
The F-divided pullback then defines the transport. The
constructions are inverse. This proves OC-8's purity clause.

## 9. OC-9: pure universal homeomorphisms

For a finite universal homeomorphism h:V→W, its diagonal is a
nilpotent closed immersion locally on affines. Indeed the
diagonal ideal is finitely generated by differences of finitely
many algebra generators, and each generator is nilpotent by
universal injectivity.

A stratification on V restricts to a descent datum on
V×_W V. If h is pure, general pure effective module descent
produces a module on W.

Its stratification can be descended too. Pull back a finite
diagonal neighbourhood of W along h×h. It is a finite
diagonal neighbourhood of V of some larger order: if the
relative diagonal ideal has nilpotence exponent c, its
c(n+1)-st power vanishes over an order-n neighbourhood of W.
The transport on V therefore exists there. The cover is
pure, because purity is preserved by base change and
composition. Effective pure descent descends its transport;
the identity and cocycle descend on the corresponding
double and triple covers. Morphisms descend in the same way.

This proves OC-9 conditional on the general Pure-descent
theorem. The proof is complete from the explicit split
argument when h is locally split as a module map, including
the finite-presentation pure case and the finite faithfully
flat case. The packet only assumes locally finite type over
an arbitrary base, so finite presentation must not be
silently added to the full statement.

## 10. OC-10: the exact Frobenius factorization input

Use the following standard algebraic input:

**UH-Frob.** Locally on a characteristic-p base, for a finite
universal homeomorphism h:V→W of finite presentation, there
exist N and g:W→V^{(N)} such that

\[
h^{(N)}g=F_W^{N},\qquad gh=F_V^{N}.
\tag{10.1}
\]

This is the bounded-power form of purely inseparable
factorization. In affine algebra it says that sufficiently
high p-powers of the finite algebra generators descend, with
a further power killing the finitely generated nilpotent
kernel. Its full non-Noetherian proof, normally obtained
by finite-presentation approximation and the integral
purely-inseparable factorization lemma, is retained as an
input here rather than asserted proved by this sentence.

Shifting an F-divided sequence by N is an equivalence between
the categories on V and V^{(N)}; the missing initial terms
are restored by iterated Frobenius pullback.

Given (10.1), define an inverse to h^* by first shifting a
sequence on V and then applying g^*. The two composites
are the iterated Frobenius pullbacks of shifted sequences,
hence canonically the identities. Local inverses glue by
their canonical full-faithfulness identifications.

This proves OC-10 from UH-Frob, for arbitrary coefficients.

## 11. OC-11: the cuspidal argument and every displayed example

Apply UH-Frob to f:Y→X. It produces g:X→Y^{(N)} with

\[
gf=F_Y^N.
\]

If F_Y is pure, its iterates are pure. A composite of ring
maps being pure implies that its first map is pure: the
injective map on any module factors through the first
tensor extension. Thus g is pure. It is a finite universal
homeomorphism.

OC-9 identifies stratifications on X with those on Y^{(N)};
OC-10 identifies the F-divided categories; and OC-8 identifies
stratifications and F-division on Y^{(N)}, whose Frobenius
is pure by base change. Naturality of these functors gives
the claimed comparison on X. This argument depends exactly
on the Pure-descent and UH-Frob inputs already named.

Smooth Y/S suffices because its relative Frobenius is finite
locally free locally in étale coordinates, hence pure.

For the cusp A=k[t^2,t^3], normalization k[t] is finite and
is a universal homeomorphism. Its source is smooth, so the
criterion applies over every characteristic-p field.
The relative Frobenius of the cusp is not pure: in the
quotient by (t^2), the nonzero class of t^3 maps to zero
under Frobenius, since

\[
t^{3p}\in(t^{2p}),\qquad t^p\in k[t^2,t^3].
\]

The same calculation uses the relative twist, since the
cusp equations are defined over F_p.

For A=k[t^2,t^3,ε]/(ε^2), the semigroup of exponents is
{0,2,3,…}. Its least exponents in residue classes modulo p
are

\[
0,\quad p+1,\quad 2,\ldots,p-1.
\]

Every semigroup exponent is uniquely one of these plus
a nonnegative multiple of p. They give a free basis over
k[t^p]; adding their ε multiples gives the claimed rank 2p
basis. For p=2 the middle interval is empty. The map is
finite, pure, and a universal homeomorphism.

For A=k[t,ε]/(ε^2,tε), as a k[t^p]-module,

\[
A=k[t]\oplus kε.
\]

Projection of k[t] to its residue-zero basis term, and
annihilation of ε, gives a k[t^p]-linear retraction.
Hence the map is pure. It is not flat because t^p
annihilates nonzero ε. At the origin, the nilpotent quotient
is k[t], so dimension is one; every element of (t,ε)
annihilates ε, so depth is zero.

Both nonreduced examples also have the smooth normalization
or reduction Spec k[t] as a finite universal-homeomorphism
source. None of these verifications uses perfection of k.

## 12. OC-12: the split relative Frobenius of the node

Let A=R[x,y]/(xy). It is free over R with basis

\[
1,\quad x^m\ (m\geq1),\quad y^m\ (m\geq1).
\]

Thus X/R is flat and finitely presented. Identify
A^{(1)} with R[X,Y]/(XY). Relative Frobenius sends
X to x^p and Y to y^p and acts identically on the displayed
base R.

Define a retraction by keeping only monomials whose exponent
is divisible by p:

\[
x^{pm}\longmapsto X^m,\quad
y^{pm}\longmapsto Y^m,
\]

and annihilating the other positive monomials. Constants
are unchanged. Multiplication by X or Y shows this is
A^{(1)}-linear; cross monomials are zero on both sides.
It retracts Frobenius, proving purity. OC-8 gives the
arbitrary-coefficient comparison on both sites.

## 13. OC-13: one division versus all divisions

The bundle O(p) on P^1 is the Frobenius pullback of O(1).
The canonical connection on a Frobenius pullback is

\[
\nabla_D(a\otimes s)=D(a)\otimes s.
\]

It is integrable, and its p-curvature is zero because
D^p=D^{[p]} on functions.

If O(p) had an ordinary stratification, OC-8 for the smooth
projective line would give an F-divided sequence. Finite
local freeness and rank one descend successively along
its finite faithfully flat Frobenius maps. Hence every
term is a line bundle. Degree would give

\[
p=\deg M_0=p^n\deg M_n
\]

for every n, impossible for n=2. This proves OC-13.

## 14. OC-14 and OC-15: explicit morphisms on all tests

Set

\[
s_n=1+p+\cdots+p^{n-1},\qquad
v_n=[t^{-s_n}]\in V\quad(n\geq1),\qquad v_0=0.
\]

Then

\[
t^{p^n}v_{n+1}=v_n\quad(n\geq0).
\tag{14.1}
\]

On any test U↪T choose locally a lift b of the coordinate
x on U. Let H be its nilpotent ideal, and choose n with
H^{p^n}=0. Since U maps to x^p−tx=0,

\[
b^p-tb\in H.
\]

For OC-15 define

\[
\delta_T(1)=b^{p^n}\otimes v_n
\in\mathcal O_T\otimes_R V.
\tag{14.2}
\]

Changing b by h∈H changes its p^n-th power by h^{p^n}=0.
Increasing n does not change (14.2), because

\[
b^{p^{n+1}}
=t^{p^n}b^{p^n}+(b^p-tb)^{p^n}
=t^{p^n}b^{p^n},
\]

and (14.1) applies. Thus the expressions glue and commute
with all test morphisms. They give an ordinary crystal
morphism on both small and big sites, with no bound on
the nilpotence order of the test.

On X, repeated use of x^p=tx gives
x^{p^n}=t^{s_n}x, so (14.2) is zero.
On B=R[x]/(f^2), n=1 is allowed and gives
x^p⊗[t^{-1}]. It is nonzero: B is free over R with basis
1,x,…,x^{2p-1}, and [t^{-1}] is nonzero.

The module A⊗_R V is not finite: A is finite free over R
and its R-module decomposition is a finite direct sum
of copies of non-finitely-generated V. It is not flat:
if it were A-flat it would be R-flat, whereas V has
nonzero t-torsion. R=F_p[t] is regular. This proves
all assertions of OC-15.

For OC-14 use u_n=(0,v_n) in the square-zero ideal of
R=R_0⋉V and put

\[
\delta_T=u_n b^{p^n}.
\tag{14.3}
\]

The same argument proves independence, gluing and
functoriality. The coefficient ideal squares to zero,
so δ^2=0 on every test. On B at n=1,

\[
u_1x^p=u_1(tx+f)=u_1f,
\]

since tu_1=0. This is nonzero by the same monic-basis
argument. On X it is zero. Thus 1+δ is a nonidentity
automorphism with inverse 1−δ, restricting to identity
on X.

The square-zero ideal V is not finitely generated over R:
finitely many denominators have a bounded order and
cannot generate the next negative power of t. Thus R
is non-Noetherian. In both examples f is monic of degree
p, so A is finite free of rank p. Every fiber is a
hypersurface in a polynomial line cut by a nonzero
monic polynomial, hence is a complete intersection.

These are explicit all-test constructions, not merely
inverse-system elements whose extension to all tests
has been assumed.

## 15. OC-16: smooth lifted Frobenius

For smooth X/S, the ordinary crystal/stratification
equivalence extends to arbitrary quasi-coherent modules:
on a nilpotent test choose local lifts to X by formal
smoothness and glue their pullbacks with stratification
transport. Finiteness of coefficients is not used in
that construction.

A lift Φ of relative Frobenius is locally finite
locally free. Modulo the nilpotent base ideal it is
finite locally free in smooth coordinates. Finiteness
lifts over a nilpotent ideal, and the flatness criterion
applied to the S-flat source and target lifts flatness.
Thus Φ and its iterates are faithfully flat universal
homeomorphisms locally on the relevant components.

Let J be the diagonal ideal. In smooth local coordinates,
the lifted Frobenius satisfies

\[
\Phi^*J\subset J^p+\mathfrak a J.
\tag{15.1}
\]

Modulo a this is the p-th power formula. The correction
lies in aJ because the diagonal quotient is S-flat;
equivalently one can factor the coordinate differences
in the correction terms.

If a^c=0, repeated application of (15.1) eventually
sends J into any prescribed J^m. A nonzero term can
use the aJ alternative fewer than c times; all other
iterations raise its diagonal order by p. Therefore
iterated lifted Frobenius identifies the two vertex
maps on every fixed finite diagonal neighbourhood.

Conversely, the Čech relation of every finite iterate
of Φ is a finite nilpotent diagonal neighbourhood,
because the iterate is a finite universal homeomorphism.
Hence the two types of infinitesimal relations are
cofinal for defining transport.

A stratification restricts to descent data along each
iterate of Φ; faithfully flat descent produces M_i
and Φ_i^*M_{i+1}≅M_i. Conversely a Φ-divided sequence
defines transport on each finite diagonal once the
iterate in (15.1) has killed its difference ideal.
Compatibility makes this independent of the iterate.
The two constructions are inverse and preserve all
morphisms.

Combining with smooth crystal/stratification comparison
proves OC-16 at the stated ordinary, classical-test
scope. No divided powers or quasi-nilpotent-connection
replacement was introduced.

## 16. OC-17: the imperfect-field example, reconstructed explicitly

Let k=F_p(z) and K=k^{perf}. If U↪T is a nilpotent
thickening of a K-scheme, its structural K-map has a
unique lift

\[
\tau_T:K\longrightarrow\mathcal O_T
\]

as an F_p-algebra map, locally on T. For a∈K, choose
n killing the nilpotent ideal by p^n, lift
a^{1/p^n} from U, and take its p^n-th power.
Independence of the lift and of larger n is the
same characteristic-p computation as in Section 14.
Addition and multiplication commute with these
powers. Any possible lift must have this value,
so uniqueness proves gluing and functoriality.

The lift need not respect the given k-structure.
Define the structure-crystal endomorphism by
multiplication with

\[
z_{\rm base}-\tau_T(z).
\tag{16.1}
\]

It is functorial on all tests and vanishes on X=Spec K.
On T=Spec K[ε]/(ε^2), give the k-algebra structure
z↦z+ε. The canonical F_p-lift of K is its ordinary
inclusion, and (16.1) equals ε≠0. The induced map of
stratifications, being its zero evaluation on X,
is zero.

The field extension K/k has unbounded purely
inseparable degree and is not finitely generated;
Spec K→Spec k is not locally of finite presentation.
This proves OC-17 without consulting the cited
example's proof.

## 17. Checkpoint conclusions and remaining gates

At this checkpoint:

| Target | Reconstruction status |
|---|---|
| OC-1 | Coherent formal graph descent and extension to all tests supplied |
| OC-2 | Flat-valued construction supplied; automatic flatness of every pre-existing crystal flat on X remains unresolved |
| OC-3 | Coherent target and arbitrary source proved; flat-on-X target depends on the same unresolved implication |
| OC-4 | Field local freeness and finite locally free values proved |
| OC-5 | Universal completed Čech exactness proved |
| OC-6 | Completed graph Tor vanishing proved |
| OC-7 | Explicit finite/flat derived complete nerve data constructed, using named Noetherian completion facts |
| OC-8 | Crystal/F-division equivalence and pure-Frobenius stratification comparison reconstructed |
| OC-9 | General assertion conditional on effective descent for arbitrary pure maps; split and finite-presentation pure cases proved |
| OC-10 | F-divided invariance proved from the explicitly named bounded Frobenius factorization input |
| OC-11 | Reduction to OC-8/9/10 proved; all explicit ring examples verified |
| OC-12 | Relative Frobenius splitting and nodal comparison proved |
| OC-13 | Canonical zero-p-curvature connection and degree obstruction proved |
| OC-14 | Explicit functorial all-test nilpotent endomorphism constructed and verified |
| OC-15 | Explicit functorial all-test morphism constructed and coefficient failures verified |
| OC-16 | Smooth lifted-Frobenius descent argument supplied with its exact ordinary-site scope |
| OC-17 | Perfect-lift discrepancy gives an explicit nonfaithful all-test endomorphism |

No source proof has been read before this checkpoint is frozen.
Any later source verification or repair must be recorded separately,
with the earlier proof status and unresolved implications retained.

