from pathlib import Path
import csv
B=Path('deliverables')
rows=[
(71,'Corrects the preceding verdict on the four gluing conventions.','A1, A2 and now B1 give the expected circuits around a coincident line; only B2 still fails, and general cycles remain unexplained.'),
(72,'Restarts the gluing problem using stable positions only.','Adjacent stable positions differ by a sweep across one old vertex; symmetry restricts the possible pairings of their actual and antipodal transition arcs, but no final choice is established.'),
(73,'Combines multiplicity sketches with a scratch presentation by cyclic involutions.','For involutions σi and ρi=σi−1σi, the requirement ρi²=1 is equivalent to commutation of adjacent σi; the proposed cyclic presentation is unfinished.'),
(74,'Tests the two stable-only endpoint identifications against exceptional circuits.','The target-immersive gluing has bad exceptional circuits, while the opposite endpoint gluing is now said to give the correct exceptional circuits; general circuits remain open.'),
(75,'Questions the doubled polygon and proposes using the moving line itself.','Actual specialization arcs lie disjointly on D, suggesting an n-gon instead of the side-cover 2n-gon; simultaneous antipodal gluing and its surface meaning remain questions.'),
(76,'Proposes an antipodal quotient and a doubled transition graph for stable positions.','The earlier construction might be a double cover branched at face centers; a graph with two distinct transition edges between neighboring positions is described, with a provisional map to X.'),
(77,'Writes the reverse-arc and orientation data for the stable transition graph, then changes them.','Antipodal reverse arcs with opposite orientation transport fail the desired exceptional circuits; removing the antipode gives a folded target map but still requires a new circuit analysis.'),
(78,'Rejects that repair and turns to the ordinary dual plane of a straight-line arrangement.','The folded variant has the same quotient cycles; for a generic real line arrangement, dual faces and crossings instead supply a concrete model whose boundary edges encode some specializations.'),
(79,'Compares dual-face orientation with continuous orientation of the moving primal line.','Orientation across a dual edge follows ordinary moving-line transport; the diagrams trace a dual boundary approach as a primal rotation toward an old vertex.'),
(80,'Analyzes successive dual boundary pivots and their primal bank signs.','The dual boundary orientation induces the opposite privileged-bank boundary orientation in the primal picture; intermediate pseudoline specializations may be skipped by an actual straight-line pivot.'),
(81,'Draws four detailed pencil and corridor configurations for half-turn circuits.','The only written classification identifies half-circuits around points of order zero, one or two; the extensive paths and marked crossings are exploratory diagrams, not a stated theorem.'),
(82,'Retains canceled orientation-character calculations on reused computer output.','The canceled table compares moving-line orientation, alternating polygon classes and circuit parity, then speculates about independent characters; these claims are not active conclusions.'),
(83,'Supplies four large unlabelled sweep and corridor diagrams with a local zigzag inset.','Heavy, dashed and dotted paths compare passages through successive intersections and along strips; no independent proposition or numerical count is stated.'),
(84,'Records local multiplicity corrections beside chord and two-pencil diagrams.','The surviving arithmetic includes n−(ν′−1) and 2n−[(ν−1)+(ν′−1)]; the sheet supplies no complete theorem assigning these quantities globally.'),
]
with (B/'reading_rows/154.tsv').open('a') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n')
 for n,a,b in rows:w.writerow(['154',f'his_french/154/154_scan{n:03}.tex',a,b,'sec:deployment'])
