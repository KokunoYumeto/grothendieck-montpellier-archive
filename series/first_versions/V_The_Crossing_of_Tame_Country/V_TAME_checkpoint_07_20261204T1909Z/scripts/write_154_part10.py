from pathlib import Path
import csv

B = Path('/workspace/scratch/ee2aa507d31a/deliverables')
rows = [
    (146, 'Compares a numbered chord sweep with an extended seven-strand wiring calculation.', 'The picture follows positions1–19 and writes adjacent transpositions σ₁,…,σ₆, with a continuation headed DFBEGCA and a drawn final reversal GFEDCBA; uncertain and deleted operations prevent the written labels alone from certifying the entire reversal.'),
    (147, 'Tests several families of curves joining two poles in strand-filled disks.', 'Five local disk and oval studies compare dark, red and faint moving curves, including a highlighted boundary bank; no verbal proposition or complete legend is supplied.'),
    (148, 'Expands the numbered sweep into a directed network across a large pencil picture.', 'Labels1–19, repeated indices and an identification17=1 record proposed stages of the sweep; the lower arrow network and the local three-line crossing give further tests without a proved global circuit identity.'),
    (149, 'Compares local crossing changes, pole-to-pole curves and a moving line through several vertices.', 'An oval pencil and a long dashed line with a chosen rotation at one multiple vertex illustrate candidate blocking routes; uncaptioned faint constructions do not determine a unique operation.'),
    (150, 'Collects lens, loop-chain and two-pivot detour sketches on reused computer output.', 'The local drawings compare alternate dashed routes, a small quadrilateral and narrow lenses; the printed job accounting is unrelated and no new mathematical statement is written.'),
    (151, 'Identifies the unresolved endpoint problem in the cellular surface of relative positions.', 'At a proposed critical vertex, outgoing arcs correspond to oriented old contact vertices. Along a semistable edge, ambient and line orientations are exchanged; reconstructing its two endpoint vertices by blocking is explicitly unresolved and none of the natural choices is known to work.'),
    (152, 'Tests small arrangements and possible cell degrees through a large sheet of diagrams.', 'Numerous colored circular arrangements mark selected banks and region labels3,4,5, alongside a radial pencil and crossing traces; these are finite examples without a stated general classification or degree theorem.'),
    (153, 'Defines ordinary and trivial spindles and proposes their correspondence with semistable positions.', 'A spindle is a corridor component bounded by two distinct critical pseudolines meeting at an old vertex, with additional corridor conditions partly uncertain in transcription. Corridors and unilateral semi-corridors are exceptional types; a spindle–semistable bijection and determination by banks outside trivial cases are asserted without a complete proof.'),
    (154, 'Asks which principal positions specialize a given nonprincipal position and records its local cube of generizations.', 'For ν old contacts of D, independent binary resolutions give2^ν stable generizations and ν2^(ν−1) semistable edge choices. Whether every principal position through those contacts specializes D is posed as a question; the product-of-polygon-diagonals phrase remains undeveloped.'),
]
with (B / 'reading_rows/154.tsv').open('a') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    for n, a, b in rows:
        w.writerow(['154', f'his_french/154/154_scan{n:03}.tex', a, b, 'sec:deployment'])

flags = [
    (153, '168,172', '1) couloirs; 3) semi-couloirs; 3) fuseaux ordinaires', 'Read the semi-corridor item as2), retaining the two mathematical subtypes.', 'The list has exactly three types and repeats3 before the ordinary case; this is a numbering slip, not an additional type.', 'likely'),
    (154, '133', r'2^{\nu\unsure{+}} sommets', r'2^\nu vertices', 'The preceding sentence identifies a ν-dimensional cube and the accompanying edge count is ν2^(ν−1); a trailing plus has no complete exponent operand.', 'likely'),
]
with (B / 'flags/154.tsv').open('a') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    for n, line, original, reading, reason, confidence in flags:
        w.writerow(['154', f'his_french/154/154_scan{n:03}.tex', line, original, reading, reason, confidence])

