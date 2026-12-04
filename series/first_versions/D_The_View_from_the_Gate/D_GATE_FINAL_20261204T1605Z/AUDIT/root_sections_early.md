# Independent audit of the root-authored sections and records

Reader: GPT-6 Astra Pro, `/root/read_early`. Date: 4 December 2026. A separate numerical effort setting is not exposed. The author of the sections reviewed here is `/root`; this is an independent section review within the same AI team, not human refereeing or a formal certificate.

## Outcome and exact scope

Sections02,08,09,10,23,24,25 and26 were read in full. The mathematical exposition passes after the corrections below. `root_rows_early.tsv` contains82 manually authored source-to-section comparisons:12 archive reading rows, one idea row,23 result rows,20 literature rows and26 field decisions. Each row says what was actually checked and identifies the mathematical evidence in the section.

The initial early archive records were themselves authored by this reader. Accordingly, the present independent review of root's prose is not presented as an independent review of those records' author. The separate row check of scans003–007/079–083,017–020/093–096 and ideasD-E01/D-E08/D-E09 is assigned to another reader. The12 later archive rows in this report were originally authored by the late reader and were independently compared here with both languages of the actual source pages. Scans050–058 and126–134 were all read in full for this check, including the neighbouring pages assigned elsewhere.

For newer source papers, the author and independent reviewer have different reading scopes. Root read all40pages of Luo–Watanabe, all24pages of the p-adic section preprint, and the complete two supplied finite-field/tangent sources. This independent audit read their exact statements and the proof passages enumerated below; it does not claim another complete reading of all four papers. In contrast, this reviewer independently read all25pages of van Hoften–Sempliner and all11pages of Milne's current report.

The first-section additions concerning CM Hodge, finite-field Tate, Hodge-standard positivity, RH/Dirichlet GRH and totally-real ERH were also compared to the actual main statements and to their proof locations. They retain the same claim, implication, certified-formal or imported-assumption standing as the mathematical chapters. They are concise pointers, not duplicate full statements.

## Corrections made in the mathematical text

1. **Correspondence convention in§23.** The text defines a correspondence fromX toY by pullback fromX and pushforward toY. With that convention, the graph of[i] acts as[i]_* rather than[i]^*. The corrected example uses the transpose graph for the displayed pullback matrix and explicitly identifies the graph's action as inverse pullback. The diagonal-class formula and its square-zero check agree with the orientation convention.
2. **Hodge-standard positivity.** Added the primitive range0≤2r≤d, retained the factor(-1)^r and corrected the Milne locator to3.6 and3.7–3.11. The source's suppressed sign was not copied into the exposition. Lieberman's name was corrected.
3. **Finite-field orientation.** The central extension is geometrically central; arithmetic still acts cyclotomically on its coefficient module. The explanation now separates full inertia order in the Heisenberg quotient from the root-gerbe normalization identifying a primitive Chern class, up to a common sign. This prevents a false inference that an arbitrary primitive element alone canonically fixes its scalar.
4. **Omitted-prime subgroup.** TheoremD begins with a nontrivial subgroup of an omitted-prime Sylow subgroup acting through inner automorphisms. The source does not require the entire Sylow subgroup at the initial stage. Both prose and RESULTS were corrected.
5. **Relative tangent cohomology.** The finite group-extension class maps to the Kummer Chern class in étaleH². An identification with continuous group cohomology requires the statedK(pi,1) and bounded Picard-torsion conditions. The exposition now distinguishes these assertions.
6. **Finite-extension tangent recognition.** The coefficient obtained after a finite Galois extension is fixed by Galois because its Kummer class is fixed and Kummer is injective. The vanishing of the fixed Tate module makesH¹restriction injective, so the original class is ordinary over the original field. These descent steps are now written explicitly.
7. **Leading coefficient.** The specialization statement now specifies positive contactz=a s^m(1+h),m>0. A base tangentτ yieldsκ(aτ^m), andm=1 realizes every ordinary class. This avoids conflating a point approaching the boundary with an arbitrary unmarked diagram.
8. **RH versions and evidence.** The original proof's21November certificate is distinguished from the shorter formalization released25November and AndrewSutherland's27November verification update. The corrected bibliography names the exact primary reports and their actual authors. No local Lean replay is claimed.
9. **Bibliography.** Stix's cuspidal-sections paper is inAdvanced Studies in Pure Mathematics63(2012),519–563, not the previously listedJPAA volume. Guralnick–Jaffe–Raskind–Wiegand isJournal of Algebra183(2)(1996),420–455; its1994 author preprint supplies the theorem numbering used. The publisher-deposited Crossref record confirms the latter metadata. Ribet's exactTheorem1.1 andCorollary1.2 locators replace the vague main-theorem reference.
10. **Current exclusion status.** Primary arXiv2609.27916v2 was withdrawn8October2026. Its unchanged original abstract was not mistaken for a current active preprint. The FIELD exclusion now records the withdrawal and the author's stated reassessment of the contribution.

