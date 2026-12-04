from pathlib import Path
import csv

B = Path('/workspace/scratch/ee2aa507d31a/deliverables')
rows = [
    (171, 'Proposes an abstract axiom system for a surface with two cellular graphs and weighted faces.', 'Interior K-vertices have degree four, boundary vertices degree one; the immersed normalization of K has a chosen bank section. L has even degree, crosses K branchwise, and has one vertex on each K-edge. A weighted boundary sum is required to equal 2n for every face. Some endpoint and incidence terminology remains uncertain.'),
    (172, 'Compares numbered polygon orders with disk and corridor realizations.', 'The twenty boundary symbols 0–9 and 0′–9′ are rearranged in several displayed orders, including explicit corrections interchanging 6 and 7. The accompanying fan and strip diagrams test their geometric interpretation without an asserted general transport rule.'),
    (173, 'Continues the bank-gluing experiments on reused computer paper.', 'Small crossing detours and a three-chart strip retain blue marked banks, green seams and highlighted regions; no mathematical proposition accompanies them. The printed job banners have no mathematical role.'),
    (174, 'Draws an extended cyclic assembly of marked banks, radial seams and peripheral disks.', 'Eight highlighted inner bank pieces and sixteen radial attachments support detailed strand labels and local detours; auxiliary disks compare numbered reversals. The drawing does not itself establish a closed-surface completion or its monodromy.'),
    (175, 'Compares several sizes of peripheral disk attachment and their internal arrangements.', 'A five-strand chart, a four-strand chart surrounded by lobes, smaller disk models and cube-like sketches display marked banks and seams. No identification theorem or all-case gluing proof is stated.'),
    (176, 'Returns to a four-step specialization and generization circuit and its local models.', 'The displayed chain 1→2→3→4→5=1 has specialization, generization, generization, specialization labels. Detailed corridor, three-lobe and hatched-strip pictures track D₀,D₁,Δ and exchanged α,β banks, but do not prove that every global vertex circuit closes in four steps.'),
]
with (B / 'reading_rows/154.tsv').open('a') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    for n, a, b in rows:
        w.writerow(['154', f'his_french/154/154_scan{n:03}.tex', a, b, 'sec:deployment'])

with (B / 'flags/154.tsv').open('a') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['154', 'his_french/154/154_scan171.tex', '297', 'entre s et le sommet de K sur l’arête', 'entre s et le sommet de L sur l’arête', 'Condition e singles out one L-vertex on each K-edge; counting ordinary L-crossings from s to this vertex explains the corner contribution 2ν_s in h. A K-vertex endpoint would not match that local decomposition. The supplied French and English both retain K, so the repair remains conjectural.', 'likely'])

