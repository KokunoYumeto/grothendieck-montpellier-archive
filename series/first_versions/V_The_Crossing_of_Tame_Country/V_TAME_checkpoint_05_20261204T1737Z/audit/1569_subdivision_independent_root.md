# Independent review: four-object subdivision countermodel

Reviewer: GPT-6 Astra Pro, root instance, 4 December 2026. The root did not construct this model or write its candidate memo. Effort setting is not exposed. This is a targeted mathematical check, not the later complete section/record audit.

## Sources actually consulted for this review

I read the French and supplied English of 156-8/008, 015–016, 030–031; 156-9/117, 119–122, 138–139. I also inspected 156-8/002–004 and 006 while resolving the memo's incorrect locator for the original strong face axiom: its correct scan is 008, not 002–004. I read the displayed At supp definition and the entire extension/maximality proof in the recovered SA21 axioms source (SA21-B-extension-Zorn). The candidate memo and its finite checker were read in full. I executed the checker after the conceptual verification; all assertions passed.

## Verification

The incidence relation is equality. Hence every principal incidence ideal is a singleton, every least carrier is forced, and both forms of the face-exchange condition hold. The open-refinement relation consists of equality and P<X, R<X, so it is an order; the induced full-refinement order is the same. The only disjoint pair is P,Q, in either order. These objects have no proper refining predecessors. Thus disjunction is hereditary. The strong face axiom is vacuous because a singleton principal incidence ideal contains no distinct faces. The maximal attached figure family is exactly the empty figure, the four singletons, and {P,Q}; this follows directly from the compatibility definition on scan008.

The loci are P,Q,R. The four open-locus shadows are {P}, {Q}, {R}, {P,R}. Every shadow is nonempty. If either argument is R or X, the universal disjunction test includes R, which is disjoint from nothing. If both arguments lie in {P,Q}, the test is precisely inequality. Therefore L2 holds in its exact manuscript form, and consequently so does L1.

Polarity yields just four closed subsets: empty, {P}, {Q}, and the entire four-object set. Meet is intersection; join is double-polar closure of union; the complement exchanges the two atoms. This is Boolean4, including preservation of arbitrary joins and meets because the lattice is finite. Each figure's nonzero labels are orthogonal; the only nontrivial figure has labels {P}, {Q}. All labels of every refining pair and every finite flag lie in this same complete Boolean subspatios. Thus Supp1, Supp2, and Supp3 hold exactly as written, with no spatiality or faithful-support assumption inserted.

For F={X}, G={P}, the refiners of F are the empty figure and the singletons P,R,X. No elementary refiner or locus refiner is disjoint from P. No figure properly containing G refines F: its only possible enlargement is {P,Q}, and Q does not refine X. Nevertheless the fibre label of G is {P}, whereas X has full support. The counterexample therefore refutes the proposed converse from conditions (iii), (iv), or (v) to (i)/(ii), while preserving the fibrewise/total-support equivalence and all asserted forward implications.

The older At supp axiom fails at the precise witness Q: Q is disjoint from P but not from X, and neither locus refining X is disjoint from P. The distinction between that witness axiom and later Boolean commensurability is exact. The SA21 maximality argument genuinely uses the witness axiom in the converse step, so this countermodel does not contradict that repaired proposition.

## Outcome and limits

PASS for the countermodel, its strong Mag axioms, L1/L2, Supp1–3, and the five-condition comparison. Correct the strong-axiom locator to 156-8/008. The local witness repair is valid as a sufficient condition once the difference support is taken inside the common Boolean subspatios. I have not independently reviewed the memo's further deduction of that local witness property from the earlier spatial reconstruction theorem; that paragraph must keep its separate candidate status until reviewed. No priority claim is established: the existing MP-SA21-123 inventory entry already records a related failure, and its precise proof remains unlocated. No assertion here refutes the posted concrete definable-cell subdivision theorem.
