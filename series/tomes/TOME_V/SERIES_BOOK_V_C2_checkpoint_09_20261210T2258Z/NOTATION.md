# Chapter 2 admitted

The whole Chapter 2 was admitted at 2026-12-10T20:06:49.616434+00:00. Its decision, exact proof/source scope, nine gates, final PDFs and independent-check histories are bound in records/CHAPTER_02_ADMISSION.json. Earlier candidate notices retain their pre-decision meaning.

# Notation

In the descent chapter, \(X\) is a topological space, \(C\) a small category, and \(U:C\to\operatorname{Open}(X)\) a diagram retaining every arrow of \(C\). The sheaf represented by an open \(V\) is \(h_V\). Its colimit is \(A_U\), with augmentation \(a_U:A_U\to1\). In the finite-truncation proof the same construction is denoted \(T\) to keep mapping objects distinct.

The full membership category at \(x\) is \(C_x\), and its classifying space is \(K_x=|N(C_x)|\). The symbol \(\mathcal S_{\leq n}\) denotes spaces truncated in degree \(n\). Connectivity conditions are stated using \(\tau_{\leq n}K_x\), fixing the degree convention explicitly.

The counterexample uses \(I=[0,1]\), \(Q=I^{\mathbb N}\), and \(k=\mathbb F_2\). The symbols \(R\Gamma_c\) and \(D(k)\) denote compact-support derived sections and the derived category of \(k\)-modules. The coefficient module \(k[-1]\) has cohomology in degree one.


For the closed family, \(I_x=\{i:x\in X_i\}\), \(R_i=\bigcup_{i\nleq j}X_j\), and \(W_i=N_i\setminus R_i\). These are the definitions and open representatives in `chapters/01c_synchronized_tubes.tex`, at `prop-synchronized-tubes`. Neighborhood systems use shrinking maps and retain the specified index order. In `chapters/01f_uniform_criterion.tex`, the restriction functors are \(r:\mathcal T\to\operatorname{Loc}(Y)\), \(s:\mathcal T\to\mathcal T^*\), and \(t:\operatorname{Loc}(U)\to\mathcal T^*\). The attaching-map comparison is
\[
\eta_{B,L}:\operatorname{Hom}_{\mathcal T^*}(sB,tL)\longrightarrow
\operatorname{Hom}_Y(rB,i^{-1}j_*L).
\]
Its map is the adjunction unit followed by the punctured representative, as written immediately before `prop-uniform-tube`.

For stable graphs, \(H\leq G\) in \(P_{g,m}\) means that there is a contraction \(H\to G\), retaining the labeled legs and vertex weights. A lower bound is a common refinement. The opposite convention \(H\leq_cG\iff G\to H\) defines \(P^c_{g,m}\), and the identity on graph classes is the displayed order isomorphism
\[
\iota:P_{g,m}\xrightarrow{\cong}(P^c_{g,m})^{\mathrm{op}}.
\]
Its inverse is the same identity on classes. Consequently a meet in \(P_{g,m}\) is the same graph as a join in \(P^c_{g,m}\), with each order inequality given by the stated contraction. These are `graphv:order` and `graphv:order-reversal` in `chapters/01i_stable_graphs.tex`.


## Chapter 2 — scoped notation and source correspondence

Every symbol below has its displayed local scope; reuse of a letter in another section does not identify its objects. The complete numbered-statement and source-parent map is `CHAPTER2_STATEMENT_LABEL_MAP.tsv`. The complete literal label index, including equations and intermediate proof labels, is `CHAPTER2_ALL_LABELS.tsv`. The formula-occurrence concordance supplies the exact source text and location of the inline/display notation in all 13 inputs; it is an index of occurrences, not an assertion that two identically spelled local variables represent the same object.

### Ordered reconstruction — `02_ordered_reconstruction.tex`

