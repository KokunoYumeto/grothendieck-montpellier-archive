# Arithmetic-domain editorial and verification limits

## Resolved for this delivery

- Every distinct main theorem of the two assigned own papers and the two volume papers appears in Chapter 4. `MAIN_THEOREM_COVERAGE.tsv` maps nineteen occurrences, including the posted duplicate of the polyhedron paper, to their stable result IDs. Stronger all-odd support, exact envelope, full symmetry, function-ring, faithful-period and descent theorems are not replaced by the earlier special examples.
- The chapter states additive generation by units, fibrewise affine spanning, global signs rather than all square roots of one, the difference between finite étale and finite flat vertex schemes, and the characteristic-two square exception explicitly.
- All relevant current-source statuses were checked against primary live sources. A supplied title/date is not itself treated as evidence of public availability. Ji–Voight is labeled an announcement because no proof manuscript was obtained. Graham's uniform classification is conditional. The positive KKO certificates were not replayed. Hua and Graham formalization claims are attributed to their sources and not counted as current-run Lean checks.
- The 2026 Mondal–Venkata Balaji paper is a published primary continuation. The author preprint's Theorem 3.1 proof was read; the publisher confirms volume 136, article 20, published 17 July 2026. Some gluing machinery is invoked from a thesis not independently read, so this is a targeted proof check, not a complete reconstruction of every prerequisite.
- The literal Voight–Wu Proposition 5.2.5 uniqueness issue is confined to `NEW_FINDINGS.md`. Its exact assumption, quotient constraint, orientation distinction, trace/norm checks, source URL and SHA-256 are recorded. The chapter makes no use of that uniqueness assertion and does not describe the main equivalence as refuted.
- The broader current class-group and Dirichlet-GRH discussion is cross-referenced to `sec:arithmetic-current`; it is not duplicated as an input to integral polygon theory.

## Source publication and historical reading still requiring editorial action

The three unposted project papers are explicitly marked *in preparation* in the bibliography and `TO_POST.tsv`. The final volume may cite them in that status, but posting them with matching title/version and checking records would make the strongest statements externally reviewable. The older posted polyhedron paper alone does not supply all the all-odd, moduli, descent or basis-envelope results used here.

Five transcription/interpretation flags are recorded without changing the source. The dimension in cote 70, scan 116 and the characteristic-two order summary require a look at the scan; neither is resolved by silently choosing the reading most convenient for the exposition. The swap-matrix determinant, missing polynomial-ring variable and repeated beta factor are concrete mathematical reasons for the other three flags.

Vince's 1983 source could not be retrieved: the primary author page says its PDF was removed. Its exact theorem locator is inherited from the supplied polyhedron paper, not represented as a fresh reading. The needed coset criterion is independently proved in the chapter, and Monson–Schulte's group definition was read. The bibliography retains Vince as historical background with this explicit reading limitation.

## Mathematical limits

The 78-vertex finite distance/incidence table has not been independently reenumerated during this run. The complete proof was read, the fold and universal coordinate argument checked, and the source's finite calculation retained with source-only status for that remaining step. The nine-model computation is fully independent and exact. Bounded norm-count checks stop at odd level 61; the all-level theorem uses the written proof.

The archival quadratic packets are not claimed to have received a line-by-line proof audit throughout. The exposition covers their central structures across all IV.6 cotes: quadratic versus symmetric forms, value lines, quadratic covers and their affine envelopes, discriminant/parity, normality, invariant quadrics, rank-four Azumaya algebras, the integral PGL2/SO3 dictionary, isotropic flags and characteristic classes. Large equivalence diagrams and the full contracted-product programme remain precise future comparison tasks.

No human checked the present chapters. No source formalization was executed by this domain. The independent Python computations and the actual targeted proof readings have separate records. The phrase *independent reading* describes a fresh check of the source argument; it does not mean proof reconstruction without access to the candidate proof.

## Packaging

Only authored chapters, records, programs and their small audit outputs belong in the delivered archive. Do not copy `work/rings_sources/` or any unchanged supplied source into it. `SOURCE_READS.tsv` contains the hashes and primary URLs needed to identify fetched sources. The saved Hua text hash identifies a web-tool extraction, not the unavailable raw PDF. Passage source hashes and exact line ranges are recorded; the six selected page rows were compared in French and English.
