# OC-2 and flat-target OC-3: independent reconstruction record

## Status and provenance

Initial checkpoint: 2026-12-05 14:16 UTC. This is an unfinished working record, not acceptance of either target theorem. Model designation supplied by the task: **GPT-6 Astra (OpenAI), ChatGPT Pro mode**. Actual inference effort is not exposed and is not asserted.

The only project mathematical file read was `BLIND_STATEMENTS_CHAPTER_02_ORDINARY.md`, verified SHA256 `9fabdf7bc074913a3e517a00b751794b84aa1db85ae35b72f70a71e3ebd9edde`. No project proof file or original archive proof/program was opened. OC-5 and OC-7 are permitted helpers at their stated scopes; the argument below currently uses neither as a substitute for the missing comparison.

Independent primary reference opened: Stacks Project, Tag 0912, <https://stacks.math.columbia.edu/tag/0912>, Lemma 15.28.4, at approximately 14:13 UTC. This says that for Noetherian D and an ideal J, a surjective inverse system of flat D/J^n modules has flat D-module inverse limit L; for every finite D-module Q, Q tensor L is the inverse limit of Q tensor the system.

**Limited incidental search exposure.** A generic web search at approximately 14:15 UTC, with queries “infinitesimal crystals flat stratified modules singular schemes flat modules comparison” and “Stacks flat module infinitesimal stratification crystals completion descent”, unexpectedly returned the project article on Hexagon, its abstracts, and a proof-bearing search snippet of Proposition 2.2 for coherent targets. That snippet says the target is the completion of a finite D-module and is separated and complete, then mentions a derived comparison. No result page or PDF was opened; this snippet is not used in the flat argument. The exact returned proof-bearing result was `https://hexagonmath.org/pdf/2612.00027v2#page=6`. Therefore this record is statement-only with disclosed incidental coherent-proof snippet exposure, **not** a pristine zero-exposure claim. Further research is restricted to primary Stacks/arXiv sources, excluding project sources.

## 1. The central Noetherian construction

Let R be Noetherian, A flat and finitely presented over R, M an arbitrary flat A-module with ordinary stratification. Let B be a Noetherian R-algebra, I a nilpotent ideal, C=B/I, and a:A→C. For q≥0 set

\[
D^q=B\otimes_R A^{\otimes_R(q+1)},\quad J_q=\ker(D^q\longrightarrow C),\quad
L^q=\varprojlim_n\bigl((D^q/J_q^n)\otimes_{A,0}M\bigr).
\]

Here the first A-factor is used; stratification identifies all choices and supplies the usual cosimplicial maps. At each finite order the differences of A-factor maps are nilpotent, so these maps are supplied by the stated ordinary stratification and satisfy all identities. The exponent may have to increase under a map; taking the inverse limit removes that indexing issue.

Each D^q is Noetherian and B-flat. Each term in the inverse system is flat over D^q/J_q^n and the transitions are surjective. Tag 0912 therefore proves that L^q is D^q-flat, hence B-flat. Crucially, **no identification of L^q with an uncompleted infinite tensor product is made**.

For every finite D^q-module H, Tag 0912 also gives

\[
H\otimes_{D^q}L^q\simeq\varprojlim_n H\otimes_{D^q}(D^q/J_q^n\otimes_A M).
\]

Taking H=D^q/ID^q identifies L^q/IL^q with the graph completion over C. This uses that reducing modulo I commutes with the inverse limit in this situation; it is not an assumption about arbitrary tensor products.

## 2. Split descent after reduction modulo I

Over C the map a:A→C is an actual section of the graph cover. Inserting a as an extra vertex gives an extra codegeneracy of the completed graph nerve. The stratification transports the coefficient factor to that vertex. Thus the augmented coefficient complex over C is split:

\[
0\longrightarrow M_C:=C\otimes_A M\longrightarrow L^0/IL^0
\longrightarrow L^1/IL^1\longrightarrow\cdots.
\]

The contracting homotopy is C-linear, comes from the actual ring maps evaluating the first A-factor by a, and the cocycle identity is precisely the identity needed to commute this evaluation with the coefficient transports. This needs to be written with full signs and indexing in the continuation; it is not being taken as a general descent theorem.

In particular, for every C-module V the tensor product of this complex with V remains split exact and its degree-zero cohomology is V⊗_C M_C.

## 3. Nilpotent-filtration lemma and automatic flatness of the reconstructed module

Write L^• for the unaugmented nonnegative cochain complex above. For any B-module Q, filter Q by I^rQ; this filtration is finite because I is nilpotent. Since every L^q is B-flat, the associated graded complex of Q⊗_B L^• has graded pieces

\[
(I^rQ/I^{r+1}Q)\otimes_C (L^\bullet/IL^\bullet).
\]

They have zero positive cohomology by the split contraction. A finite-filtration argument gives H^i(Q⊗_B L^•)=0 for i>0, for **every** Q.

Let N=H^0(L^•)=ker(L^0→L^1). The functor Q↦H^0(Q⊗L^•) is exact: apply the long exact cohomology sequence to a short exact sequence of Q's, using termwise flatness and vanishing of H^1. It commutes with direct sums. A free presentation of Q consequently identifies the canonical map

\[
Q\otimes_B N\xrightarrow{\sim}H^0(Q\otimes_B L^\bullet).
\]

Thus N is B-flat. Taking Q=C proves N/IN≅M_C.

## 4. An existing crystal flat only on X

Let E be an existing ordinary crystal with E_A=M flat, with no hypothesis on E_B. Its crystal isomorphisms on the finite graph tests identify

\[
(D^q/J_q^n)\otimes_B E_B\simeq(D^q/J_q^n)\otimes_A M.
\]

The maps E_B→these finite-order modules are compatible in n and q, so they give a canonical map θ:E_B→N. Its reduction modulo I is the identity of M_C, by the crystal identification E_B/IE_B≅M_C and the section used in the preceding contraction.

The following elementary lemma completes the comparison **on this Noetherian test**. If I⊂B is nilpotent, P is B-flat, and f:V→P induces an isomorphism modulo I, then f is an isomorphism, with no finiteness hypothesis on V. Indeed coker(f)/I coker(f)=0 implies coker(f)=0 by finite nilpotence. If K=ker(f), flatness of P gives

\[
0\longrightarrow K/IK\longrightarrow V/IV\longrightarrow P/IP\longrightarrow0.
\]

Thus K/IK=0 and nilpotence gives K=0. Applying this to θ proves E_B≅N and therefore proves flatness of E_B. This avoids the invalid inference that an arbitrary E_B equals its graph-adic completion.

## 5. Remaining work at this checkpoint

1. Write the coefficient contraction in full, including the augmented cosimplicial indexing, to verify no hidden descent hypothesis has entered.
2. Verify functoriality and crystal pullback for the constructed N on all Noetherian tests. The intended argument uses the natural comparison under B→B′, then reduction modulo the nilpotent ideal I′, and the elementary flat-target lemma just proved.
3. Give a genuinely complete approximation/gluing construction on arbitrary non-Noetherian small and big tests. No automatic continuity of an arbitrary crystal may be assumed.
4. Construct arbitrary-source horizontal Hom by mapping source test values into the flat-target completed complex. Prove uniqueness via the injection N↪L^0. Then extend the construction and uniqueness to arbitrary tests.
5. Prove the finite locally free restriction, including arbitrary test values.

The main theorems are not marked proved until these steps have been closed.
