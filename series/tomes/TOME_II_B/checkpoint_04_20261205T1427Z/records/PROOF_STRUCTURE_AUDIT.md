# Proof structure and first-chapter audit

Date: 5 December 2026. Worker: GPT-6 Astra Pro, `/root/proof_structure`, inherited effort setting (numeric setting not exposed). This is a structural source reading and dependency audit, not a certificate of the whole tome.

## Recommended first chapter

Begin with correspondences and cycle equivalence. The correspondence section fixes the common variance, cycle degree, twists and trace signs; cycle equivalence then distinguishes rational, algebraic, Albanese, homological and numerical relations. Picard–Albanese follows, supplying the exact integral denominator for inverse correspondences. The finite-relation and Lefschetz units follow these foundations. `CHAPTER_SOURCE_MAP.tsv` gives the full subject map; rows there are planning placements, not completed mathematical coverage.

The inspected book tree contains eight top-level `b_*.tex` mathematical units (60,741 whitespace words combined) and Fourier units. The advertised total of 110 TeX files also counts wrappers, audit/build copies, and subjects assigned to Tome A. It must not be used as a count of Tome B chapters. The two actual paper directories contain 24 Motives manuscripts and 7 Hodge manuscripts. `ours/` has 10 paper keys with multiple versions for two keys.

### First-unit exact source

`draft/HEXAGON_SERIES_II_MOTIVES_2_checkpoint_26_20261205T1021Z/work/book/b_correspondences.tex`; SHA-256 `f26ef080ccd4b6085186ff5cd4d764ebd58d6cdcfa693e35768da71752b565ec`. The fresh digest agrees with the digest named in the inherited correspondence audit. This agreement identifies the audited text; it is not a new proof check.

Associated result map: same directory, `b_correspondences/RESULTS_CITED.tsv` (17 rows). Associated idea map: `b_correspondences/IDEAS.tsv` (6 rows). Inherited audit: `b_correspondences/audit_c/INDEPENDENT_AUDIT_C.md`; 101 row outcomes, 21 independent events and 28 rendered-page outcomes are reported there, with source-reading boundaries stated by its author.

### Correspondence statements for chapter construction

