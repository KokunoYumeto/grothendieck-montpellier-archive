# Event configurations and adjointable maps: exact source comparisons

## 1. Winskel’s configuration representation

**Reference and source.** Winskel, G. (1989, April). *An introduction to event structures*. DAIMI Report Series, 18(278). https://doi.org/10.7146/dpb.v18i278.6655. The publisher records publication on 1 April 1989. The author-hosted scan at https://www.cl.cam.ac.uk/~gw104/An_Introduction_to_Event_Structures.pdf is the 54-page DAIMI PB-278 report, not a silently substituted version of the similarly titled book chapter. Its cover confirms the report number and date. Local PDF: `external_sources/classical_forms/Winskel1989.pdf`; SHA-256 `d304360620c9370ee85509b646aec6da01a902bdfb58f4d0c3480db73343096a`.

The PDF contains page images, so the assigned passages were read from OCR with the central reconstruction statement additionally inspected as an image. Actual targeted reading: Definition 1.1; Definitions 1.3 and 1.5; Theorem 1.4; Proposition 1.7; Definition 1.8; the complete proof of Theorem 1.9; Lemma 1.10 and the complete proof of Theorem 1.11; the finitary comparison at 1.17–1.18; Definitions 2.1–2.5; Propositions 2.6–2.7; Theorems 2.8 and 2.10 with Definition 2.9; and the adjoining prime-interval comparison through Theorem 2.12. These occur on printed pp. 3, 5–8, and 14–19. No claim is made to have read the later stable-event, Petri-net, or higher-type chapters. Theorems 2.8 and 2.10 are stated tersely, using the earlier prime representation argument; the proof mechanism below was independently checked with those definitions.

### The exact objects

A prime event structure has a causal partial order, finite principal lower sets, and a symmetric irreflexive conflict relation inherited upward along the causal order. A configuration is a conflict-free lower subset. Configurations may be infinite. In Theorem 2.8, the order of **all** configurations is a coherent, finitary, prime-algebraic domain. Its complete primes are the principal causal histories of individual events.

Conversely, Definition 2.9 takes the complete primes of such a domain as events, uses the inherited order for causality, and declares two primes in conflict when they have no common upper bound. Theorem 2.10 identifies an element with the complete primes below it; its inverse takes their supremum. Coherence is what allows a pairwise compatible collection of primes to have a supremum. Complete primality is what prevents taking that supremum from introducing an extra prime not already in the lower collection.

The latter point is visible in the complete proof of Theorem 1.9. For a lower subset (A) of complete primes, if a prime (p) lies below (\bigvee A), primality puts (p) below some member of (A), and lower closure puts (p) in (A). The other composite is the identity by prime generation. Replacing complete primality with the weaker assertion that a join equal to (p) must contain (p) does not justify this step.

### Comparison with the supports volume

Proposition 6.1 of the supports manuscript concerns figures whose deployment sets are finite. Its representation is therefore by **finite configurations**. The full configuration domain in Winskel includes their directed unions. The figure poset is not itself asserted to be directed-complete unless those possibly infinite figures are also admitted. In the finite-cause event structure, the finite configurations are exactly the compact elements: every configuration is the directed union of its finite causal subconfigurations, and compactness forces a compact configuration to occur at a finite stage.

The volume’s proof supplies its own finite test for primality. Each bounded principal ideal is a finite lattice. If it is distributive and (m\leq G\vee H), then

\[
m=(m\wedge G)\vee(m\wedge H),
\]

so equality-irreducibility forces (m\leq G) or (m\leq H). Finite bounded families reduce to finitely many distinct values. This proves that deployment sends bounded joins to unions. A finite lower clique can then be joined successively, with the compatibility axiom supplying the next common upper bound. The converse follows because the ideal below a represented figure is the lattice of lower subsets of its finite deployment and is distributive.

The five-element diamond gives the exact obstruction in the primary reading of 156-8/018–023 and root’s reading of 156-4/054–060. Joining two atoms gives the top and introduces the third atom. The volume uses the closely related six-element order (0<d<a,b,c<1), where the lower compatible set ({d,a,b}) likewise fails to be a deployment. These examples test the same missing implication; they are not competing claims about the source’s literal diagram.

Conflict in this event structure is **incompatibility**, meaning absence of a common upper figure. It must not be identified with the primitive internal disjointness of workshop strata. Two internally disjoint pieces can be compatible constituents of one figure. The distinction is already necessary before any analogy with concurrency is made.

**Decision.** Cite Winskel’s Theorems 2.8 and 2.10 for the established event/domain representation, explicitly identifying the finite configurations used by the volume and retaining its finite distributivity proof. Do not attribute the complete-prime condition to a vague irreducibility hypothesis.

## 2. Paseka–Vetterlein’s orthoset dagger comparison

**Reference and source.** Paseka, J., & Vetterlein, T. (2025). Categories of orthosets and adjointable maps. *International Journal of Theoretical Physics, 64*, Article 164. https://doi.org/10.1007/s10773-025-06031-4. Published 27 May 2025; the acknowledgment refers to a reviewer. The publisher’s original PDF is https://link.springer.com/content/pdf/10.1007/s10773-025-06031-4.pdf. Local source: `external_sources/classical_forms/PasekaVetterlein2025.pdf`; SHA-256 `f1ffb3451d2d70a33d4c2e6f617cd435e2bfd5a5962ef79e1ff354be610c65d2`.