All these changes have corresponding events in`RECORD_PARTS/early_audit_CHECK_EVENTS.tsv`. The independently requested archive-coverage additions in this reader's own§4/§5 were separately reviewed and passed by`/root/read_middle`; they are not counted as independent checks by their author.

## Primary proof comparisons

### Arithmetic curves and sections

The arithmetic sequence was compared withSGA1IX6.1–6.2, including its complete finite-descent/inverse-limit proof at printed195–196. ExposéX1.1–1.10, printed201–205, was also read: properness, geometric connectedness, and the failure of automatic left exactness in a family are explicit. The chapter's four-puncture example distinguishes the full arithmetic extension from its geometric free group and its cyclotomic abelianization. Killing cusp inertia means its closed normal closure; theS3quotient demonstrates that this kernel can be nonabelian.

Mochizuki's exactTheoremA and16.5 hypotheses agree with the chapter's open-Hom statement. The chapter uses a smooth geometrically connected source over a sub-p-adic field, a hyperbolic target, openness and geometric conjugacy. The explanatory proof architecture is consistent with the source and root's targeted reading; this reviewer does not claim to have re-read all103pages. A section's image need not be open, so the separate section conjecture is not derived by applying openHom to a point.

Stix'sProposition11, Lemmas13–14, Corollary15, Proposition16 andTheorem17 proofs, together withRemark18, were read at the primary author version'spp7–9. The completed Kummer packet, normalizer control and proper point-section hypothesis are retained. The corrected bibliography does not change those author-version theorem numbers.

For Luo–Watanabe, exact9.1–9.3 were checked together with the integral normalizer4.5–4.6, thegenus3graded coefficient step6.1, the completion classification6.6, moving-marking/generic passage7.1–7.2, the obstruction8.2 and extensions8.3–8.5, and the9.2normal-configuration argument. The new claim is not inferred solely from its rational weighted-completion classification. The PDF first page explicitly gives18October2026; this was verified rather than guessed from the identifier's number.

For the p-adic paper, the audit covered exact1.1–1.2; the lattice/collar and auxiliary-curve proofs5.1–5.2; the full completion argument;7.1–7.2 and the surjectivity/injectivity conclusion; and8.1–8.5. Fixed embeddings, a chosen sheet and the two successive root constructions remain visible. The global deduction retains the finite-cover-descent equality hypothesis. Nothing here proves that equality for every number-field curve.

### Finite-field and tangent sources

For2612.00014, the actual mathematical proof body was followed through free-fibre/labelledWitt lifts, relative exactness, diagonal and cusp transport, Frobenius point recognition, central cusp orientation, support-field contradiction, complementary Tate-kernel argument, central lift, finite-cover persistence and specialization. The independent primary support check readSaïdi–TamagawaPropositions2.12–2.13 in full. The corrected text distinguishes point injectivity from surjectivity of all section classes and retainscofiniteΣwhere required.

