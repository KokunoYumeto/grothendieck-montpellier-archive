# Primary classical inputs and current-source comparison

Reader: GPT-6 Astra Pro, `/root/read_v3`, 4 December 2026. This record distinguishes actual primary-source reading from earlier reports of someone else's reading. Downloaded source copies stay outside the deliverable archive; the citations, addresses, hashes and used passages are recorded here.

## Ferry

Ferry, S. (1978). Strongly regular mappings with compact ANR fibers are Hurewicz fiberings. *Pacific Journal of Mathematics, 75*(2), 373–382. https://msp.org/pjm/1978/75-2/pjm-v75-n2-p07-s.pdf

Local PDF: `external_sources/v3_classical/Ferry1978.pdf`; SHA-256 `034ac6eb66c28ddea757511a3b34f04d802307c484f54eb8805bd22b18d1be28`. Read the definition, Theorem1, §2 assumptions and tools, and full §3 proof through Proposition3.1, printed pp.373–378. The displayed three-term metric estimate on p.377 was also inspected in the PDF image because it was missing from the text extraction. The later proof of Theorem2 is not a dependency here.

The theorem assumes complete separable metric spaces, proper strong regularity, compact ANR fibres, and finite-dimensional base. Its proof constructs a local space of fibre retractions, proves lower semicontinuity and uniform local connectivity using small homotopy equivalences and estimated homotopy extension, then applies Michael selection. The resulting continuous family makes the map a fibrewise retract of a product. In the singular-fibre application the compact quotient and circle satisfy the ambient metric hypotheses; the manuscript explicitly supplies both controlled inverse maps and both controlled inverse homotopies. This check verifies that exact application, not an assertion that arbitrary cell-like maps are fibrations.

## Grandis

Grandis, M. (2001). Finite sets and symmetric simplicial sets. *Theory and Applications of Categories, 8*(8), 244–252. http://www.tac.mta.ca/tac/volumes/8/n8/n8.pdf

The HTTPS endpoint returned 503; the publisher's HTTP endpoint succeeded. Local PDF: `external_sources/v3_classical/Grandis2001_alt.pdf`; SHA-256 `13abde83595c97c390b4b64a5ced928f871de4a09c253b4c50cf18583bf7905e`. Read §§1–5, including the full proofs of Theorems4.1 and4.2, printed pp.245–250. Section6 on symmetric comonads was not needed.

Equations (3), (10), (12), (13) give the coface, codegeneracy, symmetric-group and mixed relations. Every finite-set map factors as a permutation followed by a monotone map. The mixed equations move permutations through monotone factors; invariance under permutations inside a fibre makes the factorization independent of choices. Theorem4.2 proves completeness, and §5 restricts it to positive cardinals. The recovered SA10 translation preserves these defining relations and explicitly recovers the old generators, so it supplies a valid completion of the manuscript's insufficient list. The affine symmetric realization in §5 is separately defined; it must not be identified with the derived symmetric colimit without proof.

## Macpherson

Macpherson, A. W. (2020). *An alternative to hypercovers* (arXiv:2008.11912v2). https://arxiv.org/abs/2008.11912

Read in the supplied primary source `source/library/arXiv_2008.11912/hypercovers.tex`: lines125–197 (definitions, Theorem1.4 and its proof), 381–434 (Proposition3.2 and proof), 1073–1232 (atlas local-lifting criterion and the full hypercover/index-diagram comparison proof), and 1274–1481 (the complete §9 tautological nerve construction, cofinality proof, and Theorem9.8). Internal preliminary lemmas imported by those proofs were identified but are not claimed as separately re-proved in this run.

The atlas condition for a poset of opens is coverage and coverage of each binary intersection by common lower opens. Its membership posets are consequently nonempty and cofiltered. Macpherson replaces the diagram by a tautological nerve, not the ordinary nerve: this produces a cofinal hypercover. Hypercomplete sheaf descent then follows. The tubes theorem tests a broader class of diagrams, since a cospan of identical opens has contractible membership nerve without common lower bounds for its two incoming objects. It also gives a converse for the whole category of sheaves at a fixed truncation height. The comparison is therefore precise about the respective invariant and hypotheses; it does not claim that Macpherson proved the later necessity statement.

