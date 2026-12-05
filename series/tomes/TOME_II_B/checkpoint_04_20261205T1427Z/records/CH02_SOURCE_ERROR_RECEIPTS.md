# Chapter 2: REPORT-ready source discrepancies and corrections

Date: 5 December 2026. Worker: `/root/inventory`, GPT-6 Astra Pro. This is a bounded primary-source audit, not a priority claim and not a new independent verification of every referenced theorem. Exact artifacts and hashes appear in `CH02_CLASSICAL_SOURCES.tsv`. No external issue or message was posted.

## W1. Walker: use right exactness for the surjection

**Source.** Walker, M. E. (2007). *The morphic Abel–Jacobi map*. Compositio Mathematica, 143(4), 909–944. https://doi.org/10.1112/S0010437X07002278.

**Exact discrepancy.** In the proof of Theorem 5.7(1), printed p.931, the text calls \(J(-)\) “left-exact” immediately before deducing a quotient map from a surjection of IMHSs. Printed p.917 instead gives the six-term Ext exact sequence and explicitly states that \(J(-)\) is **right exact**. The latter is the correct property and supports the desired surjectivity. Its construction uses the vanishing of the higher Ext groups stated on p.916.

**Actual reading and receipt.** The p.917 paragraph and exact sequence were read in the primary PDF extraction; printed p.931 was rendered and inspected. PDF: `tmp_sources/walker2007.pdf`, SHA256 `43bf7e882cb69d67f9b68230342b35d5e6e3bead944e5e11508e46d7245c6302`. Render: `tmp_sources/walker2007-printed-931.png`. Relevant source rows: `CH02-CS-WALKER-FOLLOWUP`, `CH02-CS-WALKER-RIGHT-EXACT`.

**Manuscript use.** Cite Walker p.917 for right exactness, then Theorem 5.7 for surjectivity. Do not copy the p.931 wording into the proof. The result is retained; no failure of the surjectivity theorem is inferred.

## F1. FGA221: the missing sufficiency is a published prior erratum

**Source.** Grothendieck, A. (1961). *Techniques de construction et théorèmes d'existence en géométrie algébrique IV: Les schémas de Hilbert*. Séminaire Bourbaki, Exposé 221, pp.249–276. Corrected by Grothendieck (1962), *Erratum à l'exposé no.221*, p.302. [Primary metadata](https://numdam.org/item/SB_1961-1962__7__302_1/).

**Exact correction.** Theorem 2.1, source p.254, prints a necessity formulation. The first item of the 1962 erratum replaces that formulation by necessity and sufficiency. This is already the author's correction. The immediately following discussion in the original exposé also treats the sufficiency direction.

**Actual reading and receipt.** Supplied primary TeX `source/latex_sources/FGA_FR/current/fr/221.tex`, SHA256 `2485e1297c5aff1346ce7dcb031d5637778a974b47532a13de19a034d9754ee7`; the entire supplied erratum `fr/e221.tex`, SHA256 `ba1f156eea41e72646b75c956d6caf2482cedabea46911278588e1d7e103075a`, was read. Numdam's exact erratum metadata was opened. No original scan is claimed as viewed.

**Manuscript use.** Cite Theorem 2.1 together with the 1962 erratum. The criterion requires a fixed quotient source and finitely many Hilbert polynomials. Do not present restoring “if and only if” as a project correction or infer boundedness from the polynomial condition alone.

## S1. Stacks 0FDQ: the denominator-ideal cycle display has the opposite sign

**Source.** The Stacks Project, [Section 42.23, tag 0FDQ](https://stacks.math.columbia.edu/tag/0FDQ), proof of Lemma 42.23.4, opened 5 December 2026.

**Exact display and direct control.** The proof takes the denominator ideal \(I\) of \(f\) and identifies the difference of the cycles of \(\mathcal O/I\) and \(\mathcal O/fI\), in that order, with \(\operatorname{div}(f)\). For a DVR with uniformizer \(t\), put \(f=t\) and \(I=R\). The displayed difference has coefficient \(0-1=-1\); the order of vanishing is \(+1\), by the source's own [Definition 10.121.2, tag 02MD](https://stacks.math.columbia.edu/tag/02MD). Thus that cycle display needs its order reversed, or a minus sign.

**Effect on the application.** Both coherent-sheaf quotient classes are equal in the broader K-group by the two short exact sequences. Their difference and its negative therefore vanish. The proof's required conclusion—that rational relations map to zero—survives unchanged. This source is not being used to assign the opposite sign to the chapter's \(\rho_i([V])=[\mathcal O_V]\).

**Actual reading and receipt.** Complete displayed proofs of Lemmas 42.23.2–42.23.4 were read. HTML: `tmp_sources/stacks_0FDQ_ch02.html`, SHA256 `d276eafaf6c30f0aaa7287879e435854a8ed3cd41c65b9ea30c925c54ccfa16d`. The principal-divisor definitions and the positive length convention were opened on tags 02RN, 0BE3, 02RJ and 02MD. This is a local check of the displayed formula, not a claim about priority or a replacement for the source's full K-theory development.

## Previously identified issues retained with their actual scope

| Receipt | Source issue | Correct use and limit |
|---|---|---|
| `CH02-CS-BLOCH-42` | Bloch Theorem 4.1 is the preceding broader announced result | Use the proved prime-to-characteristic Theorem 4.2, p.119; do not infer a freshly audited p-primary theorem |
| `CH02-CS-SGA-XVI22-FLAG` | Supplied XVI, Corollary 2.2 omits local constancy in its wording | Cite XVI, Theorem 2.1 with locally constant constructible coefficients; this is a supplied-text flag, not adjudication against an unopened original scan |
| `CH02-CS-WALKER-61` | Walker 6.1 cites Friedlander 4.5 for the existence input | Published Friedlander input is Theorem 3.4, p.1082; Proposition 4.5 constructs a different class |
| `CH02-CS-NAGEL-313` | Nagel 2002, Theorem 3.13 omits \(c\le n\) | Retain the restriction explicitly supplied by the opened 2004 version |
| `CH02-CS-ACMV-EX49` | ACMV 2023, Example 4.9 pulls back a divisor to \(T\times\mathbf P^2\) while using codimension two | That pullback has codimension one; multiply by the hyperplane class for codimension two, or use the chapter's \(\mathbf P^1\) example. The main miniversal theorem is unaffected |
| `CH02-CS-MUMFORD-BOUNDED` | OCR changes the isotropic dimension bound on p.203 | The inspected original says at most \(n\); the boundedness consequence is retained |
| `CH02-CS-GRIFFITHS-1969-UNAVAILABLE` | IAS attachment identity does not match the cited 1969 Annals Part II | It serves a distinct 1968 article; use the opened Clemens attribution and disclose that the intended original was not obtained |
| `CH02-CS-STACKS-02RV` | The introductory adequate-equivalence sentence says coarsest | The wording issue was already raised in source comment 11724, dated 30 August 2026; it is not used in the localization proof |

## Editorial route correction

The initial source map designated Bloch Proposition 3.7 as optional because the uniform specialization proof could establish the desired conclusion. The current task requires preserving both inherited methods. The source table now says so, and the original rationale is retained as history. This is a change to the audit's editorial choice, not a newly discovered defect in Bloch's theorem.
