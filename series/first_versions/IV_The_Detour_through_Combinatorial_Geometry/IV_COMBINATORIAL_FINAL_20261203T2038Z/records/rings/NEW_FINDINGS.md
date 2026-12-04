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
