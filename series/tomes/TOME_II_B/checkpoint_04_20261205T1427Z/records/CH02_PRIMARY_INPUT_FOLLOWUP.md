# Chapter 2: exact primary inputs for the sixteen statement families

Date: 5 December 2026. Worker: `/root/inventory`, GPT-6 Astra Pro, inherited setting; no separately exposed reasoning-effort value. This is a source-reading and bibliographic audit. The worker had already read the inherited chapter, so none of this record is presented as a statement-first derivation. No master inventory, check-event ledger, chapter, or root bibliography was edited by this task.

## Deliverables and current scope

The expanded `CH02_CLASSICAL_SOURCES.tsv` contains **54 source records**: the previous 37 plus 17 follow-up records. These are source-reading records, not 54 mathematical validations. `CH02_SIXTEEN_FAMILY_SOURCE_BRIDGES.tsv` maps each of the **sixteen complete chapter statement families** to its exact classical inputs, remaining direct deductions, and limits. It does not merge them with the thirteen stronger statements in the available `albanese_parameters` paper.

`CH02_REFERENCES_PROPOSED.bib` and `CH02_LITERATURE_PROPOSED.tsv` contain **25 proposed entries each**, including the directly matched ACMV 2019 ordinary-parameter theorem. They are separate fragments for the root's integration. All downloaded PDFs, HTML pages and text extractions remain in `tmp_sources/`, outside the deliverable tree. The supplied primary TeX remains in `source/`. The reproducible metadata builder is `code/build_ch02_primary_followup.py`; its execution is not a mathematical check.

The most consequential new inputs are the complete local reading of Bloch's complex torsion comparison, the exact FGA boundedness/Quot statements with their published erratum, the ordinary algebraic-equivalence parameter theorem, and the intended original Bloch 1984 Fermat-quartic article. The previously opened regular-representative, two-quadric, Walker, Friedlander and Nagel scopes remain available with their original limits.

## 1. Bloch's torsion cycle map: the actual target and both required routes

### The distinct statements

For a smooth projective variety over an algebraically closed field and a prime different from its characteristic, Bloch's map has domain the prime-primary torsion in Chow and target torsion-coefficient étale cohomology. Proposition 3.5 supplies correspondence compatibility, Proposition 3.8 supplies specialization compatibility, and Proposition 3.9 compares the zero-cycle map with the torsion Albanese map. The proved prime-to-characteristic Albanese isomorphism is **Theorem 4.2**, not the preceding announced Theorem 4.1. Exact locators are pp.115, 117–119 of Bloch (1979). The existing table records which statements and local proofs were read; this worker has not read the entire remaining proof of Theorem 4.2 on pp.120–126.

The special-fibre cohomological arrow in Proposition 3.8 is explicitly an **isomorphism with \(\mathbf Q_\ell/\mathbf Z_\ell\) coefficients**. It is not merely a comparison at one finite coefficient level. In the uniform proof, the finite sum defining the relation, the Albanese-kernel conditions, and its annihilating rational-equivalence witness must all spread together. There is no reason for the separate generators of the relation subgroup to be torsion before specialization.

### Freshly read characteristic-zero comparison

Printed pp.116–117, including the complete local proof of **Proposition 3.7**, were freshly inspected as images. Bloch first fixes the subgroup of prime-primary torsion cycles with zero **integral** homology class. On that subgroup, the map induced by classical Abel–Jacobi agrees with his torsion cycle map after the coefficient identification determined by the compatible roots \(\exp(2\pi i/\ell^\nu)\).

The relevant torus is formed from the integral lattice in odd real cohomology. Its prime-primary torsion must be distinguished from the entire torsion-coefficient cohomology group. To express that distinction without suppressing torsion, put

\[
M=H^{2i-1}(X,\mathbf Z_\ell(i)),\qquad
M_{\mathrm{free}}=M/M_{\mathrm{tors}}.
\]

The coefficient exact sequence gives

\[
0\longrightarrow M_{\mathrm{free}}\otimes_{\mathbf Z_\ell}
  \mathbf Q_\ell/\mathbf Z_\ell
\longrightarrow H^{2i-1}(X,\mathbf Q_\ell/\mathbf Z_\ell(i))
\longrightarrow H^{2i}(X,\mathbf Z_\ell(i))[\ell^\infty]
\longrightarrow0.
\]

The left subgroup is the part relevant to the torsion of the full intermediate Jacobian under the chosen comparison. On algebraically trivial cycles the Abel–Jacobi image lies in its algebraic part \(J_a^i\), which can be a proper subvariety of the full intermediate Jacobian. Neither inclusion should be silently replaced by equality.

