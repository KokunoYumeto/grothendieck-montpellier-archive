from pathlib import Path
import csv
root=Path('/workspace/scratch/ee2aa507d31a')
flags=[
(4,r'SF&=', 'SF described as spatial local','spatial faithful','The diagram places SF at the intersection of S and F, while LS already denotes spatial-local.','possible'),
(6,r'operatorname{\deleted', 'English translates the operator or as now','retain or as the origin operator','The French mathematical operator is an abbreviation, not the conjunction or.','sure'),
(6,r'Le corollaire précédent', 'strict incidence iff elementary disjunction','strict incidence implies elementary disjunction','Distinct ordered point objects are disjoint but are not incident.','possible'),
(12,r'\uline{Lemme} $M$', 'it is necessary that all ordinary refinements be disjoint','necessary and sufficient','The paragraph proves the sufficiency needed for the support-lattice corollary; necessity is already heredity.','possible'),
(12,r'Prenons', 'Y<=a-prime<a-prime','Y<=a-prime<a','The chosen endpoint satisfies a-prime<a; the repeated symbol is impossible.','possible'),
(18,r'underbrace{\partial\Phi}', 'proper boundary vertices labelled Phi0 intersect delta Phi','Phi0 intersect partial Phi','The displayed intersection currently gives all retained vertices, not only boundary vertices.','possible'),
(19,r'les $2', 'second and third exchange; the third stays fixed','the fourth stays fixed','The preceding four-term decomposition fixes the nonextremal boundary, which is its fourth term.','possible'),
(21,r'\left\{\begin{aligned}', 'isolated points are zero-dimensional elements maximal for open refinement','use full refinement, or remove retained interval endpoints separately','For the closed single-interval prefigure both endpoint points are open-refinement-maximal but are not isolated.','possible'),
(22,r'\mathbb{S}_{\Phi}\subset', 'S_Phi=support(Phi)=support(open shadow of complement Phi)','remove the complement in the last expression','It would otherwise identify a support with its polar complement; English still has the mathematically consistent expression without the complement.','possible'),
(24,r'(partie de $M$', 'subset closed for omega_0','subset closed for open refinement','An endpoint symbol is not a relation under which a subset can be closed; the surrounding construction uses open-refinement closure.','possible'),
(25,r'magasin qui consiste', 'moquette','maquette','The example is a store with identity open refinement, the established maquette notion.','possible'),
(26,r'est indispensable', 'English Prop(J), with uncertain compose/compare','Drap(J), compose','Current French explicitly has the flag set Drap(J) and interval composition.','sure'),
(27,r'J=\Sigma_', 'English s vee delta Phi in Div I','{s} union delta Phi in Drap(I)','The current French imposes comparability with the whole endpoint flag, not a join or a divisibility condition.','sure'),
(28,r'Cas $M$', 'for (I,omega0) require predecessors; for (I,omega1) require successors','for retained least endpoint require successors; for retained greatest endpoint require predecessors','The missing upper side creates right rays, and the missing lower side creates left rays; nonempty residuals need the corresponding direction.','possible'),
(29,r'Si pour chaque', 'F_i belongs to P(M_i)','F_i is a subset of P(M_i)','An attached figure collection is a collection of subsets, not itself one figure.','possible'),
(29,r'\{A\in M', 'A in M; for every i in M_i','A subset M; for every i in I','The definition is of a family of subsets with a condition on each summand. English corrects only the first type error.','possible'),
(31,r'(\uline{NB} c', 'it is a figure if M-prime is incidence-lower','it is a substore if M-prime is incidence-lower','An arbitrary incidence-lower subset need not be pairwise compatible, so need not be a figure.','possible'),
(31,r'\margin{\uline{NB}', 'English margin replaces the last sentence with uncertain claims about embedding pairs','The examples below satisfy this stronger condition','Current French ends by referring to the subsequent examples, not to an additional assertion about embedding pairs.','sure'),
(33,r'alors $X,Y', 'X,Y,X-prime in M implies Y-prime in M','use M-prime in both places','The ambient inclusion is tautological; the required conclusion is closure of the proposed substore.','possible'),
(34,r'i.e. $\widetilde Y', 'has finite complement in tilde Y','has finite complement in tilde F','The displayed set ranges over strata of F; the next page states the finite set of exceptional strata precisely.','possible'),
(43,r'Elle n', 'English says verify this axiom again','strengthen this axiom further','French renforcer is a change of strength, not a repeated verification; open refinement is introduced as new structure.','sure'),
]
flags += [
(55,r'\Sigma&\longrightarrow\mathcal A', 'singleton section defined on all Sigma','define it on Sigma without zero','Spatial figures have nonzero labels, so the proposed image of zero is not an allowed figure;052 already supplies the nonzero representation.','possible'),
(61,r'\uline{Sorite}', 'English i.e. for the generalized relation','or more generally','The French explicitly broadens irreflexive relations to relations with a universal radical; the English makes them equivalent.','sure'),
(64,r'\operatorname{supp}^{\circ}_E(A)&=', 'source support equated directly with target support','apply alpha-star to the source support on the left','The two sides otherwise live in different support lattices, and the preceding derivation concerns alpha-star.','possible'),
(64,r'compatible avec $S$', 'compatible with S','compatible with C','The displayed boxed equation is commutation with orthocomplement C, not with a support element S.','possible'),
(66,r'Longleftrightarrow', 'biconditional under image containment','forward implication until singleton-support density is assumed','Containment in cl{x-prime} gives only one direction; the next page explicitly strengthens containment to equality after closure.','possible'),
(71,r'\uline{Sorite}', 'English Continuation or Nonsense','Sorites or a sequence of observations','The French heading describes an argument and does not call it nonsense.','sure'),
(72,r"alpha\in\beta", 'alpha belongs to beta(x-prime)','x belongs to beta(x-prime)','The transpose relation interchanges the two elements x and x-prime, not the relation alpha itself.','possible'),
(79,r"relation d'ordre \uline{canonique}", 'canonical order pulled back from support inclusion','canonical preorder','Distinct elements can have equal singleton support;084 later inserts preorder explicitly.','possible'),
(84,r'urjection', 'restriction to E-prime is a surjection or injection','injection','The argument087 uses injectivity to recover each support, while surjectivity to the whole power set is not the stated density criterion.','possible'),
(85,r"si $\forall x',y'$", 'quantify all lower x-prime and y-prime without specifying E-prime','restrict x-prime and y-prime to E-prime','Without this restriction one may choose the original x,y, making the density condition tautological; the proof uses the smaller dense subset.','possible'),
(87,r'Reste à voir que (iv)', 'remains to prove iv implies i','remains to prove ii implies i','The previous paragraph has already treated iv; the following injectivity argument concerns ii, as the English also records.','possible'),
(90,r"\mathscr{S}'\in\Sigma_E", 'target support S-prime belongs to Sigma_E','S-prime belongs to Sigma_E-prime','The target variable belongs to the target support lattice; English supplies that type.','possible'),
(90,r'\alpha_*(\deleted{A}\mathscr{S})', 'alpha-star uses closure_E on its target image','use closure_E-prime','The image of alpha is a subset of E-prime, so its closure is taken there; English supplies the corrected subscript.','possible'),
(90,r"\beta_*(\operatorname{supp}^{\circ}_E(A'))", 'beta-star(cl_E A-prime)=cl_E beta(B)','beta-star(cl_E-prime A-prime)=cl_E beta(A-prime)','The input is a target subset A-prime and B is undefined; the next two pages use the correctly typed identity.','possible'),
(101,r"(x,x')\mathrel", 'product disjunction x disjoint x-prime or y disjoint y-prime','x disjoint y or x-prime disjoint y-prime','The printed comparisons mix the two underlying sets; the intended product compares matching coordinates.','possible'),
(113,r'from=5-3', 'English first diagram sends c to C in its thick edge','current French sends c to A','The two editions differ on a lattice edge; the set model also requires c below A.','sure'),
(113,r'\mathfrak{P}|P}}^{3}', 'E belongs to P cubed of I','E belongs to P(I)','The displayed E is a subset of the four-point set I, not an iterated family of families.','possible'),
(113,r"i,i'\notin E", 'English j and i-prime both absent','i and i-prime both absent','The French pairs the two split points consistently; the English changes one of them to j.','sure'),
(115,r'un spatios', 'English qtopos or topos','spatios','The defined object is a complete ortholattice, and the French uses the established term spatios.','sure'),
(115,r'e_J=\operatorname{Sup}', 'e_J is the join of e_J indexed by i in J','join of e_i','The indexed family is e_i; the displayed version is circular.','possible'),
(116,r'is. à', 'Boolean algebra always isomorphic to P(I plus exterior index)','omit the exterior index if the exterior is zero','The preceding injectivity argument assumes nonzero generators; adjoining a zero exterior introduces duplicate subsets.','possible'),
(118,r'non nuls mutuellement disjoints', 'English finite mutually disjoint zero objects','arbitrary subset of nonzero mutually disjoint objects','The current French imposes nonzero labels and no finiteness restriction in this sentence.','sure'),
(118,r"a''=b\wedge", 'a-double-prime=b meet Cb-prime','a-double-prime=a meet Ca-prime','The display retains obsolete letters after the A/B swap; the next page uses a=a-prime join a-double-prime.','possible'),
(119,r'is. à', 'full generated Boolean algebra is P(B-hat)','include the nonzero exterior, or specify the relative algebra below join A','B-hat need not have join1, so a full subspatios includes an additional complementary atom.','possible'),
(121,r'\bigcup_{1\leq', 'flag commensurability uses union from1 through n','union from0 through n','The initial level A0 belongs to the flag, and122 uses the corrected range explicitly.','possible'),
(121,r"c_i''", 'test c_i-double-prime nonzero','test a_i-double-prime nonzero','The residual under definition is a_i-double-prime and no c_i is introduced.','possible'),
(124,r'spatialement disons', 'English spectrally','spatially','The French distinguishes spatial and combinatorial commensurability, with no spectral notion here.','sure'),
(125,r'Ou mon flair', 'English We shall throw or make','Or has my intuition','The sentence continues on126 as a question about the authors intuition being mistaken.','sure'),
(128,r'le Spatios', 'English the Definition','the spatios','The French criticizes the global support structure itself, not the act of definition.','sure'),
(131,r'a fortiori', 'English saturated under incidence','a fortiori closed under incidence','The source derives incidence closure from refinement closure and does not assert saturation.','sure'),
(132,r'S \wedge \complement T', 'English S intersect T','S meet complement T','The current French states preservation of relative difference, a stronger and distinct operation.','sure'),
(133,r'Le test si', 'English beta-star commutes with alpha-star','beta-star commutes with complement','The French margin uses transpose complement preservation as the functional test.','sure'),
(134,r'algébrique', 'English logical homomorphism','algebraic homomorphism','The current French explicitly says algebraic and postpones geometric interpretation.','sure'),
]
rows=[]
for n,needle,a,b,c,d in flags:
 p=root/f'source/his_french/156-9/156-9_scan{n:03}.tex';ls=p.read_text().splitlines();hits=[i+1 for i,l in enumerate(ls) if needle in l]
 if not hits:raise ValueError((n,needle))
 if d=='possible':c+=' Mathematical normalization only; check the scan to distinguish transcription error from authorial slip.'
 rows.append(['156-9',p.name,hits[0],a,b,c,d])
with (root/'deliverables/flags/156-9.tsv').open('w',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['cote','page_file','line','transcription','likely_reading','reason','confidence']);w.writerows(rows)
print(len(rows),'flags')
