# Independent first-section gate audit

**Decision: PASS after the recorded corrections.** The Part C first-section gate is released for `sec:tame-functions`. This is a source and mathematical exposition audit under Part E; final book assembly, passage selection and PDF inspection remain later production checks.

**Auditor:** GPT-6 Astra Pro, independent `/root/read_forms` instance.  
**Date:** 4 December 2026.  
**Author of the section:** the root instance. The auditor did not draft its argument, examples or overall prose.  
**Audited file:** `deliverables/sections/root_tame-functions.tex`.  
**Audited SHA-256:** `3a7851e2edb1596bbafcb9764e5d9cee9c7e7e9c42850cb26bce696e85aab63b`.

## 1. Scope and actual reading

I personally read all of `121_scan004.tex` and `121_scan005.tex`, first the supplied French transcription and then each corresponding English transcription, without truncation. Each version of scan 004 has 31 lines; each version of scan 005 has 23 lines. The English status table marks both translations current, from English layer ar5. I then read the complete section, checked the assigned records, requested correction of the coverage mappings, and reread the corrected section in full. I inspected the publisher's Section 2 definition and bibliographic record for the sole modern terminology comparison added during review.

The first manuscript page develops the Boolean-family/finite-valued-function encoding over the integers and then a nonzero coefficient ring. Its final sentence introduces the integral-domain/fraction-field question. The opening paragraph of scan 005 states the trace and scalar-saturation characterization. Its later topological paragraphs introduce closure, interior, boundary and a three-piece decomposition; those belong to the following unit and are now explicitly assigned there as well. This section does not claim to have treated those later paragraphs.

The primary pages assert the algebraic characterization without spelling out the full interpolation proof now given in the exposition. I checked the expanded proof as a mathematical reconstruction, rather than attributing its complete written form to Grothendieck. Root's prior reading note makes that distinction explicitly. No separate volume theorem, anchor theorem or modern proof result is invoked in this unit.

The checked source files and their SHA-256 values are preserved in `FIRST_SECTION_freshness_check.json`. The original `X^{\mathbb Z}` expression on scan 004 is inconsistent with functions from X to the integers; root's transcription flags already record the likely reversal. The exposition writes the actual function space and does not propagate that transcription defect.

## 2. Record-to-prose coverage

| Record or outline commitment | Current treatment | Verdict |
|---|---|---|
| `READING.tsv`, 121/004 | Boolean family, finite-image function algebra, characteristic functions, ring operations and recovery, section lines 15–113 | Complete for the assigned mathematical content |
| `READING.tsv`, 121/005, algebraic opening | Scalar saturation, quotient torsion, domain reconstruction, localization and fraction-field trace, lines 164–241 | Complete |
| 121/005, topological continuation | Destination also includes `sec:tame-structures`; this section ends by explaining the need for the next layer | Correctly assigned onward, not silently counted as covered here |
| IDEA `R-I01` | Three-point partition, interpolation, coefficient dependence and explicit nonsaturated integral subalgebra | Fully realized |
| Outline: Boolean-family/function-algebra correspondence | Two directions proved with the appropriate distinction between arbitrary nonzero rings, fields and domains | Fully realized |
| Outline: three-point and parity examples | Complete calculations at lines 86–102, 152–162 and 243–264 | Fully realized |
| Outline: different logarithmic meaning of constructible function | Footnote at lines 46–53, including a concrete infinite-image example and a Section 2 citation | Fully realized within its bounded purpose |
| LITERATURE: Montpellier manuscripts | `\archive{121}{004--005}` supplies the exact local range; other cotes in the collective primary-source row are assigned to other sections | Accurate scoped use |
| LITERATURE: Kaiser (2026) | Definition only, as the row specifies | Accurate scoped use |
| FIELD: derivative article | Considered and excluded as a theorem dependency; its terminology is distinguished explicitly | Matches the row |
| RESULTS_CITED | No external result rows are assigned to this unit | No missing claimed external theorem treatment |

The first review found actual coverage-record defects: 121/004–005 still pointed only to the next unit, while 120/021–022 were incorrectly listed under this unit. Root corrected them in the authored root records and regenerated the global tables and outline. The current outline lists 121/004–005 here; scan 005 also belongs to the topology unit; 120/021–022 belong to the coordinate-axiom unit. Root also removed this section from Hua's FIELD destinations because it uses no distinct Hua result. I checked the regenerated records after these changes. I did not edit the aggregation concurrently.

## 3. Mathematical audit, claim by claim

### 3.1 Boolean operations and the normal form

The opening hypotheses are sufficient: X is a set and Λ is a nonzero commutative unital ring. Finite-image functions are closed under pointwise addition and multiplication because their resulting images lie in finite sum and product sets. For a finite-valued function, its nonempty fibres partition X and the displayed characteristic-function sum equals the function pointwise.

