# Mathematical notes on cote 121, scans 49–52 and 54–60

## What the pages do

**A coarsest partition (49).** Given a locally finite family of closed subspaces $T_\alpha$ of $X$, Grothendieck asks for a partition into connected leaves such that every $T_\alpha$ is a union of leaves. He states that among the strictly admissible partitions with this property there is a coarsest one, compatible with restriction to opens. He starts an induction on dimension to identify its open leaves.

**Restriction and filtration (50).** The closures of the leaves meeting an open set $U$ carry the order induced by their intersections with $U$. The argument identifies open leaves with maximal elements, locally and globally. A separate passage describes a descending, locally finite filtration by closed sets and imposes local conditions on the connected components of its successive differences.

**Connected components (51).** Connectedness of a leaf need not survive restriction to an open set. Condition (C) takes the connected components after restriction, requires local finiteness and specifies what happens when one component meets the closure of another. The second half gives an argument in both directions for the open-leaf criterion.

**Closed leaves (52).** The first list defines an admissible partition. The second describes the closures by a locally finite closed cover, its intersections and the nowhere density of proper inclusions. To recover a leaf from $\Phi_i$, remove all the strictly smaller $\Phi_j$ that it contains. A marginal observation identifies the least closed leaf through a point.

**Moderate compact spaces (54).** A category with finite limits is equipped with a conservative, left-exact functor to compact spaces. Subobjects give moderate subspaces. A map can be tested by its graph. The image axiom leads to a surjection followed by a monomorphism. The descent lemma identifies the graph of the descended map as the image of a graph.

**Special ind-objects (54–55).** An increasing sequence of compact stages satisfies an interior condition comparing three stages. Its limit is used to describe a locally compact space exhausted by compact subsets. The resulting structures, maps and closed subsets are called pseudo-moderate.

**The line and the interval (55–56).** The extra data on the real line are restated on $I_1=[-1,1]$ using bounded rational dilations. The next conditions concern the point $1$, addition or the midpoint map, and multiplication. The notes then consider moderate real-valued functions on a compact moderate space.

**Reconstruction from cubes (56–57).** M5 gives an injective moderate map from each object into a finite-dimensional space. Families $\mathcal M_n$ of allowed compact subsets of cubes are described by closure conditions. Embeddings represent structures. Graphs represent maps and changes of embedding. The construction on 57 takes a cube dimension and an allowed compact subset as an object.

**Limits and the operations as graphs (57–58).** The diagonal gives identity maps. The composition calculation uses two graphs. Products are tested on their two projections, and the equalizer calculation imposes equality of the two target coordinates. The point, scalar maps, midpoint and product are then expressed as loci in powers of $I$.

**An ambient category and pushouts (59–60).** The cube construction is reformulated in a category $\mathcal K$ with finite limits. The successive conditions concern images, effective epimorphisms, finite unions of subobjects and disjoint sums. For a span of monomorphisms the last page asks for a moderate structure on the ambient pushout which makes the two maps moderate and has the universal property. The selection ends at its diagram.

## Statements left without proof

- **49.** “Parmi celles-ci, il y en a une plus grossière que toute autre. Sa formation commute à la restriction à tt ouvert.” There is a dimension reduction and the beginning of the construction. The sheet ends with “Soit”. The leaves in this selection do not finish that induction.
- **54.** The first corollary says the subobject map “est injective” and its order is induced by the other one. The second says an application is moderate “sss son graphe l'est.” Both are stated as consequences of the preceding axioms.
- **55.** The special stages “y forment un système fond. de compacts”. The functor “est exact à g” and “conservatif”. The paragraph also asserts a pseudo-moderate image for a proper pseudo-moderate map. It gives no separate argument for these statements.
- **55–56.** “tous les points $x\in\mathbb Q\subset\mathbb R$ sont modérés” and the moderate functions “forment un vectoriel sur le corps $\mathbb R_{\rm mod}$”. The text names the operations used and states the consequences.
- **59–60.** “À équivalence près […] ces données équivalent” introduces the reformulation in $\mathcal K$. “Cette condition est équivalente à” introduces the image condition, and “Celà équivaut” introduces the finite-sum condition. The leaves state these equivalences. The descent implication also appears in the margin.

## Questions and conjectures

- **50.** “égalité au voisinage de $x$ $\Longrightarrow$ égalité partout ?” The page answers “Oui” and appeals to the nowhere density of a smaller closed leaf.
- **54.** “Est-ce que $f'$ épi (effectif)” and “se factorise par $Y'$ ?” The text first identifies the epimorphism and then gives the graph lemma for the factorization question.
- **55.** “peut-être pas transportable” qualifies the functor on special ind-objects.
- **60.** “on cherche $X\amalg_Y Z$ dans $\mathcal M$ avec $\varphi$ y commutant.” The desired structure and its universal property are specified. The concluding diagram gives the span, the disjoint sum and the pushout.

## Slips

