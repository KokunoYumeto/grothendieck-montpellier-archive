# Notes from the Camp: mathematical outline

Editorial plan, 4 December 2026. Part A was completed before this outline: all 1,037 supplied French pages and the 1,029 English counterparts were read, with a reader-authored page record and a substantive cote note. The thematic inventory currently contains 266 entries. This plan follows the mathematics within the three map divisions: functional analysis; documents and reused writings; the application dossier and attached texts. Connections across divisions are made where they avoid repeating a theorem.

## Writing and audit protocol

The first substantive section is `sec:rearrangements`. It is written in full and independently audited before any later mathematical prose. Front matter will say what the book is, give a “New findings” index with page references, and state what the reader gains. Each section below must define its objects, reconstruct the manuscript calculation in new language, work its stated example, explain the source proofs it uses, distinguish claims from checked results, and report a current arXiv/web search. The final documentary and methods sections explain provenance without publishing private content.

`records/WRITING_OWNERS.tsv` identifies the writer of every thematic entry. Shared labels denote a single assembled section, with separately authored contributions where necessary. The root writer takes the programme strands and the elliptic/formulary material after directly rereading their source pages. The middle writer retains the anchored specialization and rigidity results.

Every entry of the five coverage records is assigned below or in the page-assignment appendix. Literature and field records are extended only after the actual source research, then their assignment is added to this outline before the corresponding prose is drafted. Anchor locations are listed even when several rows point to the same result; they are not treated as distinct theorems. Absent legacy proof files are investigated at public primary sources and never silently replaced by an invented source status.

## Functional analysis: rearrangement, operator size and determinants

### 1. Distribution functions and decreasing rearrangements — `sec:rearrangements`

- **W-EARLY-02** (1/007–011,017; writer: early). How distribution functions, generalized inverses and integrated rearrangements encode additive and multiplicative size, with the hypotheses needed at atoms and near zero. Worked computation: Complementary two-level functions 1+1_A and 1+1_(A^c) on a probability space disprove the literal equal-argument sum/product bounds; compute the corrected s+t inequalities and a log-integrable but nonintegrable function.

Literature already read: Grothendieck, A. (1956; talk March 1955, final page June 1957). Réarrangements de fonctions et inégalités de convexité dans les algèbres de von Neumann munies d’une trace. Séminaire Bourbaki, Exposé 113, 127–139. — §1, Proposition 1 and Corollary, formulas (2)–(5), pp. 127–128; Proposition 2 p. 129; §§2–3, Propositions 3–4 pp. 129–132; §§4–6 spectral and determinant programme pp. 132–139. The set variational formula (2 bis) needs nonatomicity.; Fack, T., & Kosaki, H. (1986). Generalized s-numbers of τ-measurable operators. Pacific Journal of Mathematics, 123(2), 269–300. — Proposition 2.2 p. 274, Lemma 2.5 pp. 275–277, Proposition 2.7 and Corollary 2.8 pp. 277–278; Theorems 3.6–3.7 pp. 282–284; Lemma 4.1 p. 285, Theorems 4.2, 4.4, 4.7 pp. 286–294.; Zanin, D. V., Nessipbayev, Y. Kh., & Sukochev, F. A. (2026). Symmetric and rearrangement-invariant sequence spaces: A unified framework. Vladikavkaz Mathematical Journal, 28(2), 70–79. — Theorem 3.1 p. 75, with Lemmas 3.2–3.6 pp. 73–75: lattice solidity plus permutation invariance of a p-norm on E⊂c0 implies exact rearrangement invariance; Proposition 3.2 p. 76 and the following open question.

Field decisions already recorded: Zanin–Nessipbayev–Sukochev (2026), DOI 10.46698/j5915-0785-9974-a — in book: recent clarification of permutation invariance versus decreasing rearrangement; retain the stated open general-quasinorm and ℓ∞ question

### 2. Symmetric functionals and convexity — `sec:symmetric-functionals`

- **W-EARLY-03** (1/012–018,081–088; writer: early). How separation represents symmetric convex functionals by decreasing support weights, and how logarithmic coordinates produce Weyl functionals and majorization monotonicity. Worked computation: Compare (2,2) and (4,1): their products coincide, while reciprocal sums are 1 and 5/4; use the calculation to fix the direction of the reciprocal comparison.
- **W-EARLY-11** (1/081–093; writer: early). How the finite-dimensional Weyl convexity principle turns product inequalities into all symmetric gauge and power-sum comparisons, and where symmetry and monotonicity are indispensable. Worked computation: Use u=(4,1), v=(1,4) and the nonsymmetric coordinate function s2 to show why symmetry cannot be dropped; work out an admissible symmetric power-sum comparison.

Literature already read: Grothendieck, A. (1956; talk March 1955, final page June 1957). Réarrangements de fonctions et inégalités de convexité dans les algèbres de von Neumann munies d’une trace. Séminaire Bourbaki, Exposé 113, 127–139. — §1, Proposition 1 and Corollary, formulas (2)–(5), pp. 127–128; Proposition 2 p. 129; §§2–3, Propositions 3–4 pp. 129–132; §§4–6 spectral and determinant programme pp. 132–139. The set variational formula (2 bis) needs nonatomicity.

### 3. Function spaces, operator ideals and the meaning of symmetry — `sec:functional-ideals`

- **W-EARLY-04** (1/019–026; writer: early). How a faithful semifinite trace defines its finite-trace ideal and trace-compact closure, and how atoms, minimal projections and diffusion fit the construction. Worked computation: Compute the trace ideal and closure in B(ℓ²), then tensor with L∞[0,1] to obtain projections of continuously variable trace without changing constant operators.
- **W-EARLY-05** (1/027,033–035,039–040,144; writer: early). How singular-value minimax formulas and projection dimension estimates produce ideal bounds, Ky Fan variational formulas and index-shifted sum/product inequalities. Worked computation: For two finite diagonal matrices compute Ky Fan sums by a rank-n polar contraction, and verify s_{m+n−1}(AB)≤s_m(A)s_n(B) using the minimizing-subspace intersection.
- **W-EARLY-12** (1/094–105; writer: early). How a finite-sequence gauge produces minimal and maximal sequence spaces and operator ideals, with polar duality and an exact reflexivity criterion. Worked computation: For a weak-ℓp gauge compute the truncation tails of x_n=n^{−1/p}; this sequence lies in the maximal space and c0 but not in the finite-sequence closure.

Literature already read: Grothendieck, A. (1956; talk March 1955, final page June 1957). Réarrangements de fonctions et inégalités de convexité dans les algèbres de von Neumann munies d’une trace. Séminaire Bourbaki, Exposé 113, 127–139. — §1, Proposition 1 and Corollary, formulas (2)–(5), pp. 127–128; Proposition 2 p. 129; §§2–3, Propositions 3–4 pp. 129–132; §§4–6 spectral and determinant programme pp. 132–139. The set variational formula (2 bis) needs nonatomicity.; Fack, T., & Kosaki, H. (1986). Generalized s-numbers of τ-measurable operators. Pacific Journal of Mathematics, 123(2), 269–300. — Proposition 2.2 p. 274, Lemma 2.5 pp. 275–277, Proposition 2.7 and Corollary 2.8 pp. 277–278; Theorems 3.6–3.7 pp. 282–284; Lemma 4.1 p. 285, Theorems 4.2, 4.4, 4.7 pp. 286–294.; Zanin, D. V., Nessipbayev, Y. Kh., & Sukochev, F. A. (2026). Symmetric and rearrangement-invariant sequence spaces: A unified framework. Vladikavkaz Mathematical Journal, 28(2), 70–79. — Theorem 3.1 p. 75, with Lemmas 3.2–3.6 pp. 73–75: lattice solidity plus permutation invariance of a p-norm on E⊂c0 implies exact rearrangement invariance; Proposition 3.2 p. 76 and the following open question.; Hua, M. (2026, November 24). Énoncés des notes de travail de Grothendieck démontrés en Lean4, et questions ouvertes (Version 3). Hexagon 2611.00125v3. — Theorem1.3, pp.2–8: symmetric completion in Bochner Lp with complemented block copy of an unconditional cotype2 space; Theorem1.2 proof pp.8–10 gives a symmetric core not embeddable in commutative Lp although its ideal embeds in finite noncommutative Lp.; Junge, M., Sukochev, F., & Zanin, D. (2017). Embeddings of operator ideals into Lp-spaces on finite von Neumann algebras. Advances in Mathematics,312,473–546. — Theorem6 transfers an embedding of a separable symmetric core E≠ell-p into finite noncommutative Lp to its operator ideal. Lemma18, Lemmas46–51 and §8 proof.; Haagerup, U., Rosenthal, H.P., & Sukochev, F.A. (2003). Banach embedding properties of non-commutative Lp-spaces. Memoirs of the American Mathematical Society,163(776). — Corollary1.4: finite GC-p arrays cannot embed into scalar Lp with uniformly bounded distortion for1≤p<2; main array theorem and uniform-integrability proof architecture.; Foralewski, P., Kolwicz, P., & Piszczek, K. (2027; published online2026-11-06). Banach algebras modelled on Banach ideal spaces. Revista de la Real Academia de Ciencias Exactas,Físicas y Naturales.SerieA.Matemáticas,121,Article14. — Definition2.1 and Theorem3.1: continuous pointwise multiplication iff continuous inclusion in L-infinity iff E^(1/2) continuously included in E.; Claude, Anthropic. (2026, December2). A counterexample to the invariant subspace problem on ell². Hexagon2612.00240v1. — Bounded operator counterexample constructed through nilpotent blocks, a quantitative reachability lemma and a norm-limit tower.

Field decisions already recorded: Gao, C., and Huang, J. (2026). Non-equivalence of Lp-embeddings of symmetric operator ideals and their commutative cores. arXiv2611.40414v1 — in book: Theorems1.2–1.3, explicit iid symmetrization and the distinction between scalar and finite noncommutative Lp targets; Foralewski–Kolwicz–Piszczek, DOI10.1007/s13398-026-01948-9 — in book: Theorem3.1 pointwise-algebra criterion; later biflatness/amenability classification not used; Anthropic2612.00240v1 — Treat the stated Hilbert-space problem as resolved negatively

### 4. Hilbert tensor products and singular-value decompositions — `sec:hilbert-tensors`

- **W-EARLY-09** (1/044–058; writer: early). How conjugate Hilbert spaces remove sesquilinear ambiguity, Hilbert tensor products represent Hilbert–Schmidt maps, and projective tensor products represent trace-class maps. Worked computation: For a finite-rank diagonal map factor the singular values into square roots to attain the optimal product of two Hilbert–Schmidt norms and compute the trace tensor pairing.

Literature already read: Delgado, J., Posada, L., & Ruzhansky, M. (2025). Schatten-von Neumann classes of tensors of invariant operators. Journal of Pseudo-Differential Operators and Applications,16,Article70. — Definitions2.1–2.2,Theorem2.3; Theorem3.5 pp6–8 tensor singular values and trace; Theorem5.2 and Corollary5.4 pp14–16 finite-block symbols. Theorem5.6 pp17–19 considered with proof gaps and not used.

Field decisions already recorded: Delgado–Posada–Ruzhansky, DOI10.1007/s11868-025-00721-7 — In book: direct tensor norm/trace and finite-block formulas, worked circle-multiplier example; Theorem5.6 explicitly not relied upon

### 5. Schatten classes, compressions and summability — `sec:schatten-classes`

- **W-EARLY-08** (1/038–042,089–090,127–129; writer: early). How polar decomposition and singular expansions lead to Schatten classes, trace pairing, compact-operator duality and eigenvalue power-sum estimates. Worked computation: A rank-two operator with singular values 3 and 1 has explicit S1 and S2 norms; construct the polar dual functional attaining the S1 norm and contrast eigenvalues of a nonnormal example.
- **W-EARLY-17** (1/075–076,127–132; writer: early). How a positive Mellin kernel converts logarithmic determinant subadditivity into Schatten p-power subadditivity for 0<p<1 and sharp eigenvalue estimates. Worked computation: Evaluate the scalar integral giving p sin(πp)/π, then apply it to a two-eigenvalue positive operator and track the power trick that removes the preliminary constant.
- **W-EARLY-18** (1/133–140; writer: early). How dyadic trace inequalities and exterior-coefficient estimates give a second analytic proof of full Hölder, with each limiting exponent and scaling step justified. Worked computation: Work out the four-factor Hilbert–Schmidt induction and the optimization inf(αax+βby)=a^αb^β under x^αy^β=1.
- **W-EARLY-19** (1/142–148; writer: early). How convergence of spectral blocks plus Schatten mass controls small singular-value tails, and which questions about fractional powers and weak convergence remain separate. Worked computation: Use finite-rank truncations of a diagonal positive compact operator to compute tail control and continuity of H↦H^r; show why an unweighted counting integral diverges even for one nonzero eigenvalue.

Literature already read: Simon, B. (1977). Notes on infinite determinants of Hilbert space operators. Advances in Mathematics, 24, 244–273. — Lemmas 2.1–2.2 and Theorems 2.3–2.5, pp. 248–252 (eigenvalue and exterior inequalities); §3, pp. 252–257 (determinants); Theorem 4.1 and Corollary 4.3, pp. 257–258 (genus zero and Lidskii).; Fack, T., & Kosaki, H. (1986). Generalized s-numbers of τ-measurable operators. Pacific Journal of Mathematics, 123(2), 269–300. — Proposition 2.2 p. 274, Lemma 2.5 pp. 275–277, Proposition 2.7 and Corollary 2.8 pp. 277–278; Theorems 3.6–3.7 pp. 282–284; Lemma 4.1 p. 285, Theorems 4.2, 4.4, 4.7 pp. 286–294.; Hua, M. (2026, November 24). Énoncés des notes de travail de Grothendieck démontrés en Lean4, et questions ouvertes (Version 3). Hexagon 2611.00125v3. — Cote1 section: finite-dimensional coefficient system sigma_n^m, mixed left/right modulus Fredholm coefficients, Mellin power-sum deduction, real complexification and attained contraction/rank coefficient supremum.; Hiai, F. (2010). Matrix analysis: Matrix monotone functions, matrix means, and majorization. Interdisciplinary Information Sciences, 16(2), 139–248. — Theorem 4.5.10, pp. 211–213: weak majorization for operator-monotone differences and BKS. Theorems 4.6.4–4.6.9 and Corollary 4.6.12, pp. 215–218: exterior, power, exponential and geometric-mean log-majorizations.; Ricard, É. (2018). Fractional powers on noncommutative Lp for p<1. Advances in Mathematics, 333, 194–211. — Theorem 3.2 and full supporting Schur multiplier argument §§2–3, preprint pp. 2–9; all p>0, 0<r<1 Hölder continuity with a parameter-dependent constant.; Dodds, P. G., Dodds, T. K., Dowling, P. N., Lennard, C. J., & Sukochev, F. A. (1995). A uniform Kadec–Klee property for symmetric operator spaces. Mathematical Proceedings of the Cambridge Philosophical Society, 118(3), 487–502. — Proposition 2.5 and Theorem 2.7, preprint pp. 14–18: block coercivity and local-measure Kadec–Klee; specialized directly to Schatten WOT plus norm for every p>0.; Beckner, W. (1975). Inequalities in Fourier analysis. Annals of Mathematics, 102(1), 159–182. — Lemma 2, pp. 168–169, and Appendix part 2, pp. 180–182: tensorization and real two-point hypercontractivity; probability/counting normalization in HST proof.; Huang, J., Sukochev, F., & Tomskova, A. (2026, November 23). Boundedness ≠ complete boundedness for Schur multipliers on the Schatten p-class, 1<p≠2<∞. arXiv:2611.22111v2. — Theorem 1.1, Lemma 2.1, Proposition 2.2 and §3: full construction of bounded but not completely bounded Schur multipliers for 1<p≠2<∞.; Li, X., & Zhou, B. (2026, November 20). A negative exponent range for Audenaert’s complementary McCarthy trace inequality. arXiv:2608.20937v2. — Theorems 3.2 and 4.1 negative exponents; Lemmas 5.1–5.2, Theorem 5.3 and Proposition 5.4 new q>3 proof; Proposition 6.1 negative equality case.

Field decisions already recorded: Hua, Énoncés des notes de travail de Grothendieck démontrés en Lean4, et questions ouvertes, Hexagon 2611.00125v3 — in book: exact finite-dimensional scope of coefficient inequalities and mixed-modulus determinant reconstruction; no promotion to formalized infinite-dimensional theorem; Huang–Sukochev–Tomskova, arXiv:2611.22111v2 — in book: complete ordinary-versus-amplified multiplier construction and its constants; Li–Zhou, arXiv:2608.20937v2 — in book: full negative-exponent proof, negative equality criterion, sharp coefficient and q>3 Hessian proof; Ricard, DOI 10.1016/j.aim.2018.05.024 — in book: correct all-positive-p fractional-power estimate with C(p,r); separate constant-one range p≥r; Dodds–Dodds–Dowling–Lennard–Sukochev, DOI 10.1017/S0305004100073813 — in book: direct four-block proof of WOT plus p-norm Kadec–Klee for Schatten classes, all p>0

### 6. Exterior powers and multiplicative size — `sec:exterior-powers`

- **W-EARLY-07** (1/031–034,059–070,091–092; writer: early). How determinants between finite rectangular corners and exterior powers lead to singular-value product inequalities and noncommutative Hölder. Worked computation: For a 2×2 nilpotent matrix compare its operator norm 1 with the maximal one-dimensional diagonal compression 1/2; then compute the correct rectangular corner and its volume.
- **W-EARLY-10** (1/059–074,077–080,124; writer: early). How Gram determinants, exterior norms and polarized exterior traces encode volumes and determinant coefficients, including the required factorial normalizations. Worked computation: Compute the two-vector Gram determinant and the polarized second exterior trace; verify the 1/2 normalization and exhibit why a bound using only the right moduli fails.

Literature already read: Simon, B. (1977). Notes on infinite determinants of Hilbert space operators. Advances in Mathematics, 24, 244–273. — Lemmas 2.1–2.2 and Theorems 2.3–2.5, pp. 248–252 (eigenvalue and exterior inequalities); §3, pp. 252–257 (determinants); Theorem 4.1 and Corollary 4.3, pp. 257–258 (genus zero and Lidskii).; Hua, M. (2026, November 24). Énoncés des notes de travail de Grothendieck démontrés en Lean4, et questions ouvertes (Version 3). Hexagon 2611.00125v3. — Cote1 section: finite-dimensional coefficient system sigma_n^m, mixed left/right modulus Fredholm coefficients, Mellin power-sum deduction, real complexification and attained contraction/rank coefficient supremum.

Field decisions already recorded: Hua, Énoncés des notes de travail de Grothendieck démontrés en Lean4, et questions ouvertes, Hexagon 2611.00125v3 — in book: exact finite-dimensional scope of coefficient inequalities and mixed-modulus determinant reconstruction; no promotion to formalized infinite-dimensional theorem

### 7. Entire determinants, trace identities and spectral logarithms — `sec:determinants`

- **W-EARLY-06** (1/010,028–032,036; writer: early). Why finite-trace logarithmic determinants, infinite-trace rearrangement profiles and Fredholm determinants must be distinguished before multiplicativity is asserted. Worked computation: On ℓ² let P have rank one, A=I−P/2 and B=I+P: compute rearrangement determinants 1 and 2, AB=I, and spectral-log/Fredholm values 1/2 and 2.
- **W-EARLY-13** (1/107–110,113–119; writer: early). How canonical products, zero-counting functions and summability exponents determine the order and genus of a determinant-like entire function. Worked computation: For zeros a_n=n^α with α>1 compute the convergence exponent and order 1/α, then derive the weighted zero-sum formula by Stieltjes integration.
- **W-EARLY-14** (1/077–080,111–112; writer: early). How a genus-zero majorant excludes an additional exponential factor and supplies the analytic step in the spectral determinant formula. Worked computation: Carry the sector-decay argument through three rotations with π/3<θ<π/2, and apply it to a trace-class determinant with summable eigenvalues.
- **W-EARLY-15** (1/120–122; writer: early). Why an entire holomorphic function on ℓ1 need not be of bounded type or have infinite uniform Taylor radius on balls. Worked computation: For S(λ)=Σn!e_n(λ), derive the Laplace-product representation and local domination; on λ^(m)=(1/m,…,1/m,0,…) compute n!e_n→1 and prove unit-ball unboundedness.
- **W-EARLY-16** (1/071–076,124–126; writer: early). How two-sided mixed-modulus estimates produce determinant inequalities for sums and why infinite-dimensional polar factors require a finite-rank approximation argument. Worked computation: Compute the determinant inequality for two positive rank-one maps and the two-sided Cauchy–Schwarz bound; use a rank-one oblique example to reject the one-sided mixed estimate.
- **W-EARLY-20** (1/149–150; writer: early). How the normal Fredholm adjugate is expressed by elementary symmetric functions with one eigenvalue omitted, and which norm estimates depend on infinite dimension. Worked computation: For a rank-one λP compute every adjugate coefficient and show the unsigned summands are not decreasing; use the infinite-dimensional zero eigenspace to recover the determinant lower bound.

Anchored results: `WB-0038.000` at 1/27; `E:TRACE_DET:proposition-3ecc6280` at 1/78; `E:TRACE_DET:ARC-01` at 1/111; `E:TRACE_DET:ARC-01` at 1/112.

Literature already read: Simon, B. (1977). Notes on infinite determinants of Hilbert space operators. Advances in Mathematics, 24, 244–273. — Lemmas 2.1–2.2 and Theorems 2.3–2.5, pp. 248–252 (eigenvalue and exterior inequalities); §3, pp. 252–257 (determinants); Theorem 4.1 and Corollary 4.3, pp. 257–258 (genus zero and Lidskii).; Hochs, P., Kaad, J., & Schemaitat, A. (2018). Algebraic K-theory and a semifinite Fuglede–Kadison determinant. Annals of K-Theory, 3(2), 193–206. — Definition 7.4 and Propositions 7.5–7.6, pp. 204–205: multiplicativity for invertible 1+trace-class elements and its exp τ(log|g|) value; bounded ideal norm is specified in §6.2.; Azamov, N. A. (2008). Spectral shift function and spectral flow [Doctoral thesis, Flinders University]. — Definition 1.7.9 and Propositions 1.7.18–1.7.19, pp. 57, 62–64: spectral-log determinant and multiplicativity on all 1+bounded trace ideal; p. 18 specifies operator-plus-trace norm; Theorem 1.5.7 pp. 29–32 supports polar extension.; Alderliefste, F. (contributor), GPT-6 Astra (author), & Claude Opus 5.5 (checker). (2026, December 2). Lidskii’s trace formula in Grothendieck’s archive and the Fuglede–Kadison determinant (Version 2). Hexagon, 2611.01497v2. — Theorems A–C pp. 2–3; Lemmas 3.2–3.3 pp. 4–5; Lemma 4.1 and §4 pp. 6–8; examples §5 pp. 8–10; conditional determinant proof §6 pp. 10–11.; Grothendieck, A. (1956; talk March 1955, final page June 1957). Réarrangements de fonctions et inégalités de convexité dans les algèbres de von Neumann munies d’une trace. Séminaire Bourbaki, Exposé 113, 127–139. — §1, Proposition 1 and Corollary, formulas (2)–(5), pp. 127–128; Proposition 2 p. 129; §§2–3, Propositions 3–4 pp. 129–132; §§4–6 spectral and determinant programme pp. 132–139. The set variational formula (2 bis) needs nonatomicity.; Fack, T., & Kosaki, H. (1986). Generalized s-numbers of τ-measurable operators. Pacific Journal of Mathematics, 123(2), 269–300. — Proposition 2.2 p. 274, Lemma 2.5 pp. 275–277, Proposition 2.7 and Corollary 2.8 pp. 277–278; Theorems 3.6–3.7 pp. 282–284; Lemma 4.1 p. 285, Theorems 4.2, 4.4, 4.7 pp. 286–294.; Hua, M. (2026, November 24). Énoncés des notes de travail de Grothendieck démontrés en Lean4, et questions ouvertes (Version 3). Hexagon 2611.00125v3. — Cote1 section: finite-dimensional coefficient system sigma_n^m, mixed left/right modulus Fredholm coefficients, Mellin power-sum deduction, real complexification and attained contraction/rank coefficient supremum.; McMullen, C. (2026, December 2). Advanced complex analysis: Harvard Math 213a course notes. — Canonical products, counting exponent and Jensen formula; finite-order Hadamard factorization, Theorems 3.1–3.3 and 3.8–3.19, with explicit genus convention and a complete minimum-modulus proof architecture.

Field decisions already recorded: Hexagon 2611.01497v2 — in book: determinant statements, corrections and explicit priority qualifications; Hua, Énoncés des notes de travail de Grothendieck démontrés en Lean4, et questions ouvertes, Hexagon 2611.00125v3 — in book: exact finite-dimensional scope of coefficient inequalities and mixed-modulus determinant reconstruction; no promotion to formalized infinite-dimensional theorem; McMullen, Advanced complex analysis, Harvard Math 213a course notes — in book: definitions and proof architecture for canonical products, zero counting, Jensen and finite-order factorization

### 8. Double centralizers and multiplier algebras — `sec:multiplier-algebras`

- **W-EARLY-01** (1/004–006; writer: early). How the multiplier algebra is recovered from bounded module endomorphisms and why a faithful nondegenerate realization gives the same idealizer. Worked computation: For C=K(H), compute M(C)=B(H) using rank-one operators and an approximate identity; contrast the unitization K(H)+CI.

Literature already read: Busby, R. C. (1968). Double centralizers and extensions of C*-algebras. Transactions of the American Mathematical Society, 132, 79–99. — Definition 2.1 p. 80, Theorem 2.11 pp. 81–82, Proposition 3.7 pp. 83–84, Theorem 3.9 pp. 84–85: multiplier algebra, essential-ideal universality and concrete idealizer.; Thiel, H. (2026). Real rank of some multiplier algebras. Israel Journal of Mathematics, 274(1), 161–194. — Example 4.8: separable nuclear real-rank-zero, K-trivial algebra with multiplier and corona rank one. Theorem 4.10: multiplier and corona of B(l2) tensor K have real rank one. Full extension-kernel proof and the deduction from the listed extension-rank and K-theory inputs.

Field decisions already recorded: Thiel, Real rank of some multiplier algebras, DOI 10.1007/s11856-025-2864-5 — in book: Example 4.8 and Theorem 4.10 with explicit classification, K-theory and extension-rank inputs

### 9. Spectral radius and inversion — `sec:banach-algebras`

- **W-R15** (63/070,072; writer: root). The spectral-radius Neumann criterion proves openness of the unit group and clarifies the hypotheses in inverse-limit stability. Worked computation: Invert 1−a by its geometric series when r(a)<1, and use a convergent sequence with uniformly bounded inverses to obtain an explicit inverse neighborhood.

Literature already read: Remling, C. (n.d.). Banach algebras. Functional analysis notes, Chapter 7. — Neumann inversion, spectral radius, resolvent and inverse continuity; all printed pp.67–74 read.

Field decisions already recorded: RemlingBanach; arXiv2606.03708 — Classical stable-inverse proof used; recent Jordan-product theorem excluded from reliance

### 10. Constructing Haar measure — `sec:haar-measure`

- **W-EARLY-21** (60/004–010; writer: early). How finite covering functionals, approximate additivity and a limiting process construct invariant integration on a locally compact group. Worked computation: For a discrete group calculate the covering ratio on finite supports, and for a compact group normalize the limiting functional to total mass one.

Literature already read: van Doorn, F. (2021). Formalized Haar measure. LIPIcs, 193, 18:1–18:17. — §5 Lemmas 4–5/Theorem 6 covering-content compactness construction; §6 Theorem 12 uniqueness under second countability; precise formalization scope and content/measure distinction.; Valentini, L. (2025). Haar measure for non-Hausdorff locally compact groups. Advances in Group Theory and Applications, 22, 27–47. — ArXiv v2 Proposition 3.8 and Theorem 4.4 compact-support Fubini/uniqueness; Example 2.1 and Definitions 2.2–2.3 measure convention; Propositions 5.1/5.3 Hausdorff quotient existence and uniqueness.

Field decisions already recorded: van Doorn, DOI 10.4230/LIPIcs.ITP.2021.18 — in book: covering-content comparison and exact 2021 second-countable uniqueness scope; Valentini, arXiv:2309.07644v2 / DOI 10.32037/agta-2025-012 — in book: full quotient proof and indiscrete-group counterexample under the alternative compact-measurability convention

### 11. Finite-length module duality — `sec:duality`

- **W-EARLY-22** (60/012,016,026; writer: early). How Hom_A(−,K/A) gives exact finite-length duality over a PID and exchanges submodules with annihilators. Worked computation: Compute Hom_A(A/(π^n),K/A), the evaluation bidual and the annihilator of π^rA/(π^n).

Literature already read: The Stacks Project Authors. (2026). Injectivity and Matlis duality. — Tags 0AVF/05NU Baer criterion; §47.6 finite-length length/biduality; §47.7 injective-hull layers, endomorphism completion, Artinian copresentations and Proposition 47.7.8.; Krause, H. (2025). On Matlis reflexive modules. Pacific Journal of Mathematics, 337(2), 257–272. — Theorem 2.1 and Lemma 2.3 pp.258–259 Serre/Krull–Schmidt structure; Lemmas5.1–5.3 pp.263–264 no infinite-sum subquotient iff minimax; Proposition6.1 pp.265–266 complete-local reflexivity.; Sadeqi, B. (2026, September 5). On the Matlis reflexive modules. arXiv:2609.06297v1. — Current expository comparison only: Example2.7 p.8 and Proposition2.15 final reformulation p.11 are refuted, while the correct minimax theorem is sourced to Krause and Stacks.