Targeted reading comprises the introductory scope; Definition 2.1, Lemma 2.3, Proposition 2.4 and Remark 2.5; separation and quotient Definitions 2.6–2.8; the atomistic and Fréchet discussion through Proposition 2.12; Definition 3.1 through Lemma 3.7 with their complete proofs; the surrounding kernel discussion; Theorem 4.10 and its proof as a comparison; and the entire Section 6. The proof checks used below concern Proposition 2.4, Lemmas 3.5–3.7, Theorem 6.7, and the explicit fullness argument of Theorem 6.9. The paper’s specialized Hilbert-space, projection, equalizer, and covering-property arguments are not used as checked dependencies. In particular, reading the final Section 6 does not claim independent verification of every theorem it cites from the intervening sections.

### A different choice of morphisms

The paper adjoins a unique element (0) orthogonal to everything and to itself; every proper element remains irreflexive. Deleting that one null point recovers the irreflexive convention used for the support lattice. This is separate from the irredundant quotient, which identifies points having the same orthogonal complement. Irredundancy is what makes an orthogonal adjoint unique.

A map (f:X\to Y) is adjointable when a map (g:Y\to X) satisfies

\[
f(x)\perp y\quad\Longleftrightarrow\quad x\perp g(y).
\]

This is stronger than merely preserving orthogonality. Lemma 3.5 proves the closure identity (f(A)^{\perp\perp}=f(A^{\perp\perp})^{\perp\perp}), directly by testing both sides against every (y) and transferring that test through (g). Hence

\[
\mathsf C(f)(A)=f(A)^{\perp\perp}
\]

is a well-defined map of support lattices. Lemma 3.7 transfers the pointwise adjunction to closed sets and proves that this map preserves arbitrary joins. Its order right adjoint is (B\mapsto g(B^\perp)^\perp). Consequently the orthogonal dagger on complete ortholattices is precisely the conjugation of the order right adjoint by the two complements, the same formula (C f^r C) occurring in the final correspondence discussion of 156-9/089–100.

Conversely, for any complete-join map (F:L\to M), let (F^r) be its order right adjoint. Then (G=C_LF^rC_M) satisfies (F(a)\perp b\Leftrightarrow a\perp G(b)). Thus the paper’s morphisms between complete ortholattices coincide with complete-join maps, even though its morphisms between arbitrary chosen point presentations form a more restrictive class.

### What Theorem 6.7 proves, and why it is not the final correspondence equivalence

Proposition 2.4 realizes an orthoposet’s MacNeille completion as polar-closed subsets of any join-dense subset containing (0). For the whole orthoposet, double polarity is exactly the lower-upper cut operation; join density permits restriction to the chosen generating subset. In particular, a complete ortholattice (L) is isomorphic to the polar lattice of its underlying orthoset (L^{\mathrm{OS}}).

Theorem 6.7 therefore gives a faithful, dagger essentially surjective, dagger-preserving functor from irredundant orthosets and adjointable maps to complete ortholattices. Functoriality uses the closure identity above. Faithfulness uses the equality of the images of every singleton closure: in an irredundant target, equality of those closures forces equality of the image points. Essential surjectivity uses (L^{\mathrm{OS}}).

The theorem does **not** assert fullness for arbitrary point presentations. A small example explains the limitation. Let the source have one proper point, and let the target have two orthogonal proper points. Their support lattices are the two- and four-element Boolean algebras. The join map sending the source top to the target top is valid, but no point map realizes it: the image of the one source point has singleton closure, never the entire target. Saturated correspondences can represent that image support, because a closed relational row need not be the polar of one selected target point. This is the precise relation between the recent dagger construction and the more general final correspondence calculus in the primary manuscript.

Theorem 6.9 obtains fullness after restricting to Fréchet orthosets and to complete atomistic ortholattice maps for which **both the map and its dagger** send atoms-or-zero to atoms-or-zero. Those hypotheses let one recover actual point maps from the images of singleton supports in both directions. Agreement on atoms then gives agreement everywhere by complete-join preservation. Omitting the dagger condition would lose the pointwise adjoint needed for this proof.

**Decision.** Include this source as an established, directly relevant comparison in `sec:workshop-morphisms`, with Theorem 6.7’s precise faithfulness and essential-surjectivity statement and Theorem 6.9’s extra restrictions. It clarifies why an orthogonality-preserving map alone can fail to descend to supports and why the final saturated relation construction permits more maps than a fixed point presentation. Do not identify it with a theorem asserting that every saturated correspondence is the graph of an adjointable point map.

## 3. Current search boundary

The discovery pass is closed after this directly relevant source. Other recent results found in the searches are recorded with their actual reading scope in `forms_FIELD.tsv` and `forms_SEARCHES.tsv`. An inspected abstract can justify a scope decision; it does not count as a checked proof. The two sources above are included only for the precise arguments recorded here.
