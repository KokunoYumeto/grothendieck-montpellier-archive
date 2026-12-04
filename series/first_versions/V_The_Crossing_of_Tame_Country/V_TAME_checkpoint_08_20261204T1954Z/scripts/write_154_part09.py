from pathlib import Path
import csv

B = Path('/workspace/scratch/ee2aa507d31a/deliverables')
rows = [
    (137, 'Tests long sweep circuits by keeping the pivot sequence and position labels explicit.', 'The drawn iteration introduces t₂ and t₃ among the sᵢ pivots, identifies D₅ with D₁₉ in one panel, and leaves the terminal identification near D₂₀ questioned; it is a circuit calculation under investigation.'),
    (138, 'Clarifies the proposed frame data and illustrates crossing spindles.', 'A frame consists of an oriented relative position of specialty at least2, a chosen vertex s and an ambient orientation there, equivalently a bank of D∖{s}; σ₂ reverses the line orientation, while σ₀ is still written as a question.'),
    (139, 'Organizes the four frame involutions, their pair quotients and products.', 'A diagram displays all six unordered pairs from {σ₁,σ,σ₂,σ₀}, the corresponding products and arrows from the single operations; it is an orbit-comparison diagram without further defining geometry.'),
    (140, 'Calculates a four-state bank model for the involutions.', 'On {a⁺,a⁻,b⁺,b⁻}, σ₀=σ₂ swaps signs within each edge, σ₁ swaps a and b at fixed sign, and σ swaps both. Thus σ₁=σσ′ for σ′=σ₀=σ₂, a Klein-four action; the proposed relabeling is (σ′₀,σ′₁,σ′₂)=(σσ′,σ′,σ).'),
    (141, 'Follows eleven moving-line traces through a named arrangement.', 'Dashed positions1–11 and labels A–G track successive marked intersections and highlighted traversed segments; a smaller five-level strand chart records the associated order changes, without a general termination proof.'),
    (142, 'Continues pivot detours and records a quartic combinatorial count.', 'The expression binom(binom(n,2),2)−n binom(n−1,2) equals n(n−1)(n−2)(n−3)/8=3 binom(n,4) and is asymptotic to n⁴/8; interpreting it as distinct dual vertices needs additional genericity.'),
    (143, 'Translates geometric sweeps into ordered wiring diagrams.', 'A boundary model reverses A,…,H, while the detailed seven-strand test tracks eleven levels with final order G,A,E,D,C,F,B; cylindrical boundary orders and partial successor diagrams remain experimental data.'),
    (144, 'Examines elementary two-pivot detours in several local configurations.', 'Five local drawings compare direct and bent paths through marked vertices, including two differently colored dashed alternatives; no universal equivalence of the alternatives is asserted.'),
    (145, 'Writes successive strand orders beside an oriented crossing network.', 'The initial orders ABCDEFG, ABCEDGF, ABCEGDF, ABCGEDF, ABGCEDF and AGBCEDF show successive local exchanges; later circled AG/GA blocks and branching arrows are unresolved parts of the sweep calculation.'),
]
with (B / 'reading_rows/154.tsv').open('a') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    for n, a, b in rows:
        w.writerow(['154', f'his_french/154/154_scan{n:03}.tex', a, b, 'sec:deployment'])

with (B / 'flags/154.tsv').open('a') as f:
    csv.writer(f, delimiter='\t', lineterminator='\n').writerow([
        '154', 'his_french/154/154_scan137.tex', '164',
        'French p.r. s.o.; English with respect to s.o.',
        'Retain p.r. as relative position; s.o. probably abbreviates stable oriented.',
        'The surrounding sheets use p.r. systematically for position relative, including the stable/oriented cell dictionary on136. Translating it as the preposition with respect to obscures the mathematical object.',
        'likely',
    ])