## Funar: the local cone antecedent

Funar, L. (2021). Maps with finitely many critical points into high dimensional manifolds. *Revista Matemática Complutense, 34*. arXiv:1906.00718. https://arxiv.org/abs/1906.00718

Read the complete §2.2 in `source/library/arXiv_1906.00718/1906.00718.tex`, lines300–366. It constructs fibre-link/open-book local models from contractible pages with nonsimply connected boundary and explains their isolated conical singular fibres. The map uses a chosen disk identification of the page product; that choice belongs to the construction. This source is a local-model antecedent, not a proof of the later global circle-valued Hurewicz theorem on every standard product. Its review of Mazur and Curtis does not constitute a fresh opening of those original papers by this reader.

## Volpe: delegated independent primary check

Volpe, M. (2025). Verdier duality on conically smooth stratified spaces. *Algebraic & Geometric Topology, 25*(2), 919–950. https://doi.org/10.2140/agt.2025.25.919

The PDF was downloaded by this reader; forms reader independently read the exact cone/excision proof passages and the tubes application. Its SHA-256 is `5bc7743ef7ca4b8132049dd3800ddb8462d60ca4b5ddf8812c0d51d5b044c93a`. Full reading and hypothesis record: `READING/FIELD_crosscheck_Volpe_cones_excision.md`. The checked published locators are Lemma2.13 and Corollary2.17, pp.930–931, with the necessary preceding definitions. The correct roles are fibrewise cone and tubular open-cover excision respectively. The tubes paper uses them correctly; its supporting decisive-steps note reverses them.

## Current posted manuscripts: no mathematical drift

Both current workbench sources were retrieved from their exact version paths and compared line by line with the supplied 3 December manuscripts. The full diffs were read. Every theorem, proof, section, label, and theorem number is unchanged.

* Tubes, Hexagon2612.00412v1: https://raw.githubusercontent.com/KokunoYumeto/shapes-and-stratifications-workbench/main/work/WB-0148/v1/which_diagrams_of_tubes_determine_sheaves.tex . SHA-256 `8b2d45b0354268ede850c8aa4cfbd87a4c5a3ca2275941e1c239ddf73550f357`; 61,503 bytes. Changes add the preposting Claude Opus5.5 effort-max check, CC0 dedication, and updated model attribution.
* Singular fibres, Hexagon2612.00410v1: https://raw.githubusercontent.com/KokunoYumeto/shapes-and-stratifications-workbench/main/work/WB-0146/v1/smooth_hurewicz_fibration_with_one_singular_point.tex . SHA-256 `9e26cbaa20c62d831b02b78d9656e4ec4ad16d2fd73ccbeae3d451bfeea0fd5c`; 26,521 bytes. The same attribution changes occur; it also identifies the earlier six-dimensional result as unpublished and explicitly names the Montpellier notes. These are provenance clarifications rather than changes in mathematical scope.

The current title footnotes report the additional Claude check. This team read the supplied reports and the current source comparison; it did not infer the contents of an unpublished additional report from the footnote.

## Retrieval limits and excluded leads

The 1976 Husch publisher PDF returned 403 through the direct fetch and was inaccessible through the search open operation. The old 1978 journal download endpoint returned 404, although its indexed primary first page was available and was read for the introductory sentence and the separate theorem's scope. Neither failure is presented as a completed reading of Husch's full proof. The singular-fibre theorem uses the independently read Ferry route; Husch is prior-art attribution, not an unread premise for that route.

The recent search also returned *Exodromy beyond conicality* and the older general tame-topology overview. The HPT lead was subsequently followed through to its current v2 source: its central coarsening, descent and finiteness proof chains are now read, the supplied main source was verified byte-identical to current v2, and the precise reconstruction is in audit/v3_EXODROMY_SOURCE_READING.md. The older overview remains an excluded contextual lead, not a proof dependency. The algebraic/étale exodromy book returned by the same query concerns a different geometry and is not imported merely because it shares the word exodromy. The parent reader's separately checked Charney–Lee/Jansen development is the included current moduli application.
