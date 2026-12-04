# Validation of the cycles contribution

Status at 3 December 2026: stable for parent assembly.

## Main-statement coverage

| Current paper | Complete main assertions | Registry identifiers |
|---|---|---|
| E_IIIA_02_HEIGHTS | A–I | A020–A028, in mathematical narrative order |
| E_IIIA_03_INCIDENCE | A | A010 |
| E_IIIA_04_SURFACES | A and Corollary B | A033 and A031 |
| E_IIIA_07_LOCAL | A–Q | A061–A077 |
| E_IIIA_08_CHOW | A–B | A051–A052 |
| E_IIIA_09_BRAUER | A–D | A040–A043 |
| E_IIIA_10_HEIGHTS | A | A093 |

All 36 main assertions have a statement and proof explanation. Additional cited propositions, background facts, examples, open questions and historically refuted assertions have separate identifiers. There are 90 distinct result tags and 90 result rows, with 201 check events. Every citation key in the fragment has an entry in the supplied bibliography (26 keys). Environment counts were checked and match.

The local-symbol section adds the explicit regular-model calculation, Pépin comparison theorem, principal-divisor norm evaluation, product-formula descent, P1 example and normalized projective height bounds. The endpoint labels requested by the parent are sec:heights, sec:localsymbols, sec:brauer, sec:localcycles and sec:formalheights.

## Finite checks

Running `python work/cycles/check_calculations.py` passes seven exact computations. The output is stored in computation_results.json. It checks eleven associated result identifiers. These are arithmetic checks of displayed finite calculations, not a formal certificate of the general geometric results.

## Source audit

External sources are stored only under sources_external/cycles. source_receipts.json records the retrieved URL, SHA-256, exact passages used and scope of reading. The unsuccessful Harvard Spink fetch is retained as a failed retrieval; the actually read arXiv v1 is separately documented. The primary-source locators that required corrections or additional care are Spink v1 Theorem2.5/Corollary2.6, Kahn pp.1049 and1068–1071, Stienstra's scanned Theorem1/§3.9, and the published Pépin numbering.

The supplied-source historical independent readings are explicitly distinguished from this run's targeted checks. In particular Corollary B of the surface paper was added after the 30 November Claude reading; its recorded independent check is the separate GPT-6 Astra norm/equivalence reading on 3 December. Unknown historical reproof dates remain unknown.

## Final assembly gates

Root owns whole-volume proof/status review, the full archival cote audit, final cross-references, BibTeX/LaTeX compilation, overfull-box repair, rendered-page inspection and packaging. This contribution has no standalone published PDF. The five in-preparation citations are listed in to_post.json. No fetched source PDF, extraction, scan or raw source inventory may enter a returned ZIP.

Final status-tag pass added A035 for the explicitly named finite-field Bertini input, with Poonen Theorem1.1, a published-source receipt and a scoped statement/proof-overview check. Other theorem blocks carry their tags immediately after the displayed statements or their proof explanation; the local-cycle section states the common proved/independent-reading status before its grouped assertions.
