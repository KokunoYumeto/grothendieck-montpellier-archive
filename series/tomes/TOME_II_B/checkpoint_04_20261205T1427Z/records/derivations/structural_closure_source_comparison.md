# Structural closure: comparison after the independent derivation

Worker: GPT-6 Astra (OpenAI), ChatGPT Pro mode, `TOME_II_B/recent_sources`.
Date: 5 December 2026. Comparison began at 11:47:45 UTC (12:47:45 Europe/Berlin).

## Chronology and independence boundary

1. The mathematical task supplied statements A and B without the chapter proof. The first derivation and the explicit exterior-algebra counterexample were saved before the worker read `b_correspondences.tex` or its audits.
2. The exact first saved derivation has SHA-256 `10524f1a65756bf1016b984afbfebd497fb5da07d9b7e677c07ab87b0fec1da7`. It is preserved as `structural_closure_independent_first.md`. This snapshot was recovered from the unchanged initial portion of the expanded file and checked against the hash already recorded before source comparison; it is not a recreated argument.
3. Before source comparison, the main worker requested an explicit category restriction and conversion to kernel-left action. Those additions are §8 of `structural_closure_independent.md`; the expanded file's hash at the start of comparison was `edac3391c34db0322faaedf1dd1377032e1feeb0a1667a176804d52c99ef1f55`.
4. Only after those stages did this worker open the supplied chapter. Its path is `source/draft/HEXAGON_SERIES_II_MOTIVES_2_checkpoint_26_20261205T1021Z/work/book/b_correspondences.tex`, SHA-256 `f26ef080ccd4b6085186ff5cd4d764ebd58d6cdcfa693e35768da71752b565ec`. Relevant arguments were read at lines 151–207, 284–328, 393–420, and 423–516; the action and composition conventions at lines 35–50 and 119–134 were then compared.
5. The supplied French and English manuscript transcriptions were subsequently read at scans 021, 025, 040, and 046. French scans 023, 038, and 042 were also read for context. These are transcription comparisons; no new inspection of the original scan images is claimed.

The present record and the LaTeX insert are post-comparison documents. Their chronology must not be relabelled as a second statement-only reproof. No chapter or master-inventory file was modified.

## Comparison findings

| Item | Supplied chapter locator | Independent result | Outcome |
| --- | --- | --- | --- |
| Finite-set coordinate convention and empty power | Lines 284–299 | A set map J→I induces X^I→X^J; maps from the point to a positive power are not created by this convention | Agreement. |
| Projection and repeated-coordinate criterion | Lines 393–410 | Build graph classes by repeated-coordinate embeddings; use their actions for both directions | Agreement. The chapter's shorter identity d*α=p*(α·d*1), with pd=id, is the same projection-formula argument. |
| Kernel stability and nonvacuous target | Lines 412–420 | C-kernels act into C, compose inside C, and contain the required graph classes | Agreement. The manuscript's ambient-cohomology target in scan 040 is corrected by the chapter to the actual stable subspace. |
| Minimal seed extension | Lines 475–511; equation `eq:b-cor-seed-extension` | Span of actions on finite ordered seed tuples, with the empty tuple supplying C | Agreement. The chapter writes C separately plus tuples of positive length, which is equivalent to including the empty tuple. |
| Meaning of stable family | Lines 425–441, then 484–511 | Product/external-product closure is part of the minimality problem | Agreement in context. The phrase “stable submodule family” at line 484 must retain those preceding closure requirements; an additive C-module alone is a smaller construction. |
| Even-kernel versus homogeneous-seed regimes | Lines 476–480 and 501–516 | Even C permits arbitrary seeds in an ungraded extension; graded C with homogeneous seeds permits a graded extension | Agreement. The chapter already imposes these regimes and warns about arbitrary inhomogeneous seeds with odd kernels. No new correction to that statement is claimed. |
| Arbitrary odd-kernel signs | Lines 35–50 and 119–134 | Kernel-left action needs later-kernel-left composition | Agreement after translating the initial derivation's input-left convention to the chapter's kernel-left convention. |
| Tensor sign for kernel-left action | Lines 497–503 explain scalar Koszul corrections but do not print the exponent | Exact exponent is (-1)^(degree(L)·degree(α)) in the stated source/source/target/target order | Added explicit calculation, not a conflicting theorem. |
| Concrete failure outside the seed regimes | Lines 512–516 contain a warning | Decorated-partition example on E^4 makes the proposed normal form fail multiplication | Additional run-derived diagnostic. Its restricted morphism category is essential; it is not a counterexample to the chapter's already restricted theorem. |

The tensor-adjoint discussion at lines 182–207 concerns parity of pushforward degree shifts and the choice of trace tensor conventions. It does not remove the signs caused by odd kernel classes in the seed-extension calculation. The chapter itself makes that distinction at lines 132–134; the independent calculation agrees.

## Manuscript comparison

