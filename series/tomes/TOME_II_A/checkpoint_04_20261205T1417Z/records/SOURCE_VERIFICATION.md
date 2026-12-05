# TOME_II_A: external source verification

Date: 5 December 2026. Worker: TOME_II_A / sources, GPT-6 Astra (OpenAI), ChatGPT Pro mode; inherited effort setting, whose value is not exposed in the worker context. This is a source and statement audit. It is not a local execution of any external formal proof, and is not an independent proof check of the recent preprints listed below.

## 1. What was opened

We read the supplied prompt, `RH_AND_AFTER/00_READ_FIRST.md`, the attached Lean declaration and main theorem files, the field catalogue, and relevant portions of the supplied field-state record. We searched the web with both available search engines. Date-sensitive searches used the stronger engine with recency filters; title-specific follow-ups used primary repositories, author pages, arXiv and Hexagon. We fetched the primary documents listed in `EXTERNAL_FETCHES.json` into scratch storage. Their URL, retrieval time, byte count and SHA-256 are in that file. No fetched document or unchanged attachment belongs in the deliverable archive.

The attached Alpöge PDF and the independently fetched PDF have the same SHA-256: `3fc97784b71ddd44ff8aa0a177e99622a1c61b13cfa843a0989ee4a7a0cfeb8d`. The attached Lean statement file has SHA-256 `79ef7ca776e42abe1f46caee13ea09bd19f1e2d0b1620d8d5d200258f33b47bf`, and its main theorem file `40da180aea415129d3f2c2f374c6ba4606be91a199871efc84a1d19a67a17c6d`.

## 2. RH and Dirichlet GRH: supported scope

The current primary evidence supports using the RH and Dirichlet-GRH theorem at the scope requested by the brief. The evidence is stronger than the initial announcement: it includes source declarations and reported completed independent kernel and statement-comparison checks.

