# Chapter 1: classical source verification

Audit date: 2026-12-05. Scope: the specific passages identified below were opened and read, and their hypotheses were compared with the supplied correspondence chapter and seven manuscript transcriptions. This is a source and statement audit. It is not a new proof of the classical results, a claim to have checked every dependency of their proofs, or a priority determination. The master inventory was not edited during this assignment. The companion TSV records the individual matches.

## 1. Editions and bibliographic identity

**SGA 4, Exposé V.** The supplied French LaTeX identifies J.-L. Verdier as the author of *Cohomologie dans les topos*. The publisher's chapter record independently verifies the chapter author, 1972 copyright, Lecture Notes in Mathematics 270, chapter pages 1–82, and DOI [10.1007/BFb0061320](https://doi.org/10.1007/BFb0061320). The publisher's 2006 online dates are not the original publication year. Mathematical content was read from the supplied LaTeX, not from a newly downloaded scan. The page numbers in §2 below are the supplied edition's `pageoriginal` markers: they are explicitly **source pagination**, not independently checked printed-page images. Statement numbers and source line locators are the primary identifiers.

**Milne 2008.** The supplied `Milne2008.txt` was checked against the author's [Abelian Varieties, version 2.00](https://www.jmilne.org/math/CourseNotes/AV.pdf). The cover says March 16, 2008, while the internal version history says March 17, 2008. Cite the year and version; do not silently resolve this one-day metadata discrepancy. The file has 172 PDF pages, corresponding to vi + 166 numbered pages. Printed page 49 is PDF page 55. Relevant statements and proofs were read in the supplied text and the author PDF; rendered pages 49, 55, 56, and 58 were visually checked where extraction loses mathematical symbols.

**Milne's corrected article.** The author PDF [Abelian Varieties, January 2, 2022](https://www.jmilne.org/math/xnotes/AVs.pdf) identifies itself as the corrected original TeX of the 1986 chapter in *Arithmetic geometry*, pp. 103–150, with unchanged numbering. Locators below refer to the inspected 2022 version's own pages. This does not claim that the original printed 1986 chapter or Mumford's book was opened.

**Known errata.** The author's [course-note errata](https://www.jmilne.org/math/CourseNotes/errata.html), section “Abelian Varieties v2.00,” was opened. It credits the correction of `f` to `α` in Proposition 13.2(b) to Everett Howe. It also records defects in the original proof of Theorem 10.15 and links an explicit [replacement proof](https://www.jmilne.org/math/CourseNotes/ProofOf1015.pdf), which was opened and read. These corrections are already acknowledged by the author; they are not findings of this project.

### Byte-level provenance

Paths are relative to the workspace root, outside the deliverable where they begin with `source/` or `tmp/`. The source texts and downloaded PDFs must not be copied into the deliverable ZIP.

| File | SHA-256 |
|---|---|
| `source/latex_sources/SGA4_FR/current/05/05.tex` | `39f00442b2f232640b21007f2ea3680a61fcbdeb531587855540217ecb28c96c` |
| `source/library/Milne2008/Milne2008.txt` | `9b22cc69ece1bb0355d727c804b0003b54da73ca7e9206d65a96a9f0bb1fa1d7` |
| `tmp/classical_sources/Milne_AV_v200.pdf` | `f5ca4e63e5092a4b102daad1470e4cbed5fe8f82115e3a28c8881e3f67f6aaef` |
| `tmp/classical_sources/Milne_AVs_2022.pdf` | `bffdf81c57c77420b5454b31270007989d12f332abea62424be15c424079fc7c` |
| `tmp/classical_sources/Milne_ProofOf1015.pdf` | `813066670b7b7ceed18a2d0fa937b22d75d281e44228e530686037402a87dd86` |
| `source/draft/HEXAGON_SERIES_II_MOTIVES_2_checkpoint_26_20261205T1021Z/work/book/b_correspondences.tex` | `f26ef080ccd4b6085186ff5cd4d764ebd58d6cdcfa693e35768da71752b565ec` |
| `source/his_french/14/14_scan077.tex` | `05473ad74efa2c33764a7fa4c0a814815ba6ce98e0d968a64907387a1f77a908` |
| `source/his_french/14/14_scan079.tex` | `548a376444b830772db3e14832e5a2942f46a9f44b7523aa0107b20abcb486ff` |
| `source/his_french/14/14_scan082.tex` | `a50d98d10de957d61fd44cf32cf2a6e240fecf3ca881ff547a0ca1cb7a2b8e1c` |
| `source/his_french/14/14_scan084.tex` | `062f89817c8b2b33c3a8a161abc5268089f90b93a8e465f096efb2be84a9caea` |
| `source/his_french/14/14_scan086.tex` | `47fd0f6237dd95d28b21256eb1db5c0b2d0fe3814feb2220e60b96708f378e59` |
| `source/his_french/14/14_scan088.tex` | `0d913b4211d0d1edc4fd95bde0081eebed2ad6771482e24cce00ba4cf6b7cffa` |
| `source/his_french/14/14_scan090.tex` | `25af8be56f3415bde57d4a84921b7af9f55e538f7469d6d0e08ffd9d9c785734` |