- Scan 021, lines 4–10 and 30–45 in both transcriptions, proposes equivalence between geometric stability and graph/external-product/kernel stability. Its margin at line 11 explicitly raises the possibility of restricting the chosen morphism class. This supports stating the morphism category as part of the theorem's data.
- Scan 025, lines 9–16, proposes the generated seed family and leaves multiplicative stability at the level of a brief check. The chapter supplies additive span, parity scope, and the proof. The present derivation independently reconstructs that proof and gives a counterexample to an unrestricted odd/inhomogeneous version.
- Scan 040, lines 4–20, gives the finite structural generator criterion. Its condition (i)(a) names the ambient cohomology space as target; the chapter correctly uses the designated stable subspace. The manuscript begins with positive n but later mentions n,m≥0; the chapter makes the empty-power convention explicit.
- Scan 046, line 11, places the earlier kernel before the later kernel, while its action calculation is kernel-left. Lines 41 and 62 display the two resulting orders, and the margin at line 65 explicitly warns about signs. The chapter resolves this by the later-kernel-left convention. This is a convention correction in the exposition, already present in the supplied chapter, not a new error in the chapter.

Uncertain transcription alternatives in these leaves were not resolved by inference. The comparisons above use the displayed formulas and the unambiguous surrounding mathematical assertions.

## What is classical, what was derived in this run

| Identifier | Statement or construction | Provenance and audit disposition |
| --- | --- | --- |
| SC-C01 | Composition and identity of algebraic correspondences; graph realization | Classical. The Stacks Project, §45.3, Lemmas 45.3.1, 45.3.3, 45.3.4, and 45.3.6 were opened. These cycle results do not by themselves document every odd cohomological sign. |
| SC-C02 | Frobenius comultiplication and finite-set monoidal formulation | Classical. Kock's short notes, §2.4 (especially Propositions 2.4.10–2.4.11) and Theorem 3.3.11 were opened. Theorem 3.3.11 concerns commutative monoids and finite-set symmetric monoidal functors; it is not silently promoted to every bivariant morphism-equivalence claim. |
| SC-C03 | Cohomology of a complex torus is the exterior algebra on H^1 | Classical. The supplied Milne (2008) text, Chapter I, §2, Theorem 2.3, printed p. 13, was read. The action [m]* on degree r follows from naturality on H^1 and multiplication. |
| SC-R01 | Exact kernel-left tensor exponent and both action-convention conversions | Derived in this run from Künneth, graded commutativity, trace degree, and the projection formula. This is standard sign calculus, with no novelty claim. Tested on all 4,096 homogeneous basis tensor cases in elliptic-curve cohomology. |
| SC-R02 | Decorated-partition stable subtheory on E^4 | Constructed and proved in this run by the explicit forest/diagonal exterior-algebra calculation. No literature priority claim. All finite-set coordinate operations are checked; all algebraic morphisms are not asserted. |
| SC-R03 | Odd-kernel/inhomogeneous-seed counterexample | Derived in this run: kernel-left target-one span has dimension six and excludes su. Exact Gaussian elimination gives dimension seven after adjoining su. This is a counterexample to the unrestricted formulation, not to the supplied chapter's restricted statement. |
| SC-R04 | Even-C failure of automatic graded closure | Derived in this run in the same example: span{1,s,s²} contains neither homogeneous component of s. Exact rank test and monomial-support proof agree. |
| SC-R05 | Exclusion of the graph of [2] from C; seed separation after allowing [2]* | Derived in this run from C_2^8=Q[Δ], naturality on H^1, and the two linear equations for e,o. It is an essential scope control. |
| SC-R06 | Constants-only control without repeated-coordinate pushforward | Elementary run-derived control: constants preserve projection operations but omit the nonzero diagonal class. No novelty claim. |

No additional assertion in the insert is accepted merely because a computer output says PASS. The geometric subtheory, closed-block vanishing, six-dimensional span, excluded product, grading control, and [2] category boundary each have a written proof. The computations separately check arithmetic and sign conventions. The insert introduces no new independent theorem about all algebraic morphisms.

## Integration instructions and verification

`odd_seed_counterexample.tex` is an insert-only fragment. It uses the chapter's kernel-left convention and includes the exact tensor/composition statement, the complete E^4 counterexample, the two repaired-case controls, and the [2] boundary. It can be inserted near the seed-extension discussion, after the allowed parity regimes are stated. It must not be described as disproving those regimes or as a new theorem of the literature.

The existing exact tests are `structural_closure_independent_test.py` and `structural_kernel_sign_conventions_test.py`; their JSON records distinguish positive tests from deliberately false controls. The latter checks 1,024 composition cases per action convention and detects 16 nonzero failures when the kernel-left order is reversed. An isolated-wrapper compilation was attempted, but the installed `pdflatex` executable cannot find `pdflatex.fmt`; `kpsewhich` also finds neither `latex.ltx` nor `article.cls`. The attempt stops before parsing the fragment. Typesetting verification is therefore not claimed. No production chapter was edited for this attempted check.

## Opened references

Kock, J. (n.d.). *Frobenius algebras and 2D topological quantum field theories: Short version*, §§2.4, 3.3, especially Theorem 3.3.11. https://mat.uab.cat/~kock/TQFT/FS.pdf . Web references: `turn157341408view1`, `turn435106836view1`, `turn814458472view0`.

Milne, J. S. (2008). *Abelian varieties* (Version 2.00), Chapter I, §2, Theorem 2.3, p. 13. Supplied text: `source/library/Milne2008/Milne2008.txt`.

The Stacks Project Authors. (2026). *Correspondences*, §45.3, Tag 0FFZ, especially Lemmas 45.3.1, 45.3.3–45.3.6. https://stacks.math.columbia.edu/tag/0FFZ . Web reference: `turn435106836view2`.

These are source observations and conventional background at the opened scopes. No exhaustive novelty search for the specific pedagogical counterexample was performed.
