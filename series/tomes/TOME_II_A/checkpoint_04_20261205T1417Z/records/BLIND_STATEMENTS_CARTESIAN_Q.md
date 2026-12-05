# Statement-only packet: the cartesian principal-part systems

5 December 2026. Prepared by TOME_II_A /root/architecture, GPT-6 Astra
Pro; numerical effort not exposed. The preparer has read the historical
statements and is source-exposed. This packet contains definitions,
assertions and exact provenance; it contains no proof or proof outline.
It supplements the already preserved TR-5–TR-7 and EX-8 statements.

## Conventions and canonical maps

Let R→A be a homomorphism of commutative unital rings. For q≥0 set

\[
C_q=A^{\otimes_R(q+1)},\qquad
I_q=\ker(C_q\longrightarrow A),\qquad
P^q_n=C_q/I_q^{\,n+1}\quad(n\ge0),
\]

where the map defining I_q multiplies all factors. For an arbitrary
A-module M set

\[
Q^q_n(M)=P^{q+1}_n\otimes_{A,\mathrm{last}}M.
\]

The ring P^q_n acts by its map to P^{q+1}_n which appends a final unit.
The inverse sequences use the usual quotient transitions as n increases.
In particular P^0_n=A is constant.

Write [q]={0,…,q}. For a nondecreasing map α:[i]→[j], the homomorphism
C_i→C_j sends an element in tensor factor k to factor α(k); on a pure
tensor it multiplies entries having the same image and uses 1 in an
empty factor. Extend α to α⁺:[i+1]→[j+1] by sending the final coefficient
vertex i+1 to j+1. These give compatible maps P^i_n→P^j_n and
Q^i_n(M)→Q^j_n(M), and hence a canonical map of inverse systems

\[
\beta_\alpha:
\left\{P^j_n\otimes_{P^i_n}Q^i_n(M)\right\}_n
\longrightarrow
\left\{Q^j_n(M)\right\}_n.
\tag{CQ-map}
\]

Here the ordinary pro-category has morphisms

\[
\operatorname{Hom}_{\operatorname{Pro}(\mathcal C)}(X,Y)
=\lim_n\operatorname*{colim}_m
\operatorname{Hom}_{\mathcal C}(X_m,Y_n).
\]

The bounded-shift category instead has

\[
\operatorname{Hom}_{\operatorname{AR}(\mathcal C)}(X,Y)
=\operatorname*{colim}_{r\ge0}
\operatorname{Hom}_{\operatorname{Seq}(\mathcal C)}(X[r],Y),
\qquad X[r]_n=X_{n+r}.
\]

These are different definitions. An AR-zero sequence has one integer r
for which every transition X_{n+r}→X_n is zero.

## CQ-1. The ordinary-pro cartesian assertion over a ring

For every R→A, every A-module M, every i,j≥0 and every nondecreasing
α:[i]→[j], the canonical map (CQ-map) is an isomorphism in
Pro(R-Mod), compatible with the pro-ring P^j actions. Equivalently it
is an isomorphism of the indicated pro-modules over P^j. For each fixed
j it is also an isomorphism in Pro(A-Mod) when A acts through vertex0
of P^j on both sides.

These isomorphisms are natural in M and satisfy the cartesian
compatibilities for identity maps and compositions of α. Thus Q*(M)
is a cartesian cosimplicial pro-module over the cosimplicial pro-ring P*.
No smoothness, finite generation, flatness, Noetherianity or assumption
on the characteristic is imposed.

## CQ-2. The sheaf form, including arbitrary coefficients

Let f:X→S be any morphism of schemes, and let M be any sheaf of
O_X-modules. No quasi-coherence or finiteness is assumed. Let P^q_n be
the structure sheaf of the n-th infinitesimal neighbourhood of the small
diagonal X in the (q+1)-fold fibre product over S, viewed on its
underlying topological space X. Put

\[
Q^q_n(M)=P^{q+1}_n\otimes_{O_X,\mathrm{last}}M.
\]

