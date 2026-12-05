# Recent-source audit for Tome II, B

Date: 5 December 2026 (Europe/Berlin).
Worker: GPT-6 Astra (OpenAI), ChatGPT Pro mode, `TOME_II_B/recent_sources`. The runtime does not expose a separate numeric effort value; none is invented. This is a source and scope audit, with one explicit arithmetic check. It is not a local replay of an external Lean development or a complete reproof of the cited external theorems.

## Findings that change the tome

1. The supplied RH and Dirichlet-GRH theorem is supported by opened primary material and independently reported formal verification. Its scope is all positive moduli and all Dirichlet characters, including imprimitive ones. Retain the pole exception at the principal character and `s=1`. Do not extend the conclusion to all Hecke, Artin or automorphic L-functions. The five public formal statements were compared directly with the supplied `Statements.lean` and `Main.lean`. The fetched Alpöge PDF is byte-identical to the attached PDF: SHA-256 `3fc97784b71ddd44ff8aa0a177e99622a1c61b13cfa843a0989ee4a7a0cfeb8d`.
2. Axiom Math's currently opened primary repository still declares **three** external literature axioms, not two. Its conclusions concern totally real and CM fields, norm-composed Dirichlet characters, and uniform-sign finite-order characters over totally real fields. The entire function used removes the principal pole; it is not the gamma completion. The paper may be cited with this exact dependency boundary. This worker has not run its Lean proof.
3. Milne's survey in the attachment is superseded by the frozen `hexagon:2611.00244v3`, dated 4 December 2026, and the author's live PDF, dated 5 December. These are different source versions. The frozen PDF has SHA-256 `3256d932fcfa6c0495bdf39b88fcd6e15c9bda9c2b80b4d9bbbd6a81017c36a9`; the live PDF freshly fetched at 11:52:45 UTC has SHA-256 `48ec29354695e1188bb16efbe10065dd132228709f7d80851e9b8c1a96de07b7`. Keep exact versions in citations.
4. The literal formula in the **frozen 4 December Hexagon v3**, §3.7, p. 9, lacks its codimension sign under ordinary cycle-intersection conventions. The **live 5 December author PDF already has the correct (-1)^r and the explicit range 0≤r≤g/2**. Fresh downloads and visual page-9 inspections confirmed both facts. The correction below is confined to the frozen formula and the attached older source; it is not a correction to the current live PDF or a refutation of Theorem 3.6.
5. The proof of the CM Hodge conjecture by van Hoften and Sempliner, Theorem I, p. 1, and its consequences on pp. 1–2 are available in the attached and opened primary source. The implication to the full Tate conjecture for abelian varieties over finite fields and the Hodge standard conjecture must be treated at their stated scopes. The publication-version locator for Milne's 2002 implication is Theorem 3.3, pp. 607–608, with Corollary 3.4 and Remark 3.5 on p. 608 for good Weil theories. The cited number “4.6” in van Hoften–Sempliner §1.1.2 does not match the opened published version.
6. A newer field preprint, Liu's `hexagon:2612.00362v1` (3 December; 177 pages), extends the supplied Alien Hodge Motives material. Its main statement pages and limitation section have been opened. This audit records its claims and exact locators; its proofs have not been independently checked here. In particular, its formal finite cores must not be described as a formalization of all its geometric inputs.

## 1. RH and Dirichlet GRH: exact scope and verification

We opened Alpöge's announcement; the two public repositories; Andrew Sutherland's MIT verification pages for the original and shorter developments; and Michael Rubinstein's Waterloo verification/exposition page. The MIT and Waterloo pages report completed kernel replay, axiom checks and matching against independently stated challenge theorems. Those are attributable external check reports, distinct from any check by this run. The two shorter editions use Lean 4.35.0 and Mathlib commit `56a00585`; the supplied readable source is present but no Lean binary is installed in this runtime.

