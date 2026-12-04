# Findings produced during this exposition

No new mathematical theorem is claimed by this monograph. Recomputed examples are checks of existing statements in the supplied papers. Any newly detected discrepancy, counterexample, or strengthening will be recorded here with its argument and will not be promoted to a new result in POST.tex.

## Source-version discrepancy: dimension condition

The introduction to the supplied regular-polyhedron paper attributes a strict ambient dimension lower bound to cote 70, scan 116. The current supplied French transcription has an inserted dimension phrase with `3`, without the asserted strict inequality. The monograph follows the current transcription and does not repeat the strict-bound attribution. This is an editorial/source discrepancy, not a new theorem; resolution requires inspection of the original scan. The source remains unchanged.

## Partial sums in a common-order majorization proof

Madiman, Wang, and Woo, *Entropy inequalities for sums in prime cyclic groups*, author version arXiv:1710.00812v4, proof of Lemma 6.9, uses a pointwise sorted-entry comparison in a place where a partial-sum comparison is needed. The unrestricted pointwise inequality is false: for f=(1,0) and g=(0,1), the second largest entry of f+g is 1, whereas the sum of their second largest entries is 0.

The lemma's required conclusion follows from the correct inequality M_k(f+g) <= M_k(f)+M_k(g), proved by maximizing the sum over subsets with at most k elements. When the target functions share one decreasing order, their partial sums add exactly. This supplies the intended majorization proof and is the argument used in Chapter 8. This is a local proof-line repair, not a refutation of Lemma 6.9 or a new theorem claimed by this monograph. The primary supplied TeX was read at Sections 6.2–6.4 and Lemma 6.9; its SHA-256 is in SOURCE_READS.tsv.

## Domain findings and detailed arguments

The following authored domain reports retain the exact arguments, limitations, and source locators. No new research theorem from these observations is claimed in POST.


---

# Arithmetic-domain source checks

These are source-checking observations from 3 December 2026, not new contributions presented in POST. The check identity is GPT-6 Astra (OpenAI), ChatGPT Pro; separate reasoning setting not exposed; run `rings`. No human or proof-assistant certification is claimed.

## NF-VW-UNIQUE: a narrow characteristic-two uniqueness issue

**Source and version.** John Voight and Haochen Wu, *An orthogonal perspective on Gauss composition*, arXiv:2511.03987v2, revised 22 June 2026, §5.2, Proposition 5.2.5, printed p. 28; the preceding quotient identification is equation (5.2.4), and the algebra map is displayed as (5.2.6). Primary source: <https://arxiv.org/abs/2511.03987v2>; PDF retrieved from <https://arxiv.org/pdf/2511.03987>. SHA-256 of the retrieved PDF: `8769a7ee2bfcc1d7ed72615b6f56422a11df874525b20883d31522bbd4c0a593`. The PDF is retained only in working materials, not redistributed in the deliverable.

**Exact local assumption and disputed wording.** The proposition assumes that (I) is pseudoregular. Its disputed clause says “there exists a unique” algebra isomorphism

\[
\operatorname{Clf}^{0}(N_I)\longrightarrow\mathcal O_Y
\]

“which lifts the canonical” module isomorphism (5.2.4). Here (5.2.4) identifies the quotient by scalars with

\[
\operatorname{Clf}^{0}(N_I)/\mathcal O_X
 \simeq \wedge^2I\otimes N(I)^\vee
 \simeq \mathcal O_Y/\mathcal O_X.
\]

The displayed proposition has no restriction excluding characteristic two and no extra requirement that the algebra map intertwine a specified action on (I). Its following sentence names the resulting algebra isomorphism the canonical orientation. That name is an output of the assertion, not a separately fixed algebra orientation in its hypotheses. The surrounding discussion of frames does not add a chosen frame to the literal proposition's objects.

**Counterexample to that uniqueness characterization.** Put (X=\operatorname{Spec}\mathbf F_2), (C=\mathcal O_Y=\mathbf F_4=\mathbf F_2[a]/(a^2+a+1)), and let (I=C) be its regular module. A regular module is pseudoregular: its characteristic-polynomial comparison is an identity. In the basis (1,a), its norm is

\[
N(x+ya)=x^2+xy+y^2.
\]

The even Clifford algebra of this binary form is another copy of \(\mathbf F_4\), with generator (w) satisfying (w^2+w+1=0). There are two algebra isomorphisms

\[
\varphi_0(w)=a,\qquad \varphi_1(w)=a+1=a^2.
\]

They are distinct. Their induced maps on the quotients by the scalar subfield are equal, because ([a+1]=[a]) in (C/\mathbf F_2). Equivalently, if one lift of (5.2.4) exists, composing it with the Frobenius automorphism produces a second lift of the same map. Both preserve trace and norm: Frobenius is a field automorphism, and explicitly (\operatorname{Tr}(a)=\operatorname{Tr}(a+1)=1) and (N(a)=N(a+1)=1). This already disproves uniqueness under the literal quotient-module condition.

