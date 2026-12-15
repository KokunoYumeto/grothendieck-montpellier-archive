#!/usr/bin/env python3
"""Assemble a complete, reviewable Picard comparison; no admission or counters."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import json

B = Path(__file__).resolve().parents[1]
R = B / 'records'
target = R / 'drafts/PICARD_ROOT_COMPARISON_05_DRAFT.md'
assert not target.exists(), target
inputs = [
    ('drafts/PICARD_POSITIVE_GRAM_ROOT_PRECOMPARISON_65.md', '81cba30922a14fe926bd55178acab31cc8876539dc1826275d29822afb4096f9'),
    ('drafts/PICARD_CONTROLLED_SPLITTING_ROOT_PRECOMPARISON_58.md', '930995a7da211ce673e7f6bf377b1b47fd59c72b5aea591ccefe9a9259f22331'),
    ('drafts/PICARD_PERSISTENT_COMPONENTS_ROOT_PRECOMPARISON_43.md', 'bbdb7812cbb8c43d5d42d611462c00303e724368d28204b481674b53daac5443'),
]
records = []
for name, expected in inputs:
    p = R / name
    assert sha256(p.read_bytes()).hexdigest() == expected, p
    records.append({'path': str(p), 'bytes': p.stat().st_size, 'sha256': expected})
p43 = R / inputs[2][0]
s65 = (R / inputs[0][0]).read_text()
s58 = (R / inputs[1][0]).read_text()
s43 = p43.read_text()

head = r'''# Fermeture du Picard numérique par des diviseurs communs

**Dossier complet de comparaison racine, encore soumis à clôture des lectures distinctes.** Crédit : GPT-6 Astra (OpenAI), ChatGPT Pro mode ; /root ; effort non exposé. Ce document rassemble en une seule investigation les composantes persistantes, la scission proportionnelle et le critère matriciel. Les preuves préalables43,58,65 conservent leurs dates et leurs expositions propres. La présente rédaction, postérieure à leur confrontation partielle et aux audits primaires, ne constitue pas une nouvelle preuve indépendante antérieure aux sources.

## I. Question, domaine obtenu et conventions

La question du tome porte sur les familles propres, plates et de présentation finie à fibres géométriquement réduites connexes, et demande quelles conditions sur les composantes et leur spécialisation rendent fermé le Picard numérique ; elle demande aussi une éventuelle caractérisation après toutes les bases traits par des réseaux verticaux sur des altérations régulières. Son identifiant est `PAPER:6f7f53825a85:ques-p09-reduced-closedness`, dans le papier09, question `ques-p09-reduced-closedness`. Le résultat ci-dessous décide un domaine suffisant supplémentaire. Il ne caractérise pas toutes ces familles et ne fournit pas l’équivalence générale avec les réseaux d’altérations.

Une classe est numériquement triviale si son degré sur toute courbe intégrale propre de la fibre géométrique est nul. Le sous-foncteur \(P^\tau\) est celui des classes du faisceau fppf de Picard dont toutes les restrictions géométriques sont numériquement triviales. Les fibres connexes sont supposées non vides. Les cycles maximaux sont pris avec leurs longueurs génériques. Une liste finie de morphismes propres ne désigne jamais des morphismes finis.

Voici les conclusions réunies.

1. Un arbre de diviseurs communs dont la matrice signée d’intersection est positive définie ramène la trivialité numérique à deux nombres d’intersection.
2. Si toutes les fibres d’une famille projective satisfont ce critère, son Picard numérique est ouvert et fermé sur une base quelconque. La représentabilité du Picard cible découle des hypothèses géométriques ; elle n’est pas une hypothèse supplémentaire.
3. Sur les traits, le critère peut être imposé séparément à chaque bloc de spécialisation d’une composante générique. Sa globalisation par tous les traits pertinents conserve une base localement noethérienne. La persistance du nombre de composantes en est un cas particulier.
4. Une liste finie de familles projectives de ces types, à images propres couvrant chaque fibre de la cible, suffit également sur une base quelconque, sans hypothèse sur les Picard des sources.
5. Une famille normale explicite de surfaces sur \(\mathbf C[[t]]\), génériquement géométriquement intègre et spécialement à deux composantes, satisfait le critère. Son image de prolongement numérique est propre et aucune composante spéciale n’est rationnellement cartiérienne. Elle échappe aux quatre domaines déjà admis ainsi qu’au critère intermédiaire de persistance et à sa couverture par sources géométriquement intègres.

Les points1–4 et leurs conséquences immédiates, avec le témoin5 qui prouve la stricte augmentation du domaine décidé, constituent au plus **une** réduction supplémentaire de la même question.

## II. Fondations humaines et portée exacte

L’indice de Hodge employé est celui de SGA6, exposéXIII,7.1 et7.4(i), pour les diviseurs sur un schéma projectif intègre de dimension au moins deux, dans toute caractéristique. Il ne suppose ni lissité ni normalité. Pour une polarisation ample \(H\), la forme \(q(A,B)=ABH^{d-2}\) est négative définie sur \(H^\perp\) après quotient par l’équivalence numérique, tandis que \(q(H,H)>0\). Sa preuve et son cas d’égalité ont été relus dans les audits43,53 et59, selon leurs périmètres et dates respectifs. Un audit supplémentaire67 est en cours ; aucune lecture de son rapport final n’est encore revendiquée.

La constance d’Euler sur une base quelconque est Stacks, lemme36.32.2, tag0B9T. Pour \(f\) propre de présentation finie et un module de présentation finie plat sur la base, le complexe de cohomologie est localement représenté par un complexe parfait compatible aux bases dans la situation utilisée. La somme alternée des dimensions de ses fibres est la somme alternée des rangs de ce complexe fini. Les tags0B91,0A1D,0A1H et0BDJ précisent ce mécanisme ; la descente de la platitude requise est bien contrôlée par04AI,05LY et02JO. Nous appliquons ce résultat à des fibrés sur une famille plate, donc à des modules plats sur la base.

Pour \(X/S\) propre plat de présentation finie à fibres géométriquement réduites connexes non vides, les fonctions globales sont universellement celles de la base et le Picard fppf est un espace algébrique quasi-séparé, localement de présentation finie. Les sources exactes et leurs chaînes de descente sont les tags0E0L,0D2C et0DMD, avec les preuves et limites d’import décrites dans l’audit61. Une section globale n’est pas demandée : après une base fppf fournissant une section, la rigidification donne la présentation locale, puis la descente et le quotient fppf donnent le faisceau de Picard. Une section sera utilisée séparément dans la preuve par traits pour disposer d’un vrai fibré représentant une classe.

Kleiman, *The Picard scheme* (version2005 contrôlée),6.16 fournit la fermeture pour les fibres géométriquement intègres sous la convention localement noethérienne du texte. Il n’est pas utilisé seul pour étendre cette assertion à une base quelconque. La preuve par deux invariants d’Euler ci-dessous établit directement cette portée dans les cas considérés.

## III. Critère sur une fibre

'''
fiber = s65[s65.index('Soit \\(Z\\) projectif réduit'):s65.index('## 4. Familles sur une base quelconque')]
fiber = fiber.replace('## 2. Preuve complète de l’étape d’indice', '### III.2. Preuve de l’étape d’indice').replace('## 3. Inclusion de la condition proportionnelle et cas de deux composantes', '### III.3. Cas inclus')
fiber = fiber.replace('La forme humaine de l’indice de Hodge déjà inspectée dans SGA6 XIII7.4(i)', 'La forme humaine de l’indice de Hodge de SGA6 XIII7.4(i)')
fiber = fiber.replace('Nous travaillons avec des combinaisons réelles de classes, par extension de la forme négative définie ; on peut également se restreindre aux espaces vectoriels finis engendrés par les classes rencontrées.', r'''Le passage aux coefficients réels se justifie sur chaque espace rationnel de dimension finie engendré par les classes rencontrées, auquel on adjoint \(H_i\). Sur son orthogonal rationnel à \(H_i\), la matrice de la forme est rationnelle et strictement négative sur tout vecteur rationnel non nul, par le cas d’égalité humain. Par densité, son extension réelle est négative semi-définie. Si elle avait un noyau réel non nul, la matrice rationnelle serait singulière et posséderait un vecteur rationnel non nul dans son noyau, contradiction. Elle est donc négative définie. Cette justification n’ajoute pas une hypothèse de finitude globale du groupe de Néron–Severi.''')

families = r'''
## IV. Familles sur une base quelconque

Soit \(f:X\to S\) projectif plat de présentation finie, à fibres géométriquement réduites connexes non vides, pures d’une dimension fixée \(d\ge2\). Fixons un fibré relativement ample \(H\). Supposons que chaque fibre géométrique admette un arbre et des diviseurs comme enIII, avec matrice positive définie. Aucun choix relatif des arbres, des diviseurs ou de leur nombre n’est demandé. Alors \(P^\tau\subset P=\operatorname{Pic}_{X/S}\) est ouvert et fermé.

Sur une base test quelconque \(T\to S\) portant un vrai fibré \(L\), posons
\[
p_t(a,b)=\chi(X_t,L_t^{\otimes a}\otimes H_t^{\otimes b}).
\]
C’est un polynôme en les deux exposants entiers de degré total au plus \(d\). Les différences finies d’ordre total \(d\) donnent exactement
\[
\Delta_a\Delta_b^{d-1}p_t(0,0)=L_tH_t^{d-1},\qquad
\Delta_a^2\Delta_b^{d-2}p_t(0,0)=L_t^2H_t^{d-2}.
\tag{IV.1}
\]
En effet, chaque différence tue les monômes dont l’exposant dans sa variable est trop petit. Parmi les termes de degré total au plus \(d\), seuls ceux des multidegrés \((1,d-1)\) et \((2,d-2)\), respectivement, subsistent. Les factorielles produites par les différences annulent les factorielles des coefficients d’intersection du polynôme. Les termes de degré inférieur disparaissent, sans hypothèse de lissité.

Chaque fonction d’Euler évaluée en un couple d’entiers est localement constante sur \(T\) par0B9T. Les deux membres de(IV.1) sont donc localement constants, puisqu’il s’agit de sommes finies. Leur lieu commun d’annulation est ouvert et fermé et commute aux changements de base. Le critèreIII l’identifie exactement au lieu où \(L\) est numériquement trivial sur les fibres géométriques.

Un élément de \(P(T)\) est représenté par un vrai fibré après une couverture fppf de \(T\). Deux représentants de la même classe deviennent isomorphes modulo un fibré tiré de la base après raffinement fppf ; ce dernier n’a aucun effet sur leurs restrictions géométriques ni sur(IV.1). Les ouverts fermés obtenus coïncident sur les recouvrements doubles et descendent. Ainsi le produit fibré du sous-foncteur numérique avec chaque \(T\to P\) est représenté par cet ouvert fermé de \(T\). Cette égalité de sous-foncteurs traite aussi les bases tests non réduites. La représentabilité de \(P\) résulte deII. Aucun fibré universel sur \(X\times_SP\) n’a été supposé.

## V. Blocs de spécialisation et persistance des composantes

### V.1. Le cycle de chaque bloc

'''
blocks = s43[s43.index('Soit \\(R\\) un DVR strictement hensélien'):s43.index('## 3. La spécialisation des fibrés numériquement triviaux')]
blocks = blocks.replace('Cela prouve exactement T40.', 'Cette conclusion donne le cas de persistance des composantes.')
blocks = blocks.replace(r'\tag{1}', r'\tag{V.1}')
blocks += r'''
### V.2. Spécialisation lorsque chaque bloc satisfait le critère

Supposons \(d\ge2\), et soit \(Z_a=\bigcup_{i\in I_a}C_i\) l’union **réduite** du bloc. On exige que \(Z_a\), avec la restriction de \(H\), satisfasse le critèreIII ; cette exigence porte sur le schéma réduit et les mêmes diviseurs communs, non sur la fibre schématique entière de \(W_a\). Soit \(L\) un vrai fibré sur le total, numériquement trivial sur la fibre géométrique générique. Son degré mixte et son carré mixte sur chaque \(W_{a,\eta}\) sont nuls. Par la constance d’Euler sur la famille projective plate \(W_a\), les mêmes deux coefficients sont nuls au spécial. Le dévissage selon le cycle maximal(V.1) donne
\[
L|_{Z_a}\,H|_{Z_a}^{d-1}=0,
\qquad
(L|_{Z_a})^2H|_{Z_a}^{d-2}=0.
\]
Les éventuelles structures et supports de dimension inférieure de \(W_{a,s}\) n’interviennent pas dans ces coefficients de degré total \(d\). Le critèreIII impose la trivialité numérique sur \(Z_a\), donc sur chaque composante du bloc. Les blocs couvrent les composantes spéciales ; toute courbe de la fibre spéciale est contenue dans l’une d’elles. Ainsi \(L_s\) est numériquement trivial.

Lorsque le nombre géométrique de composantes reste le même, tous les blocs sont singletons. Le critèreIII s’applique automatiquement à chacun, car sa matrice est vide. En dimension un, la même preuve emploie seulement le degré, et sa nullité sur chaque composante est exactement la trivialité numérique. On retrouve donc, pour toute dimension pure \(d\ge1\), le critère de persistance du nombre de composantes. Aucune réciproque n’est affirmée.

### V.3. Globalisation par les traits

Sur une base localement noethérienne, supposons le Picard localement de présentation finie et sa partie numérique ouverte et compatible aux bases, dans le contexte projectif propre plat déjà décrit. Exigeons le critère de blocs après chacun des changements de base par les traits intervenant dans le test de spécialisation, avec les extensions qui scindent leurs composantes géométriques. Alors \(P^\tau\) est fermé.

Prenons un atlas étale schématique \(U\to P\). Il est localement noethérien. Sur tout ouvert affine noethérien de \(U\), l’ouvert \(U^\tau\) est constructible. Il suffit de démontrer sa stabilité par spécialisation. Le lemme de traits Stacks054F réalise une spécialisation par un DVR, avec les extensions résiduelles permises. Les composantes géométriques génériques se définissent sur une extension finie séparable, car la fibre est géométriquement réduite. On remplace le trait par un DVR dominant dans cette extension, puis par sa stricte hensélisation. L’existence d’un tel DVR relève du passage par normalisation et localisation, ou de Krull–Akizuki ; l’excellence du DVR initial n’est pas requise. La trivialité numérique ne change pas après les extensions de corps.

Sur le trait strictement hensélien obtenu, la fibre spéciale géométriquement réduite possède un point lisse rationnel sur le corps résiduel séparablement clos. Le relèvement hensélien fournit une section. Les fonctions globales universelles et la rigidification le long de cette section donnent un vrai fibré représentant la classe du Picard relatif, modulo les fibrés de la base. La preuveV.2 transmet sa trivialité numérique du générique au spécial. Ainsi \(U^\tau\) est stable par spécialisation, donc fermé. La fermeture descend de l’atlas à \(P\).

Cette preuve traite toutes les spécialisations de l’atlas, et non les seules sections d’un trait fixé. Sa portée reste localement noethérienne. Pour le cas de persistance, la constance locale du nombre des composantes géométriques subsiste sous tous les changements de base, donc fournit précisément la condition de blocs singletons requise.

## VI. Couvertures propres en nombre fini

Soit \(S\) quelconque et \(X/S\) propre plat de présentation finie, à fibres géométriquement réduites connexes non vides. Supposons une liste finie de morphismes propres \(g_j:Z_j\to X\) dont les images couvrent chaque fibre géométrique. Chaque \(Z_j/S\) est projectif plat de présentation finie et possède soit des fibres géométriquement intègres non vides, soit une polarisation et les hypothèses deIV dans une dimension fixée au moins deux. Alors le Picard numérique de \(X/S\) est ouvert et fermé.

Pour un vrai fibré \(L\) sur \(X_T\), le lieu où \(g_j^*L\) est numériquement trivial sur les fibres est ouvert et fermé parIV. Dans le cas géométriquement intègre, la dimension est localement constante : le polynôme de Hilbert d’une polarisation relativement ample est localement constant et son degré est la dimension de la fibre non vide. En dimension au moins deux on utiliseIII avec un sommet ; en dimension un, le degré est une différence finie d’Euler ; en dimension zéro, toutes les classes sont numériquement triviales. Aucun Picard des sources n’intervient.

La trivialité numérique sur \(X_{\bar t}\) équivaut à celle de tous ces tirés en arrière. Pour le sens direct, une courbe de \(Z_{j,\bar t}\) est soit contractée, soit dominante de degré fini positif sur sa courbe image ; la formule de projection donne dans les deux cas un degré nul. Pour la réciproque, soit \(C\) une courbe intégrale de \(X_{\bar t}\). Les images des \(Z_{j,\bar t}\) sont fermées par propreté, sont en nombre fini et couvrent \(C\). L’irréductibilité de \(C\) impose que l’une de ces images contienne \(C\). Dans la fibre de \(Z_j\) au-dessus du point générique de \(C\), choisissons un point fermé. Son corps résiduel est une extension finie de \(\bar t(C)\) ; son adhérence est une courbe propre \(C'\) dominante de degré fini positif sur \(C\). Donc
\[
\deg(g_j^*L|_{C'})=[\bar t(C'):\bar t(C)]\deg(L|_C).
\]
Le membre de gauche est nul, d’où la nullité du degré sur \(C\), y compris dans le cas inséparable. Cela prouve l’équivalence.

Le lieu numérique sur \(T\) est ainsi une intersection **finie** d’ouverts fermés. La descente fppf deIV le représente dans le Picard cible, lequel est représentable parII. Ni la dimension pure de la cible, ni la projectivité de la cible, ni la finitude des morphismes \(g_j\), ni la représentabilité des Picard sources n’ont été introduites.

## VII. Une famille qui scinde et échappe aux domaines antérieurs

### VII.1. Définition globale

Posons \(R=\mathbf C[[t]]\), \(K=\mathbf C((t))\). Soit \(C\) la courbe elliptique de Legendre \(y^2=x(x-1)(x-2)\), avec origine \(O\). Soit \(F/R\) la courbe elliptique lisse \(y^2=x(x-1)(x-(2+t))\), munie de son origine. Le discriminant est une unité de \(R\), donc cette famille est lisse. Écrivons
\[
Y=C_R\times_RF,\quad U=\{O\}\times_RF,\quad V=C_R\times_R\{O\},
\quad D=U+V,\quad\mathcal L=\mathcal O_Y(D).
\]
Soit \(s\) la section canonique de \(\mathcal L\) de diviseur \(D\), et posons
\[
\rho=(x_C+x_F)s^2,\qquad\beta=s^2+t\rho.
\]
La multiplication définie par \(z^2=\beta\) sur \(\mathcal O_Y\oplus\mathcal L^{-1}\) donne une algèbre et un morphisme fini localement libre de rang deux
\[
q:X=\operatorname{Spec}_Y(\mathcal O_Y\oplus\mathcal L^{-1})\longrightarrow Y.
\]
Prenons \(H=q^*\mathcal L\). Les vérifications qui suivent établissent toutes les propriétés utilisées, y compris la portée de la norme et l’obstacle au prolongement numérique.

### VII.2. Fibres et fermeture

'''
witness = s58[s58.index('On reprend les notations du paquet53.'):s58.index('## 9. Points à auditer et portée de l’intégration') if '## 9. Points à auditer et portée de l’intégration' in s58 else s58.index("## 9. Points à auditer et portée de l'intégration")]
witness = witness.replace('On reprend les notations du paquet53. ', '')
witness = witness.replace('Le graphe à deux sommets satisfait A,', 'Le graphe à deux sommets satisfaitIII,')
witness = witness.replace('satisfont donc A.', 'satisfont doncIII.')
witness = witness.replace('déjà contrôlé en43.', 'rappelé enII et vérifié dans les audits primaires43 et61.')
witness = witness.replace("La représentabilité du Picard en espace algébrique localement de présentation finie relève du théorème de Picard déjà utilisé dans les domaines antérieurs, sous ces hypothèses de platitude cohomologique en degré zéro. Le contexte du témoin sera de nouveau confronté au locateur exact lors de l'audit. La section2 donne alors la fermeture numérique", 'La représentabilité du Picard en espace algébrique localement de présentation finie est celle deII. La sectionIV donne alors la fermeture numérique')
witness = witness.replace('## 5. Support du lieu non régulier et normalité', '### VII.3. Support du lieu non régulier et normalité').replace("## 6. Aucune composante spéciale n'est rationnellement cartiérienne", "### VII.4. Aucune composante spéciale n’est rationnellement cartiérienne").replace('## 7. Le défaut de prolongement par la norme', '### VII.5. Le défaut de prolongement par la norme').replace('## 8. Exclusion de la réunion antérieure', '### VII.6. Exclusion de la réunion antérieure')
old = "Les deux courbes génériques de \\(Y\\) ne sont pas géométriquement isogènes, par le calcul de l'invariant \\(j\\) déjà établi dans43. Le groupe numérique générique du produit est engendré par les deux axes, par rigidité et seesaw."
new = r'''Les deux courbes génériques de \(Y\) ne sont pas géométriquement isogènes. En effet, l’invariant
\[
j(\lambda)=256\frac{(\lambda^2-\lambda+1)^3}{\lambda^2(\lambda-1)^2}
\]
vaut1728 en \(\lambda=2\), tandis que \(j(2+t)\) est une série non constante. Toute courbe isogène à la courbe constante \(C\), sur une clôture algébrique de \(K\), est un quotient par un sous-groupe fini. En caractéristique zéro, celui-ci est contenu dans \(C[n]\) pour un entier \(n\) ; tous les points de ce groupe fini sont définis sur le corps algébriquement clos constant \(\mathbf C\). Le quotient est donc défini sur \(\mathbf C\) et possède un invariant \(j\) constant, contradiction. Une isogénie dans l’autre sens donne une isogénie depuis \(C\) par dualité. Cet argument subsiste après toute extension des corps en jeu.

Le groupe numérique générique du produit est engendré par les deux axes. Pour le voir, soit \(N\) un fibré sur le produit géométrique. En tensorisant par les inverses des tirés en arrière de ses deux restrictions aux axes, on obtient un fibré trivial sur les axes. Ses restrictions au second facteur, paramétrées par le premier, définissent un morphisme pointé vers \(\operatorname{Pic}^0\) du second, son elliptique duale. La rigidité des variétés abéliennes transforme ce morphisme pointé en homomorphisme ; l’absence d’isogénie impose qu’il soit nul. Le principe de seesaw rend alors le fibré trivial, compte tenu de ses restrictions normalisées. Ainsi toute classe numérique est une combinaison des axes. Les théorèmes de rigidité, de seesaw et de dualité utilisés sont ceux des sections2,5,8 de Milne, *Abelian Varieties*, édition2022 effectivement lue dans l’audit59 ; ce sont des imports humains, tandis que leur application et l’exclusion par \(j\) sont écrites ici.'''
assert old in witness
witness = witness.replace(old, new)
witness = witness.replace('la section6 exclut chaque composante', 'VII.4 exclut chaque composante')
witness = witness.replace('Posons \\(M=q_s^*\\mathcal O_A(\\Delta)\\).', r'Notons \(V_X\) l’espace rationnel des classes numériques de vrais fibrés sur \(X_s\), et \(E_X\) le sous-espace engendré par les restrictions de tous les vrais fibrés du total, sans condition de trivialité générique. Posons \(M=q_s^*\mathcal O_A(\Delta)\).')
witness = witness.replace("Le lemme général de produit employé dans cet ancien dossier demeure un outil sous ses propres hypothèses ; il n'est pas transformé en une classification de tous les totaux normaux non \\(\\mathbb Q\\)-factoriels.", r'''Le lemme général de produit de l’ancien dossier demeure un outil sous ses propres hypothèses. Il autorise même un facteur réduit à un point dont le Picard est étale ; cette possibilité triviale ne classe pas le facteur inconnu et ne décide pas le présent \(X\). On ne peut donc l’invoquer comme une classification de tous les totaux normaux non \(\mathbf Q\)-factoriels. La variante ancienne de produit de deux courbes est également exclue : sur le corps générique de caractéristique zéro, les facteurs géométriquement réduits d’un produit normal sont normaux (par fidélité plate sur les facteurs), donc ces courbes sont géométriquement lisses ; leur produit est lisse. Le générique de notre \(X\) possède le point double deVII.3.''')

tail = r'''
## VIII. Calculs auxiliaires et limites de leur rôle

Sur la surface spéciale \(A=C\times C\), les axes \(U,V\) et la diagonale \(\Delta\) ont pour matrice d’intersection
\[
\begin{pmatrix}0&1&1\\1&0&1\\1&1&0\end{pmatrix},
\qquad \det=2.
\]
Cette matrice prouve l’indépendance de ces trois classes ; elle ne prétend pas donner toute la base du groupe de Néron–Severi. Les normes et les restrictions suffisent à l’obstacle deVII.5, sans calculer exactement le rang de son conoyau.

Le calcul local peut être mis sous la forme formelle exacte
\[
F=\zeta^2-u^2v^2-t(u^2+v^2).
\]
En effet, dans l’équation deVII.3, écrivons les unités \(\alpha_C=A^2\), \(\alpha_F=B^2\) à l’aide de leurs racines carrées formelles, et posons \(u=a/A\), \(v=b/B\), \(\zeta=z/(AB)\). Ce changement est inversible ; l’équation initiale est \(A^2B^2F\). Le support absolu non régulier reste la section \((u,v,\zeta)=0\). La fibre spéciale de l’idéal jacobien absolu, équation comprise, donne
\[
\mathbf C[[u,v]]/(u^2+v^2,u^2v,uv^2),
\]
de base \(1,u,v,u^2,uv\) et de longueur5. Les relations impliquent \(v^2=-u^2\), \(u^3=v^3=u^2v=uv^2=0\), et il n’existe qu’une relation de degré deux, d’où les dimensions graduées \(1,2,2\). Ce quotient de longueur5 n’est pas l’affirmation que le schéma jacobien global est réduit ; la normalité utilisait seulement son support de codimension deux. Cette précision vient de la reconstruction59 et de la comparaison formelle racine69, après exposition à59 ; elle ne reçoit pas de crédit indépendant rétroactif.

Les contrôles exacts des dossiers53,58/60,59 et61 comparent les coefficients des polynômes de Legendre, les neuf points critiques, les matrices de Gram, les normes, les différences finies d’Euler et les vingt-cinq produits de cette base jacobienne. Les vérifications racines64,68,69 et les POST conservent les vrais diffs, les relectures et les rejeux effectivement exécutés. Les contrôles finis n’établissent ni le critère uniforme d’indice ni la descente fppf ; leurs preuves sontIII–VI. Aucun certificat Lean ni expertise humaine n’est enregistré.

## IX. Comparaison, provenance et état du dossier

Les quatre domaines déjà admis sont : les courbes classées par la persistance des composantes ; le domaine supérieur de prolongement numérique \(E=V\) ; les traits normaux à composantes spéciales rationnellement cartiériennes, avec leur direction négative à une seule composante ; enfin les deux suites explicites de familles normales de produits à défaut de prolongement et à composantes non rationnellement cartiériennes. Le témoinVII n’appartient à aucun de ces domaines. Cela prouve la stricte augmentation du domaine décidé, sans déduire une classification générale d’un lemme de produit.

Les résultats40 de persistance et de couverture,53 de scission proportionnelle et65 de matrice positive sont imbriqués. L’inclusion proportionnelle est prouvée enIII.3, la persistance enV et la couverture géométriquement intègre enVI. L’abandon de l’hypothèse redondante de représentabilité du Picard cible est une application explicite de l’import humain61. Aucun de ces regroupements, ni les contrôles auxiliaires, ni la longueur jacobienne, ne constitue une seconde réduction.

La recherche d’un énoncé humain couvrant l’ensemble est un contrôle de placement borné, non une preuve de nouveauté historique. Les importations humaines sont distinguées des constructions et comparaisons de l’IA. Les rapports indépendants conservent leur ordre effectif INITIAL, sources publiques, FINAL, puis POST autorisé. Les corrections postérieures ne sont pas rétrodatées. Le rapport racine69 a notamment corrigé, dans un dérivé avec vrai diff, une référence prospective à67 en une référence au dossier61 déjà reçu ; son original est conservé.

Ce brouillon est complet mathématiquement dans le périmètre affiché, mais sa **décision d’admission est différée** jusqu’au gel et à la lecture complète de POST59, de FINAL/POST66 et de FINAL67, avec leur liaison matérielle finale. Il n’a modifié aucun compteur, aucune ligne du recensement humain et aucun statut d’inventaire. La question originale reste ouverte ; le programme général sur base arbitraire, les scissions ne satisfaisant aucun critère établi et la caractérisation par tous les réseaux d’altérations restent à traiter.
'''
text = head + fiber + families + blocks + witness + tail
target.write_text(text)
receipt = {'created_at_utc': datetime.now(timezone.utc).isoformat(), 'status':'DRAFT; no admission',
           'inputs': records, 'output': {'path':str(target), 'bytes':target.stat().st_size,
           'sha256':sha256(target.read_bytes()).hexdigest()}, 'counters_changed':False}
(R / 'drafts/PICARD_ROOT_COMPARISON_05_DRAFT_BUILD.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(receipt,ensure_ascii=False,indent=2))
