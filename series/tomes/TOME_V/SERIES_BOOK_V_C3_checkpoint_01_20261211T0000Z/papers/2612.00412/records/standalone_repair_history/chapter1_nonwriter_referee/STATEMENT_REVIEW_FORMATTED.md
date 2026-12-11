# Statement-by-statement nonwriter review

Canonical formatted record. All 69 printed statements are covered. These are proof-exposed referee checks, not statement-only re-proofs. Known imported theorems are marked by the actual source-reading scope in each row. The surrounding definitions, unnumbered arguments and all 18 chapter inputs were also read.

## Proposition 1.1.1 [prop:internal-colimit-descent]

Checked the Cartesian-family/colimit equivalence \(\mathcal E_{/A}\simeq\lim\mathcal E_{/U}\) and the identification \(R=a^*\). Full faithfulness forces the counit on the terminal object to identify \(a:A\to1\). This uses the full indexing category and its arrows.

## Lemma 1.2.1 [agdesc:stalk]

Checked \(x^*\operatorname{colim}h_U=\operatorname{colim}x^*h_U\) and the nerve of the category of elements \(\mathcal C_x\). HA A.3.9 supplies the precise stalk comparison; HTT truncation compatibility is used at the stated levels.

## Theorem 1.2.2 [agdesc:finite]

Checked both directions and the one-degree difference: full faithfulness tests \(\tau_{\le n}K_x\), essential surjectivity tests \(\tau_{\le n+1}K_x\). The pulled-back based-path family supplies the obstruction, including the \(n=0\) endpoint case. The classification space of \(n\text{-truncated}\) objects is \((n+1)\text{-truncated}\).

## Theorem 1.3.1 [agdesc:hypercomplete]

Checked the same augmentation after hypercompletion and the conservativity of pointwise tests there. The proof does not infer ordinary unbounded equivalence merely from stalks.

## Corollary 1.4.1 [agdesc:intersections]

Checked cellular approximation of a sphere map first, then relative approximation of its nullhomotopy; the displayed intersection bounds are \(n+2\) for full faithfulness and \(n+3\) for equivalence.

## Example 1.4.2 [agdesc:sharp-object]

Checked the boundary-sphere membership nerves and the based-path pullback. A section would nullhomotope the specified nonzero sphere class, so the essential-surjectivity bound is attained.

## Theorem 1.6.1 [thm:membership-not-descent]

Checked the countable cylinder basis, cofiltered \(\mathcal C_x\), explicit deformation of its complement to an omitted-endpoint face, compact-support vanishing, and the actual map \(\operatorname{Map}(1,F)=F(Q)=\mathbf F_2\longrightarrow\lim F(U)=*\). \(F(U)=*\) is never substituted for \(F|_U=1\).

## Corollary 1.6.2 [cor:identical-membership-diagrams]

Checked the continuous identity \(Q_{\mathrm{discrete}}\to Q\), preservation of the exact indexed opens and arrows, the stalkwise \(\text{comparison of }a\), and the commuting inverse-image square. This gives an actual comparison relating the two outcomes.

## Proposition 1.8.1 [prop-ordinary-bicategorical-comparison]

Checked the object-classifier test on objects and noninvertible natural transformations; Johnstone Example 4.37(iv) pp.117–118 is the exact additional locator. Diaconescu identifies the required flat functors. Both geometric-morphism directions and the variance of inverse image are accounted for.

## Proposition 1.14.1 [prop-synchronized-tubes]

Checked locally finite closed-family shrinking, the synchronized Čech terms through degree two, and the common stage for finitely many objects/arrows/coherences. DDS Theorem 3.2 applies to finite bilimits; the \(\mathrm{degree}\le2\) indexing category has 31 arrows.

## Proposition 1.14.2 [prop-tube-collapse]

Checked the regular Hausdorff closed-neighborhood cofinality and the limiting open topoi. The inverse-image maps in the punctured degeneration are the printed open/closed restrictions.

## Proposition 1.14.3 [prop-tube-basechange]

