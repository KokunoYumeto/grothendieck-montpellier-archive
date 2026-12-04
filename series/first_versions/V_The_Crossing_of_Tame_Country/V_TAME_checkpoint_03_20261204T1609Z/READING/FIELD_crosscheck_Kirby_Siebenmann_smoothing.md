# Kirby–Siebenmann smoothing check for the collars argument

## Result of the check

The two smoothing inputs requested by the root reader are supported by the classical PL–DIFF theory recorded in Kirby–Siebenmann, with the qualifications below.

1. A compact PL five-manifold admits a compatible smoothing, including at its boundary. In a relative proof using the book’s boundary-absorption theorem, first smooth the PL four-dimensional boundary compatibly and extend that smoothing as a collar product. The five-dimensional boundary cannot simply be ignored when invoking the displayed version of that theorem.
2. An absolute PL handle stage using only handles of indices at most three admits a compatible smoothing up to its boundary. A compact codimension-zero regular neighborhood realizing that stage inherits the conclusion. Here the low handle indices, rather than a smoothing of the entire ambient manifold, remove the obstruction.

There is a **citation repair**, not a counterexample to these conclusions: Essay I p. 39 does not state that (\mathrm{PL}/O) is 6-connected. It records existence and concordance uniqueness of compatible smoothings in dimensions at most four. The explicit formula (\pi_i(\mathrm{PL}/O)=\Gamma_i=0) for (i\leq6) appears in **Annex 3, printed p. 318**, and was visually checked in the scan. Essay I Theorem 5.3, the Cairns–Hirsch theorem, should accompany any use that needs a smoothing compatible with an already specified PL structure; Essay IV Theorem 3.1 is stated for a TOP manifold and does not, just by its wording, promise compatibility with an arbitrary PL structure one separately has in mind.

## 1. Source, exact pages, and reading scope

Kirby, R. C., & Siebenmann, L. C. (1977). *Foundational essays on topological manifolds, smoothings, and triangulations* (Annals of Mathematics Studies, No. 88). Princeton University Press.

Source URL: https://www.maths.ed.ac.uk/~v1ranick/papers/ks.pdf

Local source: `external_sources/classical_forms/KirbySiebenmann1977.pdf`

SHA-256: `9e83ee5de874e6cc9a55f91960e685d0aad09919eb6894be06e3f6f25db7980b`

Size: 14,364,707 bytes; 364 PDF pages. Direct HTTPS retrieval succeeded. The web indexing tool could not open this URL, so this record relies on the downloaded original scan, not on a search snippet. Extracted text was read in bounded complete page batches. The crucial dimension inequalities and the group formula were additionally inspected as page images.

| Passage | Printed pages | PDF pages | Actual use |
|---|---:|---:|---|
| Essay I, local Product Structure Theorem 5.2 | 36 | 44 | Dimension and relative-set conditions in the local straightening step |
| Essay I, Cairns–Hirsch Theorem 5.3 and the supplied proof | 37–38 | 45–46 | Compatibility with the given PL structure; proof using the TOP and PL product/concordance results |
| Essay I, low-dimensional comment | 39 | 47 | Compatible smoothings in dimensions at most four, cited there to Cerf |
| Essay I, beginning of collaring appendix | 40 | 48 | Meaning of local collars; not used as a substitute for the relative smoothing hypothesis |
| Essay IV introduction and microbundle conventions | 155–163 | 163–171 | Stable structures, tangent microbundles, relative concordance, and the smooth/vector-bundle comparison |
| Essay IV Proposition 2.1, complete displayed proof | 164–165 | 172–173 | Absorbing the boundary into an open manifold, with the five-dimensional exception |
| Essay IV Theorem 3.1, complete smoothing-rule proof through Proposition 3.4 | 166–168 | 174–176 | Promoting a stable tangent reduction to a manifold structure |
| Essay IV §10.12 | 200–201 | 208–209 | Surrounding homotopy-group computation and its classical dependencies |
| Essay IV Appendix B, classical smoothing comment | 210–211 | 218–219 | Handle extension obstruction as a twisted-sphere smoothing class |
| Annex 3, structure theorem and low-group discussion | 317–319 | 326–328 | Explicit vanishing (\pi_i(\mathrm{PL}/O)=\Gamma_i=0), (i\leq6), on printed p. 318 |

The annex is Siebenmann’s *Topological manifolds*, reprinted from the proceedings of the 1970 International Congress of Mathematicians, published in 1971; the book contents identify that provenance. The source citation can therefore be given either as the named annex in Kirby–Siebenmann (1977), p. 318, or with the original proceedings reference once the original pagination is separately checked. This run does not guess the corresponding original proceedings page.

Only the designated smoothing inputs were checked. The supplied collars manuscript was read locally at lines 177–240 to identify their actual use; this is not a review of the entire collars proof or of its pseudo-isotopy, disjunction, or stable Whitehead inputs.