Sutherland's shorter-proof page pins repository commit `72fead102f663d5c7a407964a13dc0cf9d977207`. It reports a completed paranoid-comparator run for both editions on the larger machine and for the compact edition on a second machine. The readable edition's second run was stopped for insufficient memory and has no verdict; the associated terminated-process message must not be reported as a mathematical rejection. The same page compares the top-level theorem definitions with the original development but explicitly does not claim a formal equivalence between the two underlying Mathlib versions. Both the positive checks and these limitations are part of the source record.

The usable mathematical statements are:

- For every Dirichlet character χ modulo N≥1, `L(s,χ)≠0` if `Re(s)>1/2`, with the principal pole excluded.
- If `0<Re(s)<1` and `L(s,χ)=0`, then `Re(s)=1/2`.
- For ζ the formal statement also excludes `s=1`, because Lean represents functions by total terms; the analytic statement concerns the meromorphic function away from its pole.
- The primitive-character assertion is a special case, not a restriction on the preceding theorem.

Finite Euler factors for an imprimitive character introduce possible zeros only on `Re(s)=0`; they do not justify adding a statement about that boundary to the theorem. Abelian Dedekind zeta functions are covered by factorization into Dirichlet L-functions. The totally real/CM extension has a separately recorded literature-input boundary.

Rubinstein explicitly distinguishes exposition from proof: his 45-page outline does not prove its three main formal inputs, and his earlier long guide reduces the key inequality to further inputs. Neither should be cited as a self-contained written proof of the full RH theorem. The underlying formal theorem, rather than an expository outline, is the imported result.

## 2. Axiom Math's extension

The primary repository and supplied formal endpoint agree on the following named results:

| Formal endpoint | Scope |
| --- | --- |
| `LiteratureERH.totallyReal_normTwist` | Norm pullback of a Dirichlet character to a totally real field; nonvanishing right of 1/2. |
| `LiteratureERH.totallyReal_poleRemovedZeta` | Pole-removed Dedekind zeta for a totally real field. |
| `LiteratureERH.totallyReal_uniformSign` | A totally even or totally odd finite-order narrow ray-class character over a totally real field. |
| `LiteratureERH.cm_normTwist` | Norm pullback of a Dirichlet character to a CM field. |
| `LiteratureERH.cm_poleRemovedZeta` | Pole-removed Dedekind zeta for a CM field. |
| `LiteratureERH.centralConj_normTwist` and `centralConj_poleRemovedZeta` | A number field with embedding-independent complex conjugation; this reduces to the totally real or CM cases. |

The three named assumptions are `External.averagedColmez`, `External.dasguptaKakde`, and `External.dkswDyadicUnits`. The published first two sources were opened at their theorem statements: Yuan–Zhang (2018), Theorem 1.1, p. 535; Dasgupta–Kakde (2023), Theorem 1.3, p. 294, equation (6). The Yuan–Zhang erratum (2023), pp. 867–878, repairs an intermediate Theorem 2.7 by replacing it with a weaker statement sufficient for the main results; it must accompany the original citation. The precise averaged formula assumed here remains Theorem 1.1. For Dasgupta–Kakde, the currently served PDF has published page 294 where the supplied source documentation cites page 6 of the earlier authors' PDF; the theorem number and equation number agree. The minus part of the full contragredient Pontryagin dual, the coefficient ring with 2 inverted, and the sharp involution are essential to that theorem. The source explicitly warns that the corresponding assertion about the primal class group is false in general.

The third repository reference pins arXiv:2310.16399v1, Theorem 1.1, printed p. 4, equation (3), with its hypotheses on pp. 3–4. The search tool initially failed to open that exact PDF. A later direct retrieval succeeded, and the exact 56-page v1 was read at those locators; its SHA-256 is `e32514db92247fb0a9b4e3fa120161df4ceaf88f5b1339144f26f996662cb6b0`. This closes the retrieval failure without substituting the current 129-page authors' version. The theorem requires a totally real base F, a finite abelian CM extension H/F, disjoint finite place sets S,T, inclusion of the infinite and ramified places in S, the stated Deligne–Ribet smoothing condition on T, and a prime outside S∪T that splits completely in H. Its unit conclusion includes absolute values at all places away from that prime, including complex places; the character identity with the inverse-translated chosen prime; and congruences at T. These clauses agree with the source dictionary in the supplied `external.lean`. The dictionary specializes S to the infinite places and primes above 2, T to one sufficiently large-residue-characteristic prime, and the extension to a dyadic cyclotomic CM layer. Whether every formal adapter discharges those hypotheses correctly remains a proof-verification question, not a consequence of this source match; those adapters were not replayed here.

