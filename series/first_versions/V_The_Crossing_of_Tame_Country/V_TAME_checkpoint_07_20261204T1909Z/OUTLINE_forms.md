# Forms section plan and coverage map

This is a planning document, not POST prose. It follows the complete assigned primary readings and the recorded source checks. The root outline may merge adjacent units or move a comparison, but every listed line of thought and every candidate result has an explicit destination. Existing mathematical results retain their source attribution; current countermodels and local proof repairs retain their candidate/no-priority status. A unit marked “none” in its result column develops a definition, primary argument, example, or unresolved question rather than inventing a named theorem.

The recommended order is figures F01–F05; workshops W01–W15; morphisms M01–M07. R01 is the finite-realization comparison, written by the same reader who checked de Silva. The root-owned foundational workshop block follows the figures section and precedes W01–W15. The finite interval construction appears before its completion/classification theorems; the final correspondence definition appears before current categorical comparisons. Within each unit the reader first receives the mathematical object and claim, then the proof mechanism, then the worked calculation and its exact limitation.

The root’s first-section adequacy audit passed on 4 December 2026; its independent report is in audit/FIRST_SECTION_AUDIT_forms.md. General POST drafting now follows this plan. Formalization reports are not kernel checks by this run, and a publisher abstract used for an exclusion is not treated as a proof reading.

## F01. Least carriers, residuals, and incidence subfigures

Section: `sec:figures`.

IDEAS: forms-I01;forms-I02.

RESULTS: FORMS:deSilva:2.4.10.

**Reader-facing mathematical task.** Define a figure by its retained subsets, nonempty residual pieces, and least containing stratum. Prove the exact correspondence with the finite carrier map to its incidence poset; characterize incidence subfigures as lower families.

**Proof and explanation plan.** For each point choose its least carrier, prove X_p=m⁻¹(↓p), and identify the residual as m⁻¹(p). Show that taking a lower family retains every lower face. Separate finite intersection coverage from any infinite version; the latter needs an actual least-carrier hypothesis.

**Worked calculation.** On L={a,b,c} use strata {a}, {a,b}, L. Compute all three residuals, the map m, all lower subfigures, and the four raw subcollections that fail incidence closure. Then use an exhausted top stratum to exhibit an empty residual.

**Assumptions, status, and limitation.** De Silva permits empty residuals; the primary retained-stratum convention does not. Do not equate an arbitrary indexed family, an admissible figure, and its incidence-closed subfigure lattice.

**Exact source route.** 156-5/002–009; READING/156-5.md, initial ranges; de Silva Propositions 2.4.9–2.4.10; FIELD_forms_realization_current.md §2.

## F02. Compatible gluing and the failure of global connectedness

Section: `sec:figures`.

IDEAS: forms-I03;forms-I04.

RESULTS: E:RESEARCH_SA21:SA21-B-C4-false.

**Reader-facing mathematical task.** State the conditions under which two figures glue, then explain why the full model is not globally connected under the proposed incidence axiom C4. Give the component classification, not just the first counterexample.

**Proof and explanation plan.** Check least carriers and residual coverage in the glued family. For C4 isolate the elementary top figure and the pairs attached to a co-singleton; prove the remaining figures are linked when at least two unused points supply a bridge. Treat the two-point ground set separately.

**Worked calculation.** Glue two closed intervals along their common endpoint and list the resulting strata. Independently enumerate the five elementary figures on a two-point set and exhibit components of sizes 1,2,2; on three points draw the bridge requiring two unused points.

**Assumptions, status, and limitation.** Bounded joins are not unrestricted unions. The primary C4 proposal is refuted; the recovered SA21 classification supplies the replacement. Do not infer a product decomposition from the false connectedness assertion.

**Exact source route.** 156-5/010–015; SA21 axioms Theorem 3.1 and Corollary 3.2, source lines 1465–1569; SUPPORTS_reconstruction.md §16; Hua Part 28 lines 183–270.

## F03. Refinement, restriction, and common refinement

Section: `sec:figures`.

IDEAS: forms-I05;forms-I06;forms-I07;forms-I72;forms-I73.

RESULTS: none.

**Reader-facing mathematical task.** Compute powerset and regular-open support prototypes and distinguish memberwise geometry from familywise finiteness. Separate incidence inclusion from refinement, define the carrier map of a refinement, and prove how restriction deletes strata whose residuals disappear. Explain jointly labelled common refinements with the correct factorization direction.

**Proof and explanation plan.** Track a refined point through its unique coarse carrier. For restriction, compute surviving residuals before deciding which strata remain. For two subdivisions, use pairs of coarse labels and verify the induced lower relations and carrier factorizations explicitly.

**Worked calculation.** Subdivide a closed interval at one point; list both incidence orders. Pull the figure back to one endpoint and then to both endpoints, showing how an elementary interval becomes either one point or two components. Combine two different breakpoint subdivisions and calculate both carrier fibres.

**Assumptions, status, and limitation.** A pullback need not preserve elementary type even when its support is nonempty. The corrected direction at 156-5/026 must be stated algebraically; the English page is absent and the French reading remains the source.

**Exact source route.** 156-5/016–031; READING/156-5.md corresponding ranges and flags; compare 156-8/055–059 and 156-9/130–132 without duplicating their full later discussion.

