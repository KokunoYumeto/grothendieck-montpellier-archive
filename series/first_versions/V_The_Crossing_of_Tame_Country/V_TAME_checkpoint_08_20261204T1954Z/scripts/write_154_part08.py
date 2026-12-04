from pathlib import Path
import csv

B = Path('/workspace/scratch/ee2aa507d31a/deliverables')
rows = [
    (127, 'Continues the bank and ribbon experiments with individually labeled strip crossings.', 'The upper strip compares primed and unprimed intervals p through z; stars, a polygonal boundary and a four-lobed neighborhood follow. The boxed symbols σ₁, σ, σ₂, σ₀ anticipate the later frame operations but have no defining relations on this sheet.'),
    (128, 'Draws chains of attached disk charts and altered boundary contours.', 'Three successive rounded charts, a four-point spherical sketch, strand-filled disks and a four-direction local diagram compare possible seams; no proposition is stated. The inverted job log is incidental.'),
    (129, 'Superimposes polygonal and star-shaped local neighborhoods.', 'Six dark quadrilateral patches mark selected crossings in the main graph; further fans and a hatched vertex disk explore how thickened graph pieces meet. Pale reverse-side marks do not add a separate mathematical claim.'),
    (130, 'Compares several full disk charts with marked rims, bands and critical points.', 'Paired central arrangements, tangent disks, two lower-left disks and a retraced boundary show alternative continuations and shaded collar pieces; the extensive drawing contains no verbal proof or new numerical statement.'),
    (131, 'Compares interval counts on two complementary boundary portions.', 'The displayed sum (α+σ+1)/2+(β+σ+1)/2 differs from α+β+σ+1 by (α+β)/2; the claimed lower bound 1 requires α+β≥2. The geometric counting argument is only sketched.'),
    (132, 'Tracks cyclic labels through local transitions and changes in polygon size.', 'Numbered disks and primed sequences compare 2(n−1) labels with two added endpoints, giving 2(n−1)+2=2n; ζ-indices and powers of u suggest the shift n−1 but do not yet define a complete transport rule.'),
    (133, 'Defines spindle orientation torsors and reverses a stable-position circuit.', 'For bank torsor a and endpoint torsor σ, Ω≃a∧σ and the ambient orientation torsor Ω′≃Ω∧σ≃a. In the illustrated eight-state circuit, reversing both the chosen bank and line orientation reverses the circuit while retaining the local surface orientation.'),
    (134, 'Collects small arrangements with region labels and local replacement curves.', 'Three- and four-line drawings carry labels 3, 4 and 5, while disk charts mark selected boundary and interior points; without a legend these labels do not establish a general facet-count formula.'),
    (135, 'Interprets additional frame involutions by global and local spindles.', 'The sequence σ₁, σ, σ₂, σ₀ has commuting consecutive pairs. The central symmetry σ is distinguished from σ₀; σ₁ is related to a stable position with two anticonsecutive triangles, while the remaining orbit interpretation is unfinished.'),
    (136, 'Proposes a cell and frame dictionary for the new surface.', 'Faces correspond to stable positions, edges to semistable positions and vertices to critical positions; frames are presented as (D,s,ω,ω̄). The rule sending a frame to an oriented stable face stops before its construction is completed.'),
]
with (B / 'reading_rows/154.tsv').open('a') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    for n, a, b in rows:
        w.writerow(['154', f'his_french/154/154_scan{n:03}.tex', a, b, 'sec:deployment'])

flags = [
    (132, '138', 'The tenth boundary label is 40.', 'Likely 10.', 'The same circular diagram labels its other boundary points 1 through9, and adjacent panels explicitly track a ten-step labeling. The transcribed40 breaks that sequence.', 'likely'),
    (132, '231', '2(n unsure{−|+}1)+2=2n.', 'The sign must be minus: 2(n−1)+2=2n.', 'The plus reading would give2n+4 and contradict the displayed equality; the neighboring critical-polygon discussion also uses2(n−1).', 'sure'),
]
with (B / 'flags/154.tsv').open('a') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    for n, line, a, b, c, d in flags:
        w.writerow(['154', f'his_french/154/154_scan{n:03}.tex', line, a, b, c, d])