| ID and place | Manuscript reading | Possible intended form and reason |
|---|---|---|
| S50 · 50, filtration III | $X^{i-1}$ rare dans $X^i$ and $V^i=X^i-X^{i-1}$ | The smaller member of the displayed descending chain is $X^{i+1}$. Using $i+1$ in these statements and their bracketed consequence makes the difference a stratum. |
| S52 · 52, just before II | $\Phi_i=F_i$ | $\Phi_i=\overline F_i$. The passage has just introduced the closed leaves. The equality with the bar is written explicitly below the reconstruction. |
| S54 · 54, lemma | The underlying map is $H$ in the hypothesis, then $h$ in the conclusion, and the resulting arrow is $h\colon Y'\to\lvert Z\rvert$. | A lift can be written $h\colon Y'\to Z$ with $\lvert h\rvert=H$. The distinction accounts for the capital in the hypothesis and the underlying-space bars at the target. |
| S55 · 55, proper image | $f(x)$ “est une partie pseudo modérée de $Y$” | Possibly $f(X)$, the image of the domain of the proper map. The lowercase reading is clear. The smaller claim about an individual point would require interpreting its image as a singleton. |
| S56 · 56, final graph | $\Gamma_{i'i^{-1}}$ in the test for $\varphi\colon X\to Y$ | $\Gamma_{i'\varphi i^{-1}}$. The source of $i'$ is $Y$. The preceding paragraph uses $i'i^{-1}$ for two embeddings of the *same* space. |
| S57a · 57, object and composition lines | Objects are $(n,K)$ in the definition and $(K,n)$ in the composable pair. | The same two entries are interchanged. Using $(n,K)$ and its primed counterparts throughout would agree with the definition. |
| S57b · 57, composition | $\Gamma_{fg}=p^{-1}(\Gamma_f)\cap q^{-1}(\Gamma_g)$ | The intersection lives in the triple cube. Its projection onto the first and last coordinate blocks is the graph of $g\circ f$. This concerns the missing projection regardless of how the juxtaposition $fg$ is read. |
| S58a · 58, converse for a product | $q^{-1}(\Gamma_g)$ and $I^{m+n,n'}$ | The second projection keeps the source and second target coordinates, so the inverse image uses $\Gamma_{f'}$. The common source of $p$ and $q$ has dimension $m+n+n'$. |
| S58b · 58, equalizer | The expression after applying $r$ is said to belong to $\mathcal M_{n+n'+n'}$. | The intersection is in the larger cube. Its image under the stated $r\colon I^{n+n'+n'}\to I^n$ belongs to $\mathcal M_n$. |
| S58c · 58, M′4, 3° | The locus for $z=xy$ opens with a round parenthesis and closes with a brace. | An opening brace would match the closing brace and the set-builder notation of 2°. |
| S59 · 59, B | $Y'=\operatorname{Im}g$ and “sous-objet de $Y$ par lequel se factorise $g$” | As a subobject of $Y$, the factor is the image of $f=i\circ g$. The effective epimorphism $g$ has target $Y'$ and has all of $Y'$ as its image there. |

## Pointers

- **52.** “utiliser la description marginale de $j$ tel que $x\in F_j$” refers to the least closed leaf through $x$ in the margin of the same page.
- **56.** “L'axiome supplémentaire suivant sera renforcé par la suite” introduces M5. The reference gives no external title or location.
- **58.** “les conditions supplémentaires b) avant M4), et M4)” points back to the interval operations on 55.
- **59.** “Comme $3^\circ$, mais sans supposer que $\sigma|K$ soit mono” identifies the hypothesis dropped by $3^\circ$ bis. These leaves name no external paper, person or archive cote as a reference.

## Remarks of the model

- **R49 · Model reading question, medium confidence.** In the parenthesis after $\dim X=0$ on scan 49, the frozen word is *malgré*. *Unique* fits the low first strokes and the long descender in the next group. The crop shows neither a clear tall medial *l* nor a detached final acute accent. The text retains *malgré*, which was unmarked at the freeze. The original location is (745,1134,1280,1203) in scan pixels.
- **R52 · Model qualification, high confidence under the indexed-family reading.** If two indices name the same $\Phi$, condition II alone cannot select a unique index through a point. Two copies of the one-point space satisfy the listed conditions and give the point two indices. Taking the family of *distinct* closed leaves removes this ambiguity.
- **R55 · Model reading question, low confidence.** In the displayed-in-prose direct limit on 55, the limit index reads $i$ or $n$, and the index of the stage reads $j$ or $i$. One repeated index would fit the preceding formula. The descender at the stage is compatible with $j$.
- **R56 · Model reading question, low confidence.** The first numeral in the list immediately before “une algèbre” on 56 looks like $3^\circ$ or $1^\circ$. The preceding list on 55 starts with $1^\circ$. The doubled curve on 56 prevents a firm choice.
- **R57 · Model reading question, low confidence.** On scan 57, in the definition of the terminal object, the frozen deleted group reads $K=$ with a doubt mark. The two horizontal strokes after $K$ meet a curve on their left. If the curve belongs to the sign, $K\in$ is also possible. The cancellation crosses that junction. The crop is 057_terminal, box (642,1876,1090,1994).
- **R58 · Model observation, high confidence for the interval calculation.** Scan 55 uses $[-1,1]$, while 56 sets $I=[0,1]$. In 58, the locus $y=qx$ inside $I^2$ for $q=-1$ contains only $(0,0)$ with the latter interval. On the interval in 55, $x\mapsto -x$ is defined into the same interval everywhere. Interpreting one locus as the full graph of the earlier map therefore depends on the choice of interval.
