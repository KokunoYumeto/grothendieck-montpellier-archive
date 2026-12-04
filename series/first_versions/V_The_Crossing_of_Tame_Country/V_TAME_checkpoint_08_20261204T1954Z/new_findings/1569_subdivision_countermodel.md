# Candidate finding: support equality is not detected by maximal refinement under the stated axioms

**Status:** scoped counterexample independently checked on 4 December 2026. The constructing reader checked every finite axiom; the root independently read the relevant French/English axioms, reconstructed the proof and ran the finite certificate. See `audit/1569_subdivision_independent_root.md`. The countermodel and sufficient local-witness repair pass that review. The further spatiality-to-local-witness deduction in Section 7 remains separately unreviewed. No novelty or priority claim is made, and this is not attributed to an existing paper.

**Source assertion under review:** cote156-9, scans138–139 (manuscript IX bis, pages9–10). For G refining F, the source defines subdivision by fibrewise support coverage, equates this with total support equality under support axiom2, then claims equivalence with absence of an elementary refinement of F orthogonal to G. Under divisibility it adds a locus test and maximality of G among refinements of F ordered by inclusion. The counterexample preserves the fibrewise/total equivalence and refutes the proposed converse from the latter three tests.

## 1. Four objects and three primitive relations

Let A={P,Q,R,X}. Incidence is equality: U≤_inc V iff U=V. Let the open-refinement order ρ be its diagonal together with PρX and RρX. There are no other strict comparisons. The full-refinement order ≪ defined by UρV′≤_inc V is therefore exactly ρ.

Primitive internal disjunction is the symmetric relation

δ={(P,Q),(Q,P)}.

In particular R and X are disjoint from no object, and neither is self-disjoint. This primitive relation is distinct from set-theoretic inequality and from disjointness of two displayed singleton subsets.

The principal incidence figure of each object is its singleton. Two distinct objects are compatible exactly when they are primitively disjoint, because their two singleton incidence ideals must have disjoint residual strata. The complete figure collection is consequently

F_A={∅,{P},{Q},{R},{X},{P,Q}}.

Every subset of a figure is a figure. The union of two compatible figures is a figure. This is the maximal attached store of figures and includes every principal figure.

## 2. Workshop axioms, including the strong face axiom

The verification uses the strong original workshop axioms, not the weakened comparable-face variant that caused problems elsewhere.

**Two orders.** Incidence equality and ρ are reflexive, antisymmetric and transitive. The only strict ρ arrows end at X, so no additional transitive arrows arise. Incidence is contained in full refinement.

**Least carrier / unique open carrier.** If U≪V, the set of faces V′≤_inc V receiving U is exactly{V}. Thus it has the least element V. Equivalently, if UρV′≤_inc V, then V′=V, uniquely.

**Face exchange.** If UρV and U′≤_inc U, then U′=U. Taking V′=V supplies U′ρV′ with V′≤_inc V. The unique-carrier condition has already been checked.

**Symmetry and irreflexivity.** They are immediate from the displayed two-element relation δ.

**Heredity of disjunction under open refinement.** For the only disjoint pair(P,Q), P and Q have no proper ρ predecessors. Thus replacing either by an open refinement leaves the same pair. The reversed pair is identical by symmetry. No other premise requires checking.

**Disjunction of all distinct incident faces of one elementary object.** Each principal incidence ideal has exactly one object, so there are no distinct faces under a common elementary object. The strong axiom is vacuously satisfied. Its weaker comparable-face form is satisfied as well.

Thus the model is a workshop in both the original strong and the later weakened axiom systems.

## 3. Loci and strict divisibility

The full-refinement-minimal objects are the loci L={P,Q,R}. Their internal disjunction is again PδQ and QδP only. Their open shadows are

| Object U | Loci openly refining U |
|---|---|
| P | {P} |
| Q | {Q} |
| R | {R} |
| X | {P,R} |

Every open shadow is nonempty, proving MagL1. More strongly, for every U,V∈A,

