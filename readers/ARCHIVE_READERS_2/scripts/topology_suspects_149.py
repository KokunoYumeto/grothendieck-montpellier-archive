from pathlib import Path
import csv
R=Path('/workspace/scratch/11746215f628');S=R/'archive_work/french/149';D=R/'final_work/reports'
p=D/'topology_SUSPECT_READINGS.tsv';head=['page','line','text as it stands','why it looks misread','most likely reading','misreading or slip','certainty'];rows=list(csv.DictReader(p.open(),delimiter='\t'))
data=[
(23,13,'The K′-model V_j is defined here using A_j, whereas the K′-algebras in this construction are A′_j.','V_j=Spec(A′_j)','transcription misreading','medium'),
(24,6,'A translation of the ambient algebraic group is specified by a∈Y; the argument only supplies an element of the ambient group G.','a∈G','slip of the pen','medium'),
(26,4,'The displayed composite g∘i has incompatible source and target in the stated situation; i is the embedding of the common target into G.','i∘g','transcription misreading','high'),
(27,3,'The equality compares π₁(f′) with π₁(g), although f′ is the map on a different base change; the premise concerns f and g.','π₁(f)=π₁(g)','transcription misreading','medium'),
(29,5,'The inequality between π₁ of the two barred maps contradicts the equality hypothesis used immediately in this argument.','π₁( f̄ )=π₁( ḡ )','transcription misreading','high'),
(30,4,'The type declaration f,g:X=Y uses an equality where two maps from X to Y are being specified.','f,g:X→Y','transcription misreading','high'),
(31,3,'The homology map is written from H₁(X̄) to H¹(Ȳ), changing from homology to cohomology only in its target.','H₁(Ȳ)','transcription misreading','high'),
(32,11,'The abelianized extension of E_{X/K} has kernel H₁(X̄); the displayed target instead names H₁(Y), with Y absent from the statement.','H₁(X̄)','slip of the pen','high'),
(34,4,'The claim that G(K) is finitely generated for an extension of an abelian variety by a torus fails already for G=G_m, K=Q: Q* has independent prime generators. The required absence of infinitely divisible elements is weaker.','? (the finite-generation claim needs qualification)','slip of the pen','high'),
(36,4,'The lifted P′,Q′ lie over points of Y, but their covering Y′ is called a covering of X.','Y′ de Y','slip of the pen','high'),
(39,11,'The preceding line gives J⊃f⁻¹(I); the kernel for the map induced by j consequently uses J\\f⁻¹(I), not J\\f(I).','J\\f⁻¹(I)','slip of the pen','high'),
(41,5,'The chosen embeddings of number fields k,k′ should land in the fixed algebraic closure Q̄, not Q itself.','k,k′→Q̄','transcription misreading','high'),
(44,11,'The equivalent openness condition reverses π_K and π_{K′} relative to the map E_{K′}→E_K in condition b).','π_{K′}→π_K','slip of the pen','high'),
(52,6,'The target 2-category must be over S_et for schemes over S; the text instead has X_et. The map declaration f,g:X=Y on the same line also has an equality where an arrow is expected.','S_et; f,g:X→Y','transcription misreading','high'),
(53,5,'A finite extension of K corresponds to an open subgroup E′_K of E_K, whereas this line says E_U.','E′_K sous-groupe ouvert de E_K','slip of the pen','high'),
(54,2,'The group above Γ normalizing a loop subgroup is its normalizer. Its centralizer cannot surject onto Γ when the cyclotomic action on the loop is nontrivial; scan080:2 later uses normalisateur.','normalisateur N(L_i)','slip of the pen','high'),
(59,3,'Compatibility of the E_K-action on Ũ should refer to its given action on K̄; the sentence repeats Ũ for both actions.','compatible avec son action sur K̄','slip of the pen','high'),
(61,7,'The preceding line and the entire conjecture use Γ°; this line abruptly changes the superscript to Γ_0.','π^{Γ°}=L_i','transcription misreading','medium'),
(65,3,'The previous page discusses sections of E_{U_S}→E_S, whereas the continuation says sections over the scheme U_S.','de E_{U_S} sur E_S','slip of the pen','high'),
(72,20,'A divisor supported in Z vanishes when codim(Z,S)≥2, the hypothesis at scan071:5. The displayed ≥1 does not imply this.','codim(Z,S)≥2','transcription misreading','high'),
(73,11,'The homomorphism being factored is from E_K to E_{U_S}, but its arrow here points from E_{U_S} to E_K.','E_K→E_{U_S}','transcription misreading','high'),
(74,8,'The displayed extension is attached to U over the trait, so its quotient is E_S; E_K is instead the quotient for U_η as shown in the following cartesian square.','E_U extension de E_S (or E_{U_η} extension de E_K)','slip of the pen','high'),
(75,3,'A K-rational point gives a section of E_{U_K} over E_K; the line interchanges the two groups.','section de E_{U_K} sur E_K','slip of the pen','high'),
(78,6,'The length/intersection multiplicity was denoted μ on scan077:21 and remains μ on this page:10; ν already denotes the number of punctures.','μ est la longueur','transcription misreading','high'),
(79,35,'The obstruction to injectivity of the fiber fundamental group comes from π₂(S), as stated at lines31–32; this margin switches it to π₁(S).','π₂(S)→π','transcription misreading','high'),
(83,5,'Codimension-one points corresponding to divisors of S should belong to S, whereas the text says X.','points x_i de S','slip of the pen','high'),
(86,2,'The finite étale subscheme T is over S throughout the setup; its section is said here to be over the index set I.','section de T sur S','transcription misreading','high'),
(90,15,'A section into the proper completed curve extends over the trait; failure of regularity is the failure to land in U. The asserted equivalent condition names Û instead of U.','section rationnelle de U sur S̃','slip of the pen','high'),
(93,3,'The group of inertia should use the fraction field of the strict henselization, denoted K with two tildes on this line; the group superscript/subscript shows only one tilde.','I_{s′}≃E_{K̃̃}','transcription misreading','high'),
(105,9,'The universal covering X̃ covers the scheme X, not its profinite group E_X. The displayed definition immediately below confirms this.','revêtement universel profini de X','slip of the pen','high'),
(106,4,'The canonical change of geometric point on X keeps the subscript X; the left side instead has lowercase x.','E_X^Ω','transcription misreading','high'),
(107,8,'The topos of étale coverings of Y is B_{π(Y)}; the formula names π(X).','B_{π(Y)}','slip of the pen','high'),
(109,12,'The data being fixed is the map X→Y, not an equality X=Y; all surrounding notation treats the relative situation.','pour X→Y donné','transcription misreading','high'),
(111,10,'The factorization changes the target to Y′ but not the source X; the displayed E′_X has an unexplained prime.','E_X→E_{Y′}','transcription misreading','medium'),
(111,18,'The contrast repeats exactly X×_Y T twice; formula(16) and the explanation require the second fiber product to be over Y′.','mais X×_{Y′}T','slip of the pen','high'),
(113,11,'The geometric base points vary in T, not in the profinite group E_{X/Y}^T; the latter is the group identified by these choices.','divers points géométriques de T','slip of the pen','high'),
(118,2,'The inertia group is named L_{x′} but is named I_{x′} in the immediately following formulas and prior definitions.','I_{x′}','transcription misreading','medium'),
(118,4,'A quotient of decomposition by inertia is a Galois group, whereas the right side is a residue field.','Gal(k(x′)/k(x))','transcription omission','high'),
(118,23,'The phrase du seul habituel does not express a coherent description of the positive-characteristic quotient in this context.','?','transcription misreading','medium'),
(119,8,'The target group is indexed by the algebraically closed residue field, hence would be trivial. The inertia quotient instead maps onto the Galois group of k(x) with closure k(x) barred.','E_{k(x)}^{overline{k(x)}}','transcription misreading','high'),
(122,10,'After f=g/h and the explicit inserted pair g,h, the parameters-to-monomials argument switches the numerator/denominator pair to f,g; the next page repeats this mismatch.','g,h des monômes (and g,h on scan123:4)','slip of the pen','high'),
(124,2,'Normalization in L̄ is immediately restated as normalization in L; the latter would be unchanged for normal O.','S′ de S dans L̄','transcription misreading','high'),
(125,4,'A subextension L₁ of transcendence degree one over K is inside L, not a subextension of K itself.','sous-extension L₁ de L/K','slip of the pen','high'),
(127,14,'The paragraph concerns the rational-point section of E_U; retaining E_L makes this trivial-fixed-group claim contradict the preceding inertia-group claim for the lifted birational section.','(E_U^{L̄})^{Γ°}=(1), with π_{U/K} in (33)','slip of the pen','medium'),
(131,5,'The images of the inertia groups under E_L→E_U lie in π_{U/K}; the paragraph instead calls them subgroups of π_{L/K}, before repeating this at scan132:3.','π_{U/K}^{L̄}','slip of the pen','high'),
]
for n,l,why,reading,kind,cert in data:
 page=f'149_scan{n:03}';txt=(S/f'{page}.tex').read_text().splitlines()[l-1];rows.append(dict(zip(head,[page,str(l),txt,'mathematics: '+why if n!=118 or l!=23 else 'language: '+why,reading,'likely '+kind,cert])))
by={(r['page'],str(r['line'])):r for r in rows}
with p.open('w') as f:w=csv.DictWriter(f,fieldnames=head,delimiter='\t');w.writeheader();w.writerows(by.values())
print('149 suspects',len(data))