\(P\) is the Hausdorff object space; \(R\subset P\times P\) is its closed partial-order relation. The two maps are \(s(x,y)=x\), \(b(x,y)=y\), and the diagonal is \(\delta(x)=(x,x)\). Thus \(x<y\) means \((x,y)\in R\) and \(x\ne y\). Path components and connected components are the actual quotients used in their respective comparison maps, and no equality between them is made by notation. Their quotient relation is induced by representatives joined by the stated source lifts. The target-map closed-image criterion retains the relative closure in its actual domain. [Printed setting before `lem:oc-diagonal-fibres`; the statements and proof equations are indexed in the companion label map.]

### Coherent assembly — `02a_coherent_assembly.tex`

\(P\) here is the indexing poset, regarded through its nerve. \(\operatorname{sd}(P)\) is the poset of nonempty finite strict chains, ordered by inclusion. \(\mathcal S\) denotes spaces, \(\mathcal E=\operatorname{Exit}(X)=\operatorname{Sing}_P(X)\), and \(\mathcal C^{\mathrm{gpd}}\) is localization at all arrows. For \(\sigma=(p_0<\cdots<p_m)\),
\[
D(\sigma)=\operatorname{Fun}_{/P}([m],\mathcal E),\qquad
G_\sigma=\Pi_1D(\sigma),\qquad BG_\sigma=|NG_\sigma|.
\]
The diagram is contravariant under subchain restriction. The augmentation \(a_{\mathcal E}\) is the actual cocone to \(\mathcal E^{\mathrm{gpd}}\). Weak-chain terms are \(D_\alpha\), and the complete Segal terms are \(W_n=\operatorname{Fun}([n],\mathcal E)^\simeq\). The spatial colimit in \(\mathcal S\) retains the stated coherences; the ordinary groupoid comparison is a separately displayed map. [`bv:assembly:flag-space`, `bv:assembly:augmentation`, `bv:assembly:weak-chain-decomposition`.]

### Neighborhood germs and bands — `02b_neighborhood_germs.tex`

\(I\) is a finite poset and \(S_i\) are its nonempty locally closed original strata. The printed lower-incidence condition is \(\overline{S_i}\subset\bigcup_{k\le i}S_k\); lower unions are closed. It does not silently impose an all-or-nothing frontier condition. Ordinary holinks have compact-open topology:
\[
\operatorname{holink}(A,B)=\{\gamma\in C([0,1],A):\gamma(0)\in B,\ \gamma(t)\notin B\ (t>0)\}.
\]
\(O_i=X\setminus\bigcup_{k<i}S_k\). The cofiltered index \(\Lambda\) consists of tuples of neighborhoods \(U_i\subset O_i\) of \(S_i\), with arrow \(\mathbf U'\to\mathbf U\) for coordinatewise inclusion \(U_i'\subset U_i\). The prospaces are
\[
V_i=\{\operatorname{Sing}U_i\}_\Lambda,\quad
V_d=\{\operatorname{Sing}(\bigcap_{i\in d}U_i)\}_\Lambda,\quad
V_A^\cup=\{\operatorname{Sing}(\bigcup_{a\in A}U_a)\}_\Lambda.
\]
For convex \(A\), \(B_A=(\downarrow A)\setminus A\), \(X_A=\bigcup_{a\in A}S_a\), and \(O_A=X\setminus X_{B_A}\). Traces on a retained union are taken at every representative. The trajectory-control set is \(\mathcal C_h(G)=\{x:h(x,[0,1])\subset G\}\). The fixed deformation uses time zero for inclusion and time one for retraction; the comparison to Quinn's reverse convention is \(t\mapsto1-t\). The historical label `bv:c4:quinn` names the explicitly refuted component-union assertion; the positive result is `bv:c4:whole-strata`. [`bv:c4:frontier` through `bv:c4:control`.]

### Selected collars — `02c_controlled_collars.tex`