## F04. Alexandrov topology and extension from a closed part

Section: `sec:figures`.

IDEAS: forms-I08;forms-I09;forms-I10.

RESULTS: none.

**Reader-facing mathematical task.** Translate the figure into the closed-lower Alexandrov convention. State and prove the coarsest extension of a prescribed finer topology on a closed part, while distinguishing the stronger uniqueness claim that fails.

**Proof and explanation plan.** Compute closures as principal lower sets and show the reversal between refinement and inclusion of specialization relations. Construct the least admissible extension relation and prove its universal property. Test the literal closure formula and the weaker finality conditions against the small counterexample.

**Worked calculation.** Use a,c below b on three points. Separate a and c on the closed part, list all admissible extension orders, compute the closure of b in the coarsest extension and in the extension with c isolated, and order the choices.

**Assumptions, status, and limitation.** State which equivalence of topological presentations forgets empty labels. A coarsest extension is not the same as a unique extension under weaker restriction/finality conditions. Root’s separate SA21 uniqueness anchor should be cross-referenced rather than silently assumed.

**Exact source route.** 156-5/032–046; READING/156-5.md; Hua Part 28 lines 183–270; de Silva Proposition 3.1.1 for the topology convention; root-owned SA21 extension records.

## F05. The homotopy passage and its missing fibre hypothesis

Section: `sec:figures`.

IDEAS: forms-I11;forms-I70.

RESULTS: FORMS:deSilva:4.2.1;FORMS:deSilva:6.1.1.

**Reader-facing mathematical task.** Explain how a finite carrier system becomes a CL realization after adding link cofibrancy and contractible pieces. State the carrier extension theorem, uniqueness up to carried homotopy, and the lower-fibre form of finite Quillen A.

**Proof and explanation plan.** Prove the elementary extension lemma by contraction and the homotopy extension property. Add minimal missing indices, using separation to identify the attaching link. Use a product interval for uniqueness. Push a CL realization along an order map and identify its new pieces with realizations of the lower fibres.

**Worked calculation.** Build the order complex of the three-stratum chain. Compute lower links and cone pieces. Give a carrier map whose comma fibres each have a terminal element, write their contractions, and contrast a map with a two-point discrete fibre.

**Assumptions, status, and limitation.** Finiteness, cofibrations, contractible pieces, and the direction of the fibre are actual hypotheses. Nonempty fibres alone are insufficient. Attribute Quillen A classically and the recent CL proof organization to de Silva; make no novelty claim.

**Exact source route.** 156-5/047–049; de Silva Theorems 4.2.1, 5.1.3, 6.1.1–6.1.2; FIELD_forms_realization_current.md §§3–4.

## R01. Finite tame covers and the opposite nerve

Section: `sec:forms-realization`.

IDEAS: forms-I70.

RESULTS: FORMS:deSilva:7.3.1.

**Reader-facing mathematical task.** Explain why a finite good cover in a closed tame class makes its union a CL realization of the opposite nerve.

**Proof and explanation plan.** Assign a point the full set of cover members containing it. Verify this is least in the opposite order, identify the carrier pieces as intersections, and use the tame cofibration and contractibility assumptions. State the naturality map with its cover labels.

**Worked calculation.** For three closed arcs forming a good cover of a circle, calculate the nonempty intersection labels and the cycle nerve; identify each carrier label and check that triple intersection is empty.

**Assumptions, status, and limitation.** This is a comparison written by the reader of the source, not a second primary-reading line. Retain finite cover, closed-set, and cofibration assumptions; do not extend to an arbitrary infinite singleton cover.

**Exact source route.** de Silva Theorems 7.3.1–7.3.2; FIELD_forms_realization_current.md §5; 156-5 least-carrier and homotopy passages supply the primary point of comparison.

## W01. Three relations and the evolving axiom lists

Section: `sec:workshops`.

IDEAS: forms-I12;forms-I13;forms-I14;forms-I16.

RESULTS: none.

**Reader-facing mathematical task.** Introduce incidence, full refinement, primitive internal disjointness, and the derived open refinement with their exact types. Present the strong common-parent axiom, its later comparable-pair weakening, and the conditions needed for local reconstruction.

**Proof and explanation plan.** Prove least-carrier composition and the terminal-factor property under the strong list. Check the five-object countermodel to the shortened local list by writing every relation. Check the three-object common-parent example separating strong Mag4 from Mag4′. Keep the two locus axioms distinct.

**Worked calculation.** Work first with a segment, its endpoints, and an interior subsegment. Then give the finite matrices for p,q,z,u,t showing pρu and uρt but not pρt. For a,b<c with identity open relation verify the weakened clause and show the missing a⊥b requirement.

**Assumptions, status, and limitation.** Axiom names change through the manuscript. Match formulas before importing a theorem or the earlier At13 witness. The omitted transitivity and missing locus nonemptiness are mathematical gaps, not automatically transcription slips.

**Exact source route.** 156-8/002–017,024–033; READING/156-8.md local reconstruction and weak Mag4 comparisons; exact recovered SA21 local axioms; root 156-6/082–086 for the later witness comparison.

## W02. External shadows, indexed figures, and pullback

Section: `sec:workshops`.

IDEAS: forms-I17;forms-I18;forms-I19;forms-I20;forms-I22.

RESULTS: E:RESEARCH_SA21:SA21-A20.