with (B / 'READING/154_working.md').open('a') as f:
    f.write(r'''

## Scan171: a late abstract axiom system

After two large diagrams decorated with local crossed symbols, short transverse marks and selected blue pieces, scan171 writes a more systematic candidate definition. The setting is a surface X with boundary and cellular graphs K and L. The text is partly uncertain, but its main requirements can be reconstructed without silently supplying a realization theorem.

1. Every interior vertex of K has degree four, and a vertex on the boundary has degree one. Passing straight through opposite branches at each interior crossing gives an immersed topological one-manifold K′, its normalization or “unfolding.” Boundary endpoints are allowed.
2. The two-sheeted cover of K′ consisting of its local banks is supplied with a section. This is a chosen continuous bank along every component, not a consequence of degree four alone: a one-sided immersed component would obstruct such a section. The notation distinguishes K′ from its bank cover only imperfectly in the transcription.
3. Every vertex of L has even degree. The intersection K∩L is finite, and at an intersection every branch of K crosses every branch of L. The phrase after finiteness is uncertain; it is not safe to infer an additional unnamed local regularity axiom from it.
4. On each K-edge there is exactly one vertex of L, with incidence multiplicity written ν_a or ℓ_a. Other intersections of that edge with regular points of L are not ruled out.
5. At an interior K-vertex s, the numbers of L-intersection points along its four outgoing edges, counted to a distinguished endpoint, agree; the common number is ν_s or ℓ_s. The literal transcription calls that endpoint a K-vertex. The immediately preceding condition and the final weight formula strongly suggest that the intended endpoint is the unique L-vertex on the edge. This likely repair is flagged, not silently adopted as established text.
6. Either an interior K-vertex s avoids L, or s is an L-vertex of “incident order2,” a phrase whose exact convention is uncertain. The sheet defines ε_s=0 in the former case and ε_s=1 in the latter. It would be premature to replace “incident order2” by graph degree two: elsewhere incidence multiplicity and total branch number differ by a factor of two.
7. For every K-face F, the sheet requires the common total

\[
\sum_{s\in S(K)\cap\overline F}(2\nu_s+\varepsilon_s)
+\sum_{a\subset\overline F}\nu_a=2n,
\]

with n independent of F. The letters ν and ℓ remain alternative readings in the source.

The form of the last expression is meaningful. At a corner s of a face, the two adjacent edge portions contribute ν_s intersections each, with an additional contact ε_s at s itself; each distinguished L-vertex on a K-edge contributes its multiplicity ν_a. This explains why the likely L-endpoint reading in condition5 fits the intended decomposition. It does not settle the literal text. For a face whose attaching walk visits an edge or vertex more than once, the sum must be interpreted with boundary-incidence multiplicity, or regularity hypotheses must be added; a set-theoretic sum over the closure alone would lose repetitions. No such qualification is explicitly written here.

This axiom list is a genuine abstraction of the earlier colored pictures. It still does not give a converse saying that every system satisfying these conditions arises from a pseudoline arrangement, a proof that the proposed construction always satisfies them, or the missing global endpoint rule from scan151. The diagrams contain numerical labels21, an uncertain27/17,12,24,17,12,14,15, but no legend identifies these as face weights or counts. They therefore cannot be used to verify the displayed formula numerically.

## Scans172–175: numbered bank assemblies and peripheral completions

Scan172 contains a ten-strand disk with twenty boundary labels0–9 and0′–9′, nested inside a larger marked disk. Its initial written cyclic list begins3,2,1,0,4,5,6,7,8,9,0′,1′,2′,3′,4′,5′,6′,7′,8′,9′. A second large disk compresses several endpoints to common poles. The later written order begins1′,2′,3′,0,4′,5′,7′,6′,8′,9′,0′,3,2,1,4,5,7,6,8,9. The6/7 interchange is explicitly corrected in one occurrence and repeated in a later line, so it is part of the mathematical experiment rather than a typographical order to normalize away. Brackets select different subintervals of these lists. At the foot, a corridor compares several nested arcs and a central crossing labeled6,7, with blue marked side banks. Numerous labels there remain uncertain. The page supplies no general rule identifying the whole transformation as a reflection, a fixed rotation or an arbitrary generator of the dihedral group.

Scan173 includes printed computer banners and faint isolated strokes, all of which were inspected but have no mathematical content for the reconstruction. Its substantial drawings compare a small two-crossing detour, a long band with alternative dashed banks, and three adjoining disk-like charts whose strands continue across two thick green seams. Blue marks select boundary pieces, and yellow regions distinguish several local cells. There is no new proposition or proof attached to these examples.

Scan174 is an extended cyclic assembly. Eight thick inner bank pieces alternate with paired green arcs; sixteen radial attachments lead toward a ring of peripheral lobes, whose outer boundaries are dashed. The upper portion is worked out in greatest detail, with highlighted triangular sectors, multiple strand continuations, local direction arrows and labels0–7 and primed counterparts. Some continuation paths are dashed or retraced. Smaller drawings at the side compare a disk with several chords and a common-pole resolution that reverses the order1,2,3 to3,2,1. The final row also displays a6/5 interchange within a seven-symbol comparison. The full358-line description was read. The large assembly suggests how peripheral pieces might be fitted around a central chart, but the absence of a precise quotient rule prevents deriving a closed surface, a monodromy representation or a global equality of labeled circuits from the picture alone.

Scan175 varies the sizes of these constructions. An upper five-strand disk carries labels1–5 and their primed partners with a few attached peripheral arcs. A larger four-strand chart is surrounded by sixteen lobe-like green arcs, thick radial attachments and selected blue banks. Smaller pictures show a three-strand disk, a disk with additional dashed alternatives, and a partly drawn chain of peripheral caps around another small arrangement. At the foot are a cube-like drawing and a six-sided model with internal diagonals and hatching. These remain uncaptioned comparison models. In particular, the presence of a cube-like sketch cannot by itself be identified with the full generization cube asserted in scan154, since no vertices, dimensions or correspondence are specified here.

## Scan176: the closing circuit test and the surviving gap

The final supplied page opens with the explicit four-step chain

\[
1\xrightarrow{\mathrm{sp\acute ec}}2
\xrightarrow{\mathrm{g\acute en}}3
\xrightarrow{\mathrm{g\acute en}}4
\xrightarrow{\mathrm{sp\acute ec}}5=1.
\]

Two labels are uncertain in the transcription, but the intended specialization/generization pattern is clear from the alternatives given. The large corridor below numbers the corresponding positions1–4 and marks the return as5=. This is consistent with the earlier ordinary four-step tests. It is not a proof that every exceptional or global circuit has this period.

The remainder compares a pair of opposed local detours, a seven-strand disk with highlighted regions, small band and rectangular attachments, and a much larger three-lobe construction. The latter explicitly labels D₀,D₁ and Δ on several branches, and it interchanges α and β in the central band. One Δ-label is uncertain between an equality and an approximate relation to0; no theorem should depend on choosing between these readings. The bottom-right hatched strip compares a horizontal green bank with an oblique red trace and several solid or dashed transversals, marking two selected intervals in black. These local illustrations are part of the same search for compatible endpoint and bank transport rules. The file ends with these diagrams, not with a statement resolving the outstanding construction problems.

## Primary-reading completion and scope

Every supplied French page of cote154 has now been read in full together with its available English counterpart. There are174 supplied pages:001–010,012–098 and100–176. Scans011 and099 are absent;001 has no English counterpart. Large diagram pages were read in bounded, nontruncated segments, including all path, label, cancellation and margin data. The page-level register now has174 authored entries. Purely administrative print, blank material and uncaptioned drawings were recorded without importing personal information into the mathematical notes.

The mathematically strongest completed portions are the local combinatorial descriptions, torsor identities, elementary incidence counts, and the general flag algebra of an already defined embedded graph. The source repeatedly changes the proposed completion of the relative-position graph and explicitly leaves vertex circuits, exceptional endpoint attachment, some monodromy assertions and realization converses unresolved. Later drawings do not erase those qualifications. The following secondary comparison will distinguish those primary statements from any stronger claims made in notes, indexes, anchors or volume papers.
''')