The characteristic-zero argument is a separate route: ordinary Abel–Jacobi is correspondence-compatible and is the Albanese map in degree zero, so it kills the relation generators arising from parameter Albanese kernels. The whole relation subgroup therefore has zero Abel–Jacobi image. Proposition 3.7 applies to a torsion element of that subgroup. The opened Walker (2007) passages supporting the comparison are Proposition 5.4 and Example 5.5, p.928, together with the correspondence statement in Theorem 5.7, pp.930–931. This is a route through Abel–Jacobi functoriality; it does not apply the torsion cycle map separately to nontorsion generators.

For an arbitrary algebraically closed characteristic-zero field, descend the finite data to a finitely generated field and embed that field in \(\mathbf C\), with the required comparison under extension. Do not assume that the entire original algebraically closed field embeds in \(\mathbf C\).

**Both routes are required by the current task.** The initial source map called the complex branch optional because the specialization proof could establish the needed conclusion uniformly. That editorial choice is now superseded, while its chronology remains disclosed in the source row. The chapter must retain both the characteristic-zero Abel–Jacobi method and uniform specialization.

### Finite fields and the integral conclusion

Charles and Poonen (2016), corrected author version dated 3 May 2017, Theorem 1.8 and Corollary 1.9, author p.4, give a geometrically irreducible curve through finite support. They do not promise a smooth embedded curve in this particular statement. Normalize the projective curve over the finite, hence perfect, field; after passage to the algebraic closure, support points lift with degree one. The Jacobian points involved lie over finite fields and are torsion. This proves that degree-zero Chow classes on a smooth connected projective variety over \(\overline{\mathbf F}_p\) are torsion. It is a deduction from these inputs, not a quoted general finite-field numerical-equivalence theorem.

Combine that deduction with the prime-to-characteristic Albanese theorem for the specialized parameter-kernel classes. After Tate modules, the target of the Bloch map is integral cohomology **modulo torsion**. The final complementary transpose is nevertheless zero integrally because its target \(H^1(A,\mathbf Z_\ell)\) is torsion-free. No assertion that every odd integral cohomology group is torsion-free is needed.

SGA 4, Exposé XV, Theorem 2.1, source p.192, and Exposé XVI, Theorem 2.1, source p.213, give the smooth/local-acyclic and proper-base-change ingredients for finite locally constant constructible coefficients. Apply these to the compatible finite constant or Tate-twist systems. The supplied text of XVI, Corollary 2.2 has a wider wording problem; the theorem with its explicit hypotheses is the cited input. No original SGA scan is claimed as read.

## 2. Walker's full morphic target and the finite Jacobian quotient

The current source receipts identify four different inputs rather than treating “Walker” as one unrestricted theorem:

| Input | Exact primary locator | Scope used |
|---|---|---|
| Inductive mixed Hodge structures and their Jacobians | Definition 3.1, Proposition 3.3 and following exact sequence, pp.915–917 | Countable underlying group; strict filtrations; Jacobian quotient; right exactness |
| Lawson realization and weights | Theorem 4.22, pp.925–926 | The weights of \(L_rH_{2r+1}\) are in \([-1,0]\); stated push/pull and correspondence compatibility |
| Morphic Abel–Jacobi | Definition 5.2, Theorem 5.3, p.927; Proposition 5.4 and Example 5.5, p.928; Theorem 5.7, pp.930–931 | Cycle surjectivity, descent through rational equivalence, all Chow-correspondence functoriality for smooth projective varieties, zero-cycle Albanese normalization |
| Finite coniveau and ordinary algebraic Jacobians | Factorization after Theorem 5.7, pp.931–932; Corollary 5.9 and Remark 5.10, p.932 | Surjections through the coniveau Jacobian and then \(J_a\); only the last arrow is the finite isogeny used here |

The Lawson IMHS already incorporates Walker's normalization. Adding a further Tate twist changes the object and is not supported. The full morphic Jacobian need not be a finite-dimensional abelian variety. Descent through the newly defined \(N\), the general-family criterion, and the nontorsion consequence are direct deductions from these inputs. They are not literal statements of Theorem 5.7. The earlier saved independent sixfold argument proves its fixed elliptic case; the later general-family comparison has its own disclosed chronology.

Printed p.931 calls the relevant Jacobian functor “left-exact” while using its preservation of surjections. Printed p.917 explicitly states the correct **right exactness**, deduced from the six-term Ext sequence. The rendered p.931 was checked. This is a local wording slip, and the source itself contains the correct justification. The REPORT-ready receipt is `CH02_SOURCE_ERROR_RECEIPTS.md`.

