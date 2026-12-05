# Chapter 1: the two site-acyclicity bridges

Audit date: 2026-12-05. Records addressed: **IDX-00470 / C-SA06-208** and **IDX-00471 / C-SA06-209**. Proposed text is in `CH01_SITE_BRIDGE_PROPOSED.tex`. Neither the chapter nor the master inventory was edited.

## 1. Conclusions and corrections to the inherited paraphrases

| Record | Exact recovered assertion | Relation to the published source | Required correction |
|---|---|---|---|
| IDX-00470, manuscript Proposition 3.1, cote 14/084, manuscript p. −22 | Five equivalent formulations: positive cohomology on every covering sieve vanishes; positive limit Čech cohomology on every site object vanishes; the corresponding Čech presheaves vanish; positive derived cohomology on every site object vanishes; the corresponding derived-cohomology presheaves vanish. | Exactly the three conditions of SGA 4, V, Proposition 4.3, after expanding two tautological objectwise/presheaf equivalences and reordering the conditions. | The inherited words “with the exact family and fibre-product conditions written in Proposition3.1” are inaccurate: **this proposition has no fibre-product hypothesis**. Such hypotheses occur in other single-cover constructions and in the next manuscript proposition. |
| IDX-00471, manuscript Proposition 3.3, cote 14/082, manuscript p. −23, proof on 14/088, p. −24 | A continuous functor `u:C→C′` preserves site acyclicity under a cofinal system of **source** covering families whose finite repeated intersections are represented on both sites and identified by `u`. | Follows by the explicit nerve argument below and SGA 4, V, Proposition 4.3. When restriction is the direct image of a geometric morphism, V, Proposition 4.9(2) also applies by the adjunction calculation in §5. | The index's “cofinal among covers of the target images” has the wrong direction. The manuscript requires good source covers refining every covering sieve of each `X∈C`. No cofinality in the set of covers of `u(X)` is assumed. The manuscript's assertion that continuity sends covering families to covering families is correct by SGA 4, III, Proposition 1.6. |

Thus the two existing chapter paragraphs on relative acyclicity and direct-image acyclicity are correct but do not yet print the whole recovered assertions. The proposed fragment supplies both statements with their full quantifiers. It does **not** identify manuscript Proposition 3.3 with published V, Proposition 4.9 merely from their topics.

## 2. Source receipt and scope

The three French manuscript transcriptions were read in full, including the proof continuation on 14/088. The English transcriptions of 14/084 and 14/082 were also consulted. No manuscript scan image was adjudicated; the uncertain acronym on 14/082 and 14/088 and the apparent `C''` in the preceding sentence remain transcription issues. The mathematical statement below does not depend on resolving the acronym.

The published mathematical text was read in the supplied French LaTeX: Exposé III, Definition 1.1 and Proposition 1.2 with surrounding adjunction discussion, and the complete statement and proof of Proposition 1.6; Exposé V, Proposition 2.3.4 and its proof, Theorem 3.2 and Corollaries 3.3–3.5, §4.2 and the complete statements and proofs of Propositions 4.3 and 4.9. The source pagination for V is pp. 29–30 for 4.3 and pp. 31–32 for 4.9. These are the supplied edition's original-page markers, **not a claim that the original printed-page scans were inspected**. Attempts to open the original III and V PDFs at the re-edition site failed; its index also returned HTTP 503. The supplied primary mathematical source remains available and is sufficient for the statement comparison, with this edition limit recorded explicitly.

| File, relative to workspace root | SHA-256 |
|---|---|
| `source/his_french/14/14_scan084.tex` | `062f89817c8b2b33c3a8a161abc5268089f90b93a8e465f096efb2be84a9caea` |
| `source/his_french/14/14_scan082.tex` | `a50d98d10de957d61fd44cf32cf2a6e240fecf3ca881ff547a0ca1cb7a2b8e1c` |
| `source/his_french/14/14_scan088.tex` | `0d913b4211d0d1edc4fd95bde0081eebed2ad6771482e24cce00ba4cf6b7cffa` |
| `source/latex_sources/SGA4_FR/current/03/03.tex` | `d56d0b5bbdc886b7de67729fc6a5049a367a06da7f6f4dedabd4efa34a802199` |
| `source/latex_sources/SGA4_FR/current/05/05.tex` | `39f00442b2f232640b21007f2ea3680a61fcbdeb531587855540217ecb28c96c` |
| `tmp_sources/stacks_02UO.html` | `25461703c15c64268a83aeea86062c44cc2769de486a28ca81ff49afeb49f231` |

