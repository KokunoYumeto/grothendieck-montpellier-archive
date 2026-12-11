# Notation and exact scope

This register is cumulative. It maps the printed flags and triangulated-surface chapters. Later working packets retain their own notation until their chapter comparisons.

| Source notation | Printed notation | Exact identification |
|---|---|---|
| Cartographic group on the rank changes in the flags papers | \(G_n\) | Generators \(\sigma_0,\ldots,\sigma_n\), involutions commuting at distance at least two; no unlisted Coxeter relation is imposed. |
| Full flags, sometimes written \(E_n^\circ\) in cote 76 | \(E_n(X)\) | Flags record occurrences in normalized boundary balls. A repeated geometric incidence gives distinct elements. |
| Higher-generator orbit set in the source recognition theorem | \(F_i=F/H_i\) | \(H_i=\langle\sigma_{i+1},\ldots,\sigma_n\rangle\); the slash denotes an orbit set and carries no normal-subgroup assertion. |
| Lower internal generators | \(L_i\) | \(L_i=\langle\sigma_0,\ldots,\sigma_{i-1}\rangle\). Its action descends to \(F_i\) by distant commutation. |
| Voevodsky's orbit chamber; Vince's colored graph realization | \(K_d(Q)\) | The identity on chamber labels and barycentric coordinates identifies the quotients, since a path on a set of colors is a word in those generators. |
| Source normalized cell boundary | \(B(i,O)=K_{i-1}(O)\) | Here \(O\) is an \(L_i\)-orbit in \(F_i\); individual faces retain their identities under subdivision. |
| Source restriction between partial flags | \(q_{i,O,j}\) | The quotient map induced from \(F\), on \(O/\langle\sigma_{j+1},\ldots,\sigma_{i-1}\rangle\). |
| Source sphere, orthogonality and manifold conditions | (S), (R), (M) | Exact formulas and domains are in `thm:flags-recognition`; the adjacent form of (R) is proved equivalent in `prop:flags-orthogonality`. |
| Source admissible map | \(f:X\to Y\) | Finite continuous map preserving every inverse-image skeleton and covering each open stratum; open-cell restrictions are homeomorphisms. |
| Corrected full-flag morphism | Restricted admissible map | A local homeomorphism on \(X\setminus X_{n-2}\), with the corresponding restricted isotopies. |
| Earlier suspension lemma | \(L=P*\{a_-,a_+\}\) | Ordinary simplicial suspension of a connected closed triangulated topological manifold; no PL strengthening in `lem:flags-suspension`. |

All three uses of a letter for a group, an orbit set and a space are distinguished by their displayed definitions. Source labels and printed labels are joined in `records/flags_admission_candidates.tsv`; final placements are recorded in the master inventory only after admission. The general notation map remains unfinished for the unadmitted corpus.

## Simultaneous triangulations

| Source notation | Printed notation | Exact identification |
|---|---|---|
| Primitive projective columns modulo \(n\) | \(P_n\) | Unimodular columns modulo the one simultaneous sign \(v\sim-v\). The determinant sequence and the central-sign quotient are proved in the chapter. |
| The earlier modulus-five affine example | \(S_5=(\mathbb Z/5)^2\times P_{12}\) | The coefficient-ring map intertwines each displayed generator, then carries edge orbits and graph triangles to the printed edges and faces. |
| Babei–Fiori–Franc multiplication subgroup | \(\Gamma'(m)\) | The preimage of \(m\Gamma'_{\mathrm{ab}}\) in the free rank-two group \(\Gamma'\); the affine map identifies its abelianization with \(\mathbb Z^2\). |
| Independent reconstruction character | \(\psi\) in the chapter | \(\psi=-\chi\) in \(\mathbb Z/6\), and the accompanying rotation is inverted, giving exactly the same affine action. |
| Hua's vertex cosets | The vertex set \(S\) | \(gU_0\mapsto gp_0\) carries the coset arc \((gU_0,g\sigma U_0)\) to \((gp_0,gq_0)\). The induced open-star graph equals the simplicial link under the stated triangle condition. |
| Endpoint twist | \(E_\eta(p,q)\iff E(p,\eta^{-1}q)\) | The inverse convention is kept throughout. The directed-edge bijection is \((p,q)\mapsto(p,\eta q)\). |
| Equilateral plane lattice in Datta–Gupta | \((\mathbb Z/m)^2\) torus | \((u,v)\mapsto(u-v/2,\sqrt3v/2)\) carries the six step vectors to unit directions and the period subgroup to the geometric period lattice. |
| Genus-fourteen catalogue counts | The marked \(\mathrm{PSL}_2(\mathbb F_{13})\) surface | The table comparison records the common counts. The displayed matrices and their exact coset certificate specify the actual marking used for the displacement proof. |