1. **B-COR:category.** Smooth projective graded Chow kernels compose associatively by pull–multiply–push, with diagonal units and compatible cohomological actions. Source locator: The Stacks Project, Correspondences; Tag0FFZ; Lemmas45.3.1–45.3.4.
2. **B-COR:trace-adjoint.** A unital map between finite projective algebras with perfect traces has the unique trace adjoint of degree DB−DA; without perfectness its transpose must lie in the target trace-pairing image. Source locator: Manuscript trace formalism; Frobenius algebras and 2D topological quantum field theories; cote11:027–036; Kock short notes; §2.4.
3. **B-COR:exchange-scope.** A Cartesian square of trace-adjoint algebras need not satisfy push–pull exchange. Source locator: Supplied MPL_11 mathematical notes, diagnostic O04; cote11:031; notes/MPL_11_002-042_unzipped__MPL_11_002-042_notes.md; O04.
4. **B-COR:finite-set-reconstruction.** Under external-product isomorphisms, empty-set normalization, compatible traces and perfect pairings, the finite-set pull/push system is reconstructed from multiplication, unit and trace. Source locator: Frobenius algebras and 2D topological quantum field theories, short version; Kock FS.pdf; §§2.4.1–2.4.12; Theorem3.3.11.
5. **B-COR:partition-scope.** The singleton algebra alone does not determine a finite-set trace system lacking the external-product isomorphism. Source locator: Supplied MPL_11 mathematical notes, diagnostic O03; cote11:038–042; MPL_11 notes; O03.
6. **B-COR:stable-subtheories.** Unital submodule families closed under geometric products and pull/push are equivalently closed under graphs, external products and kernel actions; resolutions generate cycle classes additively under the stated hypothesis. Source locator: Manuscript correspondence formalism; cote11:021–025; stable-family and generator calculation.
7. **B-COR:cech-comparison.** Cech cohomology after passage to covering sieves maps isomorphically to derived cohomology in degrees0,1 and injectively in2, with the stated higher-vanishing refinement. Source locator: SGA4, Expose V; Tome2,LNM270; Corollaries3.3–3.4.
8. **B-COR:acyclicity.** Acyclicity on a chosen generating family is a site-relative condition; intrinsic flasqueness is equivalent to positive Cech vanishing for all epimorphic families. Source locator: SGA4, Expose V; Tome2,LNM270; Proposition4.3; Corollary4.5.
9. **B-COR:module-cohomology.** Cohomology of an A-module agrees with cohomology of its underlying abelian sheaf. Source locator: SGA4, Expose V; Tome2,LNM270; Corollary3.5.
10. **B-COR:acyclic-direct-image.** A geometric direct image preserves flasque objects and preserves relative acyclicity when inverse image carries the chosen target generators into the source generators. Source locator: SGA4, Expose V; Tome2,LNM270; Proposition4.9.
11. **B-COR:abelian-exterior.** For an abelian variety over an algebraically closed field and ℓ invertible, integral ℓ-adic cohomology is the exterior algebra of the dual Tate module. Source locator: Abelian varieties, version2.00; Milne2008; Theorem12.1 and Lemma12.2,pp55–56.
12. **B-COR:abelian-push.** For f:A(g)→B(h), pushforward on H^i identifies with exterior power Λ^(2g−i)Vf after the common twist−g. Source locator: Manuscript abelian correspondence calculation; Abelian varieties; cote14:078–085; Milne2008; Theorem12.1 and trace duality.
13. **B-COR:tate-faithfulness.** Hom(A,B)⊗Zℓ injects into Hom(TℓA,TℓB), so a rational graph Tate subspace determines an abelian homomorphism. Source locator: Abelian varieties, version2.00; Milne2008; Theorem10.15; Lemma10.16,pp49–50.
14. **B-COR:rational-image-scope.** A nonzero pushed fundamental class identifies the rational Tate image, but not an integral image lattice; an ℓ-index does not determine the prime-to-ℓ degree. Source locator: Manuscript abelian correspondence calculation; cote14:081,083,085,087–089; pushed-unit and exterior recognition calculation.
15. **B-COR:mixed-divisors.** NS(A×B) modulo the two factor NS groups identifies with Hom(A,B∨); divisor maps are self-dual, while their degree-one Tate forms are alternating. Source locator: Abelian varieties; manuscript divisor correspondences; Mumford1974; Milne2008; cote14:076,087; Mumford§§8,13; Milne Corollary10.18 and Proposition13.2.
16. **B-COR:seed-extension.** With even A′ and arbitrary seeds, or graded A′ and homogeneous seeds for graded closure, the stable extension is the additive span of A′ and A′-kernel operations on finite seed tuples. Source locator: Manuscript correspondence formalism; cote11:023–025; explicit stable-extension construction.
17. **B-COR:finite-structural-closure.** Permutation-stable unital subalgebras on X^n closed under coordinate projection pull/push and repeated-coordinate pushforward are closed under every finite-set structural pull/push and form the corresponding stable kernel subcategory. Source locator: Manuscript correspondence formalism; cote11:040; equivalent structural and kernel closure conditions.

Only one theorem-style proposition environment occurs in this source: `prop:b-cor-category`. The other substantive statements occur in prose and examples and still require explicit inventory destinations and, when ours, complete proofs in the new tome. The labeled examples are `ex:b-cor-graphs`, `ex:b-cor-gauge`, `ex:b-cor-dual-numbers`, `ex:b-cor-site-acyclicity`, and `ex:b-cor-multiplication`.

### Exact manuscript placements for first unit

- `IIB-C01`: 11:003–013; Construct graded correspondence kernels, their associative middle-factor composition, diagonal units, graph actions and degree shifts; identify the specific exchange and projection identities needed.
- `IIB-C02`: 11:015–025; Derive transpose signs and characterize stable families through graphs, external products and kernel actions; construct the seed-generated stable extension under explicit even-kernel or homogeneous-seed hypotheses; retain additive closure and disjoint variables; distinguish the unfinished monoid/parity-involution proposal from a theorem.
- `IIB-C03`: 11:027–036; Recover pushforward from perfect traces, state the image condition without perfectness, derive degree, projection and ordinary-trace tensor signs, and show that abstract Cartesianity does not force exchange.
- `IIB-C04`: 11:038–048; Reconstruct the special system on all finite sets from a perfect trace algebra, prove the elementary-coordinate closure criterion, distinguish Kunneth specialness from μδ=id, and separate identities of actions from identities of cycle kernels.
- `IIB-C17`: 14:076,078,080–081,083,085,087,089,091; Recover abelian cohomology and proper pushforward from Tate exterior powers; prove rational graph recognition while distinguishing integral lattices, divisor self-duality, mixed Poincare classes and the two products.
- `IIB-C17-SGA4`: 14:077,079,082,084,086,088,090; Explain Cech-to-derived comparison, basis-relative versus intrinsic acyclicity, module/abelian-sheaf comparison, and the precise direct-image covering/intersection conditions.

