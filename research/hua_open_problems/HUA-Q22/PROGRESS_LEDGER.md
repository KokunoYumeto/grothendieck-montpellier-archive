# Progress Ledger for HUA-Q22

**Worker:** `Gemini 4 Neon (Google) at extra high effort, Antigravity, worker q22`  
**Problem:** `HUA-Q22` — Minimal-length non-effective finite equivalence relations on finite schemes over a field (`hexagon:2611.01019v2`, Theorem 2 p. 2 and Section 5 Remark 10 pp. 7–8)

| Timestamp (UTC) | Phase / Gate | Status | Notes |
|---|---|---|---|
| 2026-12-18 20:49 | Resume & audit of prior scripts | completed | Read `HUA-Q22_dossier.md` (full 9-page text of `2611.01019v2`), `resume_q22.md`, and prior exploration scripts; swept local Hexagon repositories and confirmed none settles Q22. |
| 2026-12-18 20:54 | Upper-bound breakthrough (length 12 over every field) | `proved here (complete proof in this note)` | Found exact Z-cocycle `z = n x^3 (x) x^2 - n x^2 (x) x^3` and Vandermonde identity + Z-linear form `phi(z) = -1` for 3-var Nagata algebra `k[m,n,x]/(m^2,mn,n^2,x^4)` (dim 12, all chars, `B = C` dim 4); proved 2-var truncated Raicu quotient `k[x1,x2]/(x1^4, x1^3 x2 - x1^2 x2^2, (x1 x2 - x2^2)^2, m^5)` has dim 12 in every char with the linear form of `2611.01019v2` intact; proved 4-var Loewy-4 Nagata example (dim 12, `m_A^4 = 0`, char != 2). |
| 2026-12-18 20:58 | Sub-12 exploration & lower-bound theorems | `proved here (complete proof in this note)` | Tested pinched non-local products `A1 x A2`, `r = 2` (`dim C = 3`), monogenic `k[x]/(x^n)` (`n <= 12`), and `m_A^3 = 0` algebras (0 hits below dim 12). Proved universal ungraded effectivity for `m_A^3 = 0` (pinning `e_min(k) = 4`), ungraded codimension-1 effectivity, complete ungraded effectivity for `dim_k A <= 4`, and universal `H^1 = 0` / graded effectivity for `dim_k A <= 5`. |
| 2026-12-18 21:06 | Exact remaining open interval | `open (the obstruction stated exactly)` | Narrowed minimal length to `5 <= l_min(k) <= 12` (ungraded) and `6 <= l_min^gr(k) <= 12` (graded) over every field `k`; lengths `5..11` (resp. `6..11` graded) remain open. |
| 2026-12-18 21:14 | Verification script, LaTeX build, and proofread | completed | `scripts/verify_hua_q22.py` passed all checks (rc=0, log in `records/verify_hua_q22.log`; Q pivot primes empty for Thm 3.1 and `{2}` for Thms 3.2 and 3.4); 2-pass `pdflatex` passed with 0 errors, 0 undefined refs/cites, 0 overfull boxes, 0 lines > 4pt past right margin; byte-for-byte identical PDF/log copied to `records/`. |