Checked necessity and sufficiency of the closure condition on \(f(F)\), for every closed \(F\) disjoint from the inverse-image closed set. The \((0,1]\to[0,1]\) inclusion computes the stated failure, and closed maps satisfy the condition.

## Proposition 1.15.1 [prop-closed-reconstruction]

Checked the quotient topology, least-index partition, reflection of the order, and pullback/meet condition, including the empty bottom. Finite simple zigzags and closed transports prove injectivity without suppressing identifications.

## Example 1.15.2 [ex:closed-zigzag]

Checked the seven-index cycle example and the monodromy transposition; the failed pullback map is explicitly a \(\{*\}\to\{1,2,3\}\).

## Proposition 1.16.1 [ex-tube-parallel-rotations]

Checked the marked-chain application of Hardt triviality and the explicit parallel identity/rotation maps. Finite-order invariants obstruct the requested simultaneous trivialization on every parameter interval.

## Proposition 1.17.1 [prop-normal-map]

Checked the Sierpiński-valued normal-map data and the identity/constant attaching maps. Restriction along the smaller normal map has image cardinality 2 versus 1 on every shrinking. The claim answers the exact Hua question after Counterexample 74.3.

## Example 1.17.2 [ex:successor-sheaf-obstruction]

Checked Hua’s seven pieces, the opposite-axis attachments, and the forced contradictory values around the origin. The source and correction are explicitly credited to Hua as sole contributor.

## Proposition 1.18.2 [prop-uniform-tube]

Checked the recollement triple and the comparison \(\eta\); full faithfulness is tested on all attaching Hom sets, and essential surjectivity requires the stated lower restriction equivalence.

## Theorem 1.18.3 [thm:independent-uniform-tube-criterion]

Checked the bifunctor construction and transport along both base isomorphisms. The terminal upper object detects lower equivalence. The two-isomorphic-object control demonstrates why literal strict fibers cannot replace transported fibers; the empty-label control is retained.

## Proposition 1.19.1 [prop:independent-finite-fibre-comparison]

Checked representatives and equality witnesses via one finite intersection, including \(E=\varnothing\). This is the exact finite-product application of Stacks Tag 002W.

## Lemma 1.19.2 [lem:independent-earring-endpoints]

Checked circle intersections, the distance \(2|\sin(\theta/2)|/k\), the equality case \(k=2m\) for an open ball, and the clopen punctured components. Restriction is the inclusion \(S_m\to S_{m+1}\).

## Proposition 1.19.3 [prop:independent-earring-comparison]

Checked the union of actual inclusions \(S_m^E\), injectivity, and the exact finite-union criterion for unequal endpoint indices. The family \(b_n\) has index \(n+1\) and fails at circle \(2m+1\) on \(V_m\).

## Proposition 1.19.4 [prop:independent-earring-sheaf]

Checked the sheaf axiom on covers meeting \(y\), the stalk \(\mathbf N\), the two stratum restrictions, and \(F(V_m)=\{0,\ldots,2m-1\}\). Any locally constant source trivializes on a smaller neighborhood and would put \(b\) in \(\operatorname{im}\Theta_{\mathbf N}\). Bunge–Funk comparison supplied separately by an explicit sheaf morphism.

## Proposition 1.19.5 [prop:fixed-tube-comparison]

Checked the actual \(\kappa:p^*L|_{N^\times}\to i^{-1}j_*L\) comparison, its effect on every Hom set, and the Yoneda equivalence test. The compact cone-bundle case uses the stated compactness and product neighborhoods.

## Proposition 1.19.6 [prop:tube-effective-kernel]

Checked the homotopy exact-sequence map \(\partial\), \(J=\ker(\pi_1K\to\pi_1P)=\operatorname{im}\partial\), and \(\operatorname{Hom}_Q(E,L^J)\). The Hopf example computes \(J=\mathbf Z\) and effective quotient zero.

## Example 1.19.7 [ex:cantor-stalk-family]

