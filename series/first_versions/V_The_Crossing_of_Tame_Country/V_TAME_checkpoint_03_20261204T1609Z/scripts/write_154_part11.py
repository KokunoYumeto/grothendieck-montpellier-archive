from pathlib import Path
import csv

B = Path('/workspace/scratch/ee2aa507d31a/deliverables')
rows = [
    (155, 'Classifies elementary sweeps by the number and placement of vertices in the swept band.', 'With no other vertices or line traces present, the one-vertex move has a noncritical lower state; the two-vertex and three-vertex moves preserve criticality in both directions. An alternating seven-vertex picture illustrates the proposed odd general case.'),
    (156, 'Tests the sweep patterns with long lenses, alternating banks and local detours.', 'The upper directed family and lower two-bank profiles display the geometric support of elementary sweeps; the final three-vertex panel explicitly restricts the upper bank to a and the lower bank to b,c, without supplying a general induction.'),
    (157, 'Makes the local frame sign changes explicit and compares two orientation conventions.', 'For the tuple(D₀,β*,ω*), σ flipsβ*, σ₀ flipsω*, and σ₂ flips both, hence σ=σ₂σ₀. The drawing records ρs=σ₂σ₁, ρf=σ₁σ₀ and distinguishes ω=α∧β from ω*=−α*∧β*.'),
    (158, 'Compares the orientation torsors of a projective triangle and its dual triangle.', 'Associated triangle orientations are chosen compatibly with the correspondence between local orientation at a point and orientation of the dual line; local triples(α,β,ω) and(α′,β′,ω′) have opposite association signs in the depicted comparison.'),
    (159, 'Examines band gluing, endpoint permutations and three-strand continuations.', 'Rectangular and rounded charts label u,v,u′,v′ and a,b′,a′,a, then compare their strand continuations with a lower thickened junction; no formal equivalence or global map theorem is stated.'),
    (160, 'Records a wholly canceled correction sheet about exceptional facets.', 'The canceled text replaces φ⁻¹(X₁) by L∪K₀, proposes multiplicity symmetry at principal branches, assigns privileged banks and pushes exceptional boundary arcs into the face interior. Cancellation prevents treating these as final corrections.'),
    (161, 'Tracks named boundary strands through paired fans and rectangular gluings.', 'The diagrams compare crossing routes and glue fans with indices0–5 and their primed partners, retaining labels a,a′,b,b′,x,x′,y,y′; they give local matching tests without a proved global endpoint rule.'),
    (162, 'Compares shaded arrangement regions, dual banks and alternative cap models.', 'A five-strand disk, paired ovals and half-disks, and lower interlaced rectangular traces test how bank orientations α,β,ω are transported; no further proposition or proof is written.'),
]
with (B / 'reading_rows/154.tsv').open('a') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    for n, a, b in rows:
        w.writerow(['154', f'his_french/154/154_scan{n:03}.tex', a, b, 'sec:deployment'])