Field decisions already recorded: Krause, DOI10.2140/pjm.2025.337.257 / arXiv:2404.16711 — in book: full finite-sum/socle-growth proof architecture for minimax duality and identified pure-injective inputs for Krull–Schmidt; Sadeqi, arXiv:2609.06297v1 — in book only as precisely qualified current comparison; correct theorems cited to primary sources; Mahmutçepoğlu, arXiv:2611.21166v1 — not used in finite-length PID chapter: differential-operator/local-cohomology extension sent to root for separate relevance decision; Belshoff–Enochs–García Rozas, DOI10.1090/S0002-9939-99-05130-8 — not relied upon: general noncomplete semilocal classification lies beyond the proved complete-local theorem used here

### 12. Integrating a representation — `sec:integrated-representations`

- **W-R14** (63/068; writer: root). Haar integration turns a continuous representation into a convolution-algebra representation when integrability and completeness hold. Worked computation: For translations on L²(R), calculate the integrated operator for a compactly supported kernel and verify composition by Fubini and the convolution formula.

Literature already read: Dawson, M., Dewage, V., Mitkovski, M., & Ólafsson, G. (2025). Quantum harmonic analysis on the unweighted Bergman space of the unit ball. Integral Equations and Operator Theory,97,23. — AppendixA.1–A.2 supplies the vector-integral and integrated-representation setting; LemmaA.1 proves translation covariance and states convolution compatibility. The general left-Haar involution requires its modular factor.

Field decisions already recorded: Current Cauchy, smoothing and Banach searches — Give support-controlled convolution and homotopy proofs; formalization leads attributed narrowly

### 13. Vector measures and integration — `sec:vector-measures`

- **W-EARLY-47** (93/034,032; writer: early). How an absorbing operator semigroup yields a projection and a strong-convergence proof, and what extra data are needed for a Yosida–Hewitt decomposition application. Worked computation: Run the convex-combination estimate ‖θy−ty‖≤Mε/(M+1) after verifying absorption; compare a commuting projection family with an arbitrary bounded group where weak compactness does not force convergence.

Literature already read: Traynor, T. (1972). A general Hewitt–Yosida decomposition. Canadian Journal of Mathematics, 24(6), 1164–1169. — Lemmas2.3(1–2),2.4(1), Theorem3.2 and Lemma3.3: uniform disjoint tails, refining-cover Cauchy construction and pure/countably-additive splitting.; Milazzo, A., & Siorpaes, P. (2026). An abstract decomposition of measures and its many applications. Journal of Mathematical Analysis and Applications, 556(1), 130180. — Theorems2.3 and4.2: maximal measurable support and extension to a vector measure with an explicit control measure; Remark8.9 distinguishes this construction from Hewitt–Yosida.

Field decisions already recorded: Milazzo–Siorpaes, DOI10.1016/j.jmaa.2025.130180; arXiv2204.07487v2 — include the measurable-support and controlled-vector decomposition, with full elementary proof and exact distinction from Yosida–Hewitt; Dzhenzher, arXiv2605.24923; DOI10.1007/s43034-026-00551-8 — excluded: singularising quantum channels and measurable-cardinal hypotheses are outside the explicit Banach-valued partition theorem; Huff (1973), The Yosida-Hewitt decomposition as an ergodic theorem; Bilyeu–Lewis (1977), Orthogonality and the Hewitt-Yosida theorem in spaces of measures — not used as proof sources; Traynor1972 supplies a fully read constructive primary source

## Analysis and topology among the working documents

### 14. Uniform structures and symmetric entourages — `sec:uniform-spaces`

- **W-M025** (46/023; writer: middle). Diagonal, inverse and small-composition conditions define a uniformity and yield symmetric refinements. Worked computation: For metric entourages use radius ε/2 to prove composition is contained in the ε-entourage; reconstruct the alternative-axiom proof.

Literature already read: IsarMathLib contributors. (2026). UniformSpace_ZF. — Definition IsUniformity and lemma half_size_symm: entourage axioms and symmetric square-small refinement.

### 15. Quotients, products and gluing — `sec:general-topology`

- **W-M026** (98/006,010; writer: middle). A quotient restricted to a subspace needs a saturated-open or saturated-closed criterion; gluing needs compatible open/closed overlaps. Worked computation: Use the three finite topological spaces in the reading note to show arbitrary pairwise gluing can destroy the topology of one piece.
- **W-M027** (98/008,004; writer: middle). Products use finite coordinate cylinders; graph embeddings encode continuity and initial topologies. Worked computation: Compare the product topology on R^N with the box (-1,1)^N and verify the graph projection inverse criterion.

Literature already read: Sharifi, R. (2026). Point-Set Topology [Author lecture notes]. — Chapter 2, Propositions 2.2.5–2.2.6 and 2.3.10, Theorem 2.3.11: product universal property, saturated restriction and quotient factorization; proofs read.

### 16. Recovering a space from its functions — `sec:function-algebras`

- **W-M028** (129/103,099,101; writer: middle). Function algebras recover compact spaces and Stone–Čech compactification; subalgebras induce equality relations and quotient topologies. Worked computation: Carry out the finite-function separation calculation using a sum of squares that is invertible but would vanish at a putative missing character.

Literature already read: Bell, J. (2014, June 27). The Stone–Čech compactification of Tychonoff spaces. — Theorems 7–10, especially complete proof of Theorem 9 and norm computation in Theorem 10; §6 for Gelfand terminology, not a separately supplied proof of general Gelfand theory.

Field decisions already recorded: Boulabiar, Ordinary algebras of complex-valued functions, arXiv2610.33579 — not used as theorem

### 17. Separating convex sets — `sec:convexity`

- **RD31** (33:155,157,168; writer: documents). Separation by a chosen dual, extreme points and exposed points are distinct; weakening the dual can remove all supporting functionals at an extreme point. Worked computation: On the Hilbert unit ball with topology σ(H,D) for dense proper D, choose a unit vector outside D so its unique supporting functional is absent.

Literature already read: Krein, M., & Milman, D. (1940). On extreme points of regular convex sets. Studia Mathematica,9(1),133–138. DOI10.4064/sm-9-1-133-138. — Theorem pp134–135: nonempty extreme set and closed regular-convex hull in the weak dual setting; p133 product compactness and pp136–137 consequences.; Bachir, M. (2016). On the Krein–Milman–Ky Fan theorem for convex compact metrizable sets (arXiv:1604.08473v4); later published as a corrected reprint in Illinois Journal of Mathematics,62(1–4),1–24(2018). — Theorem2 pp3,9–10; Lemmas1–3 pp5–7; Corollaries3–4 pp10–11; intrinsic versus ambient exposure examples pp13–15, with precise Banach and metrizability hypotheses.

Field decisions already recorded: Ruf, Separability and submetrizability in locally convex spaces; DOI10.1007/s43034-026-00524-x — not used; Extremal structure of projective tensor products; DOI10.1007/s00025-023-01970-y — not used; Mondal–Han–Liu, Extreme points of optimal dual frames for erasures; DOI10.1007/s43670-026-00134-7 — not used; Krein–Milman1940; DOI10.4064/sm-9-1-133-138 — in book; Bachir arXiv1604.08473v4; published2018 corrected reprint — in book; Choquet1958 Exposé139, Existence et unicité des représentations intégrales au moyen des points extrémaux dans les cônes convexes — not used; Bourbaki, Espaces vectoriels topologiques, Chapitres1à5; DOI10.1007/978-3-540-34498-8 — not used as a proof source

### 18. Smoothing with support and error control — `sec:smooth-approximation`

- **W-R22** (119/163–165; writer: root). A compactly supported bump gives smooth approximation with quantitative support and error control, while holomorphic approximation has a different obstruction. Worked computation: Normalize exp(−1/(1−x²)) on (−1,1), bound the convolution error by a modulus of continuity, and integrate conjugate(z) around a circle to obstruct holomorphic approximation.

Literature already read: Dyatlov, S. (2022). Lecture notes for 18.155. — Theorems1.11,1.13 and1.14: smoothing, support control and density; proof of1.15 not claimed read.

Field decisions already recorded: Current Cauchy, smoothing and Banach searches — Give support-controlled convolution and homotopy proofs; formalization leads attributed narrowly

### 19. Primitives, Cauchy's theorem and power series — `sec:complex-analysis`

- **W-R23** (119/166–173; writer: root). Periods characterize primitives, and Goursat's shrinking-rectangle estimate establishes the local Cauchy theorem without assuming continuity of the derivative. Worked computation: Compute the period of dz/z on an annulus and track the 4^−n lower and upper bounds in the nested-rectangle argument.
- **W-R24** (119/174–177; writer: root). The Cauchy kernel gives Taylor coefficients, estimates and Morera's theorem in a noncircular order. Worked computation: Expand 1/(ζ−z) uniformly for |z|<|ζ|, integrate term by term and calculate the coefficients of 1/(1−z) and its local primitive.
- **W-R26** (119/184–185; writer: root). Cauchy estimates yield Liouville and the fundamental theorem of algebra; the mean identity proves maximum modulus through equality cases. Worked computation: Apply |a_n|≤M_R/R^n to a bounded entire function, then to the reciprocal of a hypothetical zero-free polynomial and to a function attaining its modulus maximum.

Literature already read: Tao, T. (2016, October2). Math246A, Notes3: Cauchy’s theorem and its consequences. — Triangle subdivision, primitives, homotopy, Cauchy formula and power series; appendix read only at its beginning.

Field decisions already recorded: Current Cauchy, smoothing and Banach searches — Give support-controlled convolution and homotopy proofs; formalization leads attributed narrowly

### 20. Winding numbers and the parameter-grid argument — `sec:winding-homotopy`

- **W-R25** (119/174,178–183; writer: root). Argument increments make winding integral-valued, and a parameter grid proves homotopy invariance without requiring connected image intersections. Worked computation: Calculate the index of a circle traversed twice, compare a slit-plane contraction with an annulus, and show cancellation along each connected parameter edge.

Literature already read: Tao, T. (2016, October2). Math246A, Notes3: Cauchy’s theorem and its consequences. — Triangle subdivision, primitives, homotopy, Cauchy formula and power series; appendix read only at its beginning.

Field decisions already recorded: Current Cauchy, smoothing and Banach searches — Give support-controlled convolution and homotopy proofs; formalization leads attributed narrowly

### 21. Laurent expansions and the residue calculation — `sec:residues`

- **W-R27** (119/186–192; writer: root). Laurent coefficients describe isolated singularities and residue periods; removing a residue does not remove a higher principal part. Worked computation: Compute the integral of exp(z)/z² from its z^−1 coefficient and use z^−2 to expose the draft's pole-removal gap before giving the excision argument.

Literature already read: Tao, T. (2016, October11). Math246A, Notes4: Singularities of holomorphic functions. — Lemma1 and its full annular-decomposition proof; Laurent construction and Exercises5–11; Theorem12 with proof; Theorem22 residue proof and Corollary23.

Field decisions already recorded: Current Cauchy, smoothing and Banach searches — Give support-controlled convolution and homotopy proofs; formalization leads attributed narrowly

### 22. Banach-valued analytic series — `sec:analytic-series`

- **W-M029** (129/111,109,105; writer: middle). Banach-valued series, logarithmic convexity, normalized derivatives and analytic continuation require exact radius and factorial conventions. Worked computation: Compute Δ1Δ1(x²)=2 while Δ2(x²)=1; differentiate Σx^n with respect to y to disprove equality of multivariable convergence domains.

Literature already read: Shalit, O. (2014, January 2). Advanced Analysis, Notes 18: The holomorphic functional calculus I. — §§6–7, Theorem 8: weak-to-strong Banach-valued holomorphy and Cauchy formula, complete argument read; derivative-zero and radius-one typographical slips corrected in the exposition.

Field decisions already recorded: Abtahi, doi10.2989/16073606.2026.2627444 — not used as theorem; Brudnyi et al., Banach-algebra-valued H-infinity Bézout equation, Cambridge C57436313B8CB944DDF342F403C32D3C — not used as theorem

### 23. Analytic operators, homotopies and positivity — `sec:analysis`

- **RD27** (33:097,099; writer: documents). Homogeneous singular kernels have a multiplicative Fourier symbol and an explicit action on spherical harmonics. Worked computation: Compute the degree-n harmonic multiplier i^n π^(m/2)Γ(n/2)/Γ((m+n)/2), retaining the source’s convention and separating the principal part from lower-order terms.
- **RD28** (33:177,179;33:097; writer: documents). A global invertible symbol gives a parametrix modulo compact operators and Fredholmness, with stronger solution-equivalence requiring a finite-dimensional correction. Worked computation: Construct the inverse symbol and lift it to an operator; show that both composition errors are compact and explain the residual kernel/cokernel step.
- **RD29** (33:095; writer: documents). A Dolbeault homotopy retains holomorphic projection terms and cannot be read as a contraction in degree zero. Worked computation: Apply the formula to a nonconstant holomorphic function to see why deleting the projection would force a false homotopy identity.
- **RD30** (33:171;91:094; writer: documents). Locally convex direct sums and multilinear bounded-convergence norms are governed by universal properties and valued-field conventions. Worked computation: Construct maps from a direct sum coordinatewise, then compare strict and weak unit balls over R and a discretely valued field in the multilinear supremum formula.
- **RD62** (162-5:051–054; writer: documents). Quillen’s positivity theorem turns positivity on decomposable power tensors into eventual positive definiteness by Gaussian integration and degree estimates. Worked computation: Use differentiation adjoint to multiplication and ||D^q u||²=binomial(k,q)||u||²; the degree-m positive term dominates all lower powers of k.
- **RD63** (162-5:055; writer: documents). Eventual positive definiteness gives Hermitian sums of squares with a radial denominator, and semidefinite early prolongations need not suffice. Worked computation: For x²−xy+y² multiply by (x+y)^N and obtain coefficients with zeros at N=1,2 but all positive at N=3, giving the exact threshold.
- **RD64** (162-5:055,056; writer: documents). The positivity argument proves a homogeneous Nullstellensatz through the perfect pairing between homogeneous polynomials and constant-coefficient differential operators. Worked computation: If homogeneous Q_j have no common nonzero zero, apply positivity to sum |Q_j|² and show high-degree multiples span the full homogeneous component by excluding a differential annihilator.

Literature already read: Quillen, D. G. (1968). On the representation of Hermitian forms as sums of squares. Inventiones Mathematicae, 5, 237–242. — Main positivity theorem pp.237–240; Hermitian SOS corollary p.241; homogeneous Nullstellensatz pp.241–242. Gaussian normalization and degree-estimate qualifications in READING/162-5.md.; Catlin, D. W., & D’Angelo, J. P. (1996). A stabilization theorem for Hermitian forms and applications to holomorphic mappings. Mathematical Research Letters, 3, 149–166. — Theorem1, arXiv pp.6–8, eventual positive definiteness; Example2 and Remark1 pp.9–10; Theorem3 pp.11–12, squared norms on the sphere and ball-map completion.; Drouot, A., & Zworski, M. (2013). A quantitative version of Catlin–D’Angelo–Quillen theorem. Analysis and Mathematical Physics, 3(1), 1–19. — Theorem2, authorPDF p.2, N≥C(Λ/λ)(m+n)^3(log n)^3; Lemma2.3 pp.5–6 and §§3–5 explain Toeplitz symbol corrections and concentration. Not an optimal bound.; Wang, Z., Yue, C., & Zhou, X. (2026). Macaulay representation of the prolongation matrix and the SOS conjecture (arXiv:2509.04314v3). — Theorem1.1 pp.3–4: diagonal non-SOS A with first prolongation SOS has rank≥3n−4; d=2,n≥6 gives rank≥(n²+n)/2−6. Corollary1.1 pp.4,21–22 extends to nonhomogeneous diagonal A and establishes the claimed rank conjecture for n≤6.; Hajłasz, P. (2012). Harmonic analysis. Lecture notes,28March2012. — Theorem6.10 pp104–108; Bochner–Hecke Theorem6.12, Corollary6.13 and Mellin-regularization Theorem6.14 supply the full proof of the spherical-harmonic principal-value Fourier multiplier. Opposite Fourier sign converted explicitly.; Dyatlov, S. (2010). Pseudodifferential operators and elliptic regularity. Lecture notes,15April2010. — Theorems1–2 p1 and Section3 pp7–9: inverse-symbol construction, asymptotic geometric series, two-sided smoothing parametrix and Fredholm/regularity consequences. Calculus properties imported from standard sources are distinguished from the proved parametrix argument.; Demailly, J.-P. (2012). Complex analytic and differential geometry. Author monograph,version21June2012. — ChapterI Cauchy formula(3.2) and fundamental solution(3.4),p21; Bochner–Martinelli Lemma3.24 and Koppelman formula3.26,pp25–27; full Dolbeault–Grothendieck Lemma3.29 proof,pp28–29.

Field decisions already recorded: Quillen1968 — in book; Catlin–D’Angelo1996; arXiv:math/9511201v1 — in book; Drouot–Zworski2013; arXiv:1205.3248 — in book with source-notation qualifications; arXiv:2509.04314v3 — in book as a dated claim about diagonal first-prolongation ranks; Putinar–Scheiderer2013; arXiv:1304.0947v1 — not used on this reading record; Valente, Fredholmness of singular integral operators with continuous coefficients on Banach function spaces over the real line; DOI10.1007/s43036-026-00510-z — not used; Kąkol–Leiderman, Asplund locally convex spaces and the finest locally convex topology; DOI10.1007/s00025-026-02681-w — not used; arXiv:2610.19151; de Feo, Lp_mu-normed spaces of bounded multilinear operators — not used; Continuity of bilinear maps on direct sums; DOI10.1016/j.jfa.2011.12.018 — not used at current reading scope; Hajlasz2012Harmonic — in book; Dyatlov2010Elliptic — in book; DemaillyComplexGeometry2012 — in book

## Local algebra and valuations

### 24. Graded linear algebra and algebra constructions — `sec:graded-algebra`

- **RD08** (33:011;58:004–010; writer: documents). Homogeneous generator degrees are encoded by a Hilbert series, while grading over a monoid demands explicit cancellation and translation hypotheses. Worked computation: Recover the degree multiset from product(1−t^d_i)^−1; a monoid with e+e=e gives a unit in nonzero degree and destroys degree uniqueness.
- **RD09** (58:008–016; writer: documents). Homogeneous maps, regradings, compatible double decompositions, graded submodules and quotients require separate hypotheses; a degree shift need not preserve an N-graded module. Worked computation: Shift a module concentrated in degree zero by one to get zero components under the printed convention; compare (x²,xy) with the nonhomogeneous ideal (x−1).

Literature already read: The Stacks Project Authors. (2026). Graded rings. Section10.56,Tag00JL. — Definitions of nonnegative graded rings with Z-graded modules, shifts and degree-zero maps; Lemma10.56.1 graded Nakayama and its proof.; The Stacks Project Authors. (2026). Projective modules over graded algebras. Section22.15,Tag0FQA. — Evaluation on1 identifies graded Hom from shifts with components; exactness gives projective shifts; homogeneous generators give enough projectives and the direct-summand characterization.; The Stacks Project Authors. (2026). Regular rings and global dimension. Proposition10.110.5,Tag00OC. — Regular local iff finite projective dimension of residue field iff finite global dimension. Proof uses comparison with Koszul in00OA, finite-resolution dimension bound00OB, exactness/depth criterion00N1 and regular syzygies00O7.

Field decisions already recorded: DOI10.1007/s00209-026-04017-4; Higher Koszul duality and connections with n-hereditary algebras — not used; DOI10.1080/00927872.2025.2472241; A graded Schur lemma — not used; DOI10.1007/s41468-024-00169-6; The shift-dimension of multipersistence modules — not used; StacksProject00JL;0FQA;00OC;00OA;00OB;00N1;00O7 — in book

### 25. Linear systems, determinants and elementary transformations — `sec:linear-algebra`

- **RD10** (58:018,020; writer: documents). A rational structure is scalar extension from a smaller field, and rational subspaces and duals need finiteness qualifications. Worked computation: The line R(1,sqrt2) has no nonzero Q-point; the dual of an infinite direct sum exhibits a strict difference between scalar extension of the rational dual and the full real dual.
- **RD39** (91:119,123,121;58:051,053; writer: documents). Exterior algebra of a direct sum is a graded tensor product, with functorial splittings, intersection formulas, finite-support nilpotence and rank tests. Worked computation: Decompose a module into common and separate direct summands to compute exterior-subalgebra intersections; an infinite basis gives a nil augmentation ideal that is not nilpotent.

Literature already read: The Stacks Project Authors. (2026). Finite projective modules. Section10.78,Tag00NV. — Lemma10.78.9: Hom from a finite projective module commutes with tensoring. Its full proof and finite-presentation localization Lemma10.10.2,Tag0583, were read.; The Stacks Project Authors. (2026). Tensor algebra. Section10.13,Tag00DM. — Exterior algebra by square-zero relations; free exterior basis, presentation quotient and filtered-colimit compatibility, Lemmas10.13.1,10.13.2,10.13.5. Reference omits these proofs; relevant universal-property and finite-basis arguments rechecked independently here.; Laksov,D.,Lascoux,A.,Pragacz,P.,&Thorup,A. (2018). The LLPT notes (A.Thorup,Ed.; original1995,additions2017–2018). — Appendix1.1–1.5 pp133–137: determinant conventions, Cauchy–Binet, Laplace expansion and full Jacobi complementary-minor proof. Regular-determinant localization and U+tI remove invertibility assumptions over arbitrary commutative rings.

Field decisions already recorded: Hayashi, Rationality patterns; DOI10.1016/j.jalgebra.2026.01.013 — not used; Trias, On the rationality of the Weil representation and the local theta correspondence — not used; arXiv:2609.23605; Hilbert functions over the exterior algebra and f-vectors in higher rank I — not used; arXiv:2610.14985; Hilbert functions over the exterior algebra and f-vectors in higher rank II — not used; arXiv:2610.13291; Janasz, Geometry of some determinantal arrangements — not used; Brown–Dao–Sridhar, Periodicity of ideals of minors in free resolutions; DOI10.1016/j.jalgebra.2025.04.004 — not used; StacksProject00NV:10.78.9;0583 — in book; StacksProject00DM — in book; LLPT2018 — in book

### 26. Exterior duality and contraction signs — `sec:exterior-algebra`

- **W-M016** (45/080,071,065,067,069; writer: middle). Exterior duality, compound matrices and contraction identities depend on left/right and ring-duality conventions. Worked computation: Compute contractions of e1 wedge e2 by both coordinate covectors; use Hom_Z(Z/2,Z)=0 to show why duals need not separate points.

Literature already read: The Stacks Project Authors. (2026). The Stacks Project, Tags 00DM and 01CF. — §10.13 definitions and Lemma 10.13.1 (basis construction; general proof omitted there); §17.21 definitions, stalk and local-freeness assertions. Contraction itself is checked directly from the manuscript coproduct.

### 27. Completion degree by degree — `sec:graded-completion`

- **W-M017** (45/080,063; writer: middle). Graded completion uses a product of degrees and finite convolution for each homogeneous component. Worked computation: Complete k[t] to k[[t]] and calculate the coefficient of t^n in a product without introducing an infinite sum inside one degree.

Literature already read: The Stacks Project Authors. (2026). The Stacks Project, Tag 00M9. — §10.96 opening definition of ideal-adic completion as inverse limit; only the definition is used here, with degree filtration handled directly.

### 28. Filtered modules, Artin–Rees and exact completion — `sec:completion`

- **W-R01** (62/020,055; writer: root). A Rees module converts compatibility of an induced filtration into finite generation and the Artin–Rees bound. Worked computation: For M=k[x] and N=(x^r), compute (x^n)∩N=(x^max(n,r)) and identify the shift r in the induced filtration.
- **W-R02** (62/022–026,041–045; writer: root). Separated completion is a universal construction on strict filtered maps; continuity alone does not preserve exactness. Worked computation: Compare c00 with its ℓ1 and ℓ2 norms, complete the identity, and compute why the resulting inclusion has a different quotient behavior.
- **W-R03** (62/024–026,047–049; writer: root). Successive correction lifts homogeneous generators and proves complete Nakayama and noetherianity from graded control. Worked computation: Lift a prescribed series modulo successive powers of (t,x) in k[[t]][[x]], tracking the valuation required of each coefficient.
- **W-R05** (62/051–055; writer: root). Finite-module completion equals tensoring with the completed ring; exactness gives flatness and the Jacobson condition gives faithfulness. Worked computation: Compute the completion of k[x] at (x), then show why an ideal outside the Jacobson radical can annihilate a nonzero finite module after completion.

Literature already read: The Stacks Project Authors. (2026). Tags00IN and0BNH. — Artin–Rees, exact completion of finite modules, tensor description, flatness and Jacobson-radical faithfulness.

Field decisions already recorded: Stacks00IN,0BNH; Denizler2026 — Exact noetherian finite-module completion theorem used; Artinian dual treatment remains a lead

### 29. The PBW filtration and noetherianity — `sec:filtered-enveloping`

- **W-R04** (62/047; writer: root). The associated graded algebra transfers noetherianity from a symmetric algebra to a finite-dimensional Lie algebra's enveloping algebra. Worked computation: For the Heisenberg Lie algebra, reorder yx as xy−z and compute the leading commutative monomials in the PBW filtration.

Literature already read: Etingof, P. (2024). Lie groups and Lie algebras I and II. MIT course notes. — Theorems13.1–13.2, Corollary13.7 and complete Lemma13.11 proof, printed pp.74–77; proof read through all transposition ambiguities.

Field decisions already recorded: arXiv2609.23522 — Excluded: multiplicative Hom-Lie algebras with alpha-derivations are a different extension of the PBW problem.; Etingof2024 Lie groups and Lie algebras I and II — Used as exact PBW proof reference.

### 30. Differentials, regularity and a depth erratum — `sec:local-algebra`

- **W-M020** (101/014; writer: middle). Localization of modules uses a torsion-sensitive fraction relation and agrees with scalar extension. Worked computation: Localize Z/6 at powers of2 and compute the surviving quotient, checking t(sm′−s′m)=0 explicitly.
- **W-M021** (22/002–004; writer: middle). Jouanolou's differential criteria link equicharacteristic regular local rings, conormal modules, completion, separability and finite normalization. Worked computation: Work through a regular power-series ring and its quotient, retaining the marginally added injection hypothesis and marking incomplete localization repairs.
- **W-M022** (22/006–008; writer: middle). Differentials detect quasiseparability and regularity with finiteness/separability assumptions; Ω=0 is not alone modern unramifiedness. Worked computation: For y²−x³=0 in characteristic not2,3, compare generic differential rank1 with rank2 at the cusp.
- **W-M050** (100/012; writer: middle). The depth/projective-dimension/Ext erratum is only a fragment and needs the exact OBJ_H037/public proof hypotheses. Worked computation: Recover the statement from the linked depth source before giving a regular-local-ring example; no proof text in ours/ or volumes/ was available.

Anchored results: `E:OBJ_H037:h037-110` at 100/12.

Literature already read: Jouanolou, J.-P. (1963). Sur les modules de différentielles. C. R. Acad. Sci. Paris, 256, 842–844. — All three pages: local differential sequences; quasi-separability; finite differential rank/fiber criterion; regularity and projective-dimension conclusions with separability and finiteness hypotheses. Brief announcements are distinguished from supplied proofs.; Jouanolou, J.-P. (1963). Étude différentielle des anneaux locaux réguliers: applications. C. R. Acad. Sci. Paris, 257, 2948–2950. — All three pages: Tor criterion, completed differentials, separability, C1 statement, analytic reducedness and normalization; annotations about injection and localization preserved as unresolved defects in the proposed argument.; The Stacks Project Authors. (2026). The Stacks Project, Tags 00RM and 00TV. — Lemmas 10.131.3, 10.131.7–14 for differentials; Lemma 10.140.5 and proof for regularity versus smoothness under separable residue fields.; The Stacks Project Authors. (2026). The Stacks Project, Tags 090U and 00O7. — Proposition 10.111.1 complete proof of Auslander–Buchsbaum; Proposition 10.110.1 finite resolution over a regular local ring, with dependencies explicitly cited there.

### 31. Orders, differents and local module calculations — `sec:orders-local-algebra`

