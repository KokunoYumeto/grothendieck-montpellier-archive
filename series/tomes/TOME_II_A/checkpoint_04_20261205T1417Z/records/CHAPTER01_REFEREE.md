# Chapter 1 adversarial referee report

## Identity, exposure transition and reviewed versions

Referee: **GPT-6 Astra (OpenAI)**, ChatGPT Pro mode designated by the task; numerical effort is not exposed. This is a separate-worker, same-model mathematical review. It is not an independent-model review, a human referee report, or a formal certificate.

The coordinator explicitly authorized the transition from statement-only reconstruction to source-exposed review after the following three records were frozen:

| Record | Preserved SHA-256 |
|---|---|
| `PD_STATEMENT_ONLY_REPROOF.md` | `ad9e9c66fcc52d3fe6874cc80f9d7e2a8a7f921f28fcc5d248e96b516517c6b5` |
| `PD_EXTRA_STATEMENT_ONLY_REPROOF.md` | `728f29fb20b0a2ddf86131625021d1b07560e7d39a066b4907d9e239d6b6b28f` |
| `PD_ENVELOPE_STATEMENT_ONLY_REPROOF.md` | `d32ea28d096ef4c1fe0cad171e699a756e5c00a2ebd602f717702cdfa96e6c34` |

Those files were not edited during this review. Their earlier exposure boundaries continue to describe the earlier work; this report describes the subsequent source-exposed phase.

I read the complete initial chapter `chapters/02_divided_powers_transport.tex`, SHA-256 `5c425219bffdfdcf0a55a4f1d6c4ca2d7d389d4b208dce6c288999abb1c063e4` (1,745 newline-counted lines). I then read the exact diff to the 2,026-line successor, SHA-256 `337a6f2cf9584b678dd8292d184f6eb023a62394fa6f8ef14110a6399e3105f0`. The comparison file `chapter01_before_pe.tex` was independently hashed and equals the initial reviewed version, so this is a complete successor review rather than a comparison against an unidentified draft.

This report was initially recorded while one explicit historical-scope sentence and the final typesetting successor were pending. The final-version disposition below records the subsequently inspected change and exact accepted chapter hash.

## Result of the mathematical review

No unresolved mathematical defect was found in the proved body of the reviewed successor. The principal nontrivial arguments agree with the independently frozen reconstructions, and their hypotheses are maintained in the printed statements. The additional binary detector and version-specific KKM corrections were checked separately in this source-exposed phase.

One small formula defect in the initial version was reported and repaired. Two source-scope precisions were incorporated in the successor. A final request makes the still-unmatched full historical cartesian claim explicit in the printed text; it does not change a proved proposition. These items and their exact status are listed below.

## Issue ledger

| ID | Exact location or claim | Reason | Proposed repair and current status |
|---|---|---|---|
| R1 | `ex:pp-line`, the Hasse jet expansion and monomial formula | The initial sum ran through `m=n` while writing `x^(r-m)` even for `m>r`. A zero binomial coefficient does not make an undefined negative power an element of `R[x]`. | Use `min(n,r)`, specify `r>=0`, and give the value zero for `m>r`. **Resolved and inspected in successor 337a6f2…** |
| R2 | New `prop:pd-envelope-presentation-2/3` and the literal manuscript question at 5/035 | The clean mathematical presentation must not silently decide the overwritten final boxed formula. The initial chapter did not yet contain the envelope propositions or an explicit corresponding reading gate. | State the full clean relation families and keep the overwritten exponent alternatives separate. **Resolved and inspected:** the successor proves PE-1–3 and explicitly retains the 5/035 reading problem after PE-3. |
| R3 | Paragraph citing Fiorot, after `prop:transport-formalization` | The source's differential-complex comparison is bounded in complex degree. That condition is distinct from the fixed shift in AR morphisms and should not be implicit. | Say “comparison of bounded differential complexes” and retain `Q^0` localization and the complex/coherent/ordinary-pro hypotheses. **Resolved and inspected in successor 337a6f2…** |
| R4 | Historical full cartesian `Q^i` component, after the Liu/Fiorot comparison | The printed exclusions correctly distinguish categories, but the still-unmatched whole historical cartesian assertion was explicit only in the records. The book should distinguish that source-identification gate from the proved component results. | Add an explicit statement that the full historical cartesian assertion still requires its precise maps/category to be identified and is not asserted by the component comparisons. **Resolved and inspected in `rem:transport-cartesian-scope`, final successor 786236e…** This is a placement clarification, not a defect in a proved result. |
| R5 | Own-archive citation `TomeAHua2026PD` | The archive source is not independent external verification, and its displayed authorship treatment is governed by the coordinator's publication convention. | The merged and chapter bibliography entries omit the personal author field, use the archive key/version, and expressly identify the material as part of the research archive, fully proved in this chapter. The prose now says “archive v3.” **Inspected; no remaining mismatch found.** |