\(\Sigma_i\) are the resolved objects, \(\Sigma_{ij}\subset\Sigma_j\) the incoming faces, and \(s_{ij}:\Sigma_{ij}\to\Sigma_i\) their sources. For \(k<i<j\),
\[
\Sigma_{kij}=\Sigma_{kj}\cap\Sigma_{ij}=s_{ij}^{-1}(\Sigma_{ki}),\qquad
s_{kj}=s_{ki}s_{ij}\quad\text{on }\Sigma_{kij}.
\]
The selected control tube \(N_i\) has retraction \(\pi_i\), radius \(\rho_i\), and blowdown \(\beta_i\). For a flag \(d=(i_0<\cdots<i_{n-1}<j)\), \(F_d=\Sigma_d=\bigcap_{k<n}\Sigma_{i_kj}\), while \(F_d^\circ\) removes every unselected incoming face. \(C_{\ell j}(t)\) inserts the selected collar coordinate and \(R_{\ell j}\) retracts it to zero. Their ordered composite defines \(c_d\), with reverse retractions as its inverse. The coordinate equations are \(\rho_{i_k}c_d=r_k\) and \(\pi_{i_k}c_d=p_k(z,r_0,\ldots,r_{k-1})\). [`bv:c405:source-identities`, `bv:c405:faces`, `bv:c405:global-collar`, `bv:c405:triangular`.]

### Projection control — `02d_projection_control.tex`

Incoming arrow spaces are identified with their specified target images. Source identities are identities of maps on those images, not only equalities of subsets. The mapping cylinder is \(C(p)=(E\times[0,1]\amalg Y)/((e,0)\sim p(e))\). In the fixed radial-resolution control, \(\beta\) is the original blowdown and \(\beta_g=g\beta\) is the transported target blowdown; these are connected by the displayed square. Labels, fixed source maps, retained boundary fibrations and prescribed collar coordinates belong to each theorem's data. [`sec:projection-control`; the all-label index records the individual comparison equations.]

### Cylinders, corners and collage — `02e_cylinders_corners_collage.tex`

\(\operatorname{Drap}(I)\) indexes nonempty flags. \(r_{e,f}:\Sigma_e\to\Sigma_f\) is restriction for \(\varnothing\ne f\subset e\). The strict-nerve realization is the ordinary quotient \(R(\Sigma)=(\coprod_e\Sigma_e\times\Delta^e)/\sim\). The cylinder index has \(d\subset e\setminus\{\max e\}\), \(A(d,e)=d\cup\{\max e\}\), and \(p=|d|\). Its prefix coefficient is \(\Sigma_{e_{\le a_k}}\), and \(C(\varnothing,e)=\Sigma_e\). The comparison \(\Phi:\operatorname{colim}C(d,e)\to R(\Sigma)\) uses all three printed transition families. The branch and specified-face orders keep their displayed incoming subsets and collars. In the collage, source/target categories and the intervening bimodule retain their actual transport; the mapping-simplex and end maps are named in `rem:bvgh-ghn`. [`eq:bvgh-realization`, `eq:bvgh-cylinder-blocks`, `eq:bvgh-cylinder-comparison`.]

### Incidence and moduli — `02f_incidence_moduli.tex`

Conical tube data are \((\pi_i,\rho_i)\) with \(\pi_i\pi_j=\pi_i\) and \(\rho_i\pi_j=\rho_i\) on the specified overlaps. For blowdown \(\beta\), the retained face is \(H_Y=\overline{\beta^{-1}(Y)}\); the proof computes its relation to the larger inverse image of \(\overline Y\). Flag spaces are the actual intersections \(\Sigma_d=\bigcap_{a<n}\Sigma_{i_ai_n}\), identified with the arrow fibre products by the printed map. Orbifold objects are proper étale groupoids with specified isotropy. A graph, its automorphism group and its coarse isomorphism class are passed between by their displayed functors; stabilizers are retained in the groupoid realization. The named normal-link, atlas, chain-nerve and exit comparisons keep their exact domains. [`bv:i:face-closure`, `bv:i:control`, and the 12 statement rows.]