For2612.00025, the audit read theKummer injectivity/torsion lemmas, fullAproof and finite-extension case, injective-Hom coefficient lemma and fullBproof, continuousKummer comparison, frame and normalizer arguments, generic extension, marked recognition, unmarked counterexample, completed-unit defect, associated idelic component, rational idelic obstruction and positive-contact leading-coefficient proof. Scherr–ZieveTheorem1.1 and its composite proof andGuralnick–Jaffe–Raskind–WiegandProposition6.1 were independently inspected. The coefficient16normalization and the root-of-unity factor are not removed by illegal division in a completed multiplicative group.

### Motives and the arithmetic horizon

The independent CM proof reading covers vanHoften–Sempliner's complete25pages and Milne's complete11-page report. It follows thecodimension2reduction, four controlledCMfactors, surface-pairing criterion, algebraic projectors, Picard-surface theta realization, doubling and constant-term argument, rational approximation and descent. The original OpenAI main statement and entire032scope were checked, but its complete53-page proof was not separately read. The reliance is on the independent full proof account; the text and records say so.

Milne'sTate andHodge-standard implications are distinct mathematical deductions from the recentCMclaim, and they lie outside the reportedCMformalization. Theprimitive sign and the scope of goodWeilcohomology are retained. The book does not extend an abelian-variety conclusion to every smooth projective variety.

For the Fermat bridge, Wiles's exact0.4–0.5 and introductory proof architecture were read. Ribet's printed431–432 were read visually from the actual scan, includingTheorem1.1 and the fullCorollary1.2 implication. This is a check of the consequence and its essential mechanism, not a purported full re-proof of Wiles orRibet.

ForRH/DirichletGRH, this reviewer read the readableGUIDE and namedMain,Statements,MainInequality andOneSidedBound passages, as well as both entire public certification reports. The exact five public statements use the expected standard functions. TheMITreport distinguishes completed successful runs from a smaller-machine attempt that was incomplete; an incomplete run is not a failed proof check. These are public reported checks, not a local replay by this project.

For totally-realERH, the exact focused scope and unread ranges are in`RESEARCH/early_axiom_totreal.md`. The three imported assertions were compared with the primaryYuan–Zhang1.1, Dasgupta–Kakde1.3, andDKSWv1Theorems1.1–1.2. The actual formal adapter imports the units theorem; the prose's Fitting formulation is not substituted for that declaration. TheColmez erratum's primary abstract says its weaker replacement for2.7still supports the main results. These are statement/import comparisons, not independent full proofs of all three foundational inputs or an audit of every formal adapter.

## Complete Hua scope and newly considered exclusions

All fourHua range notes were read, along with`middle_field.md`'s completedpart26scope. Their union includesarticle.tex,parts1–29,annex andrecap. This reviewer personally readparts1–10and25in full. Root's record explains that its scratch reading copy removed onlyTikZdrawing coordinates while retaining the mathematical text, proofs and captions. The revised§26now accurately says complete team reading, while keeping external literature and linkedLeanbuilds separate. Off-series units have recorded dispositions; they are not new theorems silently added to this book.

The five newly recorded abstract-only exclusions were checked against primary abstracts. HSSfamilies concerns normal bases of finite type over sub-p-adic fields;Wang substitutes aHodge-theoreticC*-action;Carlson treats higher-dimensional elementary-anabelian varieties with its stronger map condition. None is imported without a proof reading. Li's withdrawn status was corrected as above. Schiller explicitly disclaims proof certification and distinguishes questions about intermediate predicates from invalidity of a closed formal derivation. The book relies on the directLean/Mathlib andMITreports, not on this abstract as a replacement certificate.

## Remaining release conditions

This mathematical and source-record audit is complete at the scopes stated. The added Axiom dependency records and this reader's own new FIELD decisions need their separate author-independent row checks. The final whole-book expert and newcomer passes, final compilation, and every-page visual inspection are coordinated by root. The completed-tense claims in§26about those final passes are release conditions; this audit does not claim to have performed them in advance.

No local Lean build, human referee report, original-scan audit of all manuscript pages, or independently re-proved version of every cited classical theorem is asserted.
