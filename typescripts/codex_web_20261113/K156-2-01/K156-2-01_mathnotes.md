# Mathematical notes on « Ficelle topologique »

## What the pages do

**Contracting a closed set (scan 2).** Grothendieck writes $X/A$ for the space obtained by collapsing a nonempty closed subset $A$ to a point $a$. For $A\subset X'\subset X$ he compares $X'/A$ with its image in $X/A$. The bracketed argument identifies closed sets by their inverse images. Such an inverse image contains all of $A$ or misses it. This is the criterion used in the remark Q2 below.

**Regular immersion (scans 2–3).** The contracted point has a closed neighbourhood $V$ identified with the cone on a compact space $B$, with $a$ at the vertex and $V\setminus B$ open. Dilations give neighbourhoods $V_t$. Their inverse images $W_t$ in $X$ form a neighbourhood basis of $A$. Removing the boundary $B_t$ separates the interior and exterior in a topological sum. A marginal formula also splits $V_t$ into its open part and its boundary.

**Locality and limiting cases (scan 3).** Four numbered observations concern restriction to a neighbourhood of $A$, the convention for $A$ empty, compact moderate subspaces in a moderate space, and the equivalence between $A$ open, $a$ isolated and an empty cone base. The last observation runs up the margin.

**The two ends (scans 3–4).** A *ficelle topologique* consists of $X$ and an unordered pair of closed, non-open, disjoint subsets $A,B$. The spaces $(X\setminus A)/B$ and $(X\setminus B)/A$ must be connected, and both ends must be regularly immersed. In the variant c′ the closure of each connected component of $U=X\setminus(A\cup B)$ meets both ends.

**Reduction (scans 4–5).** Collapsing the ends separately gives $X'=A\backslash X/B$ with marked points $a,b$. The margin collects the conditions on those two points. The resulting reduced space is connected, as are its complements of either single endpoint. Removing both points can disconnect it. The drawing on scan 5 marks two points of a circle.

**A lieu and its two sides (scan 5).** A *lieu* is a closed subset $C$. An end is itself a lieu. For an interior lieu, $X\setminus C$ splits as a topological sum with $A$ on one side and $B$ on the other. Each side becomes connected when its own end is collapsed. The margin identifies the sides through the two components of the reduced space with $C$ removed. Its account of the case of connected ends still uses $U$ in the subscripts’ base where the main display has been changed to $X$.

**The pieces of a cut (scans 6–7).** The text sets $X_{A,C}=\overline{U_{A,C}}\cup C$ and gives the analogous formula on the $B$ side. It reduces to point-ends and argues that $a$ and $c$ are non-isolated and that the required complements are connected. The argument uses a set both open and closed in a one-point complement. Condition d) still has to be met. A lemma about two closed subsets meeting at $c$ leads to the requirement that $C$ be regularly immersed in $U$.

**Examples and contraction tests (scans 4 and 7).** A note on scan 4 allows a closed subset of $U$ to be collapsed inside a ficelle. Scan 7 tests an interior lieu by contracting $A,B,C$ and looking at the resulting point $c$. Small boundaries $S_{A,t}$ are examples. A second marginal note preserves $C$ as a lieu after collapsing a closed $D$ contained on one side.

**Disjoint lieux (scans 7–9).** If one of $C,D$ is an end, disjointness means they are distinct. For two interior lieux they must be distinct and one must be a lieu of one of the pieces cut off by the other. Scan 8 explains the symmetry. In its row $A,C,D,B$, a bracket runs from $C$ to $B$ above and another from $A$ to $D$ below. The display regroups three pieces glued at $c$ and $d$. Cutting at one interior lieu is also expressed in terms of two ficelles and a homeomorphism of ends.

**Orientation (scan 9).** Fixing one end as origin orients the ficelle. Cutting at two disjoint interior lieux gives three oriented pieces. The maps $h_{21}$ and $h_{32}$ identify the terminal end of each earlier piece with the origin of the next. The manuscript’s five-tuple and its following list give different second subscripts.

**Order (scans 9–10).** For an oriented ficelle, the set written primarily as $F_C$ collects the lieux on the side from $A$ to $C$. The margin gives endpoint cases. The order $C\le D$ is expressed by $F_C\subset F_D$ or $C\in F_D$. A marginal warning distinguishes this test from inclusion of the underlying spaces. The ensuing list gives least and greatest elements, filtering above and below a point, and a point strictly between any two strictly ordered points.

**Finite sets of cuts (scan 10).** Strict comparability expresses disjointness. A disjoint pair defines $F_{x,y}=F_{y,x}$, and reversing the orientation reverses the order. The final statement compares an oriented ficelle with $n$ mutually disjoint intermediate lieux to $n+1$ oriented ficelles with $n$ gluing homeomorphisms.

## Statements left without proof

