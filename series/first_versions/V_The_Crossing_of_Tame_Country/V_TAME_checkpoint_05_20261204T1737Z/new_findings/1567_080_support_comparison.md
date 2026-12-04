# Comparison of the complement-exactness deduction at 156-7/080

## Reading and status

The paired French and English of scans 078–080 were read for this comparison after the owning reader had completed the cote. The full supplied supports manuscript and all recovered SA21 supports proofs had already been read. The exact cell-support proof in `parts/bmodels/bmodels.tex`, lines 681–715, and the older night reading `study/readings/156-7.md`, the subsection for scans 74–81, were then checked.

The proposed deduction is valid. It is an elementary completion of the author's own Lemma 2 at scan 079, not a proposed new research theorem. The supplied volume's Remark 6.4 and SA21-BM-cell-support retain the stronger singleton-realization hypothesis because they identify the image with the entire powerset of the original set. They do not state the weaker-hypothesis conclusion about a complete Boolean subalgebra and its indistinguishability classes. SA21-A12 concerns intrinsic refinement and Alexandrov regular opens, so its hypothesis must not be identified with the present external complement-exactness condition.

## Assumptions

Let `M` be an orthoset and let each `X∈M` have a shadow `s(X)⊆P`, with

\[
X\perp Y\iff s(X)\cap s(Y)=\varnothing.
\]

Irreflexivity forces every `s(X)` to be nonempty. Extend shadows by unions: `s(A)=⋃_{X∈A}s(X)`. Let `cl(A)=A⊥⊥`. The manuscript's Hyp is the all-family equality

\[
s(A^\perp)=P\setminus s(A)\qquad(A\subseteq M).
\]

The quantifier over all families is essential. Assuming complement exactness only for already closed supports would not justify the next double-polar calculation on an arbitrary union.

## Complete-Boolean-embedding deduction

Apply Hyp first to `A` and then to `A⊥`. This gives `s(cl A)=s(A)`, exactly the author's Lemma 2. For any family of closed supports `(S_i)`,

\[
s\!\left(\bigvee_i S_i\right)
=s\!\left(\operatorname{cl}\bigcup_i S_i\right)
=s\!\left(\bigcup_i S_i\right)
=\bigcup_i s(S_i).
\]

Hyp gives exact complement preservation. De Morgan's law therefore gives preservation of arbitrary meets as intersections, including the empty meet. The latter also follows from Hyp at the empty family: `s(M)=P`.

The map on closed supports reflects order even before Hyp. If `s(S)⊆s(T)`, each object orthogonal to every element of `T` has shadow disjoint from `s(T)` and hence from `s(S)`. Thus `T⊥⊆S⊥`; taking polars gives `S⊆T` for closed `S,T`. Consequently the map embeds the support ortholattice as a complete Boolean subalgebra `B⊆P(P)`. The stronger singleton hypothesis is unnecessary for this embedding and the preservation of all operations.

## What Hyp alone says about the underlying points

Define `p∼q` when every member of `B` contains either both points or neither. Since `B` is closed under arbitrary intersections, the intersection `B_p` of all its members containing `p` belongs to `B`. Complement closure shows that `B_p` is exactly the equivalence class of `p`, rather than merely a one-sided specialization class. All members of `B` are unions of these classes, and arbitrary unions of classes belong to `B`; hence `B` is isomorphic to `P(P/∼)`.

Each class is in fact a shadow of an individual object. Write `B_p=s(S)` for a closed support `S`. Since `p∈s(S)`, some `X∈S` has `p∈s(X)⊆B_p`. The set `s(X)=s(cl{X})` belongs to `B`, so it contains every point indistinguishable from `p`. Therefore `s(X)=B_p`.

If the original shadows separate distinct points, these equivalence classes are singletons. The preceding argument then proves the stronger Hyp′. Thus Hyp plus point separation implies singleton realization; Hyp alone does not. A one-object orthoset with shadow `{p,q}` has supports `∅` and `{X}` and satisfies Hyp for both possible families, but realizes neither `{p}` nor `{q}`.

## Exact comparison and placement

Volume Remark 6.4 proves the full powerset result by assuming every singleton shadow exists. SA21-BM-cell-support uses the same singleton test in the definable cell model. The present argument explains which part of that assumption is needed: it is needed to distinguish the original points and reach every original subset, not to make the support-image map preserve arbitrary Boolean operations under all-family Hyp.

The older night reading has a checked record for the scan 081 singleton-based proposition and notes that Hyp gives Lemma 2. It does not record this additional deduction for scan 080. The final book can insert the deduction immediately after explaining Lemma 2, using the one-object two-point-shadow example to show its scope. It should not describe it as a new theorem discovered by the book or as a theorem already stated in the posted supports paper.