A secondary verification index described two external axioms. The opened primary repository contradicts that summary and takes precedence for the current audit. Its README and public theorem dependencies describe three. The proposition about a principal character uses analytic continuation at the removed pole; its value at one is not obtained by naive evaluation of the product of two undefined quantities.

## 3. The versioned Hodge and standard-conjecture sources

The fixed version of Milne's current survey has the following locators:

| Result | Locator in `hexagon:2611.00244v3` |
| --- | --- |
| Rationality for reductions of absolute Hodge classes paired with complementary Lefschetz classes | Theorem 1.5, p. 2; the exact proposed rationality statement is §1.3. |
| Rational Hodge conjecture for CM abelian varieties | Theorem 2.1, p. 5. |
| Full Tate conjecture for abelian varieties over finite fields | Theorem 3.1, p. 7; footnote 14, p. 9 distinguishes the sketched surjectivity argument from the additional ingredient for the full form. |
| Hodge standard conjecture for abelian varieties | Theorem 3.6, p. 9; the explicit form in the frozen v3 §3.7 requires the sign correction below. The live 5 December PDF already corrects it. |

The CM Hodge theorem's source is van Hoften–Sempliner, Theorem I, p. 1. Its explanation identifies codimension-two reduction, Picard modular surfaces and the nonvanishing theorem 4.0.2 (p. 12) as central inputs. Opening those statements is a source match, not a new verification of all their proofs. No local formalization claim is made. The rationality preprint's PDF is attributed to ChatGPT and Claude; the repository page identifies Keerthi Madapusi as depositor. Keep those roles distinct.

The traditional implication source is Milne (2002), Theorem 3.3(a),(b), printed pp. 607–608. Numerical and ℓ-adic homological equivalence agree for abelian varieties once CM Hodge is available; positivity follows for ℓ-adic theory and then for a good Weil theory as in Corollary 3.4/Remark 3.5. “Good” means agreement of numerical and homological equivalence on the relevant class of varieties; it is an actual condition, not an adjective to omit.

## 4. Formula correction: the primitive intersection sign

**Source.** Milne, frozen `hexagon:2611.00244v3`, dated 4 December, §3.7, p. 9; the same formula appears in the supplied v2 TeX, lines 689–694. The frozen PDF page was visually inspected, so this is not an OCR inference. The source defines L as the Lefschetz operator of a smooth hyperplane section. Earlier §§1.2–1.3 use ordinary intersection and degree. We found no convention that absorbs a codimension sign into either operation.

**Version resolution, 5 December at 11:52 UTC.** The main worker observed the correct sign in the live author PDF. Direct re-retrieval of both URLs showed that the frozen v3 bytes are unchanged from this audit's earlier download, whereas the live PDF is a different, 5 December version. Both local page-9 renders were independently inspected: frozen v3 has the unsigned formula; the live PDF has (-1)^r and 0≤r≤g/2. The live server reported `Last-Modified: Sat, 05 Dec 2026 01:40:57 GMT`. This establishes a difference between two URLs/versions, not a change to the live URL during this run. There is no earlier locally hashed live PDF against which such an in-run change could be proved. The exact renewed receipts are recorded in `records/MILNE_HTS_VERSION_RECEIPTS.json`.

**Printed mathematical content.** The signless form `deg(L^(g−2r)ab)` is said to be positive definite on `P^r(A)=ker(L^(g−2r+1))`.

