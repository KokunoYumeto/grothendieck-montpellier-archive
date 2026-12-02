from motives_patchlib import *
for k in ['12_scan116:82-82','12_scan118:89','12_scan118:102-103','12_scan119:117-121','12_scan120:21','12_scan122:14-14','12_scan122:27-27','12_scan127:22-22']:fr(k)
fr('12_scan117:19-22',('Bonsoir','Good evening'))
e('12_scan118:23',('therefore','good|therefore'))
fr('12_scan120:2-4',('poids','weight'),('niveaux','levels'))
fr('12_scan120:6-7',('poids','weight'),('intervient','occurs'),('avec','with'))
fr('12_scan120:14-19',('niveau','level'),('poids','weight'))
fr('12_scan120:23-23',("Si|L'",'If|The'),('spécial poids','special of weight'))
fr('12_scan120:30-31',('est|se','is|oneself'),('projectif','projective'),('Cas','Case'),('où|en','where|in'))
fr('12_scan120:33-33',(r'relati-|relat\textsuperscript{o}','relati-|relation'),('en|le','in|the'),('général|genre','general|genus'),('même','same'))
fr('12_scan120:35-39',('au vois. de','in the neighborhood of'),('tq|t.q.','such that|such that'),('poids','weight'),('niveau','level'),('peut|pour','can|for'),('on|n','one|n'),('remplacer','replace'),(' par ',' by '),(r'\unsure{si}',r'\unsure{if}'),('est|a','is|has'),(r'un\textsuperscript{\unsure{e|é}}',r'a\textsuperscript{\unsure{e|é}}'),('fibres|fibre','fibers|fiber'),('de dim','of dimension'))
fr('12_scan121:4-4',
("Solution du problème d'introduction d'une",'Solution of the problem of introducing a'),
('(correspondant à la notion de puissance extérieure)','(corresponding to the notion of exterior power)'),
("dans l'anneau",'in the ring'),("dit ``de Grothendieck''","called ``Grothendieck's''"),
("d'un espace topologique localement annelé (par exemple une variété analytique, ou",'of a locally ringed topological space (for example an analytic variety, or'),
(r'différe\deleted{t}nti\deleted{b}a\deleted{\unsure{a|h}}ble, ou un schéma)',r'differe\deleted{t}nti\deleted{b}a\deleted{\unsure{a|h}}ble, or a scheme)'),
("construit à l'aide de la catégorie des complexes ``parfaits'' sur",'constructed with the aid of the category of ``perfect'' complexes on'),
('Ce problème était signalé comme le plus important problème','This problem was pointed out as the most important problem'),('resté','left'),
("en suspens dans le Séminaire de Géomé",'pending in the Algebraic Geome'),("rie Algébrique de l'IHES 1966/67, sur le théorème de Riemann-Roch.",'ry Seminar at the IHES in 1966/67, on the Riemann-Roch theorem.'),
('La nécessité de travailler avec le','The necessity of working with the'),('défini en termes de','defined in terms of'),('complexes','complexes'),
('parfaits, plutôt que de','perfect, rather than only'),('fibrés','bundles'),('vectoriels seulement, est imposé par des','alone, is imposed by'),
('nécess','neces'),("impératifs techniques irrécusables, qui finiront certainement par s'imposer aussi en dehors de la",'incontestable technical imperatives, which will certainly end up asserting themselves also outside algebraic'),
('G|g','G|g'),('éométrie algébrique','eometry'),('La solution de Deligne, comme prévu, passe par l’intermédiaire',"Deligne's solution, as expected, goes by way" ) if 'l’intermédiaire' in '\n'.join(pending['12_scan121:4-4']['fr']) else ("La solution de Deligne, comme prévu, passe par l'intermédiaire d'une construction de","Deligne's solution, as expected, goes by way of a construction of"),
(r'\deleted{puis}',r'\deleted{pow}'),('foncteurs puissances extérieures dans la catégorie dérivée','exterior power functors in the derived category'),('catégorie de','category of'),('de modules','of modules'),('sur $X$','on $X$'),
('en fait, il faut se borner ici aux complexes de','in fact, one must restrict oneself here to complexes of'),('chaines','chains'),('en utilisant la théorie de','using the theory of'),
('La difficulté sérieuse consistait à prouver que ces opérations dans','The serious difficulty consisted in proving that these operations in'),('satisfont aux propriétés algébriques habituelles, permettant d’exprimer par exemple','satisfy the usual algebraic properties, allowing one to express for example') if 'd’exprimer' in '\n'.join(pending['12_scan121:4-4']['fr']) else ("satisfont aux propriétés algébriques habituelles, permettant d'exprimer par exemple",'satisfy the usual algebraic properties, allowing one to express for example'),
('comme polynôme universel à coéfficients entiers en les','as a universal polynomial with integer coefficients in the'),
("Deligne procède par une voie très ingénieuse, en déterminant d'abord la structure",'Deligne proceeds by a very ingenious route, first determining the structure'),
(r'd\deleted{\unsure{e|a}}u',r'o\deleted{\unsure{e|a}}f the'),('-anneau de toutes les','-ring of all the'),
(r'op\deleted{a}érations tensorielles universelles',r'universal tensor op\deleted{a}erations'),("qu'on peut effectuer sur des bundles vectoriels.",'that one can perform on vector bundles.') if "fibrés vectoriels" in '\n'.join(pending['12_scan121:4-4']['fr']) else ('NONE','NONE'),
("Il n'a écrit sa théorie que lorsqu'on travaille au dessus d'un corps de base",'He has written his theory only when one works over a base field'),('finis','finite'),('de caractéristique arbitraire','of arbitrary characteristic'),('Le cas de la caractéristique','The case of characteristic'))
# Earlier replacements transformed the later 'fibrés' occurrence too.
fr('12_scan122:5-6',('Cas très','Very'),('spéciaux|spécial','special cases|special case'))
fr('12_scan122:41',('bon|On','good|We'),('pour|prend','for|take'))
fr('12_scan122:43',('ainsi|avec','thus|with'),('de poids','of weight'))
fr('12_scan123:2-2',
("Trivialite cohomologique d'",'Cohomological triviality of '),(r'\deleted{U}\handwritten{u}n morphisme projectif et lisse',r'\deleted{A}\handwritten{a} projective and smooth morphism'),('de schémas','of schemes'),
('(correspondant intuitivement à une fibration sur','(corresponding intuitively to a fibration over'),('à fibres de variétés projectives non singulières','with nonsingular projective varieties as fibers'),
('est toujours cohomol','is always cohomol'),('giquement','gically'),("En d'autres termes",'In other words'),(r'\deleted{l}\handwritten{L}a suite spectrale de Leray pour la cohomologie',r'\deleted{t}\handwritten{T}he Leray spectral sequence for'),('-adique - ou à coéffi','-adic cohomology - or with real coeffi'),('cients réels dans le cas du corps de base','cients in the case of the base field'),(r'dégén\deleted{r}ère',r'degen\deleted{r}erates'),('Un cas très','A very'),('Ce théorème est','This theorem is'),
('prouvé par Deligne modulo le ``Théorème de Lefschetz\'\' pour la cohomologie des fibres.','proved by Deligne modulo the ``Lefschetz Theorem\'\' for the cohomology of the fibers.'),
(r'\handwritten{S}a démonstration s\'applique également dans le contexte des variétés',r'\handwritten{H}is proof also applies in the context of varieties') if False else ("\\handwritten{S}a démonstration s'applique également dans le contexte des variétés",r'\handwritten{H}is proof also applies in the context of varieties'),
('particulier de ce résultat','special case of this result'),('analytiques, pour une fibration analytique complexe à fibres compactes kählériennes.','analytic, for a complex analytic fibration with compact Kähler fibers.'),
('A very particulier de ce théorème, relatif au cas où le système local de la cohomologie des fibres était trivial, consti-tu','A very special case of this theorem, relating to the case where the local system of the cohomology of the fibers was trivial, constitute'),
(r'\deleted{e}\inserted{ait}',r'\deleted{s}\inserted{d}'),
("le résultat principal de la thèse de Blanchard; mais l'hypothèse de Blanchard n'est réalisée dans presque aucun cas intéressant en géométrie. La démonstration de Deligne est différente bien entendu de celle de Blanchard, que Deligne ne connaissait pas.","the main result of Blanchard's thesis; but Blanchard's hypothesis is satisfied in almost no interesting case in geometry. Deligne's proof is of course different from that of Blanchard, which Deligne did not know."))
fr('12_scan123:4-4',
("Déjà du point de vue transcendant, l'intérêt du résultat de Deligne", "Already from the transcendental point of view, the interest of Deligne's result"),('en top','in topology'),("pour la topologie des variétés analytiques est évident. Dans l'optique du rédacteur cependant, ce sont ses implications en géométrie algébrique abstraite,et à longue échéance, à la théorie des nombres, qui sont les plus intéressantes", "for the topology of analytic varieties is evident. In the writer's view however, it is its implications in abstract algebraic geometry,and in the long term, for number theory, that are the most interesting"),
('Par exemple, l','For example, th'),(r'\handwritten{et}',r'\handwritten{and}'),(r'\deleted{\unsure{c}}\handwritten{C}e sont d\'ailleurs des considérations arithmét',r'\deleted{\unsure{t}}\handwritten{T}hese are moreover arithmet') if False else ("\\deleted{\\unsure{c}}\\handwritten{C}e sont d'ailleurs des considérations arithmét",r'\deleted{\unsure{t}}\handwritten{T}hese are moreover arithmet'),
(r'\unsure{\deleted{qi}iq|\deleted{iq}qi}ues qui avaient amené le',r'\unsure{\deleted{ci}ic|\deleted{ic}ci}al considerations that had led the'),
('rédacteur','writer'),('rapporteur','referee'),('à communiquer à Deligne','to communicate to Deligne'),('la conjecture','the conjecture'),("l'énoncé précédent",'the preceding statement'),(r'\unsure{\deleted{s}c|\deleted{c}s}omme une conjecture',r'\unsure{\deleted{s}a|\deleted{a}s}s a conjecture'),
('Grâce au théorème de Deligne, on peut voir par exemple que les hypothèses de',"Thanks to Deligne's theorem, one can see for example that the hypotheses of"),
("en géométrie diophantienne, interprétées en termes des propriétés d'un endomorphisme de frobénius sur la cohomologie",'in Diophantine geometry, interpreted in terms of the properties of a Frobenius endomorphism on'),
('-adique','-adic cohomology'),('restent valables sous une','remain valid under a'),('impliquent des propriétés analogues dans le cas de coéfficients tord','imply analogous properties in the case of coefficients twist'),
(r'\unsure{\deleted{d}u|\deleted{u}d}s',r'\unsure{\deleted{d}e|\deleted{e}d}d'),
('(pouvant avoir des singularités quelconques, de plus). Le théorème de Deligne sera un des',"(which may have arbitrary singularities, moreover). Deligne's theorem will be one of the"),('nombreux','many'),('ingrédients|ingredients','ingredients|ingredients'),(' techniques ',' technical '),('nécessaires','necessary'),('indispensables','indispensable'),('pour développer la ``théorie des motifs\'\', qui','for developing the ``theory of motives\'\', which'),
(r'\handwritten{s}e\deleted{\unsure{s}}\handwritten{r}\deleted{t}\handwritten{a}',r'\handwritten{will} \deleted{\unsure{i}}\handwritten{b}\deleted{s}\handwritten{e}'))
fr('12_scan125:24',('Ceci est|Cela est','This is|That is'),('pour|que','for|that'),(r'\unsure{est}',r'\unsure{is}'),('colorisé|colimite','colorized|colimit'))
fr('12_scan125:29',('abélienne','abelian'),('exacte|ex.','exact|exact'),('et épaisse','and thick'),('st.bl|stable','stable|stable'),(' par',' under'))
fr('12_scan125:31',('faisceaux','sheaves'),('constr-ibles|constructibles','constructible|constructible'))
fr('12_scan125:32',('noyaux','kernels'),('finie|fini','finite|finite'),('de la catégorie des','of the category of'))
fr('12_scan125:36',('spécial|spéciale','special|special'),('et si','and if'),('est ess. const','is essentially constant'))
fr('12_scan125:38',('ainsi que|ou','as well as|or'),(' est ',' is '),('spécial|spéciale','special|special'),(r'\unsure{car}',r'\unsure{for}'),(' de|',' of|'))
fr('12_scan125:39',('est ','is '),('st.bl|stable','stable|stable'),('par extensions','under extensions'))
fr('12_scan127:2-3',('Lemme','Lemma'))
e('12_scan127:7',('every}','every|every}'))
fr('12_scan127:17',('que ','that '),('ait une','have a'),('filtration|filtr.','filtration|filtration'))
fr('12_scan127:25',("est contenu par l'hyp. de réc",'is contained by the induction hypothesis'))
fr('12_scan127:26',('et ','and '),('celui','that one'),('pour le cas','for the case'),(r'\unsure{\deleted{de}|de}',r'\unsure{\deleted{of}|of}'),('où','where'),('est lisse','is smooth'))
save()