Checked the stalk family of rank two at one point and rank one elsewhere and the obstruction to local constancy. The source hypotheses for the covering classification are explicitly preserved.

## Proposition 1.20.1 [prop-tame-germ]

Checked continuous path-shortening using a subordinate partition of unity, the endpoint-fixed formula, the inverse pro-maps over the stratum, and the pushout comparison through the stated open-cover homotopy-colimit theorem. Overlaps are included.

## Proposition 1.21.1 [prop-recursive-exits]

Checked the precise compatible proper cone-collar presentation and the directed-cylinder pushout. Volpe’s open gluing and Lurie’s cone theorem supply the actual exit-category comparison.

## Proposition 1.21.3 [prop-exit-flags]

Checked the source left fibration/representable outgoing-arrow construction, composition for flags, and the collage universal property including natural transformations.

## Lemma 1.21.4 [lem:formal-exodromy-truncation]

Checked that the assumed exodromy equivalence is stalk compatible, so objectwise truncation corresponds to truncation of stalks. The factorization through \(h_{n+1}\) uses the actual HTT universal mapping property. Page repair: 5.5.6.16 p.496; 5.5.6.28 p.500.

## Corollary 1.21.5 [cor-truncated-exits]

Checked separately the exact Lurie paracompact/conical/ascending-chain hypotheses, the Porta–Teyssier hyperconstructible coefficient hypotheses, and Treumann’s groupoid-valued restriction via the nerve. No raw identification of different exit constructions is asserted.

## Theorem 1.25.1 [graphv:classification]

Checked the full all-genus proof: rooted compatible clusters for genus zero; complete small positive tables; explicit incomparable coarsest common refinements and propagation for every negative family. Independently reran a direct adjacency/weights/labels enumeration in ten small cases; exact counts are in finite_graph_results.json.

## Corollary 1.25.2 [graphv:closures]

Checked the contraction-order convention \(H\le G\ \Longleftrightarrow\ H\to G\), the opposite-order comparison to Jansen, and the map extending edge lengths by zero. The assertion is explicitly about underlying closed subsets.

## Example 1.21.6 [ex-sphere-exits]

Checked the two-stratum \(S^2\) category, its \(h_1/h_2\) behavior, groupoid completion, and the annulus Mayer–Vietoris boundary for \(A\text{-gerbes}\). Hua’s three-piece sphere description is stated at its own scope.

## Proposition 1.24.1 [tetikv:empty]

Checked all linked-space axioms, empty fibration/cofibration, and exact three source versus four target endomorphisms. The swap is missed. The explicit localization expression \(u\tau u^{-1}\) explains the missing map without claiming a full localization theorem.

## Proposition 1.24.2 [tetikv:nonempty]

Checked the nonempty span \(\{*\}\to\{*\}\amalg\{b,c\}\), its seven source transformations and twelve target functors, and the missing collapse. Read Tetik Lemma 6.23 proof and identified the unjustified restriction \(F|_N:N\to N^{\prime}\) for the displayed source/target.

## Theorem 1.23.1 [known:hpt-coarsening]

Checked the imported statement and exact hyperconstructible localization \(W\), with inverse-image functor along the coarsening. Imported theorem; its full technical proof is not re-certified here.

## Theorem 1.23.2 [known:hpt-subanalytic]

Checked the imported triangulation/refinement statement and read the proof of Theorem 5.3.9. The stated full subcategory and coarsening map are retained.

## Theorem 1.23.3 [known:tetik-object]

Checked the exact object-level assertion and elongation-collapse map, with the later mapping counterexamples keeping its scope explicit. The entire proof of Tetik Theorem 5.1 is not separately re-proved by this reviewer.

## Theorem 1.23.4 [known:waas-comparison]

Checked the adjoints \(|LK|_s\text{ and }U\operatorname{Sing}_s\), their model/semimodel hypotheses and the precise refined categorical equivalence. Read Theorem 4.4.4 and its printed proof.

## Theorem 1.23.5 [known:fourel-comparison]

