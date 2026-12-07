# Book II: The Climb to the Motives — complete working outline

This outline fixes the order of exposition and the location of every supplied
primary page, anchor relation, standalone project, volume manuscript and field
work. The authored idea inventories specify the mathematical units and worked
examples. Proof-source reading, writing and independent audit are separate
stages; a planned destination does not certify any of them. The canonical five
records are completed by the writers as the corresponding exposition is made.

The book opens with its reference-work scope and date, a New findings register
with status and proof-page references, and a guide to the programme. Its nine
chapters follow the edition's mathematical order. The first complete section,
`sec:infinitesimal-transport`, is the independent-audit gate. The remaining
sections may be written only after that gate passes. Within parallel chapter
streams each section is completed before its successor. At the end, every row
is audited by someone other than its writer, followed by expert and newcomer
readings of the complete text, both builds and inspection of every PDF page.

## Chapter sequence

| Chapter | Title | Stable label |
| --- | --- | --- |
| II.1 | De Rham cohomology, crystals and Cartier duality | sec:crystals |
| II.2 | Barsotti–Tate groups | sec:barsotti-tate |
| II.3 | Gauss–Manin connections, Picard–Fuchs equations and the Cartier operation | sec:gauss-manin |
| II.4 | Convolution, Fourier transform and abelian duality | sec:fourier-duality |
| II.5 | Algebraic cycles and the standard conjectures | sec:cycles-standard |
| II.6 | Motives and motivic Galois groups | sec:motives |
| II.7 | Tensor categories | sec:tensor-categories |
| II.8 | L-functions, class fields, heights and local symbols | sec:arithmetic-duality |
| II.9 | Witt groups, universal operations and the divided-power de Rham complex | sec:operations |


## Detailed mathematical plan: II.1–II.2

# Part B: crystals and Barsotti–Tate groups

Writer: GPT-6 Astra Pro, root; 4 December 2026. This is an editorial inventory, not a claim that the exposition or its audit is complete. It uses the inherited complete primary syntheses, the completed cote136 continuation, the exact supplied page inventory, and direct source checks recorded separately. All page rows retain their original authorship.

## Mathematical order

Chapter II.1 carries the stable label `sec:crystals`. Its sections, in order, are: infinitesimal transport (`sec:infinitesimal-transport`); ordinary infinitesimal sites (`sec:infinitesimal-sites`); divided-power algebra (`sec:pd-algebra`); crystalline realization (`sec:crystalline-realization`); Frobenius and Cartier (`sec:frobenius-cartier`); universal extensions and crystalline realizations (`sec:universal-extensions`); integral and stable Lefschetz (`sec:integral-lefschetz`); ordinary hypersurfaces and finite monodromy (`sec:hypersurface-monodromy`); and weak-formal cohomology (`sec:weak-formal`). The opening transport section is the Part C gate. It will be completed and independently audited before any later book section is written.

Chapter II.2 carries `sec:barsotti-tate`. Its sections are: finite groups and Witt covectors (`sec:finite-dieudonne`); divisible towers and formal groups (`sec:bt-towers`); co-Lie complexes and deformation (`sec:bt-deformation`); integral crystal reconstruction (`sec:dieudonne-reconstruction`); ordinary deformation coordinates (`sec:ordinary-deformations`); Lubin–Tate lattices (`sec:lubin-tate-lattices`); special inertia and finite torsion (`sec:finite-torsion-inertia`); theta curves and Frobenius ranks (`sec:theta-frobenius`); Hodge–Tate envelopes and torsors (`sec:hodge-tate-torsors`); and proper descent and extension (`sec:proper-descent`). Definitions and convention tables precede the claims that depend on them. Results common to several manuscripts are stated once at their strongest verified scope and cross-referenced thereafter.

The associated idea rows are `plan_root_ideas_proposed.tsv`. They distinguish every mathematical packet, including tentative constructions, cancelled hypotheses, duplicate drafts, and support leaves. Documentary pages remain in the primary ledger with their reasons. The chapter headings are legitimate destinations for inherited rows that span more than one refined section; the independent audit must check the actual subtopic placement.

## Results and sources

Mandatory standalone projects here are IIIB02 REDUCED,03 LUBINTATE,04 INVARIANTDERIV,05 POINCARERADII,06 WEAKLEF,07 STABLE,08 ORDINARY,09 WEAKFORMAL. IIIB01 LIFTING and10 NUMERICAL are assigned to the operations writer; their crystal applications will cross-reference the established statement. The current proper-descent paper2612.00257 is additional field material with fifteen individually read statement/proof units. Its H037 dependencies are now available as actual statement/proof records in the restored algebraic-geometry collection.

The nine actual supplied crystalline volume manuscripts are all mandatory: hypersurfaces; wild inertia; small primes; ordinary theta monodromy; Frobenius ranks; nonordinary monodromy; Lefschetz; ordinary crystals; weak-formal cohomology. An inventory of their theorem environments is a locating aid only. Every introduction-level main theorem, synthesis theorem, and mathematically distinct result explicitly advertised later in these manuscripts is to receive a result row; dependent technical theorems are explained as steps when needed rather than silently promoted or discarded. In particular the fixed-surface and geometric-generic assertions in the theta papers cannot be merged, nor may conditional intermediate criteria be presented as unconditional conclusions.

All exact anchors for cotes4,6,7,8,100,129,161-5 are allocated here. Cote100's39 H037 relations have to be checked as individual relations, even where an identifier occurs twice. SA15's finite-normalization and nilpotent counterexamples accompany the corrected H037 descent statements. SA17's all-base co-Lie claim is a separate obligation from the available reduced fullness counterexample. SA23's all-Hodge–Tate counterexample belongs to the precise category boundary, not to the genuine crystalline tensor category.

Classical source spine: EGA IV §§16.7–16.11 and19.3; Grothendieck's published crystals article §§4–6 and Appendix I; Ogus1975 §§1–4; SGA3 VIIA §§4,7; Oda1969 §§3,5; Tate1967 Theorems3–4; Messing1972; Illusie1985 §§2,4; Katz1981 §1.2 and §2; de Jong–Messing1999 Theorem2.1; Lau's divided-crystal definitions and comparison; Serre1967; Sen1972/1973; Raynaud/Mukai; Bondarko; Kisin; Grothendieck duality and Picard representability as required by proper descent. Each cited assertion receives an exact source locator and an honestly delimited reading/check event.

Current field spine:2611.01501,2612.00023,2612.00022,2612.00012,2611.01461,2611.01471,2612.00199,2612.00257, with the older full-faithfulness, Frobenius-divided and prismatic comparison sources searched again through4 December2026. Other73-list works are allocated by mathematical relevance in the global field inventory. The current RH/GRH source check is recorded independently and enters the arithmetic and Frobenius-bound discussions where its hypotheses actually apply.

## Coverage decisions

The supplied volumes contain12 actual TeX manuscripts across both volumes; those are the mandatory manuscript corpus. The240 rows of `OUR_EARLIER_WORK.tsv` are relationship metadata for24 earlier research projects, not240 additional main theorems automatically imposed on this volume. Every such row that is anchored, used by a mandatory proof, or substantively relevant to a primary line remains a source lead and is followed. This decision prevents accidental enlargement by metadata duplication while preserving the explicit129-anchor,20-paper,12-manuscript requirements.

The first-section audit must check its primary ranges, every mathematical assertion and example, source locators, the distinction between ordinary and divided-power diagonals, bounded-order shifts, the degree in the Euler contraction, and its coefficient/base-change hypotheses. It must not infer the completed book from this prototype.

## Refinement from the writer's actual page reading

The first-section independent gate has passed. Editorial reading of all remaining mathematical leaves of cote7 distinguishes ranges that the initial inventory had combined too broadly. Scans021–027,036,056 and069–072 concern singular comparison and coefficients;028–034 explain the missing prime and the coefficient-field obstruction;035–046 develop weak completion;047–053 and066 give Gauss–Manin transport;054–058 and060–067 develop the sites and their completed nerves. The four supplemental rows CR23–CR26 make these lines explicit. Gauss–Manin receives its inherited label sec:gauss-manin within the complete infinitesimal-sites section. Cote5/021–024 are divided-power algebra, not the singular-cusp discussion; the cusp is cote7/024. The assignment has been corrected after inspecting the actual pages. Cote129/114 belongs to crystalline Dieudonne reconstruction and is not evidence for the ordinary-crystal comparison.

The infinitesimal-sites unit treats the ordinary and expanded comparison proofs, their two invisible-map counterexamples, relative Frobenius, pure cuspidal descent, singular ambient de Rham comparison, the completed Cech construction, and Gauss–Manin transport. Its literature includes the exact restricted results of Jiang, Tonini–Zhang, Ben-Zvi–Nevins, Liu, Katz–Oda and Katz, with the flat-completion and pure-descent Stacks arguments. In particular Tonini–Zhang's Proposition6.21 and Corollary6.25 give the Frobenius-divided description and functor to crystals in their field setting; they are not silently cited as a proof of the arbitrary-base, arbitrary-quasi-coherent equivalence.

The complete writer rereading of cote5 corrects manuscript-page/scan-number confusion in CR05–CR07 and removes a false cote5 co-Lie attachment from CR21. New rows CR27–CR30 and BT26 cover the singular Poincare examples, abstract Frobenius topoi, polynomial laws and p-typical operations, ideal-stability and ramification boundaries, and the rigid comparison letter. These refinements use actual scan numbers. Cote5/050 torsion-coefficient duality is referred to the tensor/duality writer; reused printed height and CM-conductor leaves are referred to the arithmetic-duality writer for source identification. No primary ledger is changed.

The full bilingual reading of10/067–084 shows that this packet concerns F-isocrystals, the unit-root comparison, the slope gerbe and its Brauer class, and finite-field Frobenius. It has been removed from the PD-algebra range and assigned three explicit rows CR31–CR33 at sec:f-isocrystals, following the finite Dieudonne section. Categorical and motivic applications cross-reference that single treatment.

The fresh full cote4 writer reading confirms twelve supplied scans, of which001 is the institutional cover and002–012 are the eleven mathematical leaves. The provisional references to scans013–014 were erroneous and are corrected under D013. CR17 now uses002–011 for stable restriction and the torsion comparison, CR20 uses003–011 for the integral hypothesis and its counterexamples, and CR18/CR19 use009–012/012 for the family and monodromy questions. The attached8.4.4 sheet remains in scan order. All twelve French and eleven available English files were actually read; no missing primary leaf or extra theorem is inferred from the old planning ranges.


## Detailed mathematical plan: II.3–II.4 and II.8

# Part B contribution C — Fourier, connections, arithmetic duality, local cycles and Brauer groups

## Scope and evidence at this checkpoint

This is an inventory for the common outline, not finished book prose. The primary reading is complete in the canonical ledgers. For this planning pass I read the complete inherited syntheses for cotes 47, 60, 162-6, 130, 43 and 93, and all their exact MAP and anchor rows. I read the complete cote 136 range accounts and its integrated primary synthesis before the secondary comparison. The writer of each eventual section must still read its actual French pages, as the user's Part C requires; this document does not convert an inherited primary reading into my own primary reading.

The exact anchors for the cotes assigned here are five rows: DP_MULT:DP16 at 47/009; SA17 D:local at 130/004; SA17 D:rank at 130/014; DOSSIER_EGA_SGA D11-20002 at 162-6/003; and D11-20001 at 162-6/005. There are no direct 43, 60 or 93 anchor rows. The absence of an anchor does not remove a substantial manuscript idea. The recovered SA17 addendum in READING/130.md supplies a detailed current proof reading by its named reader. I retain that attribution. DP16 has now been recovered from RESLIB_CLEAN_08_ALGEBRA/units/UNITS.jsonl and its complete short statement/proof read: it proves the forced rational binomial coefficient correction conditional on the generating formula, and says nothing stronger about integral Chow or the relative Todd normalization.

For cote 136, all 35 recovered result units assigned to C have now been read in full, including their proof fields: C01–C07, D001–D021, D006E, D006M, and B601–B605. The table `136_sa08_results_proposed.tsv` gives the individual conclusions and the limits of my checks. The missing original A/B automorphism sections remain a source-retrieval task; the table does not pretend that the recovered C/D records include them.

The LOCAL volume is a large expanded manuscript dated 3 December 2026, not simply the short posted-paper inventory. The complete main-statement inventory of both volumes and both standalone versions is now saved in `local_brauer_results_proposed.tsv`: 105 manually authored unique rows, with ten version aliases in `local_brauer_statement_aliases.tsv`. All main statement environments were read, as recorded in `local_brauer_inventory_provenance.md`. Some short proofs were also read, but the many long arguments remain individual proof-reading obligations; the inventory does not certify them from their introductions. TATE_BRAUER is a substantially expanded version 4, including surface tests, Kummer splitting, simultaneous-prime statements, arithmetic coranks and characteristic-primary constructions absent from the shorter standalone.

## II.3 — `sec:gauss-manin`

The central order should be connection and torsor calculus, the filtered de Rham construction, Cartier descent and Picard variants, then the projective-connection strand as a worked bridge to periods. The order can use short cross-references to II.1 for stratifications and crystalline comparison and to II.2 for the Dieudonné programme on 93/037–054. Those two packets remain root's main units. By root's allocation, the final square-zero comparison on 93/234–236 belongs here at `sec:derived-torsor-homotopy`, with a reference back to the opening transport section. Its additive torsor roof, local quasi-isomorphism and unresolved higher coherence are to be explained fully.

1. **Affine torsors and differential operators (93/142–160, 221–233).** Define a connection as a principal-parts splitting, its curvature, the coefficient de Rham complex and its hypercohomology. Prove the torsor description of degree one with the two compatibility identities. Explain the Picard–Fuchs jet for a nonhorizontal subbundle and the operator annihilator condition. The normalized `Diff_+` convention on 231–233 matters: an arbitrary identity operator is not in this class. Compute a rank-one affine torsor and show explicitly how its Čech cocycle and one-forms assemble a hypercohomology class. For path periods, work the endpoint expression `phi(b)-phi(a)`; the zero on scan227 is not valid for chains.

2. **The filtered construction (93/162–167, 219–220, 228).** Give the filtration by forms from the base, its associated graded with shift, the projection formula and the first differential. The proof of flatness must establish compatibility with the exterior differential before interpreting `d_1^2=0` as zero curvature. Show the spectral sequence and explain that a filtration-one class naturally belongs to an `E_infinity` subquotient; no canonical unrestricted lift to `E_2` is manufactured. Read Katz–Oda at the source, then Katz's geometric nilpotence theorem with its exact hypotheses. The outline records the latter as a literature obligation until that reading occurs.

3. **Cartier and line connections (93/169–186, 205–217).** Compute the relative one-variable de Rham complex with basis `1,x^(p-1)dx`; tensor it for a relative p-basis. Cartier is canonical on cohomology, while coordinate-dependent cycle representatives do not give a canonical splitting. Compute `psi(d+omega)=omega^(p)-F^*C(omega)` in rank one, keeping the relative Frobenius twist. Explain the Picard functors with connection, zero curvature, zero p-curvature, and nilpotent p-curvature; use formal completion along the Frobenius image, not just at the identity. State the Chern-class obstruction in the correctly placed truncation. For a curve, calculate the Cartier pairing matrix with coefficient j on the antidiagonal; its determinant is `(-1)^((p+1)/2)`, not universally 1.

4. **Projective and integral Schwarzian connections (93/036, 072–138).** Fix `Q_t(s)=-2s'''/s'+3(s''/s')^2`. Derive the cocycle, affine-to-projective formula `2a'+a^2`, and Riccati linearization `u''=(mu/4)u`. Keep the inverse principal-parts scalar `-1/2` distinct from the earlier normalization using `j=-2i`. Projective connections form a torsor under quadratic differentials; global existence of a line connection on the canonical bundle is a different question. Work the three-cusp coefficient and the Legendre differential certificate, obtaining the same projective coefficient from the Picard–Fuchs equation. Explain the integral Hasse-derivative cocycle, the small-prime levels 4 and 9, the unit-determinant rather than determinant-one conclusion, and the faithful-flat descent step. The small-prime invariant alone proves no p-curvature assertion.

5. **Local triviality and arithmetic questions (93/189–204).** Separate ordinary flatness, zero p-curvature, Frobenius descent and the manuscript's stronger étale-local base triviality. Use the non-locally-free module `O/(x^p)` to show why the unrestricted equivalence fails. State the historical p-curvature question only after verifying its present status at current primary sources; do not infer a modern resolution from unrelated recent period results. The example `d-dx` on the affine line explains why analytic finite monodromy needs a regular-singularity qualification before an algebraic conclusion.

Literature leads to open: Katz–Oda; Katz 1970 §§5 and10; Deligne 1970 I.5 and II.5; Oda 1969 with original pages for operator signs; Beilinson–Drinfeld, *Opers*; Fonseca–Matthes 2024 Theorem2.1, Proposition3.5, Theorem3.9; Hoshi 2024 for the small-characteristic Schwarzian comparison. These are identified leads, not proof certifications.

## II.4 — `sec:fourier-duality`

Cote47 is one continuing manuscript packet, not two works because its cover names both convolution and Fourier transform. The section should start with kernels and functor composition, then derive the abelian transform and its numerical consequences.

