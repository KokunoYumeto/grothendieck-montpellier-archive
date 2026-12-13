# Contrôle distinct du passage de la bifibration cohérente à la bifibration ordinaire

Date du contrôle : 10 décembre 2026, UTC. Relecteur : `editorial_galois`, GPT-6 Astra (OpenAI), dans la session `SERIES_BOOK_VI`, `TOME_VI_B`.

Texte contrôlé : `free_bifibration_two_connectivity.tex`, SHA-256 `f6061070d8f49d0d8a976bbf879df4272e44d79b850d48668e5fbbbdb303e3a0`, 8 585 octets. Les deux énoncés sont `lem:homotopy-category-two-connected` et `prop:ordinary-free-total-two-connected`.

## Verdict

**Contrôle ciblé favorable, avec deux précisions rédactionnelles à insérer avant intégration.** Aucun défaut mathématique n'a été trouvé dans le passage de la bifibration cohérente à la bifibration ordinaire libre, ni dans la déduction de deux-connectivité. Les deux précisions portent sur les univers et sur la comparaison entre les tranches strictes et les tranches homotopiques. Elles n'ajoutent pas d'hypothèse à l'énoncé : elles explicitent des conventions et des identifications utilisées dans la preuve.

Ce contrôle a été effectué **après lecture du texte de la preuve**. Il n'est donc ni une reconstruction indépendante à partir de l'énoncé, ni une certification formelle, ni une revue humaine. Le présent fichier ne prononce aucune admission dans les fichiers centraux et ne modifie pas le texte contrôlé. La conséquence concernant la comparaison libre dépend aussi de la proposition antérieure `prop:free-adjoint-homotopy-fibre`, dont la preuve n'a pas été relue dans ce contrôle ciblé.

## 1. Univers : précision nécessaire, aucun agrandissement essentiel

Fixer deux univers de Grothendieck \(\mathcal U\in\mathcal V\). La catégorie \(C\), son objet \(b\), la catégorie \(b/C\), la bifibration cohérente libre et sa catégorie homotopique peuvent être pris \(\mathcal U\)-petits. La construction libre d'Abellán emploie des opérations sur des catégories petites, une suite dénombrable de telles opérations et des localisations par des ensembles petits de flèches ; elle reste petite dans un univers fixé. La présentation de Clarke--Scherer--Zeilberger par formules et termes de preuve finis est également petite dans ce même univers.

Les catégories de foncteurs et la comparaison de leurs propriétés universelles peuvent être considérées dans \(\mathcal V\). La complétion en groupoïde \(|\mathcal E_b|\) possède un modèle \(\mathcal U\)-petit. Tester la propriété universelle sur toutes les \(\mathcal U\)-petites espaces \(S\) suffit donc au Yoneda utilisé dans le texte. Il n'est pas nécessaire d'introduire un espace test de taille supérieure à celle du domaine représenté.

Insertion recommandée : une phrase fixant ces conventions au début de la preuve. Le texte actuel dit seulement « small », ce qui laisse cette convention implicite.

## 2. Pourquoi le total cohérent est une \(\infty\)-catégorie

Il ne suffit pas en général qu'une \((\infty,2)\)-bifibration ait des fibres qui soient des \(\infty\)-catégories. Le point supplémentaire utilisé ici est que la base est le nerf d'une catégorie ordinaire.

Pour \(x,y\in\mathcal E_b\), la catégorie de morphismes de la base est l'ensemble discret \(C(px,py)\). Fixons \(u:px\to py\) et un relèvement cocartésien \(x\to u_!x\). La propriété cocartésienne donne

\[
 \mathcal E_b(x,y)_u\simeq
 (\mathcal E_b)_{py}(u_!x,y).
\]

Le membre de droite est un espace, car la fibre est une \(\infty\)-catégorie, conformément à la proposition 4.5 d'Abellán. La catégorie de morphismes totale est la réunion disjointe de ces espaces, indexée par l'ensemble discret \(C(px,py)\). Elle est donc un groupoïde supérieur. Cela établit exactement l'assertion sur le total, sans hypothèse cachée sur les fibres ordinaires.

Les conditions de préservation des relèvements de dimension deux figurant dans les définitions d'Abellán sont automatiques après cette réduction : les catégories de morphismes sont des espaces, et les 2-morphismes sont inversibles. Elles ne sont pas simplement omises.