Precise LaTeX locators: III Definition 1.1, lines 51–60; III Proposition 1.6 and proof, lines 384–462; V Proposition 2.3.4 and proof, lines 1036–1064; V Corollary 3.4, lines 1427–1464; V §4.2 and Proposition 4.3, lines 1561–1606; V Proposition 4.9 and proof, lines 1668–1715. These line locators supplement, rather than replace, statement numbers.

The work here is a **post-exposure source comparison and written proof reconstruction**, not a statement-first independent proof check. It uses no numerical experiment and makes no new priority claim. No source originals were added to the deliverable tree.

## 3. Exact bridge for manuscript Proposition 3.1

Write `E=Sh(C)`, `Ĉ=PSh(C)`, and `jX=a(h_X)` for the sheaf associated to the representable presheaf of an object `X`. The site need not be subcanonical. If `F` is an abelian sheaf, write `iF` for its underlying presheaf and

\[
\mathcal H^q(F)(X)=H^q(E/jX,F|_{jX}),\qquad
\check H_C^q(X,F)=\varinjlim_{R\in\operatorname{Cov}_C(X)}H^q(R,iF).
\]

Here covering sieves are ordered by refinement, and `H^q(R,iF)` means cohomology in the presheaf topos, equivalently `Ext^q_{Ab(Ĉ)}(Z[R],iF)`. This is the manuscript's `H^q(C^/R, H^0(F))`. Put `\check{\mathcal H}_C^q(F)(X)=\check H_C^q(X,F)`.

The matching is:

| Manuscript 3.1 | Published V, Proposition 4.3 |
|---|---|
| (i) every covering sieve has zero positive cohomology | (ii) |
| (ii) every object has zero positive limit Čech cohomology | (iii) |
| (ii bis) the positive Čech presheaves are zero | Objectwise restatement of (iii) |
| (iii) every object has zero positive derived cohomology | (i), with the definition in V, §4.2 |
| (iii bis) the positive derived-cohomology presheaves are zero | Objectwise restatement of (i) |

The proof has exactly three substantive steps. If all positive `\mathcal H^q(F)` are zero, the covering-sieve spectral sequence of V, Theorem 3.2 collapses, giving `H^n(R,iF)≅H^n(jX,F)=0` for every covering `R→h_X` and `n>0`. Sieve vanishing implies limit Čech vanishing by the displayed filtered colimit. Finally, the edge comparison of V, Corollary 3.4 is an isomorphism in degree one, and in degree `n` whenever the positive derived-cohomology presheaves below degree `n` vanish. Induction therefore converts vanishing of every positive limit Čech group into vanishing of every positive derived-cohomology presheaf. The two remaining equivalences are the definition of a zero presheaf.

For modules over a sheaf of rings the conclusion is unchanged, since V, Corollary 3.5 identifies their cohomology with that of the underlying abelian sheaf. No finite-product representability assumption is needed for this sieve formulation. It is essential that the *presheaves themselves* vanish; their associated sheaves vanish for every coefficient sheaf in positive degree and cannot distinguish acyclic coefficients.

## 4. Exact site theorem and proof for manuscript Proposition 3.3

Let `u:C→C′` be continuous in the sense of SGA 4, III, Definition 1.1: restriction of a sheaf along `u` is a sheaf. Assume that for every `X∈C` and every covering sieve `R→h_X` there is a covering family `U=(U_i→X)_{i∈I}` such that its generated sieve `R_U` lies in `R` and, for every nonempty finite tuple `(i_0,…,i_p)` including tuples with repetitions:

