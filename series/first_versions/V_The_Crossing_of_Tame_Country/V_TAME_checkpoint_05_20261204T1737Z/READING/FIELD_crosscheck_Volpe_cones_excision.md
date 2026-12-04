# Volpe: fibrewise cones and tubular excision

## Checked conclusion

The two locators are reversed in the supplied `DECISIVE_STEPS.md`, line 34. **Lemma 2.13 is the proper fibrewise-cone formula. Corollary 2.17 is the tubular open-cover/excision formula.** The actual tubes manuscript, line 228, cites them in the correct roles. This check finds a documentation error in the audit description, not a reversal in the paper’s proof.

## Source and reading scope

Volpe, M. (2025). Verdier duality on conically smooth stratified spaces. *Algebraic & Geometric Topology, 25*(2), 919–950. https://doi.org/10.2140/agt.2025.25.919. The published PDF records publication on 16 May 2025.

Primary published source already downloaded by the v3 reader: `external_sources/v3_classical/Volpe2025.pdf`, 633,130 bytes; SHA-256 `5bc7743ef7ca4b8132049dd3800ddb8462d60ca4b5ddf8812c0d51d5b044c93a`.

The precise published passage is pp. 929–931, including Definition 2.9, Lemma 2.10 and its proof, equation (2.12), Lemma 2.13 and its full proof, the unzip/link construction (2.14), the tubular embedding (2.16), Corollary 2.17 and its proof, and Remark 2.18. The beginning of Proposition 2.19 on pp. 931–932 was read to identify the subsequent use. These are PDF pages 13–16. The same passages in the supplied TeX were read at `source/library/arXiv_2206.02728/dualizing.tex`, lines 475–590. Published numbering and statements agree with the supplied source at the two assigned locators.

For application, the tubes manuscript’s entire local definition and proof at lines 214–229 was read, together with the preceding distinction from a forward-tame germ. The full Volpe duality theorem and the complete tubes manuscript were not assigned to this reader and are not represented as checked here. The DOI landing page was not accessible through the indexing tool; the published PDF itself supplies the bibliographic metadata.

## 1. Lemma 2.13: the cone formula

Its hypothesis is a **proper conically smooth fibre bundle** (\pi:L\to X). The fibrewise cone is the pushout of conically smooth stratified spaces

\[
C(\pi)=X\coprod_{L\times\{0\}}(L\times\mathbb R_{\geq0}).
\]

The radial half-line has its two-stratum structure: zero and its positive complement. The induced square

\[
\begin{matrix}
\operatorname{Exit}(L)&\longrightarrow&\operatorname{Exit}(L\times\mathbb R_{\geq0})\\
\downarrow&&\downarrow\\
\operatorname{Exit}(X)&\longrightarrow&\operatorname{Exit}(C(\pi))
\end{matrix}
\]

is a pushout in (\mathrm{Cat}_\infty).

The proof uses exit-path van Kampen to reduce to a basic open set in the base, trivializes the bundle there using Ayala–Francis–Tanaka Corollary 7.1.4, and uses preservation of finite products to reduce to a compact fibre over one point. The remaining assertion is the ordinary cone result cited to their Lemma 6.1.4. Properness supplies compact fibres in this reduction; it does not require the entire total space (L) to be compact when (X) is noncompact.

Because (\operatorname{Exit}(\mathbb R_{\geq0})=[1]), the upper right category is (\operatorname{Exit}(L)\times[1]). The top horizontal map is its zero-end inclusion. Over a point the pushout freely adjoins an **initial** object to the link exit category. Replacing the radial category by a point before groupoid completion would erase the exit direction and is not the stated formula.

The lemma does not say that the exit functor preserves arbitrary topological pushouts or arbitrary mapping cylinders. Its proper, conically smooth bundle hypothesis and the product stratification are part of the argument. No finite global label poset or compactness of the entire ambient space is separately imposed in the statement; the finite recursive setup in the tubes paper adds its own finiteness for induction.

## 2. Corollary 2.17: excision for the actual tubular cover