The publisher metadata and errata HTML were read through web retrieval. Original HTML bytes were not retained, so no original-HTML SHA-256 is asserted. The exact source files and PDFs used for mathematics do have the hashes above. An HTML download returned HTTP 406; this does not change the successful web reading or justify inventing a hash.

## 2. SGA 4 hypotheses and comparison with chapter lines 539–652

All locators below refer to `latex_sources/SGA4_FR/current/05/05.tex`.

| Source | Exact scope and conclusion | Chapter comparison |
|---|---|---|
| V, Cor. 3.3; lines 1410–1425; source pp. 26–27 | A ringed site, an object X, and a covering family whose arrows to X are **quarrable**: the necessary base changes are represented. The single-cover Cartan–Leray spectral sequence has cover cohomology of the presheaves of higher cohomology on its E₂ page. | Lines 550–561 work in a topos, where finite fibre products exist, so the representability condition is automatic. A statement on a general site must retain the quarrability/represented-intersection condition. |
| V, Cor. 3.4; lines 1427–1464; source p. 27 | The filtered limit over covering sieves gives the Čech-to-derived spectral sequence. Its edge maps are isomorphisms in degrees 0 and 1, and injective in degree 2. If the **presheaves themselves** Hⁱ(M) vanish for 0<i<n, the maps are isomorphisms through n and injective in degree n+1. | Lines 563–580 preserve both distinctions correctly: limit versus one cover, and presheaf vanishing versus zero associated sheaf. The latter is not a sufficient substitute for the higher vanishing hypothesis. |
| V, Cor. 3.5; lines 1466–1501; source pp. 27–28 | For any ringed topos, a left module and its underlying abelian sheaf have canonically isomorphic cohomology over every object, in all degrees. The forgetful functor is exact and sends injective modules to objects acyclic for sections. | Lines 620–631 correctly avoid asserting that the underlying abelian sheaf of an injective module must itself be injective. |
| V, Def. 4.1 and §4.2; lines 1554–1566; source p. 29; Prop. 4.3, lines 1568–1606; source pp. 29–30 | For **the sheaves associated to the objects of the chosen site C**, C-acyclicity is equivalent to positive presheaf cohomology vanishing on every covering sieve, and to positive limit Čech cohomology vanishing on every site object. | Clarify lines 582–585 by identifying S with this particular generating family before asserting the site equivalence. An arbitrary S and an independently chosen site are not interchangeable. |
| V, Cor. 4.5; lines 1616–1634; source p. 30 | A module is flasque precisely when positive Čech cohomology vanishes for **every epimorphic family in the topos**. This criterion concerns each individual family, not only the limit over a restricted basis. | Lines 588–592 have the right quantifier and terminology. Section 4.6, lines 1637–1642, also explicitly distinguishes injective, flasque, and S-acyclic. |
| V, Prop. 4.9; lines 1668–1715; source pp. 31–32 | Direct image preserves flasque modules. For topologically generating families S,S′ and underlying topos inverse image satisfying u⁻¹(S′)⊂S, it preserves the corresponding acyclicity. In the general case the proof uses vanishing of higher direct images and Leray. Preservation of **injective modules** is a separate assertion requiring a flat morphism of ringed topoi. | Lines 633–641 have the correct acyclicity hypothesis. Write u⁻¹ for the inverse image of topos objects when necessary to distinguish it from tensor-modified module pullback. No flatness hypothesis is needed for the flasque or S-acyclic assertions. |

