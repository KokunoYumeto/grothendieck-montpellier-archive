# Finite least-carrier systems and realization: targeted classical and current checks

## Scope and provenance

This record follows the complete primary reading of cotes 156-5, 156-8, and 156-9. It compares two sources with the actual mathematical constructions, not merely with shared terminology. Björner supplies the regular-cell realization input used in the supports volume. De Silva supplies a recent, particularly close comparison for finite figures, carrier maps, and the homotopy question at 156-5/047–049. Neither comparison turns the present book into a source of new results.

**Björner source.** Björner, A. (1984). Posets, regular CW complexes and Bruhat order. *European Journal of Combinatorics, 5*, 7–16. https://doi.org/10.1016/S0195-6698(84)80012-8. Read from the publisher’s indexed original PDF, https://www.sciencedirect.com/science/article/pii/S0195669884800128/pdf#page=1: introduction; Definition 2.1 and Proposition 2.2; the examples leading to the realization theorem; Section 3 through the complete proof of Proposition 3.1 and the ensuing qualified discussion of maps. The original paper’s later shellability results are not used. Direct PDF downloads from Elsevier and the CORE mirror returned HTTP 403, so no successful downloaded-PDF checksum is asserted. The indexed original proof, rather than a secondary restatement, was read.

**De Silva source.** de Silva, V. (2026, October 10). *Topological realizations of finite posets* (arXiv:2610.15099v1). https://arxiv.org/abs/2610.15099. Preprint; no journal refereeing established in this run. The complete 34-page PDF text was read in bounded batches, including all 1,498 extracted lines, all proofs, examples, and references. Local source: `external_sources/classical_forms/deSilva2026.pdf`; SHA-256 `634e63efd3e038adf084cbb09b448c4e897ad00be0ca3eeef853afcf19534723`. The corresponding public HTML is https://arxiv.org/html/2610.15099v1. The proof checks below concern the ordinary finite-poset, carrier, and gluing statements. They do not independently establish the full generality of the paper’s non-Hausdorff mapping-space exponential-law input.

## 1. What the regular CW-poset theorem actually requires

Björner’s Definition 2.1 specifies a least element, excludes the one-element order, and requires the order complex of every open interval below a nonzero element to be a sphere. The sphere dimension determines the rank. This is stronger than the diamond property, thinness, or cancellation of signed incidences. The distinction is essential in 156-8/122–127: an oriented cellular boundary calculation alone cannot supply the topology of every lower interval.

Proposition 3.1 identifies these CW-posets with augmented face posets of regular CW complexes. Its two directions have concrete proofs.

For a regular CW complex, the boundary of each cell is a sphere with its induced regular cell structure. The order complex of its nonempty face poset is a subdivision of that boundary. Thus the relevant open lower interval has spherical order complex. This argument also explains why the empty face is adjoined: removing it and the chosen cell leaves exactly the proper nonempty faces of the cell boundary.

Conversely, construct the complex in increasing rank. Suppose all cells below rank (n+1) have already been attached. For an element (x) of rank (n+1), the cells corresponding to the elements strictly between the minimum and (x) form a subcomplex. Its subdivision is the order complex of that interval, hence it is an ((n-1))-sphere. Attach an (n)-ball along a homeomorphism of its boundary onto this subcomplex. Because the attaching map is a homeomorphism onto the boundary subcomplex, the new cell is regular. Cells of one rank can be attached together: their intersection consists of the already constructed common lower faces. Taking the weak union over ranks handles an unbounded dimension. The resulting face relation is exactly the original order; no extra face relation is introduced by an arbitrary identification on an attaching sphere.

This proof supplies the existence and face-poset assertion. It does not by itself identify all conceivable combinatorial order maps with arbitrary cellular maps in an unqualified categorical equivalence. Björner’s subsequent discussion explicitly qualifies the appropriate maps and equivalences. The exposition should retain those qualifications if it goes beyond object reconstruction.

### Application to the signed supports-volume statement

The supports volume, Proposition 6.2, adds a coherent assignment of incidence signs. The original theorem realizes the underlying regular CW complex. The extra orientation argument can then be checked separately. For a cell of dimension (n), the proposed codimension-one signs specify a cellular ((n-1))-chain on its boundary sphere. The rank-two cancellation equations make its boundary zero. Its nonzero coefficients have absolute value one. On a sphere, a nonzero top cycle with these local coefficients represents one of the two fundamental classes; choose the cell orientation accordingly. The one-dimensional base case is the condition that its two endpoint coefficients have opposite signs.