UδV iff every p∈omb°(U) is disjoint from every q∈omb°(V).

To check the reverse implication exhaustively without a table of16 pairs: if U or V is R or X, its open-locus set contains R, which is disjoint from no locus, so the universal condition is false. If U,V∈{P,Q}, the condition is true exactly when they differ. This is precisely δ. Hence MagL2 holds. The model is strictly divisible in the terminology of156-8scan016, not merely a model with some locus below each object.

It is not quasi-set-theoretic: distinct loci P and R are not disjoint. It is also not spatial or support-faithful, as discussed below. Those are additional hypotheses and are absent from the source assertion as stated.

## 4. Polar supports and all three support axioms

For T⊂A define T^⊥={U:Uδt for every t∈T}, and cl(T)=T^⊥⊥. Directly,

| T | T^⊥ | cl(T) |
|---|---|---|
| ∅ | A | ∅ |
| {P} | {Q} | {P} |
| {Q} | {P} | {Q} |
| {R} | ∅ | A |
| {X} | ∅ | A |
| {P,Q} | ∅ | A |

Any set containing R or X has empty polar; any set containing both P and Q has empty polar. Thus the entire support lattice is exactly

Σ_A={∅,{P},{Q},A}.

It is the four-element Boolean algebra. Its complement interchanges∅ withA and{P} with{Q}. The open-stratum supports are P°={P},Q°={Q},R°=X°=A.

**Support axiom1:** each admitted figure has pairwise orthogonal nonzero labels, and these labels lie in the complete Boolean subspatios Σ_A itself. For the only two-object figure{P,Q}, they are the two Boolean atoms. For each singleton figure the assertion is automatic. The empty figure is harmless.

**Support axiom2:** for every refining pair of admitted figures, both sets of labels lie in Σ_A, a complete Boolean subspatios. Thus the required joint commensurability holds. Equivalently, every decomposition and residual equation used to define admissibility is an ordinary Boolean identity here.

**Support axiom3:** for every finite refinement flag, all labels from all levels again lie in Σ_A. Therefore the strongest finite-flag support axiom holds, not only the pair axiom invoked in the source.

## 5. The two figures and the carrier map

Take F={X},G={P}. Since PρX, G≪F. The carrier map φ:G→F sends P to X and is surjective. Both incidence orders are one-point orders, so monotonicity poses no additional issue.

The open and full shadows coincide in this model, because incidence is equality:

Omb°(G)=Omb(G)={P},

Omb°(F)=Omb(F)={P,R,X}.

Their polar supports are

supp°G={P},

supp°F=A.

The equality suppF=supp°F used in the source for figures therefore gives the same unequal pair. This is not a comparison of raw shadows in place of supports.

The fibre over X is{P}. Its support is{P}, whereas X°=A. Thus source condition(i), fibrewise coverage, fails. Source condition(ii), equality of total supports, fails as well.

## 6. The three proposed detecting conditions all hold

**No orthogonal elementary refinement:** the elementary objects Z with Z≪F are precisely P,R,X. None is δ-disjoint from P. Hence there exists no Z≪F with ZδG. Source condition(iii) holds.

**No uncovered locus:** the loci in Omb(F) are P and R. Neither is δ-disjoint from P. Therefore source condition(iv) holds, despite strict divisibility having been checked.

**Maximality among refinements:** the admitted figures refining F are exactly∅,{P},{R},{X}. The only admitted figure properly containing{P} is{P,Q}, and it does not refine F because Q does not refine X. Thus G is inclusion-maximal among refinements of F. Source condition(v) holds.

Consequently (iii),(iv),(v) do not imply(i) or(ii), even with strict divisibility and all three support axioms. The valid forward implications and the fibrewise/total-support equivalence are not refuted by this model.

## 7. Exact missing information and a possible repair

The support Q°={Q} lies below X°=A, but no open refinement of X has support contained in{Q}. Thus polar completion has created a support piece inside X° that the refinement structure cannot access. Strict divisibility says that disjunction is detected by existing loci; it does not say that every nonzero support piece has a locus refining X.