1. `W_{i_0…i_p}=U_{i_0}×_X⋯×_XU_{i_p}` is represented in `C`.
2. The corresponding fibre product of `u(U_i)` over `u(X)` is represented in `C′`.
3. The canonical comparison from `u(W_{i_0…i_p})` to that fibre product is an isomorphism.

There is **no requirement that the index set I be finite**, and no requirement about covers of `u(X)` being refinable by image covers. Global existence of fibre products and their preservation by `u` is a sufficient stronger condition. The actual statement only needs the selected covering nerves.

**Conclusion.** If `G` is `C′`-acyclic, then `(u_sG)(X)=G(uX)` is `C`-acyclic.

**Why the image family covers.** For every sheaf of sets `F` on `C′`, the sheaf condition on `u_sF` implies that `F(uX)→∏_iF(uU_i)` is injective. By sheafified Yoneda this says that `⨿_i j′uU_i→j′uX` is epimorphic. Hence `u(U)` covers `uX`. This is precisely SGA 4, III, Proposition 1.6, implication (i)⇒(ii); it does not require the fibre-product assumptions. Continuity alone does not provide the remaining nerve identifications.

**The represented-nerve lemma.** For any family whose indicated finite intersections are represented, the augmented presheaf complex

\[
P_p=\bigoplus_{(i_0,\ldots,i_p)\in I^{p+1}}
\mathbb Z[h_{W_{i_0\ldots i_p}}],\qquad
P_\bullet\longrightarrow\mathbb Z[R_U]
\]

with alternating face differential is a projective resolution. To check exactness at an object `V∈C`, separate the summands according to the arrow `f:V→X` in `R_U(V)`. The choices of a factorization of `f` through one of the `U_i` form a nonempty set `S_f`. The resulting augmented complex is the free chain complex of the Čech nerve `S_f^{p+1}→{*}`; choosing one element of `S_f` gives a contracting homotopy. Thus it is exact objectwise. Each `Z[h_W]` is projective because `Hom(Z[h_W],M)=M(W)` and evaluation of abelian presheaves is exact. Consequently

\[
H^q(R_U,M)=H^q\!\left(
\prod_i M(U_i)\longrightarrow
\prod_{i_0,i_1}M(W_{i_0i_1})\longrightarrow\cdots\right).
\]

This gives the needed case of the computation used in SGA 4, V, Proposition 2.3.4. The published setup there assumes the covering arrows are quarrable, which provides more base changes than the present proof needs. The resolution argument makes explicit why the manuscript's own represented-nerve hypothesis suffices.

Apply the lemma on the two sites. The canonical comparison isomorphisms respect all projections and hence all Čech differentials. Therefore

\[
C^\bullet(U,i(u_sG))\cong C^\bullet(u(U),iG).
\]

Since the image family covers and `G` is `C′`-acyclic, V, Proposition 4.3 gives `H^q(R_{u(U)},iG)=0` for `q>0`; the nerve lemma gives the same vanishing for `H^q(R_U,i(u_sG))`. The good covering sieves `R_U` are cofinal among all covering sieves on `X` by the stated source refinement condition. They are directed under refinement: refine the intersection of any two covering sieves by another good cover. Passing to the filtered colimit yields `\check H_C^q(X,u_sG)=0`. Proposition 4.3, or §3 above, now proves the conclusion.

For ringed sites, a homomorphism `A→u_sA′` equips `u_sG` with its module structure; V, Corollary 3.5 reduces the cohomological assertion to this same abelian argument. No flatness is required.

## 5. Precise relation to published V, Proposition 4.9

Do not silently treat an arbitrary continuous functor as defining a geometric morphism. Its restriction functor has a left adjoint (SGA 4, III, Proposition 1.2), but the definition of continuity does not say that the left adjoint preserves finite limits.

If, in addition, `u_s` is the direct image `f_*` of a geometric morphism `f:E′→E`, then for every `X∈C` and `F∈E′` there are natural isomorphisms

\[
\operatorname{Hom}_{E′}(f^{-1}jX,F)
\cong\operatorname{Hom}_E(jX,f_*F)
\cong F(uX)
\cong\operatorname{Hom}_{E′}(j′uX,F).
\]

