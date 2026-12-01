# Mathematical notes on cote 133, scans 30–40 and 42

## What the pages do

**Scan 30. Counting a completed game of Go.** Grothendieck distinguishes the moves played by black and white, the stones still on the board, the prisoners of each colour and the two territories. The two scores are $S=Q'+T$ and $S'=Q+T'$. He works out their difference $D=S-S'$, then writes the corresponding calculation for $D'=-D$. The extra move is recorded by $\varepsilon=N-N'$.

**Scan 31. Scoring an agreed position.** White has just played and both players have territories regarded as unassailable. Lower-case letters count the position with virtual prisoners. Grothendieck compares its conventional score difference $d$ with $D$ and proposes taking $\varepsilon=1$ to compensate black for the first move. The question in the margin belongs to that proposal.

**Scans 32–33. Legal moves at the end of the game.** The prohibition on playing a stone into capture has two exceptions, Ko and “remplissage d'un trou”. Grothendieck then qualifies the obligation to play. A group $E$ has just two liberties $c,c'$. Filling one may let the other player take $E'=E\cup\{c\}$ at the other. The additional condition “inattaquable” asks what $B$ could play in either liberty if it were $B$'s turn. The sentence runs across the sheet boundary.

**Scan 34. Who plays last.** Black and white have $\rho$ and $\rho'$ groups, each with at least two eyes. The live rule assigns the last move to white when $t-2\rho\leq t'-2\rho'$, and to black when $t'-2\rho'<t-2\rho$. The corresponding results are $D=d$ and $D=d-1$. The claim about *exactly* two eyes lies inside the cancelled block.

**Scans 35–36. Extensions of formal groups.** The title sheet opens a new subject. Section I starts with an extension of a $p$-divisible group and considers a largest $p$-divisible a-toric subgroup, its centrality, and how it behaves on extending the base field or passing to subgroups and quotients. Section II reverses the roles in the extension. Its product assertion carries the qualification “à isogén. près du moins”. The short argument marked “Dém” introduces $T$, a product decomposition, and $DG\cap T=\{e\}$.

**Scan 36. An extension problem.** The diagram under “Solution” has $L_1\to L_0$ and $D_1\to D_0$ between common end terms $\Pi_1,\Pi_0$, with an action $\theta$. The following formulas form $D'$ by a sum over $\Pi_1$ and $L'$ by a product over $\Pi_0$. The next bracket assigns the obstruction to $H^3(\Pi_0,\Pi_1)$ and the indeterminacy to $H^2(\Pi_0,\Pi_1)$.

**Scan 37. The centre and a cocycle.** In the general situation Grothendieck gives a map $\varphi_G$ from $\operatorname{Cent}(G_0)\cap\operatorname{Ker}\theta$ to $Z^1(\Pi_0,\Pi_1)$ and describes its kernel. The special case uses $D_0$ in the source and $\operatorname{Hom}(\Pi_0,\Pi_1)$ in the target. The box concerns quasi-unipotence of the intersection. The underlined line asks for unipotence of the whole centre of $D_0$.

**Scan 38. Tests for unipotence.** Three boxes distinguish the centre of the derived group, the abelianization of $G/Z$, and the centre of $G/Z$. Below them a different expression, the abelianization of the derived group, is circled and sent by an arrow to “vérifier”. The adjective in the middle box remains doubtful.

**Scan 39. A central extension.** A diagram of the centre and derived group is followed by the sequence with successive terms $1,\mathfrak z,D,\widehat H,1$. The adjacent list calls $H$ a connected linear algebraic group and describes $D$ as a central extension of $\widehat H$ by $\mathfrak z$. The last arrow $\mathfrak z\to\mathcal Z$ is labelled a homomorphism of commutative formal groups.

**Scan 40. Extensions, complexes and cochains.** An extension with middle term $E$ and a partly overwritten multiplicative formula lead to the additive expression $\psi(x+y)-\psi(x)-\psi(y)=\varphi(x,y)$. Two sets of complexes and diagrams compare hatted and unhatted groups. A question mark labels one arrow. At the foot a second expression separates two terms by braces, alongside a degree-two cohomology group with faint subscripts.

**Scan 42. Pairing two central extensions.** For a smooth connected algebraic group with a Chevalley decomposition, $L$ is the affine subgroup and $A$ the abelian quotient. Grothendieck also takes $M=G_{\mathrm{aff}}$, the largest affine quotient, with kernel $Z$. Diagram $(D)$ places $L\cap Z=\mathfrak z$ at its left. He describes $G$ over $A\times M$ by the two central extensions with middle groups $L$ and $Z$, subject to smooth connected $L$ and $Z_{\mathrm{aff}}=1$.

**Scan 42. The Picard parameter.** A second list starts from $L,A,\mathfrak z\subset\operatorname{Cent}(L)$ and the extension $Z$. The last display identifies the parameter for $Z$ as a map $D(\mathfrak z)\to\underline{\operatorname{Pic}}_{A/k}$. Grothendieck leaves the condition $Z_{\mathrm{aff}}=1$ to be made explicit.

## Statements left without proof

