# Chapter 1 successor: source-exposed mathematical referee

**Reviewer:** `/root/pd_reproof`, GPT-6 Astra (OpenAI), task-designated ChatGPT Pro mode; numerical effort not exposed. **Date:** 5 December 2026.

**Final mathematical disposition:** the Chapter 1 proved body is accepted at SHA-256 `55f552483c5494e093c7e7402f42041fa882cbee655fc83ef2c1994fe00a309a` (2,522 newline-counted lines). Two issues found in the initial successor were repaired and the repairs inspected. No unresolved mathematical issue remains in the proved body at this exact hash. This is a continuing same-model, source-exposed review. It is not a new blind reproof, different-model replication, external referee report, or formal certificate.

## 1. Exposure boundary and preserved records

The earlier complete report `CHAPTER01_REFEREE.md` is preserved, SHA-256 `b362fad167e569aeb7b1cad678d891fa788262044400269fd646987a128767b2`. It accepted the Chapter 1 proved body at chapter SHA-256 `786236e205115ca026550efb62e379c7d0774312394abe731f47df191ce1963e`. That acceptance applies to that snapshot; new mathematics is reviewed separately here.

The following frozen statement-only records were rehashed unchanged at the beginning of this pass:

| Record | SHA-256 |
|---|---|
| `PD_STATEMENT_ONLY_REPROOF.md` | `ad9e9c66fcc52d3fe6874cc80f9d7e2a8a7f921f28fcc5d248e96b516517c6b5` |
| `PD_EXTRA_STATEMENT_ONLY_REPROOF.md` | `728f29fb20b0a2ddf86131625021d1b07560e7d39a066b4907d9e239d6b6b28f` |
| `PD_ENVELOPE_STATEMENT_ONLY_REPROOF.md` | `d32ea28d096ef4c1fe0cad171e699a756e5c00a2ebd602f717702cdfa96e6c34` |

Root expressly authorized this successor pass after those records and the earlier full referee. I read the following new records in full, including the fresh worker's explicit input limitations. Reading them here does not retroactively alter their original exposure chronology.

| New input | SHA-256 when reviewed |
|---|---|
| `ROOT_CHAPTER01_SCOPE_COMPLETIONS.md` | `b5abd88d07895d941018be7ae8db4a5b42bea1a79a8b77a87c0fcbc308ed6b9d` |
| `ROOT_CARTESIAN_Q_BLIND.md` | `1d78b080acb3d4fd99ba15a928cd3f7bd5f31885da43c0825604ab321754e9f3` |
| `CARTESIAN_STATEMENT_ONLY_REPROOF.md` | `faa027d0fbf56904ec0e0e390ed3293aae0cb8eed5a359087a07ecb84d786bda` |
| `CHAPTER01_PRESENTATION_ATTRIBUTION.md` | `b8954a522d804a7fc0a81567db066c700927725b4454a88f248a207b161340bb` |

I also read `BLIND_STATEMENTS_CARTESIAN_Q.md` and `CHAPTER01_REMAINING_SOURCE_STATEMENTS.md`. My reading is source-exposed; I make no independent blind-reconstruction claim for CQ. The fresh CQ worker treats the TR-6 exactness/stationary statement as an explicit input and independently derives its required compatibility, rather than claiming another reproof of every component of TR-6. Root and the earlier separate worker had already reconstructed those components.

## 2. New mathematical scope checks

### S1. Valuation threshold without discreteness — accepted derivation

V1 uses a characteristic-zero field with a **real-valued** nonarchimedean additive valuation normalized by `v(p)=1`. Integers have nonnegative valuation, and Bezout with `p` makes every integer prime to `p` a unit in the valuation ring. Legendre therefore gives

`v(pi^n/n!) = n(a-1/(p-1)) + s_p(n)/(p-1)`, where `a=v(pi)`.

The powers `n=p^r` prove necessity of the weak threshold and failure of convergence at equality; the positive linear term proves convergence at the strict threshold. The same calculation after subtracting `a` gives membership in `pi V`. No discreteness or completeness is used. It would be a scope error to replace the real-valued hypothesis by an arbitrary ordered value group without defining the limiting assertion, or to infer ideal membership in a proper subring of the valuation ring from this valuation bound. The source record explicitly avoids both errors. DVR quotient conclusions retain their own DVR hypotheses.