### Intrinsic normal flag — `02g_normal_flag.tex`

The geometry is \(B\subset Z=\bigcap_{\alpha\in R}D_\alpha\subset M\), with
\[
A=N_{B/Z},\quad E=N_{B/M},\quad Q=N_{Z/M}|_B=\bigoplus_{\alpha\in R}L_\alpha,\quad q:E\to Q.
\]
The nested geometric germs are \(B=Y_0\subset\cdots\subset Y_k=Z\), and \(F_i=N_{B/Y_i}\subset A\). For \(T\subseteq S\subseteq R\),
\[
M_S=\bigcap_{\alpha\notin S}D_\alpha,\quad E_S=q^{-1}(\bigoplus_{\alpha\in S}L_\alpha),\quad
E^*_{S,T}=E_S\setminus\bigcup_{\alpha\in T}\ker q_\alpha,\quad Q_T^*=\prod_{\alpha\in T}L_\alpha^\times,
\]
\(Y_{S,T}(U)=(U\cap M_S)\setminus\bigcup_{\alpha\in T}D_\alpha\). The incidence order is \((S,T)\preceq(S',T')\) for \(S\subseteq S'\) and \(T'\subseteq T\). \(\tau\) is the adapted normalized tubular germ, preserving the specified kernel flag and divisor sectors. The source dictionary after the proof relates the manuscript's prime notation by actual tangent quotients and records the rank obstruction to the literal erroneous assignment. [`eq:nc:all-flag-preimages` and source-comparison section.]

### Resolved coordinate link — `02h_resolved_link.tex`

Here \(E=\{1,\ldots,r\}\), \(\Delta_A=\{u_i\ge0:\sum u_i=1\}\), and \(T^A=(S^1)^A\). \(F_J\subset\Delta_E\) sets the coordinates indexed by \(J\) to zero. \(P_E\), also written \(P_{r-1}\), is the specified iterated radial blow-up; \(b:P_E\to\Delta_E\) retains its blowdown. \(\widetilde L_E=T^E\times P_E\) and
\[
\beta_E(\theta,p)_i=\frac{b_i(p)\theta_i}{(\sum_hb_h(p)^2)^{1/2}}.
\]
For \(K=E\setminus J\), \(H_J\cong\widetilde L_K\times\widetilde L_J\), \(s_J\) is first projection, and \(\beta_E|_{H_J}=\iota_K\beta_Ks_J\). The angular projection \(\pi\), section at \(p_*\), and radial contraction \(C_t\) are separate specified maps. [`bv:rl:main`.]

### Singular maps — `02i_singular_fiber.tex`

\(W_n\) is the specified compact contractible smooth page, \(H_n=\partial W_n\), \(M=DW_n=W_+\cup_{H_n}W_-\), and \(\zeta_n:M\to S^n\) is the chosen smooth identification. The compatible PL identification is chosen separately. For a finite prescribed \(B\subset S^1\), \(E\) collapses each \(W_+\times\{b\}\) to its own point, \(p:E\to S^1\), and \(Y_n=M/W_+\). The realizations \(E_{\rm sm},E_{\rm PL}\) map to \(E\) by \(\Phi_{\rm sm},\Phi_{\rm PL}\); \(p_*=p\Phi_*\). The source conjugacy is \(\Phi_{\rm sm}^{-1}\Phi_{\rm PL}\), transported to the standard products by the specified total-space maps. The whole-source labels of the six predecessors and the original three WORKLIST units map exactly as listed in `CHAPTER2_SOURCE_LABEL_MAP.tsv`; the original units retain their original clauses and attribution. [`bv:sf:singular-maps`, `bv:sf:deployment`, `bv:sf:auxiliary-A7`.]

