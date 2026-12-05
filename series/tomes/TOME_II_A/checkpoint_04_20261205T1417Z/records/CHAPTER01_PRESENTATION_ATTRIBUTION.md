# Envelope presentations, cartesian systems and PD bounds: attribution comparison

5 December 2026. Reviewer: `/root/sources`. This is a **source-exposed, statement-level literature comparison**, not a new proof check. Inputs were `BLIND_STATEMENTS_PD_ENVELOPE_PRESENTATION.md` and `BLIND_STATEMENTS_CARTESIAN_Q.md`. No root or fresh-worker proof of these packets was read for this task, and no message was sent to `freshcartesian_reproof`. No chapter or bibliography was edited. Primary-source files and the one source-page render remain outside the deliverable tree.

## Decisions for the chapter

| Packet statement | Comparison with opened primary sources | Recommended attribution and precise limit |
|---|---|---|
| **PE-1:** `Gamma_A(I)/(j(x)-x)`, including `K intersect J=KJ` | Stacks 07HC gives a general generator/relation presentation of the envelope. Roby 1963, Proposition IV.8, gives the divided-power algebra of a module quotient. Together these supply the classical construction in a module-based form. | Describe the envelope construction as classical and its displayed module-based presentation as the explicit form needed here. I did not locate the exact separate identity `K intersect J=KJ` as a named result in the searched sources; its short argument can remain as the mechanism that makes this presentation transparent. |
| **PE-2:** ordinary prime-power scalar, addition and adjacent-power relations over any `Z_(p)`-algebra | Roby's quotient theorem and Stacks 07HC supply the relation construction. Stacks 07GS supplies the classical p-local single-operation description. Roby Appendix I gives prime-power generators over a field of characteristic `p`. | Present this as an explicit p-local form assembled from classical divided-power constructions, with its ordinary-ring completeness justified in the chapter. The identical three-family presentation at this arbitrary-base scope was **not located** in this bounded search. Roby's Appendix I does not itself state the full p-local arbitrary-ring version. |
| **PE-3:** powered annihilator relations | **Direct specialization of Stacks 07HC:** take its coefficient ring `B=A`, base PD ideal zero, `J=(lambda)`, and its single chosen generator `f=lambda`. Its displayed kernel generators become `t-lambda` and `delta_n(a t)` for `a lambda=0`, hence `a^n t^[n]`. | This is an exact classical specialization, not a new envelope theorem. The p-power-only rewrite is an explicit consequence of the digit presentation. Distinguishing `a^(p^i)T_i` from the stronger `aT_i` is a useful concrete warning for this manuscript question. |
| **CQ-1:** cartesian systems over arbitrary rings and modules in ordinary `Pro` | Grothendieck 1968, §§6.2–6.3, constructs the same shifted formalization and states cartesian base change. Fiorot §§2–3 treats induced stratified pro-coherent objects. | Credit the cartesian formalization to Grothendieck. The packet makes the actual finite-level map and its ordinary-pro interpretation precise; the proof supplies the arbitrary-coefficient scope and filtration comparison. Do not infer this entire scope merely from Fiorot's smooth/coherent theorem. |
| **CQ-2:** sheaf form for any scheme morphism and arbitrary module sheaf | The same Grothendieck construction is the direct antecedent. Stacks 01KJ independently supplies the immersion property of the diagonal for any scheme morphism. | The additional local-to-global formulation and absence of coefficient finiteness hypotheses should be justified in the chapter. No separately numbered, verbatim theorem matching all of CQ-2 was found in the sources opened here. No new priority claim follows. |
| **CQ-3:** canonical product-power versus total-power comparison fails in the bounded-shift category | The distinction between fixed shifts and ordinary pro-morphisms is explicit in the primary definitions. No exact published occurrence of this specific `A[u,v]/(u^(n+1),v^(n+1))` detector was located. | Call it the explicit obstruction for the chosen canonical comparison. It is not a claim that the two systems admit no abstract AR-isomorphism, and is not presented as a discovery of a new general formalization theorem. |
| **CQ-4:** differential maps preserve the cartesian formalization | Grothendieck §6.2, pp. 347–348, constructs the order-shift maps. Liu Definition 5.9 and Lemmas 5.11–5.13, pp. 18–20, give canonical stratification, independence of the order bound, horizontality and composition for arbitrary module sheaves. | Credit these classical formalization properties. Compatibility with the packet's precisely directed all-degree cartesian maps is the explicit comparison being written here. It does not assert final-action linearity or commutation with a chosen contraction. |