The three identities for intersection, complement and union are correct over every such ring, including characteristic two. They show that the algebra generated by the characteristic functions is contained in the admissible algebra: a polynomial in finitely many characteristic functions is constant on the finite Boolean atoms, and its fibres are unions of those atoms. The normal form supplies the reverse containment.

Recovery of the actual admissible subsets uses the distinguished zero and identity elements, not the set of all idempotents of an arbitrary coefficient ring. The hypothesis 0≠1 is used exactly when the fibre of a characteristic function at 1 is identified with its subset. The text correctly preserves the embedding into functions on X; an abstract product algebra does not encode the number of underlying points in each block.

### 3.2 Idempotents and coefficient hypotheses

Over a domain, the equation u²=u forces each value to be 0 or 1. The weaker sufficient hypothesis of having only trivial idempotents is also stated correctly. The example in Z/6Z is valid: 3²=3 and 4²=4 modulo 6. A one-point space still has exactly two subsets, so treating every coefficient idempotent as a subset would fail. This does not invalidate the earlier formula based on designated characteristic functions.

The three-point example has exactly the algebra of triples (a,a,b), and the identified two coordinates are correct. Under the domain hypothesis its four idempotents are precisely 0, the two block functions and 1. It visibly exhibits both the information retained and the point distinction lost.

### 3.3 Reconstruction over a field

For f with distinct values a₁,…,aᵣ, the Lagrange polynomial Pᵢ evaluates to 1 on the aᵢ-fibre and to 0 on all other fibres. Every denominator is nonzero and hence invertible in the field. Since A is a unital K-subalgebra, polynomial evaluation stays in A. Thus each fibre characteristic function belongs to A. Conversely every admissible finite-valued function is a K-linear combination of those characteristic functions. This proves both inverse constructions and not merely an injection between their objects.

For f=(2,2,5) over Q, (5−f)/3=(1,1,0) and (f−2)/3=(0,0,1). The accompanying explanation identifies the exact operation that may be unavailable over the integers. There is no illicit transfer of the field proof to a general coefficient ring.

### 3.4 Saturation and the domain proposition

The condition dg∈A⇒g∈A for nonzero d is equivalent to torsion-freeness of the ambient quotient module. The distinction from torsion-freeness of A itself is necessary and correct: A is already a submodule of the torsion-free function module.

For A=A_B, multiplication by a nonzero scalar is injective on the domain. Consequently g and dg have the same fibre partition, with values relabelled, so admissibility of dg implies that of g. This checks one direction with its exact hypothesis.

For the converse, the product dᵢ of the nonzero differences aᵢ−aⱼ is nonzero in a domain. The polynomial Qᵢ(f) is exactly dᵢ times the relevant characteristic function. Saturation places that function in A even when dᵢ is not a unit. The constant-function case is handled by the empty product. The previously proved Boolean identities and normal form then supply equality of algebras. No unproved geometric statement enters this argument.

The statement should therefore be presented as a proved verification of the manuscript's assertion, with the coefficient hypothesis retained. A local status sentence now does so immediately after the proposition's proof.

### 3.5 Localization and the trace formulation

The displayed localization isomorphism is sound for an arbitrary set X because the functions have finite image. For surjectivity, a common nonzero denominator for finitely many values produces a finite-valued Λ-function. For injectivity, the function module is torsion-free, so localization embeds into K-valued functions. An element of the localized A is represented by a/d; this gives exactly the saturation equivalence with the integral trace. The finite-image hypothesis, rather than a finiteness hypothesis on X, does the work.

### 3.6 The parity counterexample

The congruence subalgebra B={(a,b):a≡b mod 2} is closed under addition, additive inverses, multiplication and integer constants. The supplied product identity correctly proves multiplication closure. Twice (1,0) belongs to B while (1,0) does not, so B is not saturated. Its only idempotents are (0,0) and (1,1), and the recovered Boolean family would generate the diagonal algebra. That algebra omits the exhibited element (2,0), proving failure of reconstruction. Rationalization gives both coordinate idempotents, hence Q², whose integral trace is Z². All assertions of the example are checked explicitly.

### 3.7 Finite products, refinement and pullback

The atoms of a finite Boolean algebra form a finite partition, so admissible functions are exactly one coefficient per block. Any finite set of admissible functions has only finitely many fibres and therefore lies in a single such finite product algebra. Two finite families have a common finite Boolean refinement; this justifies the directed-union assertion.

Splitting a block duplicates an old coordinate under the inclusion of function algebras, as the text states. A set map preserves the admissible families by inverse image precisely when composition sends admissible functions to admissible functions: the two implications follow respectively from fibre inverse images and from testing characteristic functions.

