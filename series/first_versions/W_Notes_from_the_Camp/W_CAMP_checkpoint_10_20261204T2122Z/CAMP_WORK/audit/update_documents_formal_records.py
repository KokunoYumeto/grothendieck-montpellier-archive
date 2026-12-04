"""Manually authored formal-group checks and readings; append once."""
import csv
from pathlib import Path
R=Path(__file__).resolve().parents[1]
def ap(n,rs):
 with (R/'records'/n).open('a') as f:csv.writer(f,delimiter='\t',lineterminator='\n').writerows(rs)
ap('SOURCES_READ_DOCUMENTS.tsv',[[
 'sec:formal-groups','Cote33 scan009 and cote91 scans141,143,139: all4 complete raw leaves reread French beside English immediately before writing. Missing exercise24 opening and orthogonal continuation131 are not represented as read supplied pages. Finite smooth formal coordinates and explicit completeness hypotheses delimit the topological statements.',
 'Etingof2024Lie printed265–270 all text read, used full49.2 pp266–270 definitions, bracket and examples; Theorem49.11 converse proof is left as an exercise by the source, so no complete proof reading is asserted. Milne2013LAG fullProposition3.13 pp124–125 and immediately preceding derivation definitions read; source is characteristic-zero but the displayed Hopf computation works in all fields. Cartier1962 original printed100–105 all text visually read from3two-page images; section10 distributions and Theorem3(a) pp104–105 used, with its smoothfinite special case explained by independent PBW/graded argument. General formal classification, Dieudonne theory and the unread full proof dependencies are not used.'
]])
ap('LITERATURE_READ_DOCUMENTS.tsv',[
 ['Etingof, P. (2024). Lie groups and Lie algebras I and II. MIT18.755.','Section49.2 printed266–270, Definitions49.7,Examples49.8 and49.10, quadratic Lie bracket and additive/multiplicative comparison.','sec:formal-groups','https://ocw.mit.edu/courses/18-755-lie-groups-and-lie-algebras-ii-spring-2024/mit18_755_s24_lec_full.pdf; printed265–270 read; full49.11 equivalence proof left as exercise in source and not imported as a completely audited proof.'],
 ['Milne, J. S. (2013). Lie algebras, algebraic groups, and Lie groups.','Proposition3.13 pp124–125: invariant derivation and tangent vector inverse constructions via coproduct and counit.','sec:formal-groups','Official LAG.pdf cached in WEB_SOURCES_DOCUMENTS; full displayed proof pp124–125 read and adapted continuously to formal coordinates.'],
 ['Cartier, P. (1962). Groupes algebriques et groupes formels. Colloque Bruxelles,87–111.','Section10 pp100–102 continuous functions/distributions and convolution; Theorem3(a) pp104–105 enveloping-algebra comparison in characteristic zero.','sec:formal-groups','Original French scan https://www.famaf.unc.edu.ar/~andrus/papers/cartier1.pdf; all printed100–105 visually read. Full general classification proof is not present there; book supplies filtered PBW argument only for its finite smooth setting.']
])
ap('FIELD_READ_DOCUMENTS.tsv',[
 ['Etingof2024Lie formal-group chapter','2024','Authored primary lecture notes; stated portions read','Included','sec:formal-groups','Definitions and concrete examples checked, full equivalence left as exercise in source and not relied on without proof. Shared bibliography key Etingof2024Lie reused from root.'],
 ['Cartier1962 algebraic and formal groups','1962','Published primary conference exposition; exact relevant pages read','Included','sec:formal-groups','Original French100–105 visually checked, not translation alone. Definition/convolution and enveloping result used with an independently supplied smoothfinite graded proof. No Dieudonne classification claim imported.'],
 ['Milne2013 invariant derivations','2013-05-05','Authored primary notes; proof read','Included','sec:formal-groups','Proposition3.13 full proof124–125; algebraic coproduct identity independently checked in completed coordinates and every characteristic.']
])
who='GPT-6 Astra Pro; /root/read_documents; inherited reasoning setting'
cs=[
 ('W:FORMAL:points','raw reading and independent coordinate proof','Finite smoothformal lawgivesG(I)=I^dfornilpotentnonunitalI; inversebydegree, completedcaseinverse limitunderexplicitcompleteness. SquarezeroG(I)=T tensorI. Quotientsliftcoordinates; sourceinfinitefamilies onlyfinite-dimensionaloropenJsurjectivityretained.'),
 ('W:FORMAL:invariant-fields','primary proof reading and exact typing repair','D_v=(id tensorv)Delta andepsilonD=v; coassociativitygivesinvariance andconverse. dPhi(v)=epsilonD(Phi*b), theninvariantextension; literalD(Phi*b)valuesinsourcealgebra. Chainidentitygivesbracketandp-operationcompatibility.'),
 ('W:FORMAL:quadratic-bracket','independent expansion','F=X+Y+B+degree>=3; bracketB(v,w)−B(w,v). Remainderdegreeexplicitratherthanambiguoussourcecutoff. Jacobicomesfromcommutatorofderivations.'),
 ('W:FORMAL:GL','raw and exact differential computation','GLlawU+V+UV; Xij=sumk(delta_ki+Uki)partialUkj, bracketmatrixcommutator. Eulerdiagonalpthpoweritself; offdiagonalcoefficientinvariantandpartialpthzero.'),
 ('W:FORMAL:distributions','primary definition read and independent filtration argument','Dist unionfinitejetduals; convolutiondualgroupcoproduct,coalgebradualmultiplication. grGamma via linearX+Yterm; multi-binomialconstants. Additiveline delta1^p0deltapnonzero. Char0PBWgradedfactorials giveUisomorphismforfinite smoothformalgroup.'),
 ('W:FORMAL:one-dimensional','exact formal calculation','log(1+x)convertsmultiplicationtoadditionchar0; incharp additive[p]0 versusmultiplicative[p]x^p forbidsformalcoordinateisomorphism.'),
 ('W:FORMAL:Cayley','raw and independent matrix identities','X^tR+RX0 implies Cayleyorthogonal via(I±X)^tR(I±X); inverse(U−I)(U+I)^−1requires2invertible. n2matrixexplicitlaw(s+t)/(1−st), derivativefactor2retained.'),
 ('W:FORMAL:symplectic','independent block chart calculation','Lower symmetricS,diagA,A^-t,upper symmetricT chartallchars. LieblocksP,Q,R,−P^t withQ,Rsymmetric givesn(2n+1); n1matrixdet1showsSp2=SL2dimension3.'),
 ('W:FORMAL:higher-commutator','raw and independent exact computation','Semidirect(a,b)(c,d)=(ac,b+a^p d): invariantfields(1+x)partialx,(1+x^p)partialy commuteandhavep-powersfirstitselfsecondzero. Same restrictedLieasGm timesGa; commutator(1,x^py)nonzerok[x,y]/(x^(p+1),y²). FirstFrobeniuskernelsagreebecausex^p=y^p0.'),
 ('W:FORMAL:higher-distribution','exact coefficient computation','Delta y=y tensor1+1 tensory+x^p tensory. Coefficientdistributionsu=[x^p],v=[y] give(u*v)(y)1,(v*u)(y)0. Thisdetectsnoncommutativityinvisibletoquadraticbracket.')
]
ap('CHECK_EVENTS_READ_DOCUMENTS.tsv',[[i,'2026-12-04',who,t,o]for i,t,o in cs])
ap('SEARCH_DOCUMENTS.tsv',[[
 '2026-12-04','RD41;RD42;RD43','classical primary follow-up; newest searches already recorded','Cartier Groupes algebriques et groupes formels1962; formal distributions associated graded divided powers; Milne invariant derivations','OriginalCartier1962French scan andEtingof2024formal-groupchapter,Milne3.13locatedandread.','Includedprecisedefinitionsandproofportions; noextra2026representation-extensionclaimused.'
]])
for cote,txt in [('33','Formal-group writing reread009 completely. Coordinate/Hopf/functor descriptions, squarezero points, distributions and divided-power associated graded now explained with explicit finite smooth and completeness conditions; general incomplete topological antecedents are not supplied from conjecture.'),('91','All141/143/139 reread for formal-group section. Correctly typed differential, invariant GLfields andpoperation, Cayleyorthogonalchart andfactor2, all-characteristic symplectic blockchart/dimension, and the Frobenius semidirect counterexample including higherdistributiondetection are fully computed.')]:
 with (R/'READING'/f'{cote}.md').open('a') as f:f.write('\n\n### Writing-stage verification: formal groups\n\n'+txt+'\n')
