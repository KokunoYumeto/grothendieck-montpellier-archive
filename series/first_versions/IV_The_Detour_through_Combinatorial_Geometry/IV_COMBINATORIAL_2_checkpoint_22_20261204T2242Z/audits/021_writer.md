# Unit 021 — writer completion and handoff

Writer: GPT-6 Astra Pro, maps_writer, inherited effort. Date: 4 December 2026.

Status: **whole unit written and writer-reviewed; independent audit pending.** This is not an independent PASS.

## Coverage and actual source work

`chapters/021_spherical_dessins.tex` treats all twelve original assigned rows: four manuscript leaves, three ideas and five literature records. The manual sixteen-row receipt adds two specifically consulted literature dependencies, one included recent work and one explicitly excluded candidate. The original inventories are unchanged. The complete actual consultation scopes, proof locators, figures and version qualifications are in `work/021_source_reading.md`; fetched-source addresses, hashes and failed-download record are in `work/021_sources_fetch.json`. All four assigned French/English pairs and all four rendered source leaves were read/viewed, including scan006's cancelled opposite-direction calculation. All three existing passage hooks are placed with their mathematical treatment.

## Mathematical content and writer review

The chapter constructs the local covering/dessin correspondence, explains the genus-zero coordinate, and fixes the face-degree convention. Weak white ramification and cleanliness are distinguished by full cubic and quadratic calculations and the cleaning composition. It derives both quotient derivatives and refutes the source's extra Wronskian implication with a normalized quadratic, without falsely rejecting the correct expanded identity.

The normalization proof supplies the actual finite rational-coefficient polynomial system, the nonvanishing variable, the scalar conventions and the Riemann--Hurwitz count including the point at infinity. The unfinished divisor remark is treated explicitly: algebraic support plus the normalized value fixes the ratio of monic fibre polynomials, whereas an arbitrary transcendental scalar is invisible to the divisor. Guillot's separate logarithmic-derivative mechanism is explained with its pole orders and a completely worked quadratic. The printed derivative sign is a consulted-version qualification.

The coefficient action is justified on maps and source isomorphisms. A marked quartic example is distinguished from Jones's conjugate nonisomorphic Chebyshev trees. The four regular C3 dessins are enumerated, their genera calculated and all three spherical functions supplied; the fourth cyclic curve makes the genus-changing Nielsen operation concrete. Wilson's six operations are given on the full flag generators with the correct regularity scope, a complete Petrie cube torus calculation, and the hole-splitting/component qualification. Vidunas's published finite coefficient construction and degree32 example supply a scoped recent continuation, with every used formula independently checked.

No new research claim is made in the chapter. The separately observed recent-preprint caption inconsistency is routed to a new-findings amendment. Broader unreviewed claims in that preprint are not relied upon. Bibliographic metadata and scope corrections for shared keys are staged in `work/021_bibliography_amendment.md` for root integration.

## Exact checks and layout

`checks/021_belyi_examples.py` and its JSON return PASS for nineteen exact result records, including six cube derivatives and209 local hole-cycle cases. The finite algebraic proof and the coefficient-isomorphism argument were additionally checked in prose; the finite program is not represented as a proof of them. Sixteen manual check events are recorded in `checks/021_writer_events.tsv`.

The final standalone LuaLaTeX build has11pages,171863bytes, zero overfull boxes and zero missing characters. Every page was viewed. After the final divisor paragraph, final pages5--9 were personally re-viewed; pages1--4,10,11 are pixel-identical at the same render scale to the previously viewed pages, as recorded in `work/021_layout_final_comparison.json`. The blank page10 is the standalone book-class bibliography recto transition. Its temporary bibliography and external reference placeholder are build-harness features, not final-book approval. The fresh exact ten-word comparison against every supplied manuscript page returns zero.

Frozen chapter SHA-256: `469421995b562e136757cd1426e27444554a8faa3f5057a6e3d782a33a9a2ff2`.

Frozen PDF SHA-256: `4f65b42fd2e01e4f0def6e487b3b6872dfc595fdbf200234c47370f5e3c796e5`.

Independent review should especially inspect the clean/weak distinction, fixed-passport finite system, scalar/divisor qualification, distinction between marked and unmarked examples, and the scope of the Nielsen and Wilson operations.
