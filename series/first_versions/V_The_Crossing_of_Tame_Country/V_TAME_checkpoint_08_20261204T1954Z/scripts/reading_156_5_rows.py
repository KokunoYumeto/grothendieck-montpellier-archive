import csv
from pathlib import Path
rows=[
(2,'Introduces residual pieces and three proposed descriptions of a family carrying least supports.','For x in S=union(Phi), a least A(x) in Phi_x is equivalent to intersection decomposition plus existence of minimal supports, and to residual partition with saturation and A^o subset B implies A subset B.','sec:figures'),
(3,'Proves the equivalence by turning a minimal member through intersection decomposition into a least one.','If x lies in A^o and in B, write A cap B as a union of family members; the member containing x must equal A, hence A subset B.','sec:figures'),
(4,'Separates existence of minimal elements from intersection closure and retracts a finite attempted counterexample.','Descending-chain termination supplies minimal supports; a descending chain with nonempty intersection can satisfy intersection decomposition without least supports. The canceled finite example does not prove independence of saturation closure.','sec:figures'),
(5,'Identifies admissible families with a surjection to an ordered indexing set and its induced topology.','An admissible family is recovered from a surjection p:S->I by A_i=p^{-1}(I_{<=i}); its residuals are p^{-1}(i), and arbitrary unions of principal lower ideals are closed.','sec:figures'),
(6,'Computes open, locally closed and Boolean constructible subsets through the indexing poset.','Upper subsets yield open unions of residuals; order-convex subsets yield locally closed unions; for finite I the generated Boolean algebra is {p^{-1}(J):J subset I}.','sec:figures'),
(7,'Defines admissible subfamilies as lower subsets and characterizes them through residual partitions.','For a lower subfamily Psi of Phi, partial_Psi(A)=partial_Phi(A); conversely a saturated support with the induced residual partition forces Psi to be lower.','sec:figures'),
(8,'Begins the criterion for gluing two admissible families without changing either boundary order.','Phi and Psi embed as lower subfamilies of Phi union Psi iff their common family is lower in both and |Phi| cap |Psi|=|Phi cap Psi|; an equivalent criterion compares all pieces on the common support.','sec:figures'),
(9,'Proves agreement of least supports on an overlap and reduces admissibility of the union to lower-closedness.','If overlap T is closed for both families and both induce the same members inside T, then their least supports A(x),B(x) satisfy A(x) subset B(x) subset A(x).','sec:figures'),
(10,'Names compatibility and shows that the residual equivalence relation alone does not determine it.','Compatible families satisfy |Phi| subset |Psi| iff Phi is an admissible subfamily of Psi; Phi and its residual partition are compatible only when Phi already consists of disjoint pieces.','sec:figures'),
(11,'Orders all set-theoretic figures by admissible inclusion and constructs bounded suprema.','If every F_i is a lower subfamily of G, then sup_i F_i=union_i F_i is again a lower admissible subfamily of G.','sec:figures'),
(12,'Decomposes figures into principal multistrata and tests compatibility on those generators.','Every figure F is the join of F_A={B in F:B subset A}; F,G are compatible iff every pair F_A,G_B is compatible, equivalently their induced families agree on each closed intersection.','sec:figures'),
(13,'Attempts to connect multistrata through singleton families and a union construction.','The proposed common upper multistratum with top A union {x} and proper pieces A,{x} has empty top residual; the displayed construction therefore does not prove connectedness.','sec:figures'),
(14,'Concludes finite connectedness from the preceding attempted joins, including the empty and singleton ambient sets.','The page claims all finite multistrata are connected; under the stated admissible-subfamily order {L} is isolated for nonempty L, so the claim needs correction for |L|>=2.','sec:figures'),
(15,'Extends the connectedness argument using an external-union operation on disjoint supports.','The claimed operation F box G and formulas (A union B)^o=A^o union B^o conflict with its boundary formula: for singleton families, adjoining A,B and A union B makes the top residual empty.','sec:figures'),
(16,'Relates disjointness, support and cosupport to complements in the ambient set.','The page asserts figures disjoint from all G_i are exactly those with support in L minus union_i |G_i|, thereby identifying support/cosupport pairs with complementary subsets of L.','sec:figures'),
(17,'Passes from Boolean support data to Stone spaces and regular-open support pairs.','The power-set Boolean algebra recovers its Stone space with original points as isolated ultrafilters; for clopen figures in a Stone space, infinite orthogonality leads to pairs U=ext(V), V=ext(U), hence regular open sets.','sec:figures'),
(18,'Introduces geometric restrictions on individual strata, their boundaries and principal multistrata.','Conditions on each A or F_A, such as compactness, connectivity, spherical boundary or A=closure(A^o), define subcollections stable under admissible subfigures and compatible joins.','sec:figures'),
(19,'Distinguishes local finiteness, finite cardinality and finite generation, then realizes ordered data topologically.','Locally finite figures are stable under finite compatible joins; finite type means a finite union of principal lower subfigures; a poset realization sends a lower subset A to union_{a in A} X_a.','sec:figures'),
(20,'Transfers figures on a poset to cellwise closed subsets of a realization and begins a refinement relation.','For figures F,G, the first refinement condition assigns each A in F a least containing member phi(A) in G, giving a monotone map F->G and |F| subset |G|.','sec:figures'),
]
p=Path('deliverables/reading_rows/156-5.tsv')
with p.open('w',newline='') as h:
 w=csv.writer(h,delimiter='\t');w.writerow(['cote','page_file','what_the_page_does','main_statement','section_or_why'])
 for n,a,b,c in rows:w.writerow(['156-5',f'156-5_scan{n:03}.tex',a,b,c])