### Cycle-equivalence next unit: statement-only exposure

`b_cycle_equivalence.tex` has not been opened as prose by this worker. A structural regular-expression pass displayed only section headings and theorem/example labels. The 39 statements and inherited statuses in its `RESULTS_CITED.tsv` were read. The first two records additionally exposed their one-sentence key-step descriptions (correspondence ideal endpoints and square-zero products). The cylinder and sixfold proofs, their key-step fields, and the independent cycle audit were not opened. The short `POST_AUDIT_STATUS.md` reports a bounded inherited pass; it is not a proof reading by this worker.

Key statement destinations that can be dispatched for statement-based work:

- `B-CE:torsion-kernel` / `lem:bce-torsion-kernel`: For ell invertible in k, Bloch’s torsion map kills N^i(X) intersect CH^i(X)[ell-infinity]. Locator: SA06 E.3e; Bloch1979; Specializing the parameter kernel.
- `B-CE:integral-cylinder` / `thm:bce-cylinder`: If the actual integral point-family map u_Z:A(k)→P^i(X) is zero, its transpose H^(2n−2i+1)(X,Z_ell(n−i))→H1(A,Z_ell) is zero for ell invertible in k. Locator: 14/038–039; SA06 E.3b,e; Integral family vanishing.
- `B-CE:rationalized-premise` / `example after thm:bce-cylinder`: The same implication is false if its premise is replaced by the rationalization of the point map. Locator: SA06 E.3f;14/038–039 comparison; Finite-field diagonal.
- `E:RESEARCH_SA06:E.3u` / `thm:bce-sixfold`: The specified degree14 quadric fivefold Y times E has a codimension4 elliptic family with zero integral ordinary cohomology class and nonzero rational map to P^4. Locator: SA06 E.3u; Friedlander2000 Theorem3.4; Walker2007 Theorem6.2; A whole-family converse counterexample.

## Normalizations that must be fixed before amalgamation

- In the correspondence unit, `Corr^r(X,Y)=CH^{dim X+r}(X×Y)_Q`. A forward graph has degree `dim Y−dim X`; its transpose has degree zero and acts contravariantly. The graph convention in a cited source may be the transpose of this one.
- The unit pairs `a` with the functional `x ↦ κ(xa)`. Reversing this order changes odd-degree signs. For homogeneous kernels, transpose composition and trace adjunction have separate Koszul factors; even cycle kernels do not justify suppressing signs for arbitrary cohomological kernels.
- The finite-set system requires external-product isomorphisms and empty-set normalization; knowing the singleton algebra alone does not supply these hypotheses. Manuscript “specialness” is not the Frobenius-algebra identity `μδ=id`.
- The stable extension of seed classes is proved for even kernels with arbitrary seeds, or graded kernels with homogeneous seeds and graded closure. Arbitrary inhomogeneous seeds cannot silently be replaced by components when claiming minimal ungraded closure.
- Integral family maps into Albanese quotients and their rationalizations have different kernels. Prime-to-characteristic torsion must be retained for the cylinder implication. Divisibility of an abelian point group does not furnish division endomorphisms.
- Integral first-projector indices, minimal curve-class indices and polarization degrees are distinct quantities. Odd-prime lower bounds in the inspected source dossier have a separate dependency from the corrected prime-two argument.
- Relative Fourier transforms require their chosen dualizing/Todd normalization. The degree of the top divided Poincare power is `(-1)^g`, not universally `+1`.

## High-risk inherited diagnoses requiring fresh checks

### H1. Current odd-prime Jacobian dependency

Exact source record: `draft/HEXAGON_SERIES_II_MOTIVES_2_checkpoint_26_20261205T1021Z/work/NEW_FINDINGS_B_JACOBIAN_SOURCE_CHECKS.md`, item 3. It reports that EGFS arXiv:2507.15704v4 replaces an invalid older commutativity argument by relative integral homology and proves the prime-two obstruction, while the odd-prime comparison is deferred. The attached Engel–Schreieder 2606.31894v1 and sixfold 2512.04902v1 allegedly still invoke the older implication. The stated safe result at that reading scope is an index in `{2,6}` for the very general sixfold, using the classical upper bound 6 and revised lower bound 2. Exact equality 6 is conditional on the additional geometric comparison. This is a proof-dependency diagnosis, not a counterexample to the claimed theorem. Fresh original-source comparison is required before accepting the scope.

### H2. Real multiplication and order enlargement