p=B/'READING/154_working.md'
with p.open('a') as f:f.write('''

## Scans 071–077: corrected exceptional circuits and the stable-only restart

Scan 071 explicitly revises the preceding verdict: A1, A2 and B1 give the expected circuits near a coincident line, whereas B2 still fails. The writer cautions that earlier errors have already occurred. A1 remains interesting after A2, but the general face circuits are not understood. Accordingly the negative report about B1 on scan 070 cannot be treated as the final assessment.

The next restart retains stable relative positions only. Adjacent stable positions are separated by a sweep across an old vertex; the intermediate substable position is omitted. Each disk has an actual specialization arc and an antipodal arc. Bulging the two disks to the pivot gives several possible pairings. Symmetry rejects the mixed pairings, while simultaneous antipodism identifies pairs of choices. The two remaining endpoint conventions are tested on scan 074. The convention giving an immersion into the original projective surface has the wrong exceptional circuits. The opposite endpoint convention, whose induced line orientation agrees with moving-line transport, now gives the expected exceptional circuits. This is a local circuit test, not yet a proof of a globally satisfactory deployment.

Scan 073 is a calculation sheet. Its final algebra takes N=4n, involutions σ₀,…,σ_{N−1} with cyclic σ_N=σ₀, and ρ_i=σ_{i−1}σ_i. The condition ρ_i²=1 is precisely σ_{i−1}σ_i=σ_iσ_{i−1}. The product ρ₁ρ₂ telescopes to σ₀σ₂. Nothing on the sheet proves that this presentation is the fundamental group or monodromy group of the proposed surface.

Scans 075–076 ask whether the correct boundary polygon should live on D itself, rather than its two-sided cover. Since actual specialization arcs on D are disjoint, this would replace a 2n-gon by an n-gon. The disk interpretation and simultaneous antipodal attachments are explicitly questions. The earlier surface is conjectured to cover the antipodal quotient two to one, with branching at face centers. A graph with two distinct transition edges between adjacent stable positions is then described. Each directed arc has a reversal determined by the corresponding bank on the other line; this is different from identifying the two geometric transition edges.

The first reversal rule on scan 077 sends the orientation label to the antipode of its transported label. Disk orientation transport is opposite to continuous line orientation. This again gives the wrong exceptional circuits. A cross-gluing modification removes that antipode and gives a folded map to X, but scan 078 immediately observes that the antipodal quotient and sequence of positions are unchanged: it does not repair the circuit problem. Assertions of an immersion or fold at this stage concern the proposed local charts. The text does not establish that the map extends across every cap of a closed completed surface.

## Scans 078–084: the concrete dual-plane comparison and discarded character tables

For an actual straight-line arrangement in real projective space, each original line D_i becomes a point δ_i of the dual plane. Lines joining pairs δ_i are dual to old vertices. The discussion assumes no three δ_i are collinear and uses generic perturbation so that dual intersections away from the distinguished δ_i are simple. A dual face F gives a relative position of a moving primal line. Its sides encode certain specializations, but they need not enumerate every specialization available to a pseudoline with the same relative position.

The orientation comparison on scans 079–080 is explicit. Moving continuously through adjacent dual faces transports the orientation of the primal moving line in the usual parallel sense. Moving along an oriented dual face boundary pivots the primal line about the old vertex dual to that side. The induced orientation is opposite to the boundary orientation on the privileged primal sweep bank. At the next dual vertex the pivot changes. Several permissible pseudoline specialization arcs may lie cyclically between these two encountered arcs without ever being traversed by a straight-line pivot. Thus the literal dual arrangement does not automatically identify the complete cyclic order of all pseudoline extensions with dual-face adjacency.

Scan 081 is a large four-panel drawing, read in full together with its identical English transcription. It overlays pencil curves, marked intersections and heavy, dashed or dotted paths. Its caption distinguishes half-circuits around points of order zero, one or two. Scan 083 is another extensive drawing sheet: four circular arrangements, shaded triangular regions, corridor strips and heavy zigzag paths, plus a small local inset. Neither sheet contains a written theorem that would justify extracting a universal circuit count from the pictures alone. Scan 084 gives further local chord and two-pencil diagrams; after cancellations its displayed counts include n−(ν′−1) and 2n−[(ν−1)+(ν′−1)].

All the character calculations on scan 082 are canceled. They compare moving-line orientation, alternating inscribed polygons and parity, and speculate about independence and a product monodromy group. The notation mixes additive parity with multiplicative characters. These discarded calculations must not displace the corrected weighted-coboundary argument on scan 064, where exceptional transitions have weight two. The printed computer output on this sheet has no mathematical role.

**Current primary coverage:** all supplied scans 001–084 except absent 011; 83 authored page rows. Next unread: 154_scan085.tex. Secondary material remains deferred.
''')