- **W-EARLY-23** (60/020–024,030; writer: early). How trace duals, differents and conductors interact for orders, and why Gorenstein tests require length rather than a nilpotence exponent. Worked computation: Compute the socle of C=Z+pB modulo pC and the degree≤2 criterion; in k[[t²,t³]] compare length C/t⁴C=4 with the least m for which m_C^m⊂t⁴C, namely 3.
- **W-EARLY-25** (60/032,064–070; writer: early). How Fitting ideals, reflexive hulls and codimension-two Tor/Ext defects distinguish a genuine module from its divisor class. Worked computation: For A=k[x²,xy,y²]⊂B=k[x,y] and p=(x²,xy), compute torsion in p⊗_A B, the extended ideal x(x,y), and its reflexive hull xB.
- **W-EARLY-26** (60/038–044; writer: early). How factoriality behaves under polynomial and formal-power-series constructions, and why a factorization-lifting statement needs coprime residual factors. Worked computation: Use X²−p to disprove an unrestricted Hensel factorization claim; compare the determinantal quadric xy−zt with the higher-dimensional quadric and examine the (2,3,7) hypersurface completion example.
- **W-EARLY-28** (60/062; writer: early). Why separability of a finite extension of fraction fields need not make the relative differential module cyclic when the residue extension is inseparable. Worked computation: Over A=Fp(u,v)[[t]], adjoining α,β with α^p−tα=u and β^p−tβ=v gives a finite free DVR extension with separable fraction field and Ω_{B/A}≅(B/tB)².
- **W-EARLY-29** (60/038; writer: early). How a completed group algebra is expressed as an inverse limit and why the topology must be specified. Worked computation: For a procyclic pro-p group send a topological generator to 1+T and compare A[[T]] with the inverse limit of finite cyclic group algebras under the stated coefficient hypotheses.
- **W-EARLY-49** (60/070; writer: early). How a rational Bézout identity over a UFD reduces the integral unit-ideal problem to finitely many residual tests. Worked computation: Clear denominators in Σv_i f_i=1, factor the primitive common denominator d, and show why only irreducible divisors of d can obstruct integral generation.

Literature already read: Marseglia2024 — Trace-product/colon duality, Gorenstein proper-ideal criterion, type-two local ideal classification; ChoHongLee2026 — Exact fractional-ideal class count for R_n=o[pi^n x] in an unramified cubic local field; Hadjirezaei2026Fitting — Augmented-minors quotient formula and Fitt0(M/QM)=Q^(i+1) for regular first nonzero Fitting ideal Q; StacksEarlyModules — Fitting invariance and local freeness; reflexivity equals torsion free S2 and height-one intersection; Samuel1964 — Nagata; weighted factoriality; quadrics/conics; nonfactorial power series and completion; regular factorial rings; NagataLean2026 — Prime-generated Nagata factoriality theorem and cancellation/avoidance proof; Milne2020ANTMiddle — Cyclotomic Frobenius and restriction to a subfield; complete splitting criterion

Field decisions already recorded: Marseglia2024 — Used local trace/type-two proof; external global classification inputs not upgraded; ChoHongLee2026 — Use only fully read unramified cubic case; general global theorem beyond checked scope; Hadjirezaei2026Fitting — Use valid Lemma4.1/Thm4.2; exclude false Thm2.2 and retain independently checked counterexample in NF9; HadjirezaeiJPAA2026 — Publisher abstract/preview considered; proof PDF inaccessible; no theorem from it relied upon; NagataLean2026 — Use corrected prime-generated statement and readable proof; no local formal-build certification; Campochiaro–D’Anna–García-Sánchez2026 — Considered/excluded: classification of numerical-semigroup reflexive ideals and Apery sets is beyond the explicit cusp length example; MacQuarrie–Symonds2026 — Considered/excluded: blocks and Brauer correspondence for general profinite groups do not enter the elementary procyclic identification

### 32. Primary decomposition and associated primes — `sec:primary-decomposition`

- **W-EARLY-34** (57/234,238,240; writer: early). How associated primes, localization and prime avoidance assemble a primary decomposition and detect common annihilators. Worked computation: For a finite module over a noetherian ring compute two primary components and their associated primes; show the finite-prime-avoidance step from an ideal of zero divisors to a common nonzero annihilated vector.

Literature already read: StacksEarlyAssociated — Associated primes, finite prime filtrations, zero-divisor union, minimal support, localization and prime avoidance; Miller2026Primary — Nonrecursive exponent-subset primary decomposition of a nonzero proper monomial ideal

Field decisions already recorded: Miller2026Primary — Use Theorem3.1 with nonzero proper hypothesis explicit and example; no implementation or optimality certification; Miller–Nasernejad–Tohaneanu2026 — Introduction considered; specialized witness algorithms, powers and omega bounds excluded from this foundational chapter

### 33. Module divisors and length — `sec:module-divisors`

- **W-EARLY-24** (60/028,034,046–060; writer: early). How height-one lengths define divisor-valued module invariants, exterior-power identities, norms and base-change formulas. Worked computation: For a DVR diagonal lattice compute its divisor, the binomial coefficient in c(∧^kE), and the residue-degree/ramification factors in norm and pullback.
- **W-EARLY-27** (60/036; writer: early). How characteristic-two derivations and logarithmic derivatives control divisor classes of invariant subrings. Worked computation: For the invariant hypersurface k[[X²,Y²,X^(2i+1)+Y^(2j+1)]], compute the small case i=j=2 and the count N(2,2)=1, while separating the unverified general weighted argument.
- **W-EARLY-50** (60/046–052; writer: early). How height-one avoidance produces a primitive element and a free submodule of corank one with ideal quotient in a torsion-free module over a normal noetherian domain. Worked computation: Choose x=z−by to avoid finitely many forbidden residue values, verify its nonvanishing in every height-one fiber, and iterate the construction to an ideal quotient.

Literature already read: Samuel1964 — Divisor-class descent via logarithmic derivatives; degree-p criterion; local two-generator unit lemma; weighted characteristic-two surface and N(i,j).; Yuan1968 — Polynomial counterexample to the unrestricted logarithmic-unit conjecture; formal ring k[[x^p,y^p,xy]] has Cl=Z/p, Pic=0 and nonflat normalization.; JardimEtAl2026Bourbaki; NejadNouri2026Bourbaki — Context only: newer Bourbaki-degree questions involve graded syzygy and arrangement data, beyond the general free-corank-one existence theorem.

Field decisions already recorded: Samuel1964, ChapterIII — Included with complete used proof reconstruction; Yuan1968, §3.1–3.2 — Included valid polynomial counterexample and formal class-group calculation; Remark2.11 excluded from reliance; Jardim–Monteiro–Nasrollah Nejad, arXiv2604.04252v2 — Abstract considered and cited for scope; numerical Bourbaki-degree theorems excluded; Nasrollah Nejad–Nouri, arXiv2609.22453 — Abstract considered and cited for scope; line-arrangement theorem excluded

### 34. Cartier divisors and invertible ideals — `sec:cartier-divisors`

- **RD18** (33:123;58:047,049; writer: documents). Relative Cartier divisors use invertible relative rational functions, while rank-one projective fractional ideals are precisely invertible ideals. Worked computation: Identify a locally principal fractional ideal and its inverse, distinguish Picard classes from arbitrary Weil divisor classes, and retain the undefined relative-rational-sheaf convention as a source gap.

Literature already read: The Stacks Project Authors. (2026). Effective Cartier divisors. Section31.14,Tag01WQ. — Definition31.14.1 and Lemma31.14.2, with complete local-generator/nonzerodivisor proof.; The Stacks Project Authors. (2026). Relative effective Cartier divisors. Section31.19,Tag056P. — Definition31.19.2; full base-change proof Lemma31.19.1; full fiber criterion Lemma31.19.9,Tag062Y, including local finite-presentation and flatness hypotheses.; The Stacks Project Authors. (2026). Picard groups of rings. Section15.119,Tag0AFW. — Full Lemma15.119.2 tensor-invertibility and finite locally free rank-one equivalence; splitting via a finite preimage of1. Entire short section read.; The Stacks Project Authors. (2026). The Weil divisor class associated to an invertible module. Section31.28,Tag02SE. — Complete section read; full proofs Lemmas31.28.6–7,Tags0BE8–0BE9, normal injectivity ofPic→Cl and local factoriality criterion.

Field decisions already recorded: Relative Cartier divisors and Laurent polynomials; Rutgers author PDF https://sites.math.rutgers.edu/~weibel/papers-dir/SW.pdf — not used; DOI10.1016/j.aim.2026.110930; Isolated points on modular curves — not used; Stacks01WQ;056P;062Y — in book; Stacks0AFW;02SE;0BE8;0BE9 — in book

### 35. Local models and polynomial equations — `sec:local-models`

- **RD19** (33:125,127,137,173; writer: documents). Regular local associated-graded rings compute Hilbert functions; completion contracts ideals and detects principality under noetherian local hypotheses. Worked computation: Count monomials of degree below s to get binomial(n+s−1,n), and use approximation modulo m^q plus Krull intersection to prove ideal contraction.
- **RD20** (33:129,131,133,135; writer: documents). Weierstrass preparation depends on completeness, a coefficient field and a non-tangent coordinate direction; uniqueness is a homogeneous-coefficient argument. Worked computation: Choose a direction avoiding the tangent cone and construct the distinguished polynomial; Q[x,y] localized at (x²−2,y) shows why an equicharacteristic regular local ring need not contain its residue field.
- **RD21** (33:125,139,141,143,175,181; writer: documents). Blowup charts turn the maximal ideal principal; local quadratic transforms remain regular and valuations select a chain of successive centers. Worked computation: Compute R[x2/x1,…,xn/x1]/(x1)=k[T2,…,Tn], prove the two ideal-membership tests, and localize at a closed exceptional point.
- **RD22** (33:127,129; writer: documents). One-dimensional normalization separates branches and converts ideal questions to valuation theory, with finiteness assumptions distinguished from semilocal principal ideal structure. Worked computation: Explain why a complete local domain cannot acquire two normal branches without a Hensel factorization and why the normalization’s precise hypotheses matter.
- **RD23** (58:022,024,026; writer: documents). Associated primes under flat base change are controlled by fiber modules; the equality requires noetherian hypotheses beyond the easy inclusion. Worked computation: For A=k[t] and B=A[x,y]/(xy), specialize at t=0 to obtain associated primes (t,x),(t,y); contrast the nonflat map Z→F2.
- **RD65** (136:216,218; writer: documents). Ext-duality over a regular ring characterizes Gorenstein fibers and supports openness of the Gorenstein locus in the stated flat finite setting. Worked computation: The family xy=t has Gorenstein fibers including the nodal special fiber; k[x,y]/(x,y)^2 has a two-dimensional socle and is not Gorenstein.

Literature already read: The Stacks Project Authors. (2026). Regular local rings. Tags00NO and00NU. — Full proofs Lemmas10.106.1 and10.106.7: associated graded polynomial ring and lifting regularity through a nonzerodivisor.; The Stacks Project Authors. (2026). Cohen structure theorem. Tag032A. — Theorem10.160.8 and full displayed proof by compatible coefficient-map lifting and complete Nakayama; preceding formal-smoothness construction is an identified standard input, not a fully reread dependency closure.; Hochster, M. (n.d.). The structure theory of complete local rings. Author lecture notes. — Complete Nakayama proposition p6; full division/preparation proof and corollary pp14–15; coordinate changes pp15–16. Also read p1,pp5,17; no date inferred from hosting metadata.; Bell, J., Malcolmson, P., Okoh, F., & Patel, Y. (2026). On the Weierstrass Preparation Theorem over General Rings. arXiv:2504.10725v2. — Theorems1.1–1.2 stated pp2, proved pp10,12–13; complete Sections1–3 read. Intermediate Nakayama inference in Lemma2.6 p7 fails for a nonlocal ring; exact counterexample and limited theorem status in audit/LITERATURE_FLAGS_DOCUMENTS.md. Local two-generator obstruction is checked independently.; Société Mathématique de France. (2026). Bulletin de la SMF: articles acceptés. — Official list records Bell,Malcolmson,Okoh,Patel accepted16March2026; used only for source standing.; The Stacks Project Authors. (2026). Quadratic transformations. Section54.3,Tag0AGP. — Full proofs Lemmas54.3.1–2: Rees algebra, exceptionalP1, and regularity of blown-up regular surface. General-dimensional chart reconstructed from raw33 and00NO/00NU.; The Stacks Project Authors. (2026). Normalization of one-dimensional rings and schemes. Tags09IG,00P7,0C44. — Full proof10.120.18; full00P7 section including length estimates10.119.9–11 and Krull–Akizuki10.119.12; full0C44 section distinguishing finite fibers from finite normalization underNagata.; The Stacks Project Authors. (2026). Relative assassin. Section10.65,Tag05GA. — Complete section read; Lemmas10.65.3–5 and their complete proofs. Only baseA needsNoetherianity for equality; fiber formulation does not requireBNoetherian whenF isA-flat.; Stoia, M. (n.d.). Points de Gorenstein d’un morphisme. Camp mathematical typescript. — Supplied p1: Ext criterion and flat relative Gorenstein locus; supplied p4: end of complex-flatness proof and proper-flat corollary. Missingpp2–3 not claimed read.; The Stacks Project Authors. (2026). Gorenstein rings. Section47.21,Tag0DW6. — Definitions and full displayed proofs of Lemmas47.21.2–8 read; especially regular rings, invertible dualizing complex, nonzerodivisor quotients.; The Stacks Project Authors. (2026). Gorenstein morphisms. Tags0C08,0C09,0BYP,0BCD. — Full displayed proofs48.25.10–11 and supporting15.79.1,15.77.7 read; derived-fiber duality and local minimal-complex recognition explain openness. Deeper construction/base-change theorem forf! remains an identified classical input, not a claim of exhaustive dependency certification.

Field decisions already recorded: arXiv:2504.10725v2; Bell–Malcolmson–Okoh–Patel — in book with specific qualification; global classification not used as established input; De Stefani–Rossi–Varbaro, From a local ring to its associated graded algebra; DOI10.1007/s00208-026-03456-y — not used; arXiv:2603.29104; Lyu, Regular rings over valuation rings — not used; arXiv:1512.03848; Heinzer–Kim–Toeniskoetter, Directed unions of local quadratic transforms of regular local rings — not used; arXiv:1505.06445; Heinzer–Loper–Olberding–Schoutens–Toeniskoetter; DOI10.1016/j.jalgebra.2016.11.014 — not used; arXiv:1303.7458; Epstein–Shapiro, Strong Krull primes and flat modules — not used; arXiv:2002.05055; Open loci results for commutative DG-rings; DOI10.1016/j.jpaa.2021.106922 — not used; Stacks00NO;00NU;032A;0AGP — in book; HochsterStructure — in book; SMF accepted-papers list; BellEtAl2026Weierstrass — in book; Stacks09IG;00P7;0C44 — in book; Stacks05GA;05C2;0310 — in book; StoiaCamp136:216,218; Stacks0DW6;0C08;0C09;0BYP;0BCD — in book

### 36. Valuation rings, places and pseudolimits — `sec:valuations`

- **W-M001** (102/010; writer: middle). Pseudoconvergent families distinguish algebraic and transcendental immediate extensions; polynomial values stabilize precisely according to roots in nested balls. Worked computation: Trace a family of nested balls with no K-point and construct either a minimal-degree algebraic pseudolimit or a valuation on K(X).
- **W-M002** (50/006,004; writer: middle). Valuation rings, ordered value groups, units and places encode the same valuation up to equivalence; extension theorem requires an external proof. Worked computation: Compute v3(1+3+9)=0 and v3(1+2)=1 to distinguish a unique minimum from cancellation among tied minima.

Literature already read: Franz-Viktor Kuhlmann, Approximation types describing extensions of valuations to rational function fields (2022; inspected author preprint November 22, 2021) — Preprint Section 3.3, Lemmas 3.11–3.12 and Theorems 3.13,3.16, pp.20–24: immediate extensions from algebraic/transcendental types; The Stacks Project, Tag00I8 — Lemmas10.50.2–10.50.5 and10.50.7: dominating valuation rings and valuation-ring characterization

### 37. Approximation and extension of valuations — `sec:valuation-extensions`

- **W-R06** (62/029,031,033,035; writer: root). Independent valuations permit simultaneous approximation, while maximal places extend maps into an algebraically closed residue field. Worked computation: Solve simultaneous p-adic and q-adic congruences in Q by the Chinese remainder theorem and distinguish rank-one inequivalence from higher-rank independence.
- **W-R07** (62/031–039; writer: root). Value-group cosets and independent residues produce the fundamental degree inequality and control ranks under algebraic extension. Worked computation: For k((t))⊂k((s)) with t=s^e, compute e, f=1 and a basis; compare an unramified constant-field extension and explain the possible defect term.

Literature already read: Jarden, M. (2013, March23). Introduction to valuation theory. — Valuation rings, extension, fundamental inequality and Henselian criteria; several deep results are stated without proof in these notes.; Weimann, M., & Roé, J. (n.d.). A short introduction to valued fields. — Chevalley extension Theorem2.2 and Corollary2.4; weak fundamental inequality Theorem3.3 and Corollaries3.4–3.5, complete proofs; pp.6–14 read. Explicit split-prime formula on p12 is not used.; Artin, E., & Whaples, G. (1945). Axiomatic characterization of fields by the product formula for valuations. Bulletin AMS,51,469–492. — Section1 Lemmas1–3 and Theorem1, pp471–472: full approximation argument for real absolute values.; Ribenboim, P. (1957). Le théorème d’approximation pour les valuations de Krull. Mathematische Zeitschrift,68,1–18. — Section3 Lemmas7–10 and Corollary2, pp9–11: complete proof of arbitrary-rank independent valuation approximation.; Brown, R. (1972). An approximation theorem for extended prime spots. Canadian Journal of Mathematics,24(1),167–184. — Corollary6.2 p172 and Appendix pp180–183; generalized separation and gluing proof, with external Ribenboim input distinguished.; Kuhlmann, F.-V. (2026, June2). On algebraically maximal valued fields that are not defectless. arXiv2601.04872v2. — Theorems1.1–1.2, Remark3.3, Lemma4.1 and §§3–4: full construction, inherited hypotheses and rank-one open question.

Field decisions already recorded: Jarden2013; valuation searches — Use exact independence and defect hypotheses; supplement omitted proofs; Weimann–Roé, A short introduction to valued fields — Use Chevalley extension and the single-extension fundamental inequality; reject the displayed split-prime minimum formula.; Artin–Whaples1945 — Use rank-one separation proof with exact scope.; Ribenboim1957 — Use arbitrary-rank independent approximation and explain rational separators.; Brown1972 — Cite broader prime-spot formulation.; Anscombe–Dittmann–Fehm2020, doi10.1007/s00209-020-02516-6 — Exclude broader compact spaces of localities from exposition; finite independent case adequately covered at its original source.; arXiv2601.04872v2 — Include rank-two algebraically maximal separable defect construction and rank-one open question.; arXiv2503.18827v2 — Exclude depth of Artin–Schreier towers as a more specialized adjacent development.

### 38. Local fields and the ultrametric inequality — `sec:local-fields`

- **W-M003** (94/012,014; writer: middle). Bounded values on integers imply the nonarchimedean triangle inequality; local-field extensions and conductor formulas require precise conventions. Worked computation: Apply the binomial/nth-root argument to prove ultrametricity; compare Qp and Fp((t)), including residue characteristic and trivial valuation cases.

Literature already read: James S. Milne, Class Field Theory v4.03 (2020) — I.1.1 p.20 local reciprocity; III.1.2–1.5 pp.98–99 unit norms; III.3.1 p.107 fundamental-class construction

### 39. Completeness, maximality and valuation topology — `sec:valuation-topologies`

- **W-M004** (122/006,010; writer: middle). Valuation topology, ideal topology, finite DVR normalization and retroboundedness are related but referenced definitions must be recovered. Worked computation: For A=k[[t²,t³]] inside k[[t]], compute the conductor t²k[[t]] and the module generators1,t.
- **W-M005** (122/010; writer: middle). DVR linear compactness needs a completeness check under the usual definition; historical terminology remains to be verified. Worked computation: Use p-adic digits at factorial positions to build nested cosets in Z_(p) with no common rational point.
- **W-M006** (122/006,010; writer: middle). Completeness does not imply maximal completeness; pseudoconvergent sequences need not be Cauchy. Worked computation: Take exponents1−1/n in the rational-exponent series field: values increase toward1, a Hahn-series pseudolimit exists, but no series with support finite below each bound represents it.
- **W-M008** (122/004; writer: middle). Abstract field embeddings can have valuation scaling zero or positive; root extraction must exclude the residue characteristic. Worked computation: Compare the impossible square root of2 in Q2 with prime-to-p Hensel roots, then derive v(u(x))=e v(x).

Literature already read: The Stacks Project, Tags00IP and04GE — Krull intersection Lemma10.51.4 and simple-root Hensel Definition10.153.1; Franz-Viktor Kuhlmann, Approximation types (2022) — Section3.3 immediate approximation types; used to distinguish spherical completeness; Chernoff, Rasala and Waterhouse (1968) — p.233 definition of valuable/local-retrobounded field; classification quoted there from Bourbaki

Field decisions already recorded: arXiv2604.02561 — Send valuation-space topology lead to valuation-topology chapter; no theorem imported from metadata.

### 40. Purity and modules over a valuation ring — `sec:valuation-modules`

- **W-M007** (122/008; writer: middle). Purity and linear compactness solve simultaneous divisibility and support splitting/decomposition statements. Worked computation: Analyze the cosets of solutions to a y=x and explain why finite-intersection compatibility requires linear compactness; retain countable-rank hypotheses.

Literature already read: Irving Kaplansky, Modules over Dedekind rings and valuation rings (1952) — Section5 Lemma5, Theorems11–14 pp.336–340, and Lemma2 p.329: maximality, splitting and countable-rank decomposition

### 41. Algebraic and continuous duality over a discrete valuation ring — `sec:dvr-duality`

- **W-M010** (122/012,016; writer: middle). For a complete DVR, E=K/A is an injective cogenerator; algebraic duality exchanges specific finite-sum modules, orthogonals and noetherian/artinian behavior. Worked computation: Compute D(A)=E, D(E)=A, D(K)=K and the pairing on A/(π^h); distinguish the source's rank-one convention from ordinary rank.
- **W-M011** (122/016,014; writer: middle). Continuous characters separate points and extend from closed submodules; unrestricted transpose annihilator identities fail. Worked computation: For u:⊕Fp(discrete)→∏Fp(product), compute M′=∏Fp and im(u′)=⊕Fp; the sum of all finite-support coordinates has no continuous extension.

Literature already read: The Stacks Project, Section47.7 Tag08Z1 — Lemmas47.7.2,47.7.5–47.7.7 and Proposition47.7.8: injective hulls and Matlis duality; Irving Kaplansky, Modules over Dedekind rings and valuation rings (1952) — Theorems6–7 pp.334–335: divisible modules and their structure; Peter Schenzel, Notes on Matlis reflexive modules (2026) — Theorem2.5 pp.3–4: exact sequence from a reflexive module to its I-adic completion

Field decisions already recorded: Sadeqi, On the Matlis Reflexive Modules, arXiv2609.06297 — not in book; arXiv:2609.25167v1;doi:10.1090/proc/17974 — Include selected Theorem2.5 only

### 42. Nonarchimedean approximation by polynomials — `sec:nonarchimedean-approximation`

- **W-M009** (122/004; writer: middle). Polynomial separation leads to nonarchimedean Stone–Weierstrass under constants, point separation and compact total disconnectedness. Worked computation: Compute how1−x^((p−1)p^r) approaches the indicator of pZp uniformly on Zp.

Literature already read: P.R. Chernoff, R.A. Rasala and W.C. Waterhouse, The Stone–Weierstrass theorem for valuable fields (1968) — Valued-field Lemmas1–3 and Proposition1 pp.233–236: bounded polynomial separator and density

### 43. Integrating over a local field — `sec:nonarchimedean-integration`

- **W-M012** (46/050; writer: middle). Compact-open cosets define p-adic Haar integration and continuous compact-support approximation. Worked computation: Compute μ(p^nZp)=p^−n and integral of abs(x)p over Zp=p/(p+1); show a finite-valued approximant need not equal its infinite-valued target.

Literature already read: Bürgisser, Kulkarni, and Lerario (2026), Nonarchimedean integral geometry — Normalized Haar measure, closed residue-counting formula, and radial moment Proposition 2.1.3; Borel-set extension of equation 2.1.5 is false

Field decisions already recorded: Bürgisser–Kulkarni–Lerario, Nonarchimedean integral geometry, doi10.1007/s00029-025-01120-y — not used as theorem

### 44. Ramification groups and conductors — `sec:ramification`

- **RD24** (33:107,109,111,119; writer: documents). Relative multiplicity is an intrinsic Hilbert–Samuel ratio; its finite-flat-dimension Tor formula needs equal dimensions or an explicit ambient-degree convention. Worked computation: Compute flat fibre length, the nonflat Euler correction2−1=1 for R[epsilon]/(epsilon²,t epsilon), and the dimension-drop test k[[t]]→k with ratio1 but Euler0.
- **RD25** (33:101,103,105,113,115,117,121; writer: documents). The localized diagonal and an unramified transporter organize ramification, transitivity, inseparable residue degree and inertia. Worked computation: Localize S⊗_R S at the diagonal, prove invariance under unramified change, and in a normal Galois case count generic components to obtain r(S/R)=|I|.
- **RD26** (33:143,141; writer: documents). A generator of a finite cyclic quotient can be lifted to a generator, a small arithmetic input to the surrounding tame discussion. Worked computation: Choose an exponent in the prescribed residue class modulo the quotient order while avoiding each prime dividing the larger order.

Literature already read: The Stacks Project Authors. (2026). Algebraic multiplicities, Tag0AZU. — Definition43.15.1 and Lemmas43.15.2–3: intrinsic versus ambient-degree multiplicity, exact-sequence and generic-component additivity. Full displayed proofs read; Theorem43.15.5 also read but not restated.; The Stacks Project Authors. (2026). Henselian local rings, Tags04GE/04GH. — Lemma10.153.3, finite-factor equivalence and proof1→8→10; complete Lemma10.153.4: finite algebra over a henselian ring is a product of finite local factors.; The Stacks Project Authors. (2026). Permanence of properties under henselization, Tag07QL. — Lemmas15.46.1,3,6,7: flatness, maximal-ideal extension, Noetherianity, normality and dimension. Complete displayed proofs1–7 read; used to explain the missing transporter construction.; The Stacks Project Authors. (2026). Group actions and integral closure, Tags0BST/0BSU. — Lemmas58.12.4–5: inertial fixed algebra is étale at the selected point, or its localization is ind-étale. Full idempotent refinement, group-permuted factors and invariant-ring argument read.; The Stacks Project Authors. (2026). Extensions of discrete valuation rings, Tag0EXQ. — Definition15.113.1, Lemmas15.113.2–4 and Remark15.113.6: valuation index, residue degree and sum e_i f_i. Complete section read, including the unramified permanence proofs.; The Stacks Project Authors. (2026). Galois extensions and ramification, Tag09E3. — Lemmas15.114.2,4,5,9,11: decomposition/inertia orders, tangent character, wild p-group, inertial fixed ring and tower power maps. Complete section and all displayed proofs read.

Field decisions already recorded: arXiv:2506.21764; Gupta, On Tor-vanishing of local rings — not used; DOI10.1007/s40687-026-00620-3; Machines learn number fields, but how? Galois groups — not used; arXiv:math/0201071; Zhukov on wild ramification jumps and jets — not used; The Stacks Project, Tags0AZU,04GE/04GH,07QL,0BST/0BSU,0EXQ,09E3 — Included; Auslander, M., & Rim, D. S. (1963). Ramification index and multiplicity. Illinois Journal of Mathematics,7,566–581. DOI10.1215/ijm/1255645095 — Not relied on and not used to attribute the unidentified Camp typescript; Cote33 supplied ramification typescript, Proposition3.2 on scans111–109 — Included with equal-dimension hypothesis or explicit ambient-degree convention

### 45. Quadratic algebras and their involutions — `sec:quadratic-algebras`

- **W-EARLY-38** (57/295,312; writer: early). How a quadratic algebra packages norm, projective units and a rational composition law, with careful scalar extension of bilinear or sesquilinear forms. Worked computation: In K[S]/(S²−δ), compute N(ξ+ηS)=ξ²−δη² and τ⋆τ′=(τ+τ′)/(1+δττ′); track the identity and the characteristic-two exceptions in the order-dividing-two criterion.

### 46. Separability and field-theoretic constructions — `sec:field-theory-excerpts`

- **W-EARLY-40** (57/299,301,303; writer: early). How p-bases and derivations describe exponent-one inseparability, while fixed-field and algebraic-closure arguments depend on normalized rational functions and linear disjointness. Worked computation: For Fp(u,v) over Fp(u^p,v^p) compute the p-basis and Ω basis; normalize a fixed rational function to a monic denominator and explain why cX/c defeats an unnormalized coefficient argument.

## Sheaves, bundles and local geometric constructions

### 47. Sheaf operations and their stalks — `sec:sheaves`

- **RD11** (33:057,059,061,067,069,071,073; writer: documents). Exact reflection preserves abelian structure and AB5, and free representables transfer generators to suitable functor categories, yielding enough injectives. Worked computation: Construct the generator as a sum of representable-valued copies of a base generator and track kernels, reflected cokernels, and coimage/image through the reflector.
- **RD12** (33:059,067; writer: documents). The draft’s smallness means injectivity of a filtered-Hom comparison and is weaker than finite presentation; projectivity supplies the missing surjectivity. Worked computation: Factor a map through a directed union and then lift across an epimorphism to explain exactly which step needs projectivity.
- **RD13** (33:039,041,043,045,051,053,055,063,065; writer: documents). Matching-family sheaves, stalks and the product-of-stalks construction lead to an exact sheafification reflector under the stated categorical conditions. Worked computation: Build P(F)(U)=product F_x, verify coordinatewise gluing and use small generators to turn equality of germs into local equality of sections.
- **RD14** (33:043,051; writer: documents). The claimed full-faithfulness formula for product-of-stalks sheaves is false; the correct adjunction involves the stalk of PF. Worked computation: On the Sierpinski space, the sheaf A⊕B→B admits matrices [[a,b],[0,d]]; a nonzero b gives the missing off-diagonal endomorphism. This is a rechecked prior correction.

