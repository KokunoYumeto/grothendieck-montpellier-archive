import csv
from pathlib import Path
R=Path('deliverables')
rows=[
('031','Sets up an orientation sheaf, point normalization and boundary operation, then relates hypersurface sides to induced orientations.','An orientation theory is a sheaf-valued contravariant functor Ω with |Ω(pt)|=2 and a natural map Ω(int M)→Ω(∂M); locally Ω_M|Y×ρ_{Y/M}→Ω_Y, where ρ is the two-sided normal covering.','sec:orientation'),
('033','Adds local injectivity, nontriviality, existence and separation axioms to the orientation theory.','The map Ω_M|Y→Hom(ρ_{Y/M},Ω_Y) is injective; for each local orientation the side-to-orientation map is injective; the orientation étale space is locally inhabited and separated.','sec:orientation'),
('055','Opens the packet on the two Euler characteristics with an ambiguous handwritten title.','Title leaf naming the ordinary and compact-support Euler invariants; no argument occurs on the leaf.','sec:euler'),
('056','Defines cohomological finiteness classes and the additivity, domination and normalization rules needed for Euler characteristic.','For cohomologically finite tame spaces, χ_c(X)=χ_c(Z)+χ_c(X−Z), χ(X)=χ(A)+χ(B)−χ(A∩B) for an excisive cover X=A∪B, χ(pt)=1, and domination preserves finiteness.','sec:euler'),
('058','Computes the invariants of balls, Euclidean spaces and spheres and deduces the alternating cell count.','χ(R^n)=1, χ_c(R^n)=(−1)^n and χ(S^n)=1+(−1)^n; a finite closed cellular filtration with f_i open i-cells gives χ_c(X)=Σ_i(−1)^i f_i.','sec:euler'),
('060','Reduces multiplicativity for locally trivial fibrations to a finite-rank local-system Euler formula and proves that formula on cellular filtrations.','The Leray spectral sequence gives χ_c(E)=χ_c(B)χ_c(F) if the local coefficient cohomology is finite and χ_c(B,L)=rank(L)χ_c(B); a finite cell decomposition establishes both conditions.','sec:euler'),
('062','Proposes recursive local conical finiteness and begins a compactification argument for ordinary and compact-support finiteness.','For a locally conical one-point compactification X̂, compact-support finiteness follows from X̂={∞}∪X; ordinary finiteness is reduced to deleting a small cone at infinity. The unrestricted compact finiteness premise needs hypotheses.','sec:euler'),
('064','Computes the difference of the two Euler characteristics by replacing a punctured cone with its boundary.','With a conical end of compact link L and an excisive compact core K≃X, χ(X)−χ_c(X)=χ(L), since χ_c(X)=χ(X̂)−1 and χ(K)=χ(X̂)−1+χ(L).','sec:euler'),
('066','Consolidates the Euler rules and explicitly reserves the scope of fibration multiplicativity and axiomatic uniqueness.','The cellular formula determines χ and χ_c on finite relative polyhedra; the text leaves extension of the fibration and uniqueness assertions to all locally conical spaces unresolved.','sec:euler'),
('068','Lists possible teaching or exposition topics linking orientation and Euler theory to coverings, fundamental groups and arithmetic.','Topic list only: orientations, embeddings, homology, Euler invariants, covering theory, Galois connections and the Weil conjectures; no further theorem is formulated.','sec:euler')]
with (R/'reading_rows/93.tsv').open('w',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['cote','page_file','what_the_page_does','main_statement','section_or_why'])
 for n,a,b,c in rows:w.writerow(['93',f'93_scan{n}.tex',a,b,c])
flags=[
('031',37,'rev. étale d’ordre 2 de X','covering of Y','The following maps are sheaf maps over Y; local sides of the hypersurface lie over points of Y. Earlier notes independently identify an uncertain base letter.','possible'),
('033',11,'ω∈Γ(X)','ω∈Ω(X), or Γ(X,Ω_X)','Γ has not been defined as the orientation functor; the surrounding conditions use Ω.','possible'),
('056',38,'(X∼X′) ⇔ (X∈E_χ ⇒ X′∈E_χ)','X∼X′ implies equivalence of cohomological finiteness','The displayed logical biconditional cannot characterize homotopy equivalence. Prior index SA04-K93-01 records a manuscript slip; scan verification is still needed.','likely'),
('058',4,"Conclusions premieres’ (as K93-08)",'Premières conclusions; remove any editorial cross-reference from the manuscript layer','The English internal run name is not manuscript French and the supplied notes report only an underlined French heading.','sure'),
('058',24,'par b) at the compactness step','par a)','Compactness is used to identify ordinary with compact-support cohomology; source item b is instead closed-complement additivity. Prior notes agree.','likely'),
('058',28,'unsure{≠|=}','=','Two contractible hemispheres have Euler value 1 each, giving precisely 2−χ(S^{n−1}).','likely'),
('058',32,'χ(R^n)=χ(S^n)−χ(pt)','χ_c(R^n)=χ(S^n)−χ(pt)','For n=1 ordinary Euler characteristic is 1 whereas the subtraction is −1; source formula above already distinguishes the two. Prior index SA04-K93-04 calls this a manuscript notation slip.','likely'),
('060',29,'X∈E_χ','X∈E_{χ_c}','The displayed spectral sequence computes compactly supported cohomology; finiteness conclusion has the same support condition.','possible'),
('060',32,'χ(X) as the alternating sum of H_c','χ_c(X)','The cohomology groups explicitly carry compact supports. Prior notes independently flag the same omission.','likely'),
('060',34,'Σ_q(+1)^q b_c^q(F)','Σ_q(−1)^q b_c^q(F)','The preceding alternating sum has (−1)^q, needed to obtain χ_c(F).','likely'),
('060',42,'χ_c(Y,R)=Σ_p(−1)^p H^p(Y,R)','χ_c(Y,R)=Σ_p(−1)^p dim_k H_c^p(Y,R)','The formula is numerical and compactly supported; ranks and support symbols are both required. Prior notes flag the same mismatch.','likely'),
('062',27,'compact S∈E_{n−1}','compact S∈C_{n−1}, or a definition of E_{n−1}','Only C_n has been introduced in the displayed recursion; E_n first appears in the margin without a separate inductive definition.','possible'),
('066',10,'X′,X″ closed in X implies inclusion–exclusion','add X=X′∪X″ and an excision hypothesis','The earlier formulation includes the union condition. Without it, take X two points and X′=X″ one point. This may be abbreviated mathematics rather than a transcription error.','possible')]
with (R/'flags/93.tsv').open('w',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['cote','page_file','line','transcription','likely_reading','reason','confidence'])
 for n,l,a,b,c,d in flags:w.writerow(['93',f'93_scan{n}.tex',l,a,b,c,d])
