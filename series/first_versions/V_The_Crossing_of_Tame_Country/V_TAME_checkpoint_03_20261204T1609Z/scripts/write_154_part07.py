from pathlib import Path
import csv

B = Path('/workspace/scratch/ee2aa507d31a/deliverables')
rows = [
    (116, 'Compares signed critical subdivisions in several colored half-boundary charts.', 'The profiles illustrate a distinguished positive critical point, side signs ε₁, ε₂, and alternatives with zero, one, or two new negative critical points; the page contains diagrams only.'),
    (117, 'Tracks named strands around proposed four-chart attachments.', 'Quadrilateral diagrams follow a, b, a′, b′ and primed strand labels through charts I–IV; canceled labels and question marks leave some continuation choices unresolved. Reused computer output has no mathematical role.'),
    (118, 'Records a wholly canceled collar-based reconstruction proposal.', 'The abandoned draft removes a collar of K from each face and compares it with tubular neighborhoods of lifted old lines; even its proposed correction allowing several L-vertices on an exceptional edge lies inside the cancellation.'),
    (119, 'Juxtaposes local band diagrams and tentative orientation-torsor comparisons.', 'Sketches compare ordinary orientation transport with polygonal transport and display proposed identifications of the ρ and ω torsors; their incomplete parity formulas do not state a finished character identity.'),
    (120, 'Computes the Euler characteristic of the proposed closed four-valent cellulation.', 'With sᵢ cells of dimension i, 2s₁=4s₀ gives χ=s₂−s₀ and g:=1−χ=1+s₀−s₂; s₂ counts nonsupercritical relative positions and a stated exceptional-vertex contribution is 2n(n−1) in the stable case.'),
    (121, 'Studies pivot configurations and small incidence diagrams.', 'A pencil-shaped lens, a cube-like diagram and a sketch labeled St₆ accompany several crossing paths; there is no complete theorem or classification statement. Computer-output text is incidental.'),
    (122, 'Draws successive moving-line positions and alternative cutting charts.', 'Rectangles, chord disks and broken sweep paths labeled D₀, D₁, D₂ and s₀, s₁, s₂ record local geometric experiments; no universal transition law is stated.'),
    (123, 'Explores complicated immersed traces and local pivot replacements.', 'A self-intersecting curve inside a marked disk, further crossing diagrams and arrowed local replacements are drawn without a criterion or assertion; the label Non/Nₘ remains uncertain.'),
    (124, 'Compares tangled strand systems with families of transverse disk arcs.', 'Several disk and half-disk charts place orange strands against gray arcs joining or approaching distinguished boundary poles; selected dark segments suggest candidate continuations, but no general simplicity or uniqueness conclusion is written.'),
    (125, 'Tests four-step return circuits and their local strand continuations.', 'Two diagram sequences explicitly identify state 5 with state 1, while further disks and pivot drawings compare possible paths; these pictured circuits do not by themselves establish the general rotation law.'),
    (126, 'Studies regular-neighborhood boundaries of stars and adjacent embedded graphs.', 'Colored radial germs, a surrounding ribbon trace, a dual-looking polygon and selected band segments compare local thickening and cutting choices; the page is entirely diagrammatic.'),
]
with (B / 'reading_rows/154.tsv').open('a') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    for n, a, b in rows:
        w.writerow(['154', f'his_french/154/154_scan{n:03}.tex', a, b, 'sec:deployment'])

with (B / 'flags/154.tsv').open('a') as f:
    csv.writer(f, delimiter='\t', lineterminator='\n').writerow([
        '154', 'his_french/154/154_scan120.tex', '67,79',
        'χ(X)=1−g and g=1+s₀−s₂.',
        'Keep g as the Euler defect 1−χ unless an earlier convention specifies its meaning; do not identify it with the usual surface genus.',
        'The cell count is consistent, but for a closed orientable surface the usual genus h satisfies χ=2−2h, and for a nonorientable surface the crosscap number k satisfies χ=2−k. The printed g would be 2h−1 or k−1 respectively.',
        'possible',
    ])