### S2. All-prime finite PD detector — accepted derivation

D1 uses the actual nine-dimensional monomial algebra and its ideal `K`, with `K^3=0` and `uv != 0`. For odd `p`, the operation `pi(z)=a u+c v` is additive, all mixed degree-`p` products vanish, and scalar homogeneity follows from `r^p` being the constant coefficient in this algebra over `F_p`. Thus the single-operation criterion applies. The displayed generating polynomial follows by digit reconstruction; coincident degrees must be added at `p=2`.

The proof checks **uniform total PD weight**, not just individual termination. Three positive PD factors vanish; nonzero pairs can have only degrees `1` or `p`. Hence `K^[2p+1]=0`. The detector identities follow from `gamma_p(x^2)=u`, `gamma_p(y^2)=v`, `gamma_p(xy)=0`. For symbolic coefficient extension the coefficients are `a^p,c^p`, as the new program correctly uses; the record's simplification `a^p=a` is legitimate for its stated base field `F_p`.

This resolves the all-prime algebraic scope once the exact polynomial and nilpotence convention are printed. It does not by itself prove a Dieudonne or crystalline comparison that uses the detector.

### S3. Cartesian comparison in ordinary Pro — accepted CQ-1/CQ-2 derivations

Both proofs correctly reduce the finite tensor comparison to two quotient filtrations in `C=C_(j+1)`. With `H=I_j C`, `L` the ideal generated by the image of `I_(i+1)`, and `F=I_(j+1)`, they establish

`F=H+L`, and `F^(2n+1) subset H^(n+1)+L^(n+1) subset F^(n+1)`.

The equality of ideals uses differences of tensor vertices, including the final coefficient vertex and `alpha(0)`. It covers noninjective and nonsurjective vertex maps and the zero simplicial degree. Quotient tensor presentations use right exactness only; no kernel is tensored injectively and no Tor vanishing, flatness, finite generation, smoothness or characteristic hypothesis is hidden.

The inverse is represented by `T_(2n) -> B_n`, and the two composites are exactly quotient transitions. Tensor associativity proves identity and composition compatibilities. The comparison for a fixed target degree preserves its vertex-0 action. The entire cosimplicial family has varying `P^j` actions; vertex maps moving 0 need not preserve one common left `A` action.

The arbitrary-sheaf extension is sound. Local affine products give a neighbourhood on which the small diagonal is closed. Tensor products of the finite thickening stalks are already local, because the summed ideal is nilpotent with local quotient. The canonical ring-sheaf maps are constructed before tensoring the actual coefficient sheaf; no quasi-coherence assumption is smuggled in. Most importantly, `2n` is a **single global cofinal index**, so the sheaf proof needs neither a finite affine cover nor quasi-compactness. It does not assert a general inverse-limit exactness theorem.

### S4. The canonical comparison in AR — accepted CQ-3 derivation

For `B_n=A[u,v]/(u^(n+1),v^(n+1))` and `T_n=A[u,v]/(u,v)^(n+1)`, the kernel consists of surviving rectangular monomials of total degree at least `n+1`. For every fixed shift `r`, set `n=r+1`. The element `u^n v^n` belongs to the source kernel at index `n+r=2r+1` and remains nonzero at index `n`. The kernel is therefore not AR-zero.

The fresh worker supplies a useful direct check from the bounded-shift Hom definition: a left inverse would imply one uniform shift killing all these kernels, contrary to the monomial calculation. No assumption about an abelian quotient category is needed for that argument. The same kernel is zero in ordinary Pro via the index `2n`. The claim concerns the **specified canonical comparison** and does not exclude every abstract AR isomorphism between the two systems.

### S5. Differential compatibility — accepted CQ-4 derivations

The untruncated map is `1_(C_q) tensor D`. For a diagonal difference `d_(t,a)`, its commutator is minus the coefficient commutator of `D`. Expanding over `n+r+1` differences leaves at least `n+1` differences after every nonzero iterated commutator. This proves the claimed order shift without assumptions on the coefficient module.