flags=[
(2,14,'B subset A in the union defining partial A','B strictly contained in A','Including A makes every residual empty; later scan009 explicitly uses subsetneq.','sure'),
(2,20,'For every x in L','For every x in |Phi|','Only the support is covered; the proof on scan003 quantifies over |Phi|.','likely'),
(2,32,'forall x in Phi','forall x in |Phi|','Phi indexes subsets, while x is a point in the union.','sure'),
(3,17,"A^o cap B subsetA\u0027 cap B",'A^o cap B subset A cap B','A-prime has not been introduced; the proof uses the member A.','likely'),
(6,23,'constructible subsets of Phi','constructible subsets of S=|Phi|','The preceding formula defines subsets of the support, not subsets of the indexing family.','likely'),
(8,5,'B^o nonempty (Psi admissible)','B^o nonempty (Phi admissible)','Here B is initially a member of Phi, not yet of Psi.','sure'),
(9,4,'Phi cap Psi is Psi-closed, hence A in Psi','Phi cap Psi is Phi-closed, hence A in Phi cap Psi','The preceding argument has A subset B in the ambient family Phi; lower-closedness must be applied in Phi.','likely'),
(12,9,'F_X for Y in Phi','F_X for X in Phi','The free index in the family must match the subscript.','sure'),
(13,17,'{{A},{{x}},A union {{x}}}','{A,{x},A union {x}}','Nested braces mix subsets of L and families; even corrected, the top residual is empty and the mathematical argument fails.','likely'),
(17,19,'overline U = int(overline U) among uncertain alternatives','U=int(overline U)','The support-cosupport equations characterize regular open sets.','likely'),
]
p=Path('deliverables/flags/156-5.tsv')
with p.open('w',newline='') as h:
 w=csv.writer(h,delimiter='\t');w.writerow(['cote','page_file','line','transcription','likely_reading','reason','confidence'])
 for n,l,a,b,c,d in flags:w.writerow(['156-5',f'156-5_scan{n:03}.tex',l,a,b,c,d])
print('Wrote',len(rows),'authored page readings and',len(flags),'flags.')