The sixfold bibliography reuses the named worker's already opened exact sources: Friedlander (2000), Theorem 3.4, p.1082 and the proof with Proposition 5.1, pp.1093–1097; Walker (2007), Theorems 6.1–6.2, pp.933–934; Nagel (2004), Theorem 5.11, author p.35. The degree and specified-point conclusions remain separate applications with their own records. Walker's reference to Friedlander 4.5 is misnumbered for the existence assertion. Nagel's 2002 statement must be read with the \(c\le n\) restriction explicitly restored in the 2004 version.

## 3. Ordinary parameter spaces and regular representatives are known inputs

The directly matched ACMV 2019 author PDF gives the ordinary integral Chow parameter theorem over perfect fields in **Theorem 1, p.1 / Proposition 3.14, pp.9–10**. Smooth projective curve and abelian-variety parameterizations yield the same ordinary algebraic equivalence. Proposition 3.14 itself treats replacement of a projective curve parameter over an arbitrary field. Theorem A.1, pp.17–18, gives the marked-point interpolation input with its distinct assumptions. Its full printed local proof was read here after the teammate receipt; the many referenced foundations were not independently rebuilt.

That known result is distinct from equality or stability of a subgroup generated by **Albanese-kernel zero-cycles on parameters**. The latter is the new \(N\)-ideal restriction and needs its own proof. Likewise, an ordinary abelian parameter for one Chow class does not by itself give the claimed integral multiplier for an arbitrary map into \(P^i\).

The opened author version is arXiv:1610.06586v3. Its arXiv stamp is 16 October 2019, while the article's internal date is 17 October 2019. Both appear in the source record. No date was silently normalized away.

For regular representatives, use the published **ACMV (2023), Lemma 4.7 and proof, pp.104–106; Corollary 4.8, p.106; Proposition 5.3 and proof, p.110**. A surjective regular homomorphism has a miniversal cycle inducing a positive integer multiplication. Uniform bounds on dimensions of surjective regular targets characterize existence of the algebraic representative. The cited theorem is to be credited rather than reproved at length.

Their pointwise/separably-closed-point notion of surjectivity is not the same as an epimorphism of cycle functors. A universal cycle induces the identity; a miniversal cycle induces an isogeny. Proposition 4.4, p.104, separately records the ordinary curve/abelian parameter result and its field-of-definition scope.

The original historical locators are **Murre (1985), Lemma 1.6.2 / Corollary 1.6.3**, and for the dimension criterion **Murre (1985), Proposition 2.1; Saito (1979), Theorem 2.2**. These credits are verified in the opened ACMV text. Those originals were not separately opened here; no fabricated original proof audit accompanies the citations.

## 4. Exact boundedness and Quot inputs

The supplied FGA Exposé 221 gives the required boundedness inputs at source pp.251–260:

| Classical input | Exact locator | Actual reading |
|---|---|---|
| Bounded families and their kernels | Definition 1.1; Proposition 1.2(i)–(ii), pp.251–253 | Definition, complete statement and displayed local proof |
| Fixed source plus finite Hilbert polynomials | Theorem 2.1, p.254, with published 1962 erratum, p.302 | Statement and nearby necessity/sufficiency discussion; entire one-page erratum |
| Projective fixed-polynomial Quot | Theorems 3.1–3.2, pp.259–260 | Definitions, statements and opening construction; complete Quot proof not claimed |
| Open bundle locus in a flat family | Stacks, Lemmas 37.16.7–37.16.8, especially tag 0CZR | Exact statements and displayed proofs |

Grothendieck's **published erratum** changes the displayed necessity wording of Theorem 2.1 to necessity and sufficiency. It is a prior correction, not a project discovery. The correct statement requires both a fixed quotient source and finitely many Hilbert polynomials. A finite polynomial set alone does not bound arbitrary vector bundles.

For the bundle locus, take the non-free locus of the universal flat finitely presented quotient on \(X\times Q\). Stacks 0CZR identifies its open complement compatibly with base change. Properness of \(X\times Q\to Q\) makes the image of the non-free locus closed. Its complement therefore parametrizes precisely the vector-bundle fibres. This last sentence is an immediate application, not a separately printed Quot theorem.

The remaining \(K_0\) step is elementary but must be explicit. If \(H\twoheadrightarrow G\) has kernel \(R\), then

