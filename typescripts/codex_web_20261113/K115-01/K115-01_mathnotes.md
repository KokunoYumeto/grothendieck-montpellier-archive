# Mathematical notes on cote 115, scans 2–15

## What the pages do

**Title and worksheets (scans 2, 3, 5, 7, 8 and 13).** The cover names functorial correspondences and duality of toposes. Job-control statements underlie the mathematics on scans 3 and 8. Scans 5 and 7 carry line-printer banners, scan 7 also has a small ink diagram of job cards, and scan 13 is a machine report.

**Variance (scan 3).** Two comparisons involving a functor $f$ stand above a calculation indexed by $A/b$. Turning the page brings a second calculation into reading position. Its tables and diagrams pair $A$ and $B$, each in several variances, and place single and double exclamation marks above or below arrows and Hom. Broad pen strokes run across this second calculation.

**Bifunctors (scan 4, lines 3–40).** Taking $B=A^\circ$ gives the Hom bifunctor $H_A$. Grothendieck relates presheaves on $A\times B$ to functors on one variable with values in presheaves on the other. He defines the lower $!$ by preservation of inductive limits and the upper $!$ by preservation of projective limits.

**External products (scan 4, lines 42–95).** The two projections give relative internal Homs. For a presheaf $X$ on $A\times B$, maps $L\boxtimes M\to X$ are expressed by holding $L$ or $M$ fixed. The last part turns to maps *between* external products, their relation to Yoneda and exponentiation by a pullback.

**Several variables (scan 6).** A diagram gathers the equivalences around $(A\times B)^\wedge$. Grothendieck then partitions a finite index set into blocks $I_j$ and divides the blocks into positive and negative classes. The lower diagram collects the resulting covariant and contravariant variables in two ways.

**Pairing and contraction (scan 8).** $H_A(\Phi,\Psi)$ is represented in either argument by one of two conjugate functors, $\varphi_A$ and $\psi_A$. On the two representables indexed by $a,b$, it gives $\operatorname{Hom}_A(a,b)$. The contraction $H^A(\Phi,\Psi)=\Phi *_A\Psi$ gives $\operatorname{Hom}_A(b,a)$ in the same positions. The two boxes $\Phi*a=\Phi(a)$ and $a*\Psi=\Psi(a)$ specify evaluation at a representable.

**Toposes (scan 9).** A cancelled draft passes from products of categories to expressions involving $X_1$, $X_2$, their duals and $\mathcal F$. It tries the signed blocks of indices again, reverses a 2-cell in a small diagram and ends with maps to and from toposes. The product sign in one of the $\mathcal F$ expressions is doubtful.

**Change of category (scan 10).** Two boxed pairings move $f^{\circ *}$ and $f^*$ across angle brackets as $f_!$ and $f^\circ_!$, respectively. Only the first right-hand bracket carries the subscript $B$. A short cancelled qualification stands at the right.

**A category of triples (scan 11).** A fully faithful inclusion $A\hookrightarrow B$ associates two functors and a composition pairing to an object $x$ of $B$. In an abstract triple $(H_*,H^*,\alpha)$, a morphism acts forward on $H_*$ and backward on $H^*$. The displayed compatibility compares the two evaluations in $\operatorname{Hom}(a,b)$.

**Duality and images (scan 12).** The construction of triples is compared with passage to opposite categories. For $A\to A^\wedge$, the two components associated to $F$ are written $F$ and $a\mapsto\operatorname{Hom}(F,a)$. After a question about commutativity, Grothendieck takes the full subcategory on the union of essential images and draws the restriction and extension functors associated to $f$.

**Intersection and union (scan 14).** The first diagram puts $\operatorname{Kar}(A)$ below two embeddings into a category of set-valued functors. The sheet then compares full subcategories $M_1,M_2$ of $M$, their intersection $N$, and primed versions of these categories. The category $\Sigma'$ joins the two primed subcategories along $N'$.

**Sheaves and cosheaves (scan 15).** An example with an abelian target accompanies a string of Hom identifications. Setting $A=B^\circ$ puts $M$-valued cosheaves on $A$ beside $M$-valued sheaves on $B$. At the foot, passing to $M^\circ$ exchanges the ordinary and checked $\mathcal F$ and introduces an opposite category.