The supplied LaTeX has missing Čech accents in the left sides of (3.4.3)–(3.4.4), lines 1444–1445, and in the first displayed formula of the proof of Corollary 3.5, lines 1484–1486. The surrounding statement, proof, and manuscript leaf 090 make the intended Čech-to-derived maps identifiable. These are recorded as defects of the supplied text layer, not established defects in the original printed edition. The book should print the mathematically typed maps.

### Manuscript reconciliation

All seven supplied leaves were read completely. Their mathematical order is **090, 077, 086, 084, 082, 088, 079**, following manuscript pages −19 through −25, rather than scan-number order.

| Leaf | Manuscript page and content | Published comparison |
|---|---|---|
| 14/090 | −19: Cartan–Leray proof continuation; Cor. 2.5 gives the limit spectral sequence and edge ranges. | V, Cor. 3.3–3.4; the Čech accents are visible in the transcription's edge maps. |
| 14/077 | −20: edge-map proof continuation; Cor. 2.6 compares module and underlying abelian cohomology. | V, Cor. 3.4–3.5. |
| 14/086 | −21: completion of Cor. 2.6 using Čech comparison and successive vanishing. | V, Cor. 3.5. |
| 14/084 | −22: Prop. 3.1 gives five equivalent formulations of site acyclicity; Def. 3.2 names C-acyclicity. | V, §4.2 and Prop. 4.3. |
| 14/082 | −23: warns that continuity alone does not preserve site acyclicity; Prop. 3.3 imposes cofinal refining covers, represented iterated intersections on both sites, and comparison isomorphisms. | A site-level direct-image criterion; the precise conditions used in the proof must be retained. V, Prop. 4.9 is the intrinsic topoi statement, not an assertion that continuity alone suffices. |
| 14/088 | −24: proof of the preceding criterion uses that images of covering families cover; then distinguishes site dependence and starts intrinsic Prop. 3.4. | Chapter lines 643–651 correctly make cover preservation explicit. The first clause of Prop. 3.4 corresponds to V, Def. 4.1. |
| 14/079 | −25: completes the intrinsic criterion for every epimorphic family; Def. 3.5 calls the property “acyclic.” | V, Cor. 4.5; the published name is **flasque**. This terminology change should be stated, not silently harmonized. |

No scan image was adjudicated in this assignment. Existing `unsure` readings remain unresolved. Examples include the acronym in 14/082 and 14/088 and the restriction category printed `C''` in 14/082; they do not justify weakening the explicitly stated cover/intersection hypotheses.

## 3. Milne 2008: statements actually supported

Numbering is Chapter I throughout. The supplied text contains later chapters with reused statement numbers; those later occurrences are not the citations here.