Checked the imported main theorem statement and closed Morse–Smale/adapted Euclidean-gradient hypotheses. The chapter’s map is \(\mathrm{flow}\to\mathrm{exit}\) over the poset. The full long source proof is not certified by this reviewer.

## Proposition 1.9.1 [prop:all-finite-comparisons]

Checked the doubled-cone diagonal argument, including the empty diagram, and the extension of the lex functor to the \(1\text{-localic}\) infinity-topos. Hua §74 p.375 explicitly states the relevant all-finite comparison and is credited.

## Example 1.9.2 [ex:orbit-finite-comparisons]

Checked orbit representatives for the three tests and the regular \(C_2\)-action equalizer \(\varnothing\to *\). The associated classifying shape \(BC_2\) and its augmentation are explicit.

## Proposition 1.9.3 [prop:shape-test]

Checked the slice constant-object formula, the actual comparison on each target \(K\), and pro-Yoneda. The constant coefficient object is the one specified in the theorem.

## Proposition 1.9.4 [prop:local-filling-subdivision]

Checked the transition by \(\operatorname{Sd}^r\lambda\), finite cotensor limits, \(\operatorname{Ex}^{\infty}\) and all boundary-lifting degrees. DHI/Jardine/Goerss–Jardine supply the exact local weak-equivalence criterion, and HTT identifies its localization with hypercompletion.

## Proposition 1.9.5 [prop:shape-colimit]

Checked the local-system-topos adjunction on mapping spaces and the actual colimit cocone. HTT Remark 7.1.6.15, not a proposition, is the source.

## Example 1.9.6 [ex:ordinary-pushout-shape]

Checked ordinary \(\mathbf{Set}\leftarrow G\mathbf{Set}\to\mathbf{Set}\) pushout by full geometric-morphism hom categories. The actual shape comparison \(\Sigma BC_2\to *\) has \(H_2=C_2\), using the displayed two-cone Mayer–Vietoris computation.

## Example 1.22.1 [ex:punctured-plane-gluing]

Checked both inverse functors between recollement triples \((E,M,a:E\to M^{\mathbf Z})\) and constructible sheaves. Volpe’s exit example gives \((B\mathbf Z)^{\triangleleft}\), contractible completion, and the explicit non-gerbe discrete stack. Exact primary locators: Example 2.6 p.9; Example 3.20 and Remark 3.21 p.21 in v2.

## Lemma 1.21.2 [lem:graded-complete-nerve]

Checked the source fibrations giving derived Segal products and strict grading excluding invertible nonidentity arrows; a Reedy replacement supplies the complete presentation. The identity-only circle has the explicitly failed raw diagonal fibration.

## Corollary 1.20.3 [cor:finite-band-paths]

Checked Quinn’s pure closed union, the finite poset band \(J\prec L\), cofinality of tuple neighborhoods, and the full-path overlap case. Read Quinn Proposition 3.2 proof pp.471–472.

## Proposition 1.18.1 [prop:closed-open-gluing]

Checked both recollement functors and the pullback construction recovering the sheaf, including morphisms. Exact known theorem credited to Johnstone and Lurie.

## Proposition 1.10.1 [prop:b5-forest]

Checked the common-predecessor/composing-cospans argument on representative zigzags, then leaf induction for every oriented finite forest. The empty forest is explicitly included.

## Lemma 1.10.2 [lem:b5-symmetric-cofinality]

Checked the exact comma category and the two natural transformations obtained by prepending a fixed coordinate. Joyal’s cofinality theorem applies in the stated direction.

## Proposition 1.10.3 [prop:b5-symmetric-group]

Checked \(U(S)=G^S/G\), all forest comparisons, the failed equalizer, and the homogeneous-bar identification. The affine realization contracts to uniform mass; the actual \(BG\to *\) map has kernel \(G\) on \(\pi_1\).

## Proposition 1.10.4 [prop:b5-symmetric-flat]

