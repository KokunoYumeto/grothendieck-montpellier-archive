# Raw open shadows retain cuts that their point orders forget

Status: candidate diagnostic found during the independent Part E source comparison and checked by an explicit finite calculation. No priority or novelty claim. This is a limitation of a particular reading of the reconstruction on 156-9/027–028, not a refutation of the interval workshop or support-lattice results in the posted supports paper. Root has acknowledged the calculation and will independently audit the exposition.

Statement ID: FORMS:raw-open-shadow:retained-cut.

Prose placement: sec:workshops, ex:workshops-raw-cut.

## Exact source and interpretive boundary

The French and supplied English versions of 156-9/024–028 were reread completely. Scans 024–026 define the interval stores with one or both formal outer endpoint points removed. When neither outer endpoint is marked, a one-point order J has its point, both formal ray symbols, and a whole-region symbol [J]. The empty order still has its whole-region symbol.

Scans 027–028 describe the point order associated to a connected prefigure by the lexicographic sum of the residual point orders of its selected strata, with retained outer endpoint markers. The residual point order of a formal interval can be empty. The page also proposes identifying the induced store with the interval store on this J.

There are two distinct subsets of the original store:

1. The raw open shadow U(Phi), the union of the sets of open refinements of the selected elementary strata.
2. The polar support sigma(Phi), obtained by double orthogonality.

The point-order formula is correct for the first subset. The proposed entire-store reconstruction cannot hold for it without further cut data. If a different completion is intended by the notation M(Phi), that convention must be supplied; one cannot silently replace the raw shadow by its polar support, because even their point parts can differ on a branching order.

## Complete finite calculation

Let L be the chain a<b<c. Its ordinary point-and-interval store has six elementary objects:

pa, pb, pc, iab, ibc, iac.

For incidence, each interval has precisely its two endpoint point faces. A point openly refines an interval exactly when it is strictly between its endpoints. An interval openly refines another when its two endpoints are contained between the latter's endpoints. Primitive orthogonality is positional: an interval is orthogonal to a point at either endpoint, and two intervals are orthogonal when one ends before or at the beginning of the other.

Take Phi={iab,pb,ibc}. Its incidence graph is connected, since pb is a face of both selected intervals. It is a prefigure: its three distinct members are pairwise orthogonal and its incidence closure is the complete five-position subdivision on a<b<c.

The only interval openly refining iab is iab itself, because a and b are consecutive. There is no point strictly between a and b. Similarly, the open-refinement shadow of ibc is {ibc}. The open-refinement shadow of pb is {pb}. Consequently

U(Phi)={iab,pb,ibc}.

The induced incidence order has pb<iab and pb<ibc. Open refinement in this three-object subset is equality; full refinement equals that incidence order. It is the induced three-element maquette. In particular it has no common upper refinement for the two interval objects.

The residual point orders of the three selected strata are respectively empty, {b}, and empty. Their lexicographic sum is J={b}. The outer endpoints a,c were omitted from Phi, so neither is marked; b does not become an outer marker merely because it is the only point left in J.

By the construction in scans 024–026, M(J) with neither endpoint marked consists of

pb, J_<b, J_>b, [J].

The first three objects match pb,iab,ibc. The fourth is a whole-region symbol, corresponding to iac in the original bounded three-point order with its outer endpoint points removed. Thus this interval store has four objects, while the raw open-shadow store has three. An isomorphism is impossible.

The difference is exactly polar composition. Orthogonality to all of iab,pb,ibc is the same as orthogonality to iac; in this six-object store that polar is {pa,pc}. Its polar is {pb,iab,ibc,iac}. Hence sigma(Phi) contains the fourth object which U(Phi) omits.

## Correct scope and reader-facing repair

The point-order formula and endpoint-marker convention can be stated independently of the entire-store reconstruction. For a single elementary interval with any endpoint-retention choice, the construction from its residual point order and the corresponding formal rays or whole-region symbol reproduces its induced raw store. For an arbitrary subdivided prefigure, the selected cut structure has to remain part of the data.

The exposition states the three-versus-four example and separates it from the previously proved polar composition formula. No change to the posted supports manuscript is asserted. The result is recorded as a scoped diagnostic of the archival reconstruction, not as a new theorem of the book.

## Adjacent ambient-openness qualification

The full French and English 156-8/109–110 were also reread. The hypothesis H says that every minimal element is least and every maximal element is greatest. It suffices for the displayed elementary polar-support formulas, but does not choose an ambient topology.

Under an order-topology interpretation, H alone does not imply the proposed open-prefigure endpoint criterion. The chain of integers has neither minimal nor maximal elements and satisfies H, while its order topology is discrete. A singleton and a finite interval retaining nonextremal endpoints are open. Under incidence-upward topology on the elementary store, openness is a different condition again. The prose consequently retains the ambient-open sentence as a proposed geometric interpretation and gives the exact valid real-line example; it does not identify it with the proved finite incidence-component classification.

## Source hashes

French source SHA256 values:

| Page | SHA256 |
|---|---|
| 156-9/024 | 1d05cd7179f9125b44c11341cb87d23b33569410d80435eaa3eb4077e183b4cd |
| 156-9/025 | bebef9e9acfc3fed0875ce2b954ebd669cfa47dadda6d897f548c3e04603d702 |
| 156-9/026 | 79e41fb5176341467b2913e8b8d97ff89bacf291a8924c099e30fd3adc313581 |
| 156-9/027 | 34e7e42a87a07976e4fc0b8f3256231c15090904962e7c3b9b8eda3d05ce0df2 |
| 156-9/028 | 7212b091a594e5c6d9c822ddc435518f1041273a85657a79eb304e0d299e9759 |
| 156-8/109 | 91c34aa3a4f429b7f613dd57b841b118cb6d4037e865900188f0a3118b416436 |
| 156-8/110 | 0e506112c67cb75679d2b8f634e5767c703072d8ca6180566c1c8a1d9f7a6a60 |