## Statements left without proof

| Scan and lines in the page file | Words or formula on the leaf | Claim |
| --- | --- | --- |
| 4, 58–63 | $X(L,M)=\operatorname{Hom}_{A\times B}(L\boxtimes M,X)$ | Both partial Hom descriptions give this set. |
| 4, 69–78 | “est pleinement fidèle”, “le composé est le foncteur canonique dit « de Yoneda »” | The domain written for the external product is the pair of whole presheaf categories. See M4-F below. |
| 4, 89–95 | “la flèche étant la flèche canonique”, “on trouve donc” | The canonical map from $p_B^*L$ to $(p_B^*L)^M$ is asserted to be an isomorphism. See M4-E below. |
| 6, 38–49 | “toutes les flèches des diagrammes sont des équivalences de catégories” | The note gives the equivalences and explicitly assumes $I,J$ finite in the generalisation. |
| 8, 20–32 | “ce qui caractérise $\psi_A$ à iso unique près”, “cela caractérise $\varphi_A^\circ$ à iso un. can. près” | The triangles on representables and the respective preservation of limits or colimits determine the two functors. The margin identifies the corresponding functors for $A^\circ$. |
| 8, 41–48 and 64–69 | “iso si $\Phi\in\operatorname{Ob} A$ ou $\Psi\in\operatorname{Ob} A$”, “$H_A$ prolonge $\operatorname{Hom}_A$”, “ce qui le caractérise à iso. unique près” | The adjunction maps are isomorphisms on representables. Restriction to representables and the specified preservation property characterise each pairing. |
| 10, 5–9 | $\langle\Phi_*,f^{\circ *}(\Psi^*)\rangle_A\simeq\langle f_!(\Phi_*),\Psi^*\rangle_B$ | This comparison and its companion for $f^*$ appear together without an argument. |
| 11, 43–47 | “on en déduit un foncteur” | A fully faithful inclusion gives a functor from $B$ to the category of triples. |
| 12, 3–14 | “canonique”, “Il suffit que $f$ soit strict. génér.”, “$\varphi^\natural$ fidèle” | Opposites are asserted to commute with the construction. The margin proposes strict generation or a cogenerator condition as sufficient for full faithfulness. The qualifier on the latter is uncertain. Faithfulness is asserted in the presheaf example. |
| 14, 30–40 | “on définit une catégorie $\Sigma'$”, “un foncteur pl. fid. $\Sigma'\to M$”, “$N'\to N$ n’est pas tjrs une équivalence” | The full embedding is asserted and the last warning is given without an example. |
| 15, 33–48 | $\mathcal F(\mathcal X,M)^\circ\simeq\check{\mathcal F}(\mathcal X,M^\circ)$ | This and the adjoining Hom descriptions state the passage from sheaves to cosheaves under duality. |

## Questions and conjectures

- **Scan 3, lines 3–10.** A question mark sits over each of two proposed isomorphisms. The first compares $H_A$ and $H_B$. The second compares $\operatorname{Hom}_B(b,f(a))$ with a Hom into $a$ in $A^\wedge$. The case of the letter after $f^*$ in the latter is uncertain.
- **Scan 6, lines 53–55.** A small character beside the vertical equivalence may be “?”. Its other reading is a crossed exclamation mark. “Je suppose $I,J$ finis pour ‘play safe’” gives the scope of the displayed generalisation.
- **Scan 8, lines 55–58.** “Que peut-on dire des morphismes d’adjonction $\alpha_\Phi$, $\beta_\Psi$ ?” Grothendieck asks “Iso (si et) seulement si … est représentable ?” and “Est-ce tjrs une équivalence faible (sans doute pas).” He then asks whether $\varphi_A,\psi_A$ “transforment-ils équiv. faibles en itou ?”
- **Scan 9, lower part of the cancelled draft.** “$\mathcal F(X^\vee)$ ?” follows the diagram of two dual arrows. The crossing runs across the question as well as the calculation.
- **Scan 12, lines 7 and 18–31.** “Cas où $f^\natural$ est pl. fidèle ?” The diagram also asks “comm.?” and the following line asks “$v=v'\circ\varphi_*$ ?” The identity after precomposition with $u$ is written as known.