- **Scan 33.** After the play at $c$, the opponent “capturerait $E'$ — et de proche en proche il capturerait tous les pions de $A$”. The single capture is described. The subsequent captures are asserted.
- **Scan 34.** “alors c'est blanc qui joue le dernier” and “c'est noir qui joue le dernier” follow the two inequalities. Each inference is stated directly.
- **Scan 36.** Section I opens “Extension d'un $p$-divisible par un lisse (ou unipotent) est triviale”. The bracket also states “Tout sous-groupe $p$-divisible a-torique est central”. Section II qualifies its product assertion with “à isogén. près du moins”. No general proof of these extension assertions appears on the sheet.
- **Scan 36.** “obstruction nulle dans” $H^3(\Pi_0,\Pi_1)$ and “indétermination dans” $H^2(\Pi_0,\Pi_1)$ are attached to the extension data. The sheet gives neither the cocycle defining this obstruction nor its construction.
- **Scan 37.** For the general $\varphi_G$, “dont le noyau est l'image de $Z(G)$ dans $G_0$”. The special case has the distinct formulation “dont le noyau doit être nul”, accompanied by an interpretation in terms of $L_0$.
- **Scan 38.** The boxes read in part “$\operatorname{Cent}(\operatorname{Der}G)$ unipotent” and “$\operatorname{Cent}(G/Z)$ unipotent”. They stand together without an argument on this sheet.
- **Scan 42.** “on sait que” introduces the properties of the affine quotient and “$Z$ central dans $G$, $Z\longrightarrow A$ épi”. Later “On sait déterminer les ext. centrales” introduces $\operatorname{Ext}^1(A,\mathfrak z)=\operatorname{Hom}(D(\mathfrak z),\underline{\operatorname{Pic}}_{A/k})$. The text calls the category rigid and cites $\operatorname{Ext}^0=\operatorname{Hom}(A,\mathfrak z)=0$.

## Questions and conjectures

- **Scan 31.** “est-elle indépendante de la suite du jeu ?” refers to $\varepsilon$. A marginal question mark accompanies “compenser l'avantage du noir (de commencer) en posant $\varepsilon=1$”.
- **Scan 36.** The checklist for the largest a-toric subgroup includes “exist.”, “stabilité par ext. corps de base” and “induction”. A later corollary trails off at “par un facteur....?”.
- **Scan 36.** “$DG\cap Z(G)$ est-il $\simeq$ unipotent, i.e. ne contient pas de $\mu_p$ (sur $k$ alg. clos) ?” The further instructions include “Traiter cas $\Pi_0$ $p$-divisible”, “Dire quels sont les $L_1\xrightarrow{d}L_0$ possibles” and “Condition pour que $G$ soit linéaire”.
- **Scan 37.** “En fait, on doit avoir ‘mieux” introduces the underlined expectation “$\operatorname{Cent}(D_0)$ unipotent”.
- **Scan 38.** “$(\mathrm{Dér}\,G)_{\mathrm{ab}}$ unipotent ?” points directly to “vérifier”.
- **Scan 40.** The leg from $L$ to $\Pi_0$ in the lower-left diagram bears “?”. There is no accompanying prose.
- **Scan 42.** “et il reste à expliciter la condition $Z_{\mathrm{aff}}=1$” is the unfinished problem at the foot of the last leaf.

## Slips

- **S30.1 · Scan 30, lines 41 and 44.** Possible sign slip, low confidence about the intended correction. The right-hand calculation reads $r^2-D'=2(P'+T')+\varepsilon$. The last line gives $D'=2(P'+T')-r^2+\varepsilon$. Rearranging that last line gives $r^2+D'=2(P'+T')+\varepsilon$. Changing the sign before $D'$ would reconcile the two displays. The elevated power and heavy retracing on the sheet warrant caution.
- **Scan 42, lines 10 and 15.** The manuscript reads “et là suite” and “que celà entraîne”. In the first, the noun *suite* calls for the article *la*. The usual spelling of the pronoun in the second is *cela*. The crops show the letters *l-a* and *c-e-l-a*, each with a separate small stroke above the final *a*.

## Pointers

- **Scan 32.** “Cas du ‘Ko’ cf plus bas” points forward. “exceptions $1^\circ$ et $2^\circ$ plus haut” returns to the numbered rules. Scan 33 ends with “par la règle du Ko”.
- **Scan 36.** “TSVP” is a physical direction to turn the sheet. Scan 37 opens “Dans la situation générale des ext. pan.”.
- **Scan 42.** “décomposition en ext. de Chevalley” names Chevalley. The markers $(*)$, $(**)$ and “diagramme $(D)$” are references local to this leaf. No publication is specified.

## Remarks of the model

- **Model remark · high confidence.** On scans 31 and 34 the same last-move choice is expressed in two different ways. The first leaf proposes assigning $\varepsilon=1$ in scoring. The second separates the cases $\varepsilon=0$ and $\varepsilon=1$ using inequalities. The first leaf explicitly poses independence from subsequent play as a question.
- **Model remark · high confidence.** On scan 38, $\operatorname{Cent}(\operatorname{Der}G)$ inside the rectangle and $(\mathrm{Dér}\,G)_{\mathrm{ab}}$ inside the oval are different constructions. The “vérifier” arrow starts at the oval. This distinction matters when reading the apparent list of assertions.
- **Model reading question · scan 30, lines 3, 25 and 40–44.** The frozen area expressions use $r^2$. The alternative $\nu^2$ merits consideration wherever the board side recurs. The two letters in the heading are formed differently. The short left stroke and tall hooked right stroke at the foot resemble the side letter on scan 31, line 14. The clearest examples are in 030_goban.png and 030_finaleps.png (466, 1476, 704, 1548). Confidence in identifying a single letter throughout is low.
- **Model reading question · scan 40, line 58.** The frozen reading is a minus between the two underbraced terms. A plus now looks more likely. In 040_signebas.png (1705, 912, 1789, 996), a short upright crosses the horizontal stroke and ends in a darker point below it. Vertical paper ruling passes through the same area. This concerns the sign *between* the braces. The two minus signs inside the second brace are distinct. Confidence in the plus reading is moderate.