The source-side base-change map is balanced because the prolonged operator is linear for `P^i_(n+r) -> P^i_n`. Its square with beta commutes before quotienting. The augmentation and every coface also commute, so stationary recovery gives `D` itself. A chosen contraction need not commute with `D`; final-coefficient linearity is not asserted. For a sheaf differential operator the fixed-shift assertion requires one global finite order bound, as the worker explicitly states. The cartesian inverse may still require `2n`; these two index changes are not conflated.

### S6. Additional successor statements — inspected and accepted

The new multinomial and integer-scalar corollary follows by repeated addition and product identities; the negative-integer case uses the addition identity at `x+(-x)=0`, inductively, and has no division or torsion assumption. The nonunital convention is correctly interpreted in the unitization.

For `prop:pd-coefficient-refinement`, polynomial monomials remain independent with arbitrary module coefficients: `(B tensor_R N)[t_1,...,t_r]` is a direct sum of copies of `B tensor_R N`. Substituting `t_ij=t_i` gives exactly the printed row-sum formula, including symmetry and successive binary refinement. The statement retains all coefficient algebras and arbitrary modules. `prop:pd-law-reconstruction` invokes Roby's full endomorphism/substitution condition on the polynomial ring in countably many variables, not just finite small-sum tests or a set function over the ground ring. The cited primary statements match this scope.

The newly separated historical coefficient `c_n=(p!)^(v_p(n!))/n!` and the digit coefficient `u_n` need not coincide as rational units. Their residue comparison uses `F(n)=n!/p^(v_p(n!))`, Wilson's congruence and the already established factorial-unit formula. The example `p=3,n=2` gives `1/2` and residue 2 for both. The elementary digit bound includes the extra digit `ell+1`, and its logarithmic growth proves `s_p(n)/n -> 0`.

For `cor:pd-witt-artinian`, the earlier normal form gives a finite-length `W(k)`-module. The positive ideal has total PD weight cutoff `p^(nu+1)` because lifts have positive weight and each divided operation multiplies it; hence that ideal is nilpotent. Its quotient is `k`, so it is the unique maximal ideal. Every target in the **compatible residue-field category now printed** satisfies the distinguished-element cutoff used in `thm:pd-finite-initial`; that theorem supplies the unique local PD map and residue identity. Compatibility with the canonical PD structure on `pW(k)` is correctly excluded from this universal problem. The explicit residue compatibility was essential to remove the ambiguity reported in S-R2 below.

The new source-axiom counterexamples are actual counterexamples: in the proper square-zero ideal of `Q[epsilon]/epsilon^2`, the zeroth operation is not in the ideal, and `x=0,y=epsilon,n=1` refutes the formula using `x` in both factors. They do not purport to decide uncertain handwriting. The cleaned scalar relation has the operation defined on an element of the source ideal.

## 3. Source and attribution checks personally performed

I read the complete attribution record and then personally opened the following primary passages:

- [Stacks 07HC](https://stacks.math.columbia.edu/tag/07HC), full Lemma 60.2.4 statement and proof, including arbitrary generators, all linear relations and the descent intersection. The zero-base-PD, one-generator specialization gives precisely `t-lambda` and `a^n t^[n]` for `a lambda=0`. PE-3's powered-annihilator presentation is therefore classical.
- [Stacks 01KJ](https://stacks.math.columbia.edu/tag/01KJ), Lemma 26.21.2, including the affine-neighbourhood proof of the diagonal immersion. This supports the nonseparated sheaf setting; it does not itself prove CQ.
- [Stacks 07GS](https://stacks.math.columbia.edu/tag/07GS), Lemma 23.5.3, hypotheses, single-operation criteria and digit formula. This applies to an operation on a fixed ideal, not arbitrary chosen higher functions described only by ordinary envelope relations.
- Roby 1963, local primary text from PDF SHA-256 `1679797ecbd2a655d8d0dfe38ffe28bc8c49b881bf84bb965d018190c331e330`: Proposition-and-Definition IV.1 p. 265; Theorem IV.1 pp. 266–267 and its explicit coefficient formula; Proposition IV.4 p. 271; Proposition IV.8 p. 284; Appendix I pp. 343–344. The last appendix explicitly assumes a field of characteristic `p`; it is not an unchanged source theorem over every p-local ring. The earlier theorems permit arbitrary modules and supply the needed precise reconstruction and quotient statements.
- Grothendieck 1974, original French scan, Chapter IV §1.2, printed p. 69, personally viewed in `Grothendieck1974French_p65.png`. It states the signed exp/log formulas, pointwise termination conditions and inverse property, and separately the total-weight and weaker logarithm conditions. The pointwise theorem is classical and should not receive a long purportedly new proof.
- Grothendieck 1968, printed p. 348, personally viewed in `Grothendieck1968_p348.png`: fixed-shift differential formalization, surviving left action, stationary recovery, and cartesian assertion. Its final compressed base-change sentence reverses module direction relative to the displayed ring direction. The newly typed beta avoids repeating that wording. The current two-filtration comparison does not amount to a claim that every historical indexing convention has been contradicted.
- Supplied French `7_scan003.tex` through `7_scan009.tex`, read in full. They distinguish the ordinary pro-ring, different vertex actions, extreme-right coefficient tensor, cartesian family, bounded differential morphisms, and the question about coefficient/exactness scope. This is consistent with a precise ordinary-Pro cartesian theorem and a separate AR differential statement.

I also personally read the supplied French `5_scan011.tex`, `5_scan041.tex`, `5_scan043.tex`, and `129_scan113.tex`. The coefficient-one question concerns iterates of the prime operation; the refinement page leaves an abbreviated converse and uncertain characters; the last page contains the two displayed axiom defects and the weaker weighted convention. These are readings of supplied transcriptions, not claims of a fresh examination of their manuscript images.

I did not repeat the source worker's literature search or claim its bounded not-found outcomes as an independent search. The source record's negative search is not mathematical priority evidence. The PE-1 intersection mechanism and PE-2 explicit complete relation list may be explained at the scope proved here while crediting their classical constructions. All theorem metadata and exact locators still need to survive the successor diff.

## 4. New computational checks: source review and stored outputs

I read both programs in full and inspected their stored JSON outputs. I did **not** rerun them in this referee pass; execution remains root's recorded check. This distinction matches the earlier referee methodology.

| Program | Reviewed SHA-256 | What it actually checks |
|---|---|---|
| `check_cartesian_from_definitions.py` | `62ab6247cc8d7a9ae292953f0137883e34f3c8521d8ef2b3da523b42c8493ec1` | Actual square-zero-variable tensor algebras over `Z/q`, `q=2,3,4`; augmentation-kernel ideals, their powers and quotient modules are represented by integer Hermite lattices including the modulus lattice. This handles `Z/4` as a ring, not as a field. Modules include `A/(t)` and `A/(2)`. |
| `check_finite_pd_detector_polynomials.py` | `615b559aca45230e24a6d55da54458427f422ae5194f8b1fa785610becebabaf` | The actual nine-monomial quotient multiplication over polynomial coefficient rings modulo `p`. It verifies addition, scalar, product, iteration, overweight-pair and triple-product identities at `p=2,3,5,7`; the coefficients retain their Frobenius powers. |

The cartesian output records 651 quotient comparisons, 264 failures of the stronger same-level assertion, 4,617 coefficient-vertex differential naturality checks, 13 explicit fixed-shift kernel controls, and a wrong-coefficient-vertex negative control. The finite detector output records 72 addition identities, 38 scalar identities, 348 product identities, 348 iteration identities, 191 overweight-pair identities and 864 triple-basis products across the four primes. Omitting the binary mixed term is rejected.

The symbolic program checks the entire finite nonzero support for each listed prime; all out-of-range operations vanish by its explicit formula. Its finite prime list is not an all-prime proof. The tensor-algebra cases and finite monomial controls likewise supplement the unrestricted algebraic proofs, rather than certify all rings or all shifts.

## 5. Actual successor diff, issue ledger, and final acceptance

The writer supplied `CHAPTER_01_SCOPE_SUCCESSOR.diff` against the accepted predecessor, preserved separately as `private_provenance/chapter01_pre_scope_786236e205.tex`. I independently hashed that predecessor and confirmed `786236e205115ca026550efb62e379c7d0774312394abe731f47df191ce1963e`. I read the complete actual diff to the first ready successor, hash `e7103989b7208105c4fb8fb1f99d1f76b80f05d0d7eb06d3c3c2f66b41eafd94`, and then the complete refreshed diff to the repaired successor, hash `55f552483c5494e093c7e7402f42041fa882cbee655fc83ef2c1994fe00a309a`. The second review included the actual repaired passages and the old theorem that supplies the Witt initiality corollary. No acceptance was issued merely from the writer's summary or structural checker.

| Issue | Precise claim and reason | Repair and disposition |
|---|---|---|
| S-R1 | `thm:transport-cartesian`, the decisive displayed containment: initial successor had `J=H+L,qquad`, missing the command backslash. This would typeset extraneous mathematical letters in the key equality. | Restored the missing backslash before `qquad`. Inspected in the repaired chapter and full diff. **Resolved.** |
| S-R2 | `cor:pd-witt-artinian`, residue-field identification in the initial category. If that identification is arbitrary, choose `k=F_(p^2)`, `B=k` with `W(k)->k` equal to reduction followed by Frobenius, and use the identity identification of its residue field with `k`. Its zero maximal ideal meets every cutoff, but a `W(k)`-map from the proposed initial object induces Frobenius on residues, not the required identity. | Require the residue identification to commute with the structural residue map `W(k)->k`. The repaired statement says this explicitly; the original universal-property proof then applies. Inspected in the repaired chapter and full diff. **Resolved.** |

The repaired detector also prints the source's exact comparison with `gamma_p(xy)^2=0`, while retaining the stronger individual vanishing. Its full polynomial, coincident-degree rule and total-weight cutoff agree with D1. The source-medium wording changes preserve the mathematical statements and do not claim new manuscript-image inspection.

The shortened PE-3 discussion now cites Stacks 07HC at exactly its one-generator specialization and retains the powered-annihilator rewritings and adverse example. The pointwise exp/log theorem now cites Grothendieck 1974 and retains a short torsion-safe mechanism. The full ordinary relation completeness proof for PE-2, the intersection proof for PE-1, and the separate wrong-operations/ordinary-map distinction survive. Longer new proofs have explicit outlines. Thus the new attribution changes shorten known results without deleting the decisive mechanisms peculiar to this comparison.

The clean Q2 envelope assertions are proved, but the overwritten final box at 5/035 remains a literal-reading gate after PE-3. Q3 has progressed beyond the previous report: the canonical ordinary-Pro cartesian comparison, the arbitrary-sheaf extension, the failure of its fixed-shift inverse, and differential compatibility are now explicitly proved. The historical-category remark states exactly these scopes, keeps Liu's fixed external order separate, and does not infer a general inverse-limit or cohomological theorem.

### Library-result scope

The two earlier matches remain unchanged. I also reviewed `INVENTORY_CHAPTER01_D1_LINK_IDENTITIES.json` and the inventory worker's exact statement comparison. The all-prime algebraic statements of the two formerly partial detector rows are now covered; their applications remain separate.

| Library number | Accepted printed label | Exact covered scope |
|---|---|---|
| 229.66 | `prop:pd-single-operation` | The p-local ideal-level single-operation criterion. |
| 699.224 | `thm:pd-canonical-weight` | The previously identified strengthened same-eid exact-weight/cutoff statement. |
| 699.233 | `prop:pd-all-prime-detector` | `E:RESEARCH_SA17:B:finite-PD`, source B.tex:1070–1081: the nine-dimensional algebra at every prime and the detector inequality. The new proposition proves these assertions and gives the complete polynomial. |
| 252.2 | `prop:pd-all-prime-detector` | `E:VOL_III_B_CRYSTALS:lem-dieu-finite-detector`, source 02_reduced_dieudonne.tex:175–197: the same all-prime finite algebra and complete generating polynomial, with coincident terms added. |

The old binary label is retained as an alias. Neither new detector link certifies a subsequent Dieudonne or crystalline application. Final theorem numbers/pages must still come from the accepted aux files; I do not infer them from library numbers. Inventory changes and publication remain root's responsibility.

**Acceptance:** no unresolved mathematical issue remains in the Chapter 1 proved body at `55f552483c5494e093c7e7402f42041fa882cbee655fc83ef2c1994fe00a309a`. The old full referee and all frozen blind files remain unchanged. This report does not claim that I ran the new programs or completed the successor PDF build or visual inspection. Root retains the final build, PDF, auxiliary-link, inventory and archival gates. The complete tome remains **INCOMPLETE**.
