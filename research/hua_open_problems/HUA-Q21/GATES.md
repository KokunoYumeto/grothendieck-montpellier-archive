# Paper Gates Audit — HUA-Q21

**Paper:** `PROOF_OR_REPORT.tex` / `PROOF_OR_REPORT.pdf`
**Author / Worker:** `Gemini 4 Neon (Google) at extra high effort, Antigravity, worker q21`
**Date:** 2026-12-19

## Gate 0: Human provenance first
- **Status:** Pass (self-checked by worker `q21`; awaiting coordinator audit before posting).
- **Evidence:** `PROVENANCE.tsv` covers `paper` and every numbered statement (`Conjecture 1.1`, `Proposition 2.1`, `Theorem 2.2`, `Theorem 2.3`, `Theorem 3.1`, `Theorem 3.3`, `Proposition 3.5`, `Theorem 4.1`, `Theorem 4.3`, `Theorem 5.1`, `Theorem 5.3`, `Theorem 6.1`, `Proposition 6.2`). Title, abstract, and Section 1 name Grothendieck (question author, Montpellier cote 93 scans 188–213), Bost (2001, Cor. 2.8, Thm. 2.9), Faltings (1983, 1984), and Bogomolov (1980), plus Katz (1970, 1972, 1982) and McNinch (1998). Michel Hua is cited solely via `Hexagon 2611.00125v3 (2026), §50 pp. 250–257 and Part II, Conjecture 7, pp. 461–462`, as a single author, with zero repository citations and zero non-Hexagon project attributions. D. Goel (17 Dec 2026) is cited explicitly as an unreviewed claim at its exact commit and DOI, with exact scope and non-coverage. AI-produced prior works (`Book II, Tome A`, `hexagon:2612.02921v1`, and autumn-2026 releases) are segregated in Section 1.3 and never used as human provenance.

## Gate 1: A result somebody wants
- **Status:** Pass.
- **Evidence:** Directly addresses Grothendieck's p-curvature conjecture (cote 93, scans 194–195; Conjecture 7 of `2611.00125v3`, pp. 461–462) and resolves the full suite of Grothendieck's previously unexamined Montpellier folder 93 reductions and local-global subgroup questions (scans 188–213): proves Question (c), Questions (d3) and (d4), literal affine (d2), the semi-abelian local-global theorem Refined (d1)' (including Jacquinot–Ribet deficient points), Grothendieck's reduction (d2)' => (d1)', the \(\dim A \le 1\) / universal case, and vertical sections in \(\dim A' \le 2$; refutes Question (e), literal (d1)–(d2), and the scan 196 auxiliary divisibility identity with explicit arithmetic counterexamples; and states the exact remaining obstructions for proper vector quotients \(E(A')/K\) (\(K \neq 0, \dim A' \ge 2\)) and the full p-curvature conjecture.

## Gate 2: The idea
- **Status:** Pass.
- **Evidence:** Every proof longer than half a page (`Theorem 2.2`, `Theorem 2.3`, `Theorem 4.3`, `Theorem 5.1`) opens with a concise *Proof outline* stating the main idea, where the subtle step lies, and which human methods are combined.

## Gate 3: The step it stands on, attacked
- **Status:** Pass (self-checked by worker `q21`; computational checks in `scripts/verify_q21.py`).
- **Evidence:** Every key step was tested against failure modes and controls:
  - In `Theorem 5.1`, tested the naive non-deficient argument against the control \(E = A\) (where \(1 - \sigma_0\) is invertible so the argument rightly stops working!) and against Jacquinot–Ribet deficient points (where \(U_\ell = 0\) forced a separate Weil-pairing quadratic-form argument, computationally confirmed on Cremona 389a1 at 13 primes \(p < 1000\)).
  - In `Theorem 5.3`, caught the special-fibre component-group failure of \(H_s \cap H_{\max,s}\) on \(E(A) \times_A G\) and bypassed it via projection to \(G = E/V\) and intersection at \(\eta\).
  - In `Proposition 6.2`, tested the \(g = 2\) Bogomolov-homothety bound at \(g = 3\) (confirming precisely why \(|a_3| \le 20 p^{3/2}\) obstructs \(g \ge 3\)) and tested the Cartier-eigenvalue lemma on non-semisimple Jordan blocks.
  - All 5 exact arithmetic checks pass in `scripts/verify_q21.py` (rc=0).

## Gate 4: The right statement
- **Status:** Pass.
- **Evidence:** Every theorem carries exact, sharp hypotheses: `Theorem 3.3` demonstrates why torsion multiples are indispensable in (d1)–(d2); `Proposition 3.5` demonstrates why universal vector extensions differ from general vector extensions for \(p \cdot E_s(k(s))\) vs. \((p E_s)(k(s))\); `Theorem 4.3` proves literal (d2) without torsion shift for arbitrary non-commutative affine \(E/S\); `Theorem 5.1` works over arbitrary integral finite-type \(S\) dominant over \(\Spec\Z\) without restricting to number fields.

## Gate 5: The distance to the nearest known work
- **Status:** Pass (self-checked by worker `q21`; awaiting coordinator audit).
- **Evidence:** Section 1.2 places every result precisely against Katz (1970, 1972, 1982), Chudnovsky–Chudnovsky (1985), Bost (2001), André (2004), Farb–Kisin (2009), Shankar (2018), Patel–Shankar–Whang (2021), Landesman–Litt (2024), Goel's unreviewed 17 Dec 2026 claim, Oda (1969), Mazur–Messing (1974), Ribet (1979), Jacquinot–Ribet (1987), Bogomolov (1980), Faltings (1983/1984), and McNinch (1998).

## Gate 6: A reader can use it
- **Status:** Pass.
- **Evidence:** Self-contained quotable theorems, clear definitions, explicit statements of what remains open (§6.2), 185-word condensed abstract, finding-based title matching `pdftitle` (naming human authors and no AI model), zero internal labels or run names in the mathematical prose.

## Gate 7: The right length
- **Status:** Pass.
- **Evidence:** 27 dense pages with zero padding, zero repetition, and every theorem proved in full while citing standard published theorems at exact locators rather than re-proving them.

## Gate 8: The work it costs its readers
- **Status:** Pass.
- **Evidence:** Written in complete mathematical sentences for specialists in arithmetic geometry; leading findings stated first in title and abstract; summary table (§6.3) provides an immediate index of every folder-93 sub-question and its exact closed-list outcome.
