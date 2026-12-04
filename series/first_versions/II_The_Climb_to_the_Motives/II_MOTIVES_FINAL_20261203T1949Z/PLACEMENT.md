# Placement in the series

## Book II's narrative order

The book follows the constructions: divided-power thickenings and connections; integral group realizations and formal-group derivatives; Lefschetz restriction and variation; Fourier kernels, algebraic cycles, incidence and heights; local cycles and finite tensor tests; CM cycles and the expanded axes; pure motives and their tensor groups; period torsors, integral Jacobian indices and places; arithmetic determinants and duality; operations and divided-power cochains. The guide at the end of `POST.pdf` maps this order back to all nine edition chapters. `SOURCES.tsv` and the coverage audit retain the archival coordinates.

The Fourier/convolution section precedes the incidence and integral-Jacobian calculations so that the reader meets the Poincare kernel before its denominators matter. The standard-conjecture section precedes construction of the numerical motive category. The CM Hodge and abelian Tate transfer precede the axis theorem that consumes the resulting ambient tensors. The formal-height construction cross-refers to the earlier formal-group machinery. The local-symbol calculation connects the height chapter to reciprocity by explicit norms and intersection multiplicities.

## Cross-references by destination

| Destination | Material to develop there | Exact bridge from Book II |
|---|---|---|
| **The View from the Gate** | A short orientation to the kinds of comparison maps and to result status | Evaluation on a thickening, cycle class, correspondence action, projector splitting, and the tensor-stabilizer group |
| **I — Through the Trenches of the Elements** | Infinitesimal and weak-formal sites; local cohomology and local Picard constructions; co-Lie deformation theory | The displayed evaluation/comparison maps and their integral kernels; the fixed-product definition of algebraic equivalence in the local Lefschetz results; the alternating-sum map to K0 that loses the exhibited extension class |
| **III — The Long March through Galois Theory** | Full inertia classifications and wild extension bounds; three-puncture cover towers; Belyi reduction and path torsors; archimedean places and global reciprocity | The actual crystalline character and its inertia index; the discrete-to-profinite path comparison; the CM/Artin place permutation action; the exact norm quotient and finite local/global cup-product pairings |
| **IV — The Detour through Combinatorial Geometry** | Theta/Heisenberg combinatorics, prime-power radical classifications, assignment certificates, polynomial functors and finite tensor relations | The geometric ranks and monodromy images proved here; the Young symmetrizer and bending maps; finite-set decompositions and the signed tensor operation |
| **V — The Crossing of Tame Country** | A later discussion of definability or tame geometry of period loci, after its specific comparison maps and hypotheses have been established | The analytic period map, proper filtration locus and explicit finite-jet estimates in Book II supply concrete objects for such a discussion. No additional tameness theorem is asserted here. |
| **VI — The Pursuit of Stacks** | Fibre-functor gerbes, descent and derived deformation structures; positive binomial and integral cochain constructions | Evaluation/coevaluation gives the tensor inverse; the fibre-functor torsor and its descent data; the displayed divided-power lifting obstruction with its prescribed multiplication |
| **Notes from the Camp** | Transcription provenance, proof review practices, finite verification programs and external formal certificates | The scoped statement checks, exact character enumeration and matrix identities, source-byte receipts, and the distinction between an externally checked Lean certificate and a local rebuild |

## Topics to retain in Book II

Keep the nine corrected height assertions together with their vertical and primitive examples. Keep local symbols close enough to state the normalization before using the global height formula. Keep the universal Brauer/torsor equivalence beside its surface reduction and characteristic-primary example; its remaining universal surface assertion is explicitly open. Keep the tensor-group calculation from cote155 here, since evaluation and coevaluation are the maps through which the semigroup acquires inverses.

The period torsor, its Hodge-flag quotients and the joint motive with its conjugate form one exposition. The generic-point calculation must stay beside the evaluation map to an actual numerical period point and the resulting open genericity question. The integral Jacobian section must preserve the proof-version qualification on the odd-prime applications. A nearby factor-two incidence example gives a concrete introduction to the denominator problem.

The axes chapter should retain the full sequence from prescribed centers and Gram matrices to all-power cycles, all-ample positivity, lifting obstructions, Fermat counts and residual rank-one motives. Those statements explain each other's hypotheses. Splitting them into separate series parts would require repeating the defining geometry and cycle maps.

The final outlook names the remaining algebraicity, specialization, integral-index and place-recovery problems. Later parts should cite those exact questions and maps instead of replacing their domains by a broader unresolved programme.