Same record, item 1, refers to Seveso (2012), Appendix Lemma A.10, pp. 37–38, with real-multiplication setup p. 28. Its concrete obstruction is `A=E²`, `End(E)=Z`, `F=Q(sqrt(2))`, `O=Z[2sqrt(2)]`, and action matrix `T=[[0,8],[1,0]]`. The full-order saturation of the period lattice has index 4. Every compatible order-enlarging isogeny therefore has degree divisible by 4, contrary to a prime-to-2 conclusion. The polarization matrix `[[1,1],[1,8]]` is positive, intertwines the action with its transpose and has determinant 7. The record distinguishes this from the full-order polarization theorem A.11. The fresh task is to verify the lattice index and check the exact printed A.10 scope. The general correction was already in the supplied JAC v4; do not claim new discovery.

### H3. Wild tangent splitting after a blow-up

Exact record: `work/NEW_FINDINGS_LEFSCHETZ_ROOT.md`, NF-BL-01. Claimed source: Biswas–Hogadi arXiv:1311.6086v1, Proposition 3.1, Case (1), pp. 9–10. In characteristic 2 the involution `(x,y,z)↦(x+y,y,z+x²+xy)` has tangent module `J2⊕1`; blowing up at the invariant x-line yields local action `(u,v,w)↦(u(1+v),v/(1+v),w/(1+v)+u)` and tangent module again `J2⊕1`. This refutes the asserted intermediate splitting in the diagnosed argument, not the general existence theorem or Hilbert-scheme corollary. A separate Hilbert-square descent repair is documented at `b_lefschetz_algebras/audit_root/HILBERT_SQUARE_REPAIR.md` and was not opened by this worker.

### H4. The moment error exponent

Same record, NF-BL-02: Katz (2004), *Larsen’s alternative, moments, and the monodromy of Lefschetz pencils*, First Variant Lemma 2.1.5, pp. 540–541. It gives the constant sheaf `Q_l(-1)` of weight 2 over `A1` with error `φ(E,x)=Q` as a counterexample to an error bound `C Q^(w−1/2)`: the normalized second moment becomes 4 instead of 1. Sufficient error is `C Q^((w−1)/2)`. This is a bounded exponent correction, not a refutation of orthogonal recognition. Recompute from the definitions and open the exact printed page before using.

### H5. CM Hom target

Exact record: `work/NEW_FINDINGS_CM_INPUTS.md`. Liu, arXiv:2102.11518v2, Theorem 4.18 proof, author pp. 32–33: pullback from `Hom(A_infinity,A_mu)` should have cohomological target `H^1(A_infinity)`. The inherited record says two displays instead print `H^1(A_mu)`. This is a target correction, not a theorem refutation. No claim is made about a different journal version.

## First actionable proof gate

After the correspondence conventions and elementary counterexamples, dispatch `thm:bce-cylinder` from its complete statement and definitions, without giving the inherited proof or key-step record to the independent worker. The decisive point is that Bloch’s prime-to-characteristic torsion cycle map kills the part of `N^i` that is torsion; that assertion must not be inferred merely from the definition of `N^i` as a sum of correspondence images. A torsion element in a sum need not be a sum of torsion elements in the individual images. The theorem may have a valid argument in the supplied proof; this structural observation identifies where a fresh derivation must do actual work. This worker has not read that argument and has not found a mathematical gap in it.

A known-answer control is `k=Fbar_p`, `X=A=E`, and the normalized diagonal correspondence: rationalized point groups vanish, whereas the ℓ-adic Tate/cylinder map is nonzero. Any proof that replaces the integral zero-family hypothesis by a rationalized one must fail this control. This is an independently recognizable test derived from the statement, not an assertion that the source makes that error.

## Coverage and exposure limits

Read fully for this structural task: recent-results introductory dossier; task prompt (reopened its middle separately); listed NEW_FINDINGS records; complete inherited correspondence audit; the first 150 lines and theorem/example extracts of the correspondence text; correspondence and cycle result-statement registers; cycle post-audit status. The broad outline was inspected in sections and its headings; it was not read in full because a large initial output was truncated. Whole-file metadata and regex counts do not count as text reading.

The first library-unit and first Stacks-integration record were displayed, including proofs, only as schema examples. They concern finite-field divisor reduction and the Artinian socle-pair matrix lemma, respectively. This worker is therefore not blind for those statements. No volume manuscript proof or cycle-equivalence proof was opened. Main mathematical scope decisions above are source diagnoses or planning decisions until the original statements and their decisive steps are rechecked in this run.