Literature already read: Mitchell, B. (1965). Theory of categories. Academic Press. — PropositionV.5.3 pp130–131: kernel-preserving reflection yields an abelian AB5 category. ChapterX pp245–258: matching equalizer, product of stalks, intersection/pullback reflector, stalk invariance, separated-presheaf lemmas6.1–6.2, exactness6.3, correct adjunction7.1, injectives7.2–7.3. All these proof portions read in full.; Grothendieck, A. (1957). Sur quelques points d’algèbre homologique. Tôhoku Mathematical Journal,9(2),119–183. DOI10.2748/tmj/1178244839. — Theorem1.10.1 with full Baer-type Lemma1 and transfinite pushout proof pp135–137; Propositions3.1.1–2 pp155–156: sheaf categories and product of stalkwise injectives.; Kleisli, H., & Wu, Y. C. (1964). On injective sheaves. Canadian Mathematical Bulletin,7(3),415–423. DOI10.4153/CMB-1964-040-4. — Complete paper: injective structures and adjoint transfer pp416–419; point-supported right adjoint and enough injective abelian sheaves pp420–421; module sheaves and generalized coefficient categories pp421–423.

Field decisions already recorded: arXiv:2612.00461v1; Lin–Zhu, Eilenberg-Watts theorem for abelian categories — selected for further primary proof reading; not yet mathematical reliance; arXiv:2508.00670; Martini–Parra–Saorín–Virili, Locally finitely presented Grothendieck categories with a flat generator — not used; arXiv:2605.23060; Reflections and sheafifications in algebraic and topological categories — not used; Mitchell1965 Theory of Categories — Included; Grothendieck1957 Tôhoku — Included; Kleisli–Wu1964 — Included; Gray1962 Category-valued sheaves; Gray1965 Sheaves with values in a category — Bibliographic leads only, not cited as proof sources or as confirmed authorship of the typescript

### 48. Softness, fineness and extension by zero — `sec:topological-sheaves`

- **W-M019** (45/046,048;101/010; writer: middle). Normal shrinking and partitions of unity relate soft coefficient rings, fine sheaves and extension of sections. Worked computation: Construct a smooth cutoff equal to1 near a closed set and track the support condition needed to extend a section by zero.

Literature already read: Bauer (2019), Characteristic classes in topology, geometry, and algebra — Soft ring modules are soft and fine; historical endomorphism formulation

### 49. Étale neighborhoods and locally constant objects — `sec:etale-topology`

- **RD15** (33:151,153,159,161,163; writer: documents). A site presents a topos, and extension from the small to the big Zariski site is a fully faithful left-exact construction with restriction as right adjoint. Worked computation: Compute the Kan-extension colimit on an open U using its final identity object, and explain precisely what the draft’s Jacobson-space condition yields on closed points.
- **RD16** (33:145,147,149; writer: documents). Étale spaces connect sheaves and local isomorphisms; the étale site supplies arithmetic information absent from the Zariski site of a field. Worked computation: A field’s Zariski topos is trivial while finite étale extensions record its absolute Galois action; dual numbers refute a criterion using only residue-field separability.

Literature already read: The Stacks Project Authors. (2026). Quotients, classifying stacks, and quasi-coherent cohomology. — Tags06PH (Lemma80.11.7),06PL (Lemma97.18.3),06FI (Theorem97.17.2),03P2 (Theorem59.22.4), exact statements and proofs.; The Stacks Project Authors. (2026). Small and big Zariski sites. — Lemmas34.3.13–14 Tags020Y–020Z and Lemma7.21.8 Tag00XU: continuous/cocontinuous inclusion, adjoint retraction, left exact fully faithful extension. All displayed proofs read.; The Stacks Project Authors. (2026). Cohomology and retractions of topoi. — Lemma21.7.2 Tag03YU complete proof: exact left adjoint makes restriction preserve injectives, hence cohomology comparison. Also full59.20 Tag03X7 read.; The Stacks Project Authors. (2026). Etale morphisms. — FullSection29.37 Tag02GH read, especially7–8 fiberclassification/flatfibrecriterion and15local-ringcriterion. Standard etale presentation and its derivative criterion used.; The Stacks Project Authors. (2026). Formally etale morphisms. — FullSection37.8 Tag02HF1–10 and Lemma10.150.3 Tag00UR: square-zero lifting, conormal criterion, finite presentation formal-etale equivalence. Newton correction independently expanded.; The Stacks Project Authors. (2026). Etale algebras and fiber criteria. — Lemmas10.143.4 Tag00U3 and10.143.7 Tag00U6, complete proofs: finite products of separable fields and flat/local-fiber criterion.; The Stacks Project Authors. (2026). Universally injective etale morphisms. — Theorem41.14.1 Tag025G, Lemma41.7.1 Tag05VH andLemma35.25.1 Tag06NC, complete displayed proofs: open diagonal plus universal injectivity implies monomorphism; etale monomorphism is open immersion via flat descent.; The Stacks Project Authors. (2026). Schemes etale over a point. — FullSection58.2 Tag04JI: orbitG/H corresponds to Spec((ks)^H), arbitrary etale schemes are disjoint unions; Galois action continuous.; The Stacks Project Authors. (2026). Cohomology of a field. — Lemma59.56.3 Tag03QT,59.56.5 Tag04JM,59.59.1 Tag04JQ,59.59.2 Tag03QU, full displayed proofs: stalk equivalence, invariants, abelian equivalence and derived continuousGaloiscohomology.

Field decisions already recorded: arXiv:2606.23906; Étale fundamental groups—a geometric and topological approach — not used; StacksProject Zariski/etale comparison and field cohomology — Included; Roos IHES1963–1964 ExposeVII complete original beyond supplied leaves — Surviving constructions included; missing axiomatic characterization carried as attributed announcement only; arXiv2606.23906 etale fundamental group exposition — Excluded as a replacement for classical primary comparison sources

### 50. Points as fiber functors — `sec:topos-points`

- **W-M023** (48/006,004; writer: middle). Étale points and fiber functors arise from filtered neighborhoods and strict localizations. Worked computation: Compute a stalk as the filtered colimit of étale neighborhoods and explain where finite presentation permits a Hom limit/colimit interchange.

Literature already read: Stacks Project, Tags 03PN, 03PT, 04HU, 04HX, 01ZC — Étale stalks, every topos point geometric, strict henselization, and finite-presentation Hom limit theorem

Field decisions already recorded: De Vos, arXiv2606.23906 — not in book; van Dobben de Bruyn–Wolf exodromy minicourse announcement, MPIM15036 — not used as theorem

### 51. Comparison in degree zero — `sec:cohomological-comparison`

- **W-M024** (46/037,035; writer: middle). Degree-zero sheaf comparison can be reduced through geometric stalks, embeddings and equalizers; missing formulas cannot be guessed. Worked computation: Show that F→G is the equalizer of G⇉G amalgamated over F with G, correcting the printed coequalizer terminology.

Literature already read: Stacks Project, Tag 03PN — Geometric stalks preserve the required operations and detect isomorphisms

### 52. Exact sequences, tensors and derived obstructions — `sec:homological-algebra`

- **RD17** (36:049,051; writer: documents). Derived functors of sheaf inclusion, Čech matching and sheafification fit into a spectral sequence; left exactness must not be reversed. Worked computation: Use exact sheafification adjoint to inclusion to preserve injectives, identify R^qi on slice sections and derive the Grothendieck spectral sequence with its actual hypotheses.
- **RD40** (91:127; writer: documents). An invertible chain map null-homotopic by T=dρ+ρd contracts a complex, but the missing Lie-cohomology hypotheses are needed to prove invertibility. Worked computation: Set h=T^−1ρ and compute dh+hd=1; the trivial module’s H0 blocks any unrestricted vanishing claim.

Literature already read: The Stacks Project Authors. (2026). Cech cohomology and cohomology. — Section21.10 Tag03AV, all1–9 read: inclusion preservesinjectives, localcohomologyRqi, doublecomplexcomparison, spectral sequence and acyclic-covercriterion.; The Stacks Project Authors. (2026). Cech cohomology as a functor on presheaves. — Section21.9 Tag03AO, all1–6 read: exact complex functor, free presheaf nerve resolution, insertion contraction and injective acyclicity.; The Stacks Project Authors. (2026). Sheafification. — Section7.10 Tag00W1,1–16 read; Theorem10 andProp12 give plus-plus/reflection, Lemma15finiteleft exactness.; The Stacks Project Authors. (2026). Composition of right derived functors. — Lemmas13.22.1–2 Tag015L full proofs, including exact acyclicity condition and bounded-below spectral sequence.; The Stacks Project Authors. (2026). Cartan–Eilenberg resolutions. — Lemmas13.21.2–3 Tags015I–015J full proofs: resolve cycles/boundaries/cohomology compatibly, split horizontal differential after resolving, two total-complex spectral sequences.; The Stacks Project Authors. (2026). Affine quasicoherent cohomology. — Lemmas30.2.1–2 Tags01X9/01XB plus20.11.9 Tag01EW and20.11.7 Tag01EU fullproofs: localize Cechcomplex, insert invertible index, then cofinalbasis and dimension shifting.; Neeb, K.-H. (2024). Differential topology of fiber bundles. Lecture notes,22January2024. — Section3.1 pp27–32 complete, especially CartanformulaLemma3.1.7pp30–31, commutationLemma3.1.9p31, d²=0Proposition3.1.10p32 and trivialcohomologyaction3.1.11.

Field decisions already recorded: arXiv:2611.21212; Brahic, Explicit cohomological transfer for Morita equivalent Lie groupoids — not used; Transferring algebra structures on complexes; DOI10.1007/s40062-024-00356-3 — not used; Operations on de Rham cohomology and Poisson/Jacobi structures; DOI10.1007/s00029-025-01087-w — not used; StacksProject derived functor/Cech/affine cohomology proof families — Included; Neeb2024 DifferentialTopologyofFiberBundles — Included; T.F. abbreviated source on36/049 — Not used as an identified proof source

### 53. Divisibility and injectivity over a PID — `sec:injective-modules`

- **W-M039** (46/048; writer: middle). Divisibility over a PID is equivalent to injectivity and supplies exactness of Hom. Worked computation: Extend a map from (a) by choosing y with ay=m; contrast Q/Z with the nonextendable map nZ→Z sending n to1.

Literature already read: Stacks Project, Tag 0AVF — Baer ideal-extension criterion

Field decisions already recorded: Hamdi–Kim, doi10.21136/CMJ.2026.0126-26 — not in book

### 54. Inverse limits and their derived obstruction — `sec:derived-limits`

- **W-EARLY-39** (57/296; writer: early). How a derived inverse-limit spectral sequence relates Ext of a filtered colimit to the Ext groups of its terms, subject to the missing vanishing hypotheses. Worked computation: For a tower of finite modules compute the lim and lim¹ terms in the edge sequence; identify the additional grade assumptions needed before an asserted vanishing follows.

### 55. Modules with topology — `sec:topological-modules`

- **W-EARLY-32** (57/165; writer: early). How a continuous module structure extends to a completion and why separation must be imposed before uniqueness is claimed. Worked computation: Complete a module with a nontrivial closure of zero, first quotienting by that closure, and verify the extended scalar action on Cauchy representatives.

### 56. Transversality, tangent spaces and orbits — `sec:manifolds`

- **W-M030** (8/057,055,053; writer: middle). Transverse fiber products, tangent equalizers, group actions and weakening differentiability need topology and regularity hypotheses. Worked computation: Calculate the tangent space of a transverse fiber product and separate an immersed orbit from a globally embedded one.

Literature already read: Conrad, Submersions and transverse intersections — Submersion fibers and tangent kernels; independent fiber-product derivation; Meinrenken (2003), Group actions on manifolds — Proper action orbits are closed embedded; constant-rank orbit proof

### 57. Operations on vector bundles — `sec:vector-bundles`

- **W-M031** (8/051,049; writer: middle). Tensor, Hom, symmetric and exterior operations on bundles follow from compatible local frames and sheaf constructions. Worked computation: Write a change-of-frame matrix for Hom(E,F) and compare it with tensoring the dual frame of E and the frame of F.

Literature already read: The Stacks Project Authors. (2026). The Stacks Project, Tags 00DM and 01CF. — §10.13 definitions and Lemma 10.13.1 (basis construction; general proof omitted there); §17.21 definitions, stalk and local-freeness assertions. Contraction itself is checked directly from the manuscript coproduct.; Conrad, Maps of vector bundles and O-modules — Full faithfulness of the section-sheaf functor by local frames and gluing

### 58. Principal bundles and associated bundles — `sec:associated-bundles`

- **W-EARLY-33** (57/223,225; writer: early). How transition functions transport additional structure and how associated constructions compose functorially. Worked computation: Use a principal GL_n bundle and its exterior-power representation to compute associated transition matrices and the composition of two structure-preserving functors.

### 59. Jets, principal parts and composition — `sec:jets`

- **W-M032** (8/047,045,043; writer: middle). Contact classes give jets, truncated polynomials, composition and coordinate actions; origin-preserving jets omit the constant coefficient. Worked computation: Compute dimension q(binomial(p+k,p)−1), contrast k=0 with k≥1 invertibility, and type-check the action b c a^−1.
- **W-M033** (8/041,039,037,035; writer: middle). Section and relative jets have symmetric-power kernels, principal-parts scalar structure and base change; iterated jets have characteristic restrictions. Worked computation: Use t^p in characteristic p to show an iterated low-order jet can vanish while the p-jet does not; compute the relative-jet rank m binomial(d+k,d).

Literature already read: The Stacks Project Authors. (2026). The Stacks Project, Tags 00RM and 00TV. — Lemmas 10.131.3, 10.131.7–14 for differentials; Lemma 10.140.5 and proof for regularity versus smoothness under separable residue fields.; Casselman (2020), Variations on a theorem of Émile Borel — Borel realization by scaled cutoffs; finite and infinite jets distinguished; Vojta (2007), Jets via Hasse–Schmidt derivations — Distinction between function principal parts and arc-jet functor; Hasse–Schmidt product identity and base change

Field decisions already recorded: The splitting type of jet bundles on the projective line, arXiv2611.08979 — not used as theorem; Cadorel, arXiv2604.19207 — not used as theorem; Saunders, The Geometry of Jet Bundles, second edition, Cambridge — not used as theorem

### 60. Coefficient-prefix ideals and a last nonzero jet — `sec:local-jets`

- **W-M034** (98/023,021,019; writer: middle). Coefficient-prefix ideals and decreasing kernels extract a unique last nonzero member of a finite-dimensional linear system. Worked computation: For the basis1,t, compute the coefficient matrix and show why equations through s−1 leave a line whereas equations through s kill it.

### 61. Differentiation in geometric constructions — `sec:differentiation`

- **W-EARLY-37** (57/261; writer: early). How strict differentiability strengthens pointwise differentiation sufficiently for an inverse-function theorem over a complete valued field. Worked computation: Compute the uniform difference-quotient estimate for a polynomial near a point with invertible derivative and explain the contraction argument behind the local inverse.

### 62. Orientation data and local systems — `sec:orientation-theory`

- **W-EARLY-46** (93/028–030; writer: early). How a sheaf, point normalization and boundary signs axiomatize orientation, and how the embedding monoid and stable homeomorphisms enter the announced classification. Worked computation: Cut oriented R^m by x_m=0 and compute opposite boundary orientations; explain how a two-point Π(m)-set becomes the orientation covering, with the historical dimension-four qualification.

### 63. Boundary and tensor-product signs — `sec:orientation`

- **W-M040** (68/050,052,054,056; writer: middle). Orientation torsors, Stokes boundary signs and graded determinants fit into one sign calculus. Worked computation: Exchange oriented p- and q-dimensional factors to calculate (−1)^(pq), then move the boundary normal from first to last to obtain (−1)^q.

Literature already read: Stacks Project, Tag0FJ9 — Determinant of a short exact sequence; independence of lifts; block-exchange sign

### 64. Linear systems, pencils and base loci — `sec:linear-systems`

- **W-EARLY-35** (57/236,242,244,265–273; writer: early). How divisors define spaces of rational functions, how finite-dimensionality follows by restriction to prime divisors, and how fixed components differ from base points. Worked computation: On P² compute the system generated by X and Y: it has no fixed divisorial component but has the base point [0:0:1]; compare complete and subsystem maps and the source's very-ample convention.
- **W-EARLY-36** (57/263; writer: early). Why the positive genus in the pencil statement belongs to its parameter curve and how a map to that curve's Jacobian removes an apparent indeterminacy. Worked computation: Contrast a map to a positive-genus parameter curve with a plane pencil whose general fibers are elliptic but whose parameter curve is P¹ and which has base points.

### 65. Common local rings and separatedness — `sec:birational-models`

- **W-M018** (45/041,039; writer: middle). Local subrings of a common function field and common domination detect separatedness of integral preschemes. Worked computation: Glue two copies of A1 along their punctured lines and exhibit two centers for the same valuation/local domination.

Literature already read: Stacks Project, Tags01KH and01RR — Affine diagonal criterion; rational functions and separation of local subrings

### 66. Compactification fragments and their hypotheses — `sec:compactification-excerpts`

- **W-EARLY-30** (57/090,095; writer: early). How a boundary modification of a modular variety is compared with a blowup, and how a genus-two theta boundary produces a rational quotient curve. Worked computation: For an elliptic curve compute the degree-two quotient by inversion as P¹ and its conic embedding; use the resulting fiber to distinguish a modification from the asserted blowup.

### 67. Surface calculations and their geometric scope — `sec:surface-excerpts`

- **W-EARLY-31** (57/148,150,152,156; writer: early). How maximal algebraic dimension of a compact analytic surface leads through a meromorphic function field, point blowups and intersection estimates toward a projective model. Worked computation: Track a generically finite map of degree m through the Riemann–Roch asymptotic inequality m·a h²≤a h², forcing m=1, and explain the role of exceptional curves.

### 68. Divisors, translation and the dual abelian variety — `sec:abelian-varieties`

- **W-M051** (98/017,025; writer: middle). Divisor translation kernels lead toward quotient abelian varieties, duality and projectivity, but several theorems are announced rather than proved. Worked computation: For a divisor X compute the map a↦class(X_a−X) and explain the role of a finite kernel and an ample multiple.
- **W-M052** (98/015; writer: middle). Seesaw and primitive addition characterize Pic0 behavior; general line bundles obey different multiplication formulas. Worked computation: On an elliptic curve compare [n]*L=L^n for L in Pic0 with degree([n]*L)=n² for a degree-one bundle.

Literature already read: Milne, Abelian varieties (1986), corrected2022 version — Seesaw; primitive translation-invariant bundles; projectivity; precise scope of finite-kernel ampleness criterion; Stacks Project, Tags0BF4 and0BF9 — Cube theorem proof structure; quadratic pullback recurrence and multiplication degree

Field decisions already recorded: Ordinary abelian varieties: isogeny graphs and polarizations, arXiv2601.20979 — not in book; Lane, Twisted Derived Equivalences Between Abelian Varieties, arXiv2601.16871 — not in book; Hexagon2611.01067v3, Voisin splitting and integral Picard inverses — not in this unit

## Groups, quotients and invariant theory

### 69. Group constructions and extensions — `sec:groups`

- **RD32** (35:005; writer: documents). A rigidified bitorsor needs a central identity-fiber trivialization, and the cancelled extension-to-bitorsor draft does not supply the missing boundary formula. Worked computation: For the trivial nonabelian bitorsor, allowable rigidifications form the center Z(G), whereas in the abelian case every element is central.
- **RD33** (36:038;91:083; writer: documents). Nilpotent and formal exponentials turn derivations into automorphisms in characteristic zero; formal T-adic convergence removes nilpotence but not denominator restrictions. Worked computation: For [h,e]=e compute exp(t ad e)h=h−te; in characteristic p, d/dx on k[x]/(x^p) shows that the naive truncated exponential can violate multiplication.
- **RD34** (91:085,129; writer: documents). Commutator polarization yields restricted Lie identities, the restricted PBW basis and the criterion for a derivation to respect the p-operation. Worked computation: Derive (ad x)^p=ad(x^p) from L_x−R_x, then compare k[x]/x^p with k[x]/(x^p−x) for two p-operations on the same one-dimensional abelian Lie algebra.
- **RD35** (91:092,090; writer: documents). Invariant multiplication tensors make Jordan decomposition of derivations a functorial tensor statement over a perfect field. Worked computation: Diagonalize the semisimple part after field extension, sum commuting nilpotent factor actions, and apply uniqueness to the multiplication tensor.
- **RD52** (36:057,059; writer: documents). Free geometric quotients become torsors under flatness and the stated group hypotheses; relation isomorphisms and quotient assumptions are separate. Worked computation: Show G_m acting on A^(n+1) minus the origin gives the standard torsor over Pn, and identify where the draft’s unfinished generalization would need flatness.

Literature already read: Flatness and torsor descent in Grothendieck’s quotient questions. (2026, November30). Hexagon2611.01478v1. Contributor Floris Alderliefste; AI-authored by GPT-6 Astra. — TheoremsA–D pp.2–3, proofs pp.5–9; Lemma3.1 sheaf-torsor equivalence, finite nonflat Hopf example3.2; classical bundle-stack propositions7.1–7.2 distinguished from main reliance.; The Stacks Project Authors. (2026). Quotients, classifying stacks, and quasi-coherent cohomology. — Tags06PH (Lemma80.11.7),06PL (Lemma97.18.3),06FI (Theorem97.17.2),03P2 (Theorem59.22.4), exact statements and proofs.; Milne, J. S. (2013). Lie algebras, algebraic groups, and Lie groups. Version2.00. — Propositions1.22–1.24 pp20–21 Jordan decomposition over perfect fields; sections6.18–6.25 pp61–64 exponentials and Levi–Malcev proof.; Etingof, P. (2020). The Poincare–Birkhoff–Witt theorem. MIT18.745 Lecture13. — Theorems13.1–13.2 and full Lemma13.11 proof, pp74–77: ordered normal forms and Jacobi overlap.; The Stacks Project Authors. (2026). Free actions of flat group algebraic spaces. — Lemma80.11.7 Tag06PH: quotient algebraic space and fppf torsor for a free flat locally finitely presented group action.; The Stacks Project Authors. (2026). Cohomology of quasi-coherent sheaves. — Theorem59.22.4 Tag03P2, affine case: faithful-flat Amitsur exactness and Cech spectral sequence imply additive H1 vanishing.

Field decisions already recorded: Hexagon2611.01478v1 — in book for TheoremsA–D at precise scope; bundle-stack propositions placed as classical context elsewhere; Schröer, Rigidified torsor cocycles — not used; arXiv:2601.07168; Spice–Tsai, Jordan decompositions in Lie algebras and their duals — not used; Elliptic domains in Lie groups; DOI10.1007/s00031-026-09952-4 — not used; On the Jung–van der Kulk decomposition into Pascal-finite factors; DOI10.1007/s13163-026-00611-6 — not used; Milne2013 LieAlgebrasAlgebraicGroupsLieGroups — Included; Etingof2020 MIT18.745Lecture13 — Included; StacksProject06PH and03P2 — Included; Hexagon2611.01478v1 TheoremsB–D — Included

### 70. Representations and tensor reciprocity — `sec:representations`

- **RD36** (91:090; writer: documents). Tensor-dual adjunction gives an embedding on one side and a quotient on the other; replacing the quotient by a submodule needs semisimplicity. Worked computation: Use the two-dimensional nonsplit representation of [h,e]=e with h=diag(1,0),e=E12 to refute the printed reciprocity. This is a rechecked prior correction.
- **RD37** (91:090,088; writer: documents). Tensor powers of the standard representation separate nonzero elements of U(sl(V)) in characteristic zero. Worked computation: Modulo tensors with an identity factor, the degree-s part acts as s! times its top symmetric tensor; sl(V) intersect K1=0 ensures detection.
- **RD38** (91:088; writer: documents). Invariant pairings convert covariant tensors to contravariant tensors using the actual dual basis; adjoint-invariant functionals on U(g) are trace functionals. Worked computation: Rescale a one-dimensional basis to refute the printed two-prime pairing condition, then cyclically move Lie generators to derive f(uv)=f(vu).
- **RD58** (58:063; writer: documents). Brauer–Witt-style induction reduces representation realizability to special subgroups, with signed integer coefficients and missing preceding hypotheses retained. Worked computation: Explain q-hyperelementary groups and why an integral induced-character relation can have negative coefficients; do not identify a split algebra condition with a single center field without proof.

Literature already read: Milne, J. S. (2013). Lie algebras, algebraic groups, and Lie groups. — Proposition5.17 p51 invariant Casimir; Theorem5.20(b) pp52–53 complete reducibility proof.; Fontaine, J.-M. (1971). Sur la decomposition des algebres de groupes. Annales scientifiques ENS4(1),121–180. — Section2.2 p142 decomposed means matrix algebras over commutative centers; Proposition2.1 p144 Schur-index divisibility criterion.; Serre, J.-P. (1956). Le theoreme de Brauer sur les caracteres. Seminaire Bourbaki3, expose111,107–113 (February1955). — Theorems3–5 pp111–112 integral induction and cyclotomic splitting; positivity argument for an honest character in a virtual representation lattice.; Swan, R. G. (1960). Induced representations and projective modules. Annals of Mathematics71(3),552–578. — Theorem4.1(c), rational hyperelementary induction; Proposition4.1 and Lemmas4.2–4.5 rational generator classes, extensions and congruence proof.

Field decisions already recorded: arXiv:2609.23522; Jiang–Kang–Lü, Universal enveloping algebras of Hom-Lie algebras with alpha-derivations — not used; Algebraic metacomplexity and representation theory; DOI10.4230/LIPIcs.CCC.2025.26 — not used; Etingof, Koszul duality and the PBW theorem in symmetric tensor categories in positive characteristic; DOI10.1016/j.aim.2017.06.014 — not used; Bakshi–Jyoti, A computational approach to Brauer Witt theorem using Shoda pair theory; DOI10.1016/j.jalgebra.2023.01.005; arXiv:2206.11483 — not used; Unger, An algorithm for computing Schur indices of characters — not used; A constructive Brauer–Witt theorem for certain solvable groups; DOI10.4153/CJM-1996-063-1 — not used; Milne2013LAG Casimir/Weyl portions — Included; Fontaine1971 group-algebra decomposition — Included; Serre1955 Bourbaki Brauer proof — Included; Swan1960 hyperelementary induction — Included

### 71. Formal group laws — `sec:formal-groups`

- **RD41** (33:009;91:141; writer: documents). A formal law determines its tangent Lie bracket by the antisymmetric quadratic term and its distributions by dualizing the coordinate coproduct. Worked computation: For matrix multiplication U+V+UV derive [U,V]; type the differential of a formal homomorphism at the identity before extending it to invariant fields.
- **RD42** (91:141,143,139; writer: documents). Matrix formal groups admit explicit invariant vector fields and orthogonal/symplectic local charts, with characteristic-sensitive parameter counts. Worked computation: Use the Cayley transform to obtain X^tR+RX=0 and n(n−1)/2 parameters; block symplectic matrices give n(2n+1), not 2n.
- **RD43** (91:139; writer: documents). A Lie algebra, even with its restricted p-operation, can miss higher-order noncommutativity in a characteristic-p formal group. Worked computation: The semidirect law (a,b)(a′,b′)=(aa′,b+a^p b′) has commuting invariant fields but a nonzero asymmetric term in degree p+1.

Literature already read: Etingof, P. (2024). Lie groups and Lie algebras I and II. MIT18.755. — Section49.2 printed266–270, Definitions49.7,Examples49.8 and49.10, quadratic Lie bracket and additive/multiplicative comparison.; Milne, J. S. (2013). Lie algebras, algebraic groups, and Lie groups. — Proposition3.13 pp124–125: invariant derivation and tangent vector inverse constructions via coproduct and counit.; Cartier, P. (1962). Groupes algebriques et groupes formels. Colloque Bruxelles,87–111. — Section10 pp100–102 continuous functions/distributions and convolution; Theorem3(a) pp104–105 enveloping-algebra comparison in characteristic zero.

Field decisions already recorded: Tyc, On F-integrable actions of restricted Lie algebras — not used; Bendel–Nakano–Pillen–Sobaje, Restricting rational modules to Frobenius kernels; DOI10.1016/j.jpaa.2026.108314 — not used; Etingof2024Lie formal-group chapter — Included; Cartier1962 algebraic and formal groups — Included; Milne2013 invariant derivations — Included

### 72. Topological groups and their representations — `sec:topological-groups`

- **RD53** (36:066,068,070,072; writer: documents). Vague limits of subgroup Haar measures, covolume bounds and compact generation control continuity and compact quotients. Worked computation: Use an L1 majorant in the limiting integral argument; increasing finite-rank subgroups of a direct sum of Z show compact generation cannot simply be dropped.
- **RD54** (36:066; writer: documents). Uniform discreteness gives compact families of counting measures and a local compactness statement for discrete subgroups, with a set-theoretic correction. Worked computation: For nested neighborhoods in R verify D_U1 intersect D_U2=D_(U1 union U2); the lattices aZ tending to R show counting measures need not converge with Chabauty subgroups.
- **RD55** (91:096,102,100,098; writer: documents). A homogeneous-space bijection needs an open orbit map, and inverse limits recover closure or completion rather than automatically the original group. Worked computation: The direct sum of F2 embeds densely but properly in its product through finite quotients; discrete R acting on usual R separates bijection from homeomorphism.

