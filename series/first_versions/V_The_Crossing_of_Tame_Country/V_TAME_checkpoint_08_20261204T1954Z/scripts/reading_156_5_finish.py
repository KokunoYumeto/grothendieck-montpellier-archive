import csv
from pathlib import Path
p=Path('deliverables/reading_rows/156-5.tsv')
old=list(csv.DictReader(p.open(),delimiter='\t'))
for r in old:
 if r['page_file']=='156-5_scan015.tex':r['main_statement']='With literal nonempty factors F box G need not contain F or G and its displayed boundary formula fails; adjoining empty choices to include both factors makes mixed members have empty residuals.'
rows=[
(21,'Compares least containers and closed intersections with a monotone map between residual labels.','Refinement is equivalent to A^o lying in a unique phi(A)^o with phi monotone; the proof uses the lemma A^o subset B implies A subset B.'),
(22,'Completes the closed-intersection argument and isolates the incidence compatibility needed in a refinement.','A cap B is a union of lower F-residuals; monotonicity of the container map lets each such residual be replaced by its whole F-member.'),
(23,'Defines the refinement order and proposes subdivision as maximal refinement under admissible extension.','F<<G is a partial order; the displayed no-proper-extension property is maximality, and the next page identifies it with |F|=|G|.'),
(24,'Proves that subdivisions are exactly the refinements with full support.','If |F| is smaller than |G|, add the one-point figure at x in |G| minus |F|; compatible joins preserve refinement. Full support precludes any proper admissible extension refining G.'),
(25,'Packages refinement as a commuting square of support surjections and an order-preserving quotient map.','With p:S->I and q:T->J surjective, S subset T and q|S=phi p encode a refinement when phi is monotone. Inverse images of saturated subsets are saturated; raw family inclusion is unnecessary.'),
(26,'Factors a refinement through a full-support subdivision and warns that bijective order maps need not be isomorphisms.','The intended factorization is F<=Gprime subdividing G, obtained by adding singleton figures at |G| minus |F|. The written index reverses that difference; the English page is absent.'),
(27,'Asks whether admissible inclusion is recoverable from refinement and subdivision and checks their formal interaction.','F<=G and F subdividing G force equality; disjointness is invariant under subdivision because supports agree. Recovery of <= from the other two orders is posed as a question.'),
(28,'Constructs the intersection figure by the image of the joint residual-label map.','For K=im(S cap T -> I times J) with induced product order, the closed member at (i,j) is A_i cap B_j and its residual is A_i^o cap B_j^o.'),
(29,'Identifies the constructed intersection as the infimum for refinement and extends it to arbitrary families.','The refinement meet has support intersection_i |F_i|; for compatible figures its family equals their ordinary family intersection, while in general the two intersections differ.'),
(30,'Checks meet monotonicity for each of the three orders and starts extension of a prescribed subdivision.','Restriction is Fprime.G={A in F.G:A subset |Fprime|} when Fprime<=F; for G<=F and Gprime subdividing G, propose Fprime=Gprime union (F minus G).'),
(31,'Verifies least supports and support equality for the extension construction.','Points in |G| use their new least Gprime-member; outside |G| they retain their old least F-member. This gives a preadmissible family with full support, followed by refinement checks.'),
(32,'Completes the extension proof and records a withdrawn four-way uniqueness criterion.','The proposed equivalence among coarsest extension, bijection of outside labels, unchanged outside residuals and inclusion of old closed members is marked false; those properties must be separated.'),
(33,'Attempts to deduce equality of outside closed members from equality of residuals.','The proof invokes a false general lemma that a shared closed member of Fprime<<F has the same residual: F={S}, Fprime={{a},S} on S={a,b} contradicts it.'),
(34,'Identifies the valid equivalence between outside-label bijection and outside-fiber preservation.','For surjections U->Iprime*->I*, equality of the two residual partitions is equivalent to bijectivity of Iprime*->I*; it does not determine the orders or the cross-boundary incidences.'),
(35,'Recasts extension as a factorization problem with a fixed lower ideal and its replacement.','Given S->I and lower J subset I, a subdivision over T=f^{-1}(J) is T->Jprime->J; an extension is S->Iprime->I with Jprime=h^{-1}(J).'),
(36,'Constructs the replacement poset by preserving outside order and adding all allowable incoming incidences.','K=Jprime disjoint union (I minus J); alpha in Jprime lies below beta outside iff h_J(alpha)<=beta. No outside point lies below a point in Jprime.'),
(37,'States the relative finality of the replacement and changes from label posets to Alexandrov topologies.','A figure is a subset S of L with a topology closed under arbitrary intersections of opens; compatible figures agree on their overlap and have that overlap closed in both.'),
(38,'Explains compatible gluing, subfigures and refinements in topological terms.','Compatible figures glue by the final topology over a common closed subspace; subfigures are closed subspaces and refinements are continuous inclusions. Final topologies of Alexandrov spaces remain Alexandrov.'),
(39,'Describes subdivision as topology refinement and formulates extension of a finer topology on a closed subspace.','For closed T in (S,tau) and tau0prime finer than tau|T, seek tauprime finer than tau with tauprime|T=tau0prime; arbitrary figure meets use the initial Alexandrov topology on the support intersection.'),
(40,'Gives the closed-set formula for the coarsest extension and its canonical boundary compatibility condition.','Closed sets are A union B with A tau-closed and B tau0prime-closed in T; equivalently X=closure_tau(X cap U) union (X cap T), with closure_tau(X cap U) cap T subset X cap T.'),
(41,'States the extension lemma for arbitrary topological spaces rather than only Alexandrov spaces.','A set X is closed in the coarsest extension iff X cap U is old-relatively closed, X cap T is new-relatively closed, and closure_tau(X cap U) cap T subset X cap T.'),
(42,'Computes the specialization relation and begins a quotient-poset formulation.','The new preorder is the prescribed one on T; when y lies in U it retains x<=tau y; no point of U is below a point of T. Thus only incidences internal to T change in the canonical extension.'),
(43,'Withdraws a characterization by restrictions and finality and verifies closed-set stability.','The coarsest extension implies agreement on the open complement and recovery of the old topology by finality, but those properties do not characterize it; the claimed converse is expressly retracted.'),
(44,'Proves least fineness using closedness of the replaced subspace and reduces mixed incidences to closure comparison.','Every allowed extension makes both old closed sets and new closed subsets of T closed in S; hence it contains all sets A union B. Closedness of T is the needed hypothesis.'),
(45,'Derives preservation of closures from the open complement and a formula for all closures.','For U=S minus T, closure_new(X)=closure_old(X cap U) union closure_new-on-T(X cap T). In particular subsets of U retain their old ambient closure.'),
(46,'Shows that the original topology is recovered by finality from the extension and the old closed subspace.','X is old-closed iff X is new-closed and X cap T is old-relatively closed; the closure formula writes such X as a union of two old-closed sets.'),
(47,'Transfers quotient and homotopy properties from the replaced lower ideal to the whole replacement map.','If Jprime->J is quotient, so is K->I; for inverse images of principal lower ideals outside J, the unique point over the greatest element is greatest, giving a contractible nerve. Universal homotopy claims require the stated fiber hypotheses.'),
(48,'Locates the gap in the attempted four-condition characterization of the coarsest extension.','Agreement of the two induced topologies and finality do not force closure_tauprime(A)=closure_tau(A) for A in U; the missing mixed-boundary closure condition is isolated.'),
(49,'Supplies a three-point counterexample and replaces the false characterization by preservation of outside closures.','On S={a,c,b}, old preorder a~c<b and T={a,c} discrete refinement admit both a,c<b and only a<b; both satisfy the weaker tests but closure(b) is respectively S and {a,b}. The final closure formula requires union, not the written intersection.'),
]
for n,a,b in rows:old.append(dict(cote='156-5',page_file=f'156-5_scan{n:03}.tex',what_the_page_does=a,main_statement=b,section_or_why='sec:figures'))
with p.open('w',newline='') as h:
 w=csv.DictWriter(h,fieldnames=['cote','page_file','what_the_page_does','main_statement','section_or_why'],delimiter='\t');w.writeheader();w.writerows(old)