No correction was requested to the coefficient normal form, the envelope relation families, the Beck/Kähler theorem, the rational coefficient-category equivalence, the AR quotient proof, or the compatible contraction.

## Decisive mathematical steps checked

### Free PD algebra, principal data and envelope presentations

The principal normalized-sequence criterion keeps both membership `d_n in pi A` and the composition identity. Its representative-independence argument works with zero divisors: the difference of two powers is divisible by the difference of their representatives, and `d_n` is a multiple of `pi`. There is no illicit cancellation. I subsequently opened the actual transcription at 5/045:21–56; its product and iteration identities match this criterion.

The module quotient and polynomial-law statements retain arbitrary modules and arbitrary scalar extensions. The torsion example distinguishes `Gamma_Z^2(Z/2)=Z/4` from the invariant tensor square and supports the scalar-relation warning.

For `prop:pd-envelope-presentation-1`, the augmentation cancellation proves `K intersect J=KJ` because `j` is linear on the actual module `I`. It does not divide by an element of the coefficient ring. The product ideal is PD-stable by scalar homogeneity and addition, and the final universal property uses targets with specified PD structures and no unmentioned base compatibility.

For `prop:pd-envelope-presentation-2`, digit boxes prove the free ordinary presentation. Carries terminate: each retains the finite weight, which bounds all occurring indices, and replacing a p-fold power by the next variable reduces total exponent count. The proof then identifies the relation ideal through strong induction on the divided index. At a p-power it uses the displayed difference expansion; at another index all digit factors have smaller indices. This proves equality with the full module relation ideal. The passage `Z_0(x)=x` removes precisely the degree-one relations, which are tautologies in the coefficient ring.

For `prop:pd-envelope-presentation-3`, the annihilator relations follow from the exact module kernel of `At -> (lambda)`. The difference-family equality is an integral binomial/product identity across all degrees. The p-local restriction to prime-power annihilator relations follows from digit factorization. The dual-number example has a genuine free box basis with nonzero coefficient `epsilon` at `T_1`, so the stronger linear-annihilator replacement is actually false.

The fixed-ideal counterexample is placed in the right category. It defines an ordinary map out of the envelope, but its kernel contains `T_1(epsilon)` without containing its p-th divided power. Thus the counterexample neither contradicts the envelope presentation nor proves a statement about an unidentified smaller source relation list. I opened the 5/032–033 and 5/035 transcriptions after the blind proof was frozen; the clean full families and the overwritten final expression remain visibly different source tasks.

### Finite coefficient rings and exact weights

The finite free algebra is identified with a homogeneous divided-basis quotient, so freeness and weight truncation are established before translating the variables. The nonhomogeneous PD quotient uses the exact augmentation kernel equality and the explicitly stated p-regularity of `W`.

In `thm:pd-normal-form`, both lattice inclusions are proved. The inclusion of the proposed coefficient lattice in the ordinary ideal comes from successive translated relations and the terminal constant. For the reverse inclusion, the strengthened descending induction controls multiplication by each variable, including every further carry. At the top variable, a surviving earlier index retains its required exponent; when no earlier index remains, the scalar coefficient has exactly valuation `nu-r+p m_nu=C_nu-r`. The constant basis vector is covered by the same weight convention. Consequently the argument proves individual coefficient ideals, rather than inferring them from total length.

The scalar annihilator follows from the constant coefficient, independently of length. The DVR hypothesis is confined to the length calculation. The examples distinguish ordinary quotients from PD quotients and retain the nonzero image `-2 mod 4`; compatibility with canonical base powers is not smuggled into the universal problem.

The nilpotence arguments distinguish ordinary nilpotence, pointwise termination, uniform PD weight cutoffs, and a factorial-weighted logarithm cutoff. The exponential/logarithm proof uses a finite torsion-free integral model before evaluation in a torsion target. Canonical exact-weight bounds are attained in `Z_p`; the full tail ideal uses a minimum over all later weights. The exceptional binary boundary and the finite DVR quotient test are correctly quantified.

### Beck modules and differential corrections

The nonunital convention and the right `R`-action of `U(A)` are explicit. The module operations are not treated as ordinary scalar-linear maps when they are Frobenius-semilinear. The full section identity is maintained, and the two-term prime specialization is restricted to a p-local base.