**Counterexample.** Work over C. Let E be an elliptic curve, A=E×E, and let F₁=E×{0} and F₂={0}×E. A nontrivial translation of either fiber is disjoint from it, while the two different fibers meet transversely in one point. Hence `F₁²=F₂²=0` and `deg(F₁F₂)=1`. Take the ample class `L=3(F₁+F₂)`, which comes from the external tensor product of degree-three very ample line bundles and therefore has smooth hyperplane sections. The nonzero divisor class `D=F₁−F₂` satisfies `LD=0` and `deg(D²)=−2`. Since g=2 and r=1, D is primitive and the displayed signless form has negative value on it. The corrected value is 2.

**Correct normalization.** Let g=dim A and let r be a nonnegative integer with g≥2r. In the rational space of algebraic classes in the chosen cohomology theory, define

`P_L^r(A)=ker(L^(g−2r+1): A^r(A) → A^(g−r+1)(A))`.

The Hodge-type form whose positive definiteness is asserted on this space is

`q_L^r(a,b)=(-1)^r deg(L^(g−2r)ab)`.

This is the normalization already printed in Milne (2002), §3, p. 605, and his introduction, p. 600. We credit that established definition. The correction does not change Theorem 3.6 or supply a new proof of its general positivity assertion. It refutes the literal signless formula under the conventions explicitly fixed above.

**Arithmetic check.** `code/recent_source_sign_test.py` calculates the fiber subring using an exterior-algebra multiplication and, separately, its intersection matrix. For all 49 choices `1≤a,b≤7`, `L=aF₁+bF₂` and `D=aF₁−bF₂` satisfy `LD=0`, `D²=−2ab`, and the corrected pairing is positive. The control asserting positivity without the sign fails in every case. The ample class itself gives `L²=2ab>0`, confirming that the sign change belongs to the primitive codimension-one form rather than to every intersection pairing. Output: `records/RECENT_SOURCE_SIGN_TEST.json`.

The main worker has been asked to arrange an independent same-model derivation from the mathematical statement alone. This report does not count that check before it is returned. A subsequent targeted reading found the same E×E diagnostic already in the supplied checkpoint at `work/research_reader_5/2611.00244_sign_diagnostic.md`, explicitly concerning v2 and disclaiming novelty. That earlier note's statement about its then-current author PDF is historical; it does not describe the freshly retrieved 5 December live PDF. This run rechecks the supplied diagnostic and compares source versions. No novelty or priority claim is attached to it.

## 5. Newer field claim for the next subject audit

Liu's *Alien Hodge Motives IV*, v1, has main statements on pp. 9–12. Theorem A (spectral transfer) is proved as Theorem 8.4, p. 40; cubic fourfolds are Theorem B (p. 9), with proof in §18.3, p. 68; Fano complete intersection fourfolds with smooth line schemes of the expected dimension are Theorem C (p. 10), proved as Theorem 22.14, p. 84; almost all reductions of rationally connected fourfolds are Theorem D (p. 10), proved as Theorem 24.4, p. 89. These are reported claims awaiting this tome's relevant reading and source checks, not locally certified conclusions.

Theorem E(ii), p. 11, retains the abelian Hodge-type theorem as a hypothesis; Theorem G, p. 12, has determinant and algebraicity hypotheses. Section 1.8, p. 17, explicitly distinguishes the finite formal cores from imported geometry and excludes a proof for general varieties. Section 16.3, pp. 60–61, discusses a separate transfer statement of Milne (2020), Proposition 4.2, whose general proof the author could not reconstruct; this is not the sign correction above and is not adopted as a refutation here.

The 4 December order-three fourfold preprint `2612.00468v1` was also found in the current search. It is already present in `our_papers/public/2612.00468v1/` and is cited by the supplied Hodge-series volume. It therefore is not a newly added obligation merely because it was rediscovered online.

## 6. Source handling and remaining limits

Fetched source bytes and PDF text extractions remain outside the deliverable folder in `source_cache_recent/`; none is copied into a checkpoint. The companion TSV records hashes, exact locators, scope and verification level. Web results were gathered on 5 December with explicit recent-date queries. Search-engine results alone were not used to certify a theorem.

The audit does not establish that no further December source exists. It checks the specified main developments and records one newer relevant field preprint. No external messages were sent to authors. No statement in this file authorizes replacing the tome's individual proof checks with literature searches.