Its hypothesis is a **proper conically smooth constructible embedding** (X\hookrightarrow Y). The preceding unzip/link construction supplies the proper constructible link projection (\pi_X:\operatorname{Link}_X(Y)\to X). The cited tubular-neighborhood theorem supplies a map (C(\pi_X)\hookrightarrow Y) under (X), with open image and the specified refinement relation to the ambient stratification.

The tildes in Corollary 2.17 matter. They denote the stratifications on the tube and its positive link product obtained through that embedding. With this notation the square

\[
\begin{matrix}
\operatorname{Exit}(\widetilde{\operatorname{Link}_X(Y)\times\mathbb R_{>0}})
&\longrightarrow&\operatorname{Exit}(Y\setminus X)\\
\downarrow&&\downarrow\\
\operatorname{Exit}(\widetilde{C(\pi_X)} )&\longrightarrow&\operatorname{Exit}(Y)
\end{matrix}
\]

is a pushout in (\mathrm{Cat}_\infty). The proof is one application of Lurie’s exit-path van Kampen theorem to the open tube and the open complement. It is not the proof of the fibrewise-cone calculation: that is the preceding lemma.

This distinction also prevents replacing an arbitrary constructible link bundle over a stratified base by the particular fibre bundle assumed in Lemma 2.13 without checking its local form. The corollary needs the actual tubular cover and its induced stratifications; it obtains excision directly from that cover.

Remark 2.18 permits the tubular-neighborhood existence argument when the embedding factors as a proper constructible embedding into an open subspace of (Y), followed by an open conically smooth embedding. A stratum can be treated this way in the appropriate upward-open union of strata. This is a local relaxation, not the deletion of all properness/constructibility requirements from the lemma or corollary.

## 3. Application to the recursive-collar proposition

At lines 214–229 the tubes manuscript explicitly chooses a minimal stratum (A), a proper conically smooth stratified fibre bundle (q:H\to A), a collared remainder (W), and a presentation by its fibrewise mapping cylinder. Positive radial levels have the product stratification, and the collar identification is required to be a conical chart on the open side. These are exactly the data needed for the following two separate steps.

First, Lemma 2.13 identifies the exit category of the cone neighborhood with

\[
\operatorname{Exit}(A)
\coprod_{\operatorname{Exit}(H)\times\{0\}}
\bigl(\operatorname{Exit}(H)\times[1]\bigr).
\]

Second, the open-cover theorem glues its positive part to the enlarged open complement. The collar homotopy identifies that complement with the intended remainder without changing strata. This is the role of Corollary 2.17, or directly Lurie Theorem A.7.1. Since (A) is a single unstratified manifold label, its exit category is its ordinary singular homotopy type. The final pushout is therefore the one displayed in the tubes proposition.

The treatment of ignored old faces is also an actual hypothesis check: deleting those faces restricts the link bundle by a base change because the old link faces are pulled back from old base faces. Properness is preserved by that base change. Without this pullback compatibility, simply deleting part of a proper total space would not justify saying that the remaining projection is still proper.

Naturality is for maps preserving the specified cone/collar presentation, as the paper says. The proof does not assert naturality for arbitrary stratum-preserving continuous maps. Nor does a forward-tame deformation alone provide these cone charts; that weaker setting is explicitly separated in the preceding proposition.

## 4. Record correction

The audit sentence should assign “proper fibrewise cone” to Lemma 2.13 and “tubular open-cover excision” to Corollary 2.17. The source and tubes proof require no exchange of labels. The reader-facing explanation should retain the two different hypothesis lists, the two-stratum radial category ([1]), and the ambient-induced stratifications in the excision square.

**Check event:** 4 December 2026; GPT-6 Astra Pro, `read_forms` agent, current run; effort setting unavailable; targeted primary-source proof check. Van Kampen and the cited Ayala–Francis–Tanaka local triviality/cone theorems remain explicitly imported dependencies; this check verifies Volpe’s use and the tubes application, not independent proofs of those general theorems.