\[
\xi+[H]=[F]+[R]=[F\oplus R].
\]

FGA Proposition 1.2 supplies boundedness of these kernels, and Theorem 2.1 supplies a common quotient source for them. This is the uniformity needed for the fixed translate and fixed bundle in the third boundedness condition. No original scan of FGA was viewed; its page numbers are source pagination, matched to Numdam bibliographic metadata.

For the factorial Chern term, the official Stacks Section 42.55, tag 0FED, supplies the regular-immersion calculation. Lemmas 42.23.2–42.23.4, tag 0FDQ, supply the cycle-layer/devissage and rational-relation inputs, with an intermediate K-group target that must not be misidentified as the final associated graded group. Localization is Lemma 42.19.3, tag 02RV. The pencil argument uses that localization together with the affine-bundle statements in Lemmas 42.32.1–42.32.2, tag 02TS. The generic exceptional inclusion is a divisor, so its codimension shift is one. These inputs leave the manuscript's cancelled full boundedness equivalence and unspecified historical \(K\)-equivalence unresolved.

## 5. The explicit numerical-versus-usual-τ counterexample

The intended Bloch (1984) article has been obtained from the Göttingen digitization and identified by title, pages and hash. The geometric quotient is defined on pp.94–95; the Fermat-quartic cycle is fixed there. **Theorem 4.1, p.104**, states infinite order modulo algebraic equivalence. The complete local argument on p.104 was read, but its earlier arithmetic and motivic inputs from Sections 1–3 were not completely audited. Theorem 3.4, p.102, and Lemma 3.1 with proof, p.99, were also inspected. The latter gives an isogeny to \(E\times E\times E'\) of power-of-two degree; it is optional descriptive context for the bare obstruction.

The exact known input is the infinite order of the Fermat-quartic Ceresa difference modulo **geometric algebraic equivalence**. Numerical triviality follows from the inversion action on degree-four cohomology. The higher-dimensional propagation is the chapter's separate formal argument: on \(J\times\mathbf P^{n-3}\), multiply the class by \(h^{i-2}\); multiplying back by \(h^{n-i-1}\) and projecting to \(J\) is a left inverse. Preservation of the obstruction after algebraically closed extension is a separate finite-type specialization argument. Neither of those steps is incorrectly quoted as the literal content of Bloch's Theorem 4.1.

This settles the stated usual-τ interpretation in characteristic zero. It gives no general equality or inequality theorem for numerical and τ-equivalence over \(\overline{\mathbf F}_p\). The manuscript's undefined historical symbol is not silently assigned a stronger meaning.

## 6. Already verified two-quadric and quintic scopes

The inherited two-quadric application is an established result. The exact already opened local sources are ACMV, *Regular homomorphisms, with a twist*, arXiv v2 of 5 August 2026, Theorem 3.2 and Steps 1–4, pp.11–14, and Remark 3.3, p.14. The alternate proof uses perfectness in Step 4. Remark 3.3 extends that proof to imperfect fields of odd characteristic. For arbitrary fields, including characteristic two, the opened source is Benoist and Wittenberg (2023), corrected author v5 of 2 October 2025, Theorem 4.5 and proof, author pp.40–42, and Theorem 4.7 and proof, pp.42–43. There is no fresh claim to reprove those established theorems or all their intermediate-Jacobian foundations.

For the quintic obstruction, use Clemens (1983), Theorem (0.2) and equation (0.1), p.19, with the definition of generic on p.20. The combination proves the required infinite rational rank. Non-finite generation alone would not suffice. The correct Griffiths 1969 original was not obtained; the author's IAS attachment served a distinct 1968 article. Therefore the exact available support for the Griffiths input is Clemens's opened attribution, not an invented original theorem number.

## 7. Integrity, source errors and handoff

`CH02_SOURCE_ERROR_RECEIPTS.md` contains REPORT-ready statements of the Walker wording slip, the known FGA erratum, the Stacks denominator-ideal display sign, and the principal previously identified scope/locator discrepancies. It distinguishes a printed mathematical statement, a local proof slip, a transcription issue, and an unavailable original. The theorem statements are not automatically rejected merely because a supporting local display needs correction.

The bibliographic fragments retain the inspected version and local proof scope. They intentionally omit unverified original Murre, Saito and Griffiths entries from the list of independently opened sources. Named-worker receipts are identified as reuse, and fresh rereadings have their own rows. The only modified source-audit classification is the earlier optional designation of the characteristic-zero route; the original rationale remains disclosed. All conclusions about the new quotient still require the root's separate proof and admission gate.
