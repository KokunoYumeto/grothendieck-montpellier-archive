# Lurie: exit-path van Kampen, its hypotheses, and the operative proof

**Reader:** read_v2, by a bounded cross-check requested by read_v3. **Date:** 4 December 2026. **Status:** primary statement and complete immediate proof chain read; no independent check of every cited HTT foundation. This is a reading and applicability record, not POST prose.

**Source:** Lurie, J. (2017, September 18). *Higher algebra*. https://people.math.harvard.edu/~lurie/papers/HA.pdf

The official 1,553-page Harvard PDF was read through its searchable text. The attempted local download did not succeed. Screenshot results exposed placeholders, so this record makes no visual-inspection claim. The PDF page index is zero based; its printed page number is the index plus one in every passage listed below. No source extraction is included in the deliverables.

| Passage personally read | Printed pages | Zero-based PDF pages | Reading scope |
|---|---:|---:|---|
| Entire §A.3, Theorem A.3.1 through its final proof | 1412–1417 | 1411–1416 | All statements and proofs, including Lemmas A.3.3–A.3.5, Proposition A.3.2 and Lemmas A.3.9–A.3.10 |
| Definitions A.5.1–A.5.5 and Remark A.5.6 | 1421–1422 | 1420–1421 | Poset topology, stratification, precise cone topology and conical charts |
| Definition A.6.2, Remark A.6.3, Theorem A.6.4 and its complete proof | 1428–1434 | 1427–1433 | Inner-horn construction in both cases; characterisation of equivalences |
| Entire §A.7 | 1436–1443 | 1435–1442 | Theorem A.7.1; path germs; Lemmas A.7.7–A.7.8; Propositions A.7.9–A.7.10; final proof |

A.9.3 was assigned to read_v3 and is not included in this cross-check. The A.6.6–A.6.11 discussion of simplicial complexes was also encountered and read, but the proof below does not depend on importing that example as an extra hypothesis.

## 1. Exact scope of Theorem A.7.1

Let \(A\) be a poset and \(X\to A\) a stratification. Give \(A\) its upper-set topology. Let \(U:\mathcal C\to\mathcal U(X)\) be a diagram in the poset of open subsets. For a point \(x\), let

\[
\mathcal C_x=\{C\in\mathcal C:x\in U(C)\}
\]

denote the **full** subcategory on the indicated objects. Assume:

1. The stratification of \(X\) is conical in Definition A.5.5's sense.
2. \(N(\mathcal C_x)\) is weakly contractible for every \(x\in X\).

Then the canonical cocone gives

\[
\operatorname*{colim}_{C\in\mathcal C}^{\operatorname{Cat}_\infty}
\operatorname{Sing}_A(U(C))
\simeq \operatorname{Sing}_A(X).
\]

Theorem A.7.1 is stated on printed p.1436. It is an infinity-categorical colimit, retaining all higher homotopies. Merely forming an ordinary category from generators corresponding to visible paths does not establish this conclusion.

There is **no ascending-chain condition on \(A\)** in this theorem, and it imposes neither paracompactness of \(X\) nor local weak contractibility of its strata. Definition A.5.5 allows an arbitrary space \(Z\) in the chart \(Z\times C(Y)\), and Remark A.5.6 explicitly does not require the link \(Y\) to be conically stratified. These observations prevent assumptions from the separate constructible-sheaf comparison from being silently inserted here. The usual universe restrictions on the diagram are understood; A.3.1 explicitly calls its indexing category small, whereas A.7.1 does not repeat that adjective.

### The cone convention matters

The underlying set of \(C(Y)\) is a vertex together with \(Y\times(0,\infty)\). Its topology requires every open neighbourhood of the vertex to contain **all** of \(Y\times(0,\epsilon)\) for some uniform positive \(\epsilon\). Away from the vertex it has the product topology. For compact Hausdorff \(Y\), this agrees with the familiar quotient cone; that identification is not asserted for arbitrary links. A chart at \(x\in X_a\) is an open stratified embedding \(Z\times C(Y)\hookrightarrow X\) through \(x\), with \(Y\) stratified by \(A_{>a}\).