## 2. What the displayed relative theorems say

### Boundary absorption: Essay IV Proposition 2.1

Start with a metrizable TOP (m)-manifold (M), possibly with boundary, and a CAT structure (\Sigma_0) on a neighborhood of a closed subset (C\subseteq M), where CAT is PL or DIFF. Attach an exterior collar to obtain a manifold (M') without boundary. Extend the prescribed structure to a product along the new exterior collar. The proposition gives a natural bijection of relative concordance classes of structures on (M) and (M') provided

\[
m\geq6,
\qquad\text{or}\qquad
m=5\ \text{and}\ \partial M\subseteq C.
\]

For surjectivity, choose a topological bicollar of the old boundary and use local product straightening to make the new structure product-like there. A rescaling in the exterior collar then makes it globally a collar product. Restricting gives the wanted structure on (M). The book treats well-definedness directly and leaves the analogous injectivity details to the reader; that is the actual proof scope, not a fully written injectivity argument supplied in these two pages.

The important five-dimensional condition is that a structure is already prescribed around **all** of the boundary. An assertion that every open five-manifold can be smoothed is therefore not, by itself, the full boundary argument for a compact five-manifold.

### Stable tangent reduction: Essay IV Theorem 3.1

The theorem assumes an (m)-dimensional TOP manifold **without boundary**, (m\geq5), a closed (C\subseteq M), and a CAT structure already defined near (C). Choose an embedding in a sufficiently large Euclidean space and a neighborhood retraction (r:N\to M), arranged to be CAT over a neighborhood of (C). If the pulled-back tangent microbundle (r^*\tau M), after adding a trivial bundle, has a CAT microbundle structure agreeing with the prescribed one near (C), then (M) has a CAT manifold structure agreeing there. Conversely, a manifold structure supplies the microbundle structure without stabilization.

The key construction is explicit. The total space of (r^*\tau M) has a neighborhood of its zero section identified with a neighborhood of (M\times0) in (M\times\mathbb R^a). A stable CAT reduction gives a CAT structure on such a neighborhood after adding further Euclidean coordinates. The local Product Structure Theorem makes it a product near (M\times0); its base factor is the wanted structure. Relative microbundle homotopy is used so that the initial germ near (C) is not lost.

This is a geometric promotion theorem. It does not itself calculate the obstruction groups, prove their low-degree vanishing, or identify a reduction to DIFF as compatible with a separately fixed PL atlas. Those are the accompanying classical PL–DIFF inputs.

### Preserving the specified PL structure: Essay I Theorem 5.3

The Cairns–Hirsch statement starts with a specified PL structure (s) on (M) and a DIFF structure on (M\times\mathbb R^a) compatible with (s\times\mathbb R^a). Near the prescribed closed part it is already the product of a compatible smoothing with the Euclidean factor. The conclusion is a compatible smoothing of (s), extending that germ, and a compatible relative concordance from the stabilized structure to its product.

The theorem is stated in its classical generality. The proof supplied in this book derives it from the preceding results in the range (m\geq6), or (m=5) with the boundary included in the prescribed closed set. The book explicitly says its particular proof does not cover all lower dimensions and cites the classical results for them. The handle argument on p. 211 also explicitly grants those classical PL–DIFF results. This check therefore validates the use of the established smoothing theory and its proof mechanism; it is not an independent reproving of all of Hirsch–Mazur, Cerf, and Whitehead from first principles.

## 3. The obstruction calculation and the compact PL five-manifold

The stable lifting problem for a PL tangent bundle is the lift of its classifying map through

\[
BO\longrightarrow B\mathrm{PL},
\]

whose homotopy fibre is (\mathrm{PL}/O). When one extends a chosen lift across a (q)-cell, the obstruction takes values in (\pi_{q-1}(\mathrm{PL}/O)); the corresponding cohomological obstruction has degree (q). If a compatible lift is already specified on a closed collared subspace, the same statement applies relatively. Possible local coefficient twisting does not affect a zero coefficient group.

The explicit vanishing on Annex 3 p. 318 removes all these obstructions over a five-dimensional PL manifold or a five-dimensional relative CW model. In fact only the groups through degree four are needed for five-dimensional existence; the stronger vanishing through degree six is available in the source.

For a compact PL five-manifold (M) with nonempty boundary, one precise route is:

1. Use the compatible smoothing of the PL four-manifold (\partial M), recorded on Essay I p. 39. Choose a PL collar and give it the product smoothing. This provides the prescribed germ near (C=\partial M).
2. Lift the stable PL tangent structure to (O) relative to that germ. The relative obstruction groups vanish by the preceding calculation.
3. Use the classical compatible PL–DIFF smoothing/product theorem, or the smoothing rule followed through the compatible Cairns–Hirsch version. The boundary-absorption step is legitimate because (m=5) and (\partial M\subseteq C).
4. The resulting smooth structure is compatible with the original PL manifold and is a product on a boundary collar. It therefore supplies the kind of smooth manifold with boundary required by the collars comparison.