## Exact opened primary locators

### A. Envelope sources

**Stacks Project, Lemma 60.2.4, Tag 07HC:** <https://stacks.math.columbia.edu/tag/07HC>. Opened the complete statement and its proof, not a search snippet. In the web extraction, lines 23–30 specify arbitrary chosen generators and all linear relations; lines 35–46 identify the intersection controlling descent. The printed hypotheses impose no Noetherianity, flatness, regularity or torsion-freeness. The zero-base-PD specialization is the appropriate one for PE-1–3. The general existence/universal property is Lemma 60.2.1 and Definition 60.2.2 in <https://stacks.math.columbia.edu/tag/07H7> (opened lines 20–43). The full relation lemma is stronger attribution evidence than citing the existence theorem alone.

**Roby 1963**, *Lois polynomes et lois formelles en théorie des modules*, Ann. Sci. École Norm. Sup. (3), 80, 213–348: <https://www.numdam.org/item/ASENS_1963_3_80_3_213_0/>. Opened **Proposition IV.8, printed p. 284** (local PDF page 73): for a module quotient `M -> P` with kernel `N`, the kernel of `Gamma(M) -> Gamma(P)` is the ideal generated by all positive divided powers of elements of `N`. No flatness hypothesis is stated. Also opened **Appendix I, Propositions 1–2, pp. 343–344** (PDF 132–133): its standing assumption is a **field of characteristic p**. The first is a digit formula and the second gives the prime-power generator presentation in that setting. This is a close algebraic antecedent, not a source for an unchanged assertion over every p-local ring.

**Roby 1968**, *Construction de certaines algèbres à puissances divisées*, Bull. Soc. Math. France 96, 97–113: <https://www.numdam.org/item/BSMF_1968__96__97_0/>. Reopened **Theorem 6, printed p. 110**, with the continuing proof on p. 111, for the free divided-power polynomial algebra over an arbitrary coefficient ring. This supports the free construction used in the envelope statements.

**Stacks Project, Lemma 23.5.3, Tag 07GS:** <https://stacks.math.columbia.edu/tag/07GS>. Opened the p-local hypotheses, three axioms for one operation, and its displayed iterated-operation digit formula, lines 22–40. This theorem concerns a genuine operation on a fixed ideal. It must not be used to replace the separately stated completeness of PE-2's ordinary ring relations with an assertion about arbitrary chosen higher functions on that ideal.

### B. Formalization and category sources

**Grothendieck 1968**, *Crystals and the De Rham Cohomology of Schemes*, notes by Coates and O. Jussila, in *Dix exposés sur la cohomologie des schémas*, pp. 306–358. Primary scan: <https://download.uni-mainz.de/mathematik/Algebraische%20Geometrie/Lehre/WS23.Padische.1966.Grothendieck.CRCSscan.pdf>. Opened **§6.2, printed pp. 345–348** (PDF 40–43), and **§6.3, printed p. 348**. These give fixed-shift morphisms, the shifted principal-part systems, differential formalization, horizontal recovery and the cartesian assertion. I also visually inspected printed p. 348. Its compressed base-change sentence reverses the written module direction relative to the written ring arrow; the chapter should use its explicitly typed map, rather than reproduce that wording. The publication is the historical antecedent. This comparison does not certify its unexpanded tensor/indexing conventions as identical to the packet's fixed-level beta, or declare its entire formalization theory false. Section 6.1 begins with a quasi-coherent stratified coefficient for the cohomological application; the subsequent construction takes a module `M`.

**Fiorot**, *Differential Complexes and Stratified Pro-Modules*, arXiv:0710.0448v1, 2 October 2007: <https://arxiv.org/pdf/0710.0448>. Published metadata: Math. Z. 267 (2011), 433–452, DOI <https://doi.org/10.1007/s00209-009-0628-2>. Exact locators below refer to the **opened arXiv version**, not inferred publisher pagination:

