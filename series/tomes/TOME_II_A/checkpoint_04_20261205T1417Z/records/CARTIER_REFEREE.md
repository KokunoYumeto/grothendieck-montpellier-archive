# Separate referee report: Cartier trace and curve Frobenius

**Date:** 5 December 2026. **Reviewer:** `/root/sources`, GPT-6 Astra (OpenAI), ChatGPT Pro mode; inherited effort setting not exposed. **Chapter:** `chapters/01_cartier_pairing.tex`, Chapter 12. The reviewer did not write or edit the chapter.

## Scope, versions and exposure

This is a proof and source-scope review of the complete chapter, including the displayed signs, arbitrary coefficient rings, imperfect fields and nonreduced bases. Every theorem, proposition, lemma, example and intervening mathematical assertion was read. The checks below concern the mathematical text, not the typesetting or the proofs of the cited foundational duality theorems.

The first complete text reviewed had 1,063 lines and SHA-256 `e68261009f570c687a3eebb5eed2c7ae32d86c07e7341dfa9b30d003aa424d35`. The author made the repairs described below during the review. The mathematical revision checked in full against that text has 1,120 lines and SHA-256 `e565bfbad8c27961bcffe8d5a081cdc9931077f4710f881a6b515269f833728b`. **Line references in this report refer to that revision.** The subsequent short-running-title change affects line 1 only; its hash is `2d404ca8f7c553345071ef5f8640e99fef12b1130e6240936331722edf030b17`. A further successor, including the Tong note and proof outlines, was checked by diff; see the dated addendum below rather than assigning its new text silently to the frozen line numbering.

The independence claim is phase limited. Earlier, this reviewer reconstructed the higher-dimensional boundary pairing from the statement alone, before reading its supplied proof or the current chapter; that derivation is preserved in `BOUNDARY_BLIND_SOURCES.md`. Source attribution searches and this full-chapter review occurred afterwards. In particular, the characteristic-two alternation argument on a nonreduced curve base had already been read when the separate request for a blind proof arrived. Its discussion below is a **source-exposed referee check**, not a new blind reconstruction. The root's earlier statement-only curve linear algebra assumed the family duality input; it should not be described as having independently reconstructed this additional characteristic-two argument. No claim is made that the entire chapter has two fully blind proofs.

## Findings and disposition

| No. | Location | Finding | Disposition in the checked revision |
|---|---|---|---|
| R1 | Original lines 284–303 and 884–888; revised lines 89–163, 325–348 and 936–943 | The first draft invoked smooth/proper duality sources which give existence or perfection, while using an exact trace normalization. Those statements alone do not identify the trace with the ordered residue functional. | **Repaired and checked.** The chapter fixes the full section-residue convention, cites its normalized-duality antecedent, and verifies the finite Frobenius presentation including its sign. |
| R2 | Revised lines 103–106 and the primed curve pairings | Frobenius on the base need not be flat. A flat-base-change assertion would not justify identifying the primed normalized pairing with the Frobenius pullback of the original pairing. | **Repaired and checked.** Sastry's arbitrary-base-change theorem and the proper-trace definition are now cited explicitly. |
| R3 | Original lines 247–251; revised lines 283–294 | Concentration of a dualizing complex was stated as necessary to obtain a map on its degree-minus-n sheaves. Taking cohomology of a finite counit already gives such a map. Concentration is necessary for replacing the entire complexes by shifted sheaves. | **Repaired and checked.** The two assertions are now distinguished. |
| R4 | Revised lines 155–163 | The Stacks Tate-map and finite-duality references are formulated for locally noetherian schemes, while the local theorem allows arbitrary bases. | **Resolved by explicit scope argument.** Universal polynomial Frobenius, finite-free Hom base change and étale localization give the extension; the source is no longer silently assigned the larger scope. |
| R5 | Revised lines 357–391 | Picard Verschiebung is identified by cancellation of relative Frobenius. The cancellation must hold as a sheaf/scheme statement, and smoothness of the Picard group must not replace smoothness of the curve/variety when differential-form duality is used. | **Pass.** The requisite smoothness and representability assumptions are explicit; the finite faithfully flat cancellation is valid. |
| R6 | Revised lines 917–954 | Characteristic-two alternation over a nonreduced base requires a base-ring argument. The existence of a two-affine cover and the passage from a Čech representative to a Laurent residue both need justification. | **Pass after R1.** The cover exists étale locally, the normalized trace is the residue, and the cancellation is an identity over the coefficient ring. See the detailed check below. |
| R7 | Revised lines 580–674 | The theta line belongs to the Frobenius twist. A particular imperfect-field obstruction must not be changed into a claim about every imperfect field. | **Pass.** The conic and the separably closed imperfect-field counterexample establish exactly the two stated claims. |
| R8 | Near revised lines 411–449 | A further checked source error is absent from the frozen chapter: Tong's adjective for the quotient pairing includes characteristic two. | **Added and checked in the successor.** This is a local wording correction in the cited paper, not a new pairing theorem or a rejection of its self-duality result. Exact locator below. |
| R9 | Bibliography integration | The new normalization references must be present in the generated bibliography, not only in the chapter or the author's reference fragment. | **Resolved in the successor.** All 20 cited keys occur in the generated bibliography; no citation key is missing. This check is separate from the typesetting build. |