**Reader-facing mathematical task.** Separate prefigures, incidence-closed figures, indexed presentations, and external shadow representations. State exactly when an indexed family presents a figure and why faithful shadow data need not be fully faithful.

**Proof and explanation plan.** Derive the monotonicity, nonempty-residual, and local-coverage requirements. Check external disjointness preservation separately from reflection of compatibility. Compute pullback by surviving residuals, and isolate the absent witness that blocks full faithfulness.

**Worked calculation.** Use two discrete objects with no primitive disjointness but disjoint singleton shadows. Use the shadows {p}⊂{p,q} to show a faithful order embedding without a q-locus. Duplicate a label to produce an empty residual, and pull an interval back to its two endpoints.

**Assumptions, status, and limitation.** Do not identify a shadow inclusion with an incidence relation unless the model reflects it. Geometric support may remain nonempty while the top elementary object disappears. Compare the intrinsic faithful condition in W05 separately.

**Exact source route.** 156-8/034–073; SA21-A20, Theorem/Counterexample 1.22; READING/156-8.md; 156-9/130–132 provides the later continuation.

## W03. When figures are configurations

Section: `sec:workshops`.

IDEAS: forms-I15.

RESULTS: E:RESEARCH_SA21:SA21-B-M3;V:SUPPORTS:prop-forms-events;FORMS:Winskel:2.8-2.10.

**Reader-facing mathematical task.** State the finite configuration representation with distributive principal ideals, finite generation, and the compatibility rule. Explain the difference between equality-irreducibility and bounded-join primality.

**Proof and explanation plan.** Use distributivity to write m=(m∧G)∨(m∧H), obtaining primality. Prove deployment sends bounded joins to unions, then build each finite lower clique by successive compatible joins. Recover distributivity from the downset representation. Relate finite configurations to compact elements of Winskel’s full configuration domain.

**Worked calculation.** Compute deployments in M3 and show that joining two atoms introduces the third. Compare the volume’s order 0<d<a,b,c<1 and its missing clique {d,a,b}. Reconstruct a small prime event structure and list all its finite configurations.

**Assumptions, status, and limitation.** Compatibility is common upper bound; conflict is its failure. Primitive internal disjointness is a different relation. The figure poset need not itself contain all directed unions; the all-configuration domain is a completion.

**Exact source route.** 156-8/018–023; root 156-4/054–060; SA21-B-M3; supports Proposition 6.1; Winskel Definitions 2.1–2.9 and Theorems 2.8,2.10; FIELD_forms_events_adjointable.md §1.

## W04. Polar closure, spatios, and global lattice tests

Section: `sec:workshops`.

IDEAS: forms-I23;forms-I41;forms-I43.

RESULTS: E:RESEARCH_SA21:SA21-A01;E:RESEARCH_SA21:SA21-A02;E:RESEARCH_SA21:SA21-A03;E:RESEARCH_SA21:SA21-A04;E:RESEARCH_SA21:SA21-A21;E:RESEARCH_SA21:SA21-A25;FORMS:JencaCorrection:1.

**Reader-facing mathematical task.** Construct the complete ortholattice of polar-closed supports, identify spatios with that lattice structure, and distinguish removing a radical from identifying redundant points. State the Dacey basis test and the singleton-closure test for Booleanity.

**Proof and explanation plan.** Prove triple polarity, closure, intersection meets, closure-of-union joins, and the complement identities. Reconstruct the order from orthogonality in a complete ortholattice. Prove the trace criterion for a dense generating orthosubspace. Derive the basis and pairwise tests in the precise SA21 formulations; present cographs only as a sufficient class.

**Worked calculation.** Enumerate all polars for a four-vertex path, an edgeless two-point graph, and a complete orthogonality graph. Compute their singleton closures, bases, and failed or valid orthomodular identities. Give the five-vertex Boolean comparability example that refutes the converse cograph criterion.

**Assumptions, status, and limitation.** Every orthoset gives an ortholattice, not automatically an orthomodular or Boolean lattice. A radical/null convention changes the bottom subset but not the intended reduced support algebra. Dense presentations require the stated polar-generation test.

**Exact source route.** 156-8/074–081; 156-9/051–060,076–088; SA21-A01–A04,A21,A25; SUPPORTS_reconstruction.md §§1,17; Jenča 2022 Theorem 3.3.

## W05. Locus restriction, regular opens, and faithfulness

Section: `sec:workshops`.

IDEAS: forms-I24.

RESULTS: E:RESEARCH_SA21:SA21-A12;E:RESEARCH_SA21:SA21-A13;E:RESEARCH_SA21:SA21-A14;E:RESEARCH_SA21:SA21-A14a;E:RESEARCH_SA21:SA21-A15.

**Reader-facing mathematical task.** State the exact restriction-to-loci theorem, the criterion for an atomic singleton support, and the regular-open realization under intrinsic faithfulness. Separate these from external shadow faithfulness and the mere presence of nondisjoint loci.

**Proof and explanation plan.** Use MagL2 to replace each polar test by locus tests. Translate polar closure into interior-of-closure in the associated Alexandrov topology. Show atomicity is the absence of a strictly smaller nonzero singleton closure, equivalently the precise neighborhood condition. Check the faithfulness criterion with distinct atomic locus supports.

