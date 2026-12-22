# Paper Gates Audit — HUA-Q05

**Paper:** `PROOF_OR_REPORT.tex` / `PROOF_OR_REPORT.pdf`
**Author / Worker:** `Gemini 4 Neon (Google) at extra high effort, Antigravity, worker q05`
**Date:** 2026-12-19

## Gate 0: Human provenance first
- **Status:** Pass (self-checked by worker `q05`; independent gate check by coordinator recommended before posting).
- **Evidence:** `PROVENANCE.tsv` covers `paper` and every numbered statement (`Proposition 2.1`, `Proposition 2.2`, `Theorem 3.1`, `Lemma 3.2`, `Corollary 3.3`, `Lemma 4.1`, `Theorem 4.2`, `Theorem 4.3`, `Proposition 5.1`). Title, abstract, and Section 1 name Grothendieck (question author, Montpellier cote 16 scan 050), Kleiman (1968 Theorem 2.13 / 1994 Proposition 4-3), and Voisin (2013 Remark 4.3 / 2016 Lemma 3.7). Michel Hua is cited solely via `Hexagon 2611.00125v3 (2026), Part II, Problem 5, pp. 443--444`, with zero repository citations and zero occurrences of `"his project"` or `"and contributors"`. AI-produced prior works (`Book II, Tome B`, `hexagon:2612.02987v1`, and the axis-positivity manuscript) are segregated in Section 1.3 and never treated as human provenance.

## Gate 1: A result somebody wants
- **Status:** Pass.
- **Evidence:** Directly answers Problem 5 of `2611.00125v3` (from Grothendieck's Coates letter, Montpellier cote 16 scan 050): proves that once $A_0(Y_T)$ holds it is $A''_0(T, Y_T)$ (and for very general/geometric generic $Y_T$, both $A'_0$ and $A''_0$) that drops out, and constructs a functorial polarized-Hodge countermodel on actual complex varieties of every dimension $n \ge 3$ showing $A_0(Y_T)$ cannot be dropped or replaced by conditions in dimension $< n$ within the polarized Hodge-correspondence framework.

## Gate 2: The idea
- **Status:** Pass.
- **Evidence:** Every proof longer than half a page (`Theorem 3.1`, `Lemma 3.2`, `Theorem 4.2`) opens with a dedicated `\paragraph{Outline of the proof}` stating the mechanism and human lineage in a few specialist sentences.

## Gate 3: The step it stands on, attacked
- **Status:** Pass (self-checked by worker `q05` with independent exact rational script; awaiting coordinator cross-check).
- **Evidence:**
  - Tested by exact rational computer verification (`scripts/verify_q05.py`) across:
    - Theorem 3.1 one-step identity on every Lefschetz position for $1 \le n \le 6$;
    - Theorem 4.2 full finite-dimensional graded-commutative Poincaré-duality realization ($n = 3$, with nonzero $H^3(X)$, nonzero totally symmetric cubic cup product $P^2 \times P^2 \to hP^2$, nonzero vanishing cohomology on $Y$ and $Y_T$, and three polarizations $(a,b) \in \{(1,1),(1,2),(3,5)\}$);
    - Theorem 4.3 realizations for $n = 3, 4, 5, 6$ and multiple polarizations.
  - Tested against known controls:
    - $n \le 2$ (where $B(X)$ holds unconditionally; Proposition 5.1(1));
    - literal shared-index Gysin condition on $\mathbb{P}^1 \times \mathbb{P}^1$ (which must fail; Proposition 2.2);
    - numerical equivalence $D(Y_T)$ (which forces $A_0(Y_T)$, explaining why $D(T)$ and $D(Y_T)$ necessarily fail in any countermodel while $D(X), D(Y), C_{\mathrm{K\ddot{u}nn}}, I$ all hold; Proposition 5.1(2));
    - odd-dimensional mixed product $X \times Y$ vs even square $X \times X$ (Remark 3.4);
    - $X = Z \times \mathbb{P}^1$ vs $\rho(X) = 1$ threefold $X \subset M$ (verifying that projection $X \to Z$ violates $\nu$ on a product while $\rho(X) = 1$ rules out all non-constant morphisms to lower-dimensional varieties).

## Gate 4: The right statement
- **Status:** Pass.
- **Evidence:** Theorem 3.1 holds for every smooth $Y_T \subset X \times X$ without generality hypotheses; Lemma 3.2 handles both geometric generic sections in arbitrary characteristic (including purely inseparable trace) and very general complex sections; Theorem 4.2 covers all varieties of dimension $\le 2$ and all algebraic morphisms $W \leftrightarrow X$ simultaneously; Theorem 4.3 covers every $n \ge 3$ and every ample product polarization $L_{a,b}$. No unused hypotheses are carried.

## Gate 5: Distance to the nearest known work
- **Status:** Pass (self-checked by worker `q05`).
- **Evidence:** Section 1.2 and Section 1.3 state explicitly the distance to Kleiman (1968 Thm. 2.13, 1994 §4), Grothendieck (1969), Voisin (2013 Rem. 4.3, 2016 Lem. 3.7), André (2004 Ch. 5 §5.2, marked `not inspected (paywalled)`), Charles (2013), Ramón-Marí (2008), and our prior AI manuscripts (Tome II.B Ch. 4, `hexagon:2612.02987v1`).

## Gate 6: A reader can use it
- **Status:** Pass.
- **Evidence:**
  - Self-contained quotable theorems (`Theorem 3.1`, `Corollary 3.3`, `Lemma 4.1`, `Theorem 4.2`, `Theorem 4.3`, `Proposition 5.1`).
  - Explicitly states what is not proved (Proposition 5.1(3) and Section 5 Remark).
  - Concise abstract (~208 words including LaTeX notation; ~165 prose words).
  - Title states the finding and names Grothendieck, Kleiman, and Voisin; identical in `\title{}` and `pdftitle`; no AI model in title.
  - Zero internal run names, keys, checkpoints, or series labels in the mathematical text.

## Gate 7: The right length
- **Status:** Pass.
- **Evidence:** 18 pages including full self-contained proofs of all six main statements and 16 checked references; no padding or repetition.

## Gate 8: The work it costs its readers
- **Status:** Pass.
- **Evidence:** Standalone note answering one focused open problem; main findings stated in the title, abstract, and Section 1.3; written in complete mathematical sentences with formulas where formulas carry the computation; passes full PDF check (0 errors, 0 undefined references/citations, 0 overfull boxes, 0 lines > 4pt past right edge).