The induction uses both the spherical lower intervals and the signed cancellation. The familiar small torus example—with 9 vertices, 27 edges, and 18 triangular faces—shows why local signed cancellation cannot replace the spherical condition: it is a valid oriented complex but cannot be the boundary of a regular ball of the required dimension. This is a mathematical limitation of a proposed hypothesis, not a transcription correction.

**Status.** The original realization proof has now been checked at its primary source. The signed orientation step was independently reconstructed while checking the supports manuscript. The remaining realization dependency is therefore no longer merely a theorem quoted from a secondary source. Coste’s separate compatible triangulation input for Proposition 6.5 was assigned to, and fully checked by, the root reader; see the root classical-source record.

## 2. De Silva’s least-carrier convention and Grothendieck’s figures

A (P)-system is a monotone collection of subsets (X_p\subseteq X). For a lower subset (A\subseteq P), write (X^A=\bigcup_{p\in A}X_p). The system is separated when, for every point (x\in X), the set of indices (p) with (x\in X_p) has a least element (m(x)). This definition includes coverage. Proposition 2.4.10 gives the equivalent formula

\[
X_p=m^{-1}(\downarrow p).
\]

Consequently the residual at (p), obtained by removing all strict lower carriers from (X_p), is (m^{-1}(p)). This is the exact bridge to the least-carrier construction in 156-5/002–006 and the indexed figures in 156-8/045–054. There is also an exact difference: de Silva permits an empty residual, whereas the primary figure convention under discussion requires every retained stratum to have a nonempty residual. The former framework therefore permits redundant indices that the latter must delete or explicitly mark.

For a separated system, (X^{A\cap B}=X^A\cap X^B), because a point belongs to the right-hand side precisely when its least carrier lies in both lower sets. Unions are preserved directly. Proposition 2.4.9 gives the converse under a well-foundedness assumption, in particular for finite (P): choose a minimal member of the nonempty set of indices containing a point and use preservation of intersections to show it lies below every other such member. This is a useful exact comparison with the primary warning that finite coverage or finite intersection conditions need not control an unrestricted infinite family.

With lower subsets taken as the closed subsets of the Alexandrov topology, a separated (P)-system is closed precisely when its carrier map (m:X\to P) is continuous (Proposition 3.1.1). Thus the order convention agrees with the closed-lower convention used in the reading of 156-5/032–036. It must not be silently reversed when discussing open specializations.

Pullback is composition of the carrier map with the map of underlying spaces. Pushforward along an order map (phi:P\to Q) is composition (phi\circ m). These identities make the typing transparent, but do not by themselves preserve all later homotopical conditions. In particular, arbitrary pullbacks do not preserve link cofibrancy; the paper gives a Cantor-set example. A general statement that “the figure pulls back” must distinguish its set-theoretic carrier data from its topological extension properties.

## 3. Carrier extension: the hypotheses that do the work

For (p\in P), let (\operatorname{Link}_P(p)=\{q:q<p\}). A link-cofibrant system is closed and requires

\[
X^{\operatorname{Link}_P(p)}\hookrightarrow X_p
\]

to be a cofibration. A cellular system in de Silva’s terminology has every (X_p) contractible. Here “cellular” does not say that (X_p) is a ball or that its residual is an open ball. This terminology is broader than a regular CW complex and should be explained at first use.

Theorem 4.2.1 is the main carrier theorem. For finite (P), a separated link-cofibrant source, a cellular target, and an order map (phi:P\to Q), a map already defined over a lower closed part (A\subseteq P) extends to a map carried by (phi). Two such extensions are carried-homotopic relative to that part.

Here is the proof mechanism, checked directly. The elementary extension lemma says that a map from the source of a cofibration into a contractible target extends across the cofibration. Contract the given map to a constant; start with the corresponding constant map on the whole space and use the homotopy extension property in the reverse parameter direction. To extend a carrier map, add a minimal index not yet treated. Separation identifies the intersection of its piece with the already treated part as exactly its lower link. The prescribed map on that intersection lands in the required target piece by monotonicity of (phi). That target piece is contractible, so the elementary extension lemma applies. Closed pasting gives a continuous extension, and finiteness ends the induction.

For uniqueness, apply the same existence argument to the product with the two-ended interval index and prescribe both endpoint maps together with the fixed relative part. The product cofibration argument is what licenses this parameterized use. One does not obtain a carried homotopy merely from the fact that the separate target pieces are contractible.

