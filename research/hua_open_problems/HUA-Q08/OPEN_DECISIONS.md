# Open Decisions for HUA-Q08

**Worker:** `Gemini 4 Neon (Google) at extra high effort, Antigravity, worker q08`  
**Date:** `2026-12-18`

1. **Scope of theories covered from Montpellier folder 161-2, pp. 39, 41–42:**
   - *Case:* Hua's Problem 8 (`hexagon:2611.00125v3`, p. 448) highlights rings with irreducible spectrum (sheet 39) and rings with zero-dimensional spectrum (sheet 42, distinguishing Krull dimension $\le 0$ and Krull dimension $0$ in its Lean remark), while also quoting Grothendieck's sheet 41 margin note (`encore un topos non cohérent`), which on sheets 39 and 41 refers to local rings of Krull dimension $0$ (every element invertible or nilpotent).
   - *Options:* Treat only $\mathbb{T}_{\mathrm{irr}}$ and $\mathbb{T}_{\dim = 0}$, or treat all five variants ($\mathbb{T}_{\mathrm{irr}}$, $\mathbb{T}_{\dim \le 0}$, $\mathbb{T}_{\dim = 0}$, $\mathbb{T}_{\mathrm{loc}, \le 0}$, $\mathbb{T}_{\mathrm{loc}, 0}$) uniformly.
   - *Decision:* Treated all five variants completely in `PROOF_OR_REPORT.tex`. Theorem 4.1 and Corollary 5.2 cover all four zero-dimensional / local zero-dimensional variants simultaneously with zero extra overhead, and Proposition 5.3 additionally confirms Grothendieck's sheet 41 characterization of $J_{\mathrm{loc}, 0}$ via local Artinian rings.

2. **Paywalled primary references (Makkai–Reyes 1977 and Johnstone 2002):**
   - *Case:* Neither M. Makkai & G. E. Reyes, *First Order Categorical Logic* (LNM 611, 1977) nor P. T. Johnstone, *Sketches of an Elephant* (2002) is available as a full text on local disk, and both are behind publisher paywalls.
   - *Options:* Cite Theorem 6.2.4 without re-proving it, or cite its verified bibliographic record while marking it "not inspected directly (paywalled)" and supplying a complete, self-contained proof.
   - *Decision:* Applied rule 1(b) of `PROMPT_HUA14_GEMINI.md`: credited both works with verified bibliographic metadata and explicit "not inspected directly (paywalled)" disclosures in Section 1.3, and included a complete, self-contained, choice-free proof of the countable-site enough-points theorem (Theorem 5.1) so no claim rests on an unopened source.

3. **Independent worker check for Gates 0, 3, and 5:**
   - *Case:* `PROMPT_HUA14_GEMINI.md` specifies that Gates 0, 3, and 5 should be checked by a worker other than the paper's writer, whereas worker `q08` was launched as the single worker for `HUA-Q08`.
   - *Options:* Leave `checked_by` blank, claim an independent check that did not occur, or record `q08`'s self-check explicitly with a pending-independent-review marker.
   - *Decision:* Recorded `Gemini 4 Neon (Google) at extra high effort, Antigravity, worker q08 (self-check; independent worker review pending)` in `PROVENANCE.tsv` and noted the limitation plainly in `GATES.md`, leaving any second-worker check to the coordinator merge stage.
