import csv
from pathlib import Path
r=Path('/workspace/scratch/177ff9398e5b/CAMP_WORK')
data=[
('004','Lifts projective linearizations to SL and descends suitable powers.','SL_{n+1} linearizes O(1); the central μ_{n+1} acts trivially on O(n+1), so powers divisible by n+1 descend to PGL_{n+1}.'),
('006','Introduces ordered projective configurations over Z as a direct arithmetic invariant-theory example.','PGL_{n+1} acts diagonally on (P^n)^{m+1}; pullbacks L_i of O(1) supply determinant sections and invariant affine charts.'),
('008','Completes the relative-stability argument using uniform normalized weights.','ν^{M⊗f*L^n}≥−K+(n−n0)ε>0 for large n on the inverse image of the stable locus of Y.'),
('010','Reduces relative stability to a proper ambient product and tracks powers of line bundles.','Equivariant compactifications extend powers of the polarizations; pulling stability back from X1×Y1 yields stability for M⊗f*L^{N0+n}.'),
('012','Concludes rational attainment of weight minima and states relative stability under ample twisting.','If M is f-ample and L ample, f^{-1}(Y^s(L))⊆X^s(M⊗f*L^n) for all sufficiently large n; rational attainment is left as an exercise.'),
('014','Reduces a global normalized-weight optimization to finitely many rational polyhedral problems.','Conjugating a one-parameter subgroup into T gives ν=max_{i∈I(x)}ℓ_i(z)/sqrt(q(z)); only finitely many I occur.'),
('016','States convexity of destabilizing directions, a center conjecture, and uniform boundedness with attainment.','For nonempty S and nonempty direction space, ν is uniformly bounded and attains a minimum over S×Δ(G); literal all-subsets wording fails for S=∅.'),
('018','Expresses Hilbert–Mumford weights as maxima of finitely many rational linear forms.','μ(x,λ)=max_{i:x_i≠0}(−χ_i(λ))/N; hence μ(x,λ1λ2)≤μ(x,λ1)+μ(x,λ2) for commuting subgroups.'),
('020','Checks that spherical segments do not depend on the chosen common torus.','For commuting λ1,λ2, P(λ1)∩P(λ2)⊆P(λ1λ2); matrix-weight inequalities provide the reduction.'),
('022','Relates antipodality in the flag complex to opposite rays in a torus apartment.','Two points in one apartment are antipodal in Δ(G) iff their cocharacters determine opposite rays there; a Tits geodesic statement is cited.'),
('024','Describes parabolic faces by root inequalities.','Δ_P(G)={δ:P(δ)⊇P} is an intersection of rational hemispheres; for semisimple G the faces form spherical simplices.'),
('026','Concludes finite-kernel comparison and isogeny invariance of the flag complex.','An isogeny induces an isomorphism on rational cocharacter directions; the printed character-separation step needs an antipodal case check.'),
('028','Finishes properness of the stable action and defines the parabolic associated to a one-parameter subgroup.','P(λ)={g:lim_{t→0}λ(t)gλ(t)^{-1} exists}; it is parabolic, and the limit centralizes λ.'),
('030','Uses a parabolic conjugation limit to preserve the numerical weight.','For p∈P(λ), μ(x,p^{-1}λp)=μ(x,λ); the limit p0 centralizing λ controls the fiber character.'),
('032','Uses a valuation-ring factorization to test nonproperness on one-parameter subgroups.','A nonextendible group element with extendible action data yields a nonproper Gm-action; consequently the reductive action on the properly stable locus is proper.'),
('035','Descends determinant powers and defines stable point configurations by a strict density inequality.','For every proper linear L⊂P^n, #{i:x_i∈L}/(m+1)<(dim L+1)/(n+1); failure is a finite union of closed rank conditions.'),
('037','Completes the support-connectivity criterion for finite stabilizers and begins quotient gluing.','Absence of a split into two disjoint projective subspaces yields an R-partition chart; invariant chart intersections permit local quotients to glue.'),
('039','States the equivalence between finite stabilizer, indecomposable configuration, and chart coverage.','dim Stab(x)=0 iff no two disjoint proper linear subspaces cover the configuration iff x belongs to U_reg.'),
('041','Encodes nonvanishing minors as exponent vectors and states the monomial criterion for stability.','Stable x admits determinant monomials P_i of multidegree N·1−N0 e_i, with N≥N0>0 and P_i(x)≠0 for every i.'),
('043','Restricts trivial quotient charts and works out projective normalization examples.','A projective frame normalizes uniquely; five plane points in the indicated chart normalize to e0,e1,e2,(1,1,a),(b,1,1), leaving two affine parameters.'),
('045','Writes determinant ratios defining the inverse chart trivialization.','Ratios of maximal minors, corrected by line-bundle scale sections λ_i/λ_μ(k), give regular affine quotient coordinates on U_R.'),
('047','Constructs the normalized section of an R-partition quotient chart.','U_R≅PGL_{n+1}×A^{nν−n}; setting the specified coordinates to1 leaves (n+1)ν−(n+ν)=nν−n variables.'),
('049','Defines determinant sections, R-partitions, and their invariant affine charts.','Each new S_k meets the prior union in one index, their union is all n+1 coordinates, and prescribed nonzero maximal minors define U_R.'),
('052','Finishes ampleness downstairs by descending powers of invariant sections.','The nonvanishing affine neighborhood upstairs descends to an affine section neighborhood downstairs, proving ampleness of the descended polarization.'),
('054','Builds invariant affine neighborhoods of stable points and states the quotient theorem.','P=∏P_i has multidegree ((m+1)N−N0)·1; the stable quotient is a locally trivial PGL_{n+1}-bundle over a quasi-projective scheme.'),
('056','Uses greedy independent indices to minimize determinant weight.','Ordered zero-sum weights form a cone generated by two-block step weights; a greedy basis minimizes every such ordered weight functional.'),
('058','Translates the monomial criterion into a cone-interior and separating-functional test.','1 lies in int(C_x) iff the required integral exponent vectors occur; separation requires a nonzero ℓ with ℓ(1)=0 and ℓ(d)≥0.')]
with (r/'records/READING_11.tsv').open('w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['cote','page_file','what_the_page_does','main_statement','section_or_why']);w.writerows([['11','11_scan'+n+'.tex',a,b,'sec:git'] for n,a,b in data])
flags=[
('016','19','for every subset S','for every nonempty subset S','The conclusion requires x0∈S and is impossible for S=∅; prior notes flag the same omission.','sure'),
('016','21','ν^L(x,δ)^{unsure circle|0}','ν^L(x,δ) followed by punctuation','Reading the raised mark as exponent0 would replace the minimizing comparison by a comparison with1, contradicting the surrounding proof.','likely'),
('026','3','ε1≠ε2 implies a character χ with χλ1=0 and χλ2≠0','Separate linearly independent and opposite-ray cases','For Gm with λ2=λ1^{-1}, distinct positive rays cannot be separated by a character vanishing on just one; missing preceding context may contain a case split.','possible'),
('026','4','restriction of χ′ to T','restriction of χ′ to T″','χ′ has domain φ(T), while T″ is the just-defined subgroup on which restriction is needed.','likely'),
('039','9','x=(x^(0),x^(0),...,x^(m))','x=(x^(0),x^(1),...,x^(m))','The ordered tuple should enumerate factors once; scan037 supplies that indexing.','likely'),
('045','25','(p2∘ψ)*','(p2∘φ)*','The component being defined immediately above is p2∘φ.','likely'),
('045','29','section of o_{A_R}','section of o_{U_R}','The ratios on the right are functions on the source U_R defining a morphism to A_R; the source cannot yet be silently identified with the target.','likely'),
('058','21','existence of a linear functional ℓ','existence of a nonzero linear functional ℓ','The zero functional satisfies both displayed conditions even when1 is interior; prior notes already identify this omission.','sure'),
('058','30','some set of λ_i','some nonzero set of λ_i','The zero vector satisfies the premise for every configuration while the conclusion demands a nonzero step vector; the separating-functional hypothesis must persist.','sure')]
with (r/'records/FLAGS_11.tsv').open('w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['cote','page_file','line','transcription','likely_reading','why','confidence']);w.writerows([['11','11_scan'+n+'.tex',line,a,b,c,d] for n,line,a,b,c,d in flags])