## 3. Passage à la catégorie homotopique : préservation et réflexion

### Préservation

Pour une flèche cartésienne choisie, les carrés universels sont des carrés de produits fibrés de mapping spaces au-dessus des ensembles discrets de morphismes de \(C\). Le foncteur \(\pi_0\) commute à ces produits fibrés : au-dessus d'un ensemble discret, le produit fibré est une réunion disjointe de produits de fibres, et \(\pi_0\) commute aux produits. Les carrés donnent donc les bijections d'ensembles de morphismes qui définissent une flèche cartésienne ordinaire. Le raisonnement dual s'applique aux flèches cocartésiennes.

Ainsi \(h\mathcal E_b\to C\) est bien une bifibration ordinaire.

### Réflexion

Supposons qu'une flèche de \(h\mathcal E_b\) soit cartésienne. Comparons-la à l'image d'un relèvement cohérent cartésien ayant le même but et la même flèche de base. Les propriétés universelles ordinaires donnent un unique isomorphisme vertical entre leurs sources. Un représentant de cet isomorphisme dans \(\mathcal E_b\) est une équivalence. Il est effectivement vertical : son image est l'identité dans un ensemble discret de morphismes de la base.

Composer cette équivalence verticale avec le relèvement choisi donne un représentant cartésien de la classe donnée. Tout autre représentant de cette classe lui est relié dans le mapping space correspondant ; la propriété cartésienne est invariante par cette équivalence. La réflexion est donc correcte, et elle est également vraie pour les flèches cocartésiennes.

Cette étape est essentielle : sans réflexion, le passage aux foncteurs préservant les deux classes de flèches ne serait pas établi.

## 4. Catégories de foncteurs et tranches

L'adjonction ordinaire \(h\dashv N\) donne les applications sur les objets. Appliquée à tous les produits avec \(\Delta^r\), elle donne

\[
 \operatorname{Fun}(\mathcal E_b,NF)
 \cong N\operatorname{Fun}(h\mathcal E_b,F),
\]

car \(h(\mathcal E_b\times\Delta^r)\cong h\mathcal E_b\times[r]\). Cette dernière identification peut aussi être vérifiée directement sur les objets et les composantes des mapping spaces. Les équivalences naturelles correspondent donc aux isomorphismes naturels. La préservation et la réflexion de la section précédente identifient les sous-catégories de foncteurs préservant les relèvements.

**Précision à ajouter :** l'universalité cohérente peut être formulée dans une tranche homotopique, alors que \(\operatorname{Fun}_{/C}\) est généralement écrit comme une tranche stricte. Ces modèles sont équivalents dans le cas présent, mais le passage mérite une phrase.

