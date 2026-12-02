from pathlib import Path
import csv
R=Path('/workspace/scratch/11746215f628');S=R/'archive_work/french/148';D=R/'final_work/reports'
p=D/'topology_SUSPECT_READINGS.tsv';head=['page','line','text as it stands','why it looks misread','most likely reading','misreading or slip','certainty'];rows=list(csv.DictReader(p.open(),delimiter='\t'))
data=[
(2,40,'mathematics: The displayed source SRT^!(alpha) introduces an undefined alpha where the preceding and following construction uses X. The target S_I prime also does not match the preceding label.','SRT^!(X), with target S_I','transcription misreading','medium'),
(3,15,'mathematics: The notation SUR(X) is isolated in the construction of the groupoid SRT(X), with the same surrounding construction.','SRT(X)','transcription misreading','high'),
(7,4,'mathematics: A group action on the 2-torsion always fixes its zero element. Uniqueness of the displayed distinguished fixed element requires the qualifier nonzero.','unique élément non nul','slip of the pen','medium'),
(9,162,'mathematics: The lattice is named V_S in its definition but is denoted Gamma_S in the immediately following quotient.','Gamma_S','transcription misreading','high'),
(11,9,'mathematics: exp(2 pi/6) is a positive real number, not the sixth root of unity required by the hexagonal structure.','exp(2 pi i/6)','transcription misreading','high'),
(18,144,'mathematics: Of the alternatives 4 and 9 in the exponent, only 4 gives 2^n-1=15.','4','transcription misreading','high'),
(18,162,'language: The marked alternatives quasi gois and quasi gss do not identify an intelligible geometric type in the surrounding pants and quarter-torus classification.','?','transcription misreading','medium'),
(18,226,'language: The marked phrase genre gois does not identify a recognizable geometric type in this classification.','?','transcription misreading','medium'),
(24,466,'mathematics: The list that follows appears to contain 2+3+6+6=17 types, whereas the first total reading and the following displayed decomposition give 14. The possible overlap of the listed groups requires a scan check.','17, or a revision to the listed groups','transcription misreading','medium'),
(27,215,'mathematics: The doubled map has twice the 16 edges recorded for the base map; 82 is inconsistent with that count.','32 arêtes','transcription misreading','high'),
(31,293,'mathematics: The table labels the corresponding 120-element type III_1; III_4 is not among the nine types listed.','III_1','transcription misreading','high'),
(33,13,'mathematics: 60=1 times 60=4 times 60 is arithmetically inconsistent.','60=1 times 60=1 times 60','transcription misreading','high'),
(33,37,'mathematics: After the insertions, the displayed row reads 3 times 120=3 times 40=3 times 40. Its first member is 360 and each later member is 120; the neighboring block total 1020 uses a contribution of 360.','? (a factor 3 is missing in the latter members, or the row needs regrouping)','transcription misreading','high'),
(37,26,'mathematics: mu^2-4!=0 is equivalent to mu!=plus-or-minus 2. The first marked reading mu^2!=plus-or-minus 2 is a different condition.','mu','transcription misreading','high'),
(37,41,'mathematics: The first square-root expression lacks the closing parenthesis after the inner square root. The following equivalent expression confirms the intended quadratic formula.','close the parenthesis after sqrt(mu^2-4)','transcription omission','high'),
(38,34,'mathematics: xi+eta may be zero, for example when eta=-xi; it belongs to L_2, not necessarily its punctured torsor T_2.','L_2','transcription misreading','medium'),
(39,5,'mathematics: Changing the basis changes the scalar coordinates xi_0, eta_0 of scan037:18, rather than the intrinsic elements xi, eta. The subscripts may have been lost.','{xi_0,eta_0} to {zeta^2 xi_0,zeta^2 eta_0}','transcription misreading','medium'),
(44,39,'language: Canulé is not meaningful as the heading of this caveat about disconnected surfaces; the alternative Cautèle fits it.','Cautèle','transcription misreading','high'),
(46,19,'mathematics: R is allowed to mark the boundary in the subsequent special groupoids (Sigma empty, R arbitrary), which requires R subset tilde(Sigma), not only the interior circles Sigma. The crossed-out tilde(Sigma) makes this conflict explicit.','R subset tilde(Sigma)','slip of the pen','high'),
(46,58,'mathematics: Sigma denotes the interior cutting circles, disjoint from the boundary. The special subgroupoid with no such circles requires Sigma empty, not Sigma=boundary X.','Sigma=empty','transcription misreading','high'),
(48,32,'mathematics: The preceding decomposition at scan047:113 calls the set of all edges tilde(A), with A only the ordinary edges. pi_0(tilde(Sigma)) includes the free boundary edges too.','tilde(A)=pi_0(tilde(Sigma))','slip of the pen','medium'),
(48,37,'language: une surjectif is not a French noun phrase and the next line concerns surjectivity on pi_1.','une surjection','transcription misreading','high'),
(49,45,'mathematics: In this case all edges are free, as lines31-35 state; the notation A_0 elsewhere denotes ordinary edges.','A=A_l','transcription misreading','medium'),
(50,42,'mathematics: r(a) is allowed to be zero. Then R_a is empty, while Z/0Z is infinite and an empty set is not a torsor under it. A nonzero-weight qualification is missing from this description.','for r(a)>0','slip of the pen','high'),
(50,56,'mathematics: The weight r has domain A and was written r(a). The variable omega is an orientation, not an edge.','r(a)=1 or r(a)=2','slip of the pen','high'),
(54,11,'mathematics: The erased union Sigma prime corresponds to a subset of the components of all interior cutting circles. It cannot in general be a subset A_0 prime of pi_0(Sigma prime)=A_0, since A_0 was the full set of ordinary edges.','components of Sigma minus boundary X; pi_0(Sigma minus boundary X)=A_0','slip of the pen','high'),
(55,6,'mathematics: The chosen boundary circles form a closed one-dimensional manifold and have empty boundary. Capping requires cones on those circles themselves, not on their boundary.','les composantes connexes du bord Sigma_l prime (without the extra de)','transcription misreading','medium'),
(56,20,'language: The sentence defining overmarking has no verb describing the addition of the new vertices: operation qui sur chaque arete ... nouveaux sommets.','ajoute r prime(b) nouveaux sommets','transcription omission','medium'),
(58,9,'language: The marked en pres does not complete the qualification concerning an ambiguity in a finite set.','?','transcription misreading','medium'),
(60,6,'mathematics: The pairing involution on free edges is sigma prime from scan059:10. The original sigma fixes each free edge and cannot pair two distinct boundary circles.','a prime=sigma prime(a)','slip of the pen','high'),
(64,3,'mathematics: The recap on scan061 numbers erasure of cutting circles 4 and filling boundary holes 5; this sentence labels erasure of cutting circles 5.','4 degrees','slip of the pen','high'),
(67,6,'mathematics: The weight opposite the pair j,k should be indexed by their complementary label i, consistently with the later equations alpha prime=beta+gamma.','pi(i)','slip of the pen','high'),
(67,175,'mathematics: The faint candidate alpha prime=(alpha prime+beta prime+gamma prime)/2 does not follow from the three equations at lines181-183; the half-sum equals alpha+beta+gamma.','?','transcription misreading','medium'),
(67,177,'mathematics: The first candidate right-hand side simplifies to alpha+2 gamma; the second does not give the inversion formula later written clearly at line184.','alpha=(beta prime+gamma prime-alpha prime)/2','transcription misreading','medium'),
(67,298,'mathematics: Evenness of the sum alone does not ensure nonnegative edge weights. For (alpha prime,beta prime,gamma prime)=(6,1,1), the sum is even but alpha=-2. Triangle inequalities are also needed.','even sum and triangle inequalities','slip of the pen','high'),
(67,349,'mathematics: (alpha-1)+(beta-1)+(gamma-1)=alpha+beta+gamma-3, not minus 2. Adding the two triangle faces then gives the total minus 1 recorded at line352.','alpha+beta+gamma-3','transcription misreading','high'),
(71,104,'mathematics: The notation for the decomposed groupoid was explicitly changed from TS to TD at line88, but this variant reverts to TS.','T D with superscript plus-or-minus','slip of the pen','high'),
]
rows=[r for r in rows if not r['page'].startswith('148_')]
for n,l,why,reading,kind,certainty in data:
 page=f'148_scan{n:03}';line=(S/(page+'.tex')).read_text().splitlines()[l-1]
 rows.append(dict(zip(head,[page,str(l),line,why,reading,kind,certainty])))
with p.open('w') as f:w=csv.DictWriter(f,fieldnames=head,delimiter='\t');w.writeheader();w.writerows(rows)
print('148 suspect places',len(data),'total',len(rows))
