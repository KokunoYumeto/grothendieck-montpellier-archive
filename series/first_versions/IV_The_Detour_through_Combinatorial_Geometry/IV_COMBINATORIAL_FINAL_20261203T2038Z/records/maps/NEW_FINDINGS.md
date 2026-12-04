# Maps-domain findings in this run

No new research theorem is asserted by this contribution. The chapter statements are attributed to the assigned project manuscripts or established/current literature. This file records independent checks and editorial distinctions produced during the run, without promoting them to new monograph contributions.

## Exact finite checks

The task-authored `maps_checks.py` completed successfully and emitted `maps_checks_results.json`.

- The eight-element NET example passes the pointwise closure and two-sided inverse tests in all384 principal loop tables obtained from the six parastrophes; none is left alternative. These are384 parameter cases, not a claim that the resulting labelled or isomorphism classes are all distinct.
- All144 normalized order-four LIFT parameter systems satisfy the three integral sign-matrix equations and yield144 distinct labelled tables.
- Direct Picard-lattice arithmetic yields27 exceptional classes,72 roots,135 intersection edges and45 tritangent triangles. Both generalized-quadrangle incidence axioms hold; every listed root reflection permutes the27 classes.
- For TRI at m=1 andm=5, the independently constructed graphs have the stated vertex/edge/face counts, all links are twelve-cycles, the second edge set is disjoint from the first, the explicit f interchanges them, and lambda has displacement3. The script does not enumerate their full automorphism groups; those are checked through the proof argument instead.
- Both H256 witness pairs generate; their commutator invariants are0 and1. The elementary orbit reached from the first pair has12,288 elements and excludes the second. This orbit count is a finite corroborating observation, not an asserted new classification theorem.
- The three explicitly defined permutations of the96 generating pairs of A4 generate a permutation group of order110,592. SymPy's Schreier–Sims implementation computes this order; it is not a proof-assistant certificate.

An initial checker implementation mistakenly applied the endpoint twist to only one arbitrary orientation of each undirected edge. It was corrected to use both directed orientations before quotienting to unordered pairs. The successful output comes from the corrected version. This was a checker defect, not a mathematical defect in the supplied TRI construction.

## Distinctions preserved during editing

1. The E6 incidence graph in this contribution uses meeting-line adjacency, degree10. The common Schläfli-graph convention uses skew-line adjacency, degree16.
2. The cartographic morphism theorem needs both restricted admissible maps and an isotopy quotient. The classical orthogonality axiom is credited to Cardoze–Miller–Phillips; it is not claimed as new.
3. The dimension-five flag recognition problem remains unresolved here. No equivalence to four-sphere recognition is asserted.
4. The universal profinite power free product maps onto the power subgroup; adjoining S3 is required for the full elementary subgroup E. The deposited v2 correction is retained.
5. Inverse coincidence in all loop isotopes is weaker than the left inverse property in all isotopes. Hall's Bol-loop theorem cannot be invoked after weakening that hypothesis.
6. The LIFT automorphism sequence is central and exact; no splitting was proved or asserted.
7. The distance-three theorem needs its local triangle/old-star condition. The marked genus-fourteen displacement-seven example refutes the unqualified implication only.

## Transcription flags

Thirteen possible readings are logged in `READING_FLAGS.tsv`. These flags result from the supplied transcription and mathematical consistency, not a new inspection of the facsimile. They must not be silently applied as corrections to the archive. Particularly concrete cases are the wrong summation index in69_scan042, the three-coordinate tuple in74_scan013, the dimension of the boundary filtration in76_scan036, and intersections versus unions in87_scan003. The possible prime error in161-6_scan009 and the heavily corrected canonical-class margin in69_scan043 need image-level checking.

## Critical flaws

No new fatal flaw was found in the assigned main theorem proofs within the declared reading scope. This is a bounded independent reading, not a certificate of correctness of every background theorem or every current-field claim. Refuted proposed implications are separately registered with their precise counterstatement IDs; none is represented as a falsely proved theorem by Grothendieck.
