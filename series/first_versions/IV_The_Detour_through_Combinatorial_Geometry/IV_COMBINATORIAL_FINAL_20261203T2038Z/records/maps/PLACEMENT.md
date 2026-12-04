# Maps-domain placement and integration

## Modules

The three modules form one sequence and should be input in this order:

1. `chapters/01_maps.tex`: geometric courses and finite-set language; convex/root-system foundations; flags; exact recognition; algorithms; morphism and incidence-cascade classifications.
2. `chapters/02_triangulations.tex`: all four stronger TRI family main theorems; exact kernel and cover tower; torus boundary example and finite congruence test; primitive-vector additive presentation; conditional distance theorem and marked genus-fourteen counterexample; all operations main theorems; current arithmetic comparison.
3. `chapters/03_cubic_nets.tex`: trivalent graphs versus cubic-surface incidence; recent circuit-double-cover comparison; 27 lines and E6; both NET main theorems; LIFT classification, automorphisms, and binary-projection limitation.

There are approximately 10,300 whitespace words, including mathematical source. No source file or borrowed image is copied into these modules. The three TikZ diagrams (flag chamber, two link orders, E6 labelled simple roots) were authored in this run. The seven `hispassage` markers select exact aligned French/English source passages for the special reader only.

## Bridges and boundaries

- Cotes 74 and 76 are the actual anchors for the net/lift and admissible-filtration discussions in the Book IV map. Their finite mathematics is included here. The profinite operations of cote85 and the current GT/dessin comparisons are explicitly bridges to the arithmetic fundamental-group material; no identification of E with GT is made.
- The general-ring regular-figure contribution belongs to the rings domain. This contribution's convex and root-system section is introductory; it does not duplicate that domain's representation and residue reconstruction theorems.
- The root agent owns the separate current convex-geometric outlook. The three assigned papers on inscribability, cocircuit diameter, and the dimension-14 Hirsch counterexample are intentionally not duplicated here.
- The finite m=5 TRI paper is subsumed by the stronger volume family statements; its numerical example remains. FLAGS A/B are subsumed by the volume's five main statements. Operations Theorem A is restated in the stronger volume form; the tetrahedral theorem includes all three action levels and the full profinite image order.
- The definition of restricted isotopy requires the codimension-one local-homeomorphism condition at every time. Keep that sentence if reorganizing the morphism theorem.

## Integration requirements

Use the common theorem environments, natbib, amsmath/amssymb, and TikZ. Local custom commands are only `mapsInn` and `mapsEpi`, provided at the start of chapter01. No source code execution is needed to compile the chapter files. Bibliography entries are all prefixed `maps_` and are in `maps.bib`.

The final PDF inspection belongs to the merged root build. The numerical checker is a task-authored independent program and may be included in the output ZIP; fetched primary PDFs under `work/maps_sources/` must not be copied into the deliverable.

## Honest reading limits

All assigned main statements and mathematical proofs were read, including the stronger volume successor results. The exact finite checks are logged separately from the proof readings. Classical results retained as inputs without a fresh complete proof reading include Edwards, Thompson, the Novikov family, Roman'kov, and Wohlfahrt. For those, the ledger says exactly what was read or independently reconstructed. Roman'kov's publisher statement was verified live; the attempted direct PDF download was denied with HTTP403.

Hua's live primary PDF was read at Theorem56.1 and its reconstruction/counterexample proof, and at Theorems59.2–59.4 with their proofs. No Lean repository was built, and no new formal verification is claimed. The live record date and the PDF's revision text differ in presentation; the fixed identifier `2611.00125v3` is the authoritative locator used here.

All twelve assigned current Hexagon texts were screened in their supplied versions. The TRI and operations proofs were read fully, the Schneps–Tiwari degree-seven and descent arguments were targeted proof reads, and the others were statement-level screens outside the finite results' dependency chain. Live primary records confirmed ten of the twelve; direct records for 2612.00260v1 and2612.00262v1 failed to load, so their supplied-text status is distinguished from independent live confirmation.

The extra current primary preprint by Radek Hušek and Robert Šámal, arXiv2607.24724, was read through Theorem1.7 and its proof in Section3.1. Only the three-edge-colourable circuit-double-cover bound is used. Neither the general cycle-double-cover theorem nor its claimed Lean formalization is certified here.