with (B / 'READING/154_working.md').open('a') as f:
    f.write(r'''

## Scans 146–150: extended wiring tests and directed blocking pictures

Scan146 gives another large disk drawing with seven old strands A through G and many candidate pole-to-pole moving arcs. Red arrows and numbers1–19 select a directed network. To its right, a rectangular wiring chart records adjacent transpositions σ₁,…,σ₆. This notation denotes swaps of neighboring strand positions; it must not be confused with the earlier frame involutions σ₀,σ₁,σ₂. Several operations are uncertain or deleted. Reading the first chart's written operations as

\[
3,4,5,(2,6),1,2,3,4,(3,5),(2,6),3
\]

and applying them successively to ABCDEFG gives

\[
\begin{gathered}
ABDCEFG, ABDECFG, ABDEFCG, ADBEFGC,\
DABEFGC, DBAEFGC, DBEAFGC, DBEFAGC,\
DBFEGAC, DFBEGCA, DFEBGCA.
\end{gathered}
\]

The lower continuation is headed DFBEGCA, which is the penultimate state in this literal calculation; it can therefore overlap the preceding chart rather than begin after its last swap. Its final displayed order is GFEDCBA, but its written operation labels do not by themselves yield that order: some labels are canceled or uncertain, and the actual paths include additional crossings. The finite calculation checks the legible word, not the entire drawing. There is no basis for treating the sheet as a proved universal sorting or sweep algorithm.

Scan147 returns to several round charts, with old chords and dark or red paths joining marked poles. A nearly empty oval, a larger multiply traced disk, two lower strand pictures and a highlighted boundary portion compare local choices. Scan148 greatly enlarges this experiment: a dense pencil picture carries a directed crossing graph, with labels1–19, repetitions at several different points and an explicit17=1. A small three-line crossing with two hatched sectors and a separate unlabelled arrow network occupy the right margin. The labels describe the intended stages and repetitions of the test; they do not supply a proof that every directed circuit has the stated period or that every choice yields the same endpoint.

Scan149 combines a small arrangement of crossing lines, a pole-to-pole family inside an oval, faint broken angular constructions and a long dashed moving line through several marked multiple vertices. A rotation arrow at one vertex singles out a local blocking direction. Scan150 uses related lens and chain-of-loop pictures. Its central two-pivot example distinguishes two colored dashed detours and marks small triangular sectors. Other panels show a quadrilateral between two marked points and narrow pairs of arcs. None of these five pages supplies an additional verbal theorem. All printed job headers and accounting tables have been read but are excluded from the mathematical reconstruction.

## Scan 151: the endpoint obstruction is stated explicitly

The source writes \(X^*=\operatorname{Rel}(\underline\Sigma)\) for the intended cellular surface. A proposed vertex ρ corresponds to a critical position Dρ and has old contact set \(S_\rho=D_\rho\cap S(\Sigma)\). Its outgoing arcs are indexed by pairs (s,ω), where s belongs to this set and ω is the relevant local orientation. The associated semistable position gives an edge \(a_{s,\omega}\). After choosing a surface orientation, its dual edge is directed so that the pair of tangent directions is positive; that dual direction passes from the left stable generization to the right one.

The important limitation follows in the prose below the diagrams. The local faces incident to a semistable edge and their edge circuits are regarded as understood. The difficult part is determining the edge's two endpoint vertices; the source itself adds a question mark to “two.” The orientation correspondences exchange the roles of the moving line and the parameter surface:

- An ambient orientation along the parameter edge aL corresponds to an orientation of the moving line L.
- An orientation of aL corresponds to an ambient orientation at the old contact s on L.
- A bank of the moving line therefore corresponds to a bank of aL, hence to an incident stable face.

These are local torsor correspondences, not a proof of the global surface. One would like to obtain the endpoint of an oriented aL by blocking L around s in the direction determined by the chosen local ambient orientation, or equivalently by the appropriate bank of L minus s. The source then states that several natural blocking choices exist and that it is not certain that any works. Thus later exposition cannot cite this sheet as having constructed the endpoint map: it identifies exactly the missing global compatibility needed for the proposed stable/semistable/critical cellular dictionary.

## Scans 152–153: small examples and the spindle proposal

Scan152 is a large collection of circular arrangement tests, often with banks highlighted in green and regions labeled3,4 or5. Some panels have an ordinary transverse triple of chords, others include repeated bends or a central pencil; the lower half contains additional small arrangements and an unlabelled radial fan. The labels are local data rather than a universal face-degree bound. No explanatory text identifies every example or states a classification.

Scan153 develops the spindle idea in prose. Its upper long lens carries candidate dashed routes and directed edges between old vertices. A note says that even after adding adjacent spindles the arrow graph remains disconnected, because it has a noncontractible component described as a spindle boundary. This statement concerns the graph in the construction; it does not contradict connectedness of a completed surface, and the source does not prove a global graph decomposition here.

Three spindle types are distinguished. A corridor has both banks supracritical. A semi-corridor has exactly one supracritical bank and is also called unilateral. The remaining type is ordinary. The numbering accidentally repeats3 for the second and third items; the mathematical distinction is clear.

The later definition takes a component C bounded by two distinct pseudolines D,D′ such that adding both to Σ again gives a pseudoline system, their intersection is an old vertex s (written with antipodal signs in the lifted picture), C is a corridor for a modified arrangement whose subscript is not legible enough to reconstruct securely, and both banks are critical for Σ. The source states that criticality means that every contraction arc on a free bank is attached to a vertex, and that every vertex on one bank is connected inside the spindle to a vertex on the other. It asserts a bijection between isotopy classes of these spindles and semistable relative positions. It also says that, outside the trivial cases, the isotopy classes of the two banks determine the spindle.

The corridor condition and criticality are substantial restrictions: an arbitrary pair of intersecting pseudolines and a component of their complement is not automatically one of these spindles. Because the modified-arrangement subscript is uncertain and no full inverse construction is supplied on this page, the asserted bijection remains a construction claim awaiting clarification and proof. This caution agrees with151, where the endpoint operation is explicitly not settled. Nor should the source's type-I/type-II references here be silently identified with the differently named exceptional arrangements of cote80.

## Scan 154: principal specializations and the local cube

Let D be a nonprincipal relative position with at least two old contacts, \(S_D=D\cap S\). The page asks whether every principal, hence critical, position passing through S_D is a specialization of D. The question is not answered. For a principal specialization D′ indexed by δ, the extra contacts \(S_{D'}\setminus S_D\) carry orientation arrows pointing toward δ; old contacts in S_D also acquire traversal directions. The assertion is that these arrows, once δ is fixed, determine D. This is a proposed recovery rule, not a proof that every principal position through S_D occurs.

The stable generizations are described as the vertices of a canonical cube of dimension ν, with semistable generizations as its edges. Here the intended ν is the number of old contacts being independently resolved. The local mathematical mechanism is straightforward under that interpretation. Choose pairwise disjoint small disks about the contact points. In each disk the moving curve crosses a central star of old branches; avoiding the center gives two local bypasses, one on either side. Each old line is crossed once by either bypass. A choice at one disk does not affect the choices in the others, so the complete resolution choices form a product of ν two-element torsors. Keeping one contact unresolved while resolving all others produces an edge of this product cube. Consequently the counts are

\[
V=2^\nu,\qquad E=\nu2^{\nu-1}.
\]

This verifies the local resolution count and explains why no preferred identification with {0,1}^ν is required: the cube is a product of two-element sets, with its coordinate labels given by the contacts. Calling these all stable generizations uses the source's intended local specialization notion; it does not solve the earlier global principal-specialization question. The last phrase about a product of diagonals of a convex or star-shaped polygon of degree2ν is not developed enough to supply a further construction. The uncertain trailing plus in the printed exponent2^{ν+} is incompatible with the complete cube count and is flagged as likely spurious.

**Current primary coverage:** all supplied scans001–154 except absent011 and099;152 authored page rows. Next unread:154_scan155.tex. Secondary material remains deferred.
''')