with (B / 'READING/154_working.md').open('a') as f:
    f.write(r'''

## Scans 116–119: signed boundaries, uncertain strand continuation, and a canceled collar proposal

Scan116 uses colored half-boundary profiles to distinguish a marked positive critical point, two side signs ε₁ and ε₂, and profiles with zero, one, or two negative critical points introduced inside the displayed arc. These drawings fit the alternatives from052, but they add no written theorem and do not resolve the exceptional gluing convention. Scan117 makes the continuation issue concrete: four charts I–IV surround a quadrilateral, with boundary intervals a, b and their primed counterparts, and strands λ, μ and further Greek labels continued across the seams. Several labels are canceled and some continuation points bear question marks. This is a calculation still being decided, not a finished demonstration of trivial four-step transport.

The entire mathematical content of118 lies within a single deletion command. This scope matters: the subsequent prose paragraphs are also canceled, even though the typography may make them look like new paragraphs. The abandoned construction proposes a canonical collar C of K and replaces a face F by F₀*=F∖(F∩int C). It compares C, in an isotopy category, with tubular neighborhoods of lifted original lines in a lifted surface, and tries to recover an affine arrangement by cutting above an auxiliary pseudoline and adding critical pieces. The last paragraph of the same canceled draft revises the earlier assertion that an exceptional edge contains no L-vertices: it may contain several after the correction. That observation should be reported as part of this rejected construction, not silently installed as the definitive meaning of K₀ from044.

Scan119 returns to orientation transport. Its diagrams distinguish an ordinary transport sign α from a combinatorial sign β obtained through the polygon, and display candidate identifications between orientation torsors denoted ρ and ω at successive positions. Some parity expressions are incomplete, and several tuple indices are uncertain. The page supplies a record of what is being compared, but no complete new formula supersedes the earlier character calculation on061–064.

## Scan 120: the cell-count calculation and its normalization

Let sᵢ be the number of i-cells in the proposed completed cellulation. Under the stated four-valence condition, every vertex contributes four half-edges and every edge contributes two, hence

\[
2s_1=4s_0,\qquad s_1=2s_0,\qquad
\chi=s_0-s_1+s_2=s_2-s_0.
\]

The source writes χ=1−g, so its parameter satisfies

\[
g=1+s_0-s_2.
\]

This is a correct Euler-defect calculation once the chosen completion is a finite closed cellular surface and all vertex types have been counted. It does not by itself prove those geometric hypotheses. Nor should g automatically be called the usual genus: if the surface is closed and orientable of genus h, this g is 2h−1; if it is nonorientable with k crosscaps, this g is k−1. The source's normalization is retained rather than emended without evidence.

The faces are said to correspond to nonsupercritical relative positions. The vertices are counted in two classes: ordinary pairs (D,a), where a is a generization–generization inertia arc, and exceptional vertices indexed by vertex–edge flags of the original arrangement. In a stable arrangement of n projective lines, each line has n−1 edge segments, so there are n(n−1) edges and 2n(n−1) such flags. This explains the second displayed contribution. It remains necessary to verify that the particular completed gluing has exactly these cells; the ordinary and exceptional constructions have been revised several times. The scratch expressions (n−2)+(n−3)=2n−5 and 2(n−1)(2n−5) occur separately and are not enough to derive a global numerical Euler characteristic.

## Scans 121–126: geometric tests without a completed classification

The following six sheets contain no continuous verbal proof. Scan121 combines a lens of pencil-like arcs, local pivot pictures, a cube-like incidence diagram and a configuration labeled St₆. A label alone does not determine a theorem about six-line arrangements. Scan122 follows moving positions D₀,D₁,D₂ through pivots s₀,s₁,s₂, and compares rectangular cut charts, chord disks and paths along piecewise linear boundaries. These diagrams continue the search for compatible local transitions.

Scan123 includes a conspicuously self-intersecting orange trace in a disk with two marked boundary poles, followed by several smaller local replacements. Its uncertain label can be read as a negative verdict or as a symbol Nₘ; no definite conclusion is inferred from it. Scan124 places complicated orange traces against gray families of disk arcs, several of which share the two distinguished boundary endpoints. Darkened subsegments pick out possible routes through the drawing. The point that can safely be recovered is the comparison of candidate continuations; the page does not state that all those curves are pseudolines, all crossings are transverse, or a proposed foliation exists.

Scan125 gives two more explicitly numbered local circuits: the fifth displayed state is identified with the first. These furnish concrete illustrations of a four-step return for the pictured configurations, related to104–105. The remaining panels compare disks with pencils, distinguished paths and pivot moves. They do not prove that the local alternatives exhaust every exceptional case. Scan126 studies star neighborhoods: radial germs are surrounded by a thin, highly indented ribbon trace, then related to adjacent polygonal edges and selected band pieces. This is naturally read as regular-neighborhood and cutting data, but the absence of a written gluing law prevents extracting a new global surface theorem.

**Current primary coverage:** all supplied scans001–126 except absent011 and099;124 authored page rows. Next unread:154_scan127.tex. Secondary material remains deferred.
''')
