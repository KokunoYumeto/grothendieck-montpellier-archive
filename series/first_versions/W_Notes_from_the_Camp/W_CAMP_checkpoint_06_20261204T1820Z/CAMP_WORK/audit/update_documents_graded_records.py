from pathlib import Path
import csv
r=Path('CAMP_WORK/records')
def add(name,rows):
 with (r/name).open('a',newline='') as f:csv.writer(f,delimiter='\t',lineterminator='\n').writerows(rows)
add('SOURCES_READ_DOCUMENTS.tsv',[
 ['sec:graded-algebra','Cote58 scans016,014,012,010,008,006,004 in internal order; cote33 scan011. Every supplied line reread French beside English before writing; scans014,012,010 reread in a smaller batch after initial output truncation.','StacksGraded00JL definitions and Lemma10.56.1; StacksGradedProjectives0FQA complete proof; StacksRegularCriterion00OC complete proof with00OA,00OB,00N1 and00O7.']])
add('LITERATURE_READ_DOCUMENTS.tsv',[
 ['The Stacks Project Authors. (2026). Graded rings. Section10.56,Tag00JL.','Definitions of nonnegative graded rings with Z-graded modules, shifts and degree-zero maps; Lemma10.56.1 graded Nakayama and its proof.','sec:graded-algebra','https://stacks.math.columbia.edu/tag/00JL; entire section read, only stated locators relied on.'],
 ['The Stacks Project Authors. (2026). Projective modules over graded algebras. Section22.15,Tag0FQA.','Evaluation on1 identifies graded Hom from shifts with components; exactness gives projective shifts; homogeneous generators give enough projectives and the direct-summand characterization.','sec:graded-algebra','https://stacks.math.columbia.edu/tag/0FQA; entire short argument read.'],
 ['The Stacks Project Authors. (2026). Regular rings and global dimension. Proposition10.110.5,Tag00OC.','Regular local iff finite projective dimension of residue field iff finite global dimension. Proof uses comparison with Koszul in00OA, finite-resolution dimension bound00OB, exactness/depth criterion00N1 and regular syzygies00O7.','sec:graded-algebra','https://stacks.math.columbia.edu/tag/00OC;00OA,00OB,00N1,00O7 full displayed proofs also read. Standard subordinate commutative-algebra lemmas remain background, not a new independent certification of the entire dependency closure.']])
add('FIELD_READ_DOCUMENTS.tsv',[
 ['StacksProject00JL;0FQA;00OC;00OA;00OB;00N1;00O7','2026-12-04','maintained reference; relied primary statements and proofs read','in book','sec:graded-algebra','Read exact proof locators. Grade-monad, shift, incompatible-bigrading, ideal-quotient and Tor examples independently calculated; no formalization claim.']])
who='GPT-6 Astra Pro; /root/read_documents; inherited reasoning setting'
rows=[
 ('W:GRADED:unit','used and rechecked in this run','Cancellativity forces the degree-zero part of1 to act as identity on every homogeneous element. Monoid{0,e},e+e=e and A_e=k,A0=0 verifies failure without cancellativity or a separate unital axiom.'),
 ('W:GRADED:coarsening','used and rechecked in this run','Monoid homomorphisms coarsen by direct sums over fibers, preserving finite support and products. Weighted and partial gradings ofk[x,y] computed.'),
 ('W:GRADED:bigrading','independent example and criterion check','Simultaneous decomposition equivalent to commuting component projections. Coordinate lines versus diagonals inQ² have all pairwise intersections0, so no common bigrading.'),
 ('W:GRADED:shift','refined statement with exact counterexample','Shift M(delta)_lambda=M_{lambda+delta} reindexes the same module for group degrees; forN, M0=k gives M(1)=0. Standard repair usesZ-graded modules overN-graded rings.'),
 ('W:GRADED:maps','used and rechecked in this run','Degrees add, inverse degree requires an inverse in the monoid, unique nonzero-map degree requires cancellation. Identity onM_e has degrees0ande in the idempotent monoid. Centrality needed for multiplication to be left-A-linear.'),
 ('W:GRADED:projectives','primary proof reading','Stacks0FQA identifies degree-zero Hom(A(-d),M)=M_d, hence projective shifts and split-free characterization. Shift sign checked against image of1.'),
 ('W:GRADED:quotients','used and rechecked in this run','Raw homogeneous-generator/component characterization and quotient directness followed. I=(x²,xy) resolution shifts(-3),(-2)² and syzygy(y,-x) exact; Hilbert numerator1−2t²+t³. (x−1) fails inherited grading.'),
 ('W:GRADED:hilbert','independent coefficient computation','Positive polynomial weights give product(1−t^di)^-1; logarithm yields b_n=sumd|n d a_d and Möbius inversion. Weights2,3 checked throughdegree9; gradedm/m² gives intrinsic generator degrees.'),
 ('W:GRADED:regular-criterion','primary proof reading and background dependency check','Read00OC and both dimension-bound proofs00OA/00OB, plus00N1 and00O7. Minimal resolutions and syzygy depth interpretation recorded, not silently inferred from missing raw Proposition1.'),
 ('W:GRADED:tor-examples','independent exact calculations','Polynomial Koszul complex becomes zero-differential exterior algebra over residue field. Dual numbers have exact infinite epsilon-resolution and Tor_j(k,k)=k for allj. Tor localization follows from flatness.')]
add('CHECK_EVENTS_READ_DOCUMENTS.tsv',[[i,'2026-12-04',who,t,o] for i,t,o in rows])
add('SEARCH_DOCUMENTS.tsv',[
 ['2026-12-04','RD08;RD09','primary classical verification; system1','site.stacks.math.columbia.edu graded modules shift Hilbert series polynomial algebra regular local Tor residue field','Located regular-local and global-dimension sections; unrelated survey results not used.','Used primary Stacks00JL,0FQA,00OC after focused query and complete proof reading.'],
 ['2026-12-04','RD08;RD09','primary classical verification; system2','site:stacks.math.columbia.edu "Graded modules" "shift"; site:stacks.math.columbia.edu "Hilbert functions" "graded"; site:stacks.math.columbia.edu "Regular rings and global dimension"','Found00JL,0FQA,065U and exact regular criterion00OC; proof dependencies00OA,00OB,00N1 followed.','Definitions and proofs used in sec:graded-algebra; exercises and unrelated higher differential-graded material not imported.']])
print('Graded records appended.')
