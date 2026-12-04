# A local proof repair for Craig–Haviar, Lemma 2.5

## Source and status

Craig, A., & Haviar, M. (2026). Dual spaces of ortholattices. *Order, 43*, Article 38. https://doi.org/10.1007/s11083-026-09748-x. Published 27 November 2026. The argument examined is Lemma 2.5 on printed page 5. The page was read both as extracted text and as a rendered image. Downloaded PDF SHA-256: `f48e395da1d851adee3350cb7777ef899b649d4007bf9442499d062793fbebf0`.

**Status:** the lemma is valid. Its displayed short proof omits a separation step because the maps are partial. The proof below fills that step. This is a candidate editorial finding checked in this run, not a new duality theorem, not an assertion that the published theorem is false, and not a result attributed to the supplied supports manuscript. Root independently checked this argument and the original source on4December2026. Ploščica1995,Theorem2.1 already contains the required separation argument; this note identifies an abbreviated-proof omission, not a new lemma or a novelty claim.

## Definitions and the exact claim

Let `L` be a bounded lattice. A point `x` of its dual space is a maximal disjoint filter–ideal pair `(F_x,I_x)`, equivalently a maximal partial lattice homomorphism `x:L⇀{0,1}` with `F_x=x⁻¹(1)` and `I_x=x⁻¹(0)`. Define

\[
xEy\quad\Longleftrightarrow\quad F_x\cap I_y=\varnothing.
\]

Let `xE` be the outgoing neighborhood and `Ex` the incoming neighborhood. The two equivalences of Lemma 2.5 are

\[
xE\subseteq yE\iff F_y\subseteq F_x,
\qquad
Ex\subseteq Ey\iff I_y\subseteq I_x.
\]

These statements require only bounded-lattice maximal disjoint pairs, not orthocomplementation or topology.

## Why the printed short implication is insufficient

Suppose `xE⊆yE` and `a∈F_y`. Reflexivity gives `xEx`, so `yEx`. That relation says `F_y∩I_x=∅`; thus `a∉I_x`. A partial map may be undefined at `a`, so this does not establish `a∈F_x`. Totality cannot be silently assumed: the whole representation uses maximal partial homomorphisms precisely because general nondistributive lattices need them.

## Complete proof of the outgoing-neighborhood equivalence

First suppose `F_y⊆F_x`. For any point `z`, if `xEz` then `F_x∩I_z=∅`. Its subset `F_y∩I_z` is empty as well, so `yEz`. Hence `xE⊆yE`.

Conversely suppose `xE⊆yE`. Assume for contradiction that there is `a∈F_y\F_x`. The principal ideal `↓a` is disjoint from `F_x`. Indeed, if `u∈F_x` and `u≤a`, upward closure of the filter would imply `a∈F_x`.

Consider all disjoint pairs `(G,J)` of a filter and an ideal with `F_x⊆G` and `↓a⊆J`, ordered by coordinatewise inclusion. This partially ordered set is nonempty. The coordinatewise union of a chain is a filter–ideal pair: finite meets in the filter and finite joins in the ideal occur together in some member of the chain. The unions remain disjoint, because a common element would occur in two members and hence in one larger member. Zorn's lemma gives a maximal pair `z=(G,J)`. It is maximal among all disjoint filter–ideal pairs, since any extension would still contain the original pair. It therefore is a point of the dual space.

Now `F_x⊆G` and `G∩J=∅`, so `F_x∩I_z=∅` and `xEz`. On the other hand, `a∈F_y` and `a∈↓a⊆J=I_z`, so `F_y∩I_z` is nonempty and `yEz` fails. This contradicts `xE⊆yE`. Therefore `F_y⊆F_x`.

## Complete proof of the incoming-neighborhood equivalence

If `I_y⊆I_x`, then `zEx` implies `F_z∩I_x=∅`, which implies `F_z∩I_y=∅`, so `zEy`. Thus `Ex⊆Ey`.

Conversely, suppose `Ex⊆Ey` and choose `a∈I_y\I_x` if such an element exists. The principal filter `↑a` is disjoint from `I_x`: a common element `u≥a` in the downward closed ideal would force `a∈I_x`. Extend `(↑a,I_x)` to a maximal disjoint pair `z=(G,J)` by the same chain-union argument. Then `F_z∩I_x=∅`, so `zEx`. But `a∈F_z∩I_y`, so `zEy` fails. This contradiction proves `I_y⊆I_x`.

## Consequence for the reading

The repaired lemma supports the neighborhood/filter translations used in the later involution argument. It does not independently establish the full bounded-lattice duality imported in the paper. Our check of Theorems 4.3–4.4 remains conditional on that separately cited representation theorem, exactly as the paper's proof is. The use of Zorn's lemma is explicit, consistent with the classical maximal-pair representation.

## Original antecedent located in the independent audit

Ploščica, M. (1995). A natural representation of bounded lattices. *Tatra Mountains Mathematical Publications,5*,75–88, Theorem2.1. The root reader read its complete original operative proof in the author copy, §§1–2, https://ploscica.science.upjs.sk/clanky/p08.pdf, SHA256 `4ffef9687c52c721d70b6433c6f6c932be67d71db747b57cff62ada0c2725695`. The neighborhood equivalences above are already that classical theorem. The current book now cites this antecedent and explains the representation inputs from Ploščica and Craig–Haviar–São João at their original proofs; see READING/root_M7_representation_inputs.md. The earlier conditional source-scope statement records the initial forms reader’s stage, and is superseded by this later reading.
