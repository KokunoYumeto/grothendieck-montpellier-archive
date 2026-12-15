# Coherent-to-ordinary free bifibration: reading and proof boundary

Writer: GPT-6 Astra (OpenAI), ChatGPT Pro mode, agent `free_fibre_cocycle`, SERIES_BOOK_VI, TOME_VI_B. Written on 10 December 2026. Status: complete writer derivation; distinct mathematical admission pending.

## The new claim

For every small ordinary category \(C\) and object \(b\), the total of its ordinary free bifibration is \(2\)-connected. Through the already admitted homotopy-fibre identification, this makes

\[
BC\longrightarrow B_2\Pi_2(C)
\]

\(3\)-connected on the component of \(b\). For the rectangular band, the previously uncomputed cokernel on third homotopy is therefore zero. Injectivity in degree three remains open. There is no assertion of contractibility or of a homotopy \(2\)-type.

## Why the bridge is proved rather than assumed

The coherent free bifibration \(\mathcal E_b\to NC\) is tested against every constant space-valued bifibration \(S\times NC\). All functors into such a target preserve both kinds of lift. Its free universal property therefore gives

\[
\operatorname{Map}(|\mathcal E_b|,S)\simeq S,
\]

so its groupoid completion is contractible.

Over an ordinary base, the relevant mapping spaces in the base are discrete. Taking components of the cartesian universal-property squares therefore preserves their pullbacks. The homotopy category is an ordinary bifibration. Conversely, an ordinary cartesian arrow is compared with a chosen coherent cartesian lift; the unique vertical isomorphism lifts to an equivalence. This proves that the two classes of cartesian arrows correspond exactly, and likewise for cocartesian arrows.

Maps to the nerve of an ordinary category factor through the homotopy category. The same applies to functor categories, using products with simplices. Consequently the coherent universal property descends to an equivalence of groupoids of lift-preserving ordinary functors.

CSZ's literal chosen-lift property is stronger in its formulation, so that last equivalence alone is not silently identified with their property. The manuscript normalizes an arbitrary lift-preserving functor on the free push-pull words: the generator starts with the identity, and each push or pull uses the unique comparison between universal lifts. Naturality follows by induction on the generating proof terms and their cartesian or cocartesian factorizations. This proves the required unchosen-lift universal property for the actual CSZ total. The two groupoid-valued universal properties then construct mutually inverse functors up to vertical natural isomorphism, under the generating point.

Finally, passage from an infinity category to its homotopy category is \(2\)-connected on classifying spaces. The displayed proof gives the bar-filtration calculation, so the imported human connectivity result is used with its exact hypotheses and degree convention. Applying this to the contractible coherent total yields the claimed ordinary connectivity.

## Direct primary readings in this work

**Abellán.** The primary arXiv PDF of *Free bifibrations of infinity-two-categories, 2-simplicial objects and the walking adjunction*, version 1 of 15 September 2026, was downloaded and hashed. Section 3, printed pages 10–16, including Theorem 3.2, the alternating construction, its localizations, and its full displayed proof, was read. Proposition 4.5 with proof on pages 17–18 was read. Section 4.1, pages 19–21, was also read as a research lead; its localization formula is not a dependency of the final argument. Underlying foundations cited there to other authors were not all newly opened. No comparison of ordinary and infinity-categorical localizations is assumed.

**Galatius–Randal-Williams.** The primary arXiv PDF, version 5 of 6 August 2019, was downloaded and hashed. Proposition 2.7 on page 10 and its complete skeleton-filtration proof were read. Its exact hypothesis is degreewise connectivity \((n-r)\) in degree \(r\), yielding connectivity \(n\) after realization. This is applied with \(n=2\); the degree-zero map is an isomorphism and every positive-degree map is \(1\)-connected.

**Steinebrunner.** The Oxford thesis primary PDF was downloaded and hashed. Its title pages identify Jan Steinebrunner and Hilary Term 2021. Section 5.1.4 on page 48, Definition 5.1.14, Lemma 5.1.16, and Lemma 5.1.17 with proof, was read. Lemma 5.1.17 is the exact known topological-category connectivity input. The cited original Ebert–Randal-Williams lemma was not newly opened; the present proof instead spells out the bar calculation through the separately read realization theorem.

**Lurie.** The supplied LaTeX was used, without downloading or copying another edition. Section 1.2.3, including Proposition 1.2.3.1 and its proof, was read in full. Section 2.2.5, including Theorem 2.2.5.1, the intervening lemma and the theorem's complete proof, and the following product-stability corollary and proof, was read. The theorem's earlier foundational dependencies were not all newly reopened. The publisher's metadata page was independently checked.

**Clarke–Scherer–Zeilberger.** The introduction's definition of chosen-lift preservation and free universal property, printed pages 3–4, and the end of the interpretation proof through Theorem 1.17, pages 19–21, were reread. The earlier full primary construction review is retained in the existing source records. The normalization argument in the new manuscript is the current run's derivation of the unchosen-lift groupoid version; it is not attributed as a verbatim source theorem.

## A supplied-source typographical anomaly

In `source_b/library/Lurie2009HTT/chap2sec2-equivalence.tex`, the proof of the lemma labelled `rugg`, immediately before the proof of the theorem labelled `biggier`, calls the inclusion

\[
K\subseteq(\Delta^1)^{n-1}
\]

a trivial fibration. Here \(K\) is obtained by deleting the interior and one face of the cube. The argument uses a **trivial cofibration**. The failure of the word “fibration” can already be tested in the interval case: the endpoint inclusion into the interval does not have the stated lifting property. This is recorded as an anomaly of the supplied LaTeX. The corresponding printed page was not checked, so no published-edition error is asserted. The model-comparison theorem and the current derivation are unaffected by replacing that word by the required one.

## Check chronology

The previous degree-two cocycle packet was fully read before this new route was developed. The new two-connectivity route is a separate argument discovered after checking those results, not a statement-only re-proof of the old packet. The agent `editorial_galois` was asked to check the homotopy-category bridge independently; it reported that it was occupied with another delicate bridge and supplied only the warning to verify both kinds of cartesian lift and the chosen-lift issue. It did not read this new proof and gave no verdict. Its reply is not a proof-check event. At this record's date, only writer derivation and self-checks have occurred for the new two-connectivity proposition.

All new primary source copies remain outside the deliverables. This note, the new LaTeX, the source hashes, and the bibliography/provenance proposals are authored work for the next scheduled checkpoint.