No counterexample to a theorem or proposition in the repaired mathematical revision was found. R1–R4 were concrete proof/reference or statement-scope issues; this conclusion is conditional on retaining their repairs and the hypotheses specified below.

## R1–R4: exact trace conventions and nonsmooth scope

### Why the original normalized-trace citation needed repair

[Stacks 0BRT](https://stacks.math.columbia.edu/tag/0BRT) supplies a smooth dualizing isomorphism. [Stacks 0G8I](https://stacks.math.columbia.edu/tag/0G8I) and [0G8K](https://stacks.math.columbia.edu/tag/0G8K) formulate their trace/perfection statements up to a unit. Consequently, those references by themselves do not establish the exact coefficient in a Cartier-transpose identity. For example, changing a curve trace by a base unit u changes its Frobenius pullback by u^p. An equality involving a fixed local Cartier coefficient formula cannot ignore this difference. This is a normalization issue, not a counterexample to relative duality.

The checked repair uses Nayak–Sastry, *Grothendieck Duality and Transitivity II: Traces and Residues via Verdier's isomorphism*, author version dated 29 May 2019, [primary PDF](https://www.cmi.ac.in/~pramath/mypapers/fub2.pdf): Proposition 4.2.2, pp.22–23; Theorem 5.4.8, p.29; diagram (4.1.5), p.22; Proposition 9.1.10, pp.48–49; Proposition 9.2.11(iii)–(iv), pp.55–56. These were opened in their actual contexts. The first pair specifies the section-residue normalization, the diagram relates residues to proper trace, and the last pair gives the finite presentation formula. All schemes in this source are noetherian. Its introductory pointer to Theorem 9.1.7 is not the precise residue-comparison locator; the chapter correctly cites the body numbering.

The chapter now specifies the **whole ordered coefficient-extraction functional**, including after étale base change, before exhibiting the simple-pole value 1. This matters because a statement about one residue symbol alone should not be substituted without explanation for a theorem about the entire residue functional.

### Independent sign and coefficient check of the repair

Take R=A[t_1,...,t_n], E=R[T_1,...,T_n], and u_i=T_i^p-t_i. The quotient E/(u_i) is the polynomial Frobenius source. Relative to A, du_i=-dt_i. For η=h dT_1∧...∧dT_n,

\[
du_1\wedge\cdots\wedge du_n\wedge\eta
=(-1)^{n+n^2}h\,dT_1\wedge\cdots\wedge dT_n
\wedge dt_1\wedge\cdots\wedge dt_n.
\]

Since n(n+1) is even, the sign is +1 in every characteristic. The Tate functional is coefficient extraction at T_1^{p-1}...T_n^{p-1}. This can also be checked directly from the divided-difference element: in one variable the diagonal element is the sum of T^{p-1-j}⊗T^j for 0≤j<p, and applying top-coefficient extraction to the second factor yields 1. Tensoring gives the n-variable normalization. Thus there is no hidden factorial or dimension-dependent minus sign.

The monomial trace pairing is a permutation matrix with unit entries. For exponents below p, a product exponent which reaches p reduces to at most p-2, and therefore cannot contribute a second term to the selected p-1 coefficient. This proves perfection over rings with nilpotents. Finite-free Hom commutes with an arbitrary coefficient extension. Applying that fact first to the universal polynomial model and then to the cartesian étale coordinate squares extends this finite formula beyond noetherian bases. [Stacks 0FW2](https://stacks.math.columbia.edu/tag/0FW2), whose hypotheses allow arbitrary characteristic-p schemes, independently corroborates the relative-Frobenius trace and its vanishing below top degree.

For global base change, the additional source is P. Sastry, *Base change and Grothendieck duality for Cohen–Macaulay maps*, Compositio Math. 140 (2004), 729–777, [DOI 10.1112/S0010437X03000654](https://doi.org/10.1112/S0010437X03000654). The published Theorem 2.3.5(a),(b), p.740, has arbitrary noetherian base change, and identifies the smooth dualizing base-change map with the canonical map on differential forms. Remark 2.3.2 and equation (2.5), pp.738–739, define the proper version through the base-changed trace. This is the needed nonflat-base-change input; it is not the flat formal-scheme assertion alone.

With these choices fixed, the derived transpose is correctly the dual of the finite unit. Its source is (E^[p])^∨⊗ω[n], its target is (E')^∨⊗ω'[n], and projection followed by 1⊗C is the counit. The square defining X' is Tor independent because f is flat. The chapter retains perfect E and the derived formulation; its later qualification about individual cohomology modules is necessary.

For the nonsmooth paragraph, finite pushforward is exact on the quasi-coherent cohomology sheaves involved. Thus H^{-n} of RF_*K→K' is already F_*H^{-n}K→H^{-n}K', without concentration. The repaired paragraph states precisely this and reserves concentration for an identification of the entire complexes with shifted sheaves. It also correctly leaves Frobenius base change of a nonsmooth dualizing object as an additional hypothesis.

## R5: Picard Verschiebung and the restricted p-operation

The standing Picard assumptions at lines 357–361 are sufficient for the argument as written: a proper X/k, a smooth representable P=Pic^0, the indicated identification of its Frobenius twist with Pic^0 of X', and the usual tangent-space identification. The chapter does not assert these hypotheses automatically for every proper scheme.

In the supplied text of SGA 3, Exposé VII_A, §4.3, the construction of Verschiebung applies to flat commutative group schemes and explicitly gives V_P F_P=[p]. The relevant text occurs at `source/library/SGA3VIIA/SGA3VIIA.txt`, lines 2325–2392. Smoothness of P gives a faithfully flat relative Frobenius. Equality after precomposition with this cover implies equality of morphisms: hence the line-bundle pullback map w equals V_P. This cancellation is valid in the fppf sheaf represented by P and does not depend on equality of geometric points. The other relation F_PV_P=[p] follows also by naturality of Frobenius and the same cancellation.

For the tangent statement, pulling back transition functions 1+εa_ij along the relative Frobenius sends the twisted a_ij to its linearized p-th-power class. In §6.2 of the same supplied SGA text, lines 3067–3235, the symmetric-variable construction kills σ_1,...,σ_{p-1} and sends σ_p to ε. Applying it to the product of 1+d_νa_ij yields 1+εa_ij^p exactly. There is no missing factorial or sign. The result is a p-semilinear operation whose linearization is dV_P, as the chapter states.

The final sentence correctly adds smoothness of X before applying duality by top differential forms. Smoothness of P alone is not being used to assert that extra hypothesis.

## R6: characteristic-two alternation over a nonreduced base

This check is source exposed. The review verifies the actual proof at lines 917–954, rather than counting a previous field-level or rank computation as a proof of the family statement.

The morphism (X×_S X)\Δ→S is smooth and surjective: every geometric fibre is a positive-dimensional smooth connected curve and contains two distinct geometric points. [Stacks 055U](https://stacks.math.columbia.edu/tag/055U) therefore gives, after an étale neighbourhood of each base point, a section of this complement, equivalently two disjoint sections of X/S. Their images are effective Cartier divisors. Each has degree one on every geometric curve fibre. Positivity on curves and openness of relative ampleness, [Stacks 0B5X](https://stacks.math.columbia.edu/tag/0B5X) and [0D2S](https://stacks.math.columbia.edu/tag/0D2S), justify the claimed relatively ample divisor lines.

Over a sufficiently small affine base, a high power of each divisor line gives a projective embedding. Its defining section can be appended to generating embedding sections, so the divisor complement is closed in the associated affine projective chart. Thus U=X\D and V=X\E are affine; they cover X because D and E are disjoint. Their intersection is affine because X/S is separated. No hypothesis that X had a rational section globally, or that its geometric fibres alone are affine, is being inserted.

Using the chapter's total-complex convention, the square of (ω_U,ω_V;b) has degree-(Čech 1,form 1) representative

\[
b\omega_V-\omega_Ub=b\,db.
\]

There is no Čech-degree-two contribution for this two-member cover. Near the omitted section D one may further shrink the base to choose a parameter t. Smoothness and the section identify the formal completion with R[[t]] locally; the finite principal-part quotients are therefore described by finitely many negative powers of t. A function regular on the punctured neighbourhood has an expansion b=Σ b_m t^m with a finite negative part. The repaired residue/trace comparison identifies the trace of the displayed Čech class with the corresponding residue.

The coefficient of t^{-1}dt in b db is

\[
\sum_{m+n=0}n b_m b_n.
\]

Only finitely many summands occur. Pairing (m,n) with (n,m) cancels n against -n, while the n=0 term is zero. This calculation holds in R itself. It does not divide by 2, test only residue fields, or infer that a nilpotent section is zero from its geometric values. Alternation consequently descends along the faithfully flat étale cover. Perfection is independently supplied by the two perfect cross blocks in the Hodge splitting. The argument proves the needed symplectic pairing on H^1_dR over a nonreduced base.

## R7: the twist and the imperfect-field examples

For a smooth curve in characteristic two, the local basis 1,x of F_*O gives Q free of rank one on X'. Its pairing has value C(x dx)=dx', a generator of ω'. Hence Q^⊗2≅ω' is canonical and has degree g-1. The source credit to Raynaud §4.1, p.118, is appropriate; the chapter supplies the additional coefficient-ring calculation instead of presenting the geometric construction as new.

When k is perfect, X'→X is indeed an isomorphism of underlying schemes, because it is a base change of the automorphism F_k. It need not be an isomorphism over the given k-structures. The chapter's semilinear qualification is correct. When k is imperfect that base-change argument fails, and the displayed conic gives a genuine obstruction on X itself.

For U²+UV+sV²+tZ²=0 over F_2(s,t), the gradient (V,U,0) proves geometric smoothness. Over F_2(s), the polynomial T²+T+s is irreducible by the pole order at infinity. Its quadratic extension is separable. After passing to F_2(s)((t)), every nonzero norm from the unramified quadratic extension has even t-valuation, whereas tZ² has odd valuation if Z≠0. The Z=0 case forces U=V=0. Thus the conic has no point. A degree-one line on a genus-zero smooth proper curve has a nonzero section by Riemann–Roch; its divisor would give a rational point. This excludes a square root of the canonical line. The twisted coefficients are s²,t², and [t:0:1] lies on the twist, giving the asserted split conic and Q=O(-1).

The second example has the opposite logical role. A square root of t cannot belong to F_2(t)^sep because that would be both a separable and a nontrivial purely inseparable algebraic extension. The field is nevertheless separably closed, so every nonempty smooth finite-type scheme has a point, by the separable-point result [Stacks 056U](https://stacks.math.columbia.edu/tag/056U). Consequently the manuscript's possible universal quantifier over imperfect fields is not restored inadvertently.

## R8: precise additional Tong correction

Jilong Tong, *Diviseur thêta et formes différentielles*, Math. Z. **264** (2010), 521–569, [DOI 10.1007/s00209-009-0478-y](https://doi.org/10.1007/s00209-009-0478-y), [published author PDF](https://www.math.u-bordeaux.fr/~jtong/Recherche/Theta.pdf): the sentence immediately before Proposition 1.2.1.1 in §1.2.1, **p.526**, calls the quotient pairing “alternée”. The §1.2 hypotheses on that page allow every p>0, locally noetherian S, and proper smooth geometrically connected curves of genus at least one. Section 1.2.2, p.527, explicitly treats p=2. Initial conventions and the applicable odd-characteristic restrictions were checked; none excludes p=2 here.

**Recommended insertion after the quotient-pairing proof:** restrict that adjective to odd characteristic, since in characteristic two the verified local formula is b(bar x,bar x)=dx'≠0. The perfection assertion and the square-root construction remain valid. This is a source-specific wording correction; no broader failure of Tong's theorems or priority claim is asserted.

The published PDF SHA-256 is `7802ca477e891ff420a05a60a1c2c68cfb9da60a543009362955511d70f95b3e`. Bibliographic metadata and the earlier scope check are also recorded in `EXTERNAL_CT9_ATTRIBUTION.md`.

## Complete claim ledger

The following ledger records the other checks so that “reviewed” does not stand for an unspecified endorsement. Each location is in the frozen 1,120-line revision.

| Location / claim | Check and outcome |
|---|---|
| Lines 40–56, the two coefficient modules | Base change for differentials gives the displayed isomorphism. The scalar map is b↦b^p; the chapter correctly avoids identifying it with a retraction of Λ⊂B. |
| Lines 58–76, finite differential bases | Supplied EGA 0_IV 21.1.5–21.1.7, pp.155–156, was reopened in `B_EGAIV1.txt`, lines 11909–12065. The finite-type premise gives generation. Independence follows from the dual derivations and a componentwise maximal exponent; the factorials below p are units. Localization uses a p-th power of the inverted element and retains finite type. |
| Lines 78–87, image of relative Frobenius | Smooth relative Frobenius is finite locally free of rank p^n and surjective; hence faithfully flat, so O_X'→F_*O_X is injective even with nilpotents on S. |
| Lines 165–181, zero ordinary algebra trace | Multiplication by a bounded nonconstant monomial has no diagonal monomial coefficient; scalar multiplication has trace p^n times the scalar. The restriction n>0 is essential and is present. |
| Lines 185–204, finite common zero scheme | Exactly n equations on a smooth relative n-fold, with quasi-finite/finite zero scheme, give the needed flat complete intersection. The polynomial-chart form is [Stacks 0BWD](https://stacks.math.columbia.edu/tag/0BWD); étale localization gives the smooth-chart version. |
| Lines 205–233, multiresidue formula | Z' is the Frobenius base change of Z, and F^{-1}Z' has ordered equations f_i^p. Flat pullback preserves the Koszul resolution; finite counits compose by evaluation at 1. The target denominators are f_i', not f_i, and the source denominators are f_i^p. The coordinate test gives residue 1 on each side. |
| Lines 237–255, Laurent formula | Relative C selects exponents pj+p-1 and leaves base coefficients in the same base ring. Residue is the j=-1 term. The p-th-root convention occurs only after perfect-field transport to the absolute operator, as stated. |
| Lines 257–270, lower Gysin degrees | Positive-degree differential pullback by relative Frobenius is zero; perfect wedge adjunction forces Θ^j=0 for j<n. C d=0 makes the resulting map a complex map. This does not identify it with Cartier on cohomology sheaves in lower degrees. |
| Lines 398–449, quotient pairing | Monic division gives B free and Q free; C d=0 makes the primitive choice harmless. The only possible selected exponent is i+j=p, yielding jδ_{i+j,p}. The anti-diagonal entries are units. The symmetry and p=2 nonalternation conclusions are correct for every nonzero coefficient ring. |
| Lines 459–468, determinant | Reversal of 2r terms has sign (-1)^r; Wilson supplies the remaining factor -1. Thus Δ=(-1)^{r+1}, agreeing with the listed p=3,5,7 checks. |
| Lines 469–504, Pfaffian | The sole matching (1,2r),(2,2r-1),... has r(r-1) inversions, so its contribution is (-1)^r r!. Since r<p, division by r! is valid. Its square is Δ. The normalized map therefore squares to Δ^{-1}δ_b, not generally to δ_b. |
| Lines 516–545, polynomial invariance | The derivative identity is first used over Z, where p can be cancelled, and only then reduced modulo p. Coefficients of X^{mp-1} reduce to m b_m^p. Reducing X^p=a gives exactly h^p, so the proof survives nilpotent coefficients. |
| Lines 547–571, geometric invariance | The p-basis locus has geometric fibres A^{p-1}×G_m. The ratio lies in μ_2 because both squares are the same determinant pairing. Since 2 is invertible, μ_2 is the disjoint union of its ±1 components; the identity section and connected fibres exclude the negative component scheme-theoretically. No reducedness inference is used. |
| Lines 680–786, exact-form duality | The differential matrices are scalar extensions of matrices over F_p, independent of all a_i. Choosing complements over that field proves actual finite freeness and splitting over Λ. Trace-wedge duality and Stokes give well-definedness and kernel Z; extension of a functional from the split boundary summand gives surjectivity. This matches the earlier independent reconstruction. |
| Same proposition, signs and ranks | With j=n+1-i, Stokes contributes (-1)^i and commuting dα past β contributes (-1)^{i(j-1)}, hence (-1)^{ij}. The split rank recurrence b_q+b_{q+1}=(p^n-1) binom(n,q), b_0=0, gives the stated rank formula. |
| Lines 788–810, boundary examples | For n=2,p=2, the displayed bases yield the anti-reversal 3×3 matrix by direct coefficient extraction. In the nonreduced one-variable example, x²=ε does not change b(dx,dx)=ℓ. Both examples test the stated feature without replacing the proof. |
| Lines 811–823, global boundary cohomology | Intrinsic Cartier glues the local perfect pairing into an ω_X'-valued pairing. Serre duality yields complementary cohomological degrees n-q. The family version is explicitly derived, with separate module qualifications. |
| Lines 828–844, Hodge terms | The proper smooth curve assumptions give f_*O=O and a locally split perfect complex with remaining Tor amplitude [1,1]. Consequently V is locally free; duality gives W and R^1f_*ω. [Stacks 0G8H](https://stacks.math.columbia.edu/tag/0G8H) supports the splitting input. |
| Lines 846–893, both exact sequences | The lower Hodge differential vanishes because base functions differentiate to zero. The top differential vanishes by [Stacks 0G8J](https://stacks.math.columbia.edu/tag/0G8J), whose proof covers nonreduced bases. Cartier plus coherent cohomological dimension one gives the conjugate sequence. End terms are vector bundles, so H is locally free of rank 2g. |
| Lines 878–892, crossing maps | With ω_j-ω_i=db_ij, q gives [b_ij], β gives the glued Cω_i, and α sends [a_ij] to (0,F^*a_ij). Hence qα is coherent Frobenius and βι is Cartier. The twists are retained. |
| Lines 897–915, cup-product signs | The totalization sign (-1)^{s r'} gives b_ij w_j in the first order and its negative in the reversed order. W is isotropic and both cross blocks are perfect. |
| Lines 966–1031, transpose and ranks | The normalized trace sends F^*a_ij ω_j to the same scalar as a_ij Cω_j. Thus β is transpose under z↦〈-,z〉. The adjoint formulas use this exact convention. Kernel/image equalities follow from injectivity and surjectivity in the two bundle sequences, not only fibre dimensions. In particular full F_H has constant rank g. |
| Same proposition, Lagrangian and ordinary locus | im α is a rank-g subbundle and is isotropic. Its annihilator equals it by the perfect pairing and the quotient sequence. Invertibility of q restricted to im α is equivalent to complementarity with W. Its Serre transpose is C_W, so the equivalences hold over S. |
| Lines 1040–1064, quotient sheaf corank | H^0(O')→H^0(F_*O) is an isomorphism over the field. The top C map on H^1(ω) is an isomorphism by normalized trace duality. The two truncated exact sequences and Q≅Q^∨⊗ω' follow. Their common corank is h^0(Q), with no assertion about stable ranks of iterates. |
| Lines 1066–1103, elliptic examples | The affine gradients and the homogeneous Z-derivative at infinity establish smoothness. Substituting x=u/v gives the two displayed regular-differential formulas. Cartier fixes dx/x and kills dx. Thus coherent ranks 1 and 0 coexist with full de Rham rank 1 on both curves. A degree-zero line with a nonzero section is trivial, giving the stated Q distinction. |
| Lines 1105–1120, final scope paragraph | Arbitrary coefficient rings are confined to the algebraic formulas; proper smoothness, smooth Picard, and cohomology/base-change hypotheses are retained in the corresponding applications. The corrected nonsmooth paragraph controls the final qualification. |

## Attribution and final review boundary

The chapter credits the known geometric quotient pairing and theta line to Raynaud, the geometric higher-boundary duality to Mehta–Srinivas, Cartier's transpose theorem as recorded by Serre, and the perfect-field de Rham operators and kernel calculations to Oda. These exact locators were checked in the earlier source-attribution phase and are recorded in `EXTERNAL_CT9_ATTRIBUTION.md`. The additional proofs have identifiable purposes: broader coefficient-ring scope, exact scalar/sign normalization, imperfect-field quantifiers, and family arguments. No mathematical-priority claim is warranted by the failure of a bounded literature search to locate an identical scalar or example.

The bibliographic byte hashes and newly opened normalization locators are recorded in `EXTERNAL_REFEREE_SOURCES.json`; raw external PDFs and their text extractions remain outside the deliverable archive. This report does not certify external foundational papers line by line, a Lean kernel replay, an exhaustive erratum search, or an untouched later chapter revision. Its conclusion applies to the mathematical hash specified above and the successor changes expressly checked below.

## Successor addendum — 5 December 2026

The successor has 1,182 lines and SHA-256 `28161c3d18a8f6fc388344ec27daf9379e8d5ea855e4bf23184bb3b0fedf7ef6`. Its full diff against the frozen mathematical revision was read. The changes comprise the short running title, a reorganized opening summary, proof-idea paragraphs, the precise Tong source note, a split display, and explanatory sentences before the characteristic-two argument and elliptic examples. No theorem statement or proof formula was altered by those changes.

The Tong note at successor lines 470–477 agrees with R8: it gives the published locator and the characteristic-two qualification, while preserving perfection and the theta-line result. All added proof outlines correctly describe the existing arguments. The source-exposure statement for the curve alternation remains unchanged by the addition of an outline.

A citation-key comparison on this successor found **20 distinct cited keys, 20 bibliography entries, and zero missing keys**. `TomeASastry2004`, `TomeANayakSastry2019`, and `TomeATong2010` are present with the verified titles, publication metadata and exact locators. R8 and R9 are therefore closed at this successor hash. The typesetting/build review remains the root's separate responsibility.