with (B / 'READING/154_working.md').open('a') as f:
    f.write(r'''

## Scans 127–132: detailed boundary experiments and a local interval comparison

The diagram run continues before the next conceptual restart. Scan127 labels corresponding intervals on a narrow strip p,p′ through z,z′, places paired crossings at selected positions, and follows several possible transverse strands. Its additional star neighborhoods, polygonal outline with gaps at marked points, and four-lobed thickening are further tests of local continuation. The boxed sequence σ₁,σ,σ₂,σ₀ is not yet a definition; its meaning is supplied later. Scan128 compares three adjoining rounded charts and several independently drawn strand-filled disks. Scan129 superimposes polygonal and star-shaped graphs, marking six dark quadrilateral crossing patches and comparing small vertex disks and open caps. The faint reverse-side printing and show-through are part of the supplied transcription, not mathematical premises.

All411 lines of130 were read in four bounded batches. Its upper-left open graph, central pair of indented disk charts, upper-right pair of tangent disks, two lower-left disks, single pencil chart and lower-right retraced boundary are distinct panels. Hatched bands and dark marked pieces record potential collars and seam choices. There is no verbal statement from which a common equivalence or a global extension theorem can be extracted. The drawings are evidence of the sustained testing of conventions, and should appear in the reconstruction as such, rather than disappear because they are large.

Scan131 contains a small explicit calculation. For interval counts written α,β,σ, the two halves contribute

\[
\frac{\alpha+\sigma+1}{2}+\frac{\beta+\sigma+1}{2}
=\frac{\alpha+\beta+2\sigma+2}{2}.
\]

The comparison count is α+β+σ+1. Subtracting the displayed sum gives (α+β)/2. Thus the suggested inequality is equivalent to α+β≥0, and a difference at least1 requires α+β≥2. The sheet does not fully identify which arc classes are being counted, nor prove that each half-count is integral. Those geometric and parity hypotheses must be supplied before using this as an enumerative result. It resembles the earlier comparison of ordinary arcs outside two privileged portions, but it does not explicitly identify its α,β with those older variables.

Scan132 labels boundary points and transported positions in much greater detail. One disk follows1 through10 and writes11=1; other panels use primed points and a distinguished inserted0,0′ pair. A rectangular strip lists the two orders1,…,5 and1′,…,5′. The separate indexed circle writes ζₙ₋₁=ζ′₀, and later lines list powers of u beginning at uⁿζ₀ and refer to uⁿ⁻¹. These are attempts to encode the shift caused by passing a critical position. The one unambiguous size calculation is2(n−1)+2=2n: the uncertain sign in its transcription must be minus. Another diagram's40 is very probably10, given the surrounding complete sequence. The differing endpoints of the power lists remain unresolved scratchwork; they are not enough to assert one globally consistent monodromy formula.

## Scan 133: spindle torsors and reversal of a circuit

A spindle is treated as a bigon with two banks and two ends, attached to a critical relative position together with a chosen contact vertex. Let a be the two-element torsor of banks and σ the two-element torsor of ends. Let Ω denote its orientation torsor. Here ∧ is the contracted product of two \(\mathbf Z/2\)-torsors: simultaneous reversal of the two inputs represents the same output. A bank and an end orient the spindle, giving

\[
\Omega\simeq a\wedge\sigma.
\]

The local ambient orientation torsor Ω′ at the spindle's vertex is identified with Ω∧σ, hence with a. Choosing one bank D trivializes a and identifies Ω with σ and with the orientation torsor ω of that chosen line. These are identifications dependent on the stated extra choices. The last paragraph of the sheet also describes a spindle orientation together with a distinguished end; that retained end is necessary when comparing Ω with Ω′. It would be incorrect to discard the end and simply identify the two torsors.

The long second drawing follows an eight-state circuit D₁,…,D₈,D₉=D₁. Its starting data are a nonstable position D, a contact point s∈S_D, a choice of one-step generization or bank ρ at s, and an orientation ω of D. The latter orders the successive triangle sweeps. Given ρ, ω determines an ambient orientation ω̄ at s. Reversing both ρ and ω reverses the circuit, while preserving ω̄. This is the interpretation assigned to σ₂ on frames. The source alternates the descriptions “critical position” and “nonstable starting position” on this sheet, so the exact permitted range of D must remain attached to the local construction; the formula is not a justification for identifying every earlier type of critical completion.

## Scans 134–136: four involutions and the proposed cell dictionary

Scan134 is a collection of small line arrangements and disk tests with region labels3,4,5. Those labels have no accompanying definition on the page. They can support the account of the small examples under exploration but cannot establish a general chamber enumeration.

Scan135 continues the spindle interpretation by calling (D,ω̄,ω) a pinning of the corresponding bigon. It first asks whether σ₀ is the operation opposite to σ₂ on the two distinguished elements of a frame, then rejects that identification. The relevant operation is instead σ, central symmetry about the frame's origin. Four involutions are now arranged in the order

\[
\sigma_1,\ \sigma,\ \sigma_2,\ \sigma_0,
\]

with consecutive pairs commuting. This means the three indicated adjacent commutators vanish; it does not say all six pairs commute. The usual noncommuting face/vertex rotations are still available.

The quotient by σ₁ is tentatively interpreted through an angular sector associated with a stable relative position and two closed triangles described as anticonsecutive. Sweeping the two triangles produces two quasistable positions, each with a line orientation and an ambient orientation at its contact vertex. A chosen orientation of the intervening bigon induces those orientations. On the local spindles σ₁ is called central symmetry. The larger orbit quotient by the pair (σ₁,σ) still requires interpretation, and the final correspondence table is tentative. Thus the page gives several precise local actions but not a finished global flag system.

Scan136 repeats the consecutive commutation relations and proposes the following cell dictionary: stable positions are faces, semistable positions are edges, and critical positions are vertices. Oriented cells retain the corresponding line orientation. A frame is written (D,s,ω,ω̄), where D is critical, s∈D∩S, ω orients D, and ω̄ orients the ambient surface at s. The map from such frames to oriented stable faces is begun and then stops after saying that the stable position is to be obtained by a procedure. No procedure is actually completed on the sheet. This is an important boundary between the proposed combinatorial data and the missing reconstruction map.

**Current primary coverage:** all supplied scans001–136 except absent011 and099;134 authored page rows. Next unread:154_scan137.tex. Secondary material remains deferred.
''')
