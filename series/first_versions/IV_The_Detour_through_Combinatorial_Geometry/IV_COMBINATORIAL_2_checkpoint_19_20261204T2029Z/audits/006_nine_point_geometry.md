# Independent audit of unit006

Auditor: GPT-6 Astra Pro, read_maps, independent of root's writing. Edition date 2026-12-03; audit performed 2026-12-04 UTC.

## Decision and frozen source

**PASS.** All nine allocated mathematical rows, together with the subsequently added excluded FIELD row, have been audited. The one required action-convention correction has been made and independently verified. All seven final temporary PDF pages have been personally inspected, with zero overfull boxes or missing characters. The unchanged ten-word normalizer finds zero matches against the complete French/English source corpus.

Frozen source SHA256: `afcecd1790ea706483a8936d869a88a22708bab80d45dd739cbbb8ed1205dac4`.

## Actual reading

I reopened and read every French and corresponding English line of 119/156,159,160, including all TikZ and diagram source. I visually inspected the complete rendered leaves. The square-torsor part of156 is shared with005, while the smaller-set and orientation programme on160 is shared with004 and the orientation sections. These boundaries are respected below.

Only after those primary pages, I read the supplied finite-geometry research notes N43–N56, including the complete N47–N54 sequence underlying both cited own results. N48 and the refinement N51R are already in that supplied dossier; the book correctly attributes them rather than claiming them as new results of this run.

I read Dolgachev2012 §§3.1.3–3.1.4, pp.119–122, including the full written proof of Theorem3.1.7. I read Artebani–Dolgachev2009 from the introduction through §§2–3 and §4 through Proposition4.1 and Remark4.3, pp.1–11. This includes the full Hesse normal-form argument, base-point/flex construction, four singular triangles, blow-up fibration, Hessian and Cayleyan discussion, and the generator/kernel/stabilizer proof of the Hessian group. Figure1 on printed p.2 was rendered and personally inspected. No claim is made here to have read the later K3/reflection-invariant developments in that paper.

The excluded Bassa–Kisisel2002.02660v2 FIELD row was read as a scope record. Root and read_quadratic performed its primary proof audit. This auditor checks the exclusion's implementation:006 makes no four-net classification or uniqueness claim and imports no result or proof from that preprint. I do not claim an additional independent proof audit of its Lemma6, and the recorded objection is not a claimed counterexample to the classification theorem.

## Per-row audit

| Record | Assigned row | Audit |
|---|---|---|
| READING |119/156|The four three-point direction quotients and all six pairwise projections are made explicit in the formula for D(a,b). The groups24,72,144,432 are attached to their actual acted-on sets. The three square stabilizers are constructed, but are not silently equated with the undefined G-alpha structures or the uncertain source order statement. The square-torsor normalization remains005's separately stated open reconstruction.|
| READING |119/159|Both incidence descriptions are fully derived. Distinctness of blocks is added explicitly; the pair count, parallelism and unique coordinate plane are proved. The missing transversal hypothesis is isolated by the18-block example. Both thirteen-point completions are given, with an explicit dual coordinate map and every join/meet case.|
| READING |119/160|The exact direction extension, equal-parity kernel and its nonsplitting are proved with actual matrices and affine lifts. The prime on the product of symmetric groups is correctly read as the explicitly displayed equal-sign condition. Earlier small-set and orientation material is already allocated elsewhere and is not claimed as new content of006.|
| IDEAS |I119-nine-point-plane|All twelve affine lines and four parallel classes are listed parametrically; the eight neighbors of(1,2) form a complete worked local example. The dual reconstruction and eighteen-block failure establish exactly which conditions are sufficient.|
| IDEAS |I119-thirteen-point-completion|The ordinary completion adds four direction points; the dual completion adds one point to twelve line-objects. Both yield13points/13lines and the distinction is explained before the affine group calculation.|
| RESULTS_CITED |119-N48|The complete statement is retained: the specific AGL2(F3) direction-action extension does not split. The proof checks every possible affine lift of a double transposition via linear part±J, square−I and vanishing geometric sum. Its54lifts are independently enumerated. No arbitrary-field generalization is asserted.|
| RESULTS_CITED |119-N51R|The full positive refinement and its negative comparison are stated together. Projection to two classes uses transversality explicitly; the point multiplicity and pairwise single-intersection conclusions follow by counting. The complete eighteen-block construction proves failure after removing the needed hypothesis. The supplied-dossier provenance is explicit.|
| LITERATURE |Dolgachev2012|The Hesse pencil, four triangles and group216 have exact theorem/page locators. The chapter supplies its own coherent generator and upper-bound proof, avoiding apparent transcription slips in the retained book text.|
| LITERATURE |ArtebaniDolgachev2009|The actual primary §§2–4 support the flex incidence, elliptic-fibration realization, projective group and its index-two relation to the abstract affine group. The chosen generators and coordinate convention have all been independently checked.|
| FIELD, excluded |arXiv:2002.02660v2|The row is implemented as exclusion from the proof, not a positive classification claim and not a refutation. The chapter's explicit limitation to this classical realization is accurate. The separate new-finding record retains the bounded proof issue; it is not promoted into006.|

