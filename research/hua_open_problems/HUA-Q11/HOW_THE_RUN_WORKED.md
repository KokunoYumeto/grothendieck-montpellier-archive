# How the Run Worked (HUA-Q11)

Worker: `Gemini 4 Neon (Google) at extra high effort, Antigravity, worker q11`
Date: `2026-12-19`

## 1. Recovery of primary definitions and literature standing
- **Source read:** `2611.00125v3.pdf` pp. 327--331, 450--451, 466; Montpellier folder 29 transcriptions (`SP101_CW_29`, `returns/K29-02`, `returns/K29-03`, scans 13--25, 191--207, 209--217); local Tome I.A Chapter 11 and `A6_PI1/checks/research/fundamental_group/HUA_COMPARISON.md`; SGA 1 Exposes V & VIII; Tonini `arXiv:1307.1116` and `arXiv:1507.05309` (full LaTeX e-print sources); Stacks Project Tags `01WG`, `02LA`, `02VN`, `0BMY`, `0BND`.
- **What it suggested:** Reading scan 217 (archive p. 216) revealed Grothendieck's exact subobject criterion for full faithfulness of exact functors between multigaloisian categories, immediately suggesting a direct proof of the full-faithfulness corollary from axiom R2 alone without needing Proposition 6. Reading scans 191--198 revealed that Grothendieck actually stated four axioms R1--R4, that p. 193 (R2 vs. faithfulness) was crossed out, and that Grothendieck's bracketed hint on p. 197 pointed to proving Proposition 6 via the stack equivalence \(\scrR^{(Z,G)} \simeq (\scrR')^{P'}\).
- **What happened:** Opening Tonini's two arXiv sources confirmed they concern the moduli stack \(\mathcal{G}\text{-}\mathbf{Cov}\) of finite flat \(G\)-covers via monoidal functors, not Grothendieck's ramification domains.

## 2. Direct proof of full faithfulness (Theorem 2.5) and control (Example 2.6)
- **Expected to work because:** Axiom R2 equates subobjects (direct summands) in \(\scrR\) and \(\scrR'\) with clopen subschemes of realizations, so \(\lambda \colon r' \circ \varphi \xrightarrow{\sim} r\) forces \(\varphi\) to induce a bijection on subobjects.
- **Outcome:** Checking each step showed that equalizers (faithfulness), diagonals of kernel pairs (conservativity), and graphs in \(X \times Y\) (fullness) require ONLY finite limits (left exactness) plus R2. Testing the omission of R2 immediately produced the control `Example 2.6` (forgetful functor \(\mathrm{Fin}(C_2\text{-sets}) \to \FinSet\)).

## 3. Stress-testing Proposition 4 and Proposition 6 for hidden obstructions
- **Approach:** Instead of assuming Proposition 4 and Proposition 6 held unconditionally, we tested non-quasi-compact \(Z \to S\) (inspired by the non-quasi-compact obstruction observed in our earlier Tome I.A counterexample to Proposition 5 on archive p. 196) and tested omitting R3 and R4 (motivated by the R1--R2 statement of `2611.00125v3`, p. 450).
- **What happened:**
  1. Over \(S = \Spec\QQ\), \(Z = \coprod_{n \ge 1} \Spec\QQ\), \(G = \{1\}\), the descent datum \(Y_n = \Spec\QQ(\sqrt{p_n})\) broke condition (PC), refuting both Proposition 4 (p. 195) and the locally subordinate substack claim (p. 192) when \(Z \to S\) is not quasi-compact (`Proposition 3.3`).
  2. Conversely, when \(Z \to S\) IS quasi-compact, refining étale coverings by affine opens forces \(Z_{S''_i}\) to be quasi-compact, which both proves Proposition 4 completely (`Theorem 3.2`) AND makes Proposition 6 hold using **only R1 and R2** for \((\scrR', r')\) (`Theorem 4.2(a)`), via the finitely-subordinate substack \((\scrR')^{P', \fb}\) and the canonical reverse equivalence \(\Psi \colon (\scrR')^{P', \fb} \xrightarrow{\sim} \scrR^{(Z, G)}\).
  3. Testing non-quasi-compact \(Z \to S\) over \(S = \Spec\CC\) with \((\scrR', r') = (\Sh(\beta\NN)_{\revf}, \coprod_k)\) refuted Proposition 6 under R1, R2, R4 without R3 (`Proposition 4.3`), while keeping all of R1--R4 restored Proposition 6 for arbitrary admissible \((Z, G)\) (`Theorem 4.2(b)`).
  4. Testing the crossed-out p. 193 sheet over \(S = \Spec\CC\) immediately produced minimal counterexamples to both implications (`Proposition 5.1`: \(r(X) = X \amalg X\) on \(\FinSet\), and \(r(X) = X/C_2\) on \(\mathrm{Fin}(C_2\text{-sets})\)) and an affine Stone--\v{C}ech counterexample proving R4 is independent of Class B + R1--R3 (`Proposition 5.2`).

## 4. Computational verification and proofread refinement
- Wrote `scripts/verify_finite_models.py` to independently compare SGA 1 V.6.3 groupoid functors against Proposition 6 / Corollary 2 equivariant torsors on 12 finite-group test pairs over \(\Spec\CC\); all 12 agreed exactly on isomorphism classes and automorphism-group orders.
- During the whole-paper proofread, spotted an unproved step in `Lemma 2.2` (preservation of infinite rank-stratum coverings by arbitrary exact functors between Class A multigaloisian categories) and closed it cleanly via the diagonal-free \((m+1)\)-fold fiber power \(U_{m+1}\).