## 2. Why the exit object is an infinity-category

An exit simplex over \(a_0\leq\cdots\leq a_n\) sends a point whose last nonzero barycentric coordinate has index \(i\) into \(X_{a_i}\). Equivalently,

\[
\operatorname{Sing}_A(X)
=\operatorname{Sing}(X)\times_{\operatorname{Sing}(A)}N(A).
\]

Theorem A.6.4 proves that projection to \(N(A)\) is an inner fibration. Its fibre over \(a\) is the Kan complex \(\operatorname{Sing}(X_a)\). Consequently the exit object is an infinity-category, and a morphism is invertible exactly when its underlying path remains in one stratum.

The horn-filling proof is local in a **finite chain appearing in the particular horn**, even when \(A\) is infinite. This explains why no global finiteness or chain condition is needed. After restricting to that chain, induct on its number of different elements. Separate the vertices in its least stratum from the remaining vertices, writing the simplex as a join. There are two cases according to whether the omitted face lies in the lower block or in the upper block.

For either case, triangulate the compact lower parameter simplex, with an additional finite interval subdivision in the second case, so that each cell maps into one conical chart. On positive cone time, induction already supplies an exit infinity-category in the complement of the least stratum. Equivalences in functor categories extend the prescribed positive-time homotopies. An explicit deformation of the parameter cell moves the short-time slice close enough to its prescribed boundary to put it in the chosen chart. Inside \(Z\times C(Y)\), extend the link coordinate through the positive-time region and extend the \(Z\) and radius coordinates by a retraction of the parameter prism onto the prescribed boundary. Add a nonnegative function to the radius that vanishes on the prescribed subset and is positive elsewhere. Its zero set is then precisely the lower-stratum face. Gluing this short-time construction to the inductively obtained positive-time extension fills the horn. The uniform cone topology ensures continuity as the radius approaches zero, without needing compactness or conical stratification of \(Y\).

This is the operative input for A.7: fixed-chain diagram spaces are Kan complexes, and composition gives the usual homotopy Segal decompositions. The proof was read through both cases on pp.1429–1434; the underlying general results about equivalence lifting in functor infinity-categories are accepted as the cited categorical foundation.

## 3. The geometric descent argument in §A.7

For a fixed chain \(\mathbf a=(a_0\leq\cdots\leq a_n)\), put

\[
E_X(\mathbf a)=
\operatorname{Fun}(\Delta^n,\operatorname{Sing}_A(X))
\times_{\operatorname{Fun}(\Delta^n,N(A))}\{\mathbf a\}.
\]

This is a space, not just the set of exit \(n\)-simplices. Its transformations lie over the identity chain, so they are pointwise equivalences by A.6.4. For a length-zero chain it is \(\operatorname{Sing}(X_{a_0})\).

### Paths versus germs: Lemma A.7.7, p.1437

For \(a\leq b\), form germs of families of paths that start in \(X_a\) and immediately enter \(X_b\). Two families agree as germs if their restrictions agree on one sufficiently short positive interval, uniformly over their parameter simplex. Passing from unit-length paths to such germs is a weak homotopy equivalence. Indeed, the germ object is the filtered colimit of the restrictions to intervals of lengths \(1,1/2,1/4,\ldots\). Each restriction forgets a tail lying entirely in \(X_b\); the forgotten choices are controlled by a pullback of the trivial Kan fibration evaluating paths in \(\operatorname{Sing}(X_b)\) at their first endpoint. This lemma itself does not use conical stratification.

### Germ evaluation: Lemma A.7.8, pp.1437–1439

Under conical stratification, evaluation of a germ at its initial point is a Kan fibration over \(\operatorname{Sing}(X_a)\). A lifting problem consists of a homotopy of initial points together with germs over its horn. Identify the horn inclusion with the bottom of a parameter prism. Finite subdivision arranges that each small prism maps, at germ time zero, into one conical chart. Shrink the common germ interval finitely many times as the prisms are filled.