### Consequence systems — `02j_consequence_margins.tex`

\(H_i^j\subset\Sigma_j\) is the specified incoming face, so its identification with the earlier notation is \(H_i^j=\Sigma_{ij}\) at that face. The sources are \(s_{ij}:H_i^j\to\Sigma_i\), and \(H_{i_0,\ldots,i_r}^j=\bigcap_aH_{i_a}^j\). The completed equations are
\[
s_{jk}^{-1}(H_i^j)=H_i^k\cap H_j^k,\qquad s_{ik}=s_{ij}s_{jk}\quad\text{on this intersection}.
\]
Composition retains the ultimate target point and earliest label. For the regular source system, the compatible fields satisfy \(\mathrm dq_{kj}(X_j)=X_k\circ q_{kj}\); its ordered flow and reverse composite are the actual trivialization and inverse. The topological factor map is \(hJ\), with the suspension vertices removed as printed. [`bv:cm:proof:1`, `bv:cm:regular-sources`.]

### Path repairs and whole strata — `02k_tameness_corrections.tex`, `02l_whole_strata.tex`

The Hughes example uses \(D=\{0\}\cup\{1/n:n\ge1\}\), its cone \(X\), vertex \(v\), and the closed limiting ray \(K\). Path evaluation is \(q(\omega)=\omega(0)\). The metric repair uses \(r=s(1-t)\) and the positive delayed path parameter \(t\mu(z,r)\), with its separate endpoint definitions. The approximation conventions are transported by \(a\mapsto1-a\).

The finite filtration is \(\varnothing=X^{-1}\subset X^0\subset\cdots\subset X^{n-1}=X\), with original \(S_i=X^i\setminus X^{i-1}\). The simultaneous induction is ordered \(T_n,F_n,Q_n\): tame neighborhoods of closed whole unions; ordinary holink lifting over a closed single stratum; and stratified holink systems with strong \(q\)-NDR data. Ordinary quotient and projection-topology cylinders retain separate names and are related by their explicit collar-collapse maps and homotopies. Reordering fixes the underlying space and every original stratum as a set. The metric universal lifting parameter is \(E\times_B B^I\), with initial projection and path evaluation; its lifting function pulls back along the displayed map from any topological parameter space. [`bv:c4:whole-strata`, `bv:c4:whole-strata:II.1`–`II.3`, and the later cylinder/base-correction labels.]

### Exhaustiveness and historical labels

The companion label map enumerates every literal label in the 13 inputs; the numbered-statement map enumerates all 84 numbered environments and preserves the historical refuted label separately. Source mappings are taken from the actual inventory's `current_statement_ids`, not inferred from resemblance of names. Rows without an assessed source parent remain explicitly parentless. The formula-occurrence concordance records each mathematical occurrence with its source scope, including proof-local letters. This does not claim a newly checked bijection with symbols in unassessed external manuscripts; the original source dictionaries printed in the corresponding sections remain the authority for those comparisons.

### Complete numbered-statement concordance