f=Path('deliverables/flags/156-5.tsv');flags=list(csv.DictReader(f.open(),delimiter='\t'))
for r in flags:
 r['reason']+=' This is a proposed mathematical normalization; a scan check is required to distinguish transcription error from authorial shorthand or slip.'
 r['confidence']='possible'
more=[
(21,2,'A cap F','A cap B','The quantified B and every subsequent use require intersection of the two strata, not a set-family intersection.'),
(23,18,'minimal or minimum','maximal','The defining sentence excludes proper extensions above F. Earlier visual notes retain the literal anomaly.'),
(24,2,'Fprime subfigure of F','F subfigure of Fprime','The support chain and last clause use the reverse direction.'),
(26,23,'a subdivision Gprime of F','a subdivision Gprime of G','The displayed factorization has Gprime subdividing G. Earlier scan readers explicitly report literal F.'),
(26,32,'take Gprime=G when F is already a subdivision','take Gprime=F','F need not be an admissible subfigure of G merely because it subdivides G.'),
(26,36,'x in |F| minus |G|','x in |G| minus |F|','Added singleton pieces must cover missing target support; earlier scan readers explicitly report the reversed written order.'),
(32,7,'A not in Gprime and F minus Gprime subset Fprime','A not in G and F minus G subset Fprime','The construction and the complementary second case use G; previous scan readers retain both visible primes.'),
(34,21,'p bijective','phi* bijective','The factorization of support surjections compares their fibers; p need not be injective.'),
(37,9,'overlap closed in Sprime for T','overlap closed in S for T','The first topology is defined on S; prior visual notes retain the unexpected prime.'),
(40,21,'union indexed by J in I','union indexed by J subset I','The distributive expansion is over subsets of the index set; the subsequent tau-closed claim also needs the new topology.'),
(41,30,'closed for tau','closed for the coarsest extension tauprime','The three conditions allow newly closed subsets of T that need not be old-closed.'),
(44,18,'tauprime|U not equal tau|U; both comparison preorders subscript tauprime','tauprime|U equals tau|U; compare new preorder with old tau','The proof and scan045 use equality; earlier visual notes explicitly retain the literal unequal sign and repeated primes.'),
(46,4,'A a subset of T','A a subset of S','Otherwise the corollary becomes tautological and fails to state the finality calculation on the ambient space.'),
(47,3,'topology of Jprime quotient of that of J','topology of J quotient of that of Jprime','The displayed arrow has domain Jprime and codomain J.'),
(48,8,'U=T minus S','U=S minus T','T is a subset of S and U is its open complement throughout.'),
(49,30,'closure formula joins the two terms by intersection','closure formula joins the two terms by union','For X contained in U the second term is empty, contradicting extensivity; scan045 has the union formula.'),
]
for n,l,a,b,c in more:flags.append(dict(cote='156-5',page_file=f'156-5_scan{n:03}.tex',line=l,transcription=a,likely_reading=b,reason=c+' Proposed mathematical normalization only; check the scan before altering the transcription.',confidence='possible'))
with f.open('w',newline='') as h:
 w=csv.DictWriter(h,fieldnames=['cote','page_file','line','transcription','likely_reading','reason','confidence'],delimiter='\t');w.writeheader();w.writerows(flags)
assert len(old)==48 and len({r['page_file'] for r in old})==48
print('Completed',len(old),'readings;',len(flags),'qualified flags.')