Literature already read: Chabauty, C. (1950). Limite d ensembles et geometrie des nombres. Bulletin SMF78,143–151. — Discrete-subgroup selection pp144–148; Theorem1 p148 explicitly assumes a common identity neighborhood and bounded covolume, with the original sigma-compact/unimodular/M hypotheses.; Gelander, T., & Levit, A. (2018). Local rigidity of uniform lattices. CMH93(4),781–827. — Definition2.7 p788 Chabauty topology; Propositions3.5–3.6 and Remark3.7 pp790–791 common compact coset-cover under compact generation.

Field decisions already recorded: Commentarii Mathematici Helvetici93(2018),781–827; Proposition11.4; https://ems.press/content/serial-article-files/43480 — cocompactness portion included; unqualified covolume claims excluded; On compact uniformly recurrent subgroups; DOI10.1017/S0013091525100783 — not used; Chabauty limits of open and almost connected subgroups of a locally compact group — not used; arXiv:2607.01411; Conner–Corson–Kent, Homomorphisms from topological groups to inverse limits — not used; Kramer–Murat García, Fibrations and coset spaces for locally compact groups; DOI10.1007/s00031-025-09903-5 — not used; Spaces of compact open subgroups and open morphisms; Cambridge Bulletin Australian Mathematical Society record7E746FB28CB482AFA7136851EAB77F78 — not used; Amenability and skew-amenability of actions of topological groups; https://ems.press/journals/ggd/articles/14300222 — not used; Chabauty1950 subgroup and lattice limits — Included; GelanderLevit2018 Definition2.7 andPropositions3.5–3.6 — Included; GelanderLevit2018 Proposition11.4,Lemma11.5,Remark11.6 — Excluded as unconditional inputs

### 73. Root systems, lattices and exceptional tables — `sec:root-systems`

- **RD01** (33:007,021,033,035;44:007; writer: documents). Positive Gram matrices restrict Coxeter diagrams, while length data and both Cartan integers recover crystallographic root systems; historical weight terminology must be translated by definitions. Worked computation: Project a simple root onto mutually orthogonal neighbors to obtain sum q_ij^2<1 and degree at most three; B2 shows why one Cartan integer is insufficient.
- **RD02** (33:017,019; writer: documents). Lattice norm shells realize root systems when reflection coefficients are integral; integrality, unimodularity and evenness have different divisibility conditions. Worked computation: Compute D_n duality and the half-vector extension; n=4 is integral but n=8 is even, explaining the E8 construction.
- **RD03** (33:013,015; writer: documents). A root-system table organizes concrete geometry, weights and Weyl invariants rather than a list of names. Worked computation: For A_l compute all e_i−e_j, the highest root and Coxeter number; handle A1’s coinciding endpoints separately.
- **RD04** (33:037,049,075,077; writer: documents). The E8 lattice yields its complete root count, highest-root coefficients, weight lattice, exponents and Weyl order. Worked computation: Enumerate 112 integer and 128 half-integer roots, multiply the Cartan matrix against the weight table, and obtain 240 roots and Weyl order 696729600.
- **RD05** (33:027,029,031; writer: documents). Orthogonal sections of E8 produce E7 and its weight denominator and reflection invariants. Worked computation: Split the 126 roots as 60+2+64 and compute highest-root height 17, Coxeter number 18 and Weyl order 2903040.
- **RD06** (33:023,025,027; writer: documents). A second orthogonal section produces E6; the root/weight quotient and exponent product detect transcription errors. Worked computation: Count 40+32 roots, obtain P/Q of order three and missing exponents 4,8 from their sum and product; correct the printed 12+1 factor.
- **RD07** (33:077,079; writer: documents). F4 illustrates duality exchanging long and short roots while preserving the type. Worked computation: Compute highest-root coefficients (2,3,4,2), h=12, P=Q and Weyl order 1152, explaining the metric normalization.

Literature already read: Dutour Sikirić, M. (2026). Minimal norm of regular vectors in the root lattice of a crystallographic root system (arXiv:2611.24745v2). — Theorem4 p.8, unique dominant minimizer rho+lambda; Theorems1–2 pp.3–7, classical formulas; Proposition1 pp.9–10, folding.; Stembridge, J. R. (1998). The partial order of dominant weights. Advances in Mathematics,136(2),340–364. DOI10.1006/aima.1998.1736. — Corollary1.4, Proposition1.12 and Corollary1.13, corrected author manuscript pp.4–7, with their full preceding proofs: each weight-lattice coset has least dominant weight, zero or minuscule.; Etingof, P. (2024). Lie groups and Lie algebras. — Sections21–23 pp112–128: root/weight lattices, chamber action, classification and explicit exceptional models; sections32.2–32.4 pp173–176: highest roots, height multiplicities, exponents and Coxeter numbers.; Chevalley, C. (1955). Invariants of finite groups generated by reflections. American Journal of Mathematics77(4),778–782. DOI10.2307/2372597. — TheoremsA–B and full proofs778–782: polynomial invariant ring, free coinvariant basis, Hilbert series and degree product equal group order.; Steinberg, R. (1960). Invariants of finite reflection groups. Canadian Journal of Mathematics12,616–618. DOI10.4153/CJM-1960-055-3. — Jacobian factorization lemma and regular-point/rank theorem, complete proof616–618.; Springer, T.A. (1974). Regular elements of finite reflection groups. Inventiones Mathematicae25,159–198. DOI10.1007/BF01390173. — Theorem4.2(v) p170 and its complete derivative/Jacobian argument relating regular eigenvalues and invariant degrees.

Field decisions already recorded: arXiv:2611.24745v2 — in book; Stembridge1998; DOI10.1006/aima.1998.1736 — in book as classical dependency; arXiv:2601.16326; Cortés Cruz, Weyl groups and the Kostant game — not used; arXiv:2609.04179; Standard representations of crystallographic Coxeter groups — not used; DOI10.1112/jlms.70379; Coxeter’s enumeration of Coxeter groups — not used as a proof source; DOI10.1007/s00025-025-02415-4; Reduced words for reflections in Weyl groups — not used; Etingof2024Lie root-system portions — Included; Chevalley1955Reflections — Included; Steinberg1960Invariants — Included; Springer1974Regular4.2(v) — Included

### 74. Walls, chambers and local finiteness — `sec:hyperplane-arrangements`

- **W-M035** (54/008; writer: middle). Local finiteness makes chamber crossings finite; a wall has two sides locally but may border many chambers globally. Worked computation: Use the two coordinate axes to distinguish the two chambers adjacent at a generic wall point from the four chambers near their intersection.

Field decisions already recorded: Poliakova, arXiv2608.14092 — not in book

### 75. Coxeter elements and source–sink moves — `sec:coxeter-groups`

- **W-M036** (46/046,044,042; writer: middle). Forests are bipartite, and source/sink flips plus commuting adjacent generators connect Coxeter orderings. Worked computation: Prove flip-connectivity by deleting a leaf, then compute the conjugate inverse3-cycles s1s2 and s2s1 in type A2.

Literature already read: Eriksson and Eriksson (2009), Conjugacy of Coxeter elements; arXiv1302.2842v1 — Forest flip connectivity and correspondence between legal rotations and conjugation

Field decisions already recorded: Kolesnik–Sanchez, Coxeter Tournaments, doi10.1007/s00026-026-00824-y — not in book; Dani–Naqvi–Soroko–Thomas, doi10.1007/s11856-026-2895-6 — not in book

### 76. Numerical stability and geometric invariant theory — `sec:git`

- **RD44** (36:053,055; writer: documents). A Reynolds projection uses complete reducibility and is linear over invariants, not multiplicative; historical reductive hypotheses need a characteristic check. Worked computation: Project k[x] to even polynomials for the sign action, and use the nonsplit characteristic-two SL2 module Sym² to show failure of exact invariants.
- **RD45** (34:204,206,210,208,202;11:032,028; writer: documents). Numerical linearization weights and invariant separation turn orbit-closure degeneration into the Hilbert–Mumford criterion. Worked computation: For G_m on P1 with weights 1 and −1 compute μ=|n| on xy≠0 and use the finite cover xy=a→D_+(xy) to compare cone and projective orbits.
- **RD46** (34:210,208,202;11:032,028; writer: documents). Valuative factorization detects degeneration and properness of the entire group action through one-parameter subgroups. Worked computation: Write φ=ψ1 λ(t) ψ2, reduce ψ2 to b2 and use unit constant coordinates to force active weights nonnegative or positive.
- **RD47** (11:030,026,024,022,020; writer: documents). One-parameter subgroups define parabolics and apartments, organizing numerical instability through root hemispheres. Worked computation: For SL2 with weights 1 and −1 compute the limit-defined upper-triangular parabolic; distinguish opposite cocharacter rays in the apartment argument.
- **RD48** (11:018,016,014,012; writer: documents). Normalized numerical instability becomes a rational polyhedral optimization problem, with boundedness and rational attainment under nonemptiness assumptions. Worked computation: On each finite weight cone minimize a piecewise-linear function divided by a rational quadratic norm, distinguishing this from an unqualified building-center theorem.
- **RD49** (11:010,008; writer: documents). A sufficiently large pullback polarization dominates bounded negative weights in a relatively ample line bundle. Worked computation: From a lower bound −K and stable-base margin ε derive positivity once n−n0>K/ε, making the quantifiers and constants explicit.
- **RD50** (11:006,004,049,047,045,043,039,037,035,041; writer: documents). Ordered projective configurations admit explicit PGL slices built from overlapping coordinate bases; the quotient can be nonseparated outside the stable locus. Worked computation: For two overlapping triples in P2 normalize five points to a two-parameter chart A² and compute the coordinate ratios from the determinants.
- **RD51** (11:058,056,054,052; writer: documents). The point-count stability inequality is equivalent to an interior condition in a determinant incidence cone, whose monomials construct invariant affine neighborhoods. Worked computation: Three distinct points in P1 give determinant-square sections; four points show the equality boundary and the stable cross-ratio quotient P1 minus three points.

Literature already read: Ramos-Cuevas, C. (2013). The Center Conjecture for thick spherical buildings. Geometriae Dedicata, 166(1), 349–407. — Theorem1.2 and Corollaries1.3–1.5, arXiv pp.2–3: convex subcomplex center alternative without H4 factors, hence for thick buildings; Proposition4.5 and Lemma4.6 pp.14–15; reductions Theorems5.26,5.28 pp.46–48.; Maithani, A. (2026). Splitting the difference: Computations of the Reynolds operator in classical invariant theory. Bulletin LMS58(1),e70175. — Theorem5.6 p7, Propositions6.2–6.4 pp8–9, algorithms6.2–6.3 pp9–10, Theorems7.1 and7.5 pp10–12 with AppendixB pp15–18; exact two-column SL2 formula and characteristic-zero field transfer.; Alper, J. (2014). Adequate moduli spaces and geometrically reductive group schemes. Algebraic Geometry1(4),489–531. — Theorem4.3.1 pp505–506, Theorem9.1.4 p520, Proposition9.7.8 p528: adequately affine algebraic spaces are affine; reductive torsor with affine total space has affine base.; Alper, J. (2023). Stacks and Moduli. Working draft23February2023. — Theorem6.6.15 p315 and Proposition6.7.48 pp365–366 Cartan decomposition; Theorem6.6.20 pp316–317 degeneration; Theorem6.6.23 pp317–318 Hilbert–Mumford proof, with finite stabilizer hypothesis kept explicit.; Mumford, D., & Fogarty, J. (1982). Geometric Invariant Theory. Second edition, Springer. — Amplification1.8 pp35–36 compatible projective embedding, Proposition1.18 pp44–45 quasiaffine pullback, Proposition2.18 pp65–66 relative stable twisting; supplied Chapter2–3 typescripts support numerical and determinant constructions.

Field decisions already recorded: Ramos-Cuevas2013; arXiv:0909.2761v2 — included as published classical scope and proof architecture; arXiv:2609.05942; Hamilton–Hoskins–Jackson, Relative Geometric Invariant Theory: Reductive and Non-reductive — not used at present proof-reading scope; Maithani, Splitting the difference: Computations of the Reynolds operator in classical invariant theory; DOI10.1112/blms.70175 — included: exact classical-group algorithm and two-column SL2 formula; Gallardo–Martinez Garcia–Moon–Swinarski, Computation of GIT quotients of semisimple groups; DOI10.1090/mcom/4152 — not used; arXiv:2601.15421; Fink–Nabijou–Silversmith, Counting point configurations in projective space — not used; arXiv:2610.23228; Weighted configurations and nonexistence of arithmetic ball-quotient compactifications — not used; HMSV, Invariants of ordered points on the projective line; author PDF https://www.math.umd.edu/~millson/papers/hmsvfinalversion.pdf — not used at present proof-reading scope; Maithani2026; DOI10.1112/blms.70175; arXiv2412.18841v2 — Included; Alper2014Adequate; DOI10.14231/AG-2014-022 — Included; AlperModuli2023; working draft23February2023 — Included for classical proof exposition; MumfordFogarty1982GIT — Included

### 77. Categorical and geometric quotients — `sec:quotients`

- **W-M045** (100/006,008,010,024,028,032; writer: middle). Categorical/geometric quotients, invariant sheaves, flat base change and fpqc descent require scheme-theoretic hypotheses. Worked computation: Follow the affine-gluing construction U_i=Y minus image of the excluded part, and distinguish a stabilizer scheme from a set of fixed points.
- **W-M046** (100/014,016; writer: middle). A geometric quotient with trivial stabilizers can have a nonproper action; closed relation image does not mean proper relation morphism. Worked computation: Use the binary linear/quartic SL2 example and the escaping matrices with entries λ and λ^−1 to compute the limiting pair.

Anchored results: `E:OBJ_H037:h037-75` at 100/6; `E:OBJ_H037:h037-76` at 100/6; `E:OBJ_H037:h037-77` at 100/8; `E:OBJ_H037:h037-78` at 100/10; `E:OBJ_H037:h037-79` at 100/10; `E:OBJ_H037:h037-81` at 100/14; `E:OBJ_H037:h037-80` at 100/16; `E:OBJ_H037:h037-85` at 100/24; `E:OBJ_H037:h037-86` at 100/24; `E:OBJ_H037:h037-87` at 100/28; `E:OBJ_H037:h037-88` at 100/32.

Literature already read: Mumford and Fogarty (1982), Geometric Invariant Theory — Lemma0.5 weight proof, with equivariant projective embedding and no-fixed-point hypotheses made explicit; Stacks Project, Tags02KH and023Q — Flat base change for quasi-coherent cohomology and fpqc descent of morphisms; Stacks Project, Tags04XV,06PL,06PH,06FI — Proper monomorphism criterion; algebraicity of BG forces flatness; free flat quotients; algebraicity of quotient stacks; Flatness and torsor descent in Grothendieck’s quotient questions, Hexagon2611.01478v1 (2026) — TheoremA: GL_n/G fppf coset sheaf is an algebraic space iff the finitely presented subgroup G is flat; finite nonflat witness; Flatness and torsor descent in Grothendieck’s quotient questions. (2026, November30). Hexagon2611.01478v1. Contributor Floris Alderliefste; AI-authored by GPT-6 Astra. — TheoremsA–D pp.2–3, proofs pp.5–9; Lemma3.1 sheaf-torsor equivalence, finite nonflat Hopf example3.2; classical bundle-stack propositions7.1–7.2 distinguished from main reliance.; The Stacks Project Authors. (2026). Quotients, classifying stacks, and quasi-coherent cohomology. — Tags06PH (Lemma80.11.7),06PL (Lemma97.18.3),06FI (Theorem97.17.2),03P2 (Theorem59.22.4), exact statements and proofs.

Field decisions already recorded: Hexagon2611.01478v1 — in book for TheoremsA–D at precise scope; bundle-stack propositions placed as classical context elsewhere

### 78. When a quotient is not a scheme — `sec:quotient-obstructions`

- **W-M047** (122/031,029; writer: middle). Proper actions may fail to have scheme/variety quotients; Nagata's quintics and Hironaka's gluing illustrate distinct mechanisms. Worked computation: Track opposite blowup orders at the two intersections of conics and explain which projectivity obstruction is cited rather than proved.
- **W-M048** (122/027,025,021;122/033,023; writer: middle). Join constructions, invariant pencils, blowups and Gm semidirect C2 attempt to turn a nonquotient example into an equivariant projective construction. Worked computation: Identify the four exceptional ruled surfaces and deletions in the supplied figures; flag the absent local singularity calculation and cut final sentence.

Literature already read: Stacks Project, Tag08J0 — Opposite blowup orders give the effective rationally trivial cycle L0+M0prime, obstructing projectivity; Alper, Hall, Halpern-Leistner, and Rydh (2024), Artin algebraization for pairs — AppendixA: Hironaka pair has no affine neighborhood; free involution quotient is an algebraic space not a scheme

### 79. Cocharacters, instability and reductivity — `sec:invariant-theory`

- **W-M049** (122/031;100/034,036; writer: middle). Normalized cocharacters, chambers, destabilizing one-parameter subgroups and geometric reductivity need current primary-source status checks. Worked computation: Normalize (2,−1,−1) and (1,0,−1) by sqrt(sum of squares/6); compare chamber walls where weights coincide.

Anchored results: `E:OBJ_H037:h037-89` at 100/36; `E:OBJ_H037:h037-90` at 100/36.

Literature already read: Alper (2014), Adequate moduli spaces — Lemma9.2.8 hyperplane formulation and section9.7 geometric-reductivity proof structure; Kempf (1976 manuscript;1978 journal), Instability in invariant theory — Finite-state optimization, optimal parabolic Theorem6, and perfect-field rationality Theorem7; Haboush (1975), Reductive groups are geometrically reductive — Classical geometric-reductivity theorem supplying an invariant of some positive degree

### 80. Specialization and the meaning of a fundamental group — `sec:topos-specialization`

- **W-M069** (66/003topic16; writer: middle). The deleted true-fundamental-group specialization proposal has a counterexample annotation with narrow scope. Worked computation: Distinguish proper finite-etale specialization from the historical true-fundamental-group question; no SA22 anchor is assigned to this page.

Literature already read: Stacks Project, Tag0A48 — Equivalence of finite etale covers for a proper scheme over a henselian local ring and its closed fiber; Achinger, Lara, and Youcis (2022), Specialization for the pro-etale fundamental group — Nodal/Tate obstruction; Theorem3.7 and existence in Corollary3.8 of rigid de Jong to special pro-etale specialization

Field decisions already recorded: Achinger–Lara–Youcis, DOI10.1112/S0010437X2200759X — in book

### 81. Depth and Henselian comparison with precise coefficients — `sec:cohomological-rigidity`

- **W-M074** (66/004topic21; writer: middle). Cohomological rigidity of closed-subscheme restriction is asked for adically complete and étale-local situations. Worked computation: Compare H0 restriction with higher cohomology and specify coefficients before invoking any modern rigidity result.

Anchored results: `WB-0030.000` at 66/4; `WB-0065.000` at 66/4; `WB-0065.000` at 66/4.

Literature already read: Grothendieck’s SGA2 questions, Hexagon2611.01476v2 — Theorems A–B finite cone, full UCT repair; Proposition7.1 polynomial Hartshorne socle computation; Grothendieck’s henselian comparison question, Hexagon2612.00026v2 — Theorems A–B and additional obstruction/coefficient/descent propositions; every internal proof read and checked at stated scope; Eyral (2000) — Theorem2.4 and entire direct star-union proof, with Hausdorff/locally finite/second-countable hypotheses; SGA2 (2005 edition) — XI3.5,3.10,3.13–3.17 parafactoriality and determinant/free-resolution proof idea; Nagata (1952; corrected1955) — One-nonzero-prime completely integrally closed nonvaluation ring; valuation bounds and sign correction checked; Pippi (2017) — Global-section henselian pair and proper-pair comparison deduction; Stacks Project — Affine torsion comparison, proper connectedness, proper closed-fibre lifting; Alper–Hall–Halpern-Leistner–Rydh (2024) — Theorem1.2 affine étale neighbourhood and Example3.1 nodal integral-coefficient obstruction; separate Theorem1.1 algebraization input not independently read; Gongyo–Kato–Uchiba (2026),arXiv2609.30851v2 — Theorem3.2 explicit henselian line class and Theorem1.1 general affine henselian scheme nonvanishing; Bhatt–Mathew (2021) — Formal gluing, Theorem6.11 Fujiwara–Gabber for finitely generated ideal without noetherian hypothesis; Haine–Holzschuh–Wolf (2024) — Truncated torsion-space coefficient definition, gerbe/Postnikov argument and proper/punctured completion corollaries

Field decisions already recorded: Hexagon2611.01476v2 — in book; Hexagon2612.00026v2 — in book; Gongyo–Kato–Uchiba,arXiv2609.30851v2 — In book, precise Theorems1.1 and3.2 only

### 82. Flat surface bundles and the Euler class — `sec:flat-bundles`

- **W-M053** (97/002; writer: middle). A historical letter points to flat SL2 surface bundles and Euler-class bounds but omits a precise theorem. Worked computation: Use a primary Milnor source to fix genus and Euler normalization before discussing a surface representation; no theorem is inferred from the letter alone.

Literature already read: Milnor (1958),On the existence of a connection with curvature zero — Theorems1–2 and holonomy/obstruction/angle lemmas; precise real plane Euler normalization and sharp converse

Field decisions already recorded: Panina–Shamazov–Turevskii, arXiv2412.14553 — not used as theorem; Tautological characteristic classes II: the Witt class,DOI10.1007/s00208-024-02851-7 — Adjacent lead, no theorem proof imported

## Quadratic and cohomological invariants

### 83. Quadratic geometry over ordered and arbitrary fields — `sec:quadratic-geometry`

- **W-M013** (45/031,033; writer: middle). Ordered-field ray geometry and cyclic sectors admit a rational half-angle parametrization. Worked computation: Compute det((1−s²,2s),(1−t²,2t))=2(t−s)(1+st) and explain its order-dependent sign.
- **W-M014** (45/050,052,054,056; writer: middle). Nondegenerate finite forms split along isotropic duals into hyperbolic and anisotropic parts. Worked computation: Construct a hyperbolic plane from an isotropic vector and a dual vector; separate quadratic and bilinear behavior in characteristic2.
- **W-M015** (45/058,060; writer: middle). Hermitian forms, real symmetric forms and compatible complex structures determine signs that must be checked on a model. Worked computation: Use Φ(z,w)=z conjugate(w) to decide the correct sign in the formula involving h(x,Jy).

Literature already read: Gallier and Quaintance (2026), section 29.7 — Trace condition, isotropic partner, and simultaneous Witt decomposition for two maximal isotropic subspaces when one is finite dimensional

Field decisions already recorded: Nokhodkar, arXiv2611.06177 — not used as theorem; Nokhodkar2611.06177v1 — not in book

### 84. Stiefel–Whitney classes and their normalization — `sec:quadratic-forms`

- **RD56** (56:036,037; writer: documents). The Grothendieck–Witt ring carries rank and total Stiefel–Whitney classes, with a non-naive target ring law and a normalization-sensitive Clifford comparison. Worked computation: Diagonalize a binary form to check the defining relation, compute w1 and w2 as Kummer cup products, and compare rank-four real forms to expose the need for a Clifford convention.
- **RD57** (56:038,039; writer: documents). Real signatures and number-field local classification explain the strength and limits of total characteristic classes; Delzant’s degree-two questions require modern literature. Worked computation: Decode the negative index from binary coefficients of (1+t)^n, retain rank for positive forms, and relate GW augmentation powers to the Witt fundamental ideal.

Literature already read: Delzant, A. (1962). Définition des classes de Stiefel–Whitney d’un module quadratique sur un corps de caractéristique différente de2. Comptes rendus de l’Académie des sciences, 255, 1366–1368. — Complete pp1366–1368 total Stiefel–Whitney construction, rank data, real/number-field classification and two degree-two questions. Normalized Clifford comparison now given explicitly using Schulze-Pillot7.28; no claim about unavailable Springer wording.; Elman, R., Karpenko, N., & Merkurjev, A. (2008). The Algebraic and Geometric Theory of Quadratic Forms. AMS Colloquium Publications56. — Theorem4.7 pp22–23 binary presentation; §4.B p24 GW augmentation J^r≅I^r; §§5 pp28–31 total classes and Lemma5.6; Theorem14.3 pp63–64 Clifford invariant; Theorem35.10/Remark35.11 pp150–152 limits of classification.; Schulze-Pillot, R. (2020). Lecture Notes on Quadratic Forms and their Arithmetic. Author notes; arXiv2008.12847, v2 dated21March2021. — Theorem1.32 pp10–11 reflection generation, first assertion; Proposition7.28 p93 exact mod8 Hasse/Clifford normalization and proof, with §§7.3 pp91–93.; Cassou-Noguès, P., Erez, B., & Taylor, M. J. (2000). Invariants of a quadratic form attached to a tame covering of schemes. Journal de théorie des nombres de Bordeaux12(2),597–660. — Section1.e.1 pp614–615 orthogonal central extension defining w2, and warning that a different Pin convention gives w2+w1².; Milne, J. S. (2020). Class Field Theory. Version4.03,6August2020. — VIII Theorem3.5 pp235–238 isotropy local-to-global; Proposition3.9 p238 quaternion norms; Theorem6.3 p252 Hasse-Minkowski; Remark6.6 p253 S versus epsilon normalization; Proposition6.9/Theorem6.10 pp254–255 local classification.

Field decisions already recorded: Springer1959; DOI10.1016/S1385-7258(59)50026-8 — Not used as a proof source; arXiv:2607.16910; Etingof, Clifford and Weyl algebras in symmetric tensor categories — not used; arXiv:2602.16815; Classifying binary quadratic forms using Clifford invariants — not used; arXiv:2604.27235; Asymptotic vanishing of Stiefel–Whitney classes for GL_n(F_q) — not used; Auel, Clifford invariants of line bundle-valued quadratic forms; https://math.dartmouth.edu/~auel/papers/docs/AUEL_lineclifford.pdf — not used; Delzant1962Quadratic — Included; ElmanKarpenkoMerkurjev2008 — Included; SchulzePillot2020Quadratic; arXiv2008.12847 — Included; CassouNoguesErezTaylor2000 — Included for specified central extension; Milne2020CFT — Included

### 85. Graded central simple algebras and parity — `sec:graded-brauer`

- **W-M037** (133/011–013; writer: middle). Graded Skolem–Noether and tensor cancellation need parity-sensitive qualifications. Worked computation: In End(Q^(1,1)), parity-swap conjugation has no even implementer; tensor End(Q^(2,0)) and End(Q^(1,1)) with End(Q^(1,1)) to exhibit failed cancellation.

Literature already read: Laborde (1974), graded Skolem–Noether offprint — Semisimplicity proof and the precise even-unit and tensor-cancellation assertions subjected to independent counterexamples; Elduque and Villa (2008), Proposition8 and Remarks9–10 — Graded automorphisms implemented by homogeneous units using the signed super-inner formula; fixing both ordinary centers is sufficient for an even implementer

Field decisions already recorded: Hornhardt–Kochetov, Group gradings on classical Lie superalgebras, doi10.4171/RMI/1624 — not used as theorem; Clifford and Weyl algebras in symmetric tensor categories, arXiv2607.16910 — not used as theorem

### 86. Witt groups and arithmetic local–global invariants — `sec:quadratic-arithmetic`

- **W-M038** (133/014–017; writer: middle). Quadratic Witt groups and Clifford invariants interact with graded Brauer groups and arithmetic local/global invariants. Worked computation: Compute the roles of real signatures and8Z in the stated number-field kernel, retaining nonsingular quadratic conventions and sourcing the invoked global theorem.

Literature already read: Laborde (1974), quadratic forms offprint — Exact Clifford-kernel and arithmetic sequences, with the nonsingular quadratic convention over the integers; Wall (1964), pp.193–196 — Graded Brauer product formulas, real order-eight class, and the Clifford orthogonal-sum map; Milne (2020), Class Field Theory — Local Brauer invariants and restriction degree; global invariant exact sequence; local quadratic classification and Hasse–Minkowski; Voight (2026 author edition), Theorem9.4.9 and Lemma9.5.3 — Local-global lattice patching including completions; Grothendieck (1968), Brauer III section2 — Unramified Brauer sequence and Br(O_K) as the even-sum real invariant subgroup; Fröhlich (1971), Theorem5 and remark as cited in Laborde — Historical general integral-descent criterion, not the proof relied upon for our kernel descent; Milne (2020), Algebraic Number Theory — Minkowski bound excluding a quartic field of discriminant16

Field decisions already recorded: Tautological characteristic classes II: the Witt class,DOI10.1007/s00208-024-02851-7 — Adjacent lead, no theorem proof imported

### 87. Quadratic torsors and Galois cohomology — `sec:galois-invariants`

- **W-R45** (119/289–290; writer: root). Kummer classes and quadratic-form torsors yield Stiefel–Whitney classes with explicitly convention-dependent Clifford comparisons. Worked computation: For ⟨a,b,c⟩ calculate w1=(a)+(b)+(c) and w2=(a)(b)+(a)(c)+(b)(c), then compare a split hyperbolic plane.

Literature already read: Merkurjev, A. (2010). Developments in algebraic K-theory and quadratic forms after the work of Milnor. — Milnor symbols, quadratic forms, norm quadrics and the proof architecture of the two Milnor conjectures.