On one prism \(K\), let \(K_0\) consist of its side faces and initial face. The cone coordinate of the prescribed extension is constant at the vertex at germ time zero. Extend it using a retraction \(K\to K_0\), preserving its positive-time stratum. Extend the \(Z\) coordinate using a retraction of the full product onto \(K\times\{0\}\cup K_0\times[0,\epsilon]\). Thus the lift is obtained without contracting either \(Z\) or the link. Compactness is used for the finite parameter domain and a common time interval, not as an additional hypothesis on \(X\).

### Restriction to an open set: Proposition A.7.9, pp.1439–1440

For every open \(V\subseteq X\), the square

\[
\begin{array}{ccc}
E_V(\mathbf a)&\longrightarrow&E_X(\mathbf a)\\
\downarrow&&\downarrow\\
\operatorname{Sing}(V_{a_0})&\longrightarrow&\operatorname{Sing}(X_{a_0})
\end{array}
\]

is a homotopy pullback. For an edge, germ evaluation gives a strict pullback square of Kan fibrations: a compact family starting in the open set has its sufficiently short germ contained there. Lemma A.7.7 transfers this to the fixed-length path spaces. Longer chains follow from their Segal decomposition into an initial edge and the remaining chain, followed by pasting homotopy pullbacks.

The conclusion does **not** assert that every full exit path starting in \(V\) remains in \(V\). It states that their spaces have the indicated homotopy relationship. Nor does the proof assume that evaluation on the original fixed-length path space is itself a Kan fibration; the germ replacement supplies the fibration used in the argument.

## 4. The ordinary-space prerequisite: A.3.1

For an arbitrary space \(T\), an open-set diagram with weakly contractible pointwise indexing nerves has homotopy colimit \(\operatorname{Sing}(T)\). The theorem requires no local contractibility, Hausdorffness, or paracompactness. Its full proof occupies pp.1412–1417.

The first stage proves descent for a covering sieve. Singular simplices that land in a single member of the cover form a weakly equivalent subcomplex. To check this, maps from compact parameter spaces factor through finite subcomplexes of a geometric realization; repeated subdivision makes the relevant simplices small relative to the cover. The subdivision homotopy keeps already-small simplices within the small-simplex subcomplex. This gives both surjectivity and injectivity on homotopy groups, with the usual basepoint transport.

Next index finite intersections of cover members by reverse inclusion, and enlarge to all nonempty subsets of the indexing set by a cofinality argument. The resulting diagram of singular complexes is projectively cofibrant: attach each nondegenerate simplex on the representable support determined by the cover members containing its image. Its ordinary colimit is precisely the small-simplex subcomplex. This identifies the desired homotopy colimit for a covering sieve (Proposition A.3.2).

For a general category \(\mathcal C\), extend \(V\mapsto\operatorname{Sing}(V)\) to a colimit-preserving functor from presheaves, then through sheaves by the covering-sieve result. The important extra step is **hypercompletion**, since ordinary sheaves of spaces need not be detected by stalkwise equivalences. Lemma A.3.9 identifies stalkwise equivalences with infinitely connective morphisms. Lemma A.3.10 shows that the singular-type functor inverts those morphisms: every finite truncation of its value inverts them, and spaces are hypercomplete. It therefore factors through hypercomplete sheaves while preserving colimits.

At a point \(t\in T\), the stalk of a represented open set is a point if it contains \(t\), and is empty otherwise. The stalk of the relevant colimit is accordingly the weak homotopy type of \(N(\mathcal C_t)\). The assumption makes it contractible, so the cocone is a colimit after hypercompletion and hence after applying the singular-type functor. This completes A.3.1. The paracompact/open-\(F_\sigma\) variant A.3.7 is separate and is not needed for A.7.1.

## 5. From stratumwise descent to the categorical colimit

Proposition A.7.10, pp.1440–1443, supplies the fully faithful functor

\[
G:\operatorname{Cat}_\infty\longrightarrow
\operatorname{Fun}(N(\Delta)^{\mathrm{op}},\mathcal S),
\qquad
G(\mathcal D)_n=\operatorname{Map}_{\operatorname{Cat}_\infty}(\Delta^n,\mathcal D).
\]

