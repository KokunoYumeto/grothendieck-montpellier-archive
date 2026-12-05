# Chapter 2: source map and bounded classical verification

Date: 2026-12-05. Worker: GPT-6 Astra Pro, `/root/inventory`; inherited reasoning setting. This is **source reconnaissance**, not an independent reproof of the chapter. The worker read the source chapter before making this map and therefore cannot claim statement-only independence from that chapter. The separate cylinder and sixfold derivations identify their own workers, chronology, exact scope and limitations. No master-inventory row was edited by this task.

## 1. What is mapped

`CH02_SOURCE_MAP.tsv` contains **154 rows**, partitioned below. These are source occurrences, definitions, ideas, proof objects and candidates. They are **not 154 distinct theorems**, nor 154 checks. The 39 exact inherited result records and all ten idea rows have destinations, without silently merging parallel versions. Exact inherited result metadata and matched check events remain data in separate columns from current status. The chapter hash is `0ab0143679376b5219734e4cda2e7c71a9a17030aabc148555af513ee40c459d`.

| Record role | Rows |
|---|---:|
| aggregate_index_record | 1 |
| available_related_source_alias | 2 |
| correction_and_unresolved_sketch | 1 |
| deferred_historical_ideas | 1 |
| deferred_source_material | 1 |
| definition | 14 |
| definition_and_boundary | 3 |
| definition_and_construction | 1 |
| definition_and_open_boundary | 1 |
| definition_and_proof_route | 1 |
| draft_idea_record | 10 |
| draft_result_record | 39 |
| historical_conjecture_refuted_in_scope | 3 |
| historical_question_resolved_in_draft | 1 |
| historical_withdrawal | 1 |
| inherited_review_record | 2 |
| related_available_paper_statement | 14 |
| related_index_candidate | 38 |
| related_library_proof_object | 6 |
| related_paper_definition | 4 |
| scope_boundary | 5 |
| unlabelled_result | 4 |
| unresolved_historical_obligation | 1 |

The chapter was read in full, lines 1–1466, including its proofs, warnings, examples, historical questions and deferred material. The map adds 38 separately scoped exposition entries because theorem-environment scanning misses definitions, the prime-to-characteristic multiplier statement, the specified-point assertion, cancelled implications and undefined historical terms. The 41 SA06 entries comprise the C.1 and E.3 families, including an aggregate entry and two review entries. **Twelve have exactly 4,000 characters** in the supplied index and may be truncated; **nine have nonempty separate proof locators** whose original SA06 files are absent. Their related claims are preserved as candidates, not inferred established results.

The available consolidated `albanese_parameters` paper has **14 labelled statement environments**, of which 13 have exact index destinations; the extra environment is its rationalized-premise example. All 14 statements and the necessary surrounding definitions were read. Selected proof routes were read: movement into an open, parameter comparison, torsion/cylinder, projective-bundle propagation and rational-target construction. The long torsion-lifting proof and every subsequent proof were **not** freshly audited. That paper asserts stronger nonproper-parameter and semiabelian comparisons, surface generation, a large one-motivic sheaf description, defect groups, fixed-target criteria and rational-variety counterexamples. These statements have their own scope; none is silently substituted into the book's projective-parameter definition.

The old dedicated `34_morphic_abel` filename is absent, but six actual proof objects survive at `source/index/LIBRARY_UNITS.jsonl:2034–2039`. Thus absence of the TeX path is not absence of all proof evidence. The map records the exact proof lengths, proof hashes and inherited check objects. In particular, the Lawson-survival object adds **d≥11**, beyond the book's explicit **d=14**. That is a separate assertion, not a change authorized by the present source reading. The known heights obstruction has a complete available statement/proof route in `source/ours/E_IIIA_02_HEIGHTS/src/paper.tex:1711–1786`; the book's older aliases are mapped explicitly rather than treated as exact index identifiers.

## 2. Reproof gates and unresolved obligations

The substantive new-text gates are the correspondence ideal/endpoints and square-zero product; the parameter multiplier and transposition boundaries; the integral complementary transpose; the morphic-family criterion; the effective and specified versions of the sixfold counterexample; bounded K0 equivalences; the typed pencil formula; and the formal quintic/Lefschetz propagation and raw-intersection calculations. Classical Mumford, Bloch, regular-representative, Walker, Chern-class and divisor theorems should be credited at their precise primary locators. A source proof's presence or an inherited PASS does not discharge a current statement-first requirement.