### 88. Pfister forms, Milnor symbols and the fundamental ideal — `sec:milnor-witt`

- **W-R46** (119/290–292; writer: root). The fundamental-ideal filtration of the Witt ring is identified with mod-two Milnor symbols and Galois cohomology; degree-three invariants live on I³/I⁴. Worked computation: Expand a two-fold Pfister form and compute its quaternion symbol, then compute the three-fold symbol of an octonion norm form and state the anisotropy criterion.

Literature already read: Merkurjev, A. (2010). Developments in algebraic K-theory and quadratic forms after the work of Milnor. — Milnor symbols, quadratic forms, norm quadrics and the proof architecture of the two Milnor conjectures.

### 89. Cancellation and odd-degree descent — `sec:witt-cancellation`

- **W-R49** (119/291–292,295; writer: root). Witt cancellation, odd-degree descent and odd-rank tensor arguments distinguish isometry from equality in a Witt quotient. Worked computation: Cancel a common hyperbolic plane explicitly and use the parity of the extension degree in Springer's anisotropy argument.

### 90. Trace forms and resolvents — `sec:trace-forms`

- **W-R50** (119/295–298; writer: root). Matrix units compute central-simple trace forms; étale trace forms and resolvents carry different Brauer and scalar conventions. Worked computation: For Mn(k), split tr(X²) into n copies of ⟨1⟩ and n(n−1)/2 hyperbolic planes; explain why 2q denotes scalar multiplication in the sextic calculation.

### 91. Self-dual normal bases — `sec:normal-bases`

- **W-R51** (119/298–299; writer: root). Self-dual normal bases are unitary torsor problems, with odd-order existence and real-place obstructions distinct from ordinary normal-basis existence. Worked computation: For a quadratic extension compute the trace Gram matrix of a candidate normal basis and test self-duality; compare with the odd-order construction's hypotheses.

### 92. Octonions, Albert algebras and exceptional groups — `sec:exceptional-invariants`

- **W-R47** (119/292–295; writer: root). Octonion and Albert constructions explain the degree-three and degree-five invariants of G2 and F4, with reduced and division cases separated. Worked computation: Construct the split octonion norm and a quaternion-doubled example, compute the associated Pfister symbols and explain which invariant vanishes after splitting.
- **W-R48** (119/293–295,300–301; writer: root). Exceptional-group torsors over number fields obey special real-place classifications that do not extend unchanged to arbitrary fields. Worked computation: Count the choices of real E8 forms under the stated number-field theorem and contrast torsion-prime restrictions with an unrestricted field classification.

### 93. Negligible classes and representation lifting — `sec:negligible-cohomology`

- **W-R52** (119/300–302; writer: root). Negligible classes vanish after every absolute-Galois pullback; transfer generators and representation-lifting obstructions make the definition computable. Worked computation: Use a²=a(−1) to show ab(a+b)=0 after Kummer pullback, then explain the U3(Fp) obstruction to lifting a representation modulo p².

Literature already read: Merkurjev, A., & Scavia, F. (2026). Galois representations modulo p that do not lift modulo p squared. Journal of the American Mathematical Society,39,73–94. — Theorem1.3 describes negligible classes through transferred cup products; Theorem5.1 gives nonliftable residual representations.; Gherman, M., & Moss, S. (2026). Bounds on negligible thresholds in group cohomology. arXiv2611.08942v1. — Printed numerical thresholds are not used as established: targeted counterchecks of4.3,5.1 and degree weighting are retained separately.

Field decisions already recorded: Merkurjev–Scavia JAMS39 — Include transfer description and nonlifting obstruction; Gherman–Moss2611.08942v1 — Do not present the printed universal thresholds as established

## Combinatorics, topology and other side roads

### 94. Convolution packing and finite rearrangement — `sec:rearrangement`

- **W-M043** (68/015,017,019–022; writer: middle). Convolution packing, two-torsion patterns, rearrangement, layer-cake and weak majorization are distinct levels of assertion. Worked computation: Calculate the patterns (2,2),(2,1,1),(3,2,2,1,1),(3,2,2,2); compare maximizing the peak with all partial-sum inequalities.

Anchored results: `E:RESEARCH_SA22_run2:C:K-counterexample` at 68/17.

Literature already read: Grothendieck, cote68 convolution leaves — Rearrangement preorder, two packing notions, labelled chains, Condition K, common-level-order qualification; separate cancelled Bruhat paragraph; GPT-6 Astra (2026), RESEARCH_SA22, Part C — C:K-counterexample, exact generator-extremality repair, group existence and kernel scope, interval systems, C3 obstruction, S3 reversal; Madiman, Wang, and Woo (2021), prime cyclic rearrangements — Prime cyclic and shape hypotheses; indicator testing and common-order mechanism for majorization; Grothendieck, A. (1956; talk March 1955, final page June 1957). Réarrangements de fonctions et inégalités de convexité dans les algèbres de von Neumann munies d’une trace. Séminaire Bourbaki, Exposé 113, 127–139. — §1, Proposition 1 and Corollary, formulas (2)–(5), pp. 127–128; Proposition 2 p. 129; §§2–3, Propositions 3–4 pp. 129–132; §§4–6 spectral and determinant programme pp. 132–139. The set variational formula (2 bis) needs nonatomicity.; Fack, T., & Kosaki, H. (1986). Generalized s-numbers of τ-measurable operators. Pacific Journal of Mathematics, 123(2), 269–300. — Proposition 2.2 p. 274, Lemma 2.5 pp. 275–277, Proposition 2.7 and Corollary 2.8 pp. 277–278; Theorems 3.6–3.7 pp. 282–284; Lemma 4.1 p. 285, Theorems 4.2, 4.4, 4.7 pp. 286–294.; Zanin, D. V., Nessipbayev, Y. Kh., & Sukochev, F. A. (2026). Symmetric and rearrangement-invariant sequence spaces: A unified framework. Vladikavkaz Mathematical Journal, 28(2), 70–79. — Theorem 3.1 p. 75, with Lemmas 3.2–3.6 pp. 73–75: lattice solidity plus permutation invariance of a p-norm on E⊂c0 implies exact rearrangement invariance; Proposition 3.2 p. 76 and the following open question.

Field decisions already recorded: Jiao–Luo–Zanin–Zhou, arXiv2609.15768v4 — not in book; Graham rearrangement papers, arXiv2610.34424 and2610.40712 — not in book; RESEARCH_SA22 C:K-counterexample — in book; Madiman–Wang–Woo, DOI10.1137/18M1185570 — in book as bounded comparison; Zanin–Nessipbayev–Sukochev (2026), DOI 10.46698/j5915-0785-9974-a — in book: recent clarification of permutation invariance versus decreasing rearrangement; retain the stated open general-quasinorm and ℓ∞ question

### 95. Winning, safety and positional strategies — `sec:positional-games`

- **W-M041** (68/002–014; writer: middle). Winning forces finite termination whereas safety permits infinite plays; finite ranks and unions of strategies require care. Worked computation: Construct infinitely many branches of unbounded finite length with no infinite play, and a self-loop created by unioning individually winning moves.
- **W-M042** (68/024–034,048; writer: middle). Well-order amalgamation gives a global positional winning strategy; coalition safety yields a win/lose/draw description. Worked computation: At each vertex choose the least index of a winning strategy reaching it; prove indices decrease and stabilize on any putative infinite play.

Literature already read: Grothendieck, cote68 positional games — Both drafts in full: continuation lemma, first-return patch, well-order amalgamation, coalition safety, finite height, alternating ownership and cyclic turn schedule; Chatterjee et al. (2026), ranking certificates — Unit-decrement soundness and completeness under finite SAFE branching; unrestricted and compact-action obstructions

Field decisions already recorded: Chatterjee et al., arXiv2605.10169; doi10.24963/ijcai.2026/6 — further-direction lead, not used as theorem; Main, Arena-independent memory bounds, doi10.1016/j.ic.2026.105425 — not in book; Simple Nash Equilibria for Qualitative Multiplayer Games, LIPIcs.MFCS.2026.85 — not used as theorem; Almagor–Avni–Dafni, doi10.1007/s10458-026-09777-1 — not in book; Chatterjee et al., arXiv2605.10169; DOI10.24963/ijcai.2026/6 — in book for certificate comparison

### 96. Counting territory and the limits of a proposed strategy — `sec:go-counting`

- **W-M044** (133/030–034; writer: middle). Go score identities depend on board partition, dead stones, neutral points and move conventions; proposed strategy lemmas remain unproved. Worked computation: Derive D=2(P+T)−v²−ε with a full partition and add the neutral-point correction U when the partition is incomplete.

Literature already read: Grothendieck, cote133 Go leaves — Stone-conservation identities, completion hypothesis, eye/capture conditions and proposed last-move criterion; American Go Association (1991), Rules1–12 — Explicit dated conventions for capture, passing, repeated position, neutral points and final turn; American Go Association (1991), scoring appendix — Full algebraic proof of area–territory equivalence and neutral-point parity

Field decisions already recorded: Construction, observation and knowledge abstraction for go endgames on small boards, doi10.1038/s41598-024-57338-x — not used as strategy theorem; AGA April1991 official rules and scoring appendix viaBGA — in book

### 97. Graphs embedded in surfaces — `sec:graph-embeddings`

- **RD59** (132:030,031,032; writer: documents). Cyclic orders at vertices determine oriented ribbon neighborhoods, and complementary boundary grouping and genera classify embeddings up to ambient homeomorphism. Worked computation: For a bouquet of two loops, calculate boundary cycles for orders (a A b B) and (a b A B), obtaining a planar three-boundary neighborhood versus a one-boundary torus.
- **RD60** (132:026,027,028,029; writer: documents). Orientation covers and twisted edge data encode nonorientable neighborhoods, with vertex flips changing the cocycle by a coboundary. Worked computation: A circle with untwisted versus twisted edge data thickens to an annulus versus a Möbius band; correct the printed comparison of vertex cyclic orders.
- **RD61** (132:026,028; writer: documents). Homotopy equivalences of embedded graph neighborhoods and Euler characteristic reduce minimum-genus problems to maximizing boundary cycles. Worked computation: Derive g=1−(χ(K)+b)/2 for a connected capped oriented neighborhood and explain how tree-like tubes connect components without adding genus.

Literature already read: Ladegaillerie, Y. (1974a). Classification topologique des plongements des 1-complexes compacts dans les surfaces. Comptes rendus de l’Académie des sciences, Série A, 278, 1401–1403. — Oriented thickening and complementary-region classification, §§1–5, pp.1401–1403; cyclic orders and boundary cycles distinguish ambient homeomorphism types.; Ladegaillerie, Y. (1974b). Classification topologique des plongements des 1-complexes compacts dans les surfaces. Comptes rendus de l’Académie des sciences, Série A, 279, 129–132. — Orientation-cover and twisted neighborhood data; Theorem7.1 and minimum-genus discussion, pp.129–132. Source hypotheses and cyclic-order transcription flag retained.; Colin de Verdière, É., & de Mesmay, A. (2014). Testing graph isotopy on surfaces. Discrete & Computational Geometry, 51(1), 171–206. — Theorem14, arXiv pp.14–20, finite-cycle criterion strengthening Ladegaillerie; Theorem6 pp.8–13 and §7 pp.26–28; algorithms Theorems1–2 pp.3,21–22 and fixed-vertex variants Theorems28–29 pp.25–26.; Colin de Verdière, É., & de Mesmay, A. (2014). Testing graph isotopy on surfaces. Discrete & Computational Geometry51(1),171–206. — Theorem14 pp14–20: bounded-use finite-cycle criterion, at most four traversals per edge. Stable-family Theorem6 pp8–13, Theorems1–2 p3 and §§5 pp21–22, Theorems28–29 pp25–26 fixed vertices. Locators are author preprint.

Field decisions already recorded: Ladegaillerie1974a — in book; Ladegaillerie1974b — in book; Ladegaillerie1984; DOI10.1016/0040-9383(84)90013-2 — bibliographic antecedent only; use the independently read later proof for mathematical reliance; Colin de Verdière–de Mesmay2014; arXiv:1310.2745v1 — in book

### 98. Binary counts and documentary diagrams — `sec:elementary-counting`

- **W-M088** (84/173,175,177,183,189,191;157-5/015; writer: middle). The documents contain a binary count and diagram counts, without defining algebraic groups or quotienting sequences. Worked computation: Compute 2^6=64 and layers1,6,15,20,15,6,1; describe the15-vertex14-edge philosophical path without assigning it a formal relation.

Literature already read: Grothendieck, reused counting and diagram leaves — Literal six-bit enumeration, fourteen listed entries, and15-vertex14-arrow incidence pattern

### 99. Rigidity and geometric announcement leads — `sec:rigidity`

- **W-M087** (138/002;122/018; writer: middle). Rigidity/linked-ring/packing/rotor/zonohedron announcements and an Efimov hyperbolic-immersion lecture are mathematical leads only. Worked computation: No theorem or numerical model is supplied; any framework or curvature example must come from an independently checked primary source.

Literature already read: Asimow and Roth, The rigidity of graphs (1978) — Maximum-rank framework criterion, full affine-span specialization; constant-rank proof and Euclidean-orbit dimension; Goldberg, Rotors in polygons and polyhedra (1960) — Constant-width body rotates in a square with four contacts; support-function context; Shephard, Combinatorial properties of associated zonotopes (1974) — Minkowski-sum definition and exposed-face formula; Mendonça, Complete negatively curved immersed ends in R3 (2014 preprint;2018 publication) — Efimov theorem with C2 immersion, completeness and uniform negative curvature bound; Gauss-map proof architecture

Field decisions already recorded: Cao–Han–Huang–Wang, doi10.1016/j.aim.2026.111242 — not used as theorem; Branch points and non-density for finite-bending isometric immersions, arXiv2608.10550 — not in book; Li–Newell2609.37665;You–Zhang2609.26665;Wang2610.14554;RAZeR2611.17479 — Not in book; Mendonça1405.1280v3;Geometriae Dedicata195,319–337,2018 — In book, Efimov theorem and bounded proof architecture

### 100. Concept formation, diagrams and mathematical language — `sec:vision`

- **RD66** (157-1:138,136;83:077,079,129; writer: documents). The philosophical drafts distinguish directed pairing roles from graded affinity and experiment with diagrams; metaphorical attractors do not define dynamics. Worked computation: Use a weighted three-vertex relation as an explicitly editorial model and compare it with the supplied 24-cycle flower construction without attributing a new theorem to the prose.
- **RD67** (83:005,198,204,202,196,222,220;157-1:136,138; writer: documents). Concept formation and finding adequate language are substantive stages of mathematics whose traces should survive in an edition of exploratory work. Worked computation: Explain how an invariant multiplication tensor reorganizes an operator calculation, clearly identifying this as the exposition’s example rather than a formula on the philosophical pages.
- **RD68** (83:208,210; writer: documents). Foundational exposition is intended as reusable mathematical infrastructure, and bibliographical mentions of stacks or relative schemes are leads rather than proofs. Worked computation: Use a universal-property construction from the book to show how one verified definition supports several later arguments; read Giraud and Hakim only where their actual theorems are used.

Literature already read: Friedman, M. (2024). On metaphors of mathematics: Between Blumenberg’s nonconceptuality and Grothendieck’s waves. Synthese, 203, 149. https://doi.org/10.1007/s11229-024-04558-3 — Introduction pp1–3 distinguishes mathematical knowledge from its guiding images; Section1.1 pp4–10 develops the interpretive use of metaphor; Sections3–4 pp21–25 discuss Grothendieck and conceptual change. Used only as a published interpretation, balanced against the supplied foundation-building leaves.

Field decisions already recorded: On metaphors of mathematics: Between Blumenberg’s nonconceptuality and Grothendieck’s waves; DOI10.1007/s11229-024-04558-3 — in book as philosophical interpretation; KU Leuven project3H260609, Alexandre Grothendieck as philosopher: Reflections on mathematical practice — not used; arXiv:2602.17160; Grothendieck’s geometric universes and a sheaf-theoretic foundation of information networks — not used; The philosophy of mathematical practice; Stanford Encyclopedia summer2026 edition — not used as mathematical evidence

### 101. Crossed modules and two-stage symmetry — `sec:higher-symmetry`

- **W-R43** (119/283–287; writer: root). Public crossed-module theory turns conjugation into a two-stage symmetry object with kernel the center and cokernel the outer automorphism group. Worked computation: For G=S3 calculate Z(G)=1 and Out(G)=1; for an abelian group calculate the zero inner map and explain the Peiffer identity and H³ extension obstruction.

Literature already read: Huebschmann, J. (2023). On the history of Lie brackets, crossed modules, and Lie–Rinehart algebras. Notices of the AMS,70,1802–1813. — Crossed modules, third-cohomology extension obstruction and strict categorical groups.

Field decisions already recorded: Current crossed-module and James searches — Use crossed modules and filtered James construction with low-dimensional qualifications

### 102. The James construction and noncommutative products — `sec:james-construction`

- **W-R44** (119/283–287; writer: root). The James construction models loop-suspension under connectedness and cofibration hypotheses; its noncommutative products differ from symmetric powers. Worked computation: For S¹ compute J(S¹)≃ΩS², π₂ΩS²=Z and the crossed-complex quotient by squares, separating this from H₂(BZ)=0.

Literature already read: Baues, H. J., & Brown, R. (1993). On the relative homotopy groups of the product filtration, the James construction, and a formula of Hopf. Journal of Pure and Applied Algebra,89,49–61. — Theorems0.1,2.2,3.2 and Proposition3.4; product filtration and crossed complexes distinguish π3 from a homology quotient.

Field decisions already recorded: Current crossed-module and James searches — Use crossed modules and filtered James construction with low-dimensional qualifications

## Elliptic curves, congruences and modularity

### 103. The pole filtration and the Weierstrass formulary — `sec:elliptic-formulary`

- **W-EARLY-41** (93/003,005–011; writer: root). How the pole filtration at the identity constructs a Weierstrass equation, its coordinate changes and its intrinsic c4,c6,Δ sections. Worked computation: For y²=x³+ax+b compute c4=−48a, c6=−864b and Δ=−16(4a³+27b²), then recover the rigidified g2,g3 presentation.
- **W-R08** (63/016–026,087–089;93/003,005–011; writer: root). The pole filtration at a section constructs a Weierstrass equation and its intrinsic invariant differential, including singular integral genus-one fibers. Worked computation: Count the monomials of pole order at most six, obtain the single cubic relation and compute c4, c6 and Δ for y²=x³+ax+b.

Literature already read: Deligne, P. (1968). Courbes elliptiques: Formulaire d’après J. Tate. IHESM/68/28. — Pole filtration, Weierstrass changes, invariant differential, automorphisms and integral modular forms; characteristic2 c6=a1^6.

Field decisions already recorded: Deligne1968; Mathlib Weierstrass developments; arXiv2507.06754 — Use original formulary with explicit low-characteristic equations; curve counting excluded

### 104. Coordinate changes, twists and automorphisms — `sec:elliptic-moduli`

- **W-EARLY-42** (93/012–017,019–020,022; writer: root). How ordinary and exceptional charts in characteristics two and three determine Isom schemes, twists and geometric stabilizers. Worked computation: Compute the twenty-four solutions u∈μ3, s∈F4, t²+t=s³ for y²+y=x³, correct the composition law, and contrast the quadratic and Artin–Schreier generic twisting equations.
- **W-EARLY-43** (93/018–020; writer: root). What the formal coarse j-map question asks, and why effective stabilizers and equal-characteristic valuation formulas do not settle its mixed-characteristic quotient statement. Worked computation: Compute j=t⁶/(1+t²) in characteristic three and j=t¹²/(1+t³) in characteristic two, then compare the mixed-characteristic valuations 3 and 15 that defeat an unqualified divisibility claim.
- **W-R09** (63/027–031,090–094;93/012–020; writer: root). Weighted coordinate transformations describe Isom schemes, twists and the exceptional automorphism groups in characteristics two and three. Worked computation: Solve the ordinary Artin–Schreier twist equation and enumerate the 24 automorphisms of y²+y=x³, including their composition and differential character.

Literature already read: Deligne, P. (1968). Courbes elliptiques: Formulaire d’après J. Tate. IHESM/68/28. — Pole filtration, Weierstrass changes, invariant differential, automorphisms and integral modular forms; characteristic2 c6=a1^6.; Voight, J. (2021/2026). Quaternion algebras. GTM288; author version1.0.7u, August5,2026. — Lemma11.1.2 and discussion pp159–161, maximality and24 Hurwitz units; Theorem42.1.9 pp769–772, full Deuring maximal-order proof.; Sosa-Gómez, G. (2026, October14). An explicit sextic twist of a supersingular elliptic curve in characteristic two. Mathematics,14(20),3725. — Propositions1–2, Lemma1 and Remark2, pp4–6: explicit order-six automorphism, invariant functions and the essential trace-one constant.; Deligne, P., & Rapoport, M. (1973). Les schémas de modules de courbes elliptiques. LNM349,143–316. — III Theorem1.2 and proof1.3, pp197–198, smooth pointed deformation; VI Theorem1.1 and §1.3, pp267–269, coarse j-line. VI4.3–4.9 pp277–282: stack degree, simple Hasse divisor and supersingular mass, entire argument read.; Conrad, B., Edixhoven, B., & Stein, W. (2003). J1(p) has connected fibers. Documenta Mathematica,8,325–402. — Theorem3.1.1 and full proof pp357–358, stabilizer invariants of formal deformation; Theorem3.2.1 p359, cotangent square. The same auxiliary-level proof is explained with their additional Gamma1(p) datum omitted.

Field decisions already recorded: Deligne1968; Mathlib Weierstrass developments; arXiv2507.06754 — Use original formulary with explicit low-characteristic equations; curve counting excluded; Voight2026 version1.0.7u — Use exact maximal-order and Hurwitz references.; SosaGomez2026; DOI10.3390/math14203725 — Include the explicit sextic descent only.; DeligneRapoport1973 — Resolve the historical formal j-map question through deformation and coarse moduli.; ConradEdixhovenStein2003 — Use auxiliary-level stabilizer proof and deformation cotangent square.; KatzMazur1985 Arithmetic moduli of elliptic curves — Not used as a proof-read reference; public PDF request returned503.; Várilly2003 Deuring thesis — Not used; the maximal-order proof is cited from Voight.; arXiv2508.09608 — Excluded: partition functions and elliptic curves do not supply a necessary result for this formal-moduli line.

### 105. Integral modular forms and small characteristics — `sec:modular-forms`

- **W-EARLY-44** (93/021–025; writer: root). How integral modular forms are generated by c4,c6,Δ, and why reduction at two and three introduces Hasse generators in smaller weights. Worked computation: Compute the maps to F2[a1,Δ] and F3[b2,Δ], identify the cusp relation c4³−c6², and use weights one and two to prove failure of naive surjective base change.
- **W-EARLY-45** (93/004,023–025; writer: root). How the Legendre j-formula, Hasse polynomial and automorphism-weighted supersingular count are related, while normalization and stack-degree hypotheses remain explicit. Worked computation: Extract the x^{p−1} coefficient of [x(x−1)(x−λ)]^{(p−1)/2}; compute the six Legendre transforms and distinguish the special j-values 0 and 1728 from λ values.
- **W-R10** (63/032–034;93/021–025; writer: root). The integral modular-form ring and the low-characteristic Hasse generators separate integral relations from failure of naive base change. Worked computation: Reduce c4 and c6 to a1^4,a1^6 in characteristic two and b2²,−b2³ in characteristic three; use weights to exhibit missing reductions.

Literature already read: Deligne, P. (1968). Courbes elliptiques: Formulaire d’après J. Tate. IHESM/68/28. — Pole filtration, Weierstrass changes, invariant differential, automorphisms and integral modular forms; characteristic2 c6=a1^6.; Deligne, P., & Rapoport, M. (1973). Les schémas de modules de courbes elliptiques. LNM349,143–316. — III Theorem1.2 and proof1.3, pp197–198, smooth pointed deformation; VI Theorem1.1 and §1.3, pp267–269, coarse j-line. VI4.3–4.9 pp277–282: stack degree, simple Hasse divisor and supersingular mass, entire argument read.; Katz, N.M. (1973). p-adic properties of modular schemes and modular forms. LNM350,69–190. — Sections1.0–1.1 pp77–78, geometric definition; §§2.0–2.1 pp97–98, Hasse invariant and q-expansion one; AppendixA1.2 pp159–160, Tate equation and c6=-E6 sign.; Katz, N.M. (1981). Serre–Tate local moduli. LNM868,138–202. — Theorem1.2.1 and Drinfeld proof pp143–146; Theorem2.1 and complete construction/proof pp148–158; coordinates3.1 pp159–160.

Field decisions already recorded: Deligne1968; Mathlib Weierstrass developments; arXiv2507.06754 — Use original formulary with explicit low-characteristic equations; curve counting excluded; Katz1973 p-adic properties — Use geometric forms, Hasse invariant and Tate normalization.; Katz1981 Serre–Tate local moduli — Use canonical ordinary lift and multiplicative deformation parameter.; Cléry–van der Geer, Modular forms of degree2 and curves of genus2 in characteristic2 — Excluded: higher-genus invariant ring is outside the elliptic ring developed here.; The ring of modular forms of degree two in characteristic three; DOI10.1007/s00209-020-02621-6 — Excluded as higher-genus extension.

### 106. Partition congruences and coefficient recursions — `sec:modular-congruences`

- **W-R11** (63/042–048; writer: root). Partition and j-series congruences become coefficient recursions through the eta-product, U operator and classical Hecke eigenforms. Worked computation: Compute p(243) exactly and its 7-adic valuation, then derive the mod-13 recurrence from Δ's Hecke relation and the accidental coefficient at 7.

Literature already read: Garvan, F., & Shomanov, Z. (2026). A simple proof of the Atkin–O’Brien partition Hecke congruence conjecture for powers of13. Advances in Mathematics,490,110840. — U13 matrices and valuation growth in exterior minors establish the stated Hecke congruences; the two direct base calculations and all floor-residue bounds were independently checked exactly.; Atkin, A. O. L., & O’Brien, J. N. (1967). Some properties of p(n) and c(n) modulo powers of13. Transactions AMS,126,442–459. — Theorems1–2 and Lemmas1–10; full valuation and minor recurrences, modular equation, trace identity and appendices read. AppendixB unproved identity is not promoted to a theorem.; Atkin, A. O. L. (1968). Congruences for modular forms. Computers in Mathematical Research,8–19. — Entire supplied public typescript: p243 counterexample, U29 matrix, quadratic weight24 eigenforms, normalization and operation counts.

Field decisions already recorded: Garvan–Shomanov2504.10824 — Include theorem and Hecke-matrix mechanism, distinguishing archived earlier congruences; AtkinOBrien1967 — Used for exact U13 recurrence and exterior-minor proof.; Atkin1968 Congruences for modular forms — Used with historical conjecture status distinguished from later theorems.; Newman1962 Modular forms whose coefficients possess multiplicative properties II — Cited only as an input attributed by the fully read Garvan–Shomanov proof; no independent original-proof reading claimed.; Newman1958 Congruences for coefficients of modular forms and j — No separate proof dependence: the needed mod13 identity is proved in the fully read Atkin–O’Brien appendix.

### 107. Residual Hecke matrices and p-adic modular forms — `sec:padic-hecke`

- **W-R12** (63/049–055,057–064; writer: root). Residual U matrices, eigenvalue extensions and increasing precision motivate p-adic modular forms and spectral theory. Worked computation: Diagonalize the displayed U29 matrix over F29², verify its irreducible eigenvector polynomial, and explain precisely what finite-precision evidence establishes.

Literature already read: Garvan, F., & Shomanov, Z. (2026). A simple proof of the Atkin–O’Brien partition Hecke congruence conjecture for powers of13. Advances in Mathematics,490,110840. — U13 matrices and valuation growth in exterior minors establish the stated Hecke congruences; the two direct base calculations and all floor-residue bounds were independently checked exactly.; Atkin, A. O. L., & O’Brien, J. N. (1967). Some properties of p(n) and c(n) modulo powers of13. Transactions AMS,126,442–459. — Theorems1–2 and Lemmas1–10; full valuation and minor recurrences, modular equation, trace identity and appendices read. AppendixB unproved identity is not promoted to a theorem.; Atkin, A. O. L. (1968). Congruences for modular forms. Computers in Mathematical Research,8–19. — Entire supplied public typescript: p243 counterexample, U29 matrix, quadratic weight24 eigenforms, normalization and operation counts.; Atkin, A. O. L. (1969). Congruence Hecke operators. Proceedings of Symposia in Pure Mathematics,12,33–40. — Entire supplied public typescript, especially §§2–3 and Conjectures1–3; finite dimensionality, commutation and distinct-root conditions distinguished.; Guerzhoy, P. (2006). On a conjecture of Atkin for the primes13,17,19,and23. Mathematical Research Letters,13(4),549–555. — Theorems1–2, Corollary1 and Proposition1 with complete proofs; ordinary rank1 gives eventual precision M(a), not the uniform sharp M(a)=a assertion.; Bringmann, K., Guerzhoy, P., Kane, B., Mertens, M., & Rolen, L. (2026). On U_p-congruences for meromorphic modular forms via supersingularity. arXiv2606.14020v1. — Theorem1.1 and proposed slope-projection proof; reported as claim because auxiliary Lemma2.1 fails a p5 check and Proposition2.4 needs qualification. Main theorem is not refuted by these checks.; Lauder, A. G. B. (2011). Computations with classical and p-adic modular forms. LMS Journal of Computation and Mathematics,14,214–231. — Theorem1.6, Algorithms1–2 and complete correctness/complexity proofs, pp214–224; Notes1.5,3.1,3.7 preserve basis, integrality and precision assumptions.