with (B / 'READING/154_working.md').open('a') as f:
    f.write(r'''

## Scans 137–140: testing the frame iteration and a finite permutation model

Scan137 follows a much longer chain of positions than the earlier four-step examples. The lower drawing lists D₁ through D₂₀ and repeatedly traverses the old contact labels s₁,…,s₅,s₆=s₁. Later passes insert additional pivots t₂ and t₃. An upper panel explicitly identifies D₅ and D₁₉, but the terminal return in the bottom row remains marked with a question. This is useful evidence of what the iteration has to control: a sweep can expose extra pivots, so the first pass through the original contacts does not establish a uniform circuit length. The page does not furnish a completed periodicity or convergence argument.

Scan138 specifies the frame data more clearly. The moving position has specialty at least2, is oriented, and carries a chosen old vertex s together with an orientation of the ambient surface at s. The latter is also described as a bank of the punctured line D∖{s}. This is consistent with the earlier need for two independent sign choices. The sheet identifies σ₂ with reversal of the line orientation and again leaves σ₀ unresolved. Its lower long lens is explicitly labeled a crossing spindle. The many intermediate chord diagrams supply local tests, not the missing definition of σ₀.

Scan139 is a diagram of the four involutions and their orbit constructions. It displays the six unordered pairs

\[
(\sigma_1,\sigma),\ (\sigma_1,\sigma_2),\ (\sigma_1,\sigma_0),\
(\sigma,\sigma_2),\ (\sigma,\sigma_0),\ (\sigma_2,\sigma_0),
\]

together with the associated products and arrows from the single-involution quotients. The distinction between quotienting by the group generated by a pair and following the orbit of its product remains essential: they do not carry the same orientation data. The diagram does not identify every quotient with a geometric cell class.

Scan140 gives an entirely explicit four-state example. Write the states as a⁺,a⁻,b⁺,b⁻, the two banks of each of two displayed edge pieces. Then

\[
\begin{aligned}
\sigma'&=\sigma_0=\sigma_2=(a^+\ a^-)(b^+\ b^-),\\
\sigma_1&=(a^+\ b^+)(a^-\ b^-),\\
\sigma&=(a^+\ b^-)(a^-\ b^+).
\end{aligned}
\]

These are the three nonidentity elements of the Klein four group, so σ and σ′ commute and σ₁=σσ′. For example, σ′ sends a⁺ to a⁻ and σ then sends a⁻ to b⁺, exactly as σ₁ does. The same calculation works on the other three states. A proposed new triple is (σ′₀,σ′₁,σ′₂)=(σσ′,σ′,σ). The surrounding spherical sketches mark−1,0,+1 and∞, suggesting a small model for a subdivision or change of presentation.

The sheet also writes one vertex, one face and two edges next to these four bank states. This should not be turned into an Euler-characteristic assertion about an ordinary closed cellular map without further definitions: ordinary complete barycentric flags include both endpoint and side choices, whereas these states were explicitly introduced only as banks. The algebra of the four permutations is secure; the intended geometric normalization is not supplied in full.

## Scans 141–145: named sweep paths, a quartic count, and wiring orders

Scan141 tracks eleven successive moving-line traces through a fixed picture with old strands labeled A through G and a marked central point o. Individual intersection labels record persistence: for example a₈=a₉=a₁₀, and b₋₁=b₁₀. Thickened segments indicate selected pieces of the successive detours. A smaller rectangular chart shows five levels through the same strand names. The labels make this a concrete test of the sweep mechanism, but there is no written claim that the test proves termination or covers all relative positions.

Scan142 continues the local comparison of D,D′,D″ and places two combinatorial expressions at the foot of the sheet. Their simplification is

\[
\binom{\binom n2}{2}-n\binom{n-1}{2}
=\frac{n(n-1)(n-2)(n-3)}8
=3\binom n4.
\]

One precise interpretation is available independently of the uncaptioned diagram. Regard the \(\binom n2\) unordered pairs of old line indices as the edges of Kₙ. There are \(\binom{\binom n2}{2}\) unordered pairs of distinct edges. Those sharing a vertex are counted exactly once by n\(\binom{n-1}{2}\). The remainder is the set of unordered disjoint edge pairs. Each four-element set of indices has three pairings, giving3\(\binom n4\). Thus n=4 gives3, n=5 gives15 and n=6 gives45. This proves the arithmetic and explains the leading term n⁴/8.

In the straight-line dual-plane picture, the same count can enumerate pairwise crossings of joins of the dual points away from those points, provided the joins have no unintended triple concurrence and the initial points have the relevant general-position properties. Without that extra condition, several disjoint edge pairs can produce the same geometric intersection; the formula then counts pairs with multiplicity rather than distinct vertices. The source does not spell out those genericity conditions on142, so they cannot be silently assumed in a later global count.

Scan143 turns the pictures into wiring diagrams. A small rectangular boundary model lists A,…,H on one side and H,…,A on the other. The larger seven-strand chart follows eleven marked levels and ends, as written, in G,A,E,D,C,F,B. This is a different test, not the full reversal displayed in the smaller idealized model. Another panel puts the two circular orders on the rims of a cylinder; a final partially drawn grid and branching arrow diagram track only some successor paths. Scan144 then isolates local two-pivot detours, comparing a direct route and a bent route, with two differently colored dashed alternatives in the last panel. No general equivalence is stated.

Scan145 makes the successive orders particularly explicit. The first six rows read

\[
\begin{gathered}
ABCDEFG,\quad ABCEDGF,\quad ABCEGDF,\\
ABCGEDF,\quad ABGCEDF,\quad AGBCEDF.
\end{gathered}
\]

The first change simultaneously interchanges D,E and F,G; the following changes move G past D, then E, C and B through adjacent exchanges. Afterward the sheet circles a block transcribed alternately as AG or GA, highlights changing blocks among B,C,E,D,F, and branches the arrows at crossings. The last displayed order is GAEDCFB, with one uncertain letter. These later rows are retained as a partially resolved calculation, rather than forced into a unique permutation algorithm. The lower diagrams show the local directed crossing network responsible for the simultaneous exchanges.

**Current primary coverage:** all supplied scans001–145 except absent011 and099;143 authored page rows. Next unread:154_scan146.tex. Secondary material remains deferred.
''')