**Worked calculation.** Calculate all Alexandrov open sets and regular opens for a short incidence chain. Compare an antichain, a dense order with no isolated points, and an order with isolated and nonisolated points; compute which point-symbol supports are atoms.

**Assumptions, status, and limitation.** The external two-shadow example from W02 remains a counterexample to an unqualified faithfulness equivalence. The atom criterion uses the exact direction of inclusion of orthogonality neighborhoods. The 156-7 all-family complement-exactness deduction is owned by v3 and should be cross-referenced once.

**Exact source route.** 156-8/082–089; SA21-A12–A15 and A14a; Hua Part 28 interval point-support passage; new_findings/1567_080_support_comparison.md for the separately assigned weaker hypothesis.

## W06. Classes of workshops and typed spatial reconstruction

Section: `sec:workshops`.

IDEAS: forms-I33;forms-I37;forms-I39;forms-I40.

RESULTS: E:RESEARCH_SA21:SA21-A23.

**Reader-facing mathematical task.** Explain the programme of tame, spatial, and Boolean classes and the name change at scan 038. State spatial reconstruction only for the target retaining nonzero orthogonal labels, incidence order, and unique carriers. Treat sums, products, and co-supports as constructions whose closure conditions must be checked.

**Proof and explanation plan.** Construct the ordered deployment object and recover incidence and carrier maps from it. Identify exactly which step fails after forgetting the order or residual condition. For a sum or product, verify closure under carriers rather than inferring the workshop from a product of figure sets.

**Worked calculation.** Take two disjoint intervals and their sum; compare the figure sets and support lattices. Give two different ordered deployments with the same unlabelled shadow family and calculate the incidence information lost by forgetting the labels.

**Assumptions, status, and limitation.** The opening class diagram is a programme, not an already proved equivalence theorem. The words magasin and atelier swap roles; retain a notation table tied to formulas. Spatial reconstruction does not follow from the untyped set of support labels.

**Exact source route.** 156-9/002–004,029–033,038–050; SA21-A23, Theorem 1.25; READING/156-9.md spatial reconstruction ranges.

## W07. The point-and-interval workshop of an order

Section: `sec:workshops`.

IDEAS: forms-I25;forms-I27;forms-I28;forms-I31;forms-I34;forms-I35;forms-I36.

RESULTS: E:RESEARCH_SA21:SA21-A05;E:RESEARCH_SA21:SA21-A05a;E:RESEARCH_SA21:SA21-A14a.

**Reader-facing mathematical task.** Define point and open-interval symbols, their incidence, full/open refinement, and positional disjointness. Prove the strong workshop assertions for every poset, then identify the extra order hypotheses for faithfulness and divisibility. Extend the notation carefully to rays and end markers.

**Proof and explanation plan.** Check each relation directly against endpoints; prove carrier existence by endpoint comparison. Classify finite positional chains, endpoint closure, and the five vertex types. Recompute the canceled V-poset polar calculation and isolate the part that actually survives. For rays, prove assertions only with their stated endpoint assumptions.

**Worked calculation.** Write full relation tables for a three-point chain and for a,c<b. Compute {p_a}⊥={p_b,i_ab}, its double polar, and the support of i_ab. Remove an internal point and an outer endpoint, then compute Ψ, Δ, boundary, and lacuna. Give a connected order without global extrema that still has a finite lower ray.

**Assumptions, status, and limitation.** Do not impose a total order merely to define the workshop. Faithfulness, atomic point supports, and divisibility require different conditions. Internal and outer boundary conventions differ between the source ranges; show both rather than merging their formulas.

**Exact source route.** 156-8/090–110,119–127; 156-9/005–028; SA21 interval_axioms.tex and interval_atoms.tex, SA21-A05,A05a,A14a; Hua Part 28 lines 440–end.

## W08. Finite flags and the limit of local Booleanity

Section: `sec:workshops`.

IDEAS: forms-I26;forms-I29.

RESULTS: V:SUPPORTS:prop-forms-flags;E:RESEARCH_SA21:SA21-A09;E:RESEARCH_SA21:SA21-A10.

**Reader-facing mathematical task.** Prove that finite positional interval prefigures have the stated Boolean support calculus for all their subfamilies. Explain how adjacent interval composition works at the polar level and why the infinite extension is false.

**Proof and explanation plan.** Order the finite endpoint list, separate elementary cells, and compute the polar of each omitted portion. Show each subfamily and complementary subfamily give the required support decomposition. Prove the three-piece composition identity by equal polars. Identify the finite step that fails for an infinite prefigure.

**Worked calculation.** List the 2^(n−1) full flag choices for n=3, with all supports and components. Compare {i_ab,p_b,i_bc} with i_ac. Work through the SA21 infinite counterexample completely, showing a maximal family whose support omits the required limiting contribution.

**Assumptions, status, and limitation.** Do not transfer finite Supp1 to arbitrary infinite figures. The all-poset polar identity and the simpler geometric classification have different hypotheses; the latter uses H where the former does not.

**Exact source route.** 156-8/097–102,111–115; supports Proposition 5.1; SA21-A09–A10; SUPPORTS_reconstruction.md §8.

## W09. Split orders, completion, and the chain-finite classification

Section: `sec:workshops`.

IDEAS: forms-I62;forms-I63;forms-I64.