Two current-run records are especially relevant. `records/derivations/cylinder_independent.md` and `cylinder_comparison.md` separately save a statement-first proof of the integral cylinder implication and supporting torsion lemma, followed by comparison with the inherited route. Their key correction is to spread **the entire finite torsion relation and its annihilating witness**, not presume that its individual parameter-kernel generators are torsion. `sixfold_independent.md` states its different scope explicitly: it proves existence of a suitable complex sixfold using published Friedlander and Walker theorems, **without asserting degree 14**. At the initial mapping stage, the effective degree, specified generic equation and specified point still required their own comparison; the later completed comparison is recorded in Section6 below. An existential sixfold result cannot certify those stronger clauses merely by sharing an intended example.

The unresolved clauses are substantive and remain unresolved: the historical K-equivalence lifting notion is absent, the full boundedness equivalence was cancelled, no implication from a single numerical class to bounded rational-equivalence representatives follows, and sheet 132 remains a sketch. The pencil correction is a codimension shift of **one**; the written i−j expression agrees only when j=1. The usual-tau interpretation is explicit because 44/006 does not define its symbol independently. The quintic and V×P1 examples do not refute universal primitive positivity, and an endpoint image criterion equivalent to a standard conjecture does not prove that conjecture. Finite Walker-kernel obstructions to individual cycles must not be used as whole-family counterexamples. These distinctions are all separate map entries.

## 3. Exact primary inputs for the cylinder argument

The initial15 rows in `CH02_CLASSICAL_SOURCES.tsv` give exact read scope, hypotheses, local identity and source URL. The following summaries distinguish the facts actually imported from later deductions.