| Locator | Verified mathematical scope | Editorial consequence |
|---|---|---|
| Theorem 10.15, p. 49, proof pp. 49–50; supplied text lines 5409 onward | For abelian varieties A,B over the fixed ground field and ℓ≠char(k), Homₖ(A,B) is free of finite rank at most 4 dim(A) dim(B), and Homₖ(A,B)⊗Zℓ→HomZℓ(TℓA,TℓB) is injective with torsion-free cokernel. | This is **injectivity**, not surjectivity or a Tate isogeny/fullness theorem. Over a general field the Tate modules use a separable closure. Cite the author's replacement proof or corrected 2022 Th. 12.5 when a proof reference is required. |
| Lemma 10.16, p. 49; text line 5415 onward | Divisibility of an algebraic homomorphism by ℓⁿ as a Tate-module map implies its divisibility by ℓⁿ in Homₖ(A,B). The proof factors through the quotient by A[ℓⁿ]. | ℓ must be invertible; geometric-point vanishing detects the finite étale ℓⁿ-kernel here. No algebraically closed ground-field hypothesis is required for the theorem's formulation. |
| Corollary 10.18, p. 50; text line 5545 onward | NS(A) is free of finite rank at most 4 dim(A)². The preceding argument identifies the injection [L]↦φL into Hom(A,A∨). | The corollary supplies the injection and finite generation. It does not by itself state φL∨=φL or a mixed-product quotient. |
| Theorem 12.1, p. 55, proof p. 56; text line 6521 onward | The ground field is explicitly **separably closed**, ℓ≠char(k), dim(A)=g. H¹ét(A,Zℓ)=Hom(TℓA,Zℓ), and cup product identifies Hʳ with ∧ʳH¹; its rank is binomial(2g,r), and it is torsion-free. | Algebraically closed is a valid stronger hypothesis. The conclusion is integral, including ℓ=2 when invertible; rational exterior-algebra calculations alone do not supply the integral assertion. |
| Lemma 12.2, p. 55; text line 6723 onward | The printed algebra lemma uses a perfect coefficient field, graded anticommutativity, H⁰=K, vanishing above d, and a coproduct with the indicated primitive term; it concludes dim H¹≤d and exterior generation when equality holds. | Use it only in the actual cohomological Hopf-algebra setting supplied by group addition and Künneth. The word “map” in the isolated printed statement should not be expanded into a theorem for an arbitrary linear map lacking the compatible Hopf structure used by its proof. The cited Borel dependency was not independently checked here. |
| Proposition 13.2, **p. 58**, with setup p. 57; text line 7175 onward | Naturality of the Weil pairing, pullback covariance for λ and line bundles, and additivity of L↦eℓL as an alternating form. ℓ is invertible. The divisor construction is explained after passage to an algebraic closure; the pairing itself is Galois compatible. | Do not locate this proposition on pp. 49–56. Correct the type in (a) to b∈Tℓ(B∨). In (b), the exponent is α∨λα; the f→α correction is the author's credited erratum. No restriction ℓ≠2 is imposed by this proposition. |

The proof of Theorem 12.1 compares rational ranks and mod-ℓ dimensions to eliminate integral torsion, and then establishes the integral exterior map. Its final displayed target on p. 56 is accidentally printed H¹ where Hʳ is required. This is a local typed-formula correction, not a change to the statement. Neither this observation nor the b-domain correction above is assigned a novelty or priority claim.

## 4. Normalized Poincaré bundles, the mixed quotient, and divisor self-duality

The exact opened source locators needed for a short construction are Milne's 2022 version: conventions p. 2; Cor. 2.2, p. 3; Prop. 9.2(c) and Remark 9.3, p. 15; the **unnumbered universal-property definition (a)–(b)**, pp. 15–16; Prop. 9.5 and the following biduality paragraph, p. 16; the normalized bundle in §10 and the dual-homomorphism definition opening §11, p. 17. The source's “k-scheme” means finite type and includes nonreduced schemes. The existence discussion in §10 is a sketch with references, not a complete proof in this article. No opened passage was found that prints the mixed Néron–Severi quotient as a numbered theorem.

The following is a short deduction for the chapter, not a newly located printed theorem. It works in the chapter's algebraically closed setting. Write iA(a)=(a,0), iB(b)=(0,b), and normalize a bundle L on A×B by

\[
N(L)=L\otimes p_A^*(i_A^*L)^{-1}\otimes p_B^*(i_B^*L)^{-1}.
\]

Its restrictions to the two axes are trivial as line-bundle classes; a chosen rigidification at (0,0) makes the corresponding rigidifications compatible if these are required. The B-fibres of N(L), parametrized by the connected variety A, are algebraically equivalent to the trivial fibre at 0. The normalized Poincaré universal property therefore produces a unique morphism fL:A→B∨. It sends 0 to 0 and is a homomorphism by Corollary 2.2. Conversely a homomorphism f gives

\[
P_f=(p_B,f\circ p_A)^*P_B.
\]

The two constructions are inverse on normalized line-bundle classes. Their compatibility with tensor product follows from the represented Picard group law. Consequently,

\[
\operatorname{Pic}(A\times B)/(p_A^*\operatorname{Pic}(A)+p_B^*\operatorname{Pic}(B))
\simeq\operatorname{Hom}(A,B^\vee).
\]

To pass to NS without concealing the kernel, take M∈Pic⁰(A×B). Proposition 9.2(c) gives m* M≅pr₁* M⊗pr₂* M. Pull this equality back by (iA∘pA,iB∘pB):A×B→(A×B)². The sum of the two maps is the identity, so M≅pA*iA*M⊗pB*iB*M. Thus every Pic⁰ class is already a sum of the two factor classes. Pullback and restriction preserve Pic⁰, yielding the desired induced isomorphism