The final classification of maps between finite product algebras is correctly restricted to unital Λ-algebra homomorphisms and coefficient rings with only trivial idempotents. In a source coordinate, the images of the target primitive block idempotents are pairwise orthogonal 0–1 values with sum 1. Exactly one is 1, which determines a target block. This is a map between sets of blocks in the reverse direction, not a reconstruction of individual points inside a block. The qualification is mathematically essential and present.

## 4. Accessibility and exposition audit

I performed a second pass in the position of an algebraic geometer who has not read these manuscripts. The section provides the needed definitions, explains the passage from pieces to functions, and uses the same three-point example again when introducing interpolation. It explains why saturation is needed instead of presenting it as an unexplained axiom. The parity example shows what goes wrong when it is omitted. Localization is used at the expected level for this reader and its finite-denominator argument is still supplied.

Two definitions initially occurred after their first use. I made only these unambiguous editorial corrections: “atom” now has a parenthetic definition at its first occurrence, and the definition of “idempotent” precedes the first example. I also added the local proved-status sentence described above. I changed no mathematical assertion, hypothesis, example, proof step or source attribution. The section's progression remains the author's.

The final discussion explains why a Boolean algebra of pieces alone does not provide cells, manifolds, closure or connected components. It therefore motivates the next section without claiming those additional properties in the present result. Although some constructions are elementary to the intended reader, their mechanisms are shown rather than hidden behind terminology.

## 5. Modern citation and publication standing

I independently opened the official Cambridge publisher record for Tobias Kaiser's *The derivative of a constructible function is constructible*, DOI `10.4153/S000843952610201X`, on 4 December 2026. It gives publication online on 30 April 2026 in *Canadian Mathematical Bulletin*, First View, pages 1–5. Section 2 defines its class using finite sums of globally subanalytic coefficients times products of logarithms of positive globally subanalytic functions. The section's example log x on (0,∞) follows by taking the coefficient 1 and the positive function x. Its image is infinite. The footnote accurately distinguishes that class from the Boolean step-function algebra.

No derivative result or its proof is used. The bibliography entry `rootKaiser2026` is present and matches the inspected publisher metadata. The citation locator is Section 2, definition, rather than the main derivative theorem. There is therefore no need to invent an external RESULTS_CITED row for an uninvoked theorem or to claim a proof-reading scope broader than the one performed.

Primary publisher URL: <https://www.cambridge.org/core/journals/canadian-mathematical-bulletin/article/derivative-of-a-constructible-function-is-constructible/1DBBBA21892C9E17E8AC10F9B91513A3>.

APA record: Kaiser, T. (2026). The derivative of a constructible function is constructible. *Canadian Mathematical Bulletin*, 1–5. Advance online publication. <https://doi.org/10.4153/S000843952610201X>.

## 6. Fresh prose and provenance

The section does not reproduce the manuscript's sentences or its order of presentation closely. It reorganizes a short assertion into a teaching sequence with coefficient distinctions, a complete interpolation argument, a complete saturation argument, two worked finite examples, and explicit functorial consequences. The opening motivation and connective prose are newly written. Standard mathematical terms and the necessary formulas do not by themselves constitute copied prose.

As a separate mechanical screen, I ran the exact word-normalization function and ten-word window length used by the supplied `series_done.py` checker against every `.tex` file under both `source/his_french` and `source/his_english`. The screen compared 2,468 source files and found **zero common ten-word runs** with this section. Its complete result and hashes are stored in `FIRST_SECTION_freshness_check.json`. This file-count claim describes the mechanical comparison, not a claim that I personally read every one of those 2,468 files. The semantic and mathematical review above comes from actual reading of the assigned primary pages and the full section.

The `\hispassage{tame_boolean_saturation}` placeholder remains at the end as requested for the later parallel edition. It contains no quotation in the exposition. Exact passage selection is still to be completed during assembly; the root request expressly reserved that selection, so it is not an unresolved mathematical gate issue.

## 7. Final disposition

All findings that affected this first-unit audit are resolved in the checked version: the wrong page destinations were corrected, the unused Hua destination was removed, the promised terminology distinction was supplied with a bounded primary citation, the two definitions were moved ahead of use, and the domain assertion received an explicit proved status. The section covers its current IDEA and outline commitments, matches the corrected five-record assignments, contains valid proofs and worked examples, preserves the manuscript's scope, and makes no novelty claim.

**PASS. Further POST drafting may begin.** This decision certifies the audited section and its present mappings. It does not certify the as-yet-unwritten remainder of the book, final citation rendering, the passage-enabled edition, or the later PDF visual inspection.
