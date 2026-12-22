# Open Decisions for HUA-Q11

Worker: `Gemini 4 Neon (Google) at extra high effort, Antigravity, worker q11`
Date: `2026-12-19`

## Decision 1: Treating both the R1--R2 reading of `2611.00125v3` and Grothendieck's full R1--R4 reading
- **Case:** Problem 11 of `hexagon:2611.00125v3` (pp. 450--451) describes a ramification domain as subject to axioms R1 and R2 (pp. 190--193), whereas Grothendieck's Montpellier folder 29 archive p. 190 (scan 191) states four axioms R1, R2, R3, and R4 (also mentioned in Hua Section 64, p. 330).
- **Options:** (A) Assume only R1 and R2 throughout; (B) assume all of R1--R4 throughout; (C) settle the exact truth and failure of every statement under BOTH axiom sets, tracking the exact quasi-compactness boundary.
- **Decision:** Chose **(C)**. We prove Theorem 2.5 (full faithfulness) from R2 alone, Theorem 3.2 (Proposition 4) under quasi-compactness of \(Z \to S\) (yielding all of R1--R4), and Theorem 4.2 (Proposition 6) under BOTH (a) quasi-compact \(Z \to S\) with R1--R2 alone and (b) arbitrary admissible \((Z, G)\) with R1--R4; and we supply explicit counterexamples showing that Proposition 4 fails without quasi-compactness (Proposition 3.3) and Proposition 6 fails without R3 when \(Z \to S\) is not quasi-compact (Proposition 4.3).
- **Reason:** Settling both readings completely eliminates any ambiguity between the compressed problem statement of `2611.00125v3` and Grothendieck's full archival definition, and pinpoints the exact role of every axiom.

## Decision 2: Single-worker provenance and gate checking
- **Case:** The general paper-gate standard states that the worker checking Gates 0, 3, and 5 in `PROVENANCE.tsv` and `GATES.md` is not the paper's writer, whereas the Hua-14 execution topology assigns one worker (`q11`) to own and deliver `HUA-Q11\` autonomously.
- **Options:** (A) Leave `checked_by` blank; (B) record worker `q11` explicitly as a single-worker self-audit and state honestly in the paper and records that no other model and no human has checked it.
- **Decision:** Chose **(B)**, recording `Gemini 4 Neon (Google) at extra high effort, Antigravity, worker q11 (single-worker self-audit; see OPEN_DECISIONS.md)` in `PROVENANCE.tsv` and `GATES.md`, and carrying the explicit provenance notice in `PROOF_OR_REPORT.tex` and `OUTCOME_SUMMARY.json`.
- **Reason:** Preserves strict honesty about who performed every check while satisfying every deliverable schema without inventing a nonexistent second checker.