- pp. 1–2 and Definition 2.1: smooth, separated, finite type over `C` setting;
- Definition 2.3, p. 3: stratified ordinary pro-coherent objects;
- Definition 2.5 and Proposition 2.6, p. 4: induced objects and formalization;
- Definition 3.1 and Remark 3.2, p. 6: differential formalization and the discussion of Artin–Rees type;
- Theorem 6.2, p. 15: the comparison with crystals in pro-coherent modules, already opened in the earlier source check.

These are classical comparisons in their stated setting. Remark 3.2 is not a theorem asserting that the packet's simultaneously truncated tensor comparison is invertible by one fixed shift. It does not remove the need to identify the actual category and filtration.

**Haohao Liu**, *Infinitesimal cohomology and singular cohomology*, author preprint dated **2 December 2025**: <https://irma.math.unistra.fr/~liu/Hinf%3DHSing.pdf>. Opened **Definition 5.4, p. 17; Definition 5.9, p. 18; Remark 5.10 and Lemma 5.11, p. 19; Lemmas 5.12–5.13, p. 20**. The latter construct horizontal differential formalization with fixed order shifts for arbitrary module sheaves. Its stratification keeps the external neighbourhood order fixed while varying the pro-index; Lemma 5.11 uses a shift by that fixed order. This does not identify it with CQ-3's simultaneous product-power/total-power comparison. Definitions 5.1 and Remark 5.3, p. 16, were independently opened in the preceding source check and specify the bounded-shift quotient.

**Stacks Project, Lemma 26.21.2, Tag 01KJ:** <https://stacks.math.columbia.edu/tag/01KJ>. Independently reopened lines 24–27: the diagonal of any scheme over another scheme is an immersion. Its proof uses an open neighbourhood formed from affine `V x_U V`. Thus lack of separatedness does not itself prevent local finite diagonal neighbourhoods in CQ-2. This lemma does not prove the cartesian pro-module comparison.

## Search record and negative-search limits

All searches were performed on 5 December 2026. Only primary sources listed above were relied on; snippets, aggregators and unrelated hits were not treated as theorem evidence. Exact search strings:

| Engine | Query |
|---|---|
| system2 | `"divided power envelope" "annihilator"` |
| system2 | `"divided power envelope" "Gamma" "ideal"` |
| system2 | `"principal parts" "Artin" "stratified" "pro"` |
| system1 | `"divided power envelope" "annihilator" "principal"` |
| system1 | `"divided power envelope" "Gamma_A" ideal` |
| system1 | `"principal parts" "pro" "cartesian" stratification` |
| system2 | `"divided power" "p-typical" "presentation" polynomial` |
| system2 | `"Artin-Rees" "cartesian" "principal parts"` |
| system2 | `"principal parts" "pro" "linearization" Fiorot` |
| system2 | `"divided power envelope" "relations" "principal ideal"` |
| system1 | `Grothendieck Crystals de Rham cohomology schemes formalization 6.2 6.3 principal parts` |
| system1 | `Fiorot "Differential complexes" "formalization"` |

These searches led to the exact Stacks presentation and the published Grothendieck formalization. They did not locate PE-2's identical complete three-family list over arbitrary p-local rings, the exact separately named PE-1 intersection identity, or CQ-3's explicit two-variable canonical countercomparison. This is a bounded **not-found result**, not evidence of mathematical priority. The most defensible description is an explicit presentation/comparison of classical constructions, with a specific filtration obstruction and with the full coefficient scope proved in the chapter.

The arXiv abstract endpoint failed in one tool call; the primary PDF endpoint succeeded and was read. An initial raw-download attempt lacked the optional `requests` module; the standard-library retry succeeded. No failed fetch is counted as a source opening.

## Exact source identities and replay locators

The new fetch manifest is `external_sources/presentation_attribution/fetches.json`. All raw external files are outside deliverables.

