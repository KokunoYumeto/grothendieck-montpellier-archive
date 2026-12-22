# Progress Ledger for HUA-Q02

- **Worker:** `Gemini 4 Neon (Google) at extra high effort, Antigravity, worker q02`
- **Date:** 2026-12-18
- **Problem:** `HUA-Q02` — Lower bound for a local domain: the exceptions (`hexagon:2611.00125v3`, Part II, Problem 2, pp. 440--441; Montpellier folder 31, sheet 22).

## Review Log

### 2026-12-18 — Phase 1: Section 1 standing audit (completed)
- Opened Montpellier folder 31 transcriptions (sheets 21--23, scans 22--24) and `hexagon:2611.00125v3` pp. 440--441, 463--466.
- Opened our prior Hexagon paper `hexagon:2612.00160v7` (`E_COTE31_CD_v6_REPAIR`) and checked local archive runs (identifying an unpublished internal draft and independently re-auditing every step).
- Opened primary human sources directly:
  - SGA 4 Exposé X §2 (`Thm. 2.1`, `Thm. 2.2`, `Lem. 2.2.1`, `Thm. 2.3`, `Cor. 2.4`, `Cor. 2.5`)
  - Bloch–Kato (1986), Publ. Math. IHÉS 63, pp. 107--152 on Numdam (`Cor. 1.4.1`, `(4.7)`, `Lem. 5.2`, `Thm. 5.12`, `(5.15.1)`)
  - Gabber–Orgogozo (2008), arXiv:0706.0671 (`§1`, `Lems. 2.1.1, 2.1.2, 2.1.4, 2.1.5, 2.2.4, 2.2.6`, `Prop. 2.3.3`, `§3`, `Lem. 3.3.1`)
  - EGA IV$_4$ (`Prop. 18.5.10`, `Thms. 18.5.11, 18.6.6, 18.6.9(ii)`), EGA $0_{\mathrm{IV}}$ (`Thm. 19.6.4`), and Stacks Project `Tag 00PG` (Krull–Akizuki).
- Verified bibliographic metadata and DOIs for paywalled references (Kato 1982, Serre 1965 & 1994, Scheiderer 1994, Artin–Schreier 1927, Baer 1927, Krull 1932).

### 2026-12-18 — Phase 2: Mathematical proof and adversarial verification (completed)
- **Status of every sub-question:**
  1. Main lower bound with exceptions (a) and (b), including mixed characteristic ($r = \operatorname{char} k, \operatorname{char} K = 0$) with no excellence or henselianity: `proved here (complete proof in this note)` (Theorem 2.1(1)--(2), Corollary 2.2(a)).
  2. Catenary and universally Japanese refinement (both the weaker reading of `2611.00125v3`, p. 441, and the stronger reading retaining $\mathrm{cd}_2 k(\sqrt{-1}) < \infty$): `proved here (complete proof in this note)` — and proved unconditionally for every Noetherian local domain without catenarity or universally Japanese hypotheses, together with the quantitative virtual bound $\mathrm{cd}_2(K) \ge \mathrm{cd}_2(k(\sqrt{-1})) + \dim A$ (Theorem 2.1(1)--(2), Corollary 2.2(b)).
  3. Regular local domain refinement (exception (b) disappears): `proved here (complete proof in this note)` by two independent routes — regular system of parameters + direct DVR Baer–Krull lifting of orderings, and completion via Cohen's structure theorem into iterated Laurent series (Theorem 2.1(3), Corollary 2.2(c)).
  4. Necessity and sharpness controls: `proved here (complete proof in this note)` (Proposition 5.1: $\mathbb{F}_p[[t]]$; $(k_0[X,Y]/(X^2+Y^2))_{(X,Y)}$ for $k_0 = \mathbb{R}, \mathbb{Q}$; and two-dimensional intermediate-real controls in equicharacteristic $0$ and mixed characteristic $(0, 2)$).
- **Critical audits closed:**
  - Verified directly from Bloch–Kato (1986) §5 that $\mathrm{cd}_r(F^h) \ge 1 + \dim_r(E)$ holds for every henselian mixed-characteristic DVR, including infinite $r$-rank, without citing paywalled Kato (1982) as the sole link.
  - Verified directly that `EGA IV_4 Thm. 18.6.9(ii)` makes $L = \operatorname{Frac}(A^h/\mathfrak{q})$ algebraic separable over $K$.
  - Verified directly that `EGA 0_IV Thm. 19.6.4` applies in characteristic $r > 0$ because $\mathbb{F}_r$ is perfect so $E/\mathbb{F}_r$ is separable.
  - Fixed notation collision (`\prank_r` replaced by `\rk_r`) and balanced Page 1 title wrapping.

### 2026-12-18 — Phase 3: Build, PDF check, and deliverables (completed)
- 2-pass `pdflatex` build clean (0 errors, 0 undefined refs/cites, 0 overfull hbox/vbox).
- `pdfplumber` right-edge audit across all 11 pages: mode right edge `516.0pt`, max `x1 = 518.60pt`, `0` lines > 4pt past right edge.
- Identical PDF and log copied into `records/PROOF_OR_REPORT.pdf` and `records/PROOF_OR_REPORT.log` (`PDF SHA-256: dfe179a3fa129ae003d298819eb69b7cd39f71d9e406b1b7fb91d791f4880ecd`).
- Open rows remaining: **0**.
