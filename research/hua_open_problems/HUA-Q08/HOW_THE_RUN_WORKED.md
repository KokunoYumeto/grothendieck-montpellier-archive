# How the Run Worked for HUA-Q08

**Worker:** `Gemini 4 Neon (Google) at extra high effort, Antigravity, worker q08`  
**Date:** `2026-12-18`

This record documents the sources read, the approaches attempted, where initial approaches stalled, and what led to the final proofs in `PROOF_OR_REPORT.tex`.

## 1. Reading primary sources
- **Montpellier folder 161-2 (`his_french/161-2/161-2_scan040.tex`, `042.tex`, `043.tex`):** Revealed that sheet 39 contains item 8 (*Anneau irréductible*) and item 10 (*Anneau local de dim 0*), sheet 41 characterizes the local dimension-0 topology via local Artinian rings with the margin note *"encore un topos non cohérent"*, and sheet 42 contains item 12 (*Anneau compact*, i.e., zero-dimensional spectrum) via unique idempotent decompositions $(e, g)$ with $e^2=e$, $fg=e$, $(1-e)g=0$, $(1-e)f^n=0$, and the margin question *"topologie non cohérente ! A-t-elle assez de pts ??"*.
- **SGA 4 Exposé III and Exposé VI (`latex_sources/SGA4_FR/current/03/03.tex`, `06/06.tex`):** Reading Exposé III §3.1, Prop. 3.2, Thm. 4.1 and Exposé VI §§1–2 (especially Def. 1.13, Cor. 1.15, Def. 2.3, Exercise 2.17(a)–(c), and Deligne's Appendix §9) directly grounded the intrinsic, presentation-independent finiteness properties of coherent and locally coherent topoi.

## 2. Approaches for presentation-independent non-coherence

### Approach 1 (Initial ultracategory / generic-ring route — stalled on $\mathcal{E}_{\mathrm{irr}}$)
- *Motivation:* Coherent topoi have ultraproducts on their categories of points (Makkai 1987, Lurie *Ultracategories*). Attempting to compare the intrinsic ultraproduct point $p_{\mathcal{U}}$ of a hypothetical coherent presentation with the algebraic ultraproduct $\prod D_n / \mathcal{U}$ yielded a canonical ring homomorphism $\tau_{\mathcal{O}} : p_{\mathcal{U}}^*(\mathcal{O}) \to \prod D_n / \mathcal{U}$, which is surjective once $\mathcal{O}$ is covered by a coherent object $K \twoheadrightarrow \mathcal{O}$.
- *Where it stalled:* Proving $\tau_{\mathcal{O}}$ injective required knowing that $K \times_{\mathcal{O}} K \hookrightarrow K \times K$ is quasi-compact, i.e., that $\mathcal{O}$ is quasi-separated. A quick counterexample check (quotienting a representable in a coherent presheaf topos by a non-quasi-compact equivalence relation) showed that coherent topoi can contain supercompact non-quasi-separated objects. So this route was set aside.

### Approach 2 (Subobjects of $1_{\mathcal{E}}$ — settles zero-dimensional topoi, separates $\mathcal{E}_{\mathrm{irr}}$)
- *Motivation:* In any coherent topos, $1_{\mathcal{E}}$ must be quasi-compact (SGA 4 VI Def. 2.3). Testing closed terms in $\operatorname{Sub}_{\mathcal{E}}(1_{\mathcal{E}})$ showed:
  - In $\mathcal{E}_{\mathrm{irr}}$, $\mathbb{Z}$ is an initial model, so $1_{\mathcal{E}_{\mathrm{irr}}}$ is supercompact — ruling out any refutation via $\Sub(1)$ alone.
  - In all four zero-dimensional topoi ($\mathcal{E}_{\dim\le 0}, \mathcal{E}_{\dim=0}, \mathcal{E}_{\mathrm{loc},\le 0}, \mathcal{E}_{\mathrm{loc},0}$), specializing $\forall x\,\bigvee_{n\ge 1}\exists y\,(x^n = x^{n+1}y)$ to the closed term $x = 2$ gives $1_{\mathcal{E}} = \bigcup_{n\ge 1} V_n^{(2)}$, which never stabilizes (witnessed by $\mathbb{Z}/2^{N+1}\mathbb{Z}$).
- *Strengthening to non-local-coherence:* Pushing the same argument to any quasi-compact object $K$ with $p_{\mathbb{Q}}^*(K) \neq \varnothing$ reduced $V = \im(K \to 1_{\mathcal{E}})$ to a finite cover by $\widetilde{h}_{A_j}$, yielding a map $A_j \to \mathbb{Z}[1/M] \subset \mathbb{Q}$; choosing any prime $p \nmid M$ produced maps $A_j \to \mathbb{Z}/p^{k+1}\mathbb{Z}$ for all $k \ge 1$ and contradicted quasi-compactness of $V$ against $1_{\mathcal{E}} = \bigcup_n V_n^{(p)}$. This gave Theorem 4.1.

### Approach 3 (Direct site reduction + SGA 4 VI Exer. 2.17 — settles $\mathcal{E}_{\mathrm{irr}}$)
- *Motivation:* Inspecting the supercompact objects $\widetilde{h}_B$ for $B \in \Ringfpirr$ showed that every $A \in \Ringfp$ is covered by quotients in $\Ringfpirr$ via Noetherian induction, while the induced topology on $\mathcal{C}_{\mathrm{irr},0} = (\Ringfpirr)^{\op}$ is trivial (verified directly via SGA 4 III Prop. 3.2 and the point $p_B$). The Comparison Lemma (SGA 4 III Thm. 4.1) thus gives $\mathcal{E}_{\mathrm{irr}} \simeq \Psh(\mathcal{C}_{\mathrm{irr},0})$.
- *Refuting quasi-separated generation:* By SGA 4 VI Exercise 2.17(b) (retract stability of quasi-separatedness, Cor. 1.15), a presheaf topos admits a generating family of quasi-separated objects iff every fiber product of representables is quasi-compact. Testing the two-branch tensor product $\mathbb{Z}[i] \otimes_{\mathbb{Z}} \mathbb{Z}[i] \cong \mathbb{Z}[X,Y]/(X^2+1, Y^2+1)$ modulo $2^n$ produced the finite local Artinian rings $R_n = (\mathbb{Z}/2^n\mathbb{Z})[X,Y]/(X^2+1, Y^2+1) \in \Ringfpirr$, where $X-Y$ and $X+Y$ have product $0$ and exact nilpotency index $n+1$. This gave Theorem 3.1.

## 3. Approach for enough points
- Because both classes fail local coherence, Deligne's theorem (SGA 4 VI Prop. 9.0) does not apply. Adapting Deligne's projective-system refinement method (SGA 4 VI Lemmas 9.1–9.2) to countable sites with countably many generating covers via a deterministic Cantor pairing dovetailing enumeration yielded a complete, self-contained, choice-free proof of the countable-site case of Makkai–Reyes Theorem 6.2.4 (Theorem 5.1), followed by verification of the countability hypotheses for all five topoi and countable intersections (Corollary 5.2), and explicit conservative point families ($\Ringfpirr$ for $\mathcal{E}_{\mathrm{irr}}$; $A_{\mathfrak{p}}/\mathfrak{p}^k A_{\mathfrak{p}}$ for $\mathcal{E}_{\mathrm{loc},0}$, Proposition 5.3).
