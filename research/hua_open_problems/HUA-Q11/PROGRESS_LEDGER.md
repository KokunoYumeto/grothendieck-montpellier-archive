# Progress Ledger for HUA-Q11

Worker: `Gemini 4 Neon (Google) at extra high effort, Antigravity, worker q11`
Problem: **HUA-Q11** — Morphisms of ramification domains are fully faithful (`M. Hua, Hexagon 2611.00125v3, Part II, Problem 11, pp. 450--451`; Grothendieck, Montpellier folder 29, archive pp. 190--197).

## Dated Status Entries

### 2026-12-19T12:03Z — Section 1 intake and primary-source recovery
- Opened local dossier, Hua `2611.00125v3.pdf` (Section 64 pp. 327--331, Part II Problem 11 pp. 450--451, bibliography p. 466), and local transcriptions of Montpellier folder 29 archive pp. 12--24, 190--206, 208--216 (scans 13--25, 191--207, 209--217).
- Checked local companion work (Tome I.A Chapter 11 and `A6_PI1` comparison records; `2612.01323v1`) and opened published primary sources: SGA 1 Exposes V & VIII, Tonini `arXiv:1307.1116` and `arXiv:1507.05309` (full LaTeX e-print sources), Stacks Project Tags `01WG`, `02LA`, `02VN`, `0BMY`, `0BND`, and verified DOIs for Cadman (2007), Grothendieck--Murre (1971), Mochizuki (2004), and Tonini (2017).
- Gate status: Section 1 complete; no prior work settles Proposition 6, its full-faithfulness corollary, or the p. 193 R2-faithfulness equivalence.

### 2026-12-19T12:12Z — Complete mathematical resolution of all four parts
- **Full-faithfulness corollary (Theorem 2.5)**: `proved here (complete proof in this note)`. Proved unconditionally for arbitrary ramification domains using only axiom R2 and fiberwise left exactness via Grothendieck's p. 216 subobject criterion (Lemma 2.4). Sharpness control without R2 (`Example 2.6`): `refuted here (counterexample with its proof in this note)`.
- **Proposition 4 / domain attached to \((Z, G)\) (Theorem 3.2, Proposition 3.3)**: Proved under quasi-compactness of \(Z \to S\) (`Theorem 3.2`: `proved here (complete proof in this note)`); refuted without quasi-compactness over \(S = \Spec\QQ\), \(Z = \coprod_{n \ge 1} \Spec\QQ\), \(G = \{1\}\) (`Proposition 3.3`: `refuted here (counterexample with its proof in this note)`).
- **Proposition 6 / Hom-category equivalence (Theorem 4.2, Proposition 4.3)**: Proved in both sharp regimes (`Theorem 4.2`: `proved here (complete proof in this note)`): (a) quasi-compact \(Z \to S\) with target satisfying R1 and R2 alone, and (b) arbitrary admissible \((Z, G)\) with target satisfying R1--R4. Refuted under R1, R2, R4 without R3 when \(Z \to S\) is not quasi-compact (`Proposition 4.3`: `refuted here (counterexample with its proof in this note)`).
- **Archive p. 193 R2-faithfulness equivalence & R4 independence (Propositions 5.1, 5.2)**: Both directions of p. 193 refuted under R1, R3, R4 (`Proposition 5.1`), and R4 proved independent of Class B + R1--R3 (`Proposition 5.2`): `refuted here (counterexample with its proof in this note)`.

### 2026-12-19T12:25Z — Verification, self-proofread, and final build
- Ran `scripts/verify_finite_models.py`: 12 finite-group Proposition 6 / Corollary 2 equivalence checks and 3 counterexample checks passed with exact match.
- Self-proofread of `PROOF_OR_REPORT.tex` caught and closed an unstated rank-stratum covering step in `Lemma 2.2` using the diagonal-free \((m+1)\)-fold fiber power \(U_{m+1}\), refined `Theorem 3.2` Step 4 wording, fixed one inline overfull box in `Proposition 4.3`, and confirmed exact Tonini `Definition 1.2` locator.
- Final 2-pass `pdflatex` build clean: 0 errors, 0 undefined refs/cites, 0 overfull boxes, 0 lines > 4pt past right edge (`PyMuPDF` and `pdfplumber`), 0 non-ASCII characters, `records/PROOF_OR_REPORT.pdf` SHA-256 matches `PROOF_OR_REPORT.pdf`.
- **Open rows remaining:** 0. Problem HUA-Q11 is completely settled.