Field decisions already recorded: Garvan–Shomanov2504.10824 — Include theorem and Hecke-matrix mechanism, distinguishing archived earlier congruences; Atkin1968 Congruences for modular forms — Used with historical conjecture status distinguished from later theorems.; Atkin1969 Congruence Hecke operators — Use exact classical/congruence analogy and original conjecture scopes.; Guerzhoy2006 Atkin conjecture — Use eventual multiplicative congruences for13,17,19,23, retaining pole and bounded-valuation hypotheses.; arXiv2606.14020v1 — Report Theorem1.1 as claim; do not rely on the faulty auxiliary Hasse-lift lemma.; arXiv2601.12157 — Excluded from proof dependence; adjacent cohomological explanation of meromorphic congruences.; arXiv2602.09135 — Excluded from proof dependence.

### 108. Exact arithmetic and coefficient complexity — `sec:coefficient-computation`

- **W-R13** (63/054–055; writer: root). Sparse theta products and Hecke recurrences change arithmetic operation counts, while exact remainders remain essential to a congruence certificate. Worked computation: Count pentagonal-series support through N and derive the N^(3/2) convolution estimate; independently reproduce a finite coefficient table with integer arithmetic.

Literature already read: Garvan, F., & Shomanov, Z. (2026). A simple proof of the Atkin–O’Brien partition Hecke congruence conjecture for powers of13. Advances in Mathematics,490,110840. — U13 matrices and valuation growth in exterior minors establish the stated Hecke congruences; the two direct base calculations and all floor-residue bounds were independently checked exactly.; Atkin, A. O. L., & O’Brien, J. N. (1967). Some properties of p(n) and c(n) modulo powers of13. Transactions AMS,126,442–459. — Theorems1–2 and Lemmas1–10; full valuation and minor recurrences, modular equation, trace identity and appendices read. AppendixB unproved identity is not promoted to a theorem.; Atkin, A. O. L. (1968). Congruences for modular forms. Computers in Mathematical Research,8–19. — Entire supplied public typescript: p243 counterexample, U29 matrix, quadratic weight24 eigenforms, normalization and operation counts.; Lauder, A. G. B. (2011). Computations with classical and p-adic modular forms. LMS Journal of Computation and Mathematics,14,214–231. — Theorem1.6, Algorithms1–2 and complete correctness/complexity proofs, pp214–224; Notes1.5,3.1,3.7 preserve basis, integrality and precision assumptions.; Stein, W. A. (2007). Modular Forms: A Computational Approach. Graduate Studies in Mathematics79. — Theorem9.18 and Corollaries9.19–9.20, full proofs pp171–174; fixed weight/level and integral Fourier-coefficient hypotheses.

Field decisions already recorded: Garvan–Shomanov2504.10824 — Include theorem and Hecke-matrix mechanism, distinguishing archived earlier congruences; Atkin1968 Congruences for modular forms — Used with historical conjecture status distinguished from later theorems.; Lauder2011 Computations with modular forms — Use spectral truncation and log-weight algorithm with all listed hypotheses.; Stein2007 Modular Forms — Use fixed-weight Sturm certificate and level-index bound.

### 109. Geometric prime switching and the 2026 modularity proofs — `sec:elliptic-modularity-current`

- **W-R53** (119/197–240;63/016–034; writer: root). The 2026 geometric prime-switch method uses one integral cohomology lattice to connect an elliptic curve to a modular seed through three residual congruences. Worked computation: For n=3p, track characters η,ηψ,ψ,1 under reduction at p,3,p and compute the two-transvection trace that guarantees residual irreducibility and genericity.

Literature already read: Le Hung, B. (2026, October7). A geometric prime switch for elliptic curves over totally real and CM fields. Hexagon2610.00156v1. — Conditional geometry/monodromy theorem and p,3,p character chain; the μ5 and local hypotheses are retained.; OpenAI. (2026, October4). Modularity of elliptic curves over imaginary quadratic fields. — Integral rank-two monodromy, boundary degenerations, residual genericity and local specialization in the prime-switch construction.; CaptainSude. (2026, October9). Every elliptic curve over a CM number field is modular. Version1.0.1. — Protected Steinberg prime, framed local ring, dual Selmer detection and integral Hecke descent extend the CM chain.

Field decisions already recorded: LeHung2610.00156v1; OpenAI IQ modularity; CaptainSude1.0.1 — Include full geometric mechanism and distinguish the successive theorem scopes

## The programme: cohomology, deformation and representability

### 110. From tensor products to a geometric programme — `sec:research-programme`

- **W-R29** (119/197–200,215–220; writer: root). Tensor products and nuclearity make finite-rank approximation and summability into tools for geometry rather than isolated operator estimates. Worked computation: Factor a diagonal summable operator through two Hilbert–Schmidt maps and connect its determinant coefficients to the exterior-power construction already proved in the analysis chapter.
- **W-M086** (84/005,129;134-4/084; writer: root). Mixed Hodge/Weil/standard conjectures and topoi as a structural framework are historical references rather than present-day status reports. Worked computation: Distinguish a conjecture's historical mention from a contemporary proof and avoid recasting philosophical comparison as an impossibility theorem.

Literature already read: Grothendieck,A.(1954).Produits tensoriels topologiques et espaces nucléaires.SéminaireBourbaki2,exp69,193–200. — §1 pp193–195 tensor norms and Theorem1; §2 Theorem3 p196 and Corollaries1–2 p197; Theorem6 p200 with bounded-neighbourhood hypothesis.; Becnel,J.,&Sengupta,A.(2016).Nuclear Space Facts,Strange and Plain.Mathematics4(4),61. — §§2.3–3 pp3–5; Facts13–14 p9; §8 pp17–18. Weighted Hilbert scale, bounded compactness and Hermite realization.; Minlos,R.A.(1958).Continuation of a generalized random process to a completely additive measure.Dokl.Akad.NaukSSSR119(3),439–442. — Theorem1,Lemmas1–4 and complete sphere/ellipsoid proof,pp440–442.; Duru,H.,Kitover,A.,&Orhon,M.(2026,December1).Compact disjointness preserving operators in operator ideals:nuclearity,spectrum and trace.arXiv2612.02635v1. — Corollaries6.2–6.3(a,b),pp15–16; Lemma6.1 and direct C(K) proof; definitions§2 pp3–6; reduction Lemmas3.2–3.3,4.1–4.2 and Theorem4.3(a,b),pp6–7,10–11.

Field decisions already recorded: arXiv2612.02635v1 — Include exact nuclear/integral norm and p-summing formulas in the C(K) cases; do not rely on the general ideal/spectral theorems; Alpay–Cerejeiras–Jorgensen–Kaehler2026,doi10.1007/s13324-026-01190-x — Exclude separate Gaussian-mixture/Fock-space extension from reliance; the elementary nuclear-space bridge uses the original Minlos theorem; Šiška2004MScThesis — Exclude as a proof authority; retain original Minlos1958 argument instead; Kazhdan,QFT nuclear-space notes — Exclude as proof authority; use original Grothendieck/Minlos sources

### 111. Derived functors as a working language — `sec:derived-functors-bridge`

- **W-R30** (119/198–200,216–220; writer: root). A resolution turns a nonexact functor into a family of derived obstructions, and total complexes organize composition. Worked computation: Compute Ext¹_Z(Z/n,Z)=Z/n from the two-term free resolution and explain the corresponding long exact sequence and a two-row spectral sequence.

Literature already read: TheStacksProjectAuthors.(2026).Derived categories:foundations,injective resolutions and derived functors.Versioned88ff78. — §§13.11–12 pp38–41; Lemmas13.18.3–9 pp64–68; §§13.20–22 pp71–75; Definition13.31.1/Lemmas13.31.2–9 pp97–100.; TheStacksProjectAuthors.(2026).Ext groups,Section13.27,tags06XP–06XV. — Definition13.27.1; Lemmas13.27.2 and13.27.5–6; Yoneda extension comparison and long exact sequences,pp87–90.

Field decisions already recorded: arXiv2612.00265v1 — Exclude new analytic-ring and HKR theorems from reliance in the elementary derived-functor bridge; separate advanced framework

### 112. Exterior operations, K-theory and G-theory — `sec:k-theory-bridge`

- **W-R31** (119/198–199,205,217–219,227–228;63/097(mathematical lead only); writer: root). Exterior powers define λ operations, while coherent G-theory and vector-bundle K-theory have different homotopy-invariance hypotheses. Worked computation: Compute λ_t(L⊕M)=(1+[L]t)(1+[M]t), G0(A¹)=Z and the regular-case K0 comparison, then isolate the singular-ring caveat.

Literature already read: Weibel, C. A. (2013). The K-book: An introduction to algebraic K-theory. — ChapterI Theorem2.7/Exercise2.8 pp12–14 and Theorem3.10/Example3.10.1 pp21–24; ChapterII §4 pp25–29, §§6–7 pp49–56, Theorem8.5/8.7.8/8.8.1 pp79–83: patching, Picard cusp, lambda operations, G0 homotopy and projective bundles.; Köck, B., & Turner, J. (2026). Exterior power operations on relative K-theory. IMRN2026(23),rnag290. — Published Theorem6.4 and Proposition5.1; author-version Definitions1.1,2.3,3.3,5.3, Theorems4.2/5.4 and Proposition4.1, pp4–5,10–25.; Harris, T., Köck, B., & Taelman, L. (2017). Exterior power operations on higher K-groups via binary complexes. Annals of K-Theory2(3),409–449. — Proposition5.11/Lemma5.13 and Theorem8.5/Corollary8.6/Theorem8.18; full proof ranges author-version pp18–22,26–33 with AppendixA pp34–35.

Field decisions already recorded: Köck–Turner2026; DOI10.1093/imrn/rnag290 — Include relative exterior-power theorem and redundant product axiom with constructions, proof mechanism and field-extension example; Kim2026; arXiv2611.05111 — Exclude new analytic affinoid K-theory invariance theorem from this algebraic bridge

### 113. Descent data and effective gluing — `sec:descent-bridge`

- **W-R32** (119/199–200,219; writer: root). Topoi and faithfully flat descent encode gluing of objects and coefficients, with formal definitions preceding representability claims. Worked computation: Descend a vector space along a finite Galois field extension by a semilinear cocycle and compute its invariant subspace and recovered scalar extension.

Literature already read: The Stacks Project Authors. (2026). Descent for modules,Section35.3,Tag023F. — Definition35.3.1; Lemmas35.3.2–8 andProposition35.3.9: cocycle, equalizer, augmented Amitsur complex and faithful-flat effectivity.; Perry, A. (2010). Faithfully flat descent for projectivity of modules. — Lemmas7.1–7.2,Theorem7.4, Lemmas9.2–9.5 andTheorem9.6,pp18–21; additional tensor-product criterion pp15–18.; Shaul, L. (2026). Formalization in Lean of faithfully flat descent of projectivity. — TheoremsI–II; Sections1–8, especially7.1–7.2,8.1–8.2 and final proj_faithfully_flat declaration pp18–21.

Field decisions already recorded: Shaul2026; arXiv2603.04376v1 — Include as2026 formalization of classical projectivity descent, with proof mechanism and exact absence of finite-generation hypotheses; Openmaths2026:Faithfully flat descent — Exclude as a new mathematical result and as proof authority; use original Stacks and Perry sources

### 114. Excellent rings and formal fibers — `sec:excellence-bridge`

- **W-R33** (119/200,219; writer: root). Excellent local algebra separates formal-fiber regularity, openness of regular loci and catenarity, making completion usable in geometry. Worked computation: Compute the completion k[x]_(x)→k[[x]], its regular formal fiber and the dimension formula, without treating this example as a proof of excellence for arbitrary rings.

Literature already read: The Stacks Project Authors. (2026). Excellent rings and G-ring permanence. — Definitions15.51.1,15.48.1,10.105.3; entireSection15.53,especially15.53.2–6; full proof Proposition15.51.10.; Ma,L.,McDonald,P.M.,R.G.,R.,andSchwede,K. (2026). The Briançon–Skoda theorem for pseudo-rational and Du Bois singularities and uniformity in excellent rings. — Theorem2.2 pp5–8; Lemma3.9/Theorem3.12 pp9–10; Lemma5.1/Theorem5.3 pp17–21;Corollaries5.4/5.6 pp21–22.; Asgharzadeh,M. (2026). Descent along flat composed with radicalization. — Theorems1.2=4.2 and1.5; Lemma5.1,Propositions5.2/5.4/5.6 andExample5.8,pp10–15.; Huneke,C.,andRaicu,C. (2014). Introduction to uniformity in commutative algebra. — Section3 pp13–15: uniformity distinction, conductor computation,Conjectures21–22,Theorems23–24 and test-element cancellation argument.

Field decisions already recorded: Asgharzadeh2026;arXiv2609.24577v3 — Include mixed-characteristic counterexample and prime-rank positive theorem with precise quotient characteristic and rank-unit hypotheses; Ma–McDonald–R.G.–Schwede2026;doi10.1017/fmp.2026.10035 — Include uniformity theorem and full architecture of new coefficient argument; Isobe2026;arXiv2606.09016 — Exclude from mathematical reliance; strict-closure finite-generation extension not needed for this chapter; Kimura2026;arXiv2610.29309 — Exclude from mathematical reliance; Betti-growth and curvature developments beyond the chosen completion/excellence examples; Luo–Polstra2026;arXiv2611.25974 — Exclude from this bridge; effective symbolic-topology refinements are outside its formal-fibre and uniform-integral-closure scope

### 115. Proper analytic families, duality and moduli — `sec:analytic-moduli-bridge`

- **W-R34** (119/202–204,223–225; writer: root). Proper direct images, relative Picard or Douady spaces and duality solve different finiteness and parameter problems. Worked computation: For P¹ over a base, compute the direct images of O(d) and the Picard components, then identify the infinitesimal deformation group H¹(O).
- **W-M063** (66/002topic9; writer: root). Analytic duality is separately proposed. Worked computation: Explain a compact complex curve as an example where a precise dualizing object must be stated.

### 116. Flat cohomology and characteristic-p coefficients — `sec:fppf-cohomology`

- **W-M055** (66/002topic1; writer: root). The list asks for general fppf cohomology and a crystalline connection. Worked computation: Compare μp in characteristic p in the fppf and étale topologies, with the exact statement independently sourced.

Literature already read: StacksProject2026, Kummer theory and quasi-coherent cohomology — Fppf Kummer exactness, line-bundle pairs, affine additive vanishing and topology independence; Mondal–Olsson2604.16066v1, Height1groups and prismaticF-gauges — Height-one Hoobler complex Theorems1.4/1.8 and required Cartier-dual convention

Field decisions already recorded: Mondal–Olsson2604.16066v1 — Inbookwithscopequalification; Kundu2605.01984;Booher2601.14006 — Notinthissection; Current flat-cohomology and crystalline searches — Retain finite-flat and divided-power hypotheses; no theorem inferred from titles

### 117. Finite flat duality over local and global fields — `sec:fppf-duality`

- **W-M056** (66/002topic2; writer: root). Local/global fppf duality is posed as a separate task depending on Néron theory. Worked computation: Explain on a finite flat group scheme what additional dual object and cohomological pairing would have to be specified.

Literature already read: Milne, ArithmeticDualityTheorems2nded(2006),with2025errata — Finite-flat localduality,integralannihilators,andfinite-fieldcurveglobalduality; Demarche–Harari, Artin–Mazur–Milneduality(2019) — Compact-supportcone and chain-levellocal/globalpairing compatibility; Lazda2610.21622v2(10Nov2026) — DerivedlocaldualityTheorem8.1 andintegralTheorem9.3 for lisseD-moduleF-gauges; Burns–Kakde–Kim2026, comparisonparagraph — Removalofp>2restrictioninflat/crystallinesyntomiccomparison

Field decisions already recorded: Lazda2610.21622v2 — Inbook; Demarche–Harari2019;Milne2025errata — Inbook; Current flat-cohomology and crystalline searches — Retain finite-flat and divided-power hypotheses; no theorem inferred from titles

### 118. Connections, divided powers and crystals — `sec:crystals-bridge`

- **W-R35** (119/202–203,206,222,224–225,228; writer: root). Flat connections, divided powers and crystalline thickenings organize infinitesimal transport, while characteristic p introduces new constraints. Worked computation: Compute rank-two nilpotent Taylor transport and its dual, P1 trace, affine crystalline nonseparated H1, and the reduced torsion-scalar detector.
- **W-M062** (66/002topic8; writer: root). Duality for differential-operator complexes, integrable connections and crystals changes the coefficient category. Worked computation: Compare a connection and its dual, keeping the differential complex and shifts explicit once sourced.

Literature already read: The Stacks Project Authors. (2026). Crystalline cohomology. — Definitions60.5.2/60.11.1; Proposition60.17.4 andLemma60.17.5; Lemma60.20.1,Propositions60.21.1–4,Examples60.22.1–2.; The Stacks Project Authors. (2026). de Rham cohomology. — Propositions50.20.4 and50.24.5, with all lemmas and proofs inSections20/24, pp46–50 and60–67.; Lau,E. (2026). Divided Dieudonné crystals. — Definitions5.1/8.11; Proposition6.3,Theorems6.6/7.6/7.9/9.3,Corollary9.5,Propositions8.15/10.5/10.10 andCorollary10.13.; GPT-6AstraandClaudeOpus5.5. (2026). A reduced counterexample to Grothendieck’s full-faithfulness question for Dieudonné crystals. — TheoremA,Lemma2.1,Proposition3.1,Lemmas4.1–2,Corollary5.1 andRemark5.2,pp2–7.

Field decisions already recorded: Current flat-cohomology and crystalline searches — Retain finite-flat and divided-power hypotheses; no theorem inferred from titles; Lau2026;arXiv1811.09439v2;doi10.1515/crelle-2026-0072 — Include divided classification, ordinary special cases and quantitative Hom bound; hexagon2611.01501v1 — Include reduced nonfullness claim and its complete mechanism as current continuation of workshop crystal programme; DAddezio2026;arXiv2610.15521 — Exclude from proof reliance; parabolicity developments are not needed for the explicit infinitesimal reconstruction comparison; Gardner–Madapusi;arXiv2412.10226 — Record adjacent syntomification classification lead; not used as a proof input in this divided-crystal bridge; TU-Darmstadt2026crystalline-seminar — Exclude from mathematical reliance; an announcement supplies no inspectable proof

### 119. Finite flat groups and deformation — `sec:finite-flat-bridge`

- **W-R36** (119/202–203,223–225; writer: root). Finite group schemes retain infinitesimal and imperfect-field structure; Cartier modules distinguish formal groups from p-divisible groups and make current specialization inequalities computable. Worked computation: Compute the three order-p Hopf algebras and duality, an imperfect nonsplit extension and wound group, and a two-variable family specializing multiplicative times additive to length-two Witt, including torsion dimensions and polygons.

Literature already read: Milne,J.S. (2017). Algebraic groups. — Chapter11, Propositions11.3–5,11.11–19 and11.40–46; finite Hopf duality, perfect-field structure and Dieudonne modules.; Conrad,B. (2016). Structure of solvable groups over fields. — Examples1.4/2.4, pp2 and7–8; explicit wound additive form over an imperfect field.; Zink,T. (1984). Cartier theory of commutative formal groups. — Theorems3.28,4.23,4.39,4.43–45,5.36/5.38; evaluation, structure equations, Cartier-ring base change and Witt decomposition.; Yang,Y. (2026). Cartier base change and specialization of smooth formal groups. — TheoremsA/B/C; Proposition4.1,Theorem4.2,Proposition5.2,Corollaries5.4–5 andSection6.

Field decisions already recorded: Current flat-cohomology and crystalline searches — Retain finite-flat and divided-power hypotheses; no theorem inferred from titles; Yang;arXiv2611.41437v1 — Include specialization inequalities, truncated base change, failures of full Witt base change and explicit families; Booher;arXiv2601.14006v1 — Exclude algorithm theorem from this bridge; explicit specialization is the continuation used; Hoff–Lau;arXiv2601.12565v2 — Record adjacent sheared-display classification lead without theorem reliance; Madapusi–Mondal;arXiv2509.01573v1 — Exclude derived finite-flat F-gauge classification from proof reliance in this classical formal-group bridge; Studnia;arXiv2611.37466 — Exclude finite-level CM endomorphism criterion; not needed for the explicit group-law comparison; Rosengarten2026;doi10.1007/s00209-026-04125-1 — Exclude extensions-of-unirational-groups result; imperfect-field example is proved directly from the classical source

### 120. Néron models and extension of morphisms — `sec:neron-models`

- **W-M065** (66/002topic11;003topic12; writer: root). Disjoint-piece schemes/groups, Néron functors over a DVR and extensions of Néron-model theory are separate model questions. Worked computation: Compare good and bad reduction of an elliptic curve as an illustrative problem, with no claim that the list proves representability.

Literature already read: Conrad, Néron models lecture 3 (2015) — Néron mapping property, local finite type tori, minimal regular elliptic models, Chevalley and inertia calculation; Lu (2026), Finiteness for Étale Fundamental Groups of Néron Models — Theorem1.1: finite arithmetic geometric kernel; pointed-cover and height proof; Raynaud (1985), Hauteurs et isogénies — Isogeny change of invariant differential Arakelov degree, étale case

Field decisions already recorded: Lu2607.00232v1 — Include Theorem1.1 with precise pointedness qualifications; Current approximation, Néron and Rosenlicht searches — Use Henselian/excellence and smooth-test hypotheses explicitly

### 121. Greenberg and Artin approximation — `sec:approximation-bridge`

- **W-M066** (66/003topic13; writer: root). Greenberg-functor approximation over complete or henselian noetherian local rings carries a later Artin-approximation annotation. Worked computation: Compare solutions modulo successive powers of a maximal ideal with an exact solution; distinguish approximation from equality of formal and convergent solutions.

Field decisions already recorded: Current approximation, Néron and Rosenlicht searches — Use Henselian/excellence and smooth-test hypotheses explicitly

### 122. Conductors and trace formulas — `sec:conductors-lefschetz`

- **W-M057** (66/002topic3; writer: root). p-primary conductor terms enter an Ogg–Shafarevich Euler-characteristic programme. Worked computation: Start with χ(C,Q_l)=2−2g and identify why ramification requires an additional conductor term.
- **W-M060** (66/002topic6; writer: root). Discrete étale and coherent Lefschetz formulas and Artin-representation comparisons are proposed. Worked computation: Contrast the inputs of a fixed-point trace formula for coherent and étale coefficients.

Literature already read: Raynaud (1966), Bourbaki 286 — Artin and Swan characters; complete Grothendieck–Ogg–Shafarevich proof; Milne, Lectures on Étale Cohomology — Graph–diagonal supertrace and transverse fixed-point criterion; SGA5 III.6, coherent Lefschetz appendix — Woods Hole formula and explicit Jacobian residue proof; Milne, Arithmetic Duality Theorems, III.8 — Finite-flat multiplicative Euler characteristic and line-bundle Frobenius kernel; Kedlaya, Fourier transforms and p-adic Weil II, arXiv v3 (2005) — Rigid-cohomological Euler characteristic and differential irregularity; Illusie (2026), Chronology and posterity of SGA5 — Current literature orientation for local traces and higher-dimensional characteristic cycles

Field decisions already recorded: Illusie, Chronology and posterity of SGA5, DOI10.5802/crmath.841 — Context only; Saito, Ramification Groups of Local Fields, chapter8, DOI10.1017/9781009617567.013 — Not a proof source; Current conductor and arithmetic-duality searches — Preserve properness, compact support, coefficient and ramification hypotheses

### 123. Duality on arithmetic schemes — `sec:arithmetic-duality`

- **W-M061** (66/002topic7; writer: root). Global duality over finite-type integer schemes is a distinct arithmetic goal. Worked computation: Use Spec Z as an organizing example and list the local/infinite-place terms requiring a precise duality theorem.

Literature already read: Milne, Arithmetic Duality Theorems, II.3 — Arithmetic curve duality for constructible sheaves, Ext formulation and finite-cover induction; Geisser–Schmidt (2018), Poitou–Tate duality for arithmetic schemes — General cycle duality, regular Tate-twist reduction, restricted products, higher Poitou–Tate sequence; Demarche–Harari (2019), §5 — Number-field finite-flat duality reduction to étale Artin–Verdier and local duality; Milne (2026), Arithmetic Duality — Idèle Ext-sequence mechanism and finite-S form of global duality

Field decisions already recorded: Feng2602.15629 — Adjacent lead, not used; Li–Niziol–Reinecke–Zavyalov2609.12110 — Adjacent lead, not used; Milne, Arithmetic Duality — Bounded use; Beshenov, Weil–étale cohomology and duality for arithmetic schemes in negative weights — Adjacent lead excluded from finite-coefficient arithmetic-duality proof; Current conductor and arithmetic-duality searches — Preserve properness, compact support, coefficient and ramification hypotheses

### 124. Homotopy types associated with topoi — `sec:topos-homotopy`

- **W-M068** (66/003topic15; writer: root). Homotopy types of topoi, infinitesimal homotopy, Hurewicz, exact sequences and comparisons require multiple theories. Worked computation: Use a classifying topos to motivate homotopy invariants, marking the Artin–Mazur/Quillen annotations as historical.

Literature already read: Lehner (2026), Shape Theory of Infinity-Topoi — Shape, pro-left adjoints, Cech descent, continuity under compact/perfect inverse limits; Carchedi (2021), On the étale homotopy type of higher stacks — Finite-type complex-scheme profinite comparison via finite local systems and Postnikov towers; Hatcher, Algebraic Topology, Chapter4 — Connectivity range of Hurewicz, cellular degree proof and natural homomorphism; Stacks Project, Tag04DY — Universal homeomorphism invariance of small étale sites and cohomology

Field decisions already recorded: Lehner2608.17525v1 — Include bounded exact continuity theorem; Maruyama2612.00624 — Adjacent lead, not used; Current representability and homotopy searches — Use classical hypotheses; current six-operation results are bounded adjacent leads

### 125. Quotients, descent and fields of moduli — `sec:algebraic-spaces`

- **W-M071** (66/003topic18; writer: root). Artinian quotients and effective flat descent remain separate from a cancelled general field-of-moduli construction. Worked computation: Explain descent data and the distinction between an isomorphism class with field of moduli and an effective model.

Field decisions already recorded: Current representability and homotopy searches — Use classical hypotheses; current six-operation results are bounded adjacent leads

### 126. Ampleness beyond divisors — `sec:higher-ampleness`

- **W-M072** (66/003topic19; writer: root). Ampleness for cycles of arbitrary dimension is proposed. Worked computation: Compare the familiar divisor notion with the additional definition needed for higher-dimensional cycles.

Literature already read: Ottem (2012), Ample subvarieties and q-ample divisors — Blow-up definition; characteristic-zero normal/complement criterion; ample complete intersections; rational Lefschetz; Fulger–Lehmann (2017), Positive cones of dual cycle classes — Pliant cone, pullback/product and effective/nef properties, ample intersections in interior

Field decisions already recorded: Current higher-ampleness search — No direct newer replacement identified by these queries; Current cycles, ampleness and adelic searches — Distinguish higher flag adeles from adelic Picard monoids and universal cycles

### 127. Vanishing on homogeneous spaces — `sec:homogeneous-vanishing`

- **W-M073** (66/004topic20; writer: root). Vanishing on homogeneous spaces is a separate programme item. Worked computation: Use projective space to motivate a precisely indexed line-bundle cohomology example, requiring a sourced theorem.

### 128. Chow groups and refined pullback — `sec:intersection-bridge`

- **W-M077** (66/004topic23; writer: root). Chow groups modulo rational equivalence and pullbacks to regular targets require an intersection-theoretic framework. Worked computation: Compute pullback of a Cartier divisor and explain what must replace it for a general cycle.

Literature already read: Kleiman, S. L. (1968). Algebraic cycles and the Weil conjectures. In Dix exposés sur la cohomologie des schémas (pp.359–386). — Adequate and tau equivalence; algebraic/homological/numerical implications; Lefschetz, positivity and numerical motive consequences.

### 129. Comparing equivalence relations on cycles — `sec:equivalence-cycles`

- **W-M078** (66/004topic24; writer: root). Threefold numerical/tau-equivalence and fourfold numerical/homological equivalence are different questions. Worked computation: Preserve the undefined historical tau convention; the Griffiths negative annotation addresses only the first question.

Anchored results: `E:RESEARCH_SA22_run2:B:tau` at 66/4.

Literature already read: Kleiman, S. L. (1968). Algebraic cycles and the Weil conjectures. In Dix exposés sur la cohomologie des schémas (pp.359–386). — Adequate and tau equivalence; algebraic/homological/numerical implications; Lefschetz, positivity and numerical motive consequences.; Ceresa, G., & Collino, A. (1983). Some remarks on algebraic equivalence of cycles. Pacific Journal of Mathematics,105(2),285–290. — SectionIII(3.3): the line classes on a very general quintic are integrally independent modulo algebraic equivalence; supplies non-torsion tau obstruction.