| Source | Opened locator | Finding and permitted use |
|---|---|---|
| [Alpöge, remark](https://alpo.ge/remark.pdf), 20 November 2026 | Four-page PDF; pp. 1–4 | Announces the proof with Claude and its formalization. This announcement alone is not the verification certificate. |
| [Sernau, readable Lean edition](https://github.com/lsernau/grh-lean/blob/main/grh/README.md) | README, Theorems and Status; attached `grh/src/Statements.lean` and `grh/src/Main.lean` | The headline declarations cover all positive moduli and all Dirichlet characters, including imprimitive ones. They state nonvanishing for real part greater than one half, excluding the principal-character pole; and critical-strip zeros on the central line. The zeta declaration explicitly excludes the pole and the negative even integers. No claim about imprimitive zeros on real part zero follows. |
| [Lean-community maintained edition](https://github.com/leanprover-community/riemann-hypothesis) | README, Theorem Statements; [`src/Statements.lean`](https://github.com/leanprover-community/riemann-hypothesis/blob/main/src/Statements.lean), [`src/Main.lean`](https://github.com/leanprover-community/riemann-hypothesis/blob/main/src/Main.lean) | The same theorem names and mathematical scopes are present. Its README identifies the readable source commit `72fead102f663d5c7a407964a13dc0cf9d977207`. The current declaration file adds Lean module/public syntax; the asserted analytic scopes agree with the attachment. |
| [Sutherland, original-proof verification](https://math.mit.edu/~drew/grh/) | Summary and verification table; updated 27 November 2026, 17:27 UTC | Reports complete compilation, the three standard axioms only, Lean-kernel replay, independent kernels and exact matching of the five headline statements. Record this as a published verification report we opened, not as our own rerun. |
| [Sutherland, shorter-proof verification](https://math.mit.edu/~drew/shortgrh/) | Summary, verification table and memory note; updated 27 November 2026, 17:27 UTC | Reports successful checks of both readable and compact editions, including the paranoid Comparator route. The readable edition's lean4lean run needed 332 GB on the larger machine; the smaller-machine run was stopped without a verdict. This qualification does not undo the separately reported successful run. |

Exact background theorem identifiers available for citation are `riemannHypothesis`, `riemannZeta_eq_zero_re`, `LFunction_ne_zero_of_half_lt_re`, `LFunction_eq_zero_re`, and `LFunction_eq_zero_re_of_isPrimitive`. Analytic prose should exclude poles in the usual way; the formalized total functions need those exclusions explicitly. We did not independently verify the totally-real/CM-field extension, the universal half-plane statements, or the absence-of-exceptional-zero claims. They are unnecessary for the presently identified Tome A dependencies and must not silently acquire this audit's status.

## 3. RH dependency audit within this tome

The exact intersection of `RH_AND_AFTER/ours/NAMES_RH.tsv` with the 6,897 eids in `index/ENTRIES_TOME.tsv` contains two rows. A broader text search for `Riemann hypothesis`, `GRH`, and `Alpoge/Alpöge` finds ten rows. The difference is explained by run identifiers and a prior audit explicitly saying a theorem uses no GRH. There is no identified theorem in these matches whose analytic hypothesis can simply be deleted.

| Entry or group | Disposition |
|---|---|
| `E:DOSSIER_CRISTAUX_DESCENTES:ASSESSMENT:MP-SA15-102` and `E:DOSSIER_CRISTAUX_DESCENTES:CL-SA15-294` | Cote 8, scan 075 names a Tate-conjecture agenda without identifying a Dirichlet L-function. The Dirichlet theorem does not settle those cycle questions. Preserve the exact geometric scope and defer Tome B subjects to that tome. |
| `E:DOSSIER_CRISTAUX_DESCENTES:SOURCE:Andre2023` | Apparent identity mismatch: the row's text is an `ALPOGE20261120` check event from 26 November, not a mathematical statement from André 2023. It points to `CHECK_EVENTS.tsv:383`. Sent to the inventory worker for row-specific reconciliation. It must not be used as evidence that André proves RH. |
| `E:DOSSIER_DE_RHAM:CL-SA09-138E-037` and `E:DOSSIER_DE_RHAM:MP-SA09-43` | The recorded group-theoretic image theorem explicitly uses no GRH. Its conductor-eight obstruction is algebraic; there is no newly removed analytic hypothesis here. |
| `E:DOSSIER_DE_RHAM:MP-SA08-26`, `-32`, `-33`, `-34`, `-35` | The occurrences are identifiers of the `ALPOGE_BRIDGES` work on PD models, comparison axioms, paths and localization. A run name does not make these results conditional on RH. Their actual proofs and hypotheses still require the usual statement-by-statement treatment. |

This is a screening result, not a substitute for reading proof dependencies. The machine-readable match report is `EXTERNAL_RH_MATCHES.json`.

## 4. Recent work directly relevant to the mathematical scope

The supplied Hexagon list contains 73 works, many about Tome B. Searches of the archive catalogue and attached reference files found no mention of the following six arXiv identifiers. The audit therefore adds these primary sources to the literature queue. Their statements were opened in the full documents, at the locators given. Their proofs were not checked in this worker's source audit.

### Du–Zhao, prismatic Herr complexes

[Heng Du and Luming Zhao, *A prismatic Herr complex for Bloch–Kato Selmer groups*, arXiv:2611.37653](https://arxiv.org/abs/2611.37653), 27 November 2026, 49 pages. Opened pp. 1–9, particularly Theorem A (= Theorems 6.4 and 6.16), p. 3; Theorem B (= Theorem 5.7), p. 8; and Theorem C (= Theorems 7.1 and 6.17), p. 8. The standing hypothesis is an odd prime. Hodge–Tate weights use `HT(Q_p(1)) = -1`.

For crystalline or semistable lattices, the paper gives explicit complexes for prismatic cohomology. The localized Herr complex maps injectively in degree one to the corresponding Bloch–Kato local condition; this becomes an isomorphism after inverting p, and integrally for nonpositive weights. The effective crystalline syntomic complex reduces to `[M/uM --(phi-1)--> M/uM]`. The text explicitly separates this from integral surjectivity onto the local condition in positive weights. Use in the modern comparison chapter, retaining effectivity, sign conventions and the distinction between the two-term prismatic complex and its Frobenius fibre.

### Lê–Zuevsky, obstructions to de Rham–Witt splittings

[Hông Vân Lê and Alexander Zuevsky, *Retraction and obstructions for the de Rham-Witt complex of k[x], and Mackey functors of THH*, arXiv:2612.02526v1](https://arxiv.org/pdf/2612.02526v1), 1 December 2026, 48 pages. Opened pp. 1–7, 12–17 and 21–24. Relevant locators: Proposition 2.7 (weight contraction), Lemma 2.8 and Corollary 2.9 (pp. 16–17), Theorem 2.13 and Proposition 2.15 (operator defects), Proposition 2.16 (pp. 21–23), and the status table Proposition 2.17.

Over a perfect field of characteristic greater than two, the strict cycle-representative splitting fails already for k[x] at Witt length at least two. A contraction onto a minimal complex is a different assertion and is constructed. Weight-preserving minimal projections cannot commute with Frobenius, even when the homotopy is merely additive. Preserve the paper's stated characteristic restriction: it says some coefficient arguments extend to p=2, but does not claim the full coordinate theorem there. This is relevant to universal homotopy and Witt-operator compatibility, not evidence against Cartier's length-one theorem.

### Zhang, stacky de Rham–Witt realization

[Yuanning Zhang, *The stacky approach to de Rham-Witt cohomology*, arXiv:2610.28149](https://arxiv.org/abs/2610.28149), 20 October 2026, 58 pages. Opened pp. 1–3 and their theorem locators. Theorem A, p. 2 (= Theorems 3.38, 4.10 and Corollary 3.44), identifies de Rham–Witt realization with a symmetric monoidal equivalence from perfect F-gauges to bounded coherent complexes over the Raynaud ring, using the completed derived star product. The ambient equivalence uses the appropriate complete derived category, not all uncompleted modules. Theorem B, p. 3 (= Theorem 2.44), gives specializations of the r-Nygaard realization for smooth quasi-compact schemes over a perfect field. Use for the relationship among Witt operators, syntomification and prismatic filtrations. Keep the classical triangulated equivalence credited to Ekedahl, and attribute the enhancement and geometric description to this source.

### Anschütz–Le Bras–Rodríguez Camargo–Scholze, analytic prismatization

[Johannes Anschütz, Arthur-César Le Bras, Juan Esteban Rodríguez Camargo and Peter Scholze, *Rational analytic prismatization*, arXiv:2610.27918](https://people.mpim-bonn.mpg.de/scholze/analytic_prismatization.pdf), 20 October 2026, 193 pages. Opened pp. 1–9. Theorem 1.15, p. 7 (proved in Section 6), gives an equivalence on perfect complexes along the map from the relative Fargues–Fontaine curve to the rational perfect analytic prismatization modulo Frobenius, for smooth partially proper rigid spaces over Q_p; pullback on quasi-coherent sheaves is fully faithful. Proposition 1.12, p. 6, describes the Hodge–Tate gerbe with the Breuil–Kisin twist. The result is rational and has smoothness and partial properness hypotheses. It is not a replacement for integral crystalline Dieudonné classification on arbitrary reduced schemes. Use at the modern endpoint of the comparison chapter.

### Zhang, torsion F-gauge slopes

[Yuanning Zhang, *Harder–Narasimhan filtration of torsion F-gauges*, arXiv:2609.27089](https://arxiv.org/abs/2609.27089), 22 September 2026, 42 pages. Opened pp. 1–4. Theorem A, p. 2 (= Theorems 3.9, 3.12), constructs the HN filtration on torsion diagonal complexes. Theorem B identifies the torsion F-gauge heart by an HRS tilt. Theorem C, p. 3 (= Theorems 4.21, 4.24, 4.31), classifies finite rational-slope stable objects up to Breuil–Kisin twist and describes the fixed-slope categories. Theorem D (= Theorem 4.22) corrects Ekedahl's Theorem III.2.7; the source locates its explanation in Remark 4.23. This is a lead to check against Ekedahl before repeating the correction as established. Its slope is not the Newton slope of an isocrystal; the HN filtration need not split.

### Zhang, higher dominoes

[Yuanning Zhang, *Higher dimensional dominoes in de Rham–Witt cohomology*, arXiv:2607.26323](https://arxiv.org/abs/2607.26323), 28 July 2026, 50 pages. Opened pp. 1–4. Theorem A, p. 2 (= Theorem 3.9), classifies two-dimensional indecomposable dominoes using Frobenius-skew frame changes; the parameter quotient is generally not an ordinary projective space. Theorem C, p. 3 (= Theorem A.2), matches the isogeny partitions of formal and perfect unipotent realizations over an algebraically closed field. Theorem D, p. 3 (= Theorem 4.22), reconstructs the degree-two diagonal slice for smooth proper Mazur–Ogus varieties from crystalline cohomology. Theorem F, p. 4, bounds Brauer p-exponents and degree-two Artin invariants for supersingular abelian varieties; its Artin-invariant upper bound assumes a principal polarization. Use in the account of the slope spectral sequence and its integral information, with these hypotheses retained.

### Additional source found during Cartier attribution

[Jagadish Pine, *ACM, almost Ulrich, and Ulrich vector bundles arising from Frobenius*, arXiv:2610.28464v1](https://arxiv.org/pdf/2610.28464), 20 October 2026, 24 pages. Opened the primary PDF, pp. 1–4 and its bibliography. Section 2.2, p. 4, equation (2.2.2), recalls the perfect duality between B^j and B^(n-j+1) over a smooth projective variety over an algebraically closed field. It supplies the exact older locator: Mehta–Srinivas 1987, proof of Lemma 1.1, p. 194. That older printed page was then opened and visually verified. The new paper's ACM and Ulrich results were not checked. This is a seventh relevant source discovered after the initial six-paper screen, and a useful attribution trail rather than evidence for priority of our boundary pairing.

## 5. Current Hexagon verification

The current math.AG listing was opened and searched for crystalline and de Rham terms. The directly relevant posted papers from the attachment include the reduced-base Dieudonné counterexample, hexagon:2611.01501v1; the integral weak Lefschetz counterexamples, hexagon:2612.00022; the two Lubin–Tate lattices, hexagon:2612.00023; and the weak-formal-site paper, hexagon:2612.00012. These are our supplied papers and do not become independent corroboration merely by appearing on Hexagon.

The [public page for 2611.01501v1](https://hexagonmath.org/2611.01501v1) was opened and matched to its reported statement: the reduced ring is F_p[a,b,c,d]/(ac,ad,bc,bd), and the counterexample concerns the ordinary crystalline Dieudonné functor. The page records the same p-torsion scalar, small-characteristic divided-power test and prior model checks described in the attached material. Preserve those existing checks. Their public repetition is not a new independent proof.

### Direct check of the characteristic-two Stacks detector

We then opened [Stacks Tag 07LJ, Example 60.22.1](https://stacks.math.columbia.edu/tag/07LJ) itself. The current formula for delta_p on the detector still omits the mixed term when p=2. This was checked directly, without reading our attached paper's proof. In its nine-dimensional algebra, uv is a nonzero basis vector. The printed formula gives delta_2(u+v)=0, whereas the divided-power addition axiom gives delta_2(u)+uv+delta_2(v)=uv. This is a counterexample to the printed formula, not to the example's conclusion.

Write z=a x^2+b xy+c y^2+d u+e v+f uv in the detector's ideal over F_2. The correction is gamma_2(z)=a u+c v+de uv. We reconstructed the rest of the operations from the product and iteration laws: gamma_3(z)=(dc+ea)uv, gamma_4(z)=ac uv, and gamma_n(z)=0 for n>=5; gamma_1(z)=z and gamma_0(z)=1. In particular, correcting gamma_2 also makes gamma_4(x^2+y^2)=uv; one must not set all operations above degree two to zero.

The independent program `code/external_stacks_07lj_check.py` implements the algebra directly from its monomial multiplication table. It exhaustively checks 36,864 addition identities, 163,840 scalar identities, 1,600 product identities and 1,024 iteration identities over all 512 ring elements and 64 ideal elements, as applicable. All pass. The uncorrected formula is a negative control and fails at u+v as required. The index ranges suffice for all divided powers: operations above four vanish, products of their possible nonzero values have total index at most eight, and the remaining identities reduce to zero. The output is `EXTERNAL_STACKS_07LJ_CHECK.json`. This checks the original detector in characteristic two only. It does not certify the reduced-base Dieudonné theorem.

## 6. Official effort documentation

The [OpenAI reasoning guide](https://developers.openai.com/api/docs/guides/reasoning), section “Reasoning effort,” was opened after inspecting the local environment and its OpenAI documentation guidance. It describes `reasoning.effort` as a model-dependent control over reasoning expenditure, with adaptive use of tokens. Its general list includes low, medium, high, xhigh and max, and also values unavailable on some models. It is not a universal numeric scale and does not determine the effort used in this session. No mapping from ChatGPT Pro mode to a hidden API effort should be invented.

The [Anthropic effort guide](https://platform.claude.com/docs/en/build-with-claude/effort), sections “How effort works,” “Effort levels,” and the Claude Opus 5.5 recommendation, was opened. It distinguishes low, medium, high, xhigh and max; the signal concerns all response tokens, including tool calls and thinking. It is not a fixed token budget. The maximum setting prioritizes capability without a token-spending constraint. Opus 5.5 supports all five levels, but the default is medium. Earlier run records explicitly saying max therefore carry information that cannot be inferred merely from the model name.

For the tome, preserve the provider and effort names exactly as recorded. Explain them as computational settings. They are not levels of proof assurance. For a setting that the record does not expose, say so explicitly instead of substituting a presumed default.

## 7. Remaining source work

No assertion of exhaustive coverage is made by this source search. The six added papers give useful contemporary endpoints but do not discharge the tome's row-by-row credit checks. In particular, the new Ekedahl correction should be checked against its printed source before it enters the body as a correction, and the known foundations must retain their exact opened EGA/SGA/Stacks locators. Historical ideas and every result from our papers still need the independent mathematical checks required by the brief.

The source metadata and exact record scopes are ready for integration. The root should open any web source it cites in chat itself, since web references obtained by a worker are not sufficient under the citation workflow.

## 8. Historical and statement-level follow-up

[Grothendieck, *Groupes de Barsotti–Tate et cristaux*, Nice 1970](https://webusers.imj-prg.fr/~leila.schneps/grothendieckcircle/GroupesB-T.pdf), printed p. 433, §3 and the beginning of §4, was rendered from the scan and read visually. The page states the contravariant crystalline Dieudonné construction and compatibility with base change. It recalls the perfect-field equivalence and expresses general full faithfulness as an expectation. It does not assert an equivalence on every reduced base. The following section displays the Hodge exact sequence and explains crystalline deformation data. This precise distinction should be kept in the history of the reduced-base counterexample. The attached catalogue listed the work without a usable text layer; the audit adds a checked visual locator, not a transcription of the source.

The complete CT9-1 through CT9-5 attribution record is `EXTERNAL_CT9_ATTRIBUTION.md`. Its opened primary locators include Raynaud's exact quotient pairing and characteristic-two theta line, Cartier's Frobenius-transpose theorem as recorded by Serre, Oda's de Rham operators, Katz's relative Cartier/conjugate formalism, Stacks Tag 056U for the imperfect-field quantifier, and Mehta–Srinivas's higher boundary duality. These are established mathematical constructions. The exact corrections to the supplied manuscript and the chosen coefficient-ring/normalization checks should be described at that scope.

The characteristic-two detector calculation has also been preserved separately in `EXTERNAL_STACKS_07LJ_SOURCE_NOTE.md` for the later divided-power unit. The external source audit does not confer an independent-proof status on the remaining attached results.