Its proof, read in full, constructs a left adjoint using marked simplicial sets and verifies the counit. The composite has simplices modelled by grids whose vertical edges are equivalences. Enlarging the marking to invertible grids is a weak equivalence, witnessed by suitable two-simplices. Two triangular-collapse operators then give marked deformation retractions onto the diagonal copy of the original infinity-category. This proves full faithfulness. It is not a claim that \(G\) preserves arbitrary colimits.

In degree \(n\), the core of the functor category decomposes as the coproduct of the spaces \(E_X(\mathbf a)\) over the chains in \(N(A)_n\). A poset has no nonidentity isomorphisms, so different chains cannot be connected by an equivalence lying over \(N(A)\).

Fix one chain and evaluate at its first vertex. A.3.1 applied to the open sets \(U(C)\cap X_{a_0}\) makes the resulting diagram of starting-stratum spaces a colimit diagram. The pointwise indexing condition is unchanged. Proposition A.7.9 makes the comparison with the diagram \(E_{U(C)}(\mathbf a)\) Cartesian, including its arrows to the cocone value \(E_X(\mathbf a)\). **Universality of colimits in spaces** now implies that this fixed-chain diagram is also a colimit diagram. Taking the coproduct over chains establishes the claim in every simplicial degree. Full faithfulness of \(G\) reflects this colimit cocone back to \(\operatorname{Cat}_\infty\). This is the final proof of A.7.1 on p.1443.

## 6. Applicability checks and proof boundaries

These are mathematical consequences to use when applying the theorem, rather than extra source hypotheses.

* A discrete indexing category of cover members usually fails the condition at overlaps: if two members contain \(x\), its nerve has at least two components. One should include the intersection data, use an appropriate covering sieve, or verify another indexing category's nerve condition.
* For a two-open cover \(X=V\cup W\), the diagram with objects \(V\cap W,V,W\) and the two inclusion arrows has a contractible pointwise indexing nerve. Thus the theorem yields the homotopy pushout \(\operatorname{Exit}(V)\amalg_{\operatorname{Exit}(V\cap W)}\operatorname{Exit}(W)\simeq\operatorname{Exit}(X)\) for a conically stratified \(X\).
* This is local gluing of exit infinity-categories. It does not itself produce a global product neighbourhood, trivialise monodromy, prove a canonical choice of tubular data, or remove automorphisms of gluing data.
* Conical stratification is an actual premise to check in the proposed application. Merely naming a finite stratification or a poset does not supply the charts required in A.6.4 and A.7.8.
* The passage from descent to exodromy requires the separate theorem and hypotheses checked by read_v3. No equivalence with constructible sheaves has been inferred solely from A.7.1.

The directly read proofs invoke standard results in *Higher topos theory*, including cofinality and model-category comparisons (HTT.4.1.3.1 and HTT.4.2.4.1), presheaf extension (HTT.5.1.5.6), the infinity-topos universality of colimits (HTT.6.1.0.6), and connectivity/truncation results used in A.3.9–A.3.10. Their cited roles were checked in the HA proof, but their proofs were not recursively read here. This bounded audit therefore supports precise use of A.7.1 with the displayed hypotheses and mechanism; it is not a claim to have re-established the entire model-category or infinity-topos infrastructure.

## 7. Record suggestion for the owning reader

**Literature entry:** Lurie (2017), Theorem A.7.1, pp.1436–1443; prerequisite Theorem A.3.1, pp.1412–1417; Theorem A.6.4, pp.1428–1434. Exact conical convention: Definitions A.5.3 and A.5.5, pp.1421–1422. Standing: established primary theorem, with complete immediate proof chain personally read in this cross-check. Intended use: local-to-global exit-category colimits; keep separate from the exodromy classification.

**Check event:** 2026-12-04; read_v2; source-exposed primary proof reading and applicability reconstruction; full A.7 proof and operative A.3/A.6 arguments checked, with categorical foundations recorded as external inputs. This was not a blind independent proof and is not evidence that an arbitrary proposed stratification is conical.