Field decisions already recorded: Ceresa–Collino1983; Kleiman1968; SA22 B:tau — Use exact non-torsion algebraic-equivalence obstruction, not merely nonzero Abel–Jacobi image

### 130. Products of zero-cycles and the Albanese kernel — `sec:albanese-kernels`

- **W-M079** (66/005topic25; writer: root). Products of algebraically trivial cycles and Albanese-kernel zero-cycles are distinct problems. Worked computation: For (p−p0)×(q−q0), compute zero projections and Albanese class while explaining why rational triviality is a separate assertion.

Literature already read: Mumford, D. (1969). Rational equivalence of0-cycles on surfaces. Journal of Mathematics of Kyoto University,9(2),195–204. — Trace of holomorphic forms vanishes on a family of rationally equivalent zero-cycles; countability and isotropic dimension produce large Albanese kernels.

Field decisions already recorded: Mumford1969; Alexandrou2602.13435v2 — Classical trace-form argument used; new theorem withheld until proof inspection; Current cycles, ampleness and adelic searches — Distinguish higher flag adeles from adelic Picard monoids and universal cycles

### 131. Rosenlicht constructions in families — `sec:relative-rosenlicht`

- **W-M080** (66/005topic26; writer: root). Relative Rosenlicht theory over arbitrary bases is proposed. Worked computation: Identify the additional base-change and representability data absent from the programme line.

Literature already read: Milne (2013), A Proof of the Barsotti–Chevalley Theorem — Field structure theorem, Rosenlicht almost-complement and boundary induction; Dhillon–Nasserden (2026), Finite extensions of abelian schemes and duality for commutative group stacks — Quasiabelian normalization, polarization quotient, finite-flat pushout, fibre thickness, proper commutative finite-kernel theorem

Field decisions already recorded: Dhillon–Nasserden2609.02826v1 — Include the proper DVR group structure and quasiabelian proofs; Current approximation, Néron and Rosenlicht searches — Use Henselian/excellence and smooth-test hypotheses explicitly

### 132. Adeles along flags — `sec:higher-adeles`

- **W-M081** (66/005topic27; writer: root). Higher-dimensional adeles and local Jacobians are proposed. Worked computation: Compare a one-dimensional chain of local fields with a surface flag as a motivation, not a result of the page.

Field decisions already recorded: Current cycles, ampleness and adelic searches — Distinguish higher flag adeles from adelic Picard monoids and universal cycles

### 133. Motives over arithmetic bases — `sec:arithmetic-motives`

- **W-M082** (66/005topic28; writer: root). A categorical theory of motives over finite-type integer schemes closes the list. Worked computation: Use the tensor-category question in topic22 to explain what a motivic realization would have to preserve.

Field decisions already recorded: Current cycles, ampleness and adelic searches — Distinguish higher flag adeles from adelic Picard monoids and universal cycles; Current representability and homotopy searches — Use classical hypotheses; current six-operation results are bounded adjacent leads

### 134. The separate local foundations behind the programme — `sec:foundations-programme`

- **W-M076** (66/004reminder; writer: root). Resolution, purity, local biduality/finiteness, regular base change, affine cohomological dimension, Grauert finiteness and rigid analysis are independent reminder strands. Worked computation: Give a dependency diagram only after exact theorem hypotheses are established; the source arrows are a programme, not implications already proved.
- **W-M083** (43/118; writer: root). Fifteen cancelled topics survive as mathematical programme evidence: flat base change; limits/constructibility; regular maps; flat finite presentation; regular immersions; dimension; universal openness; differential calculus; simple morphisms; étale/unramified; fibers; hyperplanes; infinitesimal extensions; Grassmann/algebraic spaces; forms/duality. Worked computation: Use a regular immersion of affine space and an étale map to explain why these are different local conditions; recover historical terminology before giving an equivalence.

### 135. Six seminar leads and the hypotheses they require — `sec:seminar-leads`

- **W-M084** (134-2/091; writer: root). Six cancelled abstracts concern K3/periods, Conley–Zehnder, Nikulin lattices, orbit-method Plancherel, inner functions on balls and geophysical attractors. Worked computation: A nonintegral torus translation is isotopic to the identity and fixed-point-free; z1 on a higher-dimensional ball is not an inner function. Both examples detect missing hypotheses.

### 136. Hilbert, Picard and representability criteria — `sec:representability-bridge`

- **W-R39** (119/206–207,229–231; writer: root). Hilbert, Picard and quotient functors require a sequence of deformation, effectiveness and algebraization hypotheses. Worked computation: Identify the Hilbert functor of one point of P¹ with P¹ and compute its tangent space Hom(I,O_Z), then distinguish this elementary case from a general Artin criterion.
- **W-M070** (66/003topic17; writer: root). Relative curve Picard representability/separatedness is crossed out and marked solved. Worked computation: Use a smooth proper curve and its degree-zero Picard variety to distinguish the question from its later status annotation.

Field decisions already recorded: Current representability and homotopy searches — Use classical hypotheses; current six-operation results are bounded adjacent leads

### 137. Étale finiteness and wild counterexamples — `sec:etale-finiteness`

- **W-R40** (119/207–208,230–232; writer: root). Étale coefficients and Lefschetz theorems have proper, tame and prime-to-p finiteness conditions that fail for wild affine curves. Worked computation: Construct Artin–Schreier covers y^p−y=x^m for p∤m and use pole orders to prove independence of their H¹ classes on A¹.

Field decisions already recorded: Current conductor and arithmetic-duality searches — Preserve properness, compact support, coefficient and ramification hypotheses

### 138. Riemann–Roch in explicit calculations — `sec:riemann-roch`

- **W-R41** (119/207,230; writer: root). Riemann–Roch compares proper pushforwards through characteristic classes and contains Euler-characteristic formulas as explicit computations. Worked computation: On P¹ calculate ch(O(d))=1+dH and td(TP¹)=1+H, integrate to d+1, and match the separate H0 and H1 dimensions for all integers d.
- **W-M058** (66/002topic4; writer: root). Étale Riemann–Roch, higher Artin representations and Euler characteristics of proper covers are separate requested formulas. Worked computation: Compute the unramified curve-cover Euler characteristic and mark the extra data needed for nonconstant or ramified coefficients.
- **W-M064** (66/002topic10; writer: root). Pseudocoherent Riemann–Roch in algebraic and analytic settings points toward SGA6. Worked computation: Use a finite locally free resolution to explain what pseudocoherence adds; consult the cited theorem before asserting a formula.

### 139. Connections, local systems and regular holonomic modules — `sec:riemann-hilbert`

- **W-M054** (156-9/112,110; writer: middle). Derived-category Riemann–Hilbert, regularity and a D-module Fourier transform are meaningful historical leads without definitions on the pages. Worked computation: Formulate categories, variance and shifts from a public primary theorem before giving a connection/local-system example; do not treat attribution prose as a proof.

Literature already read: Kashiwara, The Riemann–Hilbert problem for holonomic systems (1984) — Precise left-D-module/contravariant solution convention, regularity definition and main proof architecture; Ito, Another proof of the Riemann–Hilbert correspondence for regular holonomic D-modules (2026) — Sheaf-type criterion Lemma3.4 and regular correspondence Theorem3.5; algebraic boundary qualification checked againstLemma3.10; Sato–Kawai–Kashiwara, Microfunctions and pseudo-differential equations (1973) — Bibliographic identification only; no transform theorem imported

Field decisions already recorded: Ito, doi10.1007/s44007-026-00210-3 — further-direction lead, not yet used as theorem; Wiersig, arXiv2609.24123 — not used as theorem; Ito, doi10.1007/s44007-026-00210-3 — In book; supersedesearlierabstract-onlyentry; Petukhov–Sulimov2610.35447;Kudomi–Takeuchi2409.00423 — Not in book; Mahmutçepoğlu2611.21166v1 — Not in book

### 140. Degeneration, monodromy and limiting structure — `sec:degeneration-bridge`

- **W-R42** (119/208–209,231–232; writer: root). Monodromy, semistable degeneration and limiting filtrations connect abelian families to motives without automatically proving standard conjectures. Worked computation: Use the Tate curve to compare a multiplicative special fiber, a rank-one monodromy operator and the extension structure of its Tate module.

### 141. Formal functions, GAGA and the cohomological synthesis — `sec:cohomology-history`

- **W-M085** (157-4/274,272; writer: root). Retrospective leads connect Weil-conjecture cohomology, Lefschetz/Hodge, topoi, étale/l-adic theories, motives/crystals, formal functions, GAGA/FAC and descent. Worked computation: Use a proper morphism to explain what hypotheses a formal-functions theorem would need; the memoir supplies no such complete statement.

## Tensor categories, motives and current arithmetic

### 142. Reconstruction from a fiber functor — `sec:tannakian-reconstruction`

- **W-R16** (119/070–072; writer: root). Matrix coefficients reconstruct a coalgebra, tensor structure a bialgebra and rigidity a group; an internal-Hom phrase cannot replace duals. Worked computation: Reconstruct Gm from finite Z-graded vector spaces and the multiplicative affine line from nonnegative gradings, computing the missing inverse of the degree-one object.
- **W-R17** (119/071–073; writer: root). Full faithfulness, subobject closure and subquotient generation distinguish faithfully flat group maps from closed immersions. Worked computation: Compare restriction along Gm→GL2 via diag(t,t^−1) with the quotient GL2→PGL2, describing the representations detected in each direction.
- **W-M075** (66/004topic22; writer: root). Rigid tensor abelian categories, groups/gerbes and motives lead to Tannakian reconstruction. Worked computation: Compute the fiber functor on finite-dimensional representations of Gm and recover its weight decomposition.

Literature already read: Milne, J. S. (2026, November7). Tannakian categories. Almost final version. — Neutral reconstructionII3.1–3.30; II5.1; torsorsII8.1–8.7; IV10.2 proof10.5; gerbe reconstructionV2.1–3.16; polarizations and Tate triplesVI3–13.4. Compatibility and central-square neutrality assertions corrected as separately checked.; Saavedra Rivano, N. (1971). Représentations linéaires de schémas en groupes affines. CRAS272,258–261. — Matrix-coefficient reconstruction and group-morphism criteria, full four-page public offprint.

Field decisions already recorded: Milne Tannakian categories — Use precise reconstruction, gerbe and Tate-triple statements; qualify compatibility criterion

### 143. Fiber functors, torsors and gerbes — `sec:fibre-gerbes`

- **W-R18** (119/071,074–077; writer: root). Tensor isomorphisms form torsors and the gerbe of fibre functors records descent information absent from a single representation category. Worked computation: Describe the functor of square roots of a scalar as a μ2-torsor, and use a slope-1/2 isocrystal to display a division endomorphism algebra incompatible with a naive rational grading model.
- **W-M067** (66/003topic14; writer: root). Topos structure, fiber-functor existence and representable stacks form a programme. Worked computation: Explain why a fiber functor is additional data and connect to the actual neighborhood construction in48.

Literature already read: Milne, J. S. (2026, November7). Tannakian categories. Almost final version. — Neutral reconstructionII3.1–3.30; II5.1; torsorsII8.1–8.7; IV10.2 proof10.5; gerbe reconstructionV2.1–3.16; polarizations and Tate triplesVI3–13.4. Compatibility and central-square neutrality assertions corrected as separately checked.; Saavedra Rivano, N. (1971). Tensor-catégories et dualité de Tannaka. CRAS272,389–392. — Gerbes of fibre functors, general-base ind construction, Tate quotient; full four-page public offprint.

Field decisions already recorded: Milne Tannakian categories — Use precise reconstruction, gerbe and Tate-triple statements; qualify compatibility criterion

### 144. Weil forms and compatible polarizations — `sec:tannakian-polarizations`

- **W-R19** (119/062–065; writer: root). A Weil form, its compatibility class and a polarization are distinct positivity data; compact real forms govern their tensor-compatible choices. Worked computation: Compare a positive Hermitian form with its negative: their adjoint trace forms agree, but the orthogonal sum is incompatible; calculate the central 2-torsion twist.

Literature already read: Milne, J. S. (2026, November7). Tannakian categories. Almost final version. — Neutral reconstructionII3.1–3.30; II5.1; torsorsII8.1–8.7; IV10.2 proof10.5; gerbe reconstructionV2.1–3.16; polarizations and Tate triplesVI3–13.4. Compatibility and central-square neutrality assertions corrected as separately checked.; Deligne, P., & Milne, J. S. (1982/2022). Tannakian categories. Corrected online text. — Proposition4.6 sign/compatibility issue; Proposition4.11, Lemma4.15, Theorems4.16–4.17,4.22–4.25: semisimplicity, compact descent, general polarization classification and Hodge elements.; Milne, J. S. (2002). Polarizations and Grothendieck’s standard conjectures. — Proposition1.4 and Theorems2.1,3.3: polarization descent, Rosati trace positivity and signed primitive pairing.; Saavedra Rivano, N. (1971). Polarisations des catégories tannakiennes: cas homogène. CRAS273,1144–1147. — Weil forms, compatible classes, connected-band theorem and later general classification comparison.

Field decisions already recorded: Milne Tannakian categories — Use precise reconstruction, gerbe and Tate-triple statements; qualify compatibility criterion

### 145. Weights, parity and Tate objects — `sec:tate-triples`

- **W-R20** (119/066–069,077; writer: root). A weight grading, Tate object and parity element encode the signs needed for graded polarizations and ordinary Tannakian realization. Worked computation: Reconstruct (G0×Gm)/⟨(ε,−1)⟩, check the weight −2 Tate character and the symmetry sign on a weight-one tensor square.

Literature already read: Milne, J. S. (2026, November7). Tannakian categories. Almost final version. — Neutral reconstructionII3.1–3.30; II5.1; torsorsII8.1–8.7; IV10.2 proof10.5; gerbe reconstructionV2.1–3.16; polarizations and Tate triplesVI3–13.4. Compatibility and central-square neutrality assertions corrected as separately checked.; Saavedra Rivano, N. (1971). Tensor-catégories et dualité de Tannaka. CRAS272,389–392. — Gerbes of fibre functors, general-base ind construction, Tate quotient; full four-page public offprint.; Saavedra Rivano, N. (1971). Polarisations des catégories tannakiennes: cas gradué. CRAS273,1246–1248. — Tate triples, central quotient and graded polarizations; central-square neutrality necessity fails independent GL2 check.

Field decisions already recorded: Milne Tannakian categories — Use precise reconstruction, gerbe and Tate-triple statements; qualify compatibility criterion

### 146. CM Hodge classes and their arithmetic consequences — `sec:abelian-motives-current`

- **W-R21** (119/062–077,208–209,230–232; writer: root). The historical polarization programme now connects to the 2026 CM Hodge theorem, rational specialization, full abelian finite-field Tate and the signed Hodge standard pairing. Worked computation: On a product of two elliptic curves compute the primitive divisor F1−F2 and its signed self-intersection; trace how algebraic projectors and polarization descent generalize that calculation.
- **W-M059** (66/002topic5; writer: root). Abelian varieties with extra endomorphisms motivate a refined Euler-characteristic question. Worked computation: Use an elliptic curve with an endomorphism to identify the added structure without claiming the list supplies its formula.

Literature already read: van Hoften, P., & Sempliner, J. (2026). The Hodge conjecture for CM abelian varieties. Hexagon2610.00259v2. — TheoremI; Lemma2.3.2 and Theorem2.3.4 pp7–8; Theorem3.1.11 p11; Proposition4.1.8 p15; Theorem4.0.2 p12; Lemmas4.2.7 pp17–18,4.2.9 pp20–21 and4.2.10 pp21–22, all full proofs.; Milne, J. S. (2026, November29). On the Hodge, Tate, and standard conjectures for abelian varieties. — Theorems2.1,3.1,3.6 and their implication chain; the primitive pairing retains the sign from the original2002 proof.; Milne, J. S. (2002). Polarizations and Grothendieck’s standard conjectures. — Proposition1.4 and Theorems2.1,3.3: polarization descent, Rosati trace positivity and signed primitive pairing.; Milne, J. S. (1999). Lefschetz motives and the Tate conjecture. — Theorems6.1 and7.1: character-kernel intersection and dimension comparison proving the Tate implication.; ChatGPT, & Claude. (2026, October13). Milne's rationality conjecture. Hexagon2610.00226v1. Contributor: Keerthi Madapusi. — Theorem1.1; Lemmas3.1–3.2; Proposition4.1, Lemma4.2, Theorem4.3, Corollary4.4; Theorem5.1 and AppendixA.1: full marked-transport and simultaneous-lifting proof.; Kleiman, S. L. (1968). Algebraic cycles and the Weil conjectures. In Dix exposés sur la cohomologie des schémas (pp.359–386). — Adequate and tau equivalence; algebraic/homological/numerical implications; Lefschetz, positivity and numerical motive consequences.; Hazama, F. (2003). On the general Hodge conjecture for abelian varieties of CM-type. PRIMS39(4),625–655. — Proposition6.5 p644; Theorem7.13 and Corollary7.14.1 p650; Theorem8.3 p655 with full §§7–8. Character coefficients repair the overstrong Lemmas7.11–7.12 already flagged in the2026 source.

Field decisions already recorded: 2610.00226v1 — Include as a preprint claim with complete proof explanation and explicit external lifting inputs; 2610.00259v2 — Include CM Hodge claim and full proof mechanism; established implications remain separately conditional on this input; Milne2026HTS — Include current implication chain; retain the signed primitive form from original2002 source; Hazama2003CM — Use auxiliary CM arrangement and codimension-two reduction; qualify false intermediate formulas already identified in2026 source

### 147. Which representations a profinite completion remembers — `sec:profinite-representations`

- **W-R37** (119/205,228; writer: root). A profinite completion remembers finite quotients, so representation-comparison statements need their exact finite-generation hypotheses. Worked computation: Show that Q has no nontrivial finite quotient but admits a nontrivial complex character, then state the precise published comparison theorem used in the programme.

Literature already read: Grothendieck, A. (1970). Représentations linéaires et compactification profinie des groupes discrets. Manuscripta Mathematica,2,375–396. — Theorem1.2 for finitely presented modules over arbitrary commutative rings; finite-generation hypotheses; proper stratified-module application.; Jang, W. (2026, November18). A faithful representation and profinite completion. arXiv2611.01672v2. — Theorems3.1 and4.1: Grothendieck pairs can change linearity; extended representations need not remain faithful.

Field decisions already recorded: Jang2611.01672v2 — Include as dated construction showing failure of faithfulness preservation

### 148. The punctured line and a faithful Galois action — `sec:anabelian-bridge`

- **W-R28** (119/138–143,208,230–232; writer: root). The faithful outer Galois action on the thrice-punctured line is a concrete entry to anabelian geometry, distinct from characterizing its image. Worked computation: Describe a dessin as a finite permutation pair, use Belyi descent to explain the faithfulness mechanism, and distinguish arithmetic from geometric fundamental groups.

Literature already read: Guillot, P. (2014). An elementary approach to dessins d’enfants and the Grothendieck–Teichmüller group. Enseign.Math.60,293–375. — Theorems2.8,2.17,4.8,5.4,5.17–5.21 and Lemma5.10; exact pages refer to59page author preprint.; Köck, B. (2014). Belyi’s theorem revisited. arXivmath/0108222v2. — Theorem2.2 pp7–8; Proposition3.1 pp9–10; Theorem3.3 and Lemmas3.5–3.6 pp10–11. Full Belyi construction and marked descent.; Carlson, M., Haine, P.J., & Wolf, S. (2024). Reconstruction of schemes from their étale topoi. Author preprint; published2025 Selecta31,65 with revised title. — Theorem4.1, Proposition4.8, Proposition4.14 and Theorem4.18 pp19–25: h-descent and point-function reduction. Use preprint numbering.; Carlson, M., & Stix, J. (2026, September20). The étale topos reconstructs varieties over sub-p-adic fields. arXiv2410.22474v2. — TheoremsA–F; Proposition3.17 in its introductory hyperbolic scope; Theorem4.1; Corollary5.7; Propositions6.4,6.8,6.11,6.15–6.16 and Theorem6.12, full proofs.; GPT-6 Astra. (2026, December4). Étale reconstruction over Galois fixed fields, after Carlson, Haine, Wolf and Stix. Hexagon2612.00381v1. — Theorem3.1 and Lemmas3.2–3.3 pp5–6; Theorem4.5 with Lemma4.1/Propositions4.2–4.3 pp7–10; Lemma4.7/Proposition4.8/Corollary4.9 pp10–11; relative Theorem1.5 via §§6–7 pp14–18. Claims, not refereed theorems.; Asayama, T. (2026, January15). Kummer-faithful fields with finitely generated absolute Galois group. arXiv2601.10298v1. — Theorem1.4 with entire §§2–3 proof pp3–16; toral powered-root estimate and affine abelian-division measure calculation. External independence and torsion inputs identified.

Field decisions already recorded: Current anabelian and Belyi searches — Explain the classical faithful action; do not identify all recent motivic anabelian claims with it; arXiv2410.22474v2 — Include both field and arithmetic-base reconstruction at the precise pinned/chivalrous scope; 2612.00381v1 — Include one-class criterion, number-field random fixed fields and central obstruction; include relative proof repair; subsequent henselian results excluded from reliance; arXiv2601.10298v1 — Include exact Kummer-faithfulness input and its measure-proof mechanism; arXiv2608.21232v1 — Exclude separate family-of-hyperbolic-curves theorem from reliance because the topos theorem already supplies the selected arithmetic-base bridge; arXiv2604.24898 — Exclude separate elementary-anabelian-variety and stable cohomological injection theorem from this concrete punctured-line/topos treatment; arXiv2609.19053 — Exclude contemporary double-star enumeration and extremal Belyi degree claims; classical polynomial example suffices

### 149. Zeta functions, weights and the certified Dirichlet GRH proof — `sec:zeta-current`

- **W-R38** (119/206,229–230; writer: root). Compactly supported cohomology makes finite-field zeta functions rational; duality, weights and number-field RH are separate assertions with different proofs. Worked computation: Compute Z(P¹/Fq,t)=1/((1−t)(1−qt)), identify the two Frobenius eigenvalues, and explain the certified 2026 Dirichlet-GRH reduction through its weighted prime sum.

Literature already read: Kleiman, S. L. (1968). Algebraic cycles and the Weil conjectures. In Dix exposés sur la cohomologie des schémas (pp.359–386). — Adequate and tau equivalence; algebraic/homological/numerical implications; Lefschetz, positivity and numerical motive consequences.; Alpöge, L., & Claude. (2026). Short proof and Lean formalization of Dirichlet GRH. — Current certified standing and the reduction to a one-sided prime-sum bound; no local rebuild of the entire project.

Field decisions already recorded: GRH Lean FRO/Mathlib announcement; Sutherland verification; grh-lean — Treat RH and Dirichlet GRH as proved in the supplied present, with exact family scope

## Documents and the making of the reference work

### 150. Bibliographies as leads and witnesses — `sec:bibliography-history`

- **W-M089** (24/077;43/085,087,105;45/043;37/007; writer: middle). Bibliographies separately point to arithmetic geometry, algebraic topology and early analysis; the SGA preface documents publication history. Worked computation: Check author/title/year/page metadata against primary publications before citation; bibliography entries do not imply their proofs were supplied.

Literature already read: Grothendieck1956Fredholm, publisher bibliographic record — Metadata only: BSMF84,319–384,DOI10.24033/bsmf.1476; Weil1951Arithmetic, publisher issue record — Correct identification of43/085 title/page range: Annals53(3),1951,412–444; Atiyah1957Connections, primary article metadata — Completion of incomplete43/105 citation; Swan1960Induced representations, author bibliography — Titled forthcoming45/043 entry identified; Grothendieck1955Memoirs16, publisher contents — Separately paginated chapters; no unsupported total-page correction; SGA1 publisher record — Seminar1960/61 distinct from printed1971and electronic2006 dates

### 151. Documentary limits and mathematical provenance — `sec:documents`

- **W-EARLY-48** (57/036–042,082,084;60/014,018;64/041,124,127;93/027,057,059,061,063,065,067,069,070; writer: early). How reused documents, notices and covers delimit mathematical evidence without importing private content or treating a substrate date as the date of adjacent mathematics. Worked computation: Compare a printed date on an administrative sheet with the absence of a date for the mathematical annotation; explain why a talk title supplies no proof of the advertised algorithm.
- **RD69** (113:005,007,009,011;115:005,007,013; writer: documents). Machine output, finite-element preprocessing and job-control success codes are different kinds of evidence from a numerical solution or mathematical certificate. Worked computation: Under explicit conforming-disk triangulation assumptions V=75,F=116 imply E=190 and boundary-edge count 32; explain why the log alone does not establish those assumptions or a PDE solution.
- **RD70** (135:004,006,034,037;136:118,120;157-1:108,125,127,129,131;157-3:all;158:all;162-1:all;134-8:all;79:all;83:personal documentary ranges; writer: documents). Reused sheets, dated notices, bibliographies, poems, decorative graphics and private correspondence establish provenance and dates only within their actual scope. Worked computation: Contrast an explicit event date with an undated mathematical face, and a seminar title or lending-list title with a theorem; no private personal content or passages are selected.
- **W-R54** (119/194–195,242–281,303–316;63/097; writer: root). Teaching notes, institutional essays, correspondence and bibliographies establish provenance without supplying unproved mathematical conclusions. Worked computation: Distinguish a dated covering letter from the undated mathematics on reused paper, and separate a bibliographic lead from a checked theorem; no private personal material is reproduced.
- **W-M090** (105/006–044;106/005–017;107/005–026; writer: middle). Machine logs, compilation banners, plotting input and a bitwise-AND routine are documentary computations, not executed research proofs. Worked computation: Record the10 plotting points and compute1100 AND1010=1000, while keeping compilation errors and absent program output explicit.
- **W-M091** (24/076;74;81;126;80;78;67;77;70;116;117;118;53;156-8;156-9/114;157-5/006–012; writer: middle). Private letters, accounts, evaluations, administrative notices and memoir prose receive explicit coverage with identifying/private content excluded from publication. Worked computation: No invented mathematical model is extracted from a thesis title or account sheet; neutral documentary descriptions preserve coverage without publishing private details.
- **W-M092** (139/002,003;75; writer: middle). The medal is a documentary object with an inscription; cote75 has no supplied source pages. Worked computation: Do not infer mathematical claims from medal coordinates or broad catalogue tags; retain the French inscription if illustrated and record the missing-cote discrepancy.

Literature already read: IBM z/OS documentation, Scanning JCL for errors (non-APPC) — Meaning of TYPRUN=SCAN only; IBM z/Architecture Principles of Operation, SA22-7832-14 — L load opcode58 and N logicalANDopcode54, bounded instruction comparison

Field decisions already recorded: arXiv:2611.31211; Verifying the outputs of PDE solvers: From finite elements to neural surrogates — not used; Segura, Obstruction-aware tetrahedralization for CAD-to-simulation pipelines; SSRN6830311 — not used; Gentile, grothendieck-ocr; https://github.com/ivan-gentile/grothendieck-ocr — not used as source-text or accuracy authority; Gentile, la-longue-marche; https://github.com/ivan-gentile/la-longue-marche — not used as source-text or accuracy authority; Commutator-IO/grothendieck-project, public archive workbench README — not used as source-text authority; CSG Istituto Grothendieck transcription catalogue; https://csg.igrothendieck.org/transcriptions/ — not used as proof source; Modern LaTeX Editions of Public-Domain Mathematics Manuscripts; Zenodo20459634 — not used; AI-run modern LaTeX manuscript workflow and replication packet; Zenodo20611670 — not used; Interlanguage and mathematical translation methodology sidecar; Zenodo21764482 — not used; zbMATH scanned-review processing article; https://ems.press/content/serial-article-files/53583 — not used; Palomar Grothendieck working-notes project; Hua2611.00125 — Investigate as a direct current parallel project; do not infer certificate status from README

## Page-record assignment appendix

The page-level map remains the reader-authored `READING.tsv`. The following normalization maps its earlier working labels to the definitive section labels above; it changes no semantic reading. A page may feed several sections. Documentary exclusions remain explicit reasons rather than fabricated mathematical treatments.

| Working label or range | Definitive assignment |
|---|---|
| cote60 local algebra; cote57/60 divisors | `sec:orders-local-algebra`; `sec:module-divisors` |
| documents-reader local algebra and divisors | `sec:local-models`; `sec:cartier-divisors` |
| cote62 valuation pages | `sec:valuation-extensions` |
| cote63 elliptic models and integral modular forms | `sec:elliptic-formulary`; `sec:elliptic-moduli`; `sec:modular-forms` |
| cote133 graded algebra | `sec:graded-brauer` |
| `sec:graphs-surfaces` | `sec:graph-embeddings` |
| `sec:module-duality` | `sec:dvr-duality`; `sec:valuation-modules` where appropriate |
| `sec:cohomological-descent` | `sec:cohomological-comparison` |
| cote35 torsor lead | `sec:formal-groups` and `sec:quotients` |
| cote66 and the programme pages | The individually assigned thematic entries W-M055–W-M086 above, plus the programme entries W-R28–W-R42 |

## Audit assignments

The documents reader audits the first section and subsequently the root writer’s raw-page contributions. The root writer audits middle and documents sections; the middle writer audits early sections after the pilot and selected root contributions. Additional cross-review is assigned by statement expertise, always to a nonauthor. Audit rows must check actual prose and actual pages, not merely labels or record presence. After repairs, the complete assembled book is read once as a specialist and once for explanatory continuity, followed by every-page inspection of both rendered PDFs.