| Scan | Manuscript words | Scope on these leaves |
|---|---|---|
| 2–3 | « un système fond. de voisinages de $a$ » and « somme topologique » | The conical construction gives the basis and the decomposition. The text proceeds directly to their use. |
| 3 | « est locale » and « Elle a un sens aussi pour $A=\phi$ » | Restriction to a neighbourhood and the convention for the empty set are stated. |
| 3 | « espace modéré compact dans esp. modéré $X$ » and « $a$ est pt isolé $X/A$ » | The moderate case and the three-way equivalence in the margin are asserted. Several words in the parenthetical example remain doubtful. |
| 4 | « et l'inverse est vrai si $U$ n'a qu'un nb fini de composantes connexes » | The implication from c′ to c and this finite-component converse are given together. |
| 4–5 | « alors $(X/C,\{A,B\})$ est une ficelle », « est une ficelle sss » and « Ficelle réduite est connexe » | Quotient stability, the test by reduction, and the connectedness assertion are stated. Scan 5 adds the example about removing both endpoints. |
| 5 | « de façon unique, comme images inverses » | The source identifies the components that give the two sides. The sentence breaks off at « qui contient ». |
| 6 | « il manque encore l'hyp. » and « d) d'immersion locale » | The preceding argument covers the earlier conditions for a piece. The outstanding immersion condition is taken up on scan 7. |
| 7 | « deux parties fermées, telles que $Z'\cap Z''=\{c\}$ » and « il f. et s. » | The lemma about conical neighbourhoods is stated without an argument. See L7 below for the scope of its written hypotheses. |
| 7 | « $\{c\}$ soit un lieu », « Pour $t$ assez petit » and « $C$ est encore un lieu » | The marginal quotient criterion, boundary example and contraction on one side appear without separate demonstrations. |
| 8 | « Tout lieu d'une des ficelles composantes est un lieu de $F$ » and « Équiv. de Catégories » | Extension of a lieu and the gluing equivalence are stated. The subsequent lemma comparing two possible cuts has its own displayed argument. |
| 9 | « La catégorie des ficelles » and « quintuplets » | The oriented equivalence with three pieces and two maps is stated through the data on objects. |
| 9–10 | « Cela signifie aussi que $C\in F_D$ » and « n'implique pas que $C\le D$ ! » | The alternative order test and the caution about the underlying spaces receive no example or further argument here. |
| 10 | « filtrant décroissant », « filtrant croissant » and « (divisibilité) » | The order properties, including the distinct extrema, are listed. |
| 10 | « sss on a $x<y$ ou $y<x$ », « on trouve ordre opposé » and « homéo. de raccordement » | The strict comparison test, reversal of orientation and finite gluing equivalence close the packet. |

## Questions and conjectures

None. The explicit outstanding condition on scan 6 is followed by the lemma and condition Li c) on scan 7.

## Slips

Line numbers refer to the individual TeX page files. Each proposed correction is an editorial reading of the local context.

| Scan, line | As written | Apparently intended | Evidence on the crop and in the sentence |
|---|---|---|---|
| 2, 9 | « sous-espace top. de $X$ » | « de $X/A$ » | The line ends at one unqualified $X$. The displayed inclusion in the same sentence has codomain $X/A$. |
| 3, 6 | $W'_t=X-V_t$ | $W'_t=X-W_t$ | The letter after the minus has one lower vertex. The display underneath calls this set the exterior of $W_t$ in $X$. |
| 3, 14 | « L'hyp. fait » | « L'hyp. faite » | The tall final $t$ has a short exit and no following $e$. The participle qualifies *hypothèse*. |
| 3, 18 | inner $\mathcal P(A)$ | inner $\mathcal P(X)$ | A crossbar joins the two legs of the inner $A$. The following words are « de parties de $X$ ». The typography and subscript of the outer letter remain doubtful. |
| 5, 12 | « où bien » | « ou bien » | A detached accent sits above the end of *ou*. The two branches form a disjunction, with « ou bien » repeated at the second. |
| 6, 12 | $X\setminus\{c\}$ in the last contradiction | $X\setminus\{a\}$ | The small terminal letter is open on its right. The preceding clause places the nontrivial open-and-closed set in $X\setminus\{a\}$. |
| 9, 2 | « symetrique » | « symétrique » | The interlinear adjective has no detached accent above its first $e$. The rise belongs to the following $t$. Scan 7 supplies the accented form. |
| 9, 10 | $F_1,F_1,F_3$ | $F_1,F_2,F_3$ | Both early subscripts are short upright hooks. The next clause names $F_2$, which occurs in both gluing maps. |
| 10, 11 | $a\ne\alpha$ | $x\ne\alpha$ | The letter before the inequality has a closed bowl and raised exit. The quantifier binds $x$, and the condition concerns elements strictly below $x$. |

**Reading questions.** On scan 6, line 12, the frozen « soient » has the alternative « soit ». A wave before the final $t$ leaves the number open. On scan 10, line 9, the frozen letter before $\ne\beta$ is *a*, with *x* as an alternative. The small rounded interlinear form is less distinct than the corresponding *a* in b′. Confidence is low for attributing either apparent irregularity to the author.

## Pointers

None. The lettered conditions, marginal *NB* and « Pour mémoire » on scan 8 refer to the argument on these leaves or have no named addressee. The word following « Pour » remains doubtful.

## Remarks of the model

