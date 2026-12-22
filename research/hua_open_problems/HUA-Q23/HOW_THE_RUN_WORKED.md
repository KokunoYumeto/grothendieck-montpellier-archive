# How the Run Worked (HUA-Q23)

- **Worker:** `Gemini 4 Neon (Google) at extra high effort, Antigravity, worker q23`
- **Date:** 2026-12-19
- **Problem:** HUA-Q23 (Effectivity of descent of quasi-coherent sheaves along non-quasi-compact universal effective epimorphisms in ZFC; `hexagon:2612.00854v2` Section 6, `hexagon:2612.01107v3` Problem 13).

## Workflow Summary

1. **Source reading and local sweep:** Read the dossier (`HUA-Q23_dossier.md`), continuation notes (`resume_q23_r2.md`), local Hexagon paper `2612.00257v1`, local Stacks Project TeX sources (`0EUA`, `0EUD`, `0EUE`, `0EUF`, `0EUG`, `08WE`, `08XA`), and open-access primary PDFs of Andr\'e--Fiorot (`arXiv:1912.04957`), Rydh (`arXiv:0710.2488`), Pitz--Suabedissen (`arXiv:1310.0678v3`), and Pearl (`arXiv:math/0312456`) staged strictly in the private scratch directory outside `HUA-Q23\`.
2. **Mathematical audit:** Independently audited every proof step before drafting:
   - Generalized Stacks Tag `0EUE` to arbitrary proper filters satisfying (F1) and (F2), isolating pure-ZF validity for Claim I and $\mathbf{Aff}$ versus ZF + BPI for Claim II and $\mathbf{Sch}$ (and ZFC for the "if" direction of Proposition 5.4 of `2612.00854v2`).
   - Verified the explicit Fubini filter $\mathrm{Fin} \times \mathrm{Fin}$ and $\{0,1\}$-valued coherent non-trivial family in pure ZF.
   - Verified the complete Cohen-model forcing proof in $V[\mathrm{Add}(\omega, ((2^{\aleph_0})^V)^+)]$ for arbitrary $p$-primary abelian group coefficients $(T_p)$ and isolated the exact obstruction for finite-support c.c.c. iterations of uncountable posets (van Douwen--Kunen--van Mill 1989).
3. **Build and audit:** Compiled `PROOF_OR_REPORT.tex` via 2-pass `pdflatex`, ran finite-grid combinatorial checks and full PDF/lint/TSV/hash verification via `scripts/verify_build.py --check-meta`, and copied `PROOF_OR_REPORT.pdf` (`sha256: 580d794d66f3bf83afc93f7aad9941c2732e54036a9511a5a7794734325deb9e`) and `PROOF_OR_REPORT.log` into `records/`.