The short diagonal mechanism for ordinary Kähler differentials is valid with arbitrary modules. I also read `CHAPTER_01_BECK_CONSTRUCTION.md`: the two augmentation ideals intersect as claimed because the unitizations split as `R`-modules; their PD structures agree on mixed tensors; multiplication is a PD map; its kernel and its square are stable. This supplies the decisive points omitted from the shortened classical-theorem discussion. The separate blind record contains a different free-presentation-and-descent proof, so the abbreviated body does not leave a general existence claim supported only by an example.

The exact arXiv-v2 PDF of Kmail–Kozak–Miller was inspected through its local extraction; its PDF SHA-256 is `c4e89b40e456d8df183129e06eabde8bf10257c9faa1d42925160dce6e5d4b52`. The missing product term after Lemma 5.2, the plus sign in the displayed presentation before Theorem 5.4, and the PD-indecomposable claim in Remark 6.4 occur at the stated locations. The chapter's rational derivative and free-variable diagnostics refute those exact expressions, while preserving the general theorem and the ordinary-indecomposable factorization. No later publisher revision is judged.

For the binary detector, I independently checked its displayed prime operation: the addition defect is precisely `zz'`, and scalar multiplication reduces to its constant coefficient plus a multiple of `uv`. The reconstructed third and fourth operations are necessary and the later operations vanish. I opened the cached primary Stacks 07LJ text and confirmed the claimed characteristic-two failure of its displayed operation at `u+v`. The chapter limits the correction to this finite algebra and does not infer the all-prime or subsequent cohomological assertions.

### Principal parts, arbitrary coefficient sheaves and inverse systems

The universal principal-parts argument follows from actual iterated commutators and does not assume module flatness. The repaired affine-line formulas now have well-defined polynomial terms in every degree.

For arbitrary sheaves of coefficient modules, finite principal-part bases permit coefficient extraction without quasi-coherence. The construction of reverse transport from the cocycle, pulled back to `(x,y,x)`, avoids a finite-matrix inversion argument. The rational equivalence uses invertibility of factorials, includes morphisms, and has the explicit characteristic-zero-but-not-rational countertest over `Z[x]`.

The prolongation proof retains the order shift and the correct scalar actions. The augmented extra-vertex homotopy uses the sign `(-1)^q`, descends through every diagonal power, and commutes with transitions. Hence its inverse-limit exactness follows from a displayed contraction, rather than a general exactness assertion.

The AR proof keeps one uniform shift for all indices, proves the Serre property, supplies actual kernels and cokernels after shift localization, and then obtains the quotient universal property. The faithful affine formalization is a statement about actual finite-order `R`-linear maps. Its augmented chain-map assertion is correctly made in `AR(R-Mod)`, not for an unjustified common `A`-action.

The adic recovery statement is the finitely generated ideal theorem for arbitrary rings and modules. Its finite-generator telescoping proof is valid, and the cached primary Stacks 05GG statement matches this stronger scope. The zero-limit/non-AR-zero example and the nonsurjective `Z -> Z_p` limit example delimit the claims correctly.

## Computation review and its limits

I read all five current program sources, rather than relying only on pass summaries:

- `code/check_pd_coefficient_rings.py`;
- `code/check_pd_elementary_from_definitions.py`;
- `code/check_pd_differentials_from_definitions.py`;
- `code/check_transport_from_definitions.py`;
- `code/check_pd_envelope_from_definitions.py`.

I inspected their stored result files and the coordinator's `ROOT_CHAPTER01_VERIFICATION.md`. I did **not** rerun the programs in this referee phase, so the execution claims remain attributed to the recorded runner.

The coefficient program constructs actual multiplication matrices in the homogeneous divided basis, changes to the translated basis, and compares the resulting column lattice with the proposed diagonal p-local lattice. Integral scaled coefficients plus full rank modulo p are sufficient for equality in each tested finite case. Its Smith calculation is an additional invariant check, not a substitute for the coefficient comparison. The wrong-annihilator control is tested against those matrices.

The elementary program computes divided powers by exact integral addition/iteration coefficients before reduction and tests exponential/logarithm compositions and group laws. The differential program computes ordinary derivatives in the characteristic-p polynomial presentation and compares the full convolution formulas; its finite calculations are not presented as a proof of the general Beck theorem. The transport program constructs cofaces and the signed contraction by actual coordinate insertion/evaluation, with explicit wrong-sign, same-index and scalar-action controls. The envelope program enumerates complete finite torsion-sensitive rings and compares the actual sets `K intersect J` and `KJ`, including the zero-ideal control against the naive quotient.