| Local source file | SHA256 |
|---|---|
| `external_sources/presentation_attribution/Stacks07HC.html` | `08f6acca289fce352626411f78e384f0f1486d8c761b651b6e911ca04cc7ce72` |
| `external_sources/presentation_attribution/Stacks07H7.html` | `ced022895d11a687c8cd2731f120f890b6c43e98877c1c7f6008d4db398fc0d4` |
| `external_sources/presentation_attribution/Stacks01KJ.html` | `07a9afb7776d7f107282ca2a921da487c3f86c89b1f717f4d26f555b315bb9c7` |
| `external_sources/presentation_attribution/Stacks07GS.html` | `f59dab48bd560cecac7bb89d80f1d57300fade8204bf056997541fb42294eec7` |
| `external_sources/presentation_attribution/Grothendieck1968.pdf` | `9f601c6f6a72b68255b99c0c57bc51790bc423096c63c280dec8a7f2f7cc499d` |
| `external_sources/pd_chapter/Roby1963.pdf` | `1679797ecbd2a655d8d0dfe38ffe28bc8c49b881bf84bb965d018190c331e330` |
| `external_sources/pd_chapter/Roby1968.pdf` | `89a80adb0239cc4568668c3c65b3e7a96c7810364591aeae27d6c9ca0382856a` |
| `external_sources/Chapter01_FiorotArxiv2007.pdf` | `70e2fd2e7a3906feaa7a493e13f206e43ba93d7020f5b32da6aa47f79e3836fa` |
| `external_sources/Chapter01_Liu2025Author.pdf` | `525599d95be94aa5714e338044cf5e267a1b436f858ee5500699c250440551ad` |

For root's independent reopening, browser-tool references from this task are: Stacks 07HC `turn374764053view0`; Stacks 07H7 `turn551062245view0`; Stacks 01KJ `turn551062245view1`; Stacks 07GS `turn376249480view1`; Grothendieck primary PDF `turn376249480view0`, exact §6.3 context `turn509167444view1` and `turn263206866view1`; Fiorot PDF `turn376249480view2`; Liu PDF `turn987174331view1`, exact Definition 5.4 context `turn509167444view3`. These identifiers are replay aids, not substitutes for the URLs and locators above.


## Additional requested comparison: exponential, generator bound and exact weights

This extension compares **DP-14–16** in `BLIND_STATEMENTS_CHAPTER_01.md` and **DP-23** in `BLIND_STATEMENTS_CHAPTER_01_SUPPLEMENT_01.md`. Those statements, rather than root's proof files, were read. The all-r translated-coefficient theorem was excluded from this extra search because root reports its separate comparison already complete.

### Exact classical exponential source

**Grothendieck 1974**, *Groupes de Barsotti–Tate et cristaux de Dieudonné*, Séminaire de mathématiques supérieures, Les Presses de l'Université de Montréal. The title, publisher and year were verified on the original title page. Original scan: <https://webusers.imj-prg.fr/~leila.schneps/grothendieckcircle/barsottitate.pdf>.

I visually opened **Chapter IV, §1.2, printed pp. 68–69**, specifically the formulas and hypotheses on **p. 69 (PDF page 65)**. They give the exponential and correctly signed logarithm, allow eventual vanishing for the individual input, and state that the maps are mutually inverse. The same page separately defines total PD-weight nilpotence and the weaker weighted condition that defines the logarithm. **§1.3, Example 3, pp. 70–71 (PDF 66–67)** gives the factorial digit valuation and the exceptional failure of the exponential for truncated Witt vectors at `p=2`.

**Attribution decision:** DP-15 is explicitly classical at its pointwise scope. The general distinction in DP-16 is also already explicit here; the displayed `Z/4` logarithm calculation is a concrete specialization. Neither should be presented as a new mathematical result. A short proof may explain the exact hypothesis needed in the manuscript comparison.

For an easily searchable parallel text, Eric Peterson's English translation is <https://matematicas.unex.es/~navarro/res/cristaux-eng.pdf>, **Definition 4.1.6 and Definitions 4.1.7–9, p. 31; Example 4.1.12, p. 32**. Its section numbering and pagination differ from the original; they must not be attributed to the French edition. Web references: `turn878492329view0` and `turn878492329view1`. The French web PDF has no text layer (`turn227322458view0`); the exact French statements were therefore checked from local page images, not inferred from search snippets.

A further classical check is **Messing 1972**, *The Crystals Associated to Barsotti–Tate Groups*, **Chapter III, Definition 1.1 and Remark 1.2, p. 77; §1.6, p. 79**. The first expressly distinguishes the pointwise variant from its chosen uniform nilpotence definition; the second gives inverse exp/log under the latter hypothesis. Both supplied text and primary-host PDF were opened: <https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/messing72.pdf>, especially `turn792767970view0`, extracted lines 1953–1965 (PDF page 83). This is supporting attribution, not an excuse to replace the exact pointwise statement by a stronger hypothesis.

