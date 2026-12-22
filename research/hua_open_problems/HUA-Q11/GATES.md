# Paper Gates Record for HUA-Q11

Worker: `Gemini 4 Neon (Google) at extra high effort, Antigravity, worker q11`
Deliverable: `PROOF_OR_REPORT.tex` (SHA-256 `810207e3f953e07fd02c7d3828c7e52de1c75addf051197536ad19b50d851393`) and `PROOF_OR_REPORT.pdf` (SHA-256 `c5cef7a3f5363fcd219d4027aab564274e111c7263c7db1f9b82bf42839f9fe2`; byte-for-byte copy in `records/PROOF_OR_REPORT.pdf` with `records/PROOF_OR_REPORT.log`).

## Gate 0: Human provenance first
- **Status:** Pass (`single-worker self-audit`; see `OPEN_DECISIONS.md`).
- **Evidence:** `PROVENANCE.tsv` covers `paper` and every statement (`Lemma 2.2`, `Lemma 2.4`, `Theorem 2.5`, `Example 2.6`, `Theorem 3.2`, `Proposition 3.3`, `Lemma 4.1`, `Theorem 4.2`, `Proposition 4.3`, `Proposition 5.1`, `Proposition 5.2`). Primary human sources were opened at exact locators: Grothendieck Montpellier cote 29 (archive pp. 12--24, 190--206, 208--216; scans 13--25, 191--207, 209--217), SGA 1 Exposes V and VIII, Tonini `arXiv:1307.1116` and `arXiv:1507.05309` (full LaTeX sources), Stacks Project Tags `01WG`, `02LA`, `02VN`, `0BMY`, `0BND`, and M. Hua `hexagon:2611.00125v3` pp. 327--331, 450--451, 466. Title names Grothendieck and states the finding without naming any AI model; abstract and Section 1 name Grothendieck and cite the compilation `hexagon:2611.00125v3` as where the problem is formulated.

## Gate 1: A result somebody wants
- **Status:** Pass.
- **Evidence:** Directly settles Grothendieck's unproved Proposition 6 and its full-faithfulness corollary (folder 29, pp. 190--197; M. Hua `hexagon:2611.00125v3`, Part II, Problem 11, pp. 450--451) together with the unverified archive p. 193 equivalence between R2 and faithfulness (Hua p. 330, p. 450), giving specialists exact necessary and sufficient hypotheses (R2 alone for full faithfulness; quasi-compactness under R1--R2 or full R1--R4 for Proposition 6).

## Gate 2: The idea
- **Status:** Pass.
- **Evidence:** Section 2 shows that R2 plus naturality of \(\lambda\) makes \(\varphi\) induce a bijection on subobjects, which for any left-exact functor forces faithfulness (equalizers), conservativity (kernel-pair diagonals), and fullness (graphs). Section 4 proves Proposition 6 via Grothendieck's hint: constructing the canonical reverse functor \(\Psi(X') = r'(X' \times P'_{S'})\) from the locally (finitely) subordinate substack to \(\scrR^{(Z,G)}\) and proving it is a stack equivalence intertwined with \(r'\) and \(r\) via R1.

## Gate 3: The step it stands on, attacked
- **Status:** Pass (`single-worker self-audit`; see `OPEN_DECISIONS.md`).
- **Evidence:** Every key hypothesis was attacked by controls that must fail:
  - Dropping R2 breaks fullness (`Example 2.6`).
  - Dropping quasi-compactness of \(Z \to S\) breaks Proposition 4 and archive p. 192 (`Proposition 3.3`).
  - Dropping R3 for non-quasi-compact \(Z \to S\) breaks Proposition 6 (`Proposition 4.3`).
  - Dropping R4 breaks Lemma 4.1(b) / Theorem 1 (`Proposition 5.2`).
  - Both directions of archive p. 193 fail (`Proposition 5.1`).
  - Independent second-route verification on 12 finite-group models over \(\Spec\CC\) comparing SGA 1 V.6.3 groupoid functors against Proposition 6 / Corollary 2 equivariant torsors (`scripts/verify_finite_models.py`, 12/12 exact matches + 3 counterexample checks).
  - Self-proofread attacked and closed the rank-stratum preservation step in `Lemma 2.2` using the diagonal-free \((m+1)\)-fold fiber power \(U_{m+1}\).

## Gate 4: The right statement
- **Status:** Pass.
- **Evidence:** Each theorem carries exact minimal hypotheses: `Theorem 2.5` uses only R2 and fiberwise left exactness (no R1, R3, R4, no stack hypothesis); `Theorem 3.2` isolates quasi-compactness of \(Z \to S\); `Theorem 4.2` separates the two sharp regimes (quasi-compact \(Z \to S\) with R1--R2 alone, vs. arbitrary \(Z \to S\) with R1--R4). Each omitted hypothesis has a matching counterexample (`Example 2.6`, `Proposition 3.3`, `Proposition 4.3`, `Proposition 5.2`).

## Gate 5: Distance to nearest known work
- **Status:** Pass (`single-worker self-audit`; see `OPEN_DECISIONS.md`).
- **Evidence:** Section 1.2 states the exact distance to every opened nearby work in one sentence each: SGA 1 Exposes V and VIII (gives the Galois/multi-Galois and admissible-quotient ingredients, not ramification domains), Tonini (2013, 2017; opened in full, studies moduli stacks \(\mathcal{G}\text{-}\mathbf{Cov}\) of finite flat \(G\)-covers via monoidal functors, not Proposition 6), Grothendieck--Murre (1971), Cadman (2007), Mochizuki (2004), Stacks Project, and our prior local notes on folder 29 (which explicitly left Proposition 6 and p. 193 open).

## Gate 6: A reader can use it
- **Status:** Pass.
- **Evidence:** Quotable self-contained theorems (`Theorems 2.5, 3.2, 4.2`) and counterexamples (`Example 2.6`, `Propositions 3.3, 4.3, 5.1, 5.2`) with explicit definitions (`Definitions 2.1, 3.1`); abstract is 179 words; title states the finding and agrees verbatim between `\title` and `pdftitle`; no AI model in title; no runs, keys, checkpoints, or series named in the prose; clean 2-pass PDF check (0 errors, 0 undefined refs/cites, 0 overfull boxes, 0 lines > 4pt past right edge).

## Gate 7: The right length
- **Status:** Pass.
- **Evidence:** 19 pages (A4, 11pt, 27mm margins) with 119 unique paragraphs and zero padding or duplicated text; outlines precede both long proofs (`Theorems 3.2` and `4.2`); routine deductions are kept concise.

## Gate 8: The work it costs its readers
- **Status:** Pass.
- **Evidence:** Stands cleanly as a single self-contained problem note; new results and exact scope are stated in the abstract and Section 1.3; written in complete mathematical sentences with standard algebraic-geometry terminology (SGA 1, Stacks Project) and explicit attribution of every human method and locator.