**Q2 (model, high confidence).** In scan 2 the criterion $Y'\cap A\in\{\varnothing,A\}$ identifies the saturated closed subsets of $X'$. A closed set of $X$ tracing to $Y'$ already has the same intersection with $A$, since $A\subset X'$. This checks the closed-set step in the stated embedding.

**C5 (model, high confidence).** Scan 5's example can be checked directly on its drawing. Removing one marked point of the circle leaves an interval. Removing both leaves the two open arcs between them. The connectedness conditions for the two single-point complements thus allow a disconnected common complement.

**L7 (model, low confidence about the intended scope).** Scan 7 states that $Z'$ and $Z''$ are closed and meet only at $c$. For the implication from the two pieces to the ambient space, take the left and right halves of a closed interval and adjoin to their union a sequence of isolated off-interval points converging to their common endpoint $c$. Both halves have conical neighbourhoods there. Every ambient neighbourhood contains isolated points other than $c$, so none can be a cone with vertex $c$. **L7-local** is the possible restricted reading in which the two pieces cover a neighbourhood of $c$. The preceding cut provides that local cover. The lemma does not state this cover explicitly. The example tests the implication under the written hypotheses.

**N9 (model, high confidence).** On scan 9 the prose and the two displayed domains and targets independently identify the middle piece as $F_2$. This checks the proposed subscript correction in the list of slips. The categorical equivalence has only been recorded here.

The following model remarks identify the cheat-sheet entries consulted on each leaf. Confidence refers to the specified feature of the ink.

| Scan | Model remark and grounds |
|---|---|
| 2 | **High** for the leaders attaching *non vide*, the definition of $a$, *d'ailleurs* and *fermé* (CS02, CS03), the underline through the immersion phrase (CS04), and cancellation at $X'$, *est* and *Sur V* (CS05). CS06 distinguished the interval and dots, CS07 directed comparison of $B/S$ and the marginal capitals, and CS08 kept the compressed expression for *mêmes* abbreviated. **Low** for undertext in the thick marginal crossing. |
| 3 | **High** for the leader before *espace* and the $B_t$ insertion (CS02, CS03), the lines under *locale* and *modéré* (CS04), overwritten $S/B$ and $B/X$ (CS05), and the dot, open raised $o$ and circled divisions (CS06). CS07 prompted comparison of the two power-set letters and CS08 of the abbreviated phrase in the example. **Low** for the damaged earlier wording there. |
| 4 | **High** for the separate insertions *Pour*, $U_i$, barred $U$ and the later $a,b$ clause (CS02, CS03), endpoint underlining (CS04), the older axiom (CS05), and the subscript versus the raised prime (CS06). CS08 helped distinguish the rotated conditions and *nb*. CS01 and CS13 prompted a check of both terminals on the signs linking $A,a$ and $B,b$. **Medium** for the first sign because one terminal is thin. |
| 5 | **High** for the added *Pour*, *fermée* and *espace* (CS02, CS03), the underlined heading and *NB* (CS04), crossed $U$ under $X$ (CS05), the two short verticals below terms (CS06), the open final $u$ in *Lieu* (CS07), and the contractions *comp. conn.* and *néc.* (CS08). Each has a separate baseline, exit stroke or visible crossing. |
| 6 | **High** for the interlinear non-isolation argument and terminal endpoint pair (CS02, CS03), the line under *ouverte* (CS04), the earlier *ouverte et* (CS05), and the final open $c$ after a preceding $a$ (CS06, CS13). CS09 showed why to inspect both strokes of the abbreviated *même*. **Low** for the shortening or word before d) in CS08, where two tall strokes survive. |
| 7 | **High** for the arrow directions (CS01), the crossing of margin and main line (CS02, CS03), the underline ending before $U$ (CS04), the crossed first $D$ clause (CS05), and the primes of $Z$ (CS06). CS06 also prompted inspection of the clipped folio, CS07 of the looped capital for the set of lieux, and CS08 of *seulemt*. **Medium** for the folio and the compressed adverbs. |
| 8 | **High** for the final three-stroke relation and implication (CS01), the inserted $F$ and exchanges (CS02, CS03), the heading rules (CS04), the overwritten subscripts (CS05, CS07), the lowered labels and *déf* (CS06), and the separate shorthand forms *OPS* and *sss* (CS08). The returns and vertical positions distinguish the tiers of the display. |
| 9 | **High** for the old operator beneath *or* (CS05), the short subscripts and heading marks (CS06), the wavy-over-straight isomorphisms (CS09), and the repeated subscript $1$ compared with the lower $2$ (CS13). CS08 prompted a letter-by-letter return to the contracted operator names and retraced wording. **Low** for the rewritten sign naming the set of earlier lieux. |
| 10 | **High** for the inserted orientation, set name, extrema, $x,y$ and finite series (CS02, CS03), the range of the lines under *pas* and *disjoints* (CS04), the cancelled phrase in b) (CS05), the prime and indices (CS06), and the contrast of $x$ with the round $a$ in b′ (CS07). CS08 prompted checks of the contracted nouns. CS01 and CS13 directed attention to the extra sign and older two-headed relation in the top margin. **Low** for that overwritten comparison. |