### Quantitative bounds: what the bounded search did and did not locate

| Target statement | Opened source comparison | Attribution decision |
|---|---|---|
| **DP-14:** an ordinary ideal generated by `x_1,...,x_r`, with `gamma_n(x_i)=0` for `n>N_i`, satisfies `J^[1+sum N_i]=0` | The classical PD filtration, additivity and product formulas are explicit in Grothendieck IV §1.1–§1.2 and Messing III §1. The exact numerical cutoff with this variable list was not located as a separately stated published lemma in the targeted search. | Describe it as the explicit elementary generator estimate used here, deduced from the classical axioms. The bounded not-found result supplies no priority claim. Do not treat finite generation or a uniform bound as automatic when only individual termination is assumed. |
| **DP-23:** exact-weight exponent `tm-v_p(m!)`, uniform optimality over arbitrary `Z_(p)`-algebras, least cutoff modulo `p^N`, and the `p=2,t=1` exception | **Stacks Example 23.2.3, Tag 07GN**, fully opened lines 22–26, gives canonical PD over every `Z_(p)`-algebra and the factorial valuation input. Grothendieck IV §1.3 Example 3 gives the Witt-vector and `p=2` antecedent. No opened result states the entire exact-weight, arbitrary-coefficient, least-cutoff package in the packet's form. | Attribute the canonical structure and factorial valuation to their classical sources; describe the displayed optimal bound and cutoff as the explicit quantitative refinement proved here. State the bounded not-found result, without asserting historical priority. Keep exact weight separate from the tail filtration, as the packet already does. |

Stacks primary URL: <https://stacks.math.columbia.edu/tag/07GN>; fresh full-statement opening `turn848134905view0`. It states the canonical formula but does not state this optimum or least cutoff. Thus citing 07GN alone as though it already printed DP-23 would be inaccurate.

The generator search also found a **related qualitative use**, not the exact numerical lemma: Zachary Gardner and Keerthi Madapusi, *An algebraicity conjecture of Drinfeld and the moduli of p-divisible groups*, current author PDF <https://keerthimadapusi.com/assets/preprints/drinfeld_conjecture.pdf>, **§8.7 proof, printed p. 102, and footnote 37**. I opened the surrounding passage (`turn506515467view0`, lines 8378–8396 and 8439–8440) and the downloaded text. It uses finite generation to obtain eventual vanishing of the PD filtration under its nilpotence assumption. The passage does not give the `1+sum N_i` formula. This related result is recorded as such; its surrounding derived hypotheses have not been independently reviewed or silently replaced by the packet's elementary arbitrary-ring assumptions. The retrieved author file has 140 pages; no edition date was visible on its first page, so the byte hash below identifies this snapshot.

### Exact additional search receipts

These searches were performed on 5 December 2026. A second issue of the last three initial system1 queries confirmed the output after an earlier tool output was truncated. Only the exact opened primary passages above count as positive matches.

| Engine | Query |
|---|---|
| system2 | `"divided powers" "exponential" "logarithm" nilpotent` |
| system2 | `"divided power" "nilpotent" "generators" "bound"` |
| system2 | `"divided power" "valuation" "factorial" p-adic` |
| system1 | `"divided powers" "exponential" "logarithm" "nilpotent"` |
| system1 | `"divided powers" "nilpotent" "generators" "J"` |
| system1 | `"divided powers" "tm" "factorial" valuation` |
| system1 | `"divided powers" "v_p(n!)" "nilpotent"` |
| system2 | `"divided power" "nilpotent" "finitely generated" ideal` |
| system2 | `"divided powers" "p^{n}" "n!" nilpotent` |
| system2 | `"Groupes de Barsotti-Tate et Cristaux de Dieudonné" pdf` |
| system1 | `"divided power" "nilpotent" "generators" "sum"` |
| system1 | `"divided powers" "p^t" "n!"` |
| system1 | `"divided power" "nilpotence" "bound" generators` |
| system1 | `"puissances divisées" "nilpotentes" "générateurs"` |
| system1 | `"divided powers" "nilpotent" "N_1"` |
| system1 | `"divided powers" "valuation" "optimal"` |
| system1 | `"divided power" "nilpotence" "finitely generated"` |