En effet, une bifibration ordinaire \(F\to C\) est une isofibration. Si un foncteur \(H:A\to F\) est muni d'un isomorphisme naturel \(pH\cong r\), on relève ces isomorphismes objet par objet, puis on transporte les flèches de \(H\). On obtient un foncteur \(H'\) tel que \(pH'=r\), avec un isomorphisme naturel au-dessus de l'isomorphisme prescrit. Les propriétés cartésiennes et cocartésiennes sont invariantes sous ce transport. Le même argument s'applique aux catégories de foncteurs à partir d'une \(\infty\)-catégorie grâce à l'identification précédente.

Par conséquent, la fibre stricte des groupoïdes de foncteurs sur le foncteur de base est équivalente à sa fibre homotopique. Il en va de même pour la fibre \(F_b\). Il n'y a pas de changement de propriété universelle caché dans la notation.

## 5. Choix des relèvements dans la construction ordinaire

Le théorème 1.17 de Clarke--Scherer--Zeilberger porte effectivement sur des relèvements choisis et leur préservation stricte. Le texte contrôlé ne peut donc pas seulement citer ce théorème pour conclure à l'universalité sans choix. Son argument supplémentaire par interprétation des formules résout ce problème.

Fixons un choix de relèvements dans \(F\), un foncteur \(U:E_b\to F\) préservant les deux propriétés universelles, et \(x=U(b)\). Soit \(I_x\) l'interprétation préservant les choix. Les objets de la construction libre sont des formules finies ; ils ne sont pas quotientés par les relations sur les preuves. On construit donc une famille \(\eta_S:I_x(S)\to U(S)\) sans ambiguïté sur les objets.

Au générateur, prendre \(\eta_b=1_x\). Pour une formule poussée, le composant est l'unique isomorphisme vertical satisfaisant

\[
 \eta_{f_!S}\,I_x(f_S)=U(f_S)\,\eta_S.
\]

Pour une formule tirée, le composant est l'unique isomorphisme vertical satisfaisant

\[
 U(f^T)\,\eta_{f^*T}=\eta_T\,I_x(f^T).
\]

L'inversibilité vient de l'unicité des comparaisons entre deux relèvements universels de la même flèche. Les identités et les constructeurs de composition donnent immédiatement les carrés de naturalité attendus. Pour un constructeur de division cocartésienne, les deux candidats deviennent égaux après précomposition avec le même relèvement cocartésien, grâce à l'hypothèse d'induction ; son universalité permet de conclure à leur égalité. Pour une division cartésienne, on utilise la postcomposition et l'universalité duale.

Ceci couvre les constructeurs de termes de preuve de la présentation source. Le quotient sur les flèches ne pose pas de problème supplémentaire : les deux membres du carré sont déjà les images par des foncteurs des mêmes classes de termes. La preuve établit la naturalité pour chaque représentant et n'impose aucun choix dépendant du représentant.

Le même procédé, partant d'un isomorphisme vertical \(x\to y\), donne un unique isomorphisme naturel \(I_x\to I_y\). Après normalisation des deux foncteurs, l'évaluation au générateur est donc pleinement fidèle sur les groupoïdes de foncteurs. Elle est essentiellement surjective par l'existence de \(I_x\). On obtient bien

\[
 \operatorname{Fun}_{/C}^{\mathrm{bifib}}(E_b,F)^\simeq
 \simeq F_b^\simeq.
\]

L'équivalence est naturelle en \(F\) et ne dépend pas essentiellement du choix auxiliaire de relèvements. Le texte contrôlé contient cet argument sous une forme condensée mais suffisante ; les deux vérifications de division ci-dessus peuvent être ajoutées pour faciliter la lecture.

## 6. Générateur, unité et comparaison des objets libres

L'objet \(1_b\) de \(b/C\) est bien le générateur à conserver. Il est initial. L'évaluation des foncteurs cocartésiens vers une bifibration sur ce générateur donne le groupoïde de la fibre au-dessus de \(b\) : l'extension le long des flèches de \(b/C\) est déterminée par les relèvements cocartésiens à isomorphisme unique près.

La propriété universelle cohérente et celle de la construction ordinaire, après le contrôle précédent, représentent ainsi le même groupoïde d'objets au-dessus de \(b\). En prenant successivement comme cible chacun des deux objets libres, on obtient des foncteurs en sens inverse sur \(C\). Leur composition et l'identité ont la même image au générateur, donc sont naturellement isomorphes au-dessus de \(C\). La comparaison

\[
 h\mathcal E_b\simeq E_b
\]

respecte le générateur à isomorphisme vertical près. Cette compatibilité suffit pour les espaces classifiants et pour la composante pointée considérée dans le texte. Aucune identité stricte injustifiée entre les deux unités n'est nécessaire.

## 7. Contractibilité cohérente et degré exact de connexité

Dans \(S\times NC\to NC\), toute flèche est cartésienne et cocartésienne puisque sa composante dans l'espace \(S\) est inversible. Les restrictions sur les foncteurs disparaissent donc exactement comme l'écrit le texte. L'évaluation au générateur donne une équivalence naturelle

\[
 \operatorname{Map}(|\mathcal E_b|,S)\simeq S,
\]

d'où \(|\mathcal E_b|\simeq *\) par Yoneda dans les univers précisés plus haut.

Pour le lemme de passage à la catégorie homotopique, chaque application \(M\to\pi_0M\) a des fibres non vides et connexes ; elle est donc 1-connexe. Dans le bar d'une catégorie simplicialement enrichie à objets discrets, le degré zéro est inchangé et les degrés strictement positifs sont des réunions disjointes de produits de telles applications. Le degré \(r\) est donc au moins \((2-r)\)-connexe. La proposition 2.7 de Galatius--Randal-Williams s'applique aux réalisations épaisses des espaces semi-simpliciaux sous-jacents.

Pour rejoindre les espaces classifiants usuels, on peut choisir les réalisations de mapping simplicial sets. Les unités sont des inclusions de sommets, donc des cofibrations ; les barres sont bien pointées. La comparaison entre réalisations épaisses et ordinaires est alors une équivalence faible. L'énoncé coïncide également avec le lemme 5.1.17 de Steinebrunner.

On obtient exactement une application 2-connexe \(|\mathcal E_b|\to B(h\mathcal E_b)\). Son domaine étant contractile, sa cible est connexe et ses groupes \(\pi_1\) et \(\pi_2\) sont nuls. Avec la proposition antérieure sur la fibre homotopique, la suite exacte donne une comparaison 3-connexe : isomorphismes jusqu'au degré deux et surjectivité au degré trois. Elle ne donne aucune injectivité au degré trois, aucune annulation générale des groupes supérieurs et aucune contractibilité faible de \(BE_b\). Le texte maintient correctement cette limite.

## 8. Lectures primaires effectives et dépendances importées

Les lectures ci-dessous ont été effectuées dans ce contrôle distinct, depuis les fichiers primaires locaux. Les copies de sources restent des fichiers de travail.

| Source | Portion effectivement relue | Usage |
| --- | --- | --- |
| Fernando Abellán, *Free bifibrations of \((\infty,2)\)-categories, 2-simplicial objects and the walking adjunction*, arXiv:2609.17282v1 | Introduction ; définitions 2.10–2.20 et définitions voisines 2.21–2.26 ; section 3, définition 3.1, théorème 3.2, construction et preuve complètes, pages imprimées 10–16 ; proposition 4.5 avec preuve, pages 17–18. | Nature des morphismes et des relèvements, universalité cohérente, petitesse de la construction, fibres qui sont des \(\infty\)-catégories. |
| Clarke--Scherer--Zeilberger, arXiv:2511.07314v3 | Introduction et conventions sur les relèvements choisis ; section 1.4 sur les interprétations ; proposition 1.3 et sa preuve, définition 1.4 et lemme 1.5 avec preuve ; section 1.7 complète, lemmes 1.13–1.16 et théorème 1.17, pages 19–21. | Universalité strictement choisie et vérification du passage à l'universalité sans choix. |
| S. Galatius et O. Randal-Williams, arXiv:1403.2334v5 | Proposition 2.7 et preuve complète, page 10, relues à 06:07 UTC. | Connexité d'une réalisation à partir de celle des degrés. |
| J. Steinebrunner, thèse d'Oxford, 2021 | Section 5.1.4, page imprimée 48, définitions et lemmes 5.1.14–5.1.17, y compris la preuve de 5.1.17. | Confirmation primaire du lemme de connexité vers la catégorie homotopique. |
| J. Lurie, *Higher Topos Theory*, LaTeX primaire fourni | Section 1.2.3 : proposition 1.2.3.1 et preuve complète, ainsi que les remarques et la présentation par générateurs et relations qui suivent ; section 2.2.5 : énoncé de 2.2.5.1. | Adjonction \(h\dashv N\) ; théorème de comparaison de modèles utilisé comme résultat humain établi. |

La preuve complète du théorème 2.2.5.1 de Lurie n'a pas été nouvellement relue par ce relecteur. Les fondements cités dans Abellán, l'ensemble de l'analyse des termes de preuve de Clarke--Scherer--Zeilberger, les résultats généraux sur les réalisations bien pointées et la proposition antérieure sur la fibre homotopique sont importés. Ce contrôle ne transforme pas leur utilisation en re-démonstration intégrale de leurs dépendances.

Les URL primaires et les empreintes exactes des fichiers contrôlés sont enregistrées dans le reçu joint. Les attributions humaines demeurent celles des sources ; la normalisation, l'assemblage du pont et le présent contrôle sont des contributions de cette session d'assistance.

## 9. État de remise

Le texte source n'a pas été modifié par le relecteur. Deux ajouts précis ont été recommandés au responsable de l'intégration : conventions d'univers, puis strictification des tranches. Le développement des deux constructeurs de division est une amélioration de lisibilité facultative. Aucun autre obstacle mathématique n'a été identifié dans le périmètre contrôlé.

Ce verdict distinct favorable est un élément d'audit ; l'intégration centrale et le changement éventuel de statut restent du ressort du responsable de la session.
