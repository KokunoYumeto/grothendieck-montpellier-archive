# Independent audit of unit004

Auditor: GPT-6 Astra Pro, read_maps, independent of root's writing. Edition date2026-12-03; audit performed2026-12-04UTC.

## Initial decision, superseded by PASS below

**REVISE: one source-coverage addition.** The existing mathematics passes the independent proof and finite checks. The chapter is clear and its five temporary PDF pages have been read visually. Source119/160 asks explicitly for the cross-ratio calculation. The current frame/orientation paragraph has the correct conclusion but has not yet written that calculation. Add the normalized fourth coordinate (or determinant formula), its value -1 overF3, its two valuesη,η²overF4,and the transformations1−λ,1/λ,1/(1−λ). Root has received this exact revision request.

## Actual primary reading

Read every line of the assigned French and corresponding English pages119/160–161 and75/002,013–014,021,026,031–032. All diagrams were read in their TikZ source and visually inspected in complete source-page renders. Read Howard–Millson–Snowden–Vakil2008§§1.1–1.4,printedpp1–3,at the supplied fetched primary PDF/text,and inspected its Figure1. The remainder of that paper is not needed for this unit and is not claimed as independently read in this audit.

## Per-row coverage

| Record | Row | Audit |
|---|---|---|
| READING |119/160|All two-,three-,four-,five-point constructions are explained with actual actions. Cross-ratio computation still needs the requested short addition. The nine-point equal-sign extension remains assigned to006,as its shared row says.|
| READING |119/161|Programme transition to six-set geometry and realizations is respected by005and the final paragraph;no extra theorem is inferred from this plan page.|
| READING |75/002|Course cover is documentary context for the cited programme;no mathematical statement is required from the cover.|
| READING |75/013|Two- and three-element torsor/affine/projective identifications are constructed. The opening split-extension/pullback discussion belongs to its separately assigned homogeneous-realization line.|
| READING |75/014|All four/five-point group identifications and the central projective nonsplitting warning are treated. General coordinate-labeling quotients and origin-forgetting/projective completion are shared with sec:homogeneous-realizations,as the reading row states.|
| READING |75/021|The two-doublet contracted product is completely computed,with the three-factor parity explanation of associativity. General commutative torsor products/inverses remain in sec:orientation-torsors.|
| READING |75/026|Finite-set orientation is correctly restricted to cardinality at least2and identified with labeling modulo even permutations. The determinant/orientation comparison and characteristic issues remain in the shared torsor/orthogonal sections.|
| READING |75/031|The oriented-five-set programme and realizations over arbitrary fields/rings provide the chapter's opening and closing mathematical directions. No historical priority claim is repeated as fact.|
| READING |75/032|SL2(F4),PGL2(F4),PGL2(F5) identifications are calculated on their actual sets;the characteristic-two orthogonal caveat is explicitly deferred to its correctly labeled section.|
| IDEAS |I119-small-sets|Four-point affine plane,five-point projective line and distinct five/six-point S5actions are all computed;cross-ratio addition will close the source's explicit request.|
| IDEAS |I75-exceptional-actions|JoverF3gives the required obstruction to a section;AGL2(F2)=S4andAGL1(F4)=A4are verified by faithful action and parity.|
| LITERATURE |HowardMillsonSnowdenVakil2008|The cited§§1.1–1.4support the exceptional S5embedding and outer S6comparison. Full six-pentad reconstruction is assigned005and explicitly forward-referenced,not silently assumed to have been proved here.|

No RESULTS_CITED or FIELD row is allocated to004.

## Independent mathematical checks

The separately authored checks/audit_004_small_sets.py enumerates projective actions overF2,F3,F4,F5directly from matrices. It verifies respective orders6,24,60,120and sharp transitivity on ordered triples. It separately enumerates24affine-plane permutations overF2and12even affine-line permutations overF4;all60projectivities overF4are even,and Frobenius is the transpositionη↔η². Each projectivity overF4has exactly one determinant-one representative.

The same script checks both scalar lifts of the displayedJoverF3square to-I. It checks every one of the120projectivities overF5preserves the printed pentad and gives a distinct permutation of its five matchings,so the claimed action is faithful without relying on a group-order coincidence. The printed t,m,j cycles all match. Finally24determinant-one signed coordinate permutations give24distinct permutations of the four cube diagonals. All assertions pass;full output is retained in checks/audit_004_small_sets.txt.

The proof of AGL1(F4)=A4uses two double transpositions and a three-cycle;the proof of PGL2(F4)=A5uses generators whose parities are checked explicitly. The field-fixed/field-varying distinction accounts for both orientation doublets. The scalar extension argument does not confuse an involution in the quotient with an involution upstairs. No false inference of a group isomorphism from cardinality alone remains.

## Expert and newcomer readings

Expert reading: conventions for projective matrices,scalar quotients,finite-set orientation,and fixed versus variable coefficient field are coherent. The pentad action is exact. The six-set faithfulness proof is an explicit forward dependency to005,which this auditor will check next. The general torsor and orthogonal dependencies are correctly bounded and should remain visible in the final row audit.

Newcomer reading: the section moves from binary choice through affine translations to projective transformations;each group identification comes with its acted-on set. The two-point contracted product and three-point addition table are genuinely worked examples. The cross-ratio addition is also the most useful remaining pedagogical improvement: it will explain concretely why the two field generators form the orientation doublet.

Layout: all five current temporary PDF pages inspected. No clipped formulas,missing glyphs,or overfull display is visible. Unresolved forward references and the temporary bibliography are expected features of the one-unit wrapper and must resolve in the assembled book.

## Revision closed: PASS

Root added the determinant cross-ratio formula and the requested computations. I reread the entire addition and checked its convention on(∞,0,1,λ):the determinant quotient isλ. For(0,1,η,η²),usingη²=η+1gives numeratorη²and denominatorη,so the quotient isη. Both1−ηand1/ηareη²,while1/(1−η)=η. The resulting two-valued action has kernelA4,as stated. The F3value2is fixed by both generating relabelings. This closes the sole required revision. **Independent mathematical and per-row audit: PASS.** The final frozen source hash is recorded in checks/audit_004_ten_words.txt;the unchanged ten-word normalizer also passes. The assembled-book cross-reference and final all-page layout gate remain global obligations.