1. Define `Phi_P(F)=Rp_{2*}(Lp_1^*F tensor P)` for the normalized Poincaré line bundle. Spell out the relative hypotheses for perfectness, base change and the projection formula. Compute the convolution-to-tensor identity from the Poincaré biextension identity on the triple product. This is the first place to make duality of abelian schemes operational.
2. Derive the composed kernel supported on the antidiagonal and the relative inversion formula with `tau_A=det Lie(A)` and shift `[-g]`. A nontrivial degree-zero line bundle is acyclic; at the zero section the derived self-intersection supplies the exterior algebra, rather than a naïve fibre argument. The minus sign in the image of a degree-zero line bundle must remain explicit.
3. Work an elliptic example with the numerical action `(r,d)->(d,-r)`, then an ample polarization in dimension g. Derive `ch(Phi L)=chi(L) exp(-D'/chi(L))` and `c_j=(-1)^j binom(chi,j) chi^(-j)D'^j`; this corrects the missing denominator factor in the source expansion. Explain which equalities lie in rational Chow and which integral assertions remain questions.
4. Apply Grothendieck–Riemann–Roch to convolution and the cycle transform, with the relative Todd factors retained. The competing relative tensor-to-convolution normalization cannot be settled by a field example, where the base characteristic classes disappear. The recovered DP_MULT:DP16 confirms only the coefficient correction in item3; the relative Todd and integral-generating-formula questions require their own source arguments.

Classical source targets: Mukai 1981 Theorem2.2 and its kernel proof; Laumon 1996 §§1.1–1.3, especially Lemma1.2.5; the relevant GRR statement with its convention for the relative tangent bundle. A Fourier-zero paper on graph lattices has no automatic relevance to this Fourier transform merely from the title.

## II.8 — `sec:arithmetic-duality`

The exposition should have four linked strands rather than one section per research source.

### A. Class fields, biextensions and finite-coefficient duality

Start with 43/002–023, then use 43/142–146 as the first fully theorem-shaped duality packet. Define ray classes, real signs, idèles, the product formula and the logarithmic-unit lattice. Compute the ray class example over Q with modulus `5 infinity`, including the inverse residue convention for a marked-place idèle. Local reciprocity targets a profinite completion, and global reciprocity is abelian. Define the tame local symbol and work Weil reciprocity on P1. Show how a biextension produces degree `i+j+1`, making the local abelian-variety target degree two transparent.

State local finite-module duality and the global nine-term sequence with the product/restricted-product/direct-sum distinctions and archimedean Tate cohomology. For the finite-flat characteristic-primary extension, work Kummer, Artin–Schreier and Frobenius sequences separately; multiplication by p cannot define alpha_p in characteristic p. Give the residue models for the pairings. The abelian-variety analogue on 146 keeps its Sha-finiteness assumption visible.

The enlarged local/curve duality programme on 43/091–141 follows these examples. Specify actual sites and derived functors before any equivalence. The deleted filtered-colimit assertion and unchecked injective-acyclicity hypotheses cannot be reinserted. Use the DVR example `H^1_(t)(k[[t]])=k((t))/k[[t]]` and `End(K/A)=A` to separate support from completion; compute the localization shift on P1/A1. The curve coefficient table must retain full finite-flat Jacobian p-torsion rather than replace it by geometric points.

### B. Determinants, functional equations and boundary cohomology

Use the odd-page manuscript sequence 60/003–069, with its unrelated even supports excluded from the mathematical argument. Begin with the determinant identity for a finite complex, exact-sequence multiplicativity and the contragredient reciprocal polynomial. Ordinary multiplication of L-functions differs from the Witt multiplication attached to tensor products.

Derive the proper duality equation with `(-t)^(-chi)` and the determinant factor. Separate purity from self-duality; the rank-one root-of-unity example detects the missing self-duality inference. Work P2 to see the central sign/pole. Then define the boundary cone `Cone(Rf_! -> Rf_*)`, derive its duality shift, and work A1: the boundary ratio is `(1-pt)/(1-t)`, with a central factor that is not automatically a sign. Explain the failure of exactness of inertia invariants using a unipotent two-dimensional extension. Derive the additive virtual replacement and show by a C2 sign representation why it is not monoidal. State local epsilon-factor and conductor formulas with closed-point degrees and the corrected `rho+1` twist. Laumon's product formula supplies a theorem only after its full relied-on argument has been read.

### C. Archimedean factors and Weil groups

Use all five 162-6 leaves. Begin with the standard gamma factors and verify the duplication relation numerically and symbolically at a simple s. The manuscript's literal powers and constants fail this test. Derive the real Weil extension from conjugation and the negative norm class, then check `rho(j)^2=rho(-1)` with the phase `i^(p+q)`. Keep this distinct from an involution whose square is one. Compute the Tate-twist shift of the local factor. The general idèle/Serre-torus diagram remains qualified until the domains, infinity types, unit condition and modulus are fixed; the CM case provides the first rigorous worked model. The two EGA_SGA anchor statements remain exact source-retrieval obligations.

### D. Néron symbols, heights and quasi-functions

Use 130/004–015 and 035–049, with the higher-cycle programme on 017–032 as a precisely delimited question. Distinguish the horizontal intersection from the component correction even in good reduction. Compute the correction by solving the component intersection matrix, display the denominator bound and fix the canonical-polarization sign. The recovered SA17 proof supplies the assumptions: regular proper flat curve model over a complete DVR, algebraically closed residue field and a section. No semistability is silently required.

For a pencil, separate fixed part and mobile Jacobian, invoke Tsen for divisor representation and Lang–Néron before turning torsion cokernel into finite cokernel. Derive `rank J'(K)=rho(Y)-2-sum(r_v-1)`. A cubic pencil with nine base points gives rank eight; singular members are not the base-point correction. Explain the height/intersection identity with the explicit bilinear convention and the external Lang/autoduality input. The higher-codimension local-symbol axioms remain a programme requiring moving, model-independence and singular-point extension arguments.

Define the two boundedness quantifiers in quasi-functions and work their counterexamples: all point-place pairs of projective space are bounded in the source sense although usual height is unbounded; the mixed-place sequence `(1/p_n,q_n)` defeats the proposed rational-point-only sufficiency test. Prove the finite principal-cover sheaf lemma under a declared global family of places. Construct the pushout and the projective lift `lambda_i=v(x_i)-min_j v(x_j)`. Its transition differences prove the required Picard lift, not vanishing of the entire H1 of the admissible-function sheaf.

## II.5 crossover — LOCAL and TATE_BRAUER

Coordinate the final placement with B: the local-cycle sequence belongs after cycle equivalence and local Lefschetz questions; the Brauer/Tate sequence belongs after divisor Tate and before its arithmetic applications. II.8 should cross-reference the finite-module, biextension and relative Jacobian conclusions rather than repeat their full statements.

LOCAL begins with the residue-field characterization for torsion local one-cycles and the explicit split cusp `xyz+x^4+y^4+z^4`. Its proof uses surface-class torsion, faithful-flat descent and surface sections; the converse computes the exceptional triangle's multidegree matrix with Smith invariants `1,4,4`, leaving `k^*`. The ordinary family group is zero because the gluing invariant is constant along a proper parameter curve. This supplies a worked distinction between torsion, finite, rationally zero and ordinarily algebraically trivial. The later restriction tables, exceptional-fibre criteria, full Jacobian cokernels, finite-field threefold results and higher-codimension improvements each need their own result rows; a generic statement about 'local Lefschetz' would omit most of this manuscript.

TATE_BRAUER begins with the fixed-field simply connected surface criterion, then unconditional Kummer comparison and the section-subspace splitting. Universal surface Tate is equivalent to simultaneous-prime finite generation after inverting p, with the arithmetic unit-cup subgroup explicitly removed from Brauer groups. Characteristic-primary affine-line examples are a different regime. The later arbitrary-base period, conductor, saturation and seminormalization theorems require their actual hypotheses and proof mechanisms; they cannot be inferred from the initial finite-prime comparison. The surface criterion already appears in the posted SURFACES paper, so it must have one principal exposition and cross-references from its later uses.

The printed supports in cotes5,43,136 are accounted for in their ledgers; their mathematical use is subordinate to actual content, not physical adjacency. The Tate–Cassels supports on43/143–145 are relevant substantive statements. The topology and SGA7 support leaves in136 are not automorphism proofs. Cote136's printed Riemann and Heisenberg material provides only the explicitly identified period comparison, with the central-coordinate sign corrected. Cote5 remains root's primary ownership; no second independent crystal unit is created here.

## Field and source tasks attached to these units

For II.8 I take responsibility for the full reading and decision on Hexagon 2612.00071v1 (Dirichlet reconstruction), 2610.00216v2 (Weil L zero-free region), and 2611.01389v1 (totally real Dedekind ERH). The supplied field-state claims must be checked at their exact primary sources and with the stated formalization scope. A result elsewhere labelled proved is not silently generalized to these different L-functions. The required current-week search remains to be recorded before the final field table is complete.

Root's complete field allocation to C is sixteen actual texts: 2612.00057v2, 2612.00056v1, 2612.00103v3, 2612.00119v1, 2610.00216v2, 2610.00245v1, 2610.00687v1, 2611.00736v1, 2611.01170v1, 2611.01190v2, 2611.01208v1, 2611.01239v2, 2611.01363v2, 2611.01389v1, 2612.00071v1 and 2611.00822v1. The theta-monodromy text 2611.01461v2 belongs to root. Relative exponential-period items will be cross-linked to B's period exposition after the actual arguments are read. I have read the complete 73-title inventory but have not read all 73 works. No title-level selection is a final field decision.

## Refined record labels and table handoff

The proposed idea table has one row for each of the following section labels. Chapter-level labels remain suitable for the inherited reading ledger, but these refined labels give the eventual exposition homes.

- II.3: `sec:connection-torsors`, `sec:picard-fuchs-jets`, `sec:gauss-manin-filtration`, `sec:cartier-connections`, `sec:cartier-trace-pairing`, `sec:picard-connections`, `sec:projective-connections`, `sec:projective-principal-parts`, `sec:integral-schwarzian`, `sec:p-curvature-triviality`, `sec:periods-with-endpoints`, `sec:derived-torsor-homotopy`.
- II.4: `sec:fourier-kernels`, `sec:fourier-inversion`, `sec:fourier-polarizations`, `sec:fourier-chow`.
- II.8: `sec:idele-class-fields`, `sec:symbols-biextensions`, `sec:tate-cassels-duality`, `sec:geometric-local-duality`, `sec:determinant-functional-equations`, `sec:boundary-l-functions`, `sec:inertia-epsilon-factors`, `sec:archimedean-weil-factors`, `sec:neron-local-symbols`, `sec:pencil-heights`, `sec:higher-local-symbols`, `sec:neron-weil-quasifunctions`.
- II.5 crossover: `sec:local-cycle-fields`, `sec:ordinary-cycle-restriction`, `sec:arithmetic-kummer-comparison`, `sec:tate-torsor-lattices`, `sec:characteristic-primary-torsors`, together with the eleven additional local/Brauer homes below. B has accepted these as the principal proof homes; the shared surface-Tate criterion stays in B's main surface unit.

