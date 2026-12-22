# Progress Ledger for HUA-Q09

- **Problem:** HUA-Q09 (Foliations and their quotient topoi; M. Hua, `hexagon:2611.00125v3`, Part II, Problem 9, p. 449; Fonds Grothendieck, Montpellier, cote 119, archive pp. 144--145, March 1986).
- **Worker:** `Gemini 4 Neon (Google) at extra high effort, Antigravity, worker q09`
- **Date:** 2026-12-19

## Dated progress entries

| Timestamp (UTC) | Phase / Gate | Movement | Details |
| --- | --- | --- | --- |
| 2026-12-19 12:02 | Resume & Section 1 standing | Established primary sources and local standing | Read dossier, `resume_q09.md`, French transcription of Montpellier cote 119 (`119_scan145.tex`--`146.tex`), Hua `2611.00125v3` p. 449 and bibliography pp. 464--466, and SGA 4 IV Ex. 9.8.1--9.8.3 in full. Inspected `res-foliations-2026-12-08.tex` and confirmed no prior work of ours bears on HUA-Q09. |
| 2026-12-19 12:08 | Open-access literature audit | Opened primary human papers and zbMATH records | Opened in full via Numdam: Rosenthal (1984, 1982), Kock--Moerdijk (1991), Moerdijk (1990, 1991), Pronk (1996). Inspected zbMATH and CrossRef records for paywalled/403 works (Kock--Moerdijk 1992 Zbl 0779.18005, Kock--Moerdijk 1996 Zbl 0973.54012, Moerdijk 1993 Zbl 0804.57014, Moerdijk 1988 Zbl 0706.18007, Rosenthal 1981 Zbl 0473.18004, Joyal--Tierney 1984 Zbl 0541.18002, Johnstone 2002 Zbl 1071.18001/2). |
| 2026-12-19 12:18 | Mathematical attack (refutations) | Refuted the bare statement of `2611.00125v3`, Grothendieck 1986, SGA 4 IV Ex. 9.8.3 i)/j)/l), Rosenthal 1984 Prop. 1.8 & Thms. 3.8/3.9/4.14, and holonomy functoriality | Constructed and proved all six counterexamples of Theorem 2.5 plus sharpness control Proposition 2.6(3), and proved the exact Hom-discreteness and lift-uniqueness criteria (Proposition 2.6(1)--(2)). |
| 2026-12-19 12:26 | Mathematical attack (equivalence theorem) | Proved exact monodromy equivalences $\mathcal{C}_{\mathrm{univ}} \simeq \mathcal{C}'_{\mathrm{sc}}$ and $\mathcal{C}_{\mathrm{lsc}} \simeq \mathcal{C}'_{\mathrm{lsc}}$ | Proved Lemmas 4.1--4.3 (atlas invariance, Beck--Chevalley left adjoint from connected-fibre basis, descent of $\operatorname{loc}(\ker \varphi)$-sheaves along topos-simply-connected fibres). Caught and closed the non-Galois cover subtlety ($E = (0, 2) \to S^1$) by unifying the free \'etale path groupoid quotient $\mathcal{G}_E = \mathcal{P}_1/{\equiv} \rightrightarrows T$ directly for all of $\mathcal{C}_{\mathrm{univ}}$ (Theorem 2.7), making Corollary 2.8 ($\mathcal{C}_{\mathrm{lsc}} \simeq \mathcal{C}'_{\mathrm{lsc}}$) an immediate specialization. |
| 2026-12-19 12:34 | Write-up, PDF build, proofread, and gates | Completed all deliverables with 0 errors and 0 overfull boxes | Wrote `PROOF_OR_REPORT.tex`, proofread line-by-line, removed all overfull boxes (`0` overfull boxes, `0` undefined refs/cites, `0` non-ASCII, `0` dollar signs, `0` words > 4pt past `540.0pt` right edge across 22 pages), archived byte-identical `.pdf` and `.log` in `records/`, and wrote `CHECK_EVENTS.tsv`, `PROVENANCE.tsv`, `GATES.md`, `PROOFREAD.md`, and `OUTCOME_SUMMARY.json`. |

## Open rows
- None. All mathematical statements in `PROOF_OR_REPORT.tex` are proved or refuted in full within this note. (Grothendieck's separate closing realization question on archive p. 145 is outside Problem 9's equivalence question and noted in Section 6.)