The model is not spatial: Dep(R)=Dep(X), since both are the one-label ordered figure{A}; deployment is not injective. It is not support-faithful, since the distinct full shadows{R} and{P,R,X} have equal supportA.

A sufficient replacement for the failed implication is a local witness property: whenever0≠D≤X°, there exists a locus p openly refining X with0≠p°≤D. Under support axiom2, a missing fibre gives the nonzero Boolean difference D=X°∧C(supp°φ⁻¹(X)); such a p is disjoint from all of G, because the other target-stratum labels are orthogonal to X°. Hence the no-locus-witness test then forces fibrewise coverage.

Spatiality together with strict divisibility implies that local witness property, using the earlier spatial reconstruction theorem: join-density supplies an elementary top label H°≤D; strict divisibility supplies a locus p openly refining H; and spatiality turns p°≤X° into p openly refining X, since a locus has a one-label deployment. This is a proposed corrected theorem with its argument, still requiring independent review before use. It should not be silently added to the source claim or attributed to an existing paper.

## 8. Provenance and review requirements

Primary locators:156-9scans138–139; support axioms117,119–122; spatial reconstruction058–060. Definitions of MagL1 and MagL2:156-8scans015–016. Strong original face axiom and later primitive presentation:156-8scan008 and scans030–031. The reader had read both entire cotes before assembling this candidate.

This finding has been compared with the supplied supports volume and the relevant recovered witness proof. The publication text should not claim a new theorem of its own. The countermodel has passed the independent review recorded above. It remains routed through NEW_FINDINGS, with any separate-paper decision and novelty investigation left outside this exposition.

## Secondary comparison added after the independent construction

The supplied forms inventory already records a related failure. `source/volumes/VOL_IV_A_STRATIFIED/audit/forms/NOTE_FAMILIES.tsv`, item MP-SA21-123, points to156-9/138 and says that a three-stratum Boolean example separates joint commensurability from local support detection. The exact earlier proof has not yet been recovered. Thus no priority or novelty claim is made for the basic failure. The four-object example here is retained as a candidate strengthening with every strong Mag axiom, strict divisibility and all later support axioms checked explicitly. Its distinction from the earlier example can only be finalized after that source is obtained.

There is also a precise earlier repair in the primary manuscript. In156-6/084, At13 requires that, for F refining an elementary X, any witness G disjoint from F but not from X can be replaced by a locus x refining X and disjoint from F. The recovered exact source `external_sources/SA21/RESEARCH_SA21/parts/axioms/axioms.tex:318–325` identifies this formula as At13/At supp; its proposition SA21-B-extension-Zorn at768–797 uses it to prove that equality of cosupport is equivalent to incidence-maximal refinement. This differs in content from later Atmag supp2 in156-9/119–120, which only puts the support-label families of a refinement pair in a common complete Boolean subalgebra.

In this model, G={P} refines F={X}; Q is an external witness disjoint from P but not from X. The loci refining X are P and R, neither disjoint from P. Thus the model violates the older witness axiom exactly. The later commensurability axioms do not imply that axiom, even with strict divisibility. This is a comparison of displayed formulas and does not assert that the author explicitly abandoned the earlier hypothesis.

The supplied supports volume's proposition `prop-forms-cellrefine` has a direct definable-cell construction and does not invoke the abstract five-test equivalence. The countermodel therefore does not refute that concrete theorem. The counterexample remains separately routed after its independent review; it is not being inserted as a theorem of a posted paper.

## Independent-review update

Root review PASS, 4 December 2026: strong Mag, L1/L2, Supp1–3, all five subdivision-condition calculations, and the sufficient local-witness repair. Exact source rereading and certificate execution are recorded in `audit/1569_subdivision_independent_root.md`. The original strong face axiom locator is corrected to 156-8/008. The stronger spatiality deduction in Section 7 is not covered by this pass and is omitted from the main exposition.