RESULTS: V:SUPPORTS:thm-forms-completion;V:SUPPORTS:thm-forms-class;V:SUPPORTS:lem-forms-trace;V:SUPPORTS:cor-forms-kcomplete;E:RESEARCH_SA21:SA21-A06;E:RESEARCH_SA21:SA21-A26;E:RESEARCH_SA21:SA21-A27a;E:RESEARCH_SA21:SA21-A27.

**Reader-facing mathematical task.** State the split-order identification, the MacNeille completion of Kalmbach’s even-chain orthoposet, the chain-finite conditional-lattice characterization of orthomodularity, and the separate active-core criterion for Booleanity.

**Proof and explanation plan.** Represent each point as the adjacent split quotient and each interval as the corresponding longer quotient. Decompose an arbitrary quotient into at most three distinguished pieces, proving trace and extension preserve polars. Establish join/meet density for the Kalmbach embedding. For chain-finite sufficiency, complete the endpoint blocks without infinite chains; for necessity, build the missing-join Dacey obstruction. Prove K(L) completeness exactly when every chain is finite.

**Worked calculation.** Compute S(L) for a three-point chain and a V-poset. List the even-chain elements for a small bounded lattice. Use an infinite bounded height-two lattice to distinguish chain-finite from finite and refute the overly strong finite-cardinality completeness sentence.

**Assumptions, status, and limitation.** Conditional lattice means joins/meets for bounded pairs; arbitrary pairs need not be bounded. Keep the point-free quotient logic separate from full point-and-interval supports. Credit Harding–Kornell Proposition 3.13 for the earlier positive chain-finite completion direction.

**Exact source route.** supports Theorems 1.2–1.3, Lemma 4.1, Corollary 4.2; SA21-A06,A26–A27a; Harding–Kornell 2024 Proposition 3.13; SUPPORTS_reconstruction.md §§2,5–6.

## W10. Infinite endpoints, punctures, and principal blocks

Section: `sec:workshops`.

IDEAS: forms-I65;forms-I66.

RESULTS: V:SUPPORTS:thm-forms-puncture;V:SUPPORTS:lem-forms-delete;V:SUPPORTS:cor-forms-harding;V:SUPPORTS:prop-forms-block;E:RESEARCH_SA21:SA21-A28.

**Reader-facing mathematical task.** Explain how dense endpoint approximation can preserve interval logic while deleting a join. State the countable puncture theorem, the exact deletion hypothesis, Harding’s separation criterion, and the corrected principal-block spanning assertion.

**Proof and explanation plan.** Prove tests against a removed endpoint can be replaced by tests from surviving approximants on both sides. Compute the missing join in D×D minus the origin and use the complete product lattice to obtain orthomodularity. Derive the infinite bounded-lattice criterion through the split order and Harding. For arbitrary bases in a lattice block, use endpoint cuts instead of a finite enumeration.

**Worked calculation.** Write D={0}∪{±1/n}, exhibit two elements whose join would be the deleted origin, and trace the quotient tests approaching it. Compute the countable ladder obstruction. On two disjoint two-element chains, show why an unbounded quotient block is not closed; contrast a bounded nonlattice block whose maximal family fails to span.

**Assumptions, status, and limitation.** Both one-sided approximation conditions matter. Jenča v1 Corollary 4.5 needs boundedness, while its Lemma 4.6 has a separate arbitrary-basis problem. State the corrected scopes without claiming that every later version repeats the v1 error.

**Exact source route.** supports Theorem 1.1, Lemma 3.1, Corollary 1.4, Proposition 4.4; Harding 1991 Proposition 2.1 pp. 96–97; Jenča 2022 v1 Corollary 4.5/Lemma 4.6; SA21-A28; SUPPORTS_reconstruction.md §§3–4,7.

## W11. Local Boolean calculus versus global orthomodularity

Section: `sec:workshops`.

IDEAS: forms-I50;forms-I52.

RESULTS: E:RESEARCH_SA21:SA21-A08;E:RESEARCH_SA21:SA21-A16;E:RESEARCH_SA21:SA21-A17;E:RESEARCH_SA21:SA21-A18;E:RESEARCH_SA21:SA21-A19;FORMS:HJL:2.5.

**Reader-facing mathematical task.** State both splitting identities for a comparable pair to lie in one Boolean subalgebra. Distinguish the clique two-neighborhood condition, the full figure support condition with incidence coverage, and Supp1 for every spatial figure, which is equivalent to global orthomodularity.

**Proof and explanation plan.** Build the three possibly nonzero Boolean pieces from a comparable pair and prove both identities are necessary and sufficient. Translate the support operations into the two-neighborhood witness condition. Encode an arbitrary comparable pair by a two-stratum spatial figure for the global converse. Verify the hexagon and five-cycle counterexamples against the exact old and new axiom lists.

**Worked calculation.** For a small Boolean algebra compute the three pieces explicitly and identify the fourth region as zero. Then use the four-vertex path and five-cycle to enumerate closed sets and demonstrate the failed relative complement. Compare with the square workshop, whose actual figures satisfy local conditions despite a globally nonorthomodular lattice.

**Assumptions, status, and limitation.** One splitting identity is insufficient in a general ortholattice. Universal quantification over spatial figures is stronger than over the actual figures of a fixed workshop. No old axiom label is transferred to a later list without matching its formula.