Tables now saved: `work/ideas_c_proposed.tsv` (33 manually authored rows), `work/136_sa08_results_proposed.tsv` (35 exact result IDs, with A's agreed refined operation labels), `work/literature_c_proposed.tsv` (15 assignments with actual read scopes), `work/local_brauer_results_proposed.tsv` (105 result rows), and `work/local_brauer_ideas_proposed.tsv` (12 supplemental ideas). The field tables in `work/field_c/` currently record three fully read texts: 2611.01363v2 excluded as outside these units, 2611.01239v2 included with its exact period-line hypotheses, and 2610.00687v1 excluded after explicit contradictions. The manual serializer scripts do not infer mathematical content from documents.

## Supplemental idea obligations integrated into the outline

These twelve rows are part of the mathematical coverage, not optional appendices. Their exact five-column records are in `work/local_brauer_ideas_proposed.tsv`.

| Idea | Main section | Construction and worked calculation |
|---|---|---|
| C-LOC-03 | `sec:local-additive-cycles` | Explain the negative-weight differential piece of a quartic cone and its p-killed additive k-quotient; distinguish it from the gluing torus. |
| C-LOC-04 | `sec:exceptional-fibre-cycles` | Compare exceptional Chow, gamma-filtration, Albanese and intersection-lattice invariants; calculate Veronese Z/m, the K3 index including its p-part, and an SNC component matrix. |
| C-LOC-05 | `sec:local-pencil-specialization` | Track a fixed parameter curve against ordinary equivalence on a strict local deformation; compute three Hesse directions versus five local directions and the inseparable p-power contribution. |
| C-LOC-06 | `sec:formal-retraction-thresholds` | Derive the tangent and line-bundle obstruction groups and Jacobian-module threshold; calculate the values 1,5,3 for complete intersections (2,2),(2,3),(2,2,2), keeping the characteristic-two exception. |
| C-BR-04 | `sec:affine-wild-torsors` | Embed alpha_2 in an elliptic curve in characteristic two, compute the odd monomial classes and locate them in the countable Prüfer contribution; keep divisible and reduced parts separate. |
| C-BR-05 | `sec:relative-brauer-periods` | Construct the Picard degree torsor, transgression and saturation lattice; derive the n and n² period bounds and the extra L[1/p]/L term over an affine base. |
| C-BR-06 | `sec:brauer-shear-tests` | Work the Z[i] shear at h=1 and at a+bi, with c=gcd(a,b), e=gcd(5,a−2b), and the free H² directions; explain why universal repairs reach BSD and divisor Tate. |
| C-BR-07 | `sec:torsor-norm-transforms` | For w^m=t calculate the norm kernel and the reduced Z/p^j summands, 1≤j≤h, controlled by seminormalization height. |
| C-BR-08 | `sec:torsor-cylinder-defects` | Compute Cartier-exact monomial orbits t^(dp^s), the elliptic j-inseparability threshold and the genus-two differential-independence condition. |
| C-BR-09 | `sec:arithmetic-torsor-corank` | Derive [K:Q]h−dim C+dim ker δ from local point closure and the Selmer image; state the finite-support q-level annihilator criterion with the coefficient-prime local terms. |
| C-BR-10 | `sec:open-regulator-obstructions` | Work two transverse hypersurfaces in P4 and separate the intersection surface's Brauer Tate module from the signed boundary Gysin cycle kernel. |
| C-AR-13 | `sec:affine-cohomological-dimension` | Read cote31/081,084,086 as writer, then use A's full-source dossier for 2612.00160v1; calculate the Dedekind tower with cd_l(K)=1 but Pic(U)/l infinite and cd_l(U)=2 on every open, and separate the three mixed-characteristic affine-open regimes. |

For the last row, A has read the complete posted source and Gabber–Orgogozo §6, pp.15–18. The writer will read the actual manuscript leaves and exact Theorems 2.1, 3.1, 5.1, 5.3 and Question 6.1 before exposition. The d≥3 finite-residue-field alternative remains d+1 or d+2, and the wild proper-affine condition includes meeting V(l); in dimension one that case is empty. A's attributed dossier is `work/field_a/2612.00160.md`.

The first-section independent gate passed on 4 December. C now begins complete prose units, first the Fourier kernel/inversion unit after direct primary reading, and submits each completed unit to B before advancing to the next whole unit.

The accompanying tables are proposed assignments, not evidence that the final prose, literature audit, current-week searches or Part E have already been completed. Every pending source check stays explicit until its statement and relied-on proof are read.


## Detailed mathematical plan: II.5–II.7

# Part B: cycles, motives, and tensor categories

GPT-6 Astra Pro, /root/read_136_b, 4 December 2026.

This is the planning contribution for II.5–II.7. It does not claim that these sections are written or that all their proofs have been freshly checked. Root assembles OUTLINE and opens the first-section audit gate. No later book prose has been written here.

## Inventory and scope

| File in work/ | Content |
|---|---|
| plan_b_ideas_proposed.tsv | 88 manually authored lines of thought, with concrete teaching objectives and calculations: C01–C36, M01–M38, T01–T14. |
| plan_b_results_proposed.tsv | 53 manuscript-result units: 29 from eight IIIA standalones; all20 AXES theorem environments and four necessary consequences. |
| plan_b_result_scope.tsv | Actual statement/proof reading in this pass, inherited reading, and remaining proof work for every manuscript result. |
| plan_b_anchor_results_proposed.tsv | 36 unique assigned/crossing anchors, retaining each exact our_id. |
| plan_b_anchor_scope.tsv | Reading and unresolved-source qualifications for each anchor. |
| plan_b_anchor_assignment.tsv | All44 exact anchor relations for the assigned cotes, including root's ordinary-crystal handoff. These have37 unique IDs, one assigned to root. |

These are proposed rows. The concrete section labels below are proposed labels for the global outline; they do not assert that a finished section already exists. The status “claimed” means that this planning pass has not supplied the complete proof audit required for publication. It does not report a discovered fault. Inherited proof readings are credited separately.

B owns PERIODS, HEIGHTS02, INCIDENCE, SURFACES, PLACES, JACOBIANS, CHOW, HEIGHTS10, and the actual AXES TeX. HEIGHTS02 concerns incidence/intersection heights; HEIGHTS10 concerns Artin–Mazur formal-group heights. C owns LOCAL and TATE_BRAUER, including II.5 crossings. Root owns the crystalline/isocrystal packet of cote10 and the principal crystal/BT volumes. A owns the designated numerical/operation units and the Fermat field-paper readings. The book order is mathematical, not one section per supplied paper.

The mandatory volume theorem set is the actual12 supplied TeX manuscripts. The240 earlier-work records and24 canonical-paper records remain discovery/relationship metadata. Their relevance to a primary line or anchor must be explicit; they are not silently expanded into240 additional mandatory theorem expositions.

## Reading basis and source qualifications

This pass read all13 inherited cote syntheses:16,14,11,44,56,34,13,12,15,18,155,10,6; all86 target MAP rows; all44 target anchor relations; relevant exact ENTRIES locators; all20 PAPERS projects; and the volume reading guide, open gates and canonical-paper list. An initial whole-MAP display was truncated; only the subsequently complete target displays are credited. The240 earlier-work records were not all read.

Before writing a section, its author must read its actual French pages and supplied English counterparts as separate editorial reading. Reading a synthesis to make this plan does not satisfy that writing-stage obligation and does not create duplicate Part A rows.

Supply qualifications:

* Cote16 has54 French/46 English files;002 and024 are absent. Scan048 is present, dated6 January1966, despite stale map wording.
* Cote14 has122 pairs; cote11 has27 pairs, not all54 faces suggested by broader catalogue ranges.
* Cote44 has8 French/7 English;007 is absent. Its cancelled ancillary leaves do not become cycle theorems.
* Cote56 has17 pairs; Delzant036–039 is absent. Cote34 has exactly200,201,203,205,207,209.
* Cote13 has44 pairs; cote12 has163 French/161 English; cote15 has209 French/206 English, with184 and188 already English typescripts in the French layer.
* Cote18 has60 pairs from002–062 except008;155 has6 French/5 English.
* Cote10 has161 pairs. All supplied noncrystalline tensor material belongs here, principally002–031,060–066,088–198. The map's033–058 is absent. Root handles067–084.
* Cote6 has59 French/58 English. Its040–046 Hodge–Tate packet is substantive; the006–007 ordinary-crystal anchor belongs to root.

All main statements and introductory overviews of the eight assigned standalones were read in this pass. New complete proof reading includes SURFACES' short geometric divisor-Tate corollary; AXES' nonlifting-plane, first degree-gap, intrinsic-Albanese, quadratic-degree and quadratic-support arguments; the signed hyperplane remainder proposition in2611.00789v3; and the five recovered UNITS items below. No complete AXES proof audit is claimed.

## II.5: mathematical order

### 1. Correspondence kernels and diagonal rings

**Labels:** sec:correspondences; sec:chow-relations. **Ideas:** C01–C05,C21–C22. **Pages:** cote11, with the cycle constructions of14.

Begin with pull–multiply–push composition on a triple product, graph kernels, diagonal units, degree shifts, transposes and the projection formula. Work a finite-set Frobenius algebra before the geometric partition calculus. Derive partial-diagonal graph products, fixed-point insertions and Euler-class excess. From this actual ring introduce CHOW's finite criterion, splitting the unit and bending trace tensors to cycles.

**Results:** CHOW A, finite-cutoff corollary and B. Explain the rectangular Young relation, the modified diagonal Γ_(2n+1), the finite orbit-ideal generators and the uniform arity bound. Finite tests do not prove their vanishing. Approximate cohomology constants do not supply a rational-table algorithm.

**Examples:** compose two graph kernels; multiply pointed partitions with an excess edge; expand Γ3 on a pointed curve; locate the K3 determinant relation and its lower-power range.

**Literature:** excess intersection and Poincaré duality; Spink; Brundan–Kujawa§5; Hemmer–Kujawa–Nakano1.3.1(a)/4.2.6(a); Lehrer–Zhang2.1/2.3; O'Sullivan, Gross–Schoen, Tavakol, Beauville–Voisin, Yin, Fu–Laterveer–Vial, O'Grady, Moonen–Yin and Voisin. Exact local-paper locators are a reading queue unless an inherited dossier supplies an exact checked scope.

### 2. Equivalence relations and effective cycles

**Label:** sec:cycle-equivalence. **Ideas:** C06–C10,C18,C31. **Pages:**14,11,44.

Separate rational, algebraic, homological, numerical, Albanese and incidence equivalence with their coefficient groups. Develop effectivity cones, normal-bundle positivity, families, divisibility and cylinders. Use the Griffiths-group exact sequence to explain why the letter's algebraic-equivalence Lefschetz claim is stronger than its homological version. Declare the convention for τ rather than supplying a definition retrospectively.

**Anchors:** SA06 C.1b and JAC1964 P05. Work the Ceresa/Griffiths counterexample and its projective-space propagation. Preserve the different finite-field question, where algebraically trivial cycles are torsion.

### 3. Lefschetz operators and the standard conjectures

**Labels:** sec:lefschetz-algebras; sec:cycles-standard. **Ideas:** C11–C12,C23–C27. **Pages:**16,14,56.

Build the unweighted lowering operator on a primitive string before comparing the sl2 normalization. Derive projectors, degree cutoffs, trace adjoints and top-power tests. Restriction/Gysin formulas must carry every degree and twist. The literal critical surjectivity and suggested lift fail on small projective examples; the recovered weighted-Gysin corollary is one precise replacement, not automatically the older SN-10 statement.

**Results:** HEIGHTS H; SURFACES A and its geometric corollary; AXES1.1–1.2; the critical-degree corollary; the actual-kernel trace proposition. The surface theorem is a reduction over the same finite field. AXES separates ambient positivity transfer from ambient Tate-spanning transfer.

**Examples:** a complete primitive string; the two rulings on P1×P1; the affine conic trace remainder; uncentred E4 axes with b2=72t4+14; the prescribed-centre basis w_j=[Z_j]−t^−2 i*b_j.

**Literature:** weak/hard Lefschetz, Hodge–Riemann, Kleiman, Jannsen, Katz orthogonal monodromy, Chin Frobenius tori, Milne transfer, Yuan, finite-field Bertini, Ambrosi and Morrow. The newer sign-only weight proof does not establish semisimplicity, full mixedness or hard Lefschetz.

### 4. Integral inverses and higher Picard varieties

**Labels:** sec:jacobian-inverses; sec:incidence. **Ideas:** C13–C17,C28,C30. **Pages:**14,44.

Construct the Picard–Albanese isogeny from a complete-intersection curve. Its inverse denominator is the exponent of the full kernel group scheme, not its order. Develop the Jacobian factorization ideal, minimal-curve index and integral inverse-polarization question.

**Results:** all five JACOBIANS theorems; INCIDENCE's generic genus-three counterexample; HEIGHTS F,G,H. Universal compatibility of an integral autoduality is distinct from abstract self-duality. A singular-axis cubic is a separate fixed-part obstruction.

**Examples:** [2] and its denominator; type-(1,2) parity; translation incidence−2λ; the off-diagonal matrix on E×P1×P1; the characteristic-five cone's composite[−2].

**Literature:** Picard/Albanese duality, isogeny schemes, Saito, universal regular representatives, Matsusaka/Prym and exact recent integral curve-index results. The Fourier–Mukai K-theory construction must not be rewritten as factorial division of an arbitrary Chow class.

### 5. Heights and local correction terms

**Label:** sec:incidence-heights. **Ideas:** C29–C30. **Pages:**44,56,16. Coordinate C's arithmetic/duality units.

Begin with the literal height formula and the zero-restriction/nonzero-intersection contradiction. Derive the vertical Gram correction from admissible extensions; then compare with the Poincaré biextension, keeping incidence multiplicity, sign and full base degree. Establish the ambient–axis isometry before applying positivity.

**Results:** all nine HEIGHTS02 results and their older anchor witnesses; AXES15.1–15.2 and16.1. A height on the whole homological domain must not be justified by an incidence-Picard map defined only on a smaller domain.

**Examples:**0=2−(1+1),0=3−(1+1+1),diag(−12d3,4d),6a2I3−J3/(4a2), and quotient dimensions178/180 and433–436 with their unresolved rank alternatives.

**Literature:** Shioda's correction matrix; Kahn Definition2.10,(2-9),5.6(a); Chen7.9; Saito; Zhang's primitive-height theorem; SGA7 vanishing cycles including characteristic two.

### 6. Specialization, lifting, and local cycles

**Labels:** sec:cycle-lifting; sec:local-cycles. **Ideas:** C19–C20,C32–C36. **Pages:**56,34,14,155. C owns LOCAL proof units.

Work quadric lattices, punctured-cone quotients, normal-crossing weights and Tate-curve purity as distinct constructions. Then distinguish the prescribed class s, its pure primitive component w and their linear combinations.

**Results:** AXES10.1–10.8,11.1/11.3,12.1,13.2,14.4; LOCAL to merge from C. The all-ramification obstruction with nonzero s coefficient does not prove that w fails on every arbitrary lift. The small-ramification theorem requires its finite-order support; the coefficient-ball theorems construct many lifts excluding w.

**Examples:** the70-dimensional exterior space versus the≤68-dimensional Hodge-splitting locus;24t2 divisibility from saturated integral restriction; quadratic degree bounds and lift-dependent t4 scale; septic planes and ruled surfaces. Distinguish the tensor of the special middle Tate space from the full middle cohomology tensor when comparing ranks.

## II.6: mathematical order

### 7. Pure motives and the mixed programme

**Labels:** sec:motives; sec:mixed-motivic-programme; sec:motivic-effectivity. **Ideas:** M01–M05,M09–M12. **Pages:**13,12,14.

Develop correspondences, tensor products, Tate twists, idempotent completion and duality; separate the unconditional properties of numerical and homological categories from prospective mixed ones. Work parity in K0, birational examples, six-operation expectations, weight/level and relative effectiveness. Cyclotomic Artin motives refute global fixed-weight finiteness; a fixed character lattice gives the corrected finite set.

### 8. Absolute cohomology and Frobenius gerbes

**Labels:** sec:absolute-cohomology; sec:motivic-weights; sec:motivic-gerbes. **Ideas:** M06–M08,M20–M25,M29–M30,M38. **Pages:**12,15.

Compute finite/profinite cyclic cohomology, absolute tables, endomorphism zeta functions and continuity before Frobenius envelopes. An unrestricted cyclic algebraic envelope also sees unipotent data. Construct diagonalizable bands, reality structures and gerbes with their integral normalization.

**Anchors/results:** SA05 continuity/integral-table corrections; SA06 cocharacter, determinant and ramified-Morita examples; Deuring descent; AXES periodic tensors. Work F2=1,Fu=−uF,u2=−d, the polynomial projector and four Gram-basis tensors. Even tensor algebraicity does not force the original plane to be algebraic.

### 9. CM realization and fields of definition

**Label:** sec:cm-motives. **Ideas:** M26–M29, with M22–M25 as dependencies. **Pages:**15,12.

Build Weil numbers, valuations, CM types, reflex norms and class-field tables before the realization questions. A proposed character group is not geometric realization of every character.

**Result:** Thakur's anchored minimum-field theorem treats a fixed geometrically simple weight-one isogeny class. Work n0=ats,n_min|n0,n0/n_min|d and [L:K]ind(D⊗L)=d; explain the Q(√−2) example n0=3,n_min=1 and the minimum-nine example.

**Literature:** Honda–Tate, Deuring, CM reciprocity and Milne. The recent CM-Hodge arguments require their exact source scope. B's allocated CM/period queue includes2611.00170,2611.00171,2611.00256,2612.00105.

### 10. Hodge realizations, periods, and integral places

**Labels:** sec:hodge-realizations; sec:periods; sec:integral-places. **Ideas:** M13–M19,M31–M37. **Pages:**12,15,18,6.

Construct the Hodge torus, weight cocharacter, Weil operator and polarized forms, then flags/period domains and tensor connections. Work the residue2πi normalization and real-Frobenius comparison. The Hodge–Tate packet includes the wrong-prime/equal-characteristic Tate-functor counterexamples and the non-p-adic-analytic inverse-image example.

**Results:** PERIODS A/B and all six PLACES theorems. Calculate defectv and the real elliptic example. Separate completed transport, discrete integral lattices, finite compatibility and whole compatibility.

**Examples/open boundaries:** Q(√−5)'s ideal class, the Legendre profinite shear, polygonal continuation, nonopen even-Tate image; ≥4-dimensional non-CM factors and unrestricted quartic comparison remain open. Period bounds become equalities only under the stated genericity premise.

## II.7: mathematical order

### 11. Polarizations and tensor reconstruction

**Labels:** sec:polarizations; sec:tensor-categories; sec:filtered-fibres; sec:tensor-reconstruction. **Ideas:** T01–T07. **Pages:** principally10, with12/13.

Cote10 is a principal chapter source. Develop positive involutions and cones, Weil operators, gerbe invariants, filtered fibre functors and splitting gradings. Calculate the coend's relations, comultiplication, counit and multiplication in the tensor case.

AXES8.4/8.8 and14.1–14.3 connect this to concrete standard-conjecture forms. Define the quaternionic exterior quotient and primitive Hermitian form before its application to all polarizations.

**Examples:** a polarized two-dimensional Hodge structure; a representation-category coend; a nontrivial torsor/descent cocycle; a rank-one quaternionic marking and the obstruction to one common complex Lagrangian.

**Literature:** Saavedra, Deligne–Milne, neutral/nonneutral reconstruction, filtered fibre functors, Rosati forms, Li's mixed exterior theorem, Alesker–Verbitsky and the exact replacement arguments in AXES.

### 12. Coefficients and representation operations

**Labels:** sec:coefficient-extension; sec:representation-operations; sec:representation-rings. **Ideas:** T08–T14. **Pages:** supplied10:088–198.

Develop scalar extension/descent, induction/coinduction, Chern roots and λ-rings, finite duality, split representation-ring formulas, Takeuchi equivalences and pro-dual rigidity.

**Examples:** extension of an endomorphism algebra with its cocycle; finite-group induction; λ_t(V⊕W)=λ_t(V)λ_t(W) and the first Adams operations on two roots; a concrete finite dual coalgebra; a pro-object testing the rigidity hypothesis.

Every T08–T14 construction has its own objective and computation. Naming tensor categories is not coverage of these pages.

## Proof/source gates

Five recovered Motives UNITS records were read at statement and complete proof: SA05 prop:B-continuity, SA05 prop:B-integral-errors, cor-height-nonmiddle, cor-power-critical, prop-deuring-trace-zero-descent. The defining thm-power-square statement was read but not its full construction.

C44_POS c44:fermat-square-primitive, c44:weil-gram, thm:final-th5 and SIGN_NEXT SN-10 remain unresolved by exact ID/label. Several JAC1964/HODGE_SIGN/SIGN_NEXT/SA14–SA19 locators identify absent older TeX. Successor links to current HEIGHTS are relationships, not permission to pretend the old hypotheses/proof were read.

After the first-section gate, prioritize its direct primary/proof reading; complete INCIDENCE/SURFACES and missing HEIGHTS02 proofs; AXES density/transfer and quaternionic proofs with exact CM premises; PLACES' middle proofs; HEIGHTS10's full719-line construction and Stienstra; and exact older anchors.

## Current-field work and search obligations

Root's global assembler routes all73 field items. Reuse an existing dossier only at its recorded full-source/proof scope. Seeing its filename is not reading it. A handles Fermat2610.00212 and2612.00291; C handles its allocated arithmetic/period queue and LOCAL/TATE_BRAUER. B handles remaining cycle/motive/tensor papers, including2612.00105 and2611.00170/00171/00256.

A's preliminary full-read handoff for2612.00291 is material: integral algebraicity is restricted toℓ∤m; the coin theorem is conditional; the even-degree fourfold claim extends only through stated computed ranges unless its conjecture is proved; Heavy Sack TheoremF requires R_n=H_n. Its join scalar is−m. A is finishing the precise event record. Do not silently import an unconditional Fermat claim.

Latest searches, each logged with query/date/results/decision/proof source, must cover all these idea groups:

| Ideas | Search topics |
|---|---|
| C01–C05,C21–C22 | Diagonal rings, modified diagonals, finite tensor relations, K3 tautological relations, effective super-invariants. |
| C06–C10,C18,C31 | Cycle/incidence equivalence, Albanese kernels, effective cones, Griffiths groups. |
| C11–C12,C23–C27 | Standard conjectures, algebraic Lefschetz, divisor-Tate reductions, Frobenius monodromy/semisimplicity. |
| C13–C17,C28,C30 | Integral abelian curves, Jacobian summands, universal cycles, algebraic representatives, fixed parts. |
| C19–C20,C32–C36 | Local Chow groups, punctured cones, integral quadric lattices, specialization/nonlifting. |
| C29 and height units | Admissibility, height corrections, primitive signs, equivariant axes. |
| M01–M05,M09–M12 | Numerical/mixed/birational motives, effectiveness, weights, six operations. |
| M06–M08,M20–M25,M29–M30,M38 | Weil–étale theory, Frobenius gerbes, Deuring categories, integral bands, periodic tensors. |
| M26–M28 | CM Hodge classes, realization, reflex norms, minimum finite fields. |
| M13–M19,M31–M37 | Period torsors, conjugate Hodge structures, integral Betti comparison, Hodge–Tate and adelic images. |
| T01–T07 | Tannakian polarizations, filtered fibres, nonneutral gerbes, quaternionic Hodge–Riemann. |
| T08–T14 | Scalar extension, reconstruction, induction, representation λ-rings, finite duals/pro-rigidity. |

Use current primary arXiv/author/journal sources and exact versions. FIELD_STATE's certified RH/Dirichlet-GRH theorem is not extended to arbitrary Dedekind or motivic L-functions. A source-reported model check is not a human referee report. Every result relied on in prose requires its proof reading and CHECK_EVENTS entry.

## Integration rule

Every row is assigned an actual section label before writing. State each theorem once and cross-reference it later. The idea table's definitions/examples are obligations for the finished book, not completed coverage. Primary corrections and136 audits retain their original attribution. No canonical reading row or flag was changed during this plan.


## Detailed mathematical plan: II.9

# Part B contribution A — II.9: Witt groups, universal operations and divided-power forms

Planner: `/root/read_136_a`, GPT-6 Astra Pro, inherited effort not independently exposed. Date: 4 December 2026. This is the requested outline and inventory contribution, not book prose or a claim that the final records are complete. No chapter writing has begun before root's first-section audit gate.

## Reading basis and exact boundary

The planner has read the complete inherited syntheses for cotes133,137,153 and130, all four full primary contributions to cote136, the completed full-cote136 synthesis, the exact relevant MAP and anchor rows, and the numerical-lift paper's main statements, proof overview and complete evaluation-ideal/circle/torus calculations. Individual primary reading remains attributed to its actual reader. A future writer must read the actual primary pages used by each writing unit; reading these syntheses is not a substitute and creates no duplicate Part-A rows.

The edition's II.9 allocation is executable at these boundaries:

| Cote | Exact MAP allocation | Supplied coverage and consequence |
|---|---|---|
| 133 | 002–010; 018–029 | Only 19 files are supplied: 002–004,006–009,018–029. Do not invent005,010, the Laborde offprints or the formal-group packet. The `all` row is an aggregate, not another work. |
| 137 | all | 84 supplied files002–086, with006 absent. This is one dossier, including printed supports003/005 and blank048. |
| 136 | 002–018;019–117;119;121–215;217;219–300;301–335;336–361;362–376 | 356 supplied files. The aggregate `all` row is not an extra selection; missing numbers are not pages. The supplied set excludes the separately allocated letter/other support boundaries. The large working dossier is not subdivided into fictitious independent works merely at topic headings. |
| 153 | all | Eleven supplied files, including cover001 and reused computer-output pages. Five numbered mathematical leaves plus the addition on003 form the argument. |
| 130 | II.8:002–034 and035–050 | All44 supplied pages belong principally to arithmetic duality, not II.9. Only explicit crosslinks are proposed below. |

The mathematical order below follows constructions and obstacles. It does not allocate one section to each research paper. The main chapter label is `sec:operations`; the proposed subordinate labels are listed explicitly so root can put every record at a real label in `POST.tex`.

## Proposed chapter order

### O1. Quadratic forms, split Grothendieck groups and exterior operations

**Label:** `sec:operations-witt`. **Primary:**133/002–009. **Purpose:** distinguish the literal split quadratic group, modern Grothendieck–Witt groups, the Witt quotient, and characteristic-class targets before introducing their operations. Start with a hyperbolic plane and the split hyperbolic map; explain why imposing short-exact-sequence relations is a separate step.

**Required worked calculations:** the P¹ sequence O(−1)→O²→O(1) separated by h⁰(−⊗O(−1)); even-rank obstruction over F₂; pure-tensor naturality contradiction A+B=1 and A=B; λ² of a hyperbolic plane over C; w(H(R))=1+∂(−1). Explain the positive λ-ring theorem only for its actual modern group and base hypotheses. The unit, parity, exactness and descent failures are different mechanisms.

**Results:** CUE_GCT G-02; SA17 C:char2_boundary; the relevant MPL quadratic corrections. **Literature:** Zibrowius Theorem2 and Fasel–Haution Theorem4.2.5/standing conventions require their complete proof-source passages before final exposition; the inherited reading checked introductions and theorem statements, not their complete proofs. **Open end:** the manuscript's precise split λ-structure and completed cohomological target are not answered by changing the definition of its group.

### O2. Finite-set powers, partition stabilizers and representation coefficients

**Label:** `sec:operations-finite-sets`. **Primary:**133/018–029. **Purpose:** show how cardinality formulas become finer equivariant operations, and why the Burnside and representation settings diverge. Define induction multiplication, injection powers, all-map powers and the completed total series before using λ notation.

**Required examples:** the regular C₂-set disproves 2b₂(E)+E=E² at whole-group fixed points; its permutation representation has exterior square equal to sign. Decompose all maps by kernel-partition type and the stabilizer ∏(S_r wr S_{α_r}); work out degree2 and degree3. Compute τ²(ξ)=λ²(ξ)ρ₁²+ψ²(ξ)ρ₂. Show the singleton obstruction to a special functor being a summand of one H_I. Compare the modular relation ρ₁²=2ρ₂ with the local characteristic-zero determinant obstruction over Z_(2)[u]/(u²−1).

**Results:** CUE_GCT G-01; SA17 C:local_charzero_counterexample; finite-set corrections in MPL. **Literature:** Burnside marks, species, symmetric functions and Frobenius characteristic need exact classical locators, not an appeal to familiar formulas. **Open end:** classify coefficient rings and determine when virtual decompositions have coherent effective realizations. Keep split Green rings separate from exact representation K-groups.

### O3. Small simplicial models and their arithmetic invariants

**Label:** `sec:operations-simplicial-models`. **Primary:**137/002–028 and136/226–233. **Purpose:** make normalization, disks, stalks and torsion blocks concrete; explain exactly what ranks do and do not remember. Historical “semi-simplicial” includes degeneracies where the full Δ category is used.

**Required examples:** denormalize one disk and one stalk to obtain the binomial rank basis; evaluate the rank polynomial at−1; compare [Z→²Z] and [Z→³Z]; compute normalized Γ²K(Z,1)=[Z→−2Z]; contrast strict and derived perfection using an infinite contractible sum of disks; place Z/p_i in degree i to distinguish pointwise and uniform rank bounds; use the dual numbers for a bounded nonperfect constant complex.

**Results:** SA09 A4.2–A4.6, with A4.4 the anchored refutation; primary136 degree-two power diagnostic. **Literature:** Dold–Kan and Eilenberg–Zilber; finite/pseudo-coherent Tor-amplitude criteria at the exact Stacks locators cited in SA09. **Scope:** a rank identity is not an isomorphism of simplicial objects; Smith normal form requires its actual PID hypotheses and invariant factors.

### O4. Universal cochains, density and exact reconstruction

**Label:** `sec:operations-universal-cochains`. **Primary:**137/029–064;136/301–318 and337–345. **Purpose:** construct the universal additive category, prove what a coefficient functor retains, and separate additive density from set-valued density and finite duality from arbitrary double duality.

**Required examples:** an interval chain map is (a₀,a₁,b) with db=a₁−a₀; a circle gives a degree-one cycle. Work out the scalar-equivariant but nonadditive map k²→k used against the one-generator set-valued Yoneda shortcut. Derive the matrix-kernel formula for T_C(L). Compute the forced finite abelian middle group of exponent8 in the Z/16 weak-exactness counterexample. Compare the nonnegative category, where S₀ is not injective, with the two-sided Frobenius replacement. Explain the missing internal pushout in Q and the limited P₀ copresentation scope using the independently checked inherited diagnostics.

**Results:** SA09 A2.2, A2.4 and anchored A2.5; the restored exact statements A3.1–A3.5 distinguish the split simplex test objects, fully natural tensor/unit reconstruction on the image of actual spaces, nilpotent finite-type homotopy recovery, failure of weaker cohomology data, and the binomial-law obstruction. Their source text is available; this planner has read their statements, while the inherited complete proof reading remains attributed to its original reader. **Literature:** additive/enriched Yoneda, exact-category abelian embedding and admissible cancellation, plus finite Dold–Kan. **Open end:** restricted envelopes and the unproved limit/colimit interchange remain additional theorems.

### O5. Polynomial laws and the coherence that homogeneous data omit

**Label:** `sec:operations-polynomial-laws`. **Primary:**137/075–086;136/320–335. **Purpose:** distinguish homogeneous law categories, fixed-degree divided-power categories and strict polynomial functors; explain why homogeneous substitutions do not automatically reconstruct arbitrary mixed-degree substitutions and constants.

**Required examples:** Hom-space dimensions2 and3 over F₂; scalar-weight ambiguity λ^p=λ on the prime field versus the indeterminate in F_p[t]; the F₃ rescaling c_pq=t_pq/(t_p t_q^p), which preserves homogeneous associativity but violates a mixed constant/unit normalization; the F₄ cubic-enrichment test; the p=2,q=3 iteration coefficient10 versus15. Write the finite bounded-substitution objects B_m and their coherence diagrams before claiming an equivalence.

**Results:** SA09 A1.4–A1.9, including anchored A1.6 and A1.8. **Literature:** Roby1963/1968 and the exact polynomial-functor comparison sources. **Open end:** a functorial set map Γ^p on Hom sets is not automatically a natural degree-p polynomial law; preservation of an ideal inclusion is an additional condition when transporting PD structure.

### O6. Integral forms on simplices and the Stokes comparison

**Label:** `sec:operations-pd-forms`. **Primary:**136/002–018,049–140,219–241;137/065–074. **Purpose:** start from the denominator in d(x^n), introduce the PD variable and marked barycentric parameter, and separate local exactness from sheaf/global comparison. Define total weight and form degree explicitly.

**Required examples:** the four rank-one de Rham/Koszul complexes, including their integral torsion; dδ+δd=w; the characteristic-p class x^(p−1)dx; integration on the interval and triangle with Stokes; a complete fixed-weight circle calculation; good versus brutal truncation; the infinite-product/rationalization obstruction; the explicit local failure of arbitrary-coefficient flabbiness; p-adic tail behavior at2 and at odd primes.

**Results:** restored SA08 C01 is a negative theorem: for nonzero k in the topos of cosimplicial sets, no monomorphism k→Φ makes Φ⊗M Γ-acyclic for every cosimplicial k-module M. Its DK(k[1]) test differs from the special tensor-universally flasque category of C06, whose nerve is contractible. C07 refutes strict equalization even inside that special category. These compatible conclusions must be stated separately. The numerical paper's Cartan comparison is classical, not a newly proved result of ours. **Literature:** Cartan1976 §7 pp269–271 must be read at the primary printed source; Sullivan's rational comparison, Godement/sheaf acyclicity and the relevant Dold–Puppe exactness require exact hypotheses. **Open end:** model independence, multiplicativity, infinity/completion conventions and reconstruction do not follow from the objectwise Poincaré lemma.

### O6b. Finite repairs and the obstruction to one global integral construction

**Label:** `sec:operations-integral-repair`. **Primary:**136/117–124 and the later eventual-bound, localization and homotopy questions; restored SA08 C08–C36 and D022–D032 provide subsequent work, with each result kept at its stated coefficient and bound hypotheses. Explain first why rational, local-at-one-prime and finitely many prime arguments do not automatically yield an integral common source. Then introduce one odd-to-even PD disk, a finite-arity bar closure and a prescribed boundary map. Separate absolute extension, extension of prescribed partial data, and a uniform construction through all arities.

**Required examples:** the failed integral tensor product and unbounded prime thresholds; the elementary source with a weight-one unit coefficient; the arity-two repair and its possible but not necessarily realized Ext obstruction; the arity-three extension for K(Z,2); the stable-row division obstruction over Z_(2); a quasi-isomorphism whose PD indecomposables carry torsion; bounded-weight torsion locally at each prime without a single global bound. An actual finite repair must display its generator degrees, differential, parameter module and finite exactness hypotheses.

**Results:** the restored statements C08–C36, D022,D023,D025–D032 and A022–A026 are inventoried separately. This planner has read all 44 statements; direct proof reading is still outstanding. Positive finite-arity statements do not close the conditional global existence/uniqueness premises of C30,C32,C34. A023/A026 are aliases of results in the current numerical paper and receive one final exposition; D031 is a crosslink to the crystalline chapter's independent lifting obstruction. **Open end:** all-prime repair compatibility, actual low-degree agreement of repairs, one uniform bound for all arities, and preservation of arbitrary old higher-arity data must not be supplied by implication.

### O7. Shadows and reconstruction from graded tails

**Label:** `sec:operations-shadows`. **Primary:**136/020–048,244–299. **Purpose:** explain the actual digit/binomial recovery proof, then the four adjoints q⊣i⊣τ⊣φ, quotient classes and derived section functors.

**Required examples:** no-carry coefficients and propagation through p^r−1; the tail of Γ_Z(T); the F_p divided-power extension showing that the stated negligible class need not be Serre; φ₁((t))=k[t,t⁻¹] versus φ₀,₁((t))=k[t]; the k[x,y],S(−2) saturated exact-functor example with R¹φ≠0; explicit tail transition maps and the small-prime associated-graded filtration.

**Results:** the exact SA08 D-shadows statements and arithmetic C statements are to be checked against the restored manuscript; primary checks cannot certify the paper merely by agreeing with its summary. **Literature:** Gabriel localization and the correct graded-category derived-adjunction criteria. **Open end:** ordinary saturation, localizing torsion and derived acyclicity remain distinct conditions.

### O8. Coalgebras, continuous duals and the reconstruction boundary

**Label:** `sec:operations-coalgebras`. **Primary:**136/015–018,125–167,320–345. **Purpose:** introduce represented polynomial laws without finite-dimensional reflexivity, then explain continuity/finite support when passing to dual operator rings.

**Required examples:** a free coalgebra and its product dual; finite-support continuity criterion; Hasse derivative relations; a grouplike one-dimensional coalgebra and a primitive two-dimensional coalgebra giving dual numbers; γ_n(a+bε)=γ_n(a)+γ_(n−1)(a)bε; orthogonal idempotents over a disconnected coefficient ring giving linear grouplike combinations; the circle reconstruction k⊕Ψ_n. Keep ordinary tensor, completed tensor and cotensor distinct.

**Results:** applicable SA08 representability/continuity statements after source restoration; no theorem is inferred from the finite-free example alone. **Literature:** coalgebra and polynomial-law universal properties. **Open end:** arbitrary-module PD convolution and full multiplicative reconstruction require their own hypotheses and proof.

### O9. Natural operations, changes of scale and completion

**Label:** `sec:operations-automorphisms`. **Primary:**136/162–212. **Purpose:** present the operation equations in the order they are needed, preserve the author's retractions, and distinguish the ungraded, graded, PD, continuous, coefficient-linear and semilinear categories.

**Required examples:** A=0,B₂=1 over Q violates X²=2X^[2]; a characteristic-two example satisfies2B_i=0 but still violates the internal recurrence; the actual scale law λ′(T)λ(λ′(T)T); T↦T^[2] over Z; λT=T coefficientwise; ordinary versus completed-cohomology action. Explain continuous row-finite parameters before any representability claim and state the topology on the parameter functor.

**Results:** anchored SA08 B-02,B-04,B-06,B-13,B-15, read at proof before final use. The primary independent audits already confirm the missing recurrence, substitution calculation and group/monoid distinction. C's secondary locator audit shows that B-15 anchors175/177 point to recycled SGA7 leaves; retain those anchor rows with a correction note and use174/176/178 for the actual operation passage.

**Open end:** a classification requiring genuine one-variable algebra maps cannot use an unconstrained B-parameter space; group splittings do not yield a factorization of all endomorphisms. The ultrafilter/discontinuity example and ind-affine replacement are currently source-reported until their complete proofs are restored and read.

### O10. Multiplication up to homotopy, powers and additive-group Ext

**Label:** `sec:operations-powers`. **Primary:**137/065–074;136/337–376. **Purpose:** distinguish a partial product with one closed input, a lax monoidal coefficient functor, a product on all cochains, and full coherent power operations. Explain Alexander–Whitney, shuffle and the symmetric-group resolution that measures higher coherence.

**Required examples:** the two orders of an edge/vertex Alexander–Whitney product; the weight-two torus product; the false Sq¹Sq² formula tested on RP∞; nonlinear décalage with shift equal to polynomial degree; a small bar complex and the two Bockstein conventions; Frobenius semilinearity P¹(tu)=t^p u^p; why W₂ is an abelian-sheaf extension but not an F_p-module-sheaf extension.

**Literature:** Dold–Puppe, Steenrod–Epstein, Cartan, Milnor, Illusie and Breen with exact locators; Horel/Mandell for the carefully scoped homotopy reconstruction. C has identified Breen, *Extensions du groupe additif*, IHÉS48(1978), p40 and Theorem1.3 p47, as the source correcting the final exponent to v_p(j)+1 over F_p. Its hypotheses, side of Frobenius action, stable range and proof dependencies must be carried over from C's actual source comparison. The manuscript's v_p(i) formula is not silently repaired without explaining this comparison.

**Open end:** a sequence of individual homotopies is not a complete coherence theorem; unspecified stable ranges and Yoneda products remain questions at the level recorded by the source.

### O11. Analyzers and coherent unary algebra

**Label:** `sec:operations-analyzers`. **Primary:**153/002,003,006,008,010. **Purpose:** distinguish pointwise ring operations from substitution, then build constants, augmentation, co-operations and plethystic composition in that order. Do not guess that the manuscript's W_k denotes classical Witt vectors.

**Required examples:** F(T)=T² disproves inner additivity; P=P₀⊕P⁰ is an additive rather than product-ring splitting; finite differences give the binomial basis; b₂²=b₂+6b₃+6b₄ and b₂∘b₂=3b₃+3b₄; the64-element analyzer F₂[T]/((T²−T)³) satisfies existential separated formulas but fails compatible plethory coherence; the zero-constant PD analyzer needs unitalized tensor targets for coaddition.

**Results:** SA20 B.006,B.007,B.010,B.011. **Literature:** Borger–Wieland Definitions1.1,1.3,1.8–1.10 and §§2.11–2.14; Roby for law versus value distinctions. **Open end:** faithful evaluation and unique tensor realization are hypotheses, not consequences of the unary axioms.

### O12. Integer-valued polynomials and the tensor-descent problem

**Label:** `sec:operations-integer-valued`. **Primary:**153/004,010. **Purpose:** separate existence and uniqueness of tensor expressions for F(X+Y),F(XY), and distinguish fraction-field inclusions from arbitrary coefficient extensions.

**Required examples:** F₂⊂F₄ and the nonzero tensor (αq)⊗q−q⊗(αq) killed by polynomial evaluation; the valid free-basis proof over a fraction field; the finite dual-basis extension; the glued two-branch local domain giving a multiplicative existence obstruction; a DVR Newton basis; conductor indicators and projective gluing for the recent freeness result; the mixed derivative1/π example separating WPC from APC.

**Results:** anchored SA20 B.016 plus B.008,B.009,B.015,B.018,B.019; Jiang et al., Theorem3.4;2611.00937v3 TheoremA; Tran–Nguyen2609.05891. **Literature:** Elliott2010 is a statement summary, not a substitute for missing proofs; the withdrawn2015 preprint is not a proof source; Bhargava Theorem14/Corollary3 and the precise local-projective/normalization inputs retain their actual scoped checks. Root subsequently read the full B.055–B.062 dependency arguments and original classical inputs, preserved the original writer freeze, and added the substantive B.062 classification proof through epimorphic splitting, nilpotent detection, affine punctured spectra and finite differences. The new root exposition awaits a different-instance audit; canonical acceptance is not inferred from this extension.

### O13. Why the numerical coefficient deformation does not lift these cochains

**Label:** `sec:operations-numerical-lifts`. **Primary connection:**136 weighted PD forms and shadows;153 binomial operations. **Research source:** E_IIIB_10_NUMERICAL, *An obstruction to numerical lifts of Cartan's divided-power cochains*, currently listed in PAPERS.tsv as in preparation.

State TheoremA for arbitrary exhaustively filtered Int(Z)-modules M_i with gr M_i=I_i and F_(−1)=0: every filtered R-bilinear M₁×M₁→M₂ vanishes. Explain the adapted integral bases, factorial denominator control, auxiliary prime and degree-(p−1) polynomial with p roots. Then state TheoremB with its precise derived filtration, coefficient, naturality and graded-product conditions. The circle and torus produce the two filtered modules and the nonzero bottom product2.

**Required examples:** all pairings J_N×J_M→J_L (Proposition4.1); the T=2 weight-four contradiction; explicit circle differential with coefficient sum; torus fundamental cycle B−A and cross-product2; I₁ versus shifted S distinguished by T acting as2 versus1. **Literature:** Cartan §7; KSZ Definition2.50/Remark2.52/Example2.60; Horel Theorems5.4/6.1; AHKN Theorem7.32/Remark7.33; Hedenlund–Moulinos Proposition5.17(2); Moulinos Proposition10.1. These positive constructions have different filtered objects or associated gradeds, so the negative result must not be presented as a refutation of them.

The planner read both main statements and the proof overview, plus all of the evaluation-ideal and circle/torus example section. The full module and derived-cochain proofs still require direct reading and an independent section audit before final certification.

### O14. Supports, crosslinks and remaining programme

**Label:** `sec:operations-supports`. Keep the mathematical content of reused leaves visible through the relevant established sections, without treating scan order as a continuous proof or re-stating theorems already taught elsewhere. Néron models, finite/toric parts and monodromy point back to the Barsotti–Tate, crystalline and arithmetic-duality chapters; the rational-homotopy leaves support O6/O10. The uniformization split-bundle question, K-theory/Gersten leaf and nonabelian-period example deserve explicit small units or placement notes with their actual status.

Cote130 stays at `sec:arithmetic-duality`: the component correction differs from the full local symbol; separated Picard quotients are essential; the rank formula counts base points and includes reducible-fibre corrections; quasi-functions have sheaf and obstruction-map hypotheses. II.9 can refer to these as examples of why coefficient categories, local/global passage and omitted corrections matter. It does not absorb either130 anchor or repeat the height theorem.

## Anchor and result inventory policy

The exact II.9 anchor census is 27 rows:3 for133,15 for136,8 for137 and1 for153, representing15 distinct `our_id` values. The two130 rows belong to II.8 and are retained as crosslinks. The proposed anchor-assignment file preserves each individual row's cote/scan and records the175/177 defect; the result inventory deduplicates mathematical statements by their exact IDs. Additional main results and supporting results of ours are separately listed rather than inferred from the anchor count.

Source-reported statuses, inherited checks and new checks are distinct. A current planner's reading of an old proof-check dossier is not a new independent proof check. Where the restored package lacks a research source, its status remains an inherited report until the source is recovered. C is completing136's source comparison separately; its exact statement/proof dispositions must replace index-only summaries in the final inventory.

The restored 91b research archive now contains the full SA09 and SA20 manuscripts, and the RESLIB algebra/crystalline exports contain actual statement-and-proof records for SA17 and 79 SA08 units. This replaces the earlier source-availability gap for those records. The anchored SA08 B-02,B-04,B-06,B-13,B-15 and A001–A014 are still absent from the extraction; complete intake summaries are available but do not constitute their full proofs. C has directly read all 35 assigned early SA08 proof units (C01–C07, D001–D021, D006E/D006M and B601–B605); the later 44-unit supplement is at statement-reading stage. These are new editorial source readings, not duplicated primary-page rows or automatically duplicated proof-check events.

## Field and source-reading programme

The supplied73-work field catalogue has no direct title match for the central analyzer/PD-cochain line. Nearby works include2611.00271 (supergeometric Gysin sequences),2611.00532 (cohesive2-topoi) and2611.01086 (torus-action face posets). Their catalogue abstracts were read for placement, but their complete papers have not been read by this planner; they must not be counted as completed FIELD decisions from this screening alone. They belong to the global field reading queue unless another assigned reader has completed them. General engineering/observer papers2612.00326 and2612.00141 are not a substitute for primary mathematical sources on these operations.

Directly relevant recent items outside that supplied list are already identified in the inherited153 dossier:2611.00937v3, arXiv2609.05891v1 and arXiv2605.25259v2. The first is an unrefereed Hexagon paper with a complete inherited proof reading; the second has a complete inherited eight-page reading; the third was read only at §3.4/Theorem3.4. The present planner has freshly checked official arXiv metadata for2605.25259v2,2610.12839v1 and2211.02349v2; the2609.05891 abstract endpoint returned an access error and supplies no new verification.

Fresh searches on4December2026 used the strong search engine with60/90-day filters for divided-power cochains, derived plethystic algebra, integer-valued plethories and Grothendieck–Witt λ operations. The useful new confirmed source is AHKN2610.12839v1, submitted9October2026; older Richter/PD-operad results are background leads, not new-this-week claims. A failure to find a later item is not proof of literature completeness. The search log records exact queries and destinations; each final line-of-thought unit still needs its source/proof and freshness pass before PartE.

## Writing and audit gates

1. Root first approves completion of the independent audit of the book's first section. Until then this agent prepares source readings, inventories and outline only.
2. Before writing O1–O14, the writer reads the actual primary pages used by that unit and the exact research/classical statements and proof passages relied on. These editorial re-readings do not duplicate Part-A rows.
3. Each worked example above is expanded in the chapter with its actual input, calculation, output and implication; naming the example does not complete the unit.
4. The final statement appears once at its assigned label. Crosslinks refer to that label rather than restate it.
5. An independent reader audits every proposed record against the completed prose and its sources. Source omissions, incorrect statuses and incomplete proof explanations cause revision before the unit is marked complete.


## Primary-page routing

All2,196 individually authored rows in `READING.tsv` are retained. Their section labels name the chapters above; the detailed mathematical units specify their finer destinations. Covers, duplicate versions and reused supports keep their individually stated reasons. No additional primary reading row is manufactured from the plan.


## Every anchor relation

There are129 relations, including repeated identifiers with different relations. The final result register may state an identical result once, but the audit must check every relation below.


| Result identifier | Cote / scan | Relation | Chapter destination |
| --- | --- | --- | --- |
| E:OBJ_H037:finite-normalization | 100/3 | answers | sec:barsotti-tate |
| E:OBJ_H037:full-faithfulness | 100/3 | answers | sec:barsotti-tate |
| E:OBJ_H037:h037-1 | 100/3 | answers | sec:barsotti-tate |
| E:OBJ_H037:h037-56 | 100/3 | same | sec:barsotti-tate |
| E:POLISH_CRISTAUX:thm:reduced | 100/3 | refutes | sec:barsotti-tate |
| E:RESEARCH_SA15:thm:C-RD11 | 100/3 | refutes | sec:barsotti-tate |
| E:OBJ_H037:h037-7 | 100/4 | answers | sec:barsotti-tate |
| E:OBJ_H037:h037-8 | 100/4 | answers | sec:barsotti-tate |
| E:OBJ_H037:h037-11 | 100/5 | answers | sec:barsotti-tate |
| E:OBJ_H037:h037-15 | 100/9 | answers | sec:barsotti-tate |
| E:RESEARCH_SA15:thm:C-RD11 | 100/11 | refutes | sec:barsotti-tate |
| E:OBJ_H037:h037-116 | 100/13 | answers | sec:barsotti-tate |
| E:OBJ_H037:h037-19 | 100/15 | answers | sec:barsotti-tate |
| E:RESEARCH_SA15:thm:C-RD10 | 100/17 | refutes | sec:barsotti-tate |
| E:OBJ_H037:h037-23 | 100/21 | answers | sec:barsotti-tate |
| E:OBJ_H037:h037-82 | 100/22 | same | sec:barsotti-tate |
| E:OBJ_H037:h037-83 | 100/22 | answers | sec:barsotti-tate |
| E:OBJ_H037:h037-84 | 100/22 | same | sec:barsotti-tate |
| E:OBJ_H037:h037-24 | 100/23 | answers | sec:barsotti-tate |
| E:OBJ_H037:h037-25 | 100/23 | answers | sec:barsotti-tate |
| E:OBJ_H037:h037-26 | 100/25 | answers | sec:barsotti-tate |
| E:OBJ_H037:h037-30 | 100/27 | answers | sec:barsotti-tate |
| E:OBJ_H037:h037-68 | 100/27 | answers | sec:barsotti-tate |
| E:OBJ_H037:h037-72 | 100/27 | answers | sec:barsotti-tate |
| E:OBJ_H037:h037-32 | 100/31 | answers | sec:barsotti-tate |
| E:OBJ_H037:h037-34 | 100/33 | answers | sec:barsotti-tate |
| E:OBJ_H037:h037-35 | 100/35 | answers | sec:barsotti-tate |
| E:OBJ_H037:h037-36 | 100/35 | answers | sec:barsotti-tate |
| E:OBJ_H037:h037-37 | 100/37 | answers | sec:barsotti-tate |
| E:OBJ_H037:h037-38 | 100/39 | answers | sec:barsotti-tate |
| E:OBJ_H037:h037-114 | 100/41 | answers | sec:barsotti-tate |
| E:OBJ_H037:h037-39 | 100/41 | answers | sec:barsotti-tate |
| E:OBJ_H037:h037-41 | 100/43 | answers | sec:barsotti-tate |
| E:OBJ_H037:h037-73 | 100/43 | answers | sec:barsotti-tate |
| E:OBJ_H037:h037-46 | 100/48 | same | sec:barsotti-tate |
| E:OBJ_H037:h037-46 | 100/48 | rests_on | sec:barsotti-tate |
| E:OBJ_H037:h037-47 | 100/48 | answers | sec:barsotti-tate |
| E:OBJ_H037:h037-50 | 100/50 | answers | sec:barsotti-tate |
| E:OBJ_H037:h037-48 | 100/52 | answers | sec:barsotti-tate |
| E:OBJ_H037:h037-51 | 100/52 | answers | sec:barsotti-tate |
| E:OBJ_H037:h037-52 | 100/52 | answers | sec:barsotti-tate |
| E:OBJ_H037:h037-53 | 100/53 | same | sec:barsotti-tate |
| E:OBJ_H037:h037-54 | 100/53 | answers | sec:barsotti-tate |
| E:RESEARCH_SA05:prop:B-continuity | 12/65 | refutes | sec:motives |
| E:RESEARCH_SA17:B:Delta | 129/94 | answers | sec:barsotti-tate |
| E:RESEARCH_SA17:B:crystal-counterexamples | 129/114 | refutes | sec:barsotti-tate |
| WB-0042.000 | 129/114 | rests_on | sec:barsotti-tate |
| WB-0042.000 | 129/114 | answers | sec:barsotti-tate |
| E:RESEARCH_SA17:D:local | 130/4 | rests_on | sec:arithmetic-duality |
| E:RESEARCH_SA17:D:rank | 130/14 | rests_on | sec:arithmetic-duality |
| E:CUE_GCT:G-02 | 133/6 | rests_on | sec:operations |
| E:RESEARCH_SA17:C:char2_boundary | 133/6 | rests_on | sec:operations |
| E:CUE_GCT:G-01 | 133/19 | rests_on | sec:operations |
| E:RESEARCH_SA08:sa08:C01 | 136/80 | rests_on | sec:operations |
| E:RESEARCH_SA08:sa08:C07 | 136/121 | refutes | sec:operations |
| E:RESEARCH_SA08:B-02 | 136/162 | refutes | sec:operations |
| E:RESEARCH_SA08:B-02 | 136/166 | refutes | sec:operations |
| E:RESEARCH_SA08:B-02 | 136/170 | refutes | sec:operations |
| E:RESEARCH_SA08:B-02 | 136/172 | refutes | sec:operations |
| E:RESEARCH_SA08:B-15 | 136/174 | refutes | sec:operations |
| E:RESEARCH_SA08:B-15 | 136/175 | refutes | sec:operations |
| E:RESEARCH_SA08:B-15 | 136/176 | refutes | sec:operations |
| E:RESEARCH_SA08:B-15 | 136/177 | refutes | sec:operations |
| E:RESEARCH_SA08:B-04 | 136/178 | refutes | sec:operations |
| E:RESEARCH_SA08:B-15 | 136/178 | refutes | sec:operations |
| E:RESEARCH_SA08:B-06 | 136/180 | refutes | sec:operations |
| E:RESEARCH_SA08:B-02 | 136/186 | refutes | sec:operations |
| E:RESEARCH_SA08:B-13 | 136/208 | refutes | sec:operations |
| E:RESEARCH_SA09:A4.4 | 137/14 | refutes | sec:operations |
| E:RESEARCH_SA09:A4.4 | 137/15 | refutes | sec:operations |
| E:RESEARCH_SA09:A2.5 | 137/49 | refutes | sec:operations |
| E:RESEARCH_SA09:A2.5 | 137/50 | refutes | sec:operations |
| E:RESEARCH_SA09:A2.5 | 137/51 | refutes | sec:operations |
| E:RESEARCH_SA09:A1.6 | 137/84 | refutes | sec:operations |
| E:RESEARCH_SA09:A1.8 | 137/85 | refutes | sec:operations |
| E:RESEARCH_SA09:A1.8 | 137/86 | refutes | sec:operations |
| E:RESEARCH_SA06:E.2e | 14/3 | refutes | sec:cycles-standard |
| E:RESEARCH_SA06:E.2b | 14/11 | refutes | sec:cycles-standard |
| E:RESEARCH_SA06:C.1b | 14/44 | refutes | sec:cycles-standard |
| E:RESEARCH_SA06:C.4b | 14/64 | refutes | sec:cycles-standard |
| WB-0017.000 | 14/68 | rests_on | sec:cycles-standard |
| E:RESEARCH_SA06:C.3f | 14/108 | refutes | sec:cycles-standard |
| E:RESEARCH_SA06:A.5c | 15/36 | refutes | sec:motives |
| E:RESEARCH_SA06:A.1a | 15/54 | refutes | sec:motives |
| E:RESEARCH_SA06:A.1f | 15/56 | refutes | sec:motives |
| E:VOL_III_A_MOTIVES_papers:prop-deuring-trace-zero-descent | 15/56 | rests_on | sec:motives |
| WB-0025.000 | 15/100 | answers | sec:motives |
| WB-0025.000 | 15/100 | rests_on | sec:motives |
| E:RESEARCH_SA05:prop:B-integral-errors | 15/173 | refutes | sec:motives |
| WB-0097.000 | 15/207 | rests_on | sec:motives |
| E:RESEARCH_SA07:E.1.2 | 15/221 | refutes | sec:motives |
| WB-0097.000 | 15/221 | rests_on | sec:motives |
| WB-0097.000 | 15/223 | rests_on | sec:motives |
| WB-0097.000 | 15/223 | answers | sec:motives |
| E:RESEARCH_SA20:B.016 | 153/4 | refutes | sec:operations |
| E:JAC1964:jac:P02 | 16/33 | rests_on | sec:cycles-standard |
| E:SIGN_NEXT:SN-10 | 16/40 | rests_on | sec:cycles-standard |
| WB-0001.009 | 16/40 | answers | sec:cycles-standard |
| E:C44_POS:c44:fermat-square-primitive | 16/49 | rests_on | sec:cycles-standard |
| WB-0001.000 | 16/49 | answers | sec:cycles-standard |
| WB-0001.000 | 16/49 | rests_on | sec:cycles-standard |
| E:SIGN_NEXT:prop:literal-critical-fails | 16/50 | refutes | sec:cycles-standard |
| E:VOL_III_A_MOTIVES:cor-power-critical | 16/50 | rests_on | sec:cycles-standard |
| E:RESEARCH_SA23:cat:J8 | 161-5/23 | refutes | sec:barsotti-tate |
| E:DOSSIER_EGA_SGA:D11-20002 | 162-6/3 | rests_on | sec:arithmetic-duality |
| E:DOSSIER_EGA_SGA:D11-20001 | 162-6/5 | rests_on | sec:arithmetic-duality |
| E:RESEARCH_SA07:B.1.3 | 18/5 | refutes | sec:motives |
| E:RESEARCH_SA07:B.4.4 | 18/6 | refutes | sec:motives |
| WB-0043.000 | 18/11 | answers | sec:motives |
| WB-0043.000 | 18/11 | rests_on | sec:motives |
| E:RESEARCH_SA07:D.5.2 | 18/55 | refutes | sec:motives |
| E:RESEARCH_SA07:D.5.3 | 18/61 | refutes | sec:motives |
| WB-0076.000 | 4/3 | rests_on | sec:crystals |
| E:C44_POS:thm:final-th5 | 44/4 | rests_on | sec:cycles-standard |
| E:HODGE_SIGN:AR-01 | 44/4 | refutes | sec:cycles-standard |
| E:JAC1964:H9-C1 | 44/4 | refutes | sec:cycles-standard |
| E:JAC1964:jac:P02 | 44/4 | answers | sec:cycles-standard |
| E:RESEARCH_SA14_SA19:J5 | 44/4 | refutes | sec:cycles-standard |
| E:SIGN_NEXT:SN-44-01 | 44/4 | refutes | sec:cycles-standard |
| E:VOL_III_A_MOTIVES:cor-height-nonmiddle | 44/4 | rests_on | sec:cycles-standard |
| E:JAC1964:jac:P05 | 44/6 | corrects | sec:cycles-standard |
| E:C44_POS:c44:weil-gram | 44/8 | rests_on | sec:cycles-standard |
| E:JAC1964:jac:P03 | 44/9 | rests_on | sec:cycles-standard |
| E:DP_MULT:DP16 | 47/9 | rests_on | sec:fourier-duality |
| WB-0067.000 | 6/6 | rests_on | sec:crystals |
| E:RESEARCH_SA15:prop:DE-old-site | 7/18 | refutes | sec:crystals |
| E:RESEARCH_SA15:thm:DE-old-Gm | 7/18 | refutes | sec:crystals |
| WB-0100.000 | 7/18 | answers | sec:crystals |
| WB-0074.007 | 8/44 | rests_on | sec:crystals |


## The twenty standalone projects

The listed section is the principal home. Every main theorem is individually inventoried by its writer; overlap with the larger manuscripts is resolved by a single statement and explicit cross-reference.


| Project | Title | Public status | Principal section |
| --- | --- | --- | --- |
| E_IIIA_01_PERIODS | Grothendieck's strong transcendence prediction: a dimension formula and elliptic counterexamples | 2612.00002v2 | sec:periods |
| E_IIIA_02_HEIGHTS | Grothendieck's 1964 programme on algebraic cycles: incidence signs, fixed parts and corrected heights | In preparation | sec:geometric-heights |
| E_IIIA_03_INCIDENCE | Integral autoduality for Murre's incidence correspondence: a characteristic-five obstruction | 2612.00003v1 | sec:incidence |
| E_IIIA_04_SURFACES | The divisor Tate conjecture on simply connected surfaces, after Yuan | 2612.00004v2 | sec:cycles-standard |
| E_IIIA_05_PLACES | Grothendieck's question on integral motives and archimedean places | 2612.00013v1 | sec:integral-places |
| E_IIIA_06_JACOBIANS | Voisin's splitting question for abelian varieties and Grothendieck's integral inverses | 2611.01067v3 | sec:jacobian-inverses |
| E_IIIA_07_LOCAL | Grothendieck's local Lefschetz conjectures for algebraic cycles | In preparation | sec:local-cycles |
| E_IIIA_08_CHOW | Finite tests for Grothendieck's point-and-diagonal Chow relations | In preparation | sec:chow-relations |
| E_IIIA_09_BRAUER | Tate's divisor conjecture, arithmetic Brauer groups and abelian torsors | In preparation | sec:cycles-standard |
| E_IIIA_10_HEIGHTS | Every finite Artin--Mazur height over prime fields, after Kawakami, Takamatsu and Yoshikawa | In preparation | sec:motivic-realizations |
| E_IIIB_01_LIFTING | Corrections to Caradot--Lin's lifting and freeness assertions for divided-power differential graded algebras | In preparation | sec:operations-integral-repair |
| E_IIIB_02_REDUCED | A reduced counterexample to Grothendieck's full-faithfulness question for Dieudonné crystals | 2611.01501v1 | sec:dieudonne-reconstruction |
| E_IIIB_03_LUBINTATE | Grothendieck's two Lubin-Tate lattices and their elementary divisors | 2612.00023v1 | sec:lubin-tate-lattices |
| E_IIIB_04_DERIV | Divisibility of invariant derivatives on formal groups and cyclic displays, on a question of Katz | In preparation | sec:lubin-tate-lattices |
| E_IIIB_05_POINCARE | Denominators and exact radii of Poincaré splittings on Honda formal groups, after Mumford and Zink | In preparation | sec:lubin-tate-lattices |
| E_IIIB_06_WEAKLEF | Counterexamples to integral weak Lefschetz in Grothendieck's Cristaux, after Raynaud and Mukai | 2612.00022v2 | sec:integral-lefschetz |
| E_IIIB_07_STABLE | Grothendieck's Frobenius-stable Lefschetz formula for every smooth ample divisor, after Ogus | In preparation | sec:integral-lefschetz |
| E_IIIB_08_ORDINARY | Grothendieck's comparison of infinitesimal crystals and stratifications, after Jiang | 2612.00027v2 | sec:infinitesimal-sites |
| E_IIIB_09_WEAKFORMAL | Integral and rational cohomology of Grothendieck's weak-formal site | 2612.00012v2 | sec:weak-formal |
| E_IIIB_10_NUMERICAL | An obstruction to numerical lifts of Cartan's divided-power cochains | In preparation | sec:operations-numerical-lifts |


## The twelve actual volume manuscripts

The following theorem-environment inventory is a locating aid, not a declaration that all these environments are main theorems. The writers distinguish principal results from supporting proof steps by reading the actual manuscripts. Every principal result must receive its own result row and explanation; dependent technical statements enter the proof where they are used.


### VOL_III_A_MOTIVES_papers_axes.tex

| Identifier | Source line | Caption | Principal section |
| --- | --- | --- | --- |
| thm-axes-density | 87 | Uncaptioned theorem; exact statement in the manuscript | sec:cycles-standard |
| thm-axes-transfer | 106 | Transfer from the ambient powers | sec:cycles-standard |
| thm-axes-all-ample-cm-centres | 896 | Uncaptioned theorem; exact statement in the manuscript | sec:cycles-standard |
| thm-axes-centred-surface-markings | 973 | Uncaptioned theorem; exact statement in the manuscript | sec:cycles-standard |
| thm-axes-nonlifting-plane | 1112 | Uncaptioned theorem; exact statement in the manuscript | sec:cycles-standard |
| thm-axes-surface-degree-gap | 1139 | Uncaptioned theorem; exact statement in the manuscript | sec:cycles-standard |
| thm-axes-abstract-jets | 1183 | Uncaptioned theorem; exact statement in the manuscript | sec:cycles-standard |
| thm-axes-quadratic-degree | 1236 | Uncaptioned theorem; exact statement in the manuscript | sec:cycles-standard |
| thm-axes-quadratic-support | 1279 | Uncaptioned theorem; exact statement in the manuscript | sec:cycles-standard |
| thm-axes-lift-degree-scales | 1314 | Uncaptioned theorem; exact statement in the manuscript | sec:cycles-standard |
| thm-axes-small-ramification | 1371 | A support at finite order | sec:cycles-standard |
| thm-axes-allram-generic | 1445 | Nonlifting in every finite congruence class | sec:cycles-standard |
| thm-axes-septic | 1493 | Uncaptioned theorem; exact statement in the manuscript | sec:cycles-standard |
| thm-axes-septic-generator | 1552 | Uncaptioned theorem; exact statement in the manuscript | sec:cycles-standard |
| thm-axes-septic-all-signs | 1636 | Uncaptioned theorem; exact statement in the manuscript | sec:cycles-standard |
| thm-axes-quaternionic-cone | 1689 | Uncaptioned theorem; exact statement in the manuscript | sec:cycles-standard |
| thm-axes-crystalline-period-locus | 1788 | Uncaptioned theorem; exact statement in the manuscript | sec:cycles-standard |
| thm-ssw-heights | 1884 | The original height on an elliptic power | sec:cycles-standard |
| thm-ssw-ordinary | 1902 | An ordinary sixfold with three prescribed surfaces | sec:cycles-standard |
| thm-c4a-axis | 2504 | Four prescribed surfaces on an axis | sec:cycles-standard |


### VOL_III_A_MOTIVES_papers_local.tex

| Identifier | Source line | Caption | Principal section |
| --- | --- | --- | --- |
| thm-local-residue-characterization | 43 | Uncaptioned theorem; exact statement in the manuscript | sec:local-cycles |
| thm-local-split-cusp | 60 | Uncaptioned theorem; exact statement in the manuscript | sec:local-cycles |
| thm-local-ordinary-injection | 166 | Uncaptioned theorem; exact statement in the manuscript | sec:local-cycles |
| thm-local-positive-surj | 245 | Uncaptioned theorem; exact statement in the manuscript | sec:local-cycles |
| thm-local-mukai-vector | 291 | Uncaptioned theorem; exact statement in the manuscript | sec:local-cycles |
| thm-local-separated-quintic | 353 | Uncaptioned theorem; exact statement in the manuscript | sec:local-cycles |
| thm-local-snc-alb | 390 | Uncaptioned theorem; exact statement in the manuscript | sec:local-cycles |
| thm-local-nonvanishing | 468 | Uncaptioned theorem; exact statement in the manuscript | sec:local-cycles |
| thm-local-restriction-ranges | 483 | Ordinary restriction in higher codimension | sec:local-cycles |
| thm-local-integral-join | 1292 | A correspondence on a suspended hypersurface | sec:local-cycles |
| thm-local-full-jacobian-cokernel | 1895 | A whole Jacobian in the ordinary restriction cokernel | sec:local-cycles |
| thm-local-integral-positive-kernel | 3577 | Uncaptioned theorem; exact statement in the manuscript | sec:local-cycles |
| thm-local-snc-component-families | 4205 | An intrinsic component-family criterion | sec:local-cycles |
| thm-local-resolved-albanese | 4554 | Degree and Albanese reduction in every resolved dimension | sec:local-cycles |
| thm-local-bounded-fibre | 4994 | Uncaptioned theorem; exact statement in the manuscript | sec:local-cycles |
| thm-local-finite-threefold | 5048 | Uncaptioned theorem; exact statement in the manuscript | sec:local-cycles |
| thm-local-swept-threefold | 5155 | Uncaptioned theorem; exact statement in the manuscript | sec:local-cycles |
| thm-local-torsionfree-ci | 5179 | Uncaptioned theorem; exact statement in the manuscript | sec:local-cycles |
| thm-local-veronese-exact | 5280 | Integral Chow group of a local Veronese cone | sec:local-cycles |
| thm-local-fermat-quartic-exact | 5444 | The completed Fermat-quartic cone | sec:local-cycles |
| thm-local-smooth-all-r | 5630 | Uncaptioned theorem; exact statement in the manuscript | sec:local-cycles |
| thm-local-fermat-good-reductions | 5750 | Uncaptioned theorem; exact statement in the manuscript | sec:local-cycles |
| thm-local-abelian-exceptional | 5780 | Uncaptioned theorem; exact statement in the manuscript | sec:local-cycles |
| thm-local-weyl-abelian | 5904 | Uncaptioned theorem; exact statement in the manuscript | sec:local-cycles |
| thm-local-abelian-effective | 5963 | Uncaptioned theorem; exact statement in the manuscript | sec:local-cycles |
| thm-local-fermat-quadrangle | 6055 | Uncaptioned theorem; exact statement in the manuscript | sec:local-cycles |
| thm-local-exceptional-retraction | 6094 | Uncaptioned theorem; exact statement in the manuscript | sec:local-cycles |
| thm-local-negative-k-families | 6166 | Uncaptioned theorem; exact statement in the manuscript | sec:local-cycles |
| thm-local-zariski-jacobian-pencil | 6217 | Uncaptioned theorem; exact statement in the manuscript | sec:local-cycles |
| thm-local-hesse-three | 6308 | Uncaptioned theorem; exact statement in the manuscript | sec:local-cycles |
| thm-local-hesse-strict | 6332 | Uncaptioned theorem; exact statement in the manuscript | sec:local-cycles |
| thm-local-hesse-trait-primary | 6434 | Uncaptioned theorem; exact statement in the manuscript | sec:local-cycles |
| thm-local-all-cubic-ordinary-small | 6454 | Uncaptioned theorem; exact statement in the manuscript | sec:local-cycles |
| thm-local-index-one-line-generation | 6478 | Uncaptioned theorem; exact statement in the manuscript | sec:local-cycles |
| thm-local-index-one-finite-evaluation | 6573 | Uncaptioned theorem; exact statement in the manuscript | sec:local-cycles |
| thm-local-all-fano-ci-small | 6679 | Uncaptioned theorem; exact statement in the manuscript | sec:local-cycles |
| thm-local-generic-threefold-correspondences | 6899 | Uncaptioned theorem; exact statement in the manuscript | sec:local-cycles |
| thm-local-small-curve-motive | 7202 | Uncaptioned theorem; exact statement in the manuscript | sec:local-cycles |
| thm-local-one-realization-pencil | 7283 | Uncaptioned theorem; exact statement in the manuscript | sec:local-cycles |
| thm-local-arbitrary-cubic-deformation | 7501 | Uncaptioned theorem; exact statement in the manuscript | sec:local-cycles |
| thm-local-jacobian-ring-threshold | 7670 | Uncaptioned theorem; exact statement in the manuscript | sec:local-cycles |
| thm-local-uniform-ci-threshold | 7942 | Uncaptioned theorem; exact statement in the manuscript | sec:local-cycles |
| thm-local-k3-cone-integral | 8105 | Integral comparison for a completed K3 cone | sec:local-cycles |


### VOL_III_A_MOTIVES_papers_tate_brauer.tex

| Identifier | Source line | Caption | Principal section |
| --- | --- | --- | --- |
| thm-surface-criterion | 79 | Simply connected surface criterion | sec:cycles-standard |
| thm-brauer-kummer-all-bases | 143 | Kummer comparison over an arbitrary finite-type base | sec:cycles-standard |
| thm-brauer-prime-uniform-equivalence | 191 | A universal Brauer formulation of surface Tate | sec:cycles-standard |
| thm-brauer-torsor-lattice | 213 | The localized torsor lattice | sec:cycles-standard |
| thm-affine-line-torsors | 233 | Uncaptioned theorem; exact statement in the manuscript | sec:cycles-standard |
| thm-brauer-slope-covers | 465 | Uncaptioned theorem; exact statement in the manuscript | sec:cycles-standard |
| thm-brauer-relative-period | 753 | Relative curves of finite Picard period on an arbitrary base | sec:cycles-standard |
| thm-brauer-affine-bases | 1357 | Uncaptioned theorem; exact statement in the manuscript | sec:cycles-standard |
| thm-brauer-wild-all-affines | 1483 | Uncaptioned theorem; exact statement in the manuscript | sec:cycles-standard |
| thm-brauer-affine-multiplicative | 1520 | Uncaptioned theorem; exact statement in the manuscript | sec:cycles-standard |
| thm-brauer-bounded-wild-remainder | 1585 | Uncaptioned theorem; exact statement in the manuscript | sec:cycles-standard |
| thm-brauer-wild-shears | 1833 | All shears after affine extension | sec:cycles-standard |
| thm-brauer-elliptic-bsd-test | 1863 | An infinite-period test for elliptic Birch--Swinnerton-Dyer | sec:cycles-standard |
| thm-brauer-elliptic-global-converse | 1898 | Elliptic schemes over all bases and elliptic curves over global fields | sec:cycles-standard |
| thm-brauer-modular-inflation | 1955 | Comparison with one global function field | sec:cycles-standard |
| thm-brauer-relative-saturation | 2000 | The saturation obstruction for genus-one families | sec:cycles-standard |
| thm-brauer-surface-full-lattice | 2047 | The full Brauer group modulo torsion on a surface | sec:cycles-standard |
| thm-brauer-abelian-shear-tate | 2130 | Zero-relative-Brauer tests for divisor Tate | sec:cycles-standard |
| thm-brauer-finite-torus-transform | 2155 | Restriction of scalars along a power map | sec:cycles-standard |
| thm-brauer-seminormal-norm | 2211 | Seminormality detected by an abelian torsor group | sec:cycles-standard |
| thm-brauer-exact-seminormal-height | 2251 | The exact cyclic decomposition on every affine base | sec:cycles-standard |
| thm-brauer-variable-wild-curves | 2651 | Varying abelian schemes on affine curves | sec:cycles-standard |
| thm-brauer-poincare-edge | 2726 | The two obstructions to lifting an edge class | sec:cycles-standard |
| thm-brauer-elliptic-cylinder-periods | 2813 | Uncaptioned theorem; exact statement in the manuscript | sec:cycles-standard |
| thm-brauer-ordinary-cartier | 2986 | Uncaptioned theorem; exact statement in the manuscript | sec:cycles-standard |
| thm-brauer-universal-ordinary-cylinder | 3066 | Uncaptioned theorem; exact statement in the manuscript | sec:cycles-standard |
| thm-brauer-ordinary-surface-cylinder | 3202 | Uncaptioned theorem; exact statement in the manuscript | sec:cycles-standard |
| thm-brauer-elliptic-cylinder-classification | 3302 | Uncaptioned theorem; exact statement in the manuscript | sec:cycles-standard |
| thm-brauer-all-affine-primary-edge | 3592 | Uncaptioned theorem; exact statement in the manuscript | sec:cycles-standard |
| thm-brauer-seminormal-elliptic-cylinder | 3631 | Uncaptioned theorem; exact statement in the manuscript | sec:cycles-standard |
| thm-brauer-arithmetic-corank | 3681 | Uncaptioned theorem; exact statement in the manuscript | sec:cycles-standard |
| thm-brauer-finite-support | 3832 | Uncaptioned theorem; exact statement in the manuscript | sec:cycles-standard |
| thm-brauer-two-boundary | 3880 | Two boundary components | sec:cycles-standard |
| thm-brauer-snc-regulator | 3931 | The pairwise primitive spaces | sec:cycles-standard |
| thm-brauer-surface-supported-chow | 4012 | Generic support on a surface | sec:cycles-standard |


### VOL_III_B_CRYSTALS_papers_01_hypersurface.tex

| Identifier | Source line | Caption | Principal section |
| --- | --- | --- | --- |
| thm-p1-threshold | 94 | Sharp point-count residue threshold | sec:hypersurface-monodromy |
| thm-p1-joint | 110 | Independent cubic-boundary monodromy | sec:hypersurface-monodromy |
| thm-p1-images | 121 | Exact images and an invariant covector | sec:hypersurface-monodromy |
| thm-p1-plane-images | 133 | Full plane-curve monodromy | sec:hypersurface-monodromy |
| thm-p1-higher-images | 145 | All higher-dimensional images | sec:hypersurface-monodromy |
| thm-p1-distribution | 264 | Frobenius classes and exact residue frequencies | sec:hypersurface-monodromy |
| thm-p1-rational-torsion | 301 | Rational $p$-torsion in plane curves | sec:hypersurface-monodromy |
| thm-p1-ample-residues | 380 | Every residue in every open | sec:hypersurface-monodromy |
| thm-p1-ample-isolation | 2019 | An order test for all traces | sec:hypersurface-monodromy |
| thm-p1-ambient-effective-monodromy-matrices | 2719 | Uncaptioned theorem; exact statement in the manuscript | sec:hypersurface-monodromy |
| thm-p1-ambient-perfect-field-exact-monodromy-data | 3099 | Uncaptioned theorem; exact statement in the manuscript | sec:hypersurface-monodromy |
| thm-p1-alpha-height | 3251 | Arbitrarily large uniform defects | sec:hypersurface-monodromy |
| thm-p1-general-adjunction | 3313 | An adjunction covector in characteristic two | sec:hypersurface-monodromy |


### VOL_III_B_CRYSTALS_papers_02_inertia.tex

| Identifier | Source line | Caption | Principal section |
| --- | --- | --- | --- |
| thm-p2-all-wild-index-shift | 141 | The sharp wild torsion index | sec:finite-torsion-inertia |
| thm-p2-mixed-exact | 188 | Exact mixed comparison criterion | sec:finite-torsion-inertia |
| thm-p2-prime-index | 201 | Prime-to-$p$ absolute index | sec:finite-torsion-inertia |
| thm-p2-ell-tame-level-one | 222 | Tame full torsion at level one | sec:finite-torsion-inertia |
| thm-p2-ell-tame-full-level | 243 | Every tame defect and every level | sec:finite-torsion-inertia |
| thm-p2-ell-three-range | 265 | Uncaptioned theorem; exact statement in the manuscript | sec:finite-torsion-inertia |
| thm-p2-ell-ordinary-unramified-p | 281 | Ordinary reduction from unramified $p$-torsion | sec:finite-torsion-inertia |
| thm-p2-ell-elliptic-small-band | 296 | The exact elliptic index at small multipliers | sec:finite-torsion-inertia |
| thm-p2-ell-elliptic-universal-lower | 301 | Elliptic lower comparisons at every multiplier | sec:finite-torsion-inertia |
| thm-p2-ell-fixed-tame-quadratic-comparison | 310 | The quadratic comparison over a prescribed tame field | sec:finite-torsion-inertia |
| thm-p2-ell-prescribed-level-two | 328 | Prescribed fields at level $p^2$ | sec:finite-torsion-inertia |
| thm-p2-good-model-descent | 667 | Tame good reduction for the specified lattice | sec:finite-torsion-inertia |
| thm-p2-pointwise-bound | 868 | Pointwise lower bound | sec:finite-torsion-inertia |
| thm-p2-full-class-reduction | 1075 | Reduction of the full height-two class | sec:finite-torsion-inertia |
| thm-p2-relation | 1205 | A relation in two Frobenius chains | sec:finite-torsion-inertia |
| thm-p2-integral | 1310 | Integral obstruction | sec:finite-torsion-inertia |
| thm-p2-branch | 1436 | The monogenic branch obstruction | sec:finite-torsion-inertia |
| thm-p2-rectangular-symmetric | 1545 | A symmetric coefficient criterion | sec:finite-torsion-inertia |
| thm-p2-optimal-central | 1777 | Central exclusion in the sharp range | sec:finite-torsion-inertia |
| thm-p2-exact-equivariant-honda-precision | 2582 | Exact equivariant Honda precision | sec:finite-torsion-inertia |
| thm-p2-cyclic-integrality | 3189 | Integrality of a rational division chain | sec:finite-torsion-inertia |
| thm-p2-central-p2 | 3575 | Central rigidity from a relative point field | sec:finite-torsion-inertia |
| thm-p2-all-wild-sharp-formal-rigidity | 5964 | Uniform sharp formal rigidity | sec:finite-torsion-inertia |
| thm-p2-ell-determinant-one-second-family | 6749 | Recovery on the second wild family with cyclotomic determinant | sec:finite-torsion-inertia |
| thm-p2-ell-elliptic-second-family-lower | 6808 | Elliptic comparison at the preceding torsion level | sec:finite-torsion-inertia |
| thm-p2-ell-fixed-wild-exact-criterion | 7081 | The exact first-wild prescribed-field criterion | sec:finite-torsion-inertia |
| thm-p2-ell-fixed-wild-field-obstruction | 7247 | Dependence on a prescribed wild field | sec:finite-torsion-inertia |


### VOL_III_B_CRYSTALS_papers_02b_small_primes.tex

| Identifier | Source line | Caption | Principal section |
| --- | --- | --- | --- |
| thm-small-synthesis | 59 | The sharp small-prime height-two indices | sec:finite-torsion-inertia |
| thm-p2-all-height-finite-index | 81 | An explicit finite index for the filtration class | sec:finite-torsion-inertia |
| thm-p2-small-exact-ternary | 2021 | The exact least height-two index at $p=3,e=2$ | sec:finite-torsion-inertia |
| thm-p2-small-ternary-index-one | 2030 | The sharp ternary level at absolute index one | sec:finite-torsion-inertia |
| thm-p2-small-exact-dyadic | 2819 | The sharp dyadic height-two index | sec:finite-torsion-inertia |


### VOL_III_B_CRYSTALS_papers_03a_theta_monodromy.tex

| Identifier | Source line | Caption | Principal section |
| --- | --- | --- | --- |
| thm-p3a-theta-geometric-conclusions | 73 | Geometric and arithmetic monodromy of theta curves | sec:theta-frobenius |
| thm-p3a-theta-p3a-general | 131 | Ordinary ample polarizations | sec:theta-frobenius |
| thm-p3a-cor-p3a-theta-cubic-theta-hasse-orbit | 141 | Cubic-theta Hasse components | sec:theta-frobenius |
| thm-p3a-theta-criterion | 158 | Full pointwise stabilizer | sec:theta-frobenius |
| thm-p3a-theta-coprime | 173 | One orbit and coprime index | sec:theta-frobenius |
| thm-p3a-theta-theta-nine-orbit | 341 | Degree-nine theta determinant | sec:theta-frobenius |
| thm-p3a-theta-symmetric-tensor-integral | 477 | A symmetric tensor criterion | sec:theta-frobenius |
| thm-p3a-theta-cubic-hasse-integral | 526 | Integral cubic-theta Hasse divisor | sec:theta-frobenius |
| thm-p3a-theta-inertia-rank | 559 | An inertia rank bound | sec:theta-frobenius |
| thm-p3a-theta-cubic-irreducible-product-full | 705 | Cubic-theta irreducibility and the ordinary product group | sec:theta-frobenius |
| thm-p3a-theta-theta-bivector-obstruction | 757 | The odd-coefficient obstruction | sec:theta-frobenius |
| thm-p3a-theta-all-cubic-full | 843 | Every ordinary cubic-theta image | sec:theta-frobenius |
| thm-p3a-theta-all-degree-natural-block | 881 | A natural block in every degree | sec:theta-frobenius |
| thm-p3a-theta-all-degree-hasse | 1298 | All cubic-theta Hasse divisors | sec:theta-frobenius |
| thm-p3a-theta-all-degree-geometric-full | 1753 | Full geometric image in every degree | sec:theta-frobenius |
| thm-p3a-theta-all-degree-arithmetic-full | 1822 | The arithmetic image | sec:theta-frobenius |
| thm-p3a-ordinary-all-component-stable-loss | 2086 | Stable loss on every determinant component | sec:theta-frobenius |
| thm-p3a-ordinary-transvection-generation | 2456 | Generation by transvections | sec:theta-frobenius |
| thm-p3a-ordinary-componentwise-inertia | 2604 | Nontrivial inertia on every component | sec:theta-frobenius |
| thm-p3a-ordinary-inertia-endomorphisms | 2669 | Fixed vectors and commuting endomorphisms | sec:theta-frobenius |
| thm-p3a-ordinary-ordinary-small-hasse | 3004 | Small prime Hasse irreducibility | sec:theta-frobenius |
| thm-p3a-ordinary-ordinary-prime-common-kernel | 3099 | Ordinary prime-degree common kernel | sec:theta-frobenius |
| thm-p3a-theta-ordinary-through-23 | 3197 | Integral Hasse divisors in prime degree | sec:theta-frobenius |
| thm-p3a-invariants-main | 3303 | Frobenius pullbacks | sec:theta-frobenius |
| thm-p3a-invariants-odd | 3342 | Odd polarizations | sec:theta-frobenius |
| thm-p3a-invariants-surface | 3353 | Principal surfaces in every degree | sec:theta-frobenius |
| thm-p3a-primitive-three | 4047 | Every fixed globally generated type $(1,3)$ system | sec:theta-frobenius |
| thm-p3a-primitive-odd | 4071 | Exact symmetric-group images in every odd type | sec:theta-frobenius |
| thm-p3a-fixed-product-main | 4481 | The fixed cubic product | sec:theta-frobenius |
| thm-p3a-fixed-products-123 | 5415 | Uncaptioned theorem; exact statement in the manuscript | sec:theta-frobenius |
| thm-p3a-ordinary-all-p-covectors | 5481 | Uncaptioned theorem; exact statement in the manuscript | sec:theta-frobenius |


### VOL_III_B_CRYSTALS_papers_03b_frobenius_ranks.tex

| Identifier | Source line | Caption | Principal section |
| --- | --- | --- | --- |
| thm-p3b-synthesis | 53 | Generic ranks on a fixed surface | sec:theta-frobenius |
| thm-p3b-odd-odd | 112 | Odd polarization degree | sec:theta-frobenius |
| thm-p3b-odd-ordinary | 125 | Ordinary surfaces | sec:theta-frobenius |
| thm-p3b-mixed-p10exact | 613 | Exact ranges | sec:theta-frobenius |
| thm-p3b-mixed-p10bounds | 623 | Integral root and bounds | sec:theta-frobenius |
| thm-p3b-mixed-eventual-all-mixed | 643 | Eventual sharp rank for every mixed pair | sec:theta-frobenius |
| thm-p3b-mixed-ample-difference | 651 | An ample difference | sec:theta-frobenius |
| thm-p3b-mixed-finite-field | 663 | Finite-field models | sec:theta-frobenius |
| thm-p3b-mixed-quantitative-specialization | 682 | A bound from one finite-field specialization | sec:theta-frobenius |
| thm-p3b-mixed-no-ordinary-index-zero-ample-class | 691 | Failure of index-zero existence | sec:theta-frobenius |
| thm-p3b-mixed-intro-reduction | 711 | Conditional determinant reduction | sec:theta-frobenius |
| thm-p3b-mixed-tracezero | 1475 | Trace zero and the remaining singular line | sec:theta-frobenius |
| thm-p3b-mixed-boundary | 1600 | Residual-pencil boundary and its full kernel | sec:theta-frobenius |
| thm-p3b-product-main | 2028 | All rectangular product polarizations | sec:theta-frobenius |
| thm-p3b-product-thin | 2055 | The even thin systems | sec:theta-frobenius |
| thm-p3b-prime-main | 2928 | Primitive prime polarizations | sec:theta-frobenius |
| thm-p3b-prime-conditional | 2948 | The conditional rank criterion | sec:theta-frobenius |
| thm-p3b-prime-dual-hasse | 2963 | The dual Pfaffian hypersurface | sec:theta-frobenius |
| thm-p3b-prime-original-hasse | 2974 | The original Euler hypersurface | sec:theta-frobenius |
| thm-p3b-prime-all-stable | 2988 | The generic rank on the Euler divisor | sec:theta-frobenius |
| thm-p3b-three-missing | 3306 | Three missing coefficient classes in every odd prime degree | sec:theta-frobenius |
| thm-p3b-all-prime-heisenberg-pencil | 3608 | An alternating pencil of prime Heisenberg dimension | sec:theta-frobenius |
| thm-p3b-prime-power-nullities | 3730 | The possible nullities in prime-power Heisenberg dimension | sec:theta-frobenius |
| thm-p3b-prime-birational | 3896 | A birational radical map | sec:theta-frobenius |
| thm-p3b-alternating-euler-stable-corank | 4181 | Stable corank on a reduced Euler component | sec:theta-frobenius |
| thm-p3b-prime-odd-very-ample-discriminant | 4292 | The discriminant of an odd very ample linear system | sec:theta-frobenius |
| thm-p3b-prime-cycle-stable-corank | 4554 | Cyclic stable corank | sec:theta-frobenius |
| thm-p3b-prime-full-support-stable-corank | 4828 | Full support | sec:theta-frobenius |


### VOL_III_B_CRYSTALS_papers_03c_nonordinary_monodromy.tex

| Identifier | Source line | Caption | Principal section |
| --- | --- | --- | --- |
| thm-nonordinary-images | 62 | Fixed surfaces and generic surfaces | sec:theta-frobenius |
| thm-nonordinary-residual | 79 | Residual action on a fixed surface in odd degree | sec:theta-frobenius |
| thm-p3a-nonordinary-ppav-three-theta-jets | 271 | Uncaptioned theorem; exact statement in the manuscript | sec:theta-frobenius |
| thm-p3a-nonordinary-ppav-level3-Cartier-symmetric | 546 | Uncaptioned theorem; exact statement in the manuscript | sec:theta-frobenius |
| thm-p3a-nonordinary-mixed-every-fixed-modulus-degree-one | 1322 | Full degree-one image for every mixed product | sec:theta-frobenius |
| thm-p3a-nonordinary-nonordinary-ppav-polar-stable-conditional | 1801 | Full degree-one image under polar stability | sec:theta-frobenius |
| thm-p3a-nonordinary-p-rank-zero-ppav-degree-one-full | 1972 | Every fixed principal surface of two-rank zero | sec:theta-frobenius |
| thm-p3a-nonordinary-every-nonordinary-ppav-degree-one-full | 2126 | Every fixed nonordinary principal surface in degree one | sec:theta-frobenius |
| thm-p3a-nonordinary-mixed-every-fixed-modulus-degree-two | 2840 | Full degree-two image for every mixed product | sec:theta-frobenius |
| thm-p3a-nonordinary-every-nonordinary-ppav-degree-two-full | 3311 | The full degree-two pointwise stabilizer | sec:theta-frobenius |
| thm-p3a-nonordinary-nonordinary-ppav-odd-natural-block | 3496 | An actual eight-dimensional block in every odd degree | sec:theta-frobenius |
| thm-p3a-nonordinary-ss-uniform-GL8-block | 3697 | Uncaptioned theorem; exact statement in the manuscript | sec:theta-frobenius |
| thm-p3a-nonordinary-ss-all-odd-Hasse | 6230 | Irreducible reduced Hasse divisors in all odd degrees | sec:theta-frobenius |
| thm-p3a-nonordinary-ss-all-odd-full-groups | 6285 | Full images in every odd degree on the supersingular product | sec:theta-frobenius |
| thm-p3a-nonordinary-ss-even-full-group-if-unit-Hasse-irreducible | 6559 | A precise conditional even-degree full-image reduction | sec:theta-frobenius |
| thm-p3a-nonordinary-ss-even-unit-Hasse-irreducible | 6797 | The even unit-image Hasse divisor | sec:theta-frobenius |
| thm-p3a-nonordinary-ss-product-all-full-groups | 6846 | All degrees on the fixed supersingular product | sec:theta-frobenius |
| thm-p3a-nonordinary-mixed-three-by-b-full-groups | 7219 | Full images for all mixed three-by-$b$ strips | sec:theta-frobenius |
| thm-p3a-nonordinary-mixed-every-fixed-modulus-all-odd | 8027 | Full images in all odd balanced mixed degrees | sec:theta-frobenius |
| thm-p3a-nonordinary-mixed-every-fixed-modulus-all-even | 8419 | Full images in all even balanced mixed degrees | sec:theta-frobenius |
| thm-p3a-nonordinary-three-theta-conditional-full-image | 8579 | Conditional odd-degree irreducibility and full image | sec:theta-frobenius |
| thm-p3a-nonordinary-nonordinary-degree-three-from-neighbour | 9232 | The degree-three image from a nonproduct three-neighbour | sec:theta-frobenius |
| thm-p3a-nonordinary-root-every-nonordinary-ppav-degree-three-full | 9584 | Degree three on every fixed nonordinary principal surface | sec:theta-frobenius |
| thm-p3a-nonordinary-RD-A4-three-step | 9890 | The uniform multiplier-three monodromy step | sec:theta-frobenius |
| thm-p3a-nonordinary-nonordinary-even-addition | 10116 | Adding two known odd degrees | sec:theta-frobenius |
| thm-p3a-nonordinary-uniform-f0-five-self-isogeny-nodal | 10282 | A nodal polarized five-self-isogeny on every supersingular Jacobian | sec:theta-frobenius |
| thm-p3a-nonordinary-good-theta-odd-norm-step | 10670 | The good-theta odd norm step | sec:theta-frobenius |
| thm-p3a-nonordinary-uniform-seven-nodal-self-isogeny | 11091 | A nodal seven-self-isogeny for every two-rank-zero Jacobian | sec:theta-frobenius |
| thm-p3a-nonordinary-nine-theta-arbitrary-odd-norm | 11451 | An arbitrary odd norm step from nine theta | sec:theta-frobenius |
| thm-p3a-nonordinary-nonordinary-arbitrary-odd-neighbor | 11621 | A nonproduct incoming source for every odd multiplier | sec:theta-frobenius |
| thm-p3a-nonordinary-cubic-component-arbitrary-odd-norm-transfer | 11910 | Arbitrary odd norm transfer from a known degree | sec:theta-frobenius |
| thm-p3a-nonordinary-uniform-eleven-nodal-self-isogeny | 12306 | A uniform nodal eleven-self-isogeny | sec:theta-frobenius |
| thm-p3a-nonordinary-uniform-thirteen-nodal-self-isogeny | 12709 | A nodal thirteen-self-isogeny on every two-rank-zero Jacobian | sec:theta-frobenius |
| thm-p3a-nonordinary-generic | 12851 | The geometric generic nonordinary images | sec:theta-frobenius |
| thm-p3a-nonordinary-DE-Moore-singular-parameters | 13264 | All identically singular Moore parameters | sec:theta-frobenius |
| thm-p3a-nonordinary-DE-Moore-Fermat-nondivisibility | 13560 | Exact Fermat nondivisibility | sec:theta-frobenius |
| thm-p3a-nonordinary-ppav-non-two-torsion-cross-Cartier | 13812 | Perfect cross blocks away from two-torsion | sec:theta-frobenius |
| thm-p3a-nonordinary-odd-cover-full-hyperplane-inertia | 14539 | Full hyperplane inertia for every odd cubic pullback | sec:theta-frobenius |
| thm-p3a-nonordinary-DE-Lang-polar-irreducible | 14954 | No invariant covectors forces polar irreducibility | sec:theta-frobenius |
| thm-p3a-nonordinary-compatible-cyclic-intermediate-criterion | 15653 | Full intermediate images force the full target image | sec:theta-frobenius |
| thm-p3a-nonordinary-DE-Lang-theta-wedge-quotient-bound | 15849 | The radical-generated quotient has dimension at least \(d_2\) | sec:theta-frobenius |
| thm-p3a-nonordinary-DE-compatible-residual-module-sum | 16031 | All intermediate residual spaces on one fibre | sec:theta-frobenius |


### VOL_III_B_CRYSTALS_papers_04_lefschetz.tex

| Identifier | Source line | Caption | Principal section |
| --- | --- | --- | --- |
| thm-wl-A | 99 | The explicit surface and integral threefold | sec:integral-lefschetz |
| thm-wl-B | 127 | Every characteristic | sec:integral-lefschetz |
| thm-wl-C | 135 | Failure of integral injectivity | sec:integral-lefschetz |
| thm-wl-colie-all-sections | 187 | Restriction of finite monodromy classes | sec:bt-deformation |
| thm-wl-injectivity-exact | 914 | Uncaptioned theorem; exact statement in the manuscript | sec:integral-lefschetz |
| thm-wl-regularity | 1262 | Uncaptioned theorem; exact statement in the manuscript | sec:integral-lefschetz |
| thm-p4-sixfold | 1317 | Uncaptioned theorem; exact statement in the manuscript | sec:integral-lefschetz |
| thm-p4-stable | 1406 | Integral stable Lefschetz | sec:integral-lefschetz |
| thm-p4-lift-obstruction | 2025 | Integral obstruction and the valid range | sec:integral-lefschetz |
| thm-p4-lift-surface | 2046 | An explicit model for the boundary counterexample | sec:integral-lefschetz |
| thm-colie-surface | 2341 | Surface realization | sec:bt-deformation |
| thm-colie-minrank | 2350 | Sharp minimum rank | sec:bt-deformation |


### VOL_III_B_CRYSTALS_papers_05a_ordinary_crystals.tex

| Identifier | Source line | Caption | Principal section |
| --- | --- | --- | --- |
| thm-oc-coherent | 56 | Coherent coefficients | sec:infinitesimal-sites |
| thm-oc-flat | 64 | Flat coefficients of arbitrary rank | sec:infinitesimal-sites |
| thm-oc-counterexample | 72 | Failure over a non-Noetherian base | sec:infinitesimal-sites |
| thm-oc-noetherian-counterexample | 76 | Failure for noncoherent coefficients over a regular base | sec:infinitesimal-sites |
| thm-oc-frobenius | 807 | Relative Frobenius and arbitrary coefficients | sec:infinitesimal-sites |


### VOL_III_B_CRYSTALS_papers_05b_weak_formal.tex

| Identifier | Source line | Caption | Principal section |
| --- | --- | --- | --- |
| thm-wf-affine | 60 | Uncaptioned theorem; exact statement in the manuscript | sec:weak-formal |
| thm-wf-nolift | 92 | Rational degree one without a global lift | sec:weak-formal |
| thm-wf-integral-rational-injection | 105 | Integral-to-rational injection | sec:weak-formal |
| thm-wf-general-integral-finiteness | 119 | Finite integral first cohomology | sec:weak-formal |
| thm-wf-affine-second-torsion | 150 | The affine line at finite Witt levels | sec:weak-formal |
| thm-wf-proper-integral-comparison | 201 | Proper integral comparison | sec:weak-formal |
| thm-wf-snc-boundary-restriction | 246 | Restriction across a union of smooth divisors | sec:weak-formal |
| thm-wf-arbitrary-dense-open | 267 | Invariance on dense opens | sec:weak-formal |
| thm-wf-finite-torsor-comparison | 2500 | Finite-coefficient comparison of additive torsors | sec:weak-formal |


## All73 field works and current-week additions

Every supplied work has a reader and an initial mathematical destination. These are investigation destinations, not completed include/exclude decisions. After reading, FIELD.tsv records inclusion at the refined section or the substantive reason for exclusion/placement in another part. Generic method papers are not assumed relevant merely from terminology. Current-week searches and actual proof reliance are recorded separately.

| Identifier | Title | Reader | Investigation destination |
| --- | --- | --- | --- |
| 2611.01265 | Alien Hodge Motives and Grothendieck's Standard Conjectures: Levelt Splitting, Sign Reversal, and the Hodge-Type Conjecture for Non-CM Hypergeometric Motives | B | sec:motives |
| 2612.00182 | The Mumford--Tate and Ogus conjectures | B | sec:motives |
| 2610.00662 | Integral crystalline Tate classes of codimension two at supersingular points of Mumford's fourfolds | root | sec:cycles-standard |
| 2611.01273 | De Rham–Betti groups of abelian varieties with abelian complex multiplication | B | sec:motives |
| 2612.00002 | Grothendieck's strong transcendence prediction: a dimension formula and elliptic counterexamples | B | sec:motives |
| 2610.00477 | Weil classes on abelian sixfolds of Weil type for $\mathbb{Q}(i)$ with discriminant $-3$ | B | sec:motives |
| 2611.00244 | On the Hodge, Tate, and standard conjectures for abelian varieties | B | sec:motives |
| 2611.01067 | Voisin's splitting question for abelian varieties and Grothendieck's integral inverses | B | sec:motives |
| 2612.00023 | Grothendieck's two Lubin-Tate lattices and their elementary divisors | root | sec:lubin-tate-lattices |
| 2610.00315 | Dense Algebraic Loci of Hodge Classes | B | sec:motives |
| 2612.00013 | Grothendieck's question on integral motives and archimedean places | B | sec:motives |
| 2610.00393 | Algebraicity of the $\mathrm{G}_2$-invariant tensors on Yun's exceptional motives | B | sec:motives |
| 2611.00789 | A short proof of Deligne's bound for Frobenius eigenvalues, after Alpöge | root | sec:barsotti-tate |
| 2612.00004 | The divisor Tate conjecture on simply connected surfaces, after Yuan | B | sec:motives |
| 2612.00022 | Counterexamples to integral weak Lefschetz in Grothendieck's Cristaux, after Raynaud and Mukai | root | sec:integral-lefschetz |
| 2610.00226 | Milne's rationality conjecture | B | sec:motives |
| 2610.00246 | Algebraicity of Weil classes on abelian sixfolds of Weil type for $\mathbb{Q}(\sqrt{-3})$ with discriminant $-2$ | B | sec:motives |
| 2611.01107 | Tate classes in prime dimension | B | sec:motives |
| 2612.00057 | Relative Exponential Periods on Polynomial Chains: Algebraic Independence over Fixed Boundary Fields | C | sec:arithmetic-duality |
| 2610.00267 | The fifteenth cohomology of moduli spaces of stable curves | B | sec:motives |
| 2611.01501 | A reduced counterexample to Grothendieck's full-faithfulness question for Dieudonné crystals | root | sec:dieudonne-reconstruction |
| 2609.00111 | Torsion in $K_1$ and $p$-adic vanishing cycles | root | sec:barsotti-tate |
| 2610.00371 | Algebraicity of Weil classes on non-split abelian sixfolds of Weil type over $\mathbb{Q}(\sqrt{-3})$ with Hermitian determinant $-2$ | B | sec:motives |
| 2610.00387 | Weil classes on every abelian sixfold of Weil type for $\mathbb{Q}(\sqrt{-3})$ | B | sec:motives |
| 2611.00202 | Subrings of $\mathbb{Z}^n$ of prime-power index and modular forms | A | sec:operations |
| 2612.00291 | The Piggy Bank Theorem: integral Hodge classes on Fermat varieties at the primes that do not divide the degree, for every degree and every dimension, and for their products | A | sec:cycles-standard |
| 2612.00326 | GAI-MUA Math: A Topos-Native Engine for Recursive Mathematical Discovery | A | sec:operations |
| 2610.00259 | The Hodge Conjecture for CM abelian varieties | B | sec:motives |
| 2611.00171 | Four exponentials at CM and Beta periods | B | sec:motives |
| 2611.00256 | Period relations as period terms: linear independence at CM and Beta periods | B | sec:motives |
| 2611.00822 | Atkin--Swinnerton-Dyer congruences for Kummer twists of Hauptmoduln | C | sec:gauss-manin |
| 2612.00003 | Integral autoduality for Murre's incidence correspondence: a characteristic-five obstruction | B | sec:motives |
| 2612.00071 | The Riemann Hypothesis for Dirichlet L-functions: a self-contained reconstruction | C | sec:arithmetic-duality |
| 2610.00136 | The generalized Fermat equation $x^3+y^3=z^n$ | B | sec:motives |
| 2610.00386 | A transfer theorem for Weil classes on Prym--Tyurin factors of Galois covers | B | sec:motives |
| 2610.00404 | Quillen's local parameter conjecture in dimension four | A | sec:operations |
| 2610.00619 | Universal test rings for rational Gersten injectivity | A | sec:operations |
| 2611.00067 | On the Fontaine--Mazur conjecture for $2$-adic representations | root | sec:barsotti-tate |
| 2611.00096 | Fully ordinary subfamilies and the Fontaine--Mazur conjecture in the residually reducible mixed case | root | sec:barsotti-tate |
| 2611.00271 | Gysin Sequences in Supergeometry | A | sec:operations |
| 2611.00532 | Cohesive 2-Topoi: Foundational Aspects and Nonabelian Differential Cohomology | A | sec:operations |
| 2612.00012 | Integral and rational cohomology of Grothendieck's weak-formal site | root | sec:weak-formal |
| 2612.00056 | Relative Exponential Fixed Parts and Functional Periods: An Exponential Nori–Ayoub Theorem | C | sec:arithmetic-duality |
| 2612.00103 | FOURIER ZEROS AND THE SCHOTTKY PROBLEM I: REAL FOURIER ZEROS CHARACTERIZE GRAPH LATTICES | C | sec:arithmetic-duality |
| 2612.00105 | Cohomological Finite Generation for Finite Pre-Tannakian Categories | B | sec:motives |
| 2612.00119 | Special cycles over totally real fields; Modularity and arithmetic products of special cycles over totally real fields | C | sec:arithmetic-duality |
| 2610.00212 | The Chaise Longue Theorem: Conjecture 1.2 of Degtyarev–Shimada for the Fermat varieties of every degree in every even dimension, and the integral Hodge conjecture for those whose degree is prime, equal to 4, or prime to (n+1)! | A | sec:cycles-standard |
| 2610.00216 | A seven-eighths zero-free half-plane for unitary Weil L-functions | C | sec:arithmetic-duality |
| 2610.00245 | Finite Analytic Characters and Tannakian Source Reconstruction: A Finite Tensor–Quiver Framework for Beyond Endoscopy | C | sec:arithmetic-duality |
| 2610.00686 | Uniformizability of elementary Anderson $t$-motives of dimension $2$ | root | sec:barsotti-tate |
| 2610.00687 | The Law of Forgetting in Moments of Sato-Tate Measures: Invariant Tensors, Maximal Tori, and the Rank Law | C | sec:arithmetic-duality |
| 2611.00017 | Gersten injectivity and Morel's purity conjecture | A | sec:operations |
| 2611.00170 | A Lean formalization of Waldschmidt's subgroup theorem with period term for groups with elliptic factors | B | sec:motives |
| 2611.00237 | The Grothendieckian Programme: An Overview — Seven Open Works on Mathematics and Machine Reasoning | A | sec:operations |
| 2611.00259 | The Rising-Sea Theses: Twelve Theses on Mathematics and Machine Reasoning | A | sec:operations |
| 2611.00293 | An Upper Bound Exponent of 0.9999873 for Square-Difference-Free Sets | A | sec:operations |
| 2611.00736 | Algebraic Exponential Integrals: Transcendence and Linear Relations | C | sec:arithmetic-duality |
| 2611.01086 | Face posets, local weight matroids and Betti numbers of torus actions | A | sec:operations |
| 2611.01170 | Essential dimension of principal congruence covers of Shimura varieties | C | sec:arithmetic-duality |
| 2611.01190 | Separated-Weights Interpolation on Higher-Genus CM Abelian Varieties and Irrationality Measure Two for Beta Values | C | sec:arithmetic-duality |
| 2611.01208 | Units in the Ring of Values of Siegel E-Functions in the Broad Sense | C | sec:arithmetic-duality |
| 2611.01239 | Period lines and elliptic logarithms: four exponentials at ratios of CM periods, and the reach of Waldschmidt's method | C | sec:arithmetic-duality |
| 2611.01311 | Mixed derivative congruences on cyclotomic Jacobians | B | sec:motives |
| 2611.01356 | No ambidexterity for $\mathbb{P}$-invariant sheaves and for the birational motivic category | A | sec:motives |
| 2611.01363 | Some remarks on potential automorphy: $S_N$ extensions, compatible systems and deformation rings | C | sec:arithmetic-duality |
| 2611.01389 | The Extended Riemann Hypothesis for Dedekind zeta functions of totally real fields | C | sec:arithmetic-duality |
| 2611.01461 | Full Frobenius monodromy of theta curves, after Grothendieck and Mumford | root | sec:theta-frobenius |
| 2611.01471 | Restoring Grothendieck's lifting theorem for formally smooth topological algebras, after Deligne | root | sec:operations-integral-repair |
| 2612.00026 | Grothendieck's henselian comparison question: closed points, proper components and a torsion counterexample | B | sec:motives |
| 2612.00050 | Cokernel torsion and the kernel forms of the AJ conjecture | A | sec:operations |
| 2612.00141 | Distinction Observable Theory (Part II): Minimal Linear Realization, Cohomological Gluing, Fano-Paige Loops, and Quantum Contextuality | A | sec:operations |
| 2612.00160 | Grothendieck's conjectures on the cohomological dimension of affine schemes | A | sec:operations |
| 2612.00199 | Motivic spectra are logarithmic when the motivic sphere is \mathbb{A}^1-local | root | sec:motives |


Additional current primary source2612.00257, posted3 December2026, belongs to `sec:proper-descent`; its complete source and fifteen principal result units have been read by root, with external-dependency and independent-audit limits retained. The RH/Dirichlet-GRH certificate and its exact formal scope are treated in `sec:arithmetic-duality`, with the reading record already preserved; the reconstruction, totally-real ERH and Weil-L results require separate checks.


## Literature, examples and completion of the five records

Each detailed plan above gives the classical works and exact source targets for its mathematical lines. The manual proposed literature tables and inherited source dossiers supply the read locators. A literature row enters the canonical register only when its stated use is supported by the source reading. Every idea includes a worked computation; an example name alone is not completion. Every result includes status, full hypotheses, proof construction and hypothesis use. The main work lists are linked to these units, not converted into one-section-per-paper exposition.

### D014 — natural placement of Paper IV co-Lie results

The full writer reading of Paper IV places its finite-monodromy co-Lie obstruction, surface realization, sharp-rank statement and complete-intersection restriction theorem in `sec:bt-deformation`. They remain obligations of the same supplied manuscript; the integral Lefschetz section will refer forward to them. This corrects the provisional source-file-based allocation and does not alter Part A or the source theorem identities.

### Coefficient motivation in the weak-formal section (5 December2026)

The writer reopened every French/English page7/017–019 and028–046. CR23, still unwritten and absent from the canonical accepted ledger, moves from the preliminary PD-algebra assignment to the opening of sec:weak-formal. The rank/primary-torsion reconstruction, missing p-denominator and supersingular quaternion obstruction explain the coefficient ring before weak completion is introduced. This preserves the accepted PD section unchanged and gives each result one mathematical home. The individual new editorial observations are in work/book/unit9/PRIMARY_READING.md.