There is a second, more direct check using the handle argument below: a compact PL five-manifold has a finite handle presentation, and its handles have indices at most five; the corresponding groups (\Gamma_{k-1}), (1\leq k\leq5), vanish. Starting from standard zero-handles and extending over the handles gives the compatible smoothing. If a boundary smoothing is prescribed, use a relative handle presentation beginning from its product collar. This route again imports the classical PL–DIFF product and concordance results explicitly cited by the book.

Thus the supplied collars manuscript’s sentence at line 239 has the correct conclusion and already mentions the boundary smoothing. Its citation can be sharpened by adding Essay I Theorem 5.3 and Annex 3 p. 318, while keeping Essay IV Proposition 2.1 visible for the boundary step. The two existing cited pages alone do not literally contain every ingredient named in that sentence.

## 4. Handles through index three and the boundary of the neighborhood

The comment on classical smoothing theory on Essay IV p. 211 reduces the extension across an index-(k) handle to extending the germ of a smoothing near the attaching sphere (\partial B^k) in an open handle. The local PL–DIFF Product Structure Theorem removes the normal product factor. The question becomes whether the induced smoothing of the sphere is concordant to its standard smoothing. Concordance implies isotopy, together with the smooth triangulation theorem, identifies this obstruction with the class of a twisted smooth ((k-1))-sphere, namely an element of (\Gamma_{k-1}).

For (k=1,2,3), the relevant groups are (\Gamma_0,\Gamma_1,\Gamma_2), all zero. Zero-handles start with their standard smoothing. Consequently an absolute finite stage containing only zero-, one-, two-, and three-handles can be smoothed compatibly handle by handle. Choosing collars during attachment gives a smoothing of the whole handlebody as a manifold with boundary, rather than merely of its interior. Rounding the auxiliary corners is part of the ordinary smooth handlebody realization; it does not assert that every original PL face must become a fixed smooth face with its original corner parametrization.

The alternative stable argument is equally transparent. Such a stage has the homotopy type of a complex of dimension at most three. Its stable PL tangent map therefore lifts to (BO), because the lifting obstructions only reach (\pi_2(\mathrm{PL}/O)). For a compact PL (n)-manifold neighborhood with (n\geq6), the boundary-absorption/product theorem has no five-dimensional boundary exception. The compatible smoothing theorem promotes the lift to the desired smoothing of the neighborhood.

The supplied collars manuscript’s line 215 specifies an **absolute** handle decomposition in increasing index, a compact codimension-zero neighborhood of the stage through index three, and a push into the interior by a boundary collar when necessary. These are sufficient for this smoothing input. It would be insufficient merely to say that an arbitrary neighborhood contains a three-dimensional complex: the neighborhood must realize the stated handle stage, or at least have the asserted low-dimensional spine. The original ambient PL manifold may remain nonsmoothable, since the argument never extends the smoothing over its higher-index handles.

## 5. The nearby TOP variant

The same supplied proof at line 227 additionally uses a TOP six-dimensional three-handle stage. That is a different reduction problem. Here the fibre is (\mathrm{TOP}/O), whose first possible nonzero homotopy group is in degree three, so the first lifting obstruction has degree four. A three-dimensional core has no such obstruction. Essay IV Proposition 2.1 and Theorem 3.1 then apply in dimension six, including the boundary. The low homotopy-group discussion on pp. 155–156 and 200–201, and the structure-theorem discussion in Annex 3 pp. 317–318, supply the relevant background.

This verifies the smoothing input of that paragraph only. It does not independently verify the existence/naturality of its TOP handle decomposition, its claimed three-connectivity, the disjunction theorem, or the stable square. Those were assigned elsewhere to the root and other readers.

## 6. Status to carry into the records

**Compatible smoothing of compact PL five-manifolds, including boundary:** classical theorem; source-based targeted proof check completed. No counterexample or missing mathematical hypothesis found in the manuscript’s actual boundary-qualified sentence. Add the precise connectivity locator and the compatibility theorem to its source route.

**Compatible smoothing of an absolute PL stage of handle index at most three:** classical handle-extension argument; targeted source proof idea read and reconstructed. Its hypotheses match the stage specified in the supplied proof. The claim is local to that handlebody and its collared regular neighborhood.

**Boundary absorption and stable reduction:** exact source dimension/relative hypotheses checked as written. These must remain explicit in a reader-facing reconstruction. Smoothability does not itself establish a pseudo-isotopy stabilization theorem or a comparison of automorphism groups; those are separate inputs.

**Check event:** 4 December 2026; GPT-6 Astra Pro, `read_forms` agent, current run; effort setting unavailable; targeted proof check, with the classical lower-dimensional PL–DIFF results identified as imported dependencies rather than silently claimed as re-proved.