The relevant terminal search-result sets are `turn848134905search0`–`search7` and `turn779499508search0`–`search9`. Aggregator snippets, software documentation hits, unrelated representation-theory results and unreviewed claims were not promoted into theorem evidence. The six-page `GroupesB-T.pdf` endpoint was not used as though it contained the full book; the independently fetched 150-page `barsottitate.pdf` is the French source actually checked.

### Added source identities

Fresh raw-source fetch receipts are `external_sources/presentation_attribution/exp_bound_fetches.json` and `generator_bound_related_fetch.json`. No external source PDF or source image was copied into deliverables.

| Local source file | SHA256 |
|---|---|
| `external_sources/presentation_attribution/Grothendieck1974French.pdf` | `b5afb8080f6205759b062b371be904a5372c7992319a96825ec0dba0910c2168` |
| `external_sources/presentation_attribution/Grothendieck1974PetersonEnglish.pdf` | `136ebb7f31bc06462634758777e8b98a275b3147bd17865bdeb3f2652db208c3` |
| `external_sources/presentation_attribution/Stacks07GN.html` | `7184f08e2dfa8b2f02cc026b2b270c8ca2565198e4f6dd78b139e8b25297f01d` |
| `external_sources/presentation_attribution/GardnerMadapusiDrinfeld.pdf` | `c1447778b9455197f8f9fda0bae157c3289e8ac981e12891c8aaabe077238354` |
| `source/library/D_Messing1972/D_Messing1972.txt` | `f771aee7c961f4b8f5984d7e0fa05758c24ac0a49415977e33544d71ecf7e4e9` |

The original French title and pp. 68–71 were visually inspected from the renders `Grothendieck1974French_title.png` and `Grothendieck1974French_p64.png`–`p67.png`, all under `external_sources/presentation_attribution/`. The locator contact sheet also displays pp. 65–68. These images document source reading and are not book deliverables.

## Bibliography handoff (not merged into shared bibliography)

Reuse **`TomeAGrothCrystals1968`** for the already present 1968 entry, adding used locators §§6.2–6.3, pp. 345–348 to its note if desired. The scan's first-page extraction prints the notes credit as `I. Coates and O. Jussila`; this task does not settle the initial by biography. No new key is needed for Roby: reuse **`TomeAPDRoby1963`**, with the coefficient/reconstruction locators in `CHAPTER01_REMAINING_SOURCE_STATEMENTS.md`: Proposition-and-Definition IV.1 p. 265, Theorem IV.1 pp. 266–267 (coefficient formula p. 266), and Proposition IV.4 p. 271 with setup p. 270. Appendix I is restricted to a field of characteristic `p`.

The following two proposed entries use only metadata checked in this pass:

```bibtex
@misc{TomeAStacksPDPresentation,
  author = {{The Stacks Project Authors}},
  title = {Explicit presentation of a divided power envelope},
  howpublished = {The Stacks Project, Lemma 60.2.4, Tag 07HC},
  year = {2026},
  url = {https://stacks.math.columbia.edu/tag/07HC},
  note = {Opened 5 December 2026. Arbitrary chosen generators and all
          linear relations; the one-generator, zero-base-PD specialization
          gives the powered annihilator presentation.}
}
@book{TomeAGrothBT1974,
  author = {Grothendieck, Alexandre},
  title = {Groupes de Barsotti--Tate et cristaux de Dieudonn\'e},
  series = {S\'eminaire de math\'ematiques sup\'erieures},
  publisher = {Les Presses de l'Universit\'e de Montr\'eal},
  address = {Montr\'eal},
  year = {1974},
  url = {https://webusers.imj-prg.fr/~leila.schneps/grothendieckcircle/barsottitate.pdf},
  note = {Original scan and title page opened. Used: Chapter IV, section 1.2,
          pp. 68--69, and section 1.3, Example 3, pp. 70--71.}
}
```

This completes the requested comparison, including the added statement searches. It records exact matches, narrower classical inputs, explicit refinements and bounded not-found outcomes; none is a global mathematical novelty claim.