Checked singleton evaluation, finite powers and inverse functors on every natural transformation. This is known via Hora’s inhabited-object classifier; the stated proof gives the full translation.

## Proposition 1.10.5 [prop:b5-ordinary-flat]

Checked the filtered-colimit finite-order construction, converse by finite suborders, and natural transformations as monotone maps. This is known via Beke’s cosimplicial classifying topos; the exact nerve/Diaconescu correspondence is supplied.

## Proposition 1.10.6 [prop:b5-matching]

Checked representable boundary matching isomorphisms at ordinary \(n\ge2\) and symmetric \(n\ge1\), the explicit low-degree tests, and the cited hypercover realization map.

## Proposition 1.10.7 [prop:b5-flat-hypercover]

Checked the Cech two-point cospan obstruction, \(\Delta^1\) missing decreasing edge, symmetric powers, and \(\operatorname{Cont}(\Delta^S,\mathbf R)\). The last boundary extends radially, while the printed fold function takes incompatible values \(\pm1/4\) at identified points in every cocone.

## Example 1.10.8 [ex:b5-independent-matching]

Checked degree zero and one examples and the cocycle examples in every higher degree. The boundary rank and normalized Moore calculation detect precisely the stated matching failure.

## Proposition 1.10.9 [prop:b5-artin-mazur]

Checked the functorial ordinary pro-homotopy mapping test and the homotopy-limit-before-components requirement. Read BHH 6.0.4 and BS 8.4/8.5 proof and scope; the published Artin–Mazur identification is imported.

## Example 1.10.10 [ex:b5-component-loss]

Checked \(S^2\to\pi_0(S^2)=*\) and the induced \(*\to\mathbf Z\) test on \(K(\mathbf Z,2)\), together with the general adjunction-unit span. The image is the zero class, so the failure is an actual specified morphism.

## Proposition 1.11.1 [prop:b6-all-degree-countermodel]

Checked the all-arity model with every permutation acting identically and the real inclusion/merge maps. All six families hold; the two displayed words evaluate to the same constant function in Fin but to identity versus constant in the model.

## Lemma 1.12.1 [lem:b6-permutation-normal-forms]

Checked the index shift to Grandis’s Moore presentation, equation (10), p.247. Known source, not an independent discovery claim.

## Theorem 1.12.2 [thm:b6-elementary-presentation]

Checked every arity and mixed branch against Grandis and the sorted-fiber normal forms. The positive-cardinal restriction is exactly Grandis §5 p.250. Antokoletz gives the explicit alternative generator system recorded separately.

## Theorem 1.12.3 [thm:b6-old-generator-isomorphism]

Checked \(\alpha/\beta/\gamma\) substitutions, their preservation of relations and inverse action on generators. This is the archival translation of the known complete presentation, not a new presentation of Fin claimed without source.

## Theorem 1.13.1 [thm:b6-low-degree-presentation]

Checked terminating peak reductions through \(E_2\) then \(E_0\), the nine normal-form families and all 56 distinct coordinate maps. The hom-set counts are \((1,1,1);\ (2,4,8);\ (3,9,27)\).

## Proposition 1.13.2 [prop:b6-final-sigma-three]

Checked the alternative final-subscript relation forces \(p=ps\) and the supplied model with exactly three endomorphisms of \(E_1\). Both mathematical alternatives are proved; the native final glyph remains explicitly ambiguous.

## Proposition 1.13.3 [prop:b6-earlier-151-003]

Checked the earlier relation forces \(E_0\cong E_1\) and the resulting isomorphism-class obstruction. Native crops distinguish the earlier and revised middle subscripts; source reading and mathematical consequences are separately recorded.

## Example 1.20.2 [ex:quinn-no-conical-collar]

Checked the new numbered wrapper and complete retained proof: shrinking-arm metric, compactness, radial forward tameness, closed skeletons and constant-parameter Hurewicz lift. The positive-radius interval and endpoint-sequence arguments rule out the exact cone/mapping-cylinder neighborhood maps. Known Quinn example §2.1 p.452.