## Slips

**M4-D · Scan 4, lines 58–67.** The “savoir $b\mapsto{}^dX(b)$” parenthesis gives $\underline{\operatorname{Hom}}_B(p_B^*L,X)$ as its value. That is the expression just assigned to ${}^sX(L)$. Applying the displayed definition of ${}^dX$ to $b$ would give $\underline{\operatorname{Hom}}_A(p_A^*b,X)$. The following lines contain an insertion and cancelled subscripts. Confidence in this proposed emendation is low.

**M11-H · Scan 11, lines 5–11. Low confidence as an emendation.** Both definitions end with $\operatorname{Hom}_B(a,x)$. The argument on the left of the second definition is marked $a$ or a dot. For the covariant component the expected value at $b$ is $\operatorname{Hom}_B(x,b)$, since the arrows in the adjacent composition are $a\to x\to b$.

**M11-C · Scan 11, lines 23–24 and 34–39. Possible change of label.** The backward component is introduced as $\varphi^*\colon H'{}^*\to H^*$. The diagram labels the upward arrow $\varphi'_*$, also used in the equality below. Using $\varphi^*$ there would agree with the definition. The letter of the argument in the equality is uncertain, so the attribution of a slip is low confidence.

## Pointers

**Scan 4, line 74.** “le foncteur canonique dit « de Yoneda »” explicitly names Yoneda. The sheet gives no bibliographic reference. The numbered sheets refer back to their own formulas and diagrams. No other named person, paper or archive cote is cited in this packet.

## Remarks of the model

**M4-F · High confidence.** I checked the unrestricted full-faithfulness assertion on scan 4 by taking $A=B$ to be the terminal category. The external product is then Cartesian product of sets. There are two maps of pairs from $(\varnothing,\{0\})$ to $(\varnothing,\{0,1\})$. Both induce the unique function $\varnothing\to\varnothing$.

**M4-R · High confidence.** The restriction to pairs of representable presheaves is fully faithful. The external product of the representables at $a,b$ is represented by $(a,b)$, and its maps to the representable at $(a',b')$ are exactly pairs of component maps. Scan 4 singles out $L=a$, $M=b$ just above the unrestricted assertion.

**M4-E · High confidence.** The final canonical map on scan 4 also has a finite test. Take both indexing categories terminal and both $L$ and $M$ to be a two-element set. Of the four functions $M\to L$, the map from $L$ reaches just the two constant functions.

**M4-U · High confidence.** If $M$ is terminal, the displayed conclusion does hold. Pullback preserves the terminal object, and evaluation identifies $X^1$ with $X$.

**M6-I · Low confidence.** In scan 6, lines 44–47, the coproducts bind $j\in J^+$ and $j\in J^-$ while their summands use $I_{j^+}$ and $I_{j^-}$. The two signs on the summands are visible. A possible reading of the convention is that $j^\pm$ means the very same $j$ viewed in its signed part. The previous line defines the blocks only as $I_j$.

**Reading question · Scan 7, lines 20–25. Low confidence.** The frozen sketch shows boxes at A and D, a doubled box at B and an oval at C. Finer returning strokes around the boxes could also be pencil loops. At B and C they meet the oblique connector, and at D they meet the lower edge of the box. Their connections remain uncertain on detail `007-sketch.png`. A supplementary drawing includes the thin paths and the detached L-shaped stroke to the left of the diagram. [Editable scan 7 sketch](details/K115-01_115_scan007_sketch.tex)

**Reading question · Scan 11, lines 43–47. Low confidence.** The frozen argument uses $f^*(x)$ and $f^{\circ *}$, while the name on the earlier embedding admits both $f$ and $\varphi$. In both components the vertical stem has a loop on either side. The stroke in `011-fstar.png` and `011-rights.png` could also be a $\varphi$ written through an $f$.

**Diagram enclosure · Scan 12, lines 62–65.** The manuscript groups all six objects of the final diagram inside a freehand curve open at the lower left. The hashed page file gives its objects and arrows. The accompanying diagram source includes the enclosing stroke. [Editable scan 12 diagram](details/K115-01_115_scan012_diagram.tex)