These are meaningful bounded checks with adverse controls. Their inputs and ranges do not prove the unbounded or arbitrary-base results; those have the separate mathematical arguments reviewed above. No formal-proof execution is claimed.

## Source, bibliography and library-link scope

The current source-check records and opened identities were compared with the printed claims. I personally opened the relevant manuscript transcriptions, the exact KKM v2 extraction, the cached Stacks 07LJ and 05GG primary texts, and Liu's supplied primary text around the geometric formalization. Other primary-opening claims, including Berthelot–Ogus, remain attributed to their explicit source-opening records rather than being recounted as fresh personal openings here.

The inventory worker was asked for a narrow read-only check of exact library links and category/source qualifications. It confirmed the two unqualified matches:

| Library number | Printed label | Scope |
|---|---|---|
| 229.66 | `prop:pd-single-operation` | Exact p-operation criterion; the historical proof-slip record remains distinct. |
| 699.224 | `thm:pd-canonical-weight` | Exact strengthened same-eid integration statement; the original narrower complete-ring form is preserved separately. |

Library entries 699.233 and 252.2 quantify over all primes, while `prop:pd-binary-detector` is characteristic two only. They are partial source matches and must not be printed or promoted as exact whole-statement equivalences. The inspected proposal manifest excludes them from unqualified exact links. Final theorem numbers and page links must still be taken from the accepted final aux files by the coordinator; this report does not invent them.

Classical theorems are cited with short mechanisms or proof outlines rather than being represented as new results of this run. The longer current arguments belong to the exact coefficient calculations and newly explicit envelope presentations. Source-version reports about formalization are kept separate from executed verification.

The Q2 overwritten-box reading gap remains explicitly printed after PE-3. The Liu bounded-shift setting, ordinary `Pro(Coh)` setting over `C`, bounded differential-complex localization, and adic recovery setting are distinguished. The extra historical Q3 cartesian assertion is still a source-identification issue, not a mathematically open theorem or an accepted consequence of those component results.

## Publication boundary

This is a mathematical and source-scope referee record for the reviewed Chapter 1 body. It does not certify final typesetting, final bibliography rendering, all label/page links, an independent model check, or the rest of the tome. Final PDF/visual/build checks and row-specific status promotion remain separate coordinator gates. The complete tome remains **INCOMPLETE**.

## Final-version addendum

The final reviewed chapter is `chapters/02_divided_powers_transport.tex`, **SHA-256 `786236e205115ca026550efb62e379c7d0774312394abe731f47df191ce1963e`**, with 2,039 newline-counted lines and 9,394 words. I read its complete diff against the initial reviewed 5c425219… file; that comparison includes the already reviewed PE insertion and all subsequent scope and layout changes.

The new `rem:transport-cartesian-scope` states explicitly that the component results do not identify the full cartesian assertion for the historical `Q^i` systems at 7/006–009, that its precise maps and coefficient category still require specification and matching, and that no such additional comparison is supplied here. This resolves R4. The revised envelope-map paragraph displays the iteration coefficient and preserves the non-PD-kernel argument. The shorter formalization paragraphs retain their version-specific scope and the absence of any certificate execution. They change no theorem hypothesis or conclusion.

Final disposition of the requested R1–R4 checks:

1. **R1 resolved:** the Hasse sum uses `min(n,r)` and the operator is explicitly zero for `m>r`.
2. **R2 resolved:** PE-1–3 are proved in their precise universal-envelope category, and the literal overwritten 5/035 expression remains a reading gate.
3. **R3 resolved:** the Fiorot comparison explicitly concerns bounded differential complexes, retains its localization, and remains in its stated complex/coherent/ordinary-pro setting.
4. **R4 resolved:** the additional historical cartesian assertion is explicitly retained as an unmatched source-scope component, outside the proved-body conclusions.

**Mathematical referee acceptance:** the proved Chapter 1 body at the exact final hash above is accepted. No unresolved mathematical issue remains in that printed proved body after this review. The extra source-identification tasks Q2 and Q3 are explicitly separated; this acceptance does not promote them to proved whole-source claims. The bibliographic/archive handling and exact/partial library-match distinctions inspected above remain consistent with that scope.

All three frozen blind records were hashed again after the final chapter diff, and all three hashes are unchanged. The final PDF builds, actual visual checks, aux-derived numbers/pages, inventory promotion and scheduled archive saving remain coordinator tasks; this referee acceptance does not claim their execution. The whole tome remains **INCOMPLETE**.
