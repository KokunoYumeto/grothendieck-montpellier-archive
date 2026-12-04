# Unit 041 writer audit

Status: **WRITER PASS — independent audit pending.** Writer: GPT-6 Astra Pro, maps_writer, inherited effort. Date: 4 December 2026.

Frozen source: `chapters/041_convex_faces_and_polarity.tex`, SHA256 `a59d9d8df63d4175e7c244bcee8aa24319125b65ad26c1224402d3243644e487`.

Standalone PDF: `tmp/unit_builds/041_convex_faces_and_polarity/041_convex_faces_and_polarity.pdf`, SHA256 `1945e427c4216b9b602df3a5d774391eb1128e89db30133264d52594e6e75da0`, 19 pages, 254970 bytes. The parent supplies final book cross-references and the integrated bibliography; standalone placeholder entries and unresolved other-unit references are intentional tooling output.

## Coverage and actual source work

All 21 original destinations are treated: sixteen manuscript leaves and five ideas. The complete bilingual leaves and all sixteen exact source renderings were consulted. `work/041_writer_rows.tsv` gives distinct manual treatments for these rows, seven added literature entries, seven current/superseded/excluded field decisions and two pre-existing passage hooks. The reader-plan obligations are all explicit: triangle joins, disk minus one extreme point, negative-threshold square polarity, all origin/endpoint qualifications, tetrahedral diamonds and the projective-convex convention question.

`work/041_source_reading.md` and the three fetch receipts distinguish actual proofs from front matter, metadata, failed downloads and screened leads. The used Ziegler and Rockafellar classical proof passages were read. Weis is cited in its actual 2025 publication. Gleason–Hubard's complete used published proofs and all 33 pages of Dobbins's actual author version were read, with exact version-specific locators. The older arithmetic and necessary-flatness inputs in Dobbins's stamp are identified dependencies; no original-source rereading of those external inputs is claimed.

The current-field check was substantive. Pavlík v3, dated 29 November, changes attribution and realization discussion from the superseded v1; the chapter follows the actual revision and retains unrefereed standing. Scott's September v1 directly addresses Weis's published open problem; all used generated-face, cone-intersection, difference and appendix dependencies were read at the actual source before inclusion. Broader claims in those preprints are not silently imported. Two adjacent abstract-level leads are excluded with explicit limits on consultation.

## Expert review

Definitions and sign conventions were checked through every construction. Ordinary faces are distinct from their relative-interior strata and from codimension-one facets. All finite-dimensional and finite-face topology hypotheses are stated. The line-extension formula, active inequalities and compact extreme-point reduction agree. Separation assumes nonempty C before selecting its closest point. Empty polyhedra, lineality rays and unbounded generators receive explicit treatment.

Polarity consistently uses lower threshold minus one until the conditional Cayley subsection, which separately defines the positive dual and positive dual face. Affine and polyhedral duality retain the nonempty origin-avoiding domain; full empty/top duality uses bounded full-dimensional polytopes with interior origin. The nonexposed tangent example prevents extension of the all-face statement to arbitrary closed bodies. The supporting-flat statement includes nonempty relative interior in the flat; the broader source candidate is outside the chapter.

The arbitrary-dimensional comparison defines algebraic relative interior and strong minima before use. The generated-face proof treats a whole convex set, not just one point. The intersection proof includes both common rescaling and the anchor step that justifies restricting a minimum from C to C intersect D. The difference proof first proves the factor minima/maxima are nonempty. The finite-support simplex and two free-coordinate factors show why the result extends beyond a one-point argument; the infinite interval family shows its precise boundary.

The abstract interval construction includes sections and strong flag connectivity, not only face counts. The pole-axiom proof explains the singleton step and order recovery. The Cayley proof is conditional on the explicit normal/cone incidence condition; that condition is checked directly for cubes. The exact square realization recovers all incidences. The Dobbins obstruction is classical and published, with its finite inequality certificate and the stamp mechanism explained. No universal convex realizability is inferred from the abstract construction.

## Exact verification

`checks/041_convex_examples.py/.json` passes all 22 records. They include 7744 barycentre pairs among 88 triangle points; 121 square/diamond radial pairs; 159 points-plus-rays decompositions; eight proper polar face pairs; every interval, diamond, flag component, meet and join in triangle, tetrahedron, square and cube face lattices and their interval polytopes; exact cube normal-condition witnesses in dimensions 2,3,4; all vertices, edges and facets of the three-dimensional square interval realization; Dobbins's D4-conjugated matrix and positive left kernel; all twelve faces of a cut pentagon; 1415 rational cone-averaging cases; and nine difference orders. General statements also have separate explanatory proofs; these finite checks are not substituted for them.

Two bounded source candidates are isolated in `work/041_new_findings_amendment.md`: scan 87/029's broader arbitrary-flat wording, and Pavlík v3's weak closed-edge-projection condition. Their exact examples are checked, but independent confirmation is pending. A removed v1 sentence is a superseded-version qualification, not a current discovery. The separate recent-results index identifies the current preprint claims for the parent's opening index.

## Reader and page review

The exposition proceeds from line segments to face order, separation, polarity, intervals and current extensions. It includes fully worked triangle, disk, square, unbounded strip, tetrahedron, infinite simplex, interval-polytope, cube and twelve-gon examples. Each change of category or sign is explicit. The distinction between the dimension of an interval as a face lattice and the dimension of a face in the interval polytope is stated before either is counted.

All nineteen pages of the penultimate build were personally viewed and read. The final review repaired two missing spacing commands, added a nonemptiness hypothesis and explicitly defined the positive dual face. Final pages 4,7,15,16,17,18 were personally re-viewed; the other thirteen pages are pixel-identical to their already viewed versions. `work/041_layout_metadata.json` records final hashes and comparisons. No clipping, overlap or unreadable formula remains. The final build has no overfull boxes or missing characters, and the final exact ten-word overlap scan returns zero.

## Handoff

The source is frozen for rings_writer's independent audit. All fragments remain separate from global registers and OUTLINE. The parent controls merge, both final versions, whole-book review and checkpoints.