| Printed label | Environment | Input | Source-parent rows |
|---|---|---|---|
| `lem:oc-diagonal-fibres` | lemma | `02_ordered_reconstruction.tex` | BV-E-003657, BV-E-003805, BV-E-003829 |
| `thm:oc-path-antichain` | theorem | `02_ordered_reconstruction.tex` | BV-E-003657, BV-E-003805, BV-E-003829 |
| `thm:oc-component-order` | theorem | `02_ordered_reconstruction.tex` | BV-E-003657, BV-E-003805, BV-E-003829, BV-E-003833, BV-E-003836 |
| `prop:oc-finite-height` | proposition | `02_ordered_reconstruction.tex` | BV-E-003657 |
| `prop:oc-piece-injective` | proposition | `02_ordered_reconstruction.tex` | BV-E-003657, BV-E-003805, BV-E-003829, BV-E-003833, BV-E-003836 |
| `thm:oc-closed-embedding-criterion` | theorem | `02_ordered_reconstruction.tex` | BV-E-003657, BV-E-003805, BV-E-003829, BV-E-003833, BV-E-003836 |
| `rem:oc-exactness` | remark | `02_ordered_reconstruction.tex` |  |
| `ex:oc-nonclosed-component-piece` | example | `02_ordered_reconstruction.tex` | BV-E-003368 |
| `ex:oc-connected-collapse` | example | `02_ordered_reconstruction.tex` | BV-E-003368, BV-E-003805, BV-E-003835, BV-E-003836 |
| `prop:oc-open-source-components` | proposition | `02_ordered_reconstruction.tex` | BV-E-003805, BV-E-003835, BV-E-003836 |
| `bv:assembly:theorem` | theorem | `02a_coherent_assembly.tex` | BV-E-003786 |
| `bv:assembly:ordinary-colimit-example` | example | `02a_coherent_assembly.tex` | BV-E-003786 |
| `bv:assembly:source-fibration-corollary` | corollary | `02a_coherent_assembly.tex` | BV-E-003786 |
| `bv:assembly:circle-bundle-theorem` | theorem | `02a_coherent_assembly.tex` | BV-E-003787 |
| `bv:c4:lower-frontiers` | lemma | `02b_neighborhood_germs.tex` | BV-E-003804, BV-E-003823 |
| `bv:c4:flag-theorem` | theorem | `02b_neighborhood_germs.tex` | BV-E-003804, BV-E-003823 |
| `bv:c4:hull-lemma` | lemma | `02b_neighborhood_germs.tex` | BV-E-003804, BV-E-003823 |
| `bv:c4:band-theorem` | theorem | `02b_neighborhood_germs.tex` | BV-E-003804, BV-E-003823 |
| `bv:c4:membership` | lemma | `02b_neighborhood_germs.tex` | BV-E-003804, BV-E-003825 |
| `bv:c4:roos-lemma` | lemma | `02b_neighborhood_germs.tex` | BV-E-003804, BV-E-003825 |
| `bv:c4:spectral-sequence` | theorem | `02b_neighborhood_germs.tex` | BV-E-003804, BV-E-003825 |
| `bv:c405:coordinates` | lemma | `02c_controlled_collars.tex` | BV-E-003804, BV-E-003827 |
| `bv:c405:cofinal` | lemma | `02c_controlled_collars.tex` | BV-E-003804, BV-E-003827 |
| `bv:c405:face-inclusion` | lemma | `02c_controlled_collars.tex` | BV-E-003804, BV-E-003827 |
| `bv:c405:main` | theorem | `02c_controlled_collars.tex` | BV-E-003804, BV-E-003827 |
| `bv:c405:outer` | proposition | `02c_controlled_collars.tex` | BV-E-003804, BV-E-003827 |
| `bv:c405:next-incidence` | lemma | `02c_controlled_collars.tex` | BV-E-003804, BV-E-003827 |
| `ex:pc-constant-cone` | example | `02d_projection_control.tex` | BV-E-003801, BV-E-003806 |
| `prop:pc-initial-segments` | proposition | `02d_projection_control.tex` | BV-E-003801, BV-E-003806 |
| `ex:pc-subset-control` | example | `02d_projection_control.tex` | BV-E-003802, BV-E-003814 |
| `thm:pc-order-equivalence` | theorem | `02d_projection_control.tex` | BV-E-003802, BV-E-003815 |
| `prop:pc-radius-level` | proposition | `02d_projection_control.tex` | BV-E-003802, BV-E-003816 |
| `prop:pc-resolution-dictionary` | proposition | `02d_projection_control.tex` | BV-E-003802, BV-E-003803, BV-E-003817, BV-E-003818, BV-E-003822 |
| `ex:pc-cantor-base` | example | `02d_projection_control.tex` | BV-E-003802, BV-E-003817 |
| `ex:pc-controlled-rotation` | example | `02d_projection_control.tex` | BV-E-003802, BV-E-003817, BV-E-003818 |
| `rem:bvgh-cylinder-native` | remark | `02e_cylinders_corners_collage.tex` |  |
| `prop:bvgh-cylinder-realization` | proposition | `02e_cylinders_corners_collage.tex` | BV-E-003456, BV-E-003801, BV-E-003808 |
| `ex:bvgh-prefix` | example | `02e_cylinders_corners_collage.tex` | BV-E-003801, BV-E-003808 |
| `lem:bvgh-product-quotients` | lemma | `02e_cylinders_corners_collage.tex` | BV-E-003801, BV-E-003808 |
| `prop:bvgh-prism` | proposition | `02e_cylinders_corners_collage.tex` | BV-E-003456, BV-E-003801, BV-E-003808 |
| `cor:bvgh-geometric-recovery` | corollary | `02e_cylinders_corners_collage.tex` | BV-E-003456, BV-E-003801, BV-E-003808 |
| `rem:bvgh-incidence-native` | remark | `02e_cylinders_corners_collage.tex` |  |
| `prop:bvgh-retained-collars` | proposition | `02e_cylinders_corners_collage.tex` | BV-E-003453, BV-E-003803, BV-E-003822 |
| `lem:bvgh-boolean-branches` | lemma | `02e_cylinders_corners_collage.tex` | BV-E-003453, BV-E-003803, BV-E-003820, BV-E-003822 |
| `prop:bvgh-corner-criterion` | proposition | `02e_cylinders_corners_collage.tex` | BV-E-003453, BV-E-003803, BV-E-003819, BV-E-003822 |
| `ex:bvgh-cantor-product` | example | `02e_cylinders_corners_collage.tex` | BV-E-003803, BV-E-003819, BV-E-003822 |
| `cor:bvgh-regular-products` | corollary | `02e_cylinders_corners_collage.tex` | BV-E-003453, BV-E-003803, BV-E-003819, BV-E-003822 |
| `rem:bvgh-aft` | remark | `02e_cylinders_corners_collage.tex` |  |
| `thm:bvgh-collage` | theorem | `02e_cylinders_corners_collage.tex` | BV-E-003801, BV-E-003810 |
| `rem:bvgh-ghn` | remark | `02e_cylinders_corners_collage.tex` |  |
| `bv:i:controlled-flags` | proposition | `02f_incidence_moduli.tex` | BV-E-003801, BV-E-003809 |
| `bv:i:graph-strata` | proposition | `02f_incidence_moduli.tex` | BV-E-003801, BV-E-003809 |
| `bv:i:orbifold-resolution` | proposition | `02f_incidence_moduli.tex` | BV-E-003801, BV-E-003803, BV-E-003809, BV-E-003821 |
| `bv:i:normal-link` | proposition | `02f_incidence_moduli.tex` | BV-E-003801, BV-E-003809 |
| `bv:i:coarse-refinement` | proposition | `02f_incidence_moduli.tex` | BV-E-003801, BV-E-003809 |
| `bv:i:four-points` | example | `02f_incidence_moduli.tex` | BV-E-003801, BV-E-003809 |
| `bv:i:regrading` | proposition | `02f_incidence_moduli.tex` | BV-E-003801, BV-E-003809 |
| `bv:i:etale-descent` | lemma | `02f_incidence_moduli.tex` | BV-E-003801, BV-E-003809 |
| `bv:i:atlas` | proposition | `02f_incidence_moduli.tex` | BV-E-003801, BV-E-003809 |
| `bv:i:chain-nerve` | proposition | `02f_incidence_moduli.tex` | BV-E-003801, BV-E-003809 |
| `bv:i:exit-comparison` | proposition | `02f_incidence_moduli.tex` | BV-E-003801, BV-E-003803, BV-E-003809, BV-E-003821 |
| `bv:i:genus-four` | proposition | `02f_incidence_moduli.tex` | BV-E-003364, BV-E-003801, BV-E-003803, BV-E-003809, BV-E-003821 |
| `bv:nc:comparison` | theorem | `02g_normal_flag.tex` | BV-E-003804, BV-E-003828 |
| `bv:rl:main` | theorem | `02h_resolved_link.tex` |  |
| `bv:sf:singular-maps` | theorem | `02i_singular_fiber.tex` | BV-E-003731, BV-E-003802, BV-E-003805, BV-E-003817, BV-E-003834, BV-E-003836, BV-E-003961, BV-E-004015 |
| `bv:sf:regular-open-base` | corollary | `02i_singular_fiber.tex` | BV-E-003993 |
| `bv:sf:alln:pages` | lemma | `02i_singular_fiber.tex` | BV-E-003980 |
| `bv:sf:alln:control` | lemma | `02i_singular_fiber.tex` | BV-E-003979 |
| `bv:sf:low-dimensional-collapse` | proposition | `02i_singular_fiber.tex` |  |
| `bv:sf:deployment` | corollary | `02i_singular_fiber.tex` | BV-E-003802, BV-E-003805, BV-E-003817, BV-E-003834, BV-E-003836 |
| `bv:sf:auxiliary-A7` | proposition | `02i_singular_fiber.tex` | BV-E-003805, BV-E-003834 |
| `bv:cm:source-collars` | theorem | `02j_consequence_margins.tex` | BV-E-003805, BV-E-003830, BV-E-003833, BV-E-003836 |
| `bv:cm:suspension-factor` | theorem | `02j_consequence_margins.tex` | BV-E-003803, BV-E-003805, BV-E-003822, BV-E-003831, BV-E-003832, BV-E-003833, BV-E-003836 |
| `bv:cm:nonmanifold-fibres` | theorem | `02j_consequence_margins.tex` | BV-E-003351, BV-E-003803, BV-E-003805, BV-E-003822, BV-E-003831, BV-E-003836, BV-V-004775 |
| `bv:cm:nonmanifold-faces` | theorem | `02j_consequence_margins.tex` | BV-E-003351, BV-E-003803, BV-E-003805, BV-E-003822, BV-E-003832, BV-E-003833, BV-E-003836 |
| `bv:cm:regular-sources` | theorem | `02j_consequence_margins.tex` | BV-E-003538, BV-E-003805, BV-E-003833, BV-E-003836, BV-E-003993 |
| `bv:cm:categorical-components` | theorem | `02j_consequence_margins.tex` | BV-E-003805, BV-E-003836 |
| `bv:cm:proper-target-finite` | remark | `02j_consequence_margins.tex` |  |
| `bv:cm:cone-cut` | theorem | `02j_consequence_margins.tex` | BV-E-003803, BV-E-003822 |
| `ex:bv:quinn-components` | example | `02k_tameness_corrections.tex` |  |
| `ex:bv:limbo-formula` | example | `02k_tameness_corrections.tex` |  |
| `lem:bv:metric-limbo` | lemma | `02k_tameness_corrections.tex` |  |
| `lem:bv:constant-path-extension` | lemma | `02k_tameness_corrections.tex` |  |
| `bv:c4:whole-strata` | theorem | `02l_whole_strata.tex` | BV-E-003804, BV-E-003823, BV-E-003824 |

The historical label `bv:c4:quinn` is indexed separately as the refuted component-union notice and supplies no positive theorem. All other equation and proof labels are retained in `CHAPTER2_ALL_LABELS.tsv`.

Evidence E01–E19 and complete concordances: records/chapter2_final_consolidation_C2/documentary_application/proposals/. Proposal snapshots are preserved there. The actual decision is recorded separately in records/CHAPTER_02_ADMISSION.json.