**Exact source route.** 156-9/109,111,115–117; SA21-A08,A16–A19; HJL comparable-pair lemma only; READING/156-9.md; SUPPORTS_reconstruction.md §17.

## W12. Three explicit nonorthomodular calculations and the flag gap

Section: `sec:workshops`.

IDEAS: forms-I51;forms-I53.

RESULTS: V:SUPPORTS:ex-forms-square;V:SUPPORTS:ex-forms-openparts;E:RESEARCH_SA21:SA21-A07;E:RESEARCH_SA21:SA21-A11;E:RESEARCH_SA21:SA21-A24;FORMS:primary:1569-120.

**Reader-facing mathematical task.** Compute the square interval supports, reconstruct the ten-element diagram, and distinguish the older eight-stratum open-support model. Use these calculations to explain the failed simplification of the flag commensurability criterion.

**Proof and explanation plan.** Enumerate polar-closed sets and identify an actual orthomodular-law failure in each relevant model. For the ten-element order, give the eight Boolean-block unions plus the two extra elements and verify joins/complements. Compute the flag residual family and show that its admissibility alone does not force both adjacent splitting identities.

**Worked calculation.** List the twenty square supports and compare its trivial point-free quotient logic. For the ten-element lattice, calculate a′<a with a∧C(a′)=0 and the resulting zero residual. In the older eight-stratum model, calculate separately the failed meet and relative-complement expressions.

**Assumptions, status, and limitation.** Do not call every nonorthomodular diagram the hexagon. The old model uses a different polarity on whole figures; replacing it by primitive internal disjointness changes the statement. A zero residual can satisfy admissibility while hiding the missing Boolean splitting.

**Exact source route.** 156-9/113,118–122; supports Example 4.3 and Example 5.2; SA21-A07,A11,A24; new finding FORMS:primary:1569-120; SUPPORTS_reconstruction.md §§8–9,17.

## W13. Constructibility, compactology, and unresolved refinement

Section: `sec:workshops`.

IDEAS: forms-I30;forms-I38;forms-I54;forms-I55.

RESULTS: none.

**Reader-facing mathematical task.** Present constructible supports, finite lower ideals over refinement, moderation, saturation, and the requested transitivity of figure refinement as a research programme with explicit proved and unproved boundaries.

**Proof and explanation plan.** Define each proposed class before comparing it with the complete polar lattice. Explain which finite unions/intersections are available and why completeness alone does not imply constructibility or a least closed envelope. At scan 123, state the exact dependence on commensurability and record the older counterexample locator without pretending its missing proof has been recovered.

**Worked calculation.** In a dense interval compare finite unions of cell supports with an arbitrary subset of singleton shadows. Compute the finite lower ideals generated by two refinements. Formulate the least-envelope question on that example and show which operation leaves the constructible class.

**Assumptions, status, and limitation.** The secondary index item MP-SA21-116 records an older 18-element nontransitivity model, but its exact argument was not recovered in this run. Keep that limitation visible and do not manufacture a worked counterexample from its title. The complete support lattice is not automatically a compactology or a moderation theorem.

**Exact source route.** 156-8/116–118; 156-9/034–037,123–128; READING/156-9.md constructibility and unresolved older-model comparison; source recovery inventory.

## W14. Subdivision tests and the missing witness

Section: `sec:workshops`.

IDEAS: forms-I56;forms-I60.

RESULTS: FORMS:primary:1569-139.

**Reader-facing mathematical task.** Under the exact joint Boolean hypotheses, prove fibrewise support coverage equivalent to equality of total supports. Separate this from the later locus and incidence-maximality tests, and explain the role of the earlier At13 witness condition.

**Proof and explanation plan.** Decompose the two figure supports in their common Boolean algebra and compare each carrier fibre. Then verify every relation and axiom in the four-object candidate model before computing its polars and maximal refinements. Show precisely how older At13 supplies the absent locus witness in the repaired implication.

**Worked calculation.** Use M={P,Q,R,X}, open P<X and R<X, primitive P⊥Q only. List the six figures and four closed supports; compute |R|=|X|=top, the maximal refinement {P} below {X}, and its strictly smaller support. Identify the external witness Q and the absence of a disjoint open locus in X.

**Assumptions, status, and limitation.** The countermodel remains a candidate finding pending independent review; an older three-stratum failure was already recorded. Do not claim priority or contradiction with the concrete definable-cell theorem. Distinguish primitive disjointness, compatibility, refinement, and supports throughout.

**Exact source route.** 156-9/130–132,138–139; new_findings/1569_subdivision_countermodel.md and its certificate; root 156-6/082–086 and At13; old MP-SA21-123 history.

## W15. Regular cells, powerset supports, and definable refinement

Section: `sec:workshops`.

IDEAS: forms-I32;forms-I69.

RESULTS: V:SUPPORTS:prop-forms-cells;V:SUPPORTS:ex-forms-torus;V:SUPPORTS:rem-forms-powerset;V:SUPPORTS:prop-forms-cellrefine;FORMS:Bjorner:3.1.

**Reader-facing mathematical task.** State the signed regular-cell realization theorem with spherical lower intervals, then contrast it with finite definable frontier-cell partitions and the simpler powerset-support model.