Yoneda gives `f^{-1}jX≅j′uX`. Take the generating families `S′={jX:X∈C}` in the target `E` and `S={j′Y:Y∈C′}` in the source `E′`. Then `f^{-1}(S′)⊂S` up to isomorphism. Published V, Proposition 4.9(2) applies, giving exactly the desired relative acyclicity preservation. Its proof uses the vanishing of the higher direct-image sheaves and the Leray spectral sequence in the general case. The inverse image in this generator condition is that on topos objects, not the tensor-modified inverse-image functor on modules.

This conditional bridge is valid and precise; it does not replace the site argument in §4 by an unsupported assumption that every continuous functor has a left-exact left adjoint. Preservation of injective modules in V, Proposition 4.9(3) is a separate statement requiring a flat morphism of ringed topoi. Neither manuscript proposition asserts injectivity.

## 6. Optional Euler trace example

The official [Stacks Project, §42.66, tag 02UO](https://stacks.math.columbia.edu/tag/02UO), opened on 2026-12-05, states Grothendieck–Riemann–Roch for a proper smooth morphism and a vector bundle whose higher direct images are finite locally free. It explicitly gives the case of a morphism to a field. For a smooth projective scheme `X/k` and a vector bundle `E`, the higher direct images are the finite-dimensional vector spaces `H^i(X,E)`, so its hypotheses apply. Additivity gives

\[
\chi_X:K_0(X)\longrightarrow\mathbb Z,
\qquad
\chi_X(\xi)=\deg\bigl(\operatorname{ch}(\xi)\operatorname{Td}(T_{X/k})\bigr).
\]

Here `K_0` may be defined using vector bundles; the right side is computed in the rational Chow group, taking the zero-dimensional part before degree. Its value for an integral class is nevertheless the integer Euler characteristic. For a pure `d`-dimensional `X`, this is the usual integral of the codimension-`d` component. The tag is a **statement citation**: its last paragraph defers a proof to a future location, so this audit does not claim that a proof is supplied there or was checked there.

For example, on `P^1_k`, put `h=c_1(O(1))`. Then `h²=0`, `deg(h)=1`, `ch(O(m))=1+mh`, and `Td(T_{P^1/k})=1+h`; hence `χ(O(m))=m+1` for every integer `m`. This is an additive Euler functional on `K_0`; no perfect-pairing claim follows merely from this formula.

## 7. Bibliography and proposed citation keys

Verdier, J.-L. (1972a). Fonctorialité des catégories de faisceaux. In *Théorie des topos et cohomologie étale des schémas (SGA 4), Tome 1* (Lecture Notes in Mathematics, Vol. 269, pp. 265–297). Springer. https://doi.org/10.1007/BFb0081554. Publisher metadata was opened; the dates in 2006 are online publication metadata, not the original publication year. Proposed key: `SGA4III`.

Verdier, J.-L. (1972b). Cohomologie dans les topos. In *Théorie des topos et cohomologie étale des schémas (SGA 4), Tome 2* (Lecture Notes in Mathematics, Vol. 270, pp. 1–82). Springer. https://doi.org/10.1007/BFb0061320. Use the existing key `SGA4V`; the source-reading and metadata receipt is also in `CH01_CLASSICAL_SOURCES.md`.

The Stacks Project Authors. (2026). Grothendieck–Riemann–Roch (Section 42.66, tag 02UO). *The Stacks Project*. Retrieved December 5, 2026, from https://stacks.math.columbia.edu/tag/02UO. Proposed key: `StacksRR`.

The proposed TeX fragment contains comments with ready-to-transfer BibTeX entries for the two new keys. It has not been inserted into the manuscript. A separate four-page harness compiled successfully with the project's LuaLaTeX environment, the manuscript's page dimensions and main font, and resolved citation/cross-reference keys. The final log reports no overfull boxes, undefined references, or missing characters. The initial system `pdflatex` attempt had no installed format; an initial LuaLaTeX harness used an unavailable bitmap-font configuration, then was corrected to the project's font configuration. Two paragraph overflows were corrected before the final successful run. Harness and logs remain in `tmp/ch01_site_bridge_check*`, outside the deliverable. These are syntax/layout checks, not mathematical certification.