\[
\frac{\operatorname{NS}(A\times B)}{p_A^*\operatorname{NS}(A)+p_B^*\operatorname{NS}(B)}
\simeq\operatorname{Hom}(A,B^\vee).
\]

This calculation supplies the explicit construction and kernel passage. It should be credited as a standard consequence of the cited duality/rigidity statements, without assigning it a fictitious theorem number or novelty status.

For **divisor self-duality**, with φL(a)=t_a*L⊗L⁻¹, the normalized bundle m*L⊗p₁*L⁻¹⊗p₂*L⁻¹ is symmetric under exchange of its factors. Under the Poincaré identification, biduality and the definition of the dual homomorphism identify this factor exchange with φL↦φL∨. Hence φL∨=φL. This is the short consequence of the above §9–§11 locators that should accompany the assertion; Corollary 10.18 alone is insufficient attribution.

## 5. Pairing convention to print

Retain Milne's convention

\[
e_\ell^{\varphi_L}(a,b)=e_\ell(a,T_\ell\varphi_L(b)).
\]

Under the integral exterior identification of degree-two étale cohomology with alternating forms on the Tate module, print

\[
c_1(L)=-e_\ell^{\varphi_L}.
\]

Here the equality means the alternating form representing the class on the left. Milne 2008, Example 13.3, pp. 58–59, gives the complex comparison sign. The inspected 2022 version, Example 16.3 and the ensuing Kummer discussion, pp. 30–31, explicitly gives the étale formula Eℓλ=−eℓλ. This fixes the meaning of the draft's phrase “with the chosen convention.” Lemma 16.2, p. 30, supplies the naturality and additivity formulas used by 2008 Proposition 13.2. Alternating means the diagonal vanishes, including at ℓ=2; do not rely on the weaker equation B(x,y)=−B(y,x) without its diagonal condition.

## 6. Integration checklist and limits

1. Use the SGA statement numbers above and label its page numbers as source pagination.
2. Identify S with the sheaves associated to site objects before applying V, Prop. 4.3. Keep cover limits, individual covers, and presheaf/sheaf vanishing separate.
3. Keep the manuscript's cover-preservation and represented-intersection hypotheses. State the historical change from “acyclic” to the published “flasque.”
4. Cite Milne 2008 Th. 12.1 for the integral torsion-free exterior algebra, with separably closed field and invertible ℓ. No Tate-fullness conclusion is licensed by Th. 10.15.
5. Cite the replacement proof of Th. 10.15, or the corrected article Th. 12.5/Lem. 12.6, when discussing its proof. Credit both known errata explicitly.
6. Cite Proposition 13.2 on p. 58, retain the typed domain B∨, and state the negative Chern-class sign. There is no need to reprove these standard results at length.
7. Present the mixed quotient and self-duality arguments as the short consequences in §4. No Mumford edition was freshly opened in this assignment. Any inherited claim of a Mumford reading must remain marked inherited unless independently reopened elsewhere.

### References verified to the stated reading scope

Verdier, J.-L. (1972). Cohomologie dans les topos. In *Théorie des topos et cohomologie étale des schémas*, Tome 2 (Exposé V; Lecture Notes in Mathematics, Vol. 270, pp. 1–82). Springer. https://doi.org/10.1007/BFb0061320. Mathematical text: supplied French LaTeX edition; quoted page locators are that edition's source pagination.

Milne, J. S. (2008). *Abelian varieties* (Version 2.00). https://www.jmilne.org/math/CourseNotes/AV.pdf

Milne, J. S. (2022, January 2). *Abelian varieties* [Corrected author version of the 1986 chapter in *Arithmetic geometry*, pp. 103–150]. https://www.jmilne.org/math/xnotes/AVs.pdf

Milne, J. S. (n.d.). *Errata for course notes*, Abelian Varieties v2.00 section. Retrieved December 5, 2026, from https://www.jmilne.org/math/CourseNotes/errata.html

Milne, J. S. (n.d.). *Proof of Theorem 10.15* [Replacement proof linked from the author's errata]. https://www.jmilne.org/math/CourseNotes/ProofOf1015.pdf
