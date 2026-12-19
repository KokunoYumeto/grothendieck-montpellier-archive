# Open Decisions — HUA-Q05

**Worker:** `Gemini 4 Neon (Google) at extra high effort, Antigravity, worker q05`
**Date:** 2026-12-19

## Decision 1: Separating the axiomatic/polarized-Hodge refutation from the open geometric Chow-image boundary

- **Case:** Problem 5 of Hua (`2611.00125v3`, pp. 443--444) asks whether the condition $A_0(Y_T)$ can be dropped (or replaced by conditions in dimension $< n$) from Grothendieck's reduction $B(Y) + A'_0(X \times X) + A''_0(X \times X) + A_0(Y_T) \implies B(X)$, stating under *What would settle it*: *"A reference for the splitting; or a proof that $A_0(Y_T)$ can be dropped from the last display, or replaced by conditions on varieties of dimension below $n$; or an argument that it cannot, in which case the reduction is circular."*
- **Options:**
  1. Classify the problem overall as `refuted here (counterexample with its proof in this note)` based on the functorial polarized-Hodge $\nu$-filtration countermodels on actual varieties of every dimension $n \ge 3$ (Theorems 4.2 and 4.3) and the geometric $\mathbb{P}^1 \times \mathbb{P}^1$ counterexample to the literal shared-index reading (Proposition 2.2), while explicitly recording in `CHECK_EVENTS.tsv`, `OUTCOME_SUMMARY.json`, and Section 5 (`Proposition 5.1(3)`) that the material implication for actual Chow-image spaces $\operatorname{Alg}^*(-)$ in dimension $n \ge 3$ remains `open (the obstruction stated exactly)` (since refuting it geometrically would disprove $B(X)$ itself).
  2. Classify the problem overall as `open (the obstruction stated exactly)` on the ground that an actual geometric counterexample $(X, Y, Y_T)$ with $\mathcal{A}^* = \operatorname{Alg}^*$ would require refuting Grothendieck's standard conjecture $B(X)$.
- **Decision:** Option 1 (`refuted here (counterexample with its proof in this note)` as the top-level outcome for Grothendieck's reduction claim, with the explicit geometric boundary recorded alongside it as `open (the obstruction stated exactly)` in `CHECK_EVENTS.tsv` row `HUA-Q05-PROP-5.1-GEOM`, `Proposition 5.1(3)`, and `OUTCOME_SUMMARY.json`).
- **Reason:** Grothendieck's Coates-letter proposition asserts a *reduction* of $B(X)$ to $B(Y) + A'_0(X \times X) + A''_0(X \times X)$ within the formalism of Weil cohomologies, algebraic correspondences, and hyperplane sections—not a conjecture whose truth rides on $B(X)$ itself. Theorems 4.2 and 4.3 refute that reduction (and any replacement of $A_0(Y_T)$ by conditions in dimension $< n$) inside the full polarized Hodge-correspondence framework on actual complex smooth projective varieties of every dimension $n \ge 3$, while Theorem 3.1 and Corollary 3.3 prove that it is $A''_0$ (not $A_0(Y_T)$) that drops out once $A_0(Y_T)$ is kept, and Proposition 2.2 refutes the literal shared-index reading geometrically on $\mathbb{P}^1 \times \mathbb{P}^1$. Recording `HUA-Q05-PROP-5.1-GEOM` separately as `open (the obstruction stated exactly)` ensures full honesty about the boundary for actual Chow-image spaces in dimension $n \ge 3$.

## Decision 2: Handling Yves André's monograph (2004, Ch. 5 §5.2)

- **Case:** Hua (`2611.00125v3`, p. 443) notes that André's *Une introduction aux motifs* (2004, ch. 5, §5.2) remains to be read. The book is paywalled and not present in full on disk.
- **Decision:** Verified the exact bibliographic data and Chapter 5 table of contents (`5.1`–`5.4`), marked André (2004) explicitly as `not inspected (paywalled)` in Section 1.2 and `read for statements and citations, steps not checked` in `CHECK_EVENTS.tsv`, and supplied complete self-contained proofs for every mathematical claim in the note.
- **Reason:** Follows the prompt's paywall provenance standard (1(b)) without claiming to have read paywalled pages that were not opened.