The paper also proves a contractibility statement for the mapping space (Theorem 4.3.1), using local compactness and an exponential-law input. Its proof was read. The present exposition does not need the full mapping-space assertion, so it should use the explicitly checked existence-and-relative-homotopy theorem without importing unexamined general topology into the main argument.

## 4. CL realizations and the finite Quillen-A comparison

A CL realization combines separation, closedness, link cofibrancy, and contractibility of every piece. The order complex provides the canonical example (Construction 5.3.1): take the piece over (p) to be the realization of the lower interval (\downarrow p). It is a cone with apex (p); its lower link is a subcomplex; and the least carrier of a point in a simplex is the largest vertex with positive barycentric coordinate. This directly verifies all four properties.

The carrier theorem implies that any two CL realizations of the same finite poset are homotopy equivalent. Choose a carried map in each direction; their composites and the identities have the same carrier, so relative uniqueness gives the required homotopies (Theorem 5.1.3). The categorical statement in Proposition 5.5.1 uses pairs consisting of a continuous map and a specified order map, with homotopies keeping the latter fixed. It is not a claim that arbitrary unlabelled homotopy maps of realizations reproduce every order map uniquely.

Theorem 6.1.1 proves finite Quillen A. Suppose (phi:P\to Q) has contractible lower fibres (phi^{-1}(\downarrow q)). Push a CL realization of (P) forward along (phi). The new piece over (q) is the union carried by that lower fibre. Since a closed subposet inherits a CL realization, this union has the homotopy type of the order complex of the fibre and is contractible. The pushed-forward system is therefore a CL realization of (Q), on the same underlying space. The identity map between the two descriptions realizes (phi); comparison with order-complex realizations gives the homotopy equivalence. The upper-fibre version in Theorem 6.1.2 uses the order-complex identification for the opposite order; it is not obtained by pretending an arbitrary upper set is closed in the original convention.

This is the precise current comparison for 156-5/047–049. A carrier or refinement map does not acquire a homotopy-equivalence conclusion merely because it is monotone. The relevant lower or upper fibres must be contractible, or a separately proved adjunction must give a contraction. In an elementary worked example, a fibre with a greatest or least element is a cone and satisfies the condition immediately. A two-point discrete fibre shows that contractibility cannot be inferred from nonemptiness alone.

The relative Quillen-A statement, Theorem 6.2.1, and its finite closed-cofibration gluing lemma, Theorem 6.2.2, were also read in full. Their induction partitions the indexing poset around a maximal element and invokes an established gluing theorem. That classical topological gluing theorem remains an imported dependency of the relative variant; it is not needed to reprove the simpler carrier-based finite Quillen-A comparison above.

## 5. Tame covers and the scope of the comparison

The last part of the preprint treats a class of closed subsets stable under finite unions and intersections, with each inclusion a cofibration. Examples include suitable subcomplexes and compact definable sets. For a finite cover with contractible nonempty intersections, the same space becomes a CL realization of the opposite nerve (Theorem 7.3.1). A point’s least index in that opposite order is the full set of cover members containing it; the corresponding piece is their intersection. Finiteness, the contractible-intersection assumption, and the cofibration condition are all used. The order reversal is therefore a consequence of the actual carrier definition, not an optional convention.

The naturality statement retains the specified map of cover labels. The subsequent multicover statement uses a suitable upper-closed family of simplices, which becomes a closed subposet after passing to the opposite nerve. These statements are assigned to this reader’s `sec:forms-realization`, so the writer of the comparison has personally read the source. They should not be generalized to an arbitrary infinite family: the paper itself exhibits the infinite singleton-cover obstruction and leaves an infinite extension as a further question.

## 6. Decisions for the exposition

Use Björner’s original Proposition 3.1 as the precise realization theorem behind the signed regular-cell construction, with the separate orientation argument visible. Use de Silva’s Propositions 2.4.9–2.4.10 and 3.1.1 to explain the finite least-carrier/Alexandrov correspondence, explicitly retaining the difference about empty residuals. Use Theorems 4.2.1, 5.1.3, and 6.1.1 to explain why the homotopy passage needs cofibrations, contractible pieces, and the correct fibres. The `sec:forms-realization` discussion of the recent tame-nerve formulation must state its finiteness and closed-cofibration assumptions.

De Silva’s paper supplies a transparent modern framework and proof organization; its classical homotopy and nerve consequences are not presented here as discoveries of the present run. The standing recorded in the field table is “current preprint, complete text read, targeted proofs checked,” not “refereed theorem.” The support-volume conclusions and the primary manuscript remain separately attributed.