with (B / 'READING/154_working.md').open('a') as f:
    f.write(r'''

## Scans 155–156: elementary sweeps and the limits of the local tests

Scan155 separates three elementary band moves. In type I₁, a single old vertex a lies on one of the two proposed positions, and no other old vertex or old-line trace occurs in the depicted region except the lines through a. The move is asymmetric and position1 is explicitly declared noncritical. In type I₂, two vertices a,b occur on opposite banks, with their joining trace among the old lines; the move is symmetric and position1 is critical if and only if position2 is critical. Type I₃ has two contacts a,b on one bank and c on the other, linked by the indicated traces. The picture is asymmetric but the criticality equivalence is still asserted. These statements require the written absence of all other vertices and all unpictured line traces in the band: they are not unrestricted local replacements in an arbitrary arrangement.

The sheet then illustrates type Iₙ with n=7, an alternating chain of contacts along the two banks, and identifies the odd case as asymmetric. The caption calls this an elementary sweep between critical positions. A general proof that the alternating chain preserves criticality is not written here. In particular, the exceptional behavior of I₁ must not disappear under an unqualified assertion for all odd n.

Scan156 contains a large collection of detailed tests of these band patterns. Its upper long family has directed paths through a succession of marked crossings and a second lens joining two fixed endpoints. The middle panels include an alternating zigzag between opposite banks, small crossing detours and a horizontal trough compared with an oblique crest. At the foot, several profiles place old vertices on one or both banks. The final panel labels a on the upper bank and b,c on the lower bank, explicitly requiring no other old vertices in those respective regions. All294 lines, including the long Bézier paths, were inspected; the sheet gives geometric examples and supporting restrictions, not a missing general induction or uniqueness argument.

## Scans 157–158: two sign conventions and dual triangles

Scan157 returns to the flag algebra with the relations

\[
\rho_s=\sigma_2\sigma_1,\qquad
\rho_f=\sigma_1\sigma_0,\qquad
\rho_s\rho_f=\sigma.
\]

Because σ₁ is an involution, the product on the left reduces to σ₂σ₀. The displayed action on the local tuple makes this identity concrete:

\[
\begin{aligned}
\sigma(D_0,\beta^*,\omega^*)&=(D_0,-\beta^*,\omega^*),\\
\sigma_0(D_0,\beta^*,\omega^*)&=(D_0,\beta^*,-\omega^*),\\
\sigma_2(D_0,\beta^*,\omega^*)&=(D_0,-\beta^*,-\omega^*).
\end{aligned}
\]

The three operations commute on these sign coordinates and form a Klein-four action. The fourth operation σ₁ is illustrated by movement to a neighboring triangle configuration, with two alternatives drawn. The upper panels also show the vertex and face rotations; the face-rotation picture passes through a stretch called free of triangles. These examples do not yet define σ₁ on every possible relative position.

The torsor convention is explicit. In one picture the triple(α,β,ω) is associated and satisfies \(\omega=\alpha\wedge\beta\). In the starred comparison the analogous triple is declared unassociated, with \(\omega^*=-\alpha^*\wedge\beta^*\). Here the wedge is the contracted product of two sign torsors, not the Cartesian product. The prose says that σ₀ reverses α while preserving the ordered bank data σD,σD′ and β. It says that σ₂ interchanges those bank data, reverses β and preserves α. These are compatible local descriptions once the change of convention between the two pictures is retained; dropping the minus sign would create an artificial contradiction.

Scan158 explains the related point–line duality convention. For dual real projective planes X and X̌, a triangle T and its dual T′ carry corresponding orientation choices. Such a choice determines orientations of the supporting projective lines and local orientations of the planes at the vertices, and the intended correspondence matches the orientation at a point with the orientation of its dual line. The two large triangles make this rule visible with labels1,2,3 and opposite local arrow conventions. The small comparison again declares(α,β,ω) associated and(α′,β′,ω′) unassociated. The lower five-point dual configuration and three parallel transverse positions provide additional local tests.

This is a compatibility prescription for orientation torsors, not an assertion that the whole real projective plane is orientable. Nor does it equip every pseudoline arrangement with the literal linear dual plane: the straight-line duality here serves as a comparison model for the more general combinatorial construction.

## Scans 159–162: boundary matching and a canceled exceptional correction

Scan159 uses rectangular and rounded versions of a three-strand chart, tracking u,v,u′,v′ and the marked banks a,b′,a′,a. A lower thickened junction compares several continuations through a common meeting region. The uncaptioned paths should be retained as matching tests; the fact that a curve can be drawn across these local charts does not prove that the global quotient has the required vertex links.

Scan160 is dated1January1984, but the **entire leaf is crossed out** by two diagonal strokes. Its mathematical proposals must therefore be recorded with that status. The text first corrects an earlier preimage formula to

\[
\varphi^{-1}(X_1)=L\cup K_0,
\]

with the exact decoration on X₁ uncertain. The exceptional circles K₀ are included as well as the red graph L. It then chooses a principal branch δ at a multiple L-vertex s in an exceptional face and proposes that the remaining branches meet a common boundary point t on K₀, with symmetric multiplicity. A further symmetry statement concerns L-vertices on ordinary edges incident to an exceptional vertex. The bank rule takes the bank opposite the face on most ordinary edges, and the bank of the unstable face for an ordinary edge through an exceptional vertex. Finally, to recover the relative position from the boundary of an inflated face, the exceptional boundary arc should first be replaced by a parallel path inside the face.

These are substantial attempted repairs to the earlier φ-and-exceptional-face picture. Their deletion means they cannot be promoted to final theorem hypotheses or used silently to repair the uncanceled pages. They do, however, document why simply writing L=φ⁻¹(X₁) throughout the exceptional region was not secure.

Scan161 gives further explicit boundary matching examples. An upper crossing network names strands1–5 and their primed counterparts, with a distinguished moving strand0. Paired fan pictures label a,a′ and b,b′, and a rectangular assembly moves selected strands between the two fans. The lower charts retain x,x′,y,y′ and an additional attempted continuation to z,z′. Some labels are uncertain or overwritten. These are precise local diagrams but no text establishes that their proposed matches determine every global endpoint.

Scan162 starts with a small disk of chords and a larger five-strand disk containing seven shaded regions. It compares a fan with several oval and half-disk models, retaining opposite bank labels a,b and ordered boundary indices2,3,4,5 and their primed versions. Lower drawings compare orientations α,β and ω on paired caps and then draw interlaced strands in a skew rectangle. No new proposition accompanies these examples. They remain part of the effort to understand bank transport and the exceptional gluing, consistent with the earlier explicit uncertainty rather than resolving it by themselves.

**Current primary coverage:** all supplied scans001–162 except absent011 and099;160 authored page rows. Next unread:154_scan163.tex. Secondary material remains deferred.
''')
