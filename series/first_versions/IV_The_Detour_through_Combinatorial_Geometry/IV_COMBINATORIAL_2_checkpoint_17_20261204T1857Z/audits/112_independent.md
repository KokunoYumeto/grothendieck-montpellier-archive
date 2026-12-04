# Unit 112 — independent audit

**Decision: PASS for the stated, attributed mathematical treatment.** Auditor: GPT-6 Astra Pro, inherited effort, continuation root; writer: quadratic_writer. Date: 4 December 2026. This is an independent review of the chapter and its stated dependencies. It is not a claim that the source manuscript has become refereed, nor that its separate large Magma/SageMath/FLINT certificates have all been rerun.

## Exact accepted state

- Main source: chapters/112_modular_isolated_points.tex, SHA-256 `98dbb0cff0d484a4ea994c00ebb13491397a37c4d0109d6916b856d4269e4a75`.
- Standalone PDF: 31 pages, 374653 bytes, SHA-256 `08c5db79bbff20c7f982e04a1597f22d9e929f28ec8925b1f936ef2c38e06ff6`.
- All 31 final PDF pages were rendered anew and personally inspected by root, including the revised pages3 and5. All formulas, tables and page boundaries are readable; no overfull boxes or missing characters appear in the build report. The temporary bibliography and external cross-unit reference placeholders are features of the standalone wrapper and must be resolved at global assembly.
- Fresh root ten-word comparison against the supplied French/English corpus found zero matches.
- All94 assigned/additional row decisions are written individually in `112_independent_rows.tsv`; none was inferred solely from the writer's claimed coverage.

## Actual reading and proof comparison

Root read the entire authored chapter and the entire 1309-line original Hexagon2611.00884v2 paper in consecutive reads. A truncated source interval near1160–1177 was explicitly reopened. All92 labelled source statements, both baseline assignments, and the unlabelled examples/tables were compared. The exact additional primary proof scopes and original formula-page inspections are recorded in `work/112_root_source_reading.md`; the source-fetch receipts pin their versions and hashes.

The review includes the complete used BELOV isolation proof; Streng's integral modular-unit lattice argument; Yang's local transformation formulas; CGPS's complete Section8.2 finite/infinite reduction; the relevant Deligne–Rapoport local model proof; Gross's canonical Igusa form and special-fibre propositions; Fisher's Klein, representation and Kummer-model proofs; Bourdon–Clark's reduced-Cartan reciprocity bridge; Baker–Rabinoff's algebraic/tropical Abel–Jacobi comparison and diagrams; Kato's rank-zero implication and final proof step; the unconditional rank-zero part of SporadicCubic; DHJO's integral degree-pairing results; the complete scientific text of Derickx–Najman's current X0 classification; the actual published cubic-point model at level65; and Lee's current primitive-point, genus0-image and projection/algorithm proofs, including AppendixA. Reading a proof using a deep theorem is not represented as a re-proof of all its antecedent machinery.

## Repairs required and accepted

1. The Hecke argument now states the complete special-fibre inequality `d < S_p/Q_p <= S_p/(p^2+1) <= geometric gonality of the reduction`. Characteristic-zero gonality alone would not ensure the unique-divisor specialization used there.
2. The initial elliptic-incidence statement explicitly retains `d < S_p/(p^2+1)`, with the later nonnegative-trace/two-prime extension distinguished.
3. An extraneous comma in the Frobenius-square superscript was removed.

The final source and final rendered pages confirm all three changes. No further mathematical defect was found in the chapter's stated scope.

## Independent exact work

Root authored `checks/112_root_computations.py` independently of the writer's program. It passes28 exact checks. The only imported numerical objects are the two degree57 norm polynomials from the pinned source record; their construction is not claimed reconstructed. Root's own modular-polynomial implementation proves their irreducibility modulo11 and29, and exact factorization modulo2 gives distinct squarefree patterns9+48 and9+15+33. Other fresh checks compute four class numbers by reduced forms; the level83 elliptic point counts and zero support; the205 and52 deductions; the two odd-endpoint equalities at231/303; all four base36 divisor-enumeration sizes; and the level121 ramification/determinant/genus numbers.

The writer separately reconstructed the small Hurwitz/Brandt matrix, prime-unit contacts, CM local orbits, finite-field points, Euler coefficient and Tate examples. The source's table program was run at its pinned revision and its full output hash agrees; a conservative replay omitting the stronger117/123 block gives the same yes/no/unresolved decisions. These checks do not certify every external differential-jet, winding, norm-polynomial or number-field computation. The chapter consistently identifies those as source certificate inputs. Independent acceptance applies to this transparent account and its deductions, including the author's unrefereed/not-fully-checked disclosure.

## Mathematical conclusions preserved

Isolation, sporadicity, geometric gonality and minimum density degree remain distinct. The finite cusp-group proof, double-cover test and CM fixed-point construction are complete. All exceptional composite-level mechanisms are developed: logarithmic differentiation at117, determinant descent and W19 exclusion at121, residue separation at123, a tropical tangent obstruction at138, the faithful Igusa character at180, local CM orbits and two-component gonality at210/420, and the final rational unmatched node at231/303. The prime-level constructions prove the stated isolation and bounds; they do not resolve sporadic existence at83 or131. Lee's rational non-CM j-invariant algorithm addresses its own finite primitive-point problem and is not misapplied to that unresolved global question.

## Global integration obligations

Carry the writer's and auditor's source, bibliography, field, check-event and passage fragments into the controlled merge. Preserve all explicit source-version qualifications. Inspect the eventual full-book running headers and resolve all references/bibliography entries during the separate whole-book build and every-page review. This unit acceptance does not stand in for either final PDF inspection or either required full-book reading.