For the simplicial maps α and their extensions α⁺ defined by the
projections and diagonals of these fibre products, the sheaf analogue
of (CQ-map) is an isomorphism in the ordinary pro-category of sheaves
of abelian groups on X, respecting the P^j-module structures.
The isomorphisms satisfy the same cartesian identity/composition
compatibilities. There is no quasi-compactness or separatedness
assumption on X/S.

This assertion concerns the systems of finite neighbourhoods. It does
not identify arbitrary pro-sheaves with their inverse limits or assert
exactness of a general inverse-limit functor.

## CQ-3. Failure of the canonical comparison in the bounded-shift category

Let k be any field, A=k[x], M=A, i=0, j=1, and α(0)=0.
In coordinates the two sides of (CQ-map), with their left A-actions,
are the systems

\[
B_n=A[u,v]/(u^{n+1},v^{n+1}),\qquad
T_n=A[u,v]/(u,v)^{n+1}.
\]

The canonical map β_n:B_n→T_n is the quotient map sending u and v
to the variables with the same names. Let K_n=ker β_n.

The inverse sequence {K_n} is not AR-zero. In particular β is not an
isomorphism in AR(A-Mod), although CQ-1 asserts that it is an
isomorphism in ordinary Pro(A-Mod).

This is a statement about the canonical comparison β. No assertion
about all possible abstract isomorphisms between the two systems is
included in this packet.

## CQ-4. Compatibility with the previously specified differential maps

For R→A and an R-linear differential operator D:M→N of finite order
at most r, take the previously specified maps
Q^q_{n+r}(M)→Q^q_n(N) obtained by acting in the final coefficient
factor. In the ordinary pro-category they form a morphism between the
cartesian cosimplicial families of CQ-1, compatible with every α and
its canonical base-change comparison. The same morphisms are
represented by the fixed shift r in each degree.

The underlying augmented complexes and stationary-section assertion
are the ones in TR-6. This statement does not require the chosen
contraction to commute with D and does not assert linearity for the
final O_X/A action when D is only a differential operator.

## Historical statements and exact current source identities

The supplied historical French and English pages have the same
mathematical indexing:

- cote7, scan003, lines10–34: formal completions, structure rings as
  N-indexed objects in ordinary Pro(sheaves of rings), and P^0=O_X;
- scan004, lines2–20: distinct vertex actions, the shifted object and
  the map appending a final vertex;
- scan005, lines2–7: tensoring with the extreme-right coefficient
  action, interpreted as a pro-object;
- scan006, lines2–7: Q*(M) as a cosimplicial module and the asserted
  cartesian base-change identities;
- scan007, lines2 and9–10: the associated stratified pro-module,
  bounded-order differential operators, Artin–Rees morphisms and
  stationary sections;
- scan008, lines2–9, and scan009, lines2–3: surviving scalar action,
  recovery of morphisms, formal fibre products, split resolution and
  coefficient/category questions.

The source does not explicitly identify the fixed-level base-change
comparison (CQ-map) as an isomorphism in the bounded-shift category.
The packet specifies both interpretations without silently treating
their categories as equal.

Exact indexed records:

- E:DOSSIER_CRISTAUX_DESCENTES:SA15-205, inventory TA-I01469;
  final-dossier items JSON, lines1255–1314. It includes the cartesian
  Q^i assertion, bounded differential formalization and stationary
  sections.
- E:DOSSIER_CRISTAUX_DESCENTES:CL-SA15-182, inventory TA-I00643;
  final-dossier claims JSON, lines4191–4300. It records formalization
  and stationary recovery in the coherent smooth setting.

The full source-location prefixes and checkpoint-versus-final
distinctions are retained in INVENTORY_CHAPTER01_SOURCE_MAP.tsv.
Existing independently reconstructed components are TR-5, TR-6 and
EX-8, and the affine faithful formalization consequence in
PD_EXTRA_STATEMENT_ONLY_REPROOF.md. CQ-1–CQ-4 are to be derived from
this packet before reading any new proof of their cartesian assertions.