**Checks against possible hidden exclusions.** A quotient-line orientation does not exclude Frobenius: it acts trivially on (C/\mathbf F_2), and the one-dimensional \(\mathbf F_2\)-space has no nontrivial scalar automorphism. This is precisely the phenomenon in Dallaporta's published paper, §3.1, the example following the oriented-automorphism proposition: an oriented quadratic algebra over \(\mathbf F_2\) can still have two automorphisms. Dallaporta therefore imposes that two be a non-zero-divisor when using that orientation to remove automorphisms. The term *orientation* in Voight–Wu is stronger: it is a specified algebra isomorphism with the even Clifford algebra. Fixing such an algebra isomorphism would tautologically exclude postcomposition by Frobenius, but Proposition 5.2.5 is asserting the existence and uniqueness of that very output. It does not fix it beforehand.

A chosen algebra generator (a), or the splitting (C=\mathbf F_2\cdot1\oplus\mathbf F_2\cdot a), would distinguish the two maps; neither is an input in the literal statement. Requiring compatibility with the prescribed faithful module action would also distinguish them: multiplication by (a) and multiplication by (a+1) are different endomorphisms of (I). The good-frame calculation in the source proof does select a map by comparing these actions. It establishes more than equality on the quotient line, and that extra characterization appears to be the appropriate repair.

**Independent computation.** `code/check_quadratic.py` enumerates \(\mathbf F_4\), checks the algebra identities for identity and Frobenius, and verifies that the two maps agree on the quotient while preserving trace and norm. It also checks that Frobenius does not fix the chosen generator. The successful result is recorded in `audit/quadratic_exact_checks.json`. This computation confirms the small counterexample; the displayed argument explains it without relying on enumeration.

**Status and boundary.** Record NF-VW-UNIQUE as a refutation of the *literal uniqueness clause under only the stated quotient-module constraint*. Do not label the principal Clifford–norm equivalence, the existence of a canonical construction, or the general theory refuted. The chapter reports the main preprint statement with its proof-reading scope and relies for its foundational correspondence on Wood and Dallaporta. NF-VW-REPAIR is only a suggested action-compatible/natural characterization for author review; no globally formulated replacement theorem is claimed here. The underlying \(\mathbf F_4/\mathbf F_2\) automorphism phenomenon is already explicit in Dallaporta and is not new mathematics.

## The dimension on cote 70, scan 116

The posted polyhedron paper's introduction describes the archival problem as imposing ambient dimension greater than three. The supplied French transcription, `70_scan116.tex`, line 8, contains an inserted dimension (3). Those are not equivalent conditions. We have retained both mathematical statements with their actual dimensions: the 25-vertex example is three-dimensional, and the coordinate-simplex example is 77-dimensional. The chapter says that the first answers the currently transcribed dimension-three problem and that the second proves a separate universal result. `READING_FLAGS.tsv` asks for comparison with the scan and makes no silent correction. This is a source-version question, not a defect in the two explicitly stated constructions.

## The affine square in characteristic two

The order summary in cote 78, scan 120, lines 4 and 7 assigns order (p) to the case (n'=1). Scan 117, lines 18–24 explicitly retains the square in characteristic two. Its normalized affine rotation has order four even though the linear degeneration is unipotent of order two. The chapter computes its square as translation by ((1,1)) and retains the exception in the faithful-period theorem. The flag distinguishes a possible mathematical omission from a proven transcription error; only the scan can resolve the editorial part.

## What the independent calculations do and do not establish

The newly authored exact program `code/check_rings.py` reconstructs the nine integral matrix groups, all point/line/plane and full-flag counts, incidence thinness, global flag connectivity, and every vertex and face residue. Its 9,907 equality/noncontainment ideal tests all return the unit ideal. Combined with the unit-ideal argument, this verifies the finite step needed for arbitrary base change. Separately, scalar norm/idempotent checks for odd levels 3 through 61 corroborate the all-odd support formula; they do not prove its unbounded statement. The latter was checked by reading the stabilizer and local norm-count arguments.

No new independent reenumeration of the 78-vertex fold's 24-row quotient graph was performed. The structural fold and coordinate-simplex arguments were read and checked, and the finite table remains source evidence. Earlier reported checks by other model runs, including the source's Claude Opus 5.5 review, are inherited provenance. They have not been relabeled as checks performed by this run.


---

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


---

# Surgery: findings of the present authoring run

No new mathematical theorem is claimed by this chapter. The finite-jet bound, strict support coupling, cubic sewing coefficient, fixed-surface isotopy counterexample, collar counterexample and bounded WKB criticism were already present in the supplied research material.

The present run contributes exposition, source/version reconciliation, explicit proof-reading records and independent recomputation of finite identities. Seventeen checks are reproducible through `code/surgery_checks.py` and recorded in `COMPUTATION_RESULTS.json`; these are verification work rather than new mathematical results. The unequal branch-length numerical example is an illustration of the source construction, not a discovery of a new counterexample.

Editorial corrections include the distinction between the combined full-cap theorem and its finite-jet successor; correct credit to Mondello and Fırat; separate bibliographic identities for the two 2023 Fırat papers; corrected publication metadata; and removal of a potentially misleading description of the unbounded radius domain as a convex body.

The main limits of the account are explicit: cote 67 could not be collated from the supplied archive; no human or proof-assistant certification is claimed; and peripheral field statements retain their source's qualifications and the actual scope of reading.
