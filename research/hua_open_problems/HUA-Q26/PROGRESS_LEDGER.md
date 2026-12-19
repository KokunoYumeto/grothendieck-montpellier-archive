# Progress Ledger for HUA-Q26

- **Worker:** `Gemini 4 Neon (Google) at extra high effort, Antigravity, worker q26`
- **Date:** 2026-12-19
- **Problem:** `HUA-Q26` — Reflective limit-closed subcategories of accessible categories (`hexagon:2612.01107v3`, Problem 9, pp. 4--5 and p. 9; Grothendieck's 1973 Buffalo lectures).

## Review Log

### 2026-12-19 — Phase 1: Section 1 standing audit (completed)
- Opened `hexagon:2612.01107v3` (full 9-page text via local dossier, specifically pp. 4--5 and p. 9).
- Inspected `LOCAL_BEARING_INDEX.json`, `hexagon_posts`, and `TOME_VI_A.zip`: confirmed zero prior Hexagon papers settle Problem 9, and opened two internal Tome VI-A editorial notes (`localizer-accessibility.md`, `LOCALIZER_ACCESSIBILITY_INDEPENDENT.md` by GPT-6 Astra Pro, 4 Dec 2026) confirming they compute accessibility ranks of two specific weak localizers in $\mathbf{Cat}$ and do not bear on reflective subcategories or Vopěnka's principle.
- Downloaded and opened primary open-access human sources in full at exact section/theorem locators:
  - Bagaria--Casacuberta--Mathias--Rosický (2015), `arXiv:1101.2792v4` (JEMS 17, 549--589): `Lem. 4.2`, `Thms. 6.2--6.3`, `Cor. 6.4`, `Thm. 7.7`, `Cor. 7.9`, `Thm. 8.1`, `Lem. 8.4`, `Thm. 8.5`, `Lems. 9.1--9.2`, `Thms. 9.3--9.4`, `Cor. 9.5`, and §9 discussion of Casacuberta--Scevenels--Smith (2005) `Thm. 6.3`.
  - Przeździecki (2014), `arXiv:1104.5689` (Adv. Math. 257, 527--545): `Def. 3.1`, `Thm. 3.14`, `Props. 5.4--5.5`.
  - Cox (2025), `arXiv:2412.19380v3` (Appl. Categ. Structures 33, Paper No. 19): `Thm. 1.1`, `Fact 2.1`, `Prop. 3.1`, `Lem. 3.3`, §3.
  - Cox--Poveda--Trlifaj (2024), `arXiv:2406.02829v2` (Bull. Lond. Math. Soc. 56, 3819--3828): `Def. 3`, `Def. 4`, `Lem. 6`, `Thms. 7--8`, `Cor. 9`, `Lem. 11`, `Cor. 12` (corroborating Bagaria--Magidor 2014 `Thms. 5.1, 5.3, Cor. 5.4`, whose AMS PDF returned HTTP 403).
  - Wilson (2020), `arXiv:1909.09333` (Adv. Math. 363, 106986): `Prop. 1.1`, `Thms. 1.2, 1.3, 1.4`, `Lem. 2.1`.
  - Bagaria--Wilson (2023), `arXiv:2012.11202v1` (J. Symbolic Logic 88, 145--168): `Prop. 2.1`, `Thm. 4.1`, `Thm. 5.1`, `Thm. 6.13`, `Cor. 6.16`.
  - Casacuberta--Chorny (2006), `arXiv:math/0502329v1` (Contemp. Math. 399, 41--53): `Lem. 1.3`, `Thm. 1.4`.
- Verified exact bibliographic metadata and DOIs via OpenAlex and downloaded `.bbl` records for all 21 references, and explicitly recorded paywalled works not inspected directly.

### 2026-12-19 — Phase 2: Complete mathematical resolution and adversarial audit (completed)
- **Status of every sub-question (strict closed-list check levels):**
  1. ZFC equivalence between accessibility of a reflective full subcategory $\mathcal{A} \subseteq \mathcal{K}$ and accessibility of the inclusion $I \colon \mathcal{A} \hookrightarrow \mathcal{K}$ for arbitrary accessible $\mathcal{K}$ (removing local presentability from Grothendieck's added condition): `proved here (complete proof in this note)` (Theorem 2.1, Lemmas 3.1--3.2).
  2. Small-orthogonality classes in arbitrary accessible categories are accessible and accessibly embedded in ZFC (self-contained $\mu_1$-chain Löwenheim--Skolem proof): `proved here (complete proof in this note)` (Proposition 3.3).
  3. Positive answer to Grothendieck's Problem 9 for arbitrary accessible ambient categories $\mathcal{K}$ under Class-VP in GBC and definable VP (with level-by-level complexity bounds) in ZFC: `proved here (complete proof in this note)` (Lemma 4.1, Proposition 4.2).
  4. Exact equivalence of Grothendieck's Problem 9 (for all accessible $\mathcal{K}$, locally presentable $\mathcal{K}$, $\mathbf{Ab}$, or torsion-free classes in $\mathbf{Ab}$) with Vopěnka's principle in both GBC and ZFC (without Global Choice): `proved here (complete proof in this note)` (Proposition 4.3, Theorem 2.2).
  5. Independence from ZFC and explicit reflective, limit-closed, non-accessible subcategory $\mathcal{G}^{\perp_0} \subseteq \mathbf{Ab}$ in Wilson's model of $\mathrm{WVP} + \neg\mathrm{VP}$ (and every model of $\mathrm{WVP} + \neg\mathrm{VP}$): `proved here (complete proof in this note)` (Corollary 2.3).
  6. Exact $\omega_1$-strongly compact threshold for torsionless abelian groups $\mathcal{T}_0$ and $\mathcal{F}_{\mathbb{Z}} = ({}^{\perp_0}\mathbb{Z})^{\perp_0}$, and elementary counterexample in $V = L$ / no measurable cardinals via $Q_\lambda = \mathbb{Z}^\lambda / \mathbb{Z}^{<\lambda}$: `proved here (complete proof in this note)` (Lemma 5.1, Theorem 2.4).
- **Adversarial audit catches fixed before final build:**
  - Caught that $\mathcal{T}_0$ (torsionless groups) and $\mathcal{F}_{\mathbb{Z}} = ({}^{\perp_0}\mathbb{Z})^{\perp_0}$ are distinct epireflective subcategories (since $\operatorname{Hom}(K, \mathbb{Z})$ need not vanish on $K = \bigcap \ker f$); treated both explicitly and proved both have the exact same $\omega_1$-strongly compact threshold.
  - Generalized Lemma 3.2 from successor cardinals $\theta^+$ to arbitrary regular cardinals $\kappa > \mu$ with $\theta^{<\mu} < \kappa$ for all $\theta < \kappa$ so Proposition 4.2(1)'s strongly inaccessible $\kappa$ applies verbatim.
  - Made the torsion closure hierarchy $T^{\mathcal{G}}_\alpha$ in Theorem 2.2 canonical via bounded-cardinality sets so part (b) requires zero Global Choice in ZFC.
  - Made the union-vs-sum equivalence for boundedness of ${}^{\perp_0}\mathbb{Z}$ explicit in Theorem 2.4(3).
  - Removed an unverified parenthetical on Bagaria--Magidor's singular model in Remark 5.2(2) and replaced it with the directly verified $V_{\kappa_1}$ separation model.

### 2026-12-19 — Phase 3: LaTeX build, proofread, and packaging (completed)
- Fixed 1 non-ASCII character (`ö` -> `\"o`) and 2 overfull display equations (`align*` breaks).
- Clean 2-pass `pdflatex`: rc=0, 0 errors, 0 warnings, 0 undefined refs/cites, 0 overfull boxes, `pdfplumber` right-edge check clean across all 19 pages (`max x1 = 518.05pt` vs `515.91pt` right edge, `0` lines > 4pt past edge).
- Byte-identical `.pdf` (`sha256: 751ed9bc3406f9d1e8e1be908b843f7447e2d7d85eafbbf6e1628cab10f8a435`) and `.log` copied to `records/`.
- All open rows settled; zero undecided items remain.