**Bloch (1979).** Proposition 3.5, p.115, supplies correspondence compatibility for the prime-to-characteristic torsion cycle map, with its degree shift. Proposition 3.8, pp.117–118, supplies specialization compatibility and an actual **Q_l/Z_l cohomological isomorphism** in the smooth projective specialization setting. Proposition 3.9, pp.118–119, identifies the zero-cycle map with the torsion Albanese map under the Weil pairing. The prime-to-characteristic injectivity needed in the proof is **Theorem 4.2, p.119**, which is proved there, rather than the preceding announced full-torsion Theorem 4.1. The source pages for these statements were visually inspected. This worker read the statement and start of the proof of 4.2, not its entire remaining proof. The initial mapping called Proposition 3.7 optional because the specialization route was uniform. That editorial designation is superseded: the current task requires retaining both the complex Abel–Jacobi route and uniform specialization. The fresh complete local reading of Proposition 3.7, pp.116–117, and its exact torsion target are recorded in `CH02_PRIMARY_INPUT_FOLLOWUP.md`. [Primary article](https://www.numdam.org/article/CM_1979__39_1_107_0.pdf).

**Charles and Poonen (2016).** In the corrected author version dated May 3, 2017, Theorem 1.8 and Corollary 1.9 on author p.4 give a geometrically irreducible curve through finitely many closed points by successive sections. Their hypotheses are geometric irreducibility and the indicated positive dimension; the construction does not promise a smooth embedded curve. For the finite-field application, normalize the projective curve over the perfect base to obtain a smooth projective curve mapping to the parameter. Over the algebraic closure, support points lift with degree one. The dimension-one case uses the parameter curve itself; the degree-zero group in dimension zero is trivial. The resulting Jacobian argument is a deduction: each finite set of points and its curve descends to a finite field, so the relevant finite collection of Jacobian points is killed by one integer. [Corrected author paper](https://math.mit.edu/~poonen/papers/bertini_irred.pdf).

**SGA 4.** Artin's Exposé XV, Theorem 2.1 (supplied lines 975–980, source pagination 192) gives the needed local acyclicity of a smooth morphism for invertible coefficient primes. Exposé XVI, Theorem 2.1 (lines 277–295, source pagination 213) applies to a proper morphism of finite presentation and **locally constant constructible** torsion coefficients in the locally acyclic range. Use finite constant/Tate-twist systems and compatible limits. The supplied Corollary XVI.2.2 omits local constancy in its displayed wording; that broader literal wording would already fail for the identity morphism and an arbitrary non-locally-constant constructible sheaf. The current proof can cite XVI.2.1 and avoid that source-layer issue. No SGA scan was viewed: all page references here are source pagination. The official publisher contents verify Artin as author, the titles, the year 1973, LNM305 and the chapter ranges XV pp.168–205 and XVI pp.206–249. [Publisher metadata](https://link.springer.com/book/10.1007/BFb0070714).

**Achter, Casalaina-Martin, and Vial (arXiv v2, February 18, 2021).** The supplied `blochmap.tex` explicitly defines the subscript τ as quotient by cohomological torsion at lines346–347. Labels `P:correspondences`, `E:BlSpe`, `P:Kummer` and `P:Rojtman` in lines3203–3307 corroborate the correspondence, specialization, degree-one torsion-freeness and zero-cycle/Albanese realization conventions. Their theorem-number reference to Bloch4.1 must not replace the directly verified prime-to-characteristic original locator4.2. This reading imports no p-primary result and no assertion that all odd integral cohomology is torsion-free. [Version-specific record](https://arxiv.org/abs/2007.07180v2).

These sources justify different steps. Smooth proper base change preserves the H1 isomorphism of a spread-out Albanese map; it does not itself assert that formation of the whole Albanese scheme commutes with every reduction. The relevant special-fibre homomorphism can be a prime-to-l isogeny. Similarly, zero action after taking Tate modules proves vanishing on the torsion-free/rational cohomological part. The final **integral** transpose vanishes because its target H1(A,Z_l) is torsion-free. No assertion about torsion-freeness of H^(2i−1)(X,Z_l(i)) is needed.

## 4. Bibliographic identities and hashes

All five local artifacts below were read in the stated scopes and hashed directly. PDFs and extracted source originals remain outside the deliverable folder. The year/version of the inspected Charles–Poonen author file is distinguished from its journal year; the ACMV record is explicitly version-specific rather than a claim about a latest publication. Bibliographic metadata for the two SGA exposés was checked against the publisher; mathematical statements were checked against the supplied LaTeX.

| Key | Local input | SHA256 |
|---|---|---|
| bloch | `tmp_sources/bloch1979.pdf` | `722a5321f9e9d059954e85b6d5e9f15d47e09fad1425ca8d38175516ff501dfb` |
| cp | `tmp_sources/charles_poonen_bertini_irred.pdf` | `95afdb24169d7ad819e87382b4cbc4df53a179bd5df203f6ddcee317016a931d` |
| sga15 | `source/latex_sources/SGA4_FR/current/15/15.tex` | `6925b66bd1a03eaa7c4f9ba0e8ba74e92e63bf42d6ea69c64282d71fa0273ca5` |
| sga16 | `source/latex_sources/SGA4_FR/current/16/16.tex` | `0907d928e10be000d04400cdb6eed8e1c7ee2551f9fdf4cd8f34d4a1e500e048` |
| acmv | `source/library/arXiv_2007.07180/blochmap.tex` | `8b6c4e6fbd3b3d63b92788f6e2c08f02d2395e2699d1671c357591776a02ffae` |

APA-style references:

- Artin, M. (1973). Morphismes acycliques (Exposé XV). In *Théorie des topos et cohomologie étale des schémas, SGA4, Tome3* (Lecture Notes in Mathematics305, pp.168–205). Springer. https://doi.org/10.1007/BFb0070714
- Artin, M. (1973). Théorème de changement de base par un morphisme lisse, et applications (Exposé XVI). In *Théorie des topos et cohomologie étale des schémas, SGA4, Tome3* (Lecture Notes in Mathematics305, pp.206–249). Springer. https://doi.org/10.1007/BFb0070714
- Bloch, S. (1979). Torsion algebraic cycles and a theorem of Roitman. *Compositio Mathematica, 39*(1), 107–127. https://www.numdam.org/item/CM_1979__39_1_107_0/
- Charles, F., & Poonen, B. (2016). Bertini irreducibility theorems over finite fields. *Journal of the American Mathematical Society, 29*(1), 81–94. Inspected corrected author version: May3,2017. https://math.mit.edu/~poonen/papers/bertini_irred.pdf
- Achter, J. D., Casalaina-Martin, S., & Vial, C. (2021, February18). *On the image of the second l-adic Bloch map* (arXiv:2007.07180v2). https://arxiv.org/abs/2007.07180v2

## 5. Inherited source-receipt reconciliation

The inherited unit's `SOURCE_IDENTITIES.tsv` has **105 entries**. At the exact recorded paths, **85 exist, 80 hashes match, 5 hashes differ, and 20 paths are absent**. All82 French/English leaf files are present. Presence and hash comparisons are structural evidence only; inherited reading claims are not converted into fresh readings. In particular, this task did not reread all82 primary leaf files. The five differences are:

| Recorded path | Inherited SHA256 | Current SHA256 |
|---|---|---|
| `source/his_english/14/14_scan031.tex` | `3c0da999f2d152652c6a991194bede2353acd9d28582231acd7bc8aa35f0ce77` | `3be2f9018946bfe349ec3a64e817e1c00c1de74ddc5e4e11a6988e322bb3b560` |
| `source/his_english/14/14_scan035.tex` | `637511e987240e7e4affb9f1e02110f1783253b0d597acb3db19c5a65ab86c36` | `38ef7db61e3bb6d089f3a65e56e94a6e45ba044038d78788e1f80adaf8bf5a72` |
| `source/his_english/14/14_scan122.tex` | `ebb0f4784ac5cbe47761fd1a5062d0d5e64b09fc56c3319f1ac57d2fdf6a664d` | `68ba073edd87eb39d74fc23781035ca1173d9f3940263ffa9461819f4f943f73` |
| `source/his_english/14/14_scan126.tex` | `9cc64cfee80c835f867f1ba5731739a5d7f499ec5114a1c29dff2eb9d8153535` | `fe0dcbf9e4b52b6deb158d82a0b8d30cb6f4d501c78d33f22a1be8d3cb2d4720` |
| `source/his_english/STATUS.tsv` | `149c824e260784d543135a5c7f179200fae661e078574cc5ee97ecb557c95d9d` | `79498bdcf60229218ed76189a47173bda974d17558f68873024b51143129816c` |

The 20 missing exact paths are listed below. This does not mean every corresponding work is unavailable: current-run downloads of Bloch, Walker, Friedlander and other sources have their own receipts. A new copy must be identified by its own hash; it must not be pretended to be the missing original file. The 14 missing literature paths are distinct from the five missing SA06/NIGHT source files and the one missing anchor index.

- `source/index/ANCHORS_II.tsv`
- `additional_sources/cycle_equivalence/Mumford1969.pdf`
- `additional_sources/cycle_equivalence/Bloch1979.pdf`
- `additional_sources/cycle_equivalence/Clemens1983.pdf`
- `additional_sources/cycle_equivalence/Walker2007Morphic.pdf`
- `additional_sources/cycle_equivalence/Friedlander2000.pdf`
- `additional_sources/cycle_equivalence/Nagel2004.pdf`
- `additional_sources/cycle_equivalence/ACMVWalker2022.pdf`
- `additional_sources/cycle_equivalence/ACMVRegular2022.pdf`
- `additional_sources/cycle_equivalence/ACMVRegular2023Published.pdf`
- `additional_sources/cycle_equivalence/ACMVTwist2026.pdf`
- `additional_sources/cycle_equivalence/Suzuki2021.pdf`
- `additional_sources/cycle_equivalence/SGA6Original.pdf`
- `additional_sources/cycle_equivalence/Stacks0FED.html`
- `additional_sources/chow/Bloch1984.pdf`
- `additional_sources/research_archives/sa06/sections/C_cycles.tex`
- `additional_sources/research_archives/sa06/sections/E3_albanese.tex`
- `additional_sources/research_archives/sa06/agents/cycles/morphic_counterexample.tex`
- `additional_sources/research_archives/sa06/agents/cycles/walker_obstruction.tex`
- `additional_sources/research_archives/night/NIGHT76/ours/JAC1964/JAC1964.tex`

No missing original file was silently reconstructed, no incomplete excerpt was called a complete proof, and no inherited conjecture or question was promoted to an established theorem. This report and its source-aid TSVs support the next exact chapter gate; the later additions below preserve that bounded verification scope.

## 6. Extended source verification for the remaining chapter inputs

This continuation adds **22 source records**, bringing `CH02_CLASSICAL_SOURCES.tsv` to **37 rows**. Sixteen of the additions record this worker's bounded readings or an explicit source-availability problem; six reuse named current-run primary receipts from `/root/proof_structure`. They are source records, not 37 independent mathematical checks. The complete-paper reading scope of the inherited draft is not attributed to this worker.

### Mumford: the precise obstruction and an OCR trap

Mumford (1969), introduction condition (2), printed p.196, is exactly the fixed-degree difference parametrization used by the chapter. The unnumbered theorem on p.200 and its proof through p.203 give the differential-form obstruction; the corollary on p.203 applies it when (p_g>0). The source hypothesis is a complete nonsingular complex surface, so the chapter's smooth projective case is within scope. The K3 specialization also uses the separate fact that its Albanese variety is zero.

The scan of p.203 says **dimension at most (n)** for an isotropic family in the specified open of (operatorname{Sym}^n S). The extracted text repeatedly prints `<` in place of `≤`. The rendered pages, not that extraction, determine this inequality. This does not change the unboundedness conclusion. Actual scope: introduction pp.195–196, induced-form context and the theorem/proof pp.200–203; rendered pp.196, 200 and 203. It is not a claim to have rebuilt all of Mumford's foundations.

### Numerical divisors: use the exact SGA 6 theorem

Kleiman's **SGA 6, Exposé XIII, Theorem 4.6, printed pp.645–647**, gives the three equivalent conditions in the chapter for a line bundle on a **proper scheme over an algebraically closed field**. Smoothness and projectivity are unnecessary for those first three conditions. The extra ample-power, Hilbert-polynomial and intersection-number versions have their own additional projective/irreducibility/dimension hypotheses. The entire statement and proof of 4.6 were checked both in the supplied TeX and in the original scan.

The boundedness ingredient is XIII.3.13, source pp.641–643, read with its proof in the supplied TeX. It concerns a family of line bundles on projective schemes with integral geometric fibres; its displayed two intersection expressions are used in dimension at least two. This theorem does not validate the manuscript's cancelled equivalence for all higher-codimension cycles. The chapter's usual-τ convention agrees with the source's definition in XIII.4.4. Cite Kleiman at this locator while explaining the traditional numerical-divisor attribution; no separate reading of a Matsusaka original is claimed.

Publisher metadata independently verifies SGA 6, LNM225, 1971, and Kleiman's chapter pp.616–666. The PDF has an additional viewer page count: PDF page648 is printed p.645. The supplied transcription's `scan idx` is a different numbering system. Use printed pages for the newly inspected theorem, and explicitly say source pagination where only the supplied TeX was read.

### Quintics: distinguish infinite rational rank from non-finite generation

Clemens (1983), **Theorem (0.2), p.19**, states that the rationalized Abel–Jacobi image of homologically trivial one-cycles on a generic quintic is infinite-dimensional. Printed p.20 defines “generic” as outside a countable union of proper closed subsets of the parameter space. Thus the intended formulation is **very general**, not all smooth quintics or a claim that one specified open works.

On the same p.19, equation (0.1) credits Griffiths with the vanishing of the Abel–Jacobi map on algebraically trivial cycles. Combining that vanishing with (0.2) yields the infinite rational rank of the Griffiths quotient used in the chapter. Corollary (0.3) alone, which states non-finite generation, would be insufficient for that stronger conclusion. The current reading covered pp.19–20 and the concluding argument pp.36–37, with the exact reference [4] on p.38. The complete intervening degeneration argument was not freshly audited.

**Griffiths-original availability issue.** The official Annals metadata identifies *On the periods of certain rational integrals, II*, volume90 (1969), pp.496–541, DOI10.2307/1970747. However, the attachment `ontheperiodsII.pdf` on the author's IAS entry serves the different paper *Periods of integrals on algebraic manifolds, II: Local study of the period mapping*, American Journal of Mathematics90 (1968), pp.805–865. The mismatch was established by opening the attachment. No correct original of the 1969 Part II was obtained in this task, and no exact theorem number or proof reading is fabricated. The opened Clemens attribution is the available support for (0.1). This is an explicit limitation, not a finding that the mathematical claim is false.

### Regular homomorphisms: the isogeny, criterion and example

Achter, Casalaina-Martin, and Vial (2023), **Lemma4.7, pp.104–106**, supplies the miniversal cycle inducing an integer multiplication; **Proposition5.3, p.110**, is the bounded-dimension criterion. Both statements and their complete printed proofs were read, along with definitions4.1–4.2 and Corollary4.8. The chapter uses their algebraically closed-field specialization. The authors credit the earlier Saito and Murre results; those originals were not separately opened in this task.

The distinctions among pointwise surjectivity, a functor epimorphism, a miniversal cycle and a universal cycle must remain explicit. A miniversal cycle yields an isogeny; a universal cycle yields the identity. Neither is equivalent to an arbitrary abstract homomorphism out of (P^i(X)).

The published **Example4.9, pp.106–107**, contains the same codimension error already identified by the draft: for a curve (T), the plain pullback of a degree-zero divisor class (alpha) to (T	imesmathbb P^2) has codimension one, although the source places it in codimension two. The chapter's example with (mathbb P^1) works in codimension one; its stated repair for (mathbb P^2), multiplication by the hyperplane class, has codimension two. The next sentence of the source also claims that quotienting this codimension-two functor merely by classes pulled back from (T) gives the zero representative. That claim is not imported: on a curve parameter the corrected (alpha h) term is not a codimension-two pullback from (T). The entire printed example was inspected visually, and the repair is credited as a source correction already present in the draft.

### Torsors and the two-quadric application

The inspected primary mathematical text is **arXiv:2506.17033v2, August5,2026**. The official publisher separately confirms publication on August24,2026, in *La Matematica5*, Article58, DOI10.1007/s44007-026-00236-7. The published full text was not used behind its subscription wall; the author version is identified as the read text.

**Theorem A, p.2, proof pp.3–4**, has exactly the needed smooth proper target, abelian target, regular Galois-equivariant map, and smooth geometrically connected parameter hypotheses. Its auxiliary point is over a **separable closure**, not necessarily over the ground field. Its right-action cocycle convention and the chapter's left-action convention are equivalent when used consistently. Proposition2.1, p.5, gives invariance under algebraic equivalence of fibers; Proposition2.3 and Remark2.4, pp.6–7, describe descent of the componentwise torsors; Proposition2.5, p.8, gives symmetric-power compatibility. These bounded statements and their proofs were read.

**Theorem3.2 and its full proof, pp.11–14**, concern the two-quadric threefold. Steps1–3 identify the line surface with the family torsor and identify its doubled class with (operatorname{Pic}^1) of the genus-two conic curve. Step4 uses perfectness to obtain the requisite rationality obstruction with its polarization comparison. **Remark3.3, p.14**, extends that argument to imperfect fields of odd characteristic. The alternate argument does not resolve imperfect characteristic two by the same step. These are imported established geometric results; the short torsor-class calculation alone does not establish them.

There is also a directly opened arbitrary-field source: **Benoist and Wittenberg (2023), Theorem4.7**, in the inspected arXiv v5 on author pp.42–43. Its complete statement and proof were read, as were the relevant exact antecedents:

| Exact locator | Content used | Read scope |
|---|---|---|
| Lemma4.1, author p.37; supplied TeX2652–2685 | Smooth connected line surface and trivial canonical bundle | Statement and proof in supplied source |
| Proposition4.3, author pp.38–40; TeX2717–2759 | Projection from a line is the blow-up of a smooth genus-two curve in (mathbb P^3) | Complete local statement and proof |
| Theorem4.5(i)–(iv), author pp.40–42; TeX2793–2895 | Degree components, line torsor, conic curve, and principally polarized Jacobian identification | Complete statement and proof in source and author PDF |
| Theorem3.11(iii), author pp.35–36; TeX2589–2627 | Rationality forces the genus-at-least-two Jacobian-factor torsor to be a (operatorname{Pic}^d) | Complete local statement and proof |
| Theorem4.7, author pp.42–43; TeX2944–2962 | Rational iff there is a ground-field line | Complete statement and proof |

Benoist–Wittenberg's theorem is over **arbitrary fields**, including the imperfect characteristic-two boundary. The more general construction of the Chow group scheme and Theorem3.1(vii), imported within3.11, were not fully re-audited here. The supplied source incorporates a 2025 erratum in the unrelated Theorem4.13; the arXiv v5 record explicitly identifies that scope. No inference that the whole paper was reread follows from checking these local statements.

### Walker, Friedlander and Nagel: receipt reuse and the later effective comparison

The six added records for these sources reuse the exact primary receipts of `/root/proof_structure`; this worker read the receipts and the saved comparison, rather than duplicating those primary readings. The source hashes are unchanged. Walker's **Definition3.1/Proposition3.3, pp.915–917**, **Theorem4.22, pp.925–926**, and **Theorem5.7, pp.930–931**, supply the countable inductive mixed Hodge structure and arbitrary-correspondence functoriality. The surjection to the coniveau Jacobian and then the ordinary algebraic intermediate Jacobian is on pp.931–932. The full morphic target is not asserted to be an abelian variety of finite dimension.

The general-family iff statement was checked against the complete older library proof after the worker's saved fixed-elliptic derivation. It must not be renamed a direct theorem of Walker or misrepresented as the independently proved scope of that first file. Walker's Theorem6.1 cites “Fri00b4.5” for existence, whereas the correct published existence statement is **Friedlander (2000), Theorem3.4, p.1082**. Friedlander's Proposition4.5 concerns a different construction.

The initial source map left the explicit degree and specified-point sixfold clauses for comparison. That comparison has now been completed in `records/derivations/sixfold_comparison.md`. It validates the degree14 construction relative to the named classical inputs and retains the stronger **d≥11** statement from the complete older library proof. Nagel (2004), **Theorem5.11, author p.35**, provides uniform connectivity after every smooth base change, with its exact numerical inequalities. The 2002 **Theorem3.13, author p.23**, needs the later explicit condition (c\le n). The checked d≥11 application uses relative vanishing through degree9; vanishing only through degree8 would not provide the needed degree8 isomorphism. The standalone proofs, subsequent comparisons and computational arithmetic checks remain distinct records.

## 7. Additional bibliographic identities and hashes

The table below identifies the fresh local read copies and supporting source versions. Originals and PDF text extractions remain outside the deliverable folder. More detailed statement-specific scopes are in the TSV.

| Input | SHA256 |
|---|---|
| `tmp_sources/mumford1969.pdf` | `0e5f96853ad0a18a63cb9fd8f06b26ce5c01fff57d987a00d488a59f4345b322` |
| `tmp_sources/clemens1983.pdf` | `ee74ae40d69ad2ff052ff23a7d15faf0a1b34011661f4ad52f9562aff43d83af` |
| `tmp_sources/sga6_original.pdf` | `5194436e290b8fca54bacd5ff672588335408f1aad3ae07d62bba68df35e3d76` |
| `source/latex_sources/SGA6_FR/current/main.tex` | `4bbfb49c6bbb2c1d7c69fc4883a8031fe79b888cbb6523a50016512136917adc` |
| `tmp_sources/acmv_regular2023.pdf` | `73ac8f1dcc35734d880e311abc5b9b691fc47c87e1c6273512700022f7e3f3af` |
| `source/library/arXiv_1911.09911/algrep-functor.tex` | `1eb738212d712076b13404327409d800f23b8c5b2beaed68765702d38f9cb1a3` |
| `tmp_sources/acmv_twist2026v2.pdf` | `4f21e9f15e1e4097c70d136e0fb3aa310ad111f8360fc009a785b320c4310307` |
| `tmp_sources/benoist_wittenberg2023_v5.pdf` | `ca475d12606ffa7ab0e6e60a28925d2a7f4ef0c00c5c85351f87c85a025486ab` |
| `source/library/arXiv_1909.12668/ch2xk.tex` | `a627fd66d81f8816e20d56786a0f54dcd4eaef51e0d7becc09e34ad5c6a50f6a` |

Additional APA-style references and precise read-version links:

- Achter, J. D., Casalaina-Martin, S., & Vial, C. (2023). A functorial approach to regular homomorphisms. *Algebraic Geometry,10*(1),87–129. https://doi.org/10.14231/AG-2023-003
- Achter, J. D., Casalaina-Martin, S., & Vial, C. (2026). Regular homomorphisms, with a twist. *La Matematica,5*, Article58. https://doi.org/10.1007/s44007-026-00236-7. Mathematical text read: https://arxiv.org/abs/2506.17033v2
- Benoist, O., & Wittenberg, O. (2023). Intermediate Jacobians and rationality over arbitrary fields. *Annales scientifiques de l’École normale supérieure,56*(4),1029–1084. https://doi.org/10.24033/asens.2549. Corrected author version read: https://arxiv.org/abs/1909.12668v5
- Clemens, H. (1983). Homological equivalence, modulo algebraic equivalence, is not finitely generated. *Publications mathématiques de l’IHÉS,58*,19–38. https://www.numdam.org/article/PMIHES_1983__58__19_0.pdf
- Kleiman, S. L. (1971). Les théorèmes de finitude pour le foncteur de Picard (Exposé XIII). In *Théorie des intersections et théorème de Riemann–Roch,SGA6* (Lecture Notes in Mathematics225,pp.616–666). Springer. Publisher contents: https://link.springer.com/book/10.1007/BFb0066283
- Mumford, D. (1969). Rational equivalence of0-cycles on surfaces. *Journal of Mathematics of Kyoto University,9*(2),195–204. https://www.dam.brown.edu/people/mumford/alg_geom/papers/1969e--0-cycles-Euclid.pdf
- Walker, M. E. (2007). The morphic Abel–Jacobi map. *Compositio Mathematica,143*(4),909–944. https://doi.org/10.1112/S0010437X07002278
- Friedlander, E. M. (2000). Relative Chow correspondences and the Griffiths group. *Annales de l’Institut Fourier,50*(4),1073–1098. https://doi.org/10.5802/aif.1785
- Nagel, J. (2004). Lectures on Nori's connectivity theorem. In S. Müller-Stach & C. Peters (Eds.), *Transcendental aspects of algebraic cycles* (London Mathematical Society Lecture Note Series313,pp.235–275). Cambridge University Press. https://nagel49.perso.math.cnrs.fr/grenoble.pdf
- Nagel, J. (2002). Effective bounds for Hodge-theoretic connectivity. *Journal of Algebraic Geometry,11*(1),1–32. https://doi.org/10.1090/S1056-3911-01-00302-2

Griffiths (1969), DOI10.2307/1970747, is recorded in the TSV as **metadata verified but intended original not obtained**. It is not included in the list of freshly read mathematical originals above.

## 8. Proof-free statements for a separate derivation

`STATEMENTS_ONLY_CH02.tsv` contains **41 rows:16 complete chapter statements,13 additional theorem/proposition/lemma statements from the available `albanese_parameters` paper, and12 reconstruction notices**. The additional paper's example environment is excluded from this table; it remains in the fuller source map. The extraction retains exact theorem-environment text, source hashes and line locators, adds necessary definitions, and lists separate subclaims. It contains no proof environments or source proof routes. Its initial SHA256 is `36ac97191bb446203978e9730c7c1e6fb82a614d689fe888e8e05cbb53b410cb`.

The chapter's sixfold theorem is existential. The table does not insert the source proof's effective degree, equation or marked point into that theorem. The broader paper's parameter-category, sheaf, defect, support, rational-target and degree-obstruction statements remain source assertions with their own scopes, not automatically certified consequences of this classical-source audit.

The12 capped index fields mostly preserve an opening statement and then stop during later exposition; their truncation does **not** make every opening theorem unidentifiable. However, the complete original sections remain unreconstructable from those fields. The aggregate E.3 record cannot provide a full census of its later subclaims, and E.3u stops before preserving the complete marked-point treatment. Separate complete chapter or library objects are additional witnesses, not secretly restored versions of the missing originals. The extractor already read these source proofs; a proof-free table does not erase that exposure or retroactively make this worker independent.


## 7. Current sixteen-family follow-up

The later read-only source audit adds17 records, bringing the source table to54 rows. See `CH02_PRIMARY_INPUT_FOLLOWUP.md` for exact torsion targets, both required cylinder proof routes, FGA221 with its published erratum, the ordinary ACMV2019 parameter theorem, and the explicit Bloch1984 input. `CH02_SIXTEEN_FAMILY_SOURCE_BRIDGES.tsv` records all16 statement families. Proposed bibliography and LITERATURE fragments have25 entries each. The source-error receipts are in `CH02_SOURCE_ERROR_RECEIPTS.md`. These counts are structural source-audit counts, not new mathematical checks.