**Proof and explanation plan.** Attach regular cells using Björner’s lower spheres; orient them by the prescribed fundamental boundary cycle. Prove singleton shadows force the full powerset support lattice. For definable subdivisions, retain outside cells when extending over a closed part and apply compatible triangulation to obtain finite common refinement.

**Worked calculation.** Compute edge endpoint signs and triangle cancellation. Give the 9-vertex, 27-edge, 18-triangle torus obstruction to a formal three-cell. Refine a closed interval at two independent breakpoint sets and compute the coarsest extension over a closed subinterval. Include a definable cell whose closure is not a regular ball.

**Assumptions, status, and limitation.** Signed diamonds alone do not imply a sphere. Definable cells need not have ball closures. Closed-union and frontier assumptions are used in coarsest extension. The original Björner proof was read here; Coste’s original proof was read by root, with the conic face-compatibility step recorded there.

**Exact source route.** 156-8/004–006 for oriented maquettes; 156-5/016–031 and 156-8/024–028 for refinement/polyhedral comparisons; 156-9/124–128 for the tame agenda; supports Propositions 6.2,6.5, Example 6.3, Remark 6.4; Björner Proposition 3.1; Coste Theorem 4.4; FIELD_forms_realization_current.md §1.

## M01. Maps on strata and extension to figures

Section: `sec:workshop-morphisms`.

IDEAS: forms-I21.

RESULTS: none.

**Reader-facing mathematical task.** State the compatibility and carrier preservation conditions under which an elementary-object map extends to figures. Explain why an arbitrary monotone map need not supply that extension.

**Proof and explanation plan.** Apply the proposed map to all constituents of a figure and check that they have a common target figure. Prove incidence closure and the carrier identities under the added conditions. Show the failure before imposing them.

**Worked calculation.** Choose two compatible source strata whose chosen target images are incompatible. Compute the image family and show that no target figure contains it; repair the map by changing one target or imposing the exact compatibility condition.

**Assumptions, status, and limitation.** Order preservation, disjointness preservation, compatibility preservation, and support descent are separate properties. Keep this elementary extension theorem distinct from the later saturated-correspondence theorem.

**Exact source route.** 156-8/036–038,041,060–067; READING/156-8.md comorphism and restricted homomorphism ranges; later 156-9/061–075 comparison.

## M02. Why a disjointness map need not descend to supports

Section: `sec:workshop-morphisms`.

IDEAS: forms-I42.

RESULTS: none.

**Reader-facing mathematical task.** Reconstruct the failed successive attempts to define a support map from a point or stratum map, then state the closed-inverse-test and singleton-closure consistency requirements that repair descent.

**Proof and explanation plan.** For a proposed image operation, compare two generating subsets with the same polar closure. Identify when their image closures differ. Derive the closed inverse-test condition by testing against every target point; distinguish sufficient adjointability from the more general final relation conditions.

**Worked calculation.** Give a finite map preserving the displayed disjointness pairs but sending equal source singleton supports to unequal target supports. List the offending inverse orthogonal set and show it is not closed.

**Assumptions, status, and limitation.** The earlier failed formulas are part of the mathematical development, not alternative accepted definitions. A pointwise map can preserve disjointness yet fail the closure equation needed for a support map.

**Exact source route.** 156-9/061–075; READING/156-9.md successive descent attempts; SA21 support correspondence lemmas; Paseka–Vetterlein Lemma 3.5 as the later comparison in M07.

## M03. Final saturated correspondences and the dagger

Section: `sec:workshop-morphisms`.

IDEAS: forms-I44.

RESULTS: E:RESEARCH_SA21:SA21-A22.

**Reader-facing mathematical task.** State the equivalence between the final saturated correspondences and complete join maps of support lattices, with closed rows, closed columns, the correct cograph convention, and dagger C f^r C.

**Proof and explanation plan.** Construct the complete join map from a saturated relation and recover the relation from its singleton tests. Prove the two constructions inverse. Derive the right adjoint from the inverse polar tests and obtain the dagger by conjugating with complements. Verify composition through the induced join maps.

**Worked calculation.** For small Boolean powersets, write a relation matrix, calculate the induced direct-image join map, its right adjoint, its dagger, and the closed cograph rows. Compute the composite with a second relation and verify the variance.

**Assumptions, status, and limitation.** A closed cograph is not the graph of a function. Closedness of all fibres alone does not identify it with a polar-closed set for the OR-product relation. Use only the final two-sided conditions, not the abandoned earlier definition.

**Exact source route.** 156-9/089–100; SA21-A22 Theorem 1.24; SUPPORTS_reconstruction.md §13; Hua Part 28 scoped correspondence statement.

## M04. Correspondence lattices, products, and restricted spans

Section: `sec:workshop-morphisms`.

IDEAS: forms-I45;forms-I46;forms-I47;forms-I67.

RESULTS: V:SUPPORTS:prop-forms-corresp;V:SUPPORTS:cor-forms-span.

**Reader-facing mathematical task.** Show that complete join maps form a complete lattice while its meet and orthocomplement behavior differ from naive pointwise formulas. Compare the closed-row/column lattice with the OR-product support lattice and state the rectangular count and span obstruction.