The retained passage id `nine-point-axioms` resolves to the primary candidate119/159, lines10–35, which contains the exact competing incidence conditions and disputed final implication.

## Independent exact certificate

`checks/audit_006_nine_points.py` is an independently authored certificate; it imports none of the writer's calculations. Its saved JSON result is PASS.

For the affine model it constructs all twelve lines and verifies all36 unique point-pairs and all four lines through each point. It checks every displayed neighbor pair for(1,2). It constructs all nine transversal blocks, all six bijective two-class projections, their incidence multiplicities and all pairwise intersections. Separately it constructs all eighteen nontransversal blocks and checks the unique-containment condition for every cross-class pair; every such block has class-intersection sizes3,1,0,0.

For the completion it enumerates all thirteen projective points and thirteen four-point lines overF3. All78joins and78meets are unique. The displayed dual coordinate map sends the twelve affine lines to all projective points except[0:0:1], and each D(a,b) is exactly the dual line aA+bB+C=0.

For the finite groups it enumerates the48invertible linear matrices and432affine permutations. Their direction image has24elements and their kernel18. Every one of the54affine lifts of the three double transpositions has order4. Each of the three square stabilizers has144elements and the same translation subgroup of order9; its eight elements of order3 are exactly the nonidentity translations. The normality already stated in the proof makes that Sylow subgroup unique.

For the complex realization the script uses exact arithmetic in Q(epsilon), with epsilon squared plus epsilon plus one equal to zero. It constructs the nine printed base points and all twelve component lines, verifies the four triangles and every point-line incidence, and identifies the resulting triples with the affine lines using translation coordinates. The four displayed projective matrices induce groupsN,H,G of orders9,24,216. Both conjugation formulas and the formula for f squared pass. Every induced linear action has determinant1 overF3. The pencil action has twelve elements and an eighteen-element kernel, and q,f have respectively three-cycle and double-transposition types on the four singular members.

The evaluation of the ten cubic monomials at the nine exact base points has rank8, proving that the vanishing cubic space is exactly the span of S and P. Symbolic polynomial checks verify all three finite triangle factorizations, the full Hessian determinant, its restriction to the cubic, the two corrected fiber maps and the equianharmonic cross-ratio equation. These are identities rather than floating-point samples.

## Required correction and closure

The original parameter sentence assigned q the map t→epsilon-squared times t. For the displayed point transformation q(x,y,z)=(x,epsilon y,epsilon z), this is the pullback convention for equations, whereas the induced map on fibers is C(t)→C(epsilon t). Root now states the fiber maps explicitly and explains that S is fixed while P is multiplied by epsilon-squared. I reread the correction and verified the identities

- F(epsilon t)(qv)=F(t)(v);
- (t−1)S(fv)−3(t+2)P(fv)=−9F(t)(v).

The second includes the limiting action on the singular values. No change to the group-order argument was needed. There is no remaining mathematical revision request.

## Expert and newcomer readings

Expert reading: every finite incidence implication uses its actual hypotheses. The projective and dual completions do not interchange deletion of a point with deletion of a line. The direction kernel is neither the commutator subgroup nor a split extension. The finite affine geometry and its complex embedding have different symmetry groups, and the proof computes both. The pencil parameter now follows the same covariant convention as the displayed point maps. The generic elliptic-curve automorphism input in the upper bound is classical and properly confined to a generic smooth member overC. The manuscript's undeclared extra subgroup construction remains open with its missing maps specified.

Newcomer reading: the chapter starts from a direct36-pair count and builds the geometry before introducing group names. The explicit four lines through a point and the D(a,b) example explain the two descriptions. The eighteen-block example makes the missing hypothesis visible rather than merely warning that it is necessary. The two completions have separate coordinate descriptions. The Hesse calculation then provides an algebraic-geometric example with actual points, factorizations, a Hessian and projective generators, while explaining why abstract parallelism is different from projective-line intersection.

Layout and clean prose: all seven final PDF pages were inspected after the parameter correction. Displays, tables, proof ends and the two propositions are unclipped and legible. No missing glyph or overfull box occurs. The one-unit wrapper's temporary bibliography and unresolved references to other sections remain global assembly obligations. The unchanged ten-word scan is zero; the frozen hash above matches its recorded output.

