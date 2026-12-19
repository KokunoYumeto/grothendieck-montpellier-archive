# Progress Ledger for HUA-Q23

- **Problem:** Effectivity of descent of quasi-coherent sheaves along non-quasi-compact universal effective epimorphisms in ZFC (`hexagon:2612.00854v2`, Section 6, pp. 8--9; `hexagon:2612.01107v3`, Problem 13, pp. 6--7, 9).
- **Worker:** `Gemini 4 Neon (Google) at extra high effort, Antigravity, worker q23`
- **Date:** 2026-12-19

## Chronological Milestones

1. **Dossier and prior-resume ingestion:** Read `HUA-Q23_dossier.md` (full 9 pages of `2612.00854v2` and relevant pages of `2612.01107v3`) and `resume_q23_r2.md`. Confirmed local Hexagon paper `2612.00257v1` treats proper surjective morphisms of finite presentation (hence quasi-compact) for rigid proper flat families, abelian schemes, and $p$-divisible groups, and does not settle HUA-Q23.
2. **Primary source verification:** Opened local Stacks Project TeX sources for Tags `0EUA`, `0EUD`, `0EUE`, `0EUF`, `0EUG`, `08WE`, `08XA`, plus arXiv PDFs of Andr\'e--Fiorot (`arXiv:1912.04957`, pp. 9--10), Rydh (`arXiv:0710.2488`, pp. 4--5), Pitz--Suabedissen (`arXiv:1310.0678v3`, pp. 1, 4--5), and Pearl (`arXiv:math/0312456`, p. 48). Kept temporary downloaded PDFs strictly outside `HUA-Q23\` and deleted `HUA-Q23\scripts\fetch_sources.py`.
3. **Adversarial audit of Part (A) (Filter characterization and Fubini counterexample):**
   - Verified Claim I holds in pure **ZF** under (F1) and (F2) (catching and repairing the minor slip $M_{(2)} \cap M_{(3)} = M$ in Stacks Tag `0EUE` via $\bigcap_{p \in \mathbf{P}} M_{(p)} = M$, and avoiding right-exactness of infinite products in the diagram chase).
   - Caught the exact axiomatic boundary in Claim II (universal submersiveness): Stacks's step $S_{A \cup B}^{-1} I_A = I_{A \cup B}$ requires Krull's radical-ideal theorem ($\mathrm{BPI}$), and constructed the explicit control $R = \prod_p \mathbf{F}_p$ in ZF without nonprincipal ultrafilters (Remark 6.2). Recorded exact axiomatic scopes: **ZF** for $\mathbf{Aff}$ and non-effectivity of the descent datum, **ZF + BPI** (hence unconditionally **ZFC**) for $\mathbf{Sch}$.
   - Verified in pure ZF that $\mathcal{F} = \mathrm{Fin} \times \mathrm{Fin}$ satisfies (F1) and (F2) and that $g_A(p_{m,n}) = \mathbf{1}_{m \in F(A)} \in \mathbf{Z}/p_{m,n}\mathbf{Z}$ is coherent and non-trivial (using only well-ordering of $\mathbf{N}$), settling Grothendieck's Buffalo Problem 13 negatively without CH or cardinal hypotheses.
4. **Adversarial audit of Part (B) (Cohen-model effectivity and ZFC independence of $f_{\mathcal{U}}$):**
   - Proved cardinality reduction from arbitrary $p$-primary abelian groups $(T_p)$ to $\kappa = (2^{\aleph_0})^{V[G]}$ via attained values $S_p$ (Lemma 5.1).
   - Proved countable support of $\mathrm{Add}(\omega, \kappa)$-names for functions $\mathbf{P} \to \mu$ and $(2^{\aleph_0})^{V[G]} = \kappa$ for $\kappa = ((2^{\aleph_0})^V)^+$ (Lemma 5.2).
   - Built the $\omega_1$-closure reflection to $W = V[G_\gamma]$ with uniform value bound $\delta < \kappa$ (Lemma 5.3).
   - Completed the Cohen-real contradiction over $W$ via the countable complete subforcing $\mathbb{Q}_0 = \mathrm{Add}(\omega, J)^W$, the splitting set $S \in W$ forcing $D_{q^*}^c$ finite, filter compatibility in $G_J$, and truncation $\tilde{k} : \mathbf{P} \to \delta$ in $W$ (Theorem 2.4).
   - Explicitly audited and documented the obstruction for the van Douwen--Kunen--van Mill $\mathrm{MA} + \mathfrak{c} = \aleph_2$ finite-support iteration model (Remarks 2.5 and 6.3), marking that subquestion `open (the obstruction stated exactly)`.
5. **Drafting, proofreading, and verification build:**
   - Drafted `PROOF_OR_REPORT.tex` in pure ASCII with zero dollar signs, ran `scripts/verify_build.py` (combinatorial sanity checks, 2-pass `pdflatex`, `pdfplumber` right-edge check, standing-rule lint, and metadata/hash consistency).
   - Caught and fixed during proofreading: one stray `$` typo, optional-bracket collision on `Lemma 5.3`, one `amsthm` + `enumerate` overfull box in `Corollary 2.3` (`\leavevmode`), AC vs BPI scope in the "if" direction of Theorem 2.1(3), explicit $\gamma \le \kappa$ statement in Lemma 5.2(2), Kunen locator hygiene, and bibliography URL wrap on p. 15 (`max_x1` reduced from `519.91pt` to `518.34pt` against `516.0pt` right edge across all 16 pages).
   - Copied verified `PROOF_OR_REPORT.pdf` and `PROOF_OR_REPORT.log` into `records/` and ran final `--check-meta` audit.