**Proof and explanation plan.** Derive the atom and coatom classification for Sup(M_n,M_m), including the matching terms. Reproduce Pinzón’s square-factor count and separate its prior 234 from the volume’s rectangular formula. Use unequal atom/coatom counts to rule out orthocomplementation; compare with Ischi’s earlier qualitative theorem under weak connectedness. Prove complement-preserving legs restrict span factorizations.

**Worked calculation.** For n=m=4 compute 1+20+4+209=234 maps, 40 atoms, and 16 coatoms; separately enumerate the 114 OR-product supports. Give an explicit complete join map failing the restricted span factorization and compute why the required dagger-preservation identities would force an isomorphism.

**Assumptions, status, and limitation.** Do not attribute the number 234 as a new volume discovery. The OR-product and closed-fibre product have different definitions. The span obstruction concerns legs preserving arbitrary joins and complement, not all conceivable relational factorizations.

**Exact source route.** 156-9/101–104; supports Proposition 7.1 and Corollary 7.2; Pinzón et al. Theorem 1; Ischi Theorem 4.9; SUPPORTS_reconstruction.md §§14–15; FIELD_forms_classical_current.md.

## M05. Boolean map laws and two-sided complement preservation

Section: `sec:workshop-morphisms`.

IDEAS: forms-I48;forms-I49.

RESULTS: V:SUPPORTS:cor-forms-span.

**Reader-facing mathematical task.** Classify the Boolean-powerset specializations of the different map laws by relations, partial functions, total functions, and disjoint nonempty rows. Prove that complement preservation by both a map and its dagger forces an isomorphism.

**Proof and explanation plan.** Translate each lattice law into a statement about the relation rows and columns. Compute top preservation, disjointness, and complement preservation independently. Use the adjoint equations and both complement laws to derive inverse composites.

**Worked calculation.** Take a relation on two- and three-point sets and vary one row from empty to singleton to a two-point set, recording which laws change. Reproduce the O6 example preserving orthogonality and top but failing complement.

**Assumptions, status, and limitation.** Top preservation plus orthogonality preservation is weaker than complement preservation outside the Boolean case. Do not promote one-sided complement preservation to invertibility.

**Exact source route.** 156-9/105–108; supports Corollary 7.2 and its preceding argument; Hua Part 28 final correspondence passage.

## M06. Partial maps, null objects, kernels, and excision

Section: `sec:workshop-morphisms`.

IDEAS: forms-I57;forms-I58;forms-I59;forms-I61.

RESULTS: none.

**Reader-facing mathematical task.** Explain the special relation encoding inverse image of a partial function, the pointed convention for a null object, and the limited kernel/excision conclusions actually proved. Present the canceled quotient-order proposal as a distinct lifting problem.

**Proof and explanation plan.** Type the partial inverse-image relation and compare it with a general workshop morphism. Check pointed incidence when adjoining zero. Prove the kernel is lower for the appropriate open relation, then exhibit why that need not make it polar closed. Carry out maquette excision explicitly; isolate the missing universal proof in a general workshop.

**Worked calculation.** Use a partial function undefined on one source point, calculate its relation and kernel, and form the pointed quotient in the maquette case. Give a kernel lower in the open relation but not closed under double polarity. Compare generated quotient order with the stronger requirement that every comparable pair lift.

**Assumptions, status, and limitation.** General universal excision remains unproved in these pages. A generated order does not automatically lift all comparable pairs. Do not insert a polar-closed kernel or a universal quotient without its missing hypotheses.

**Exact source route.** 156-9/133–137,140; READING/156-9.md null-object, kernel, excision, and canceled final-page ranges; related primary pullback at 130–132.

## M07. Current comparisons: bounded-lattice duality and adjointable points

Section: `sec:workshop-morphisms`.

IDEAS: forms-I68;forms-I71.

RESULTS: FORMS:Craig-Haviar:2.5-repair;FORMS:PasekaVetterlein:6.7;FORMS:PasekaVetterlein:6.9.

**Reader-facing mathematical task.** Compare the final correspondence calculus with Craig–Haviar’s compact relational duality for general bounded ortholattices and Paseka–Vetterlein’s category of adjointable point maps. State each result at its actual strength and explain its different data.

**Proof and explanation plan.** For Craig–Haviar, identify maximal disjoint filter–ideal pairs, the directed edge relation, and complement involution; supply the local separation repair to Lemma 2.5, while naming the imported general bounded-lattice representation. For adjointable maps, transfer polar tests, prove closure compatibility and the faithful dagger functor, then recover fullness only under atom-or-zero preservation in both directions.

**Worked calculation.** For M4 list its twelve ordered unequal atom-pair dual points, edge condition a≠d, and complement involution. Separately compute the B2→B4 top-to-top join map and show that it has a saturated relation but no point-map lift from one proper point to two orthogonal proper points.

**Assumptions, status, and limitation.** Craig–Haviar is refereed and published 27 November 2026; its local proof repair is not a refutation of its theorem or a new duality. Paseka–Vetterlein’s general functor is faithful and essentially surjective, not generally full. Neither source identifies arbitrary saturated relations with function graphs.

**Exact source route.** Craig–Haviar Lemma 2.5, Proposition 4.2, Theorems 4.3–4.4; new_findings/Craig_Haviar_Lemma_2_5_repair.md; Paseka–Vetterlein Proposition 2.4, Lemmas 3.5–3.7, Theorems 6.7,6.9; FIELD_forms_events_adjointable.md §2.
