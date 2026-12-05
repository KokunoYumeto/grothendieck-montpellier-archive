# CI1 and CI3: statement-only reconstruction in a concrete completed model

Root, 5 December 2026. GPT-6 Astra (OpenAI), task-designated Pro mode; effort not exposed. Inputs: the CI1–CI6 statement-only section of BLIND_STATEMENTS_CHAPTER_01.md and the already established Chapter1 definitions, order shifts and extra-vertex contraction. The original Chapter2 proofs have not been opened. Architecture has supplied only scope-boundary information: the full packet is still being made precise. The fresh cohomology_reproof worker has independently begun from the permitted statement packet and has not seen this record. These are current derivations, not a claim that the unreleased broader packet has been settled.

## 1. Concrete completed total comparison

For an O_X-module M define Qhat^p(M)=lim_n Q_n^p(M) as an actual inverse limit of sheaves of additive groups, with the ordinary-vertex scalar actions. An S-linear differential operator of global order r induces the compatible maps Q_(n+r)^p(M)→Q_n^p(N). Projecting an element of the limit to its n+r component defines the nth component of the completed operator. Changing r changes no completed map. The original coefficient composition identity therefore makes the differential square zero when M is a differential complex.

For a bounded-below complex M^q with finite-order differentials, put K^{p,q}=Qhat^p(M^q), p≥0. Let δ be its alternating ordinary-vertex cofaces and let D=(-1)^p d be the signed vertical differential. Acting on the final coefficient commutes with the ordinary vertex maps, so δD+Dδ=0. Total degree is p+q, and only finitely many p occur in each total degree because q is bounded below. Thus the direct-sum totalization is unambiguous.

The completed extra-vertex maps still satisfy the exact contraction identities, since their finite-level identities commute with every transition. In each fixed q the augmented horizontal complex M^q→K^{0,q}→K^{1,q}→... is exact, with an explicit additive contraction. This is stronger than an unsupported assertion that inverse limits preserve exact sequences. The augmented total map M→Tot K is a quasi-isomorphism: the horizontal-first spectral sequence is bounded in every total degree and has only its M row. It follows that applying derived global sections gives the asserted hypercohomology comparison. No commutation of the chosen contraction with d is needed for this argument.

## 2. Spectral sequence before any stratified identification

Set W_q^p=H^q(K^{p,bullet}); the cofaces and codegeneracies descend, so W_q is a cosimplicial additive sheaf. There is a spectral sequence

E_2^{a,q}=hypercohomology^a(X, C^bullet(W_q)) ⇒ hypercohomology^{a+q}(X,M).

One explicit construction uses a functorial Godement resolution on the underlying topological space of X. Its degree-r functor followed by global sections is exact: the first functor is a product of point stalks, and successive quotient functors are exact by the natural short exact sequences. Hence in the triple complex Γ G^r K^{p,q}, taking vertical q-cohomology gives Γ G^r W_q^p. Combine p+r=a. The first page is the resulting horizontal/resolution complex and its next cohomology is the displayed E_2. The bounds p,r≥0 and q≥q0 make the total filtration finite in every degree, so convergence here does not conceal an unbounded convergence assumption.

This statement uses W_q as an actual cosimplicial sheaf. It does not yet identify W_q^p with a completed pullback of V_q=W_q^0. Such an identification requires hypotheses about cohomology, tensor products and completion, or an explicitly supplied compatible isomorphism. If V_q is supplied with an ordinary stratification and there are compatible isomorphisms C_str^p(V_q)≅W_q^p in every p, then substituting these isomorphisms gives the stratified E_2 formula. A single surviving q row then gives the shifted isomorphism. These last assertions are formal consequences, not a proof of the required comparison isomorphisms.

A sufficient finite-level formulation for constructing the stratification itself is available: let J_p be the ordinary small-diagonal ideal acting on W_q^p. For every p,n and every vertex v, require the natural map

P_n^p tensor_(O_X,v) V_q → W_q^p / J_p^(n+1) W_q^p

to be an isomorphism, compatibly with the vertex maps. The two vertex isomorphisms for p=1 give ε_n, and the p=2 compatibilities give the cocycle. Require in addition W_q^p→lim_n W_q^p/J_p^(n+1)W_q^p to be an isomorphism. Then the completed nerve is W_q. This is an explicit sufficient hypothesis, not a claim that every earlier vague 'base-change' phrase already includes it. The stronger hypotheses must be compared with the actual source statement before printing.

Flatness alone is insufficient to exchange an infinite product or completion with tensoring: for B=Q[t], the flat base-change map B tensor_Q Q[[u]]→B[[u]] misses sum_n t^n u^n, since every element of the source has uniformly bounded t-degree. This is an adverse control for that exchange, not yet a counterexample to every possible flatness assertion in the historical source. For actual sheaves, arbitrary products need not even preserve epimorphisms; a coordinatewise module calculation must not silently be promoted to an exactness assertion for all sheaves. The explicit contractions above avoid that error.

## 3. General wedge map and its finite-order continuity

For an ordinary stratified finite locally free E, write C_str^p(E) for the actual completed diagonal nerve, with coefficients transported to vertex zero. Its zeroth coface uses the specified transport; the other cofaces are the ordinary vertex insertions. On an affine pure tensor define

φ_p((a_0 tensor ... tensor a_p) tensor e)=a_0 e tensor da_1 wedge ... wedge da_p.

This formula annihilates the (p+1)st power of the total small-diagonal ideal. To see the required order, express the map as taking one derivative in each of the p noninitial vertices, then identifying the vertices and antisymmetrizing the differentials. In a product of p+1 diagonal differences at least one difference remains undifferentiated in every Leibniz term and vanishes on the diagonal. Thus φ_p factors through order p and extends continuously from the completed nerve via its order-p projection. This supplies an actual domain and does not rely on an infinite symbolic expression.

For trivial coefficients, φ_(p+1)δ on a pure tensor has only the initial inserted-unit term: every other term differentiates an inserted1. The result is da_0 wedge da_1 wedge ... wedge da_p=dφ_p. With coefficients, the initial coface also transports e; its first-order term is the connection ∇e. Terms of transport degree at least2 vanish in the first differentiated vertex. The surviving expression is ∇(a_0e) wedge da_1 wedge ... wedge da_p, exactly the coefficient de Rham differential. This proves differential compatibility without a factorial. Localization and coefficient transport make the formula natural and global. Outside the smooth rational hypotheses no quasi-isomorphism is inferred.

## 4. A signed algebraic projection that checks the normalization

There is a second way to derive the same chain map, which makes the absence of a factorial testable. In the unaugmented horizontal complex let i:M→K^{0,*} be augmentation and π:K^{0,*}→M its extra-vertex evaluation. Put s_p=(-1)^p h_p for p≥1 and s_0=0. Then

δs+sδ=1-iπ, πδ=0, δi=0, πi=1, and Di=i d_M.

Define B=1+Ds and P=π B^(-1). The inverse is the finite series sum_k(-Ds)^k on every homogeneous horizontal degree, because Ds lowers that degree by1. No convergence or homotopy side condition s²=0 is being assumed. The identity

(δ+D)B=Bδ+Diπ

follows by expanding and using δD=-Dδ and δs+sδ=1-iπ. Also Bi=i, since si=0. Multiplying by B^(-1), and then by π on the left, gives

P(δ+D)=d_M P, and Pi=1.

As i is already a quasi-isomorphism by horizontal exactness, P is its quasi-inverse at the derived level. On horizontal degree p and vertical degree0 it is

P_p=π(-Ds)^p=π d h_1 d h_2 ... d h_p,

because D on degree p-1 has sign(-1)^(p-1), while s_p has sign(-1)^p. These two signs cancel the minus in -Ds. For a scalar tensor a_0(x_0)...a_p(x_p), the first merge makes a_p depend on the final coefficient variable and the first d differentiates it. The next merge and derivative produce da_(p-1) wedge da_p, and so on. Final evaluation gives a_0 da_1 wedge ... wedge da_p, with coefficient1. In degree2 the result is a_0 da_1 wedge da_2, not twice that form. This is a direct normalization check, distinct from an antisymmetrization map that would introduce p!.

## 5. Smooth rational quasi-isomorphism in the stated formal model

Apply K to the de Rham complex of E. The stratification transports the coefficient at vertex zero horizontally to the additional final vertex. Hence a nerve cochain gives a vertically closed degree-zero element of K; this defines j:C_str(E)→Tot K. Its compatibility with the horizontal differential is the stratification cocycle.

In smooth local formal coordinates, write u for the ordinary vertex differences and w for the additional coefficient-vertex differences. After the same transport trivialization, the vertical differential is the continuous relative de Rham differential only in w. The explicit Euler homotopy from CI2 contracts positive total w-weight and fixes w-constant functions. It is continuous in the full (u,w)-adic filtration. Therefore j induces an isomorphism on vertical cohomology, concentrated in degree0, and is a quasi-isomorphism of the total complexes. This argument uses an actual homotopy on local formal modules, not product exactness for arbitrary sheaves.

The composite Pj is exactly φ by the preceding pure-tensor computation: differentiating the horizontal coefficient section contributes zero, leaving only the ordinary tensor factors. Thus the factorial-free canonical wedge map is itself the quasi-isomorphism, rather than merely some unspecified abstract comparison. The stated locally Noetherian smooth rational setting is sufficient. Any broader statement would need its formal-coordinate identifications stated and checked separately; no extra generalization is counted as completion of the task.

## Remaining checks

The packet preparer must finalize its exact coefficient/base-change hypotheses and modern comparison statements. The finite-level sufficient condition in Section2 is a reconstruction proposal, not a silent replacement for the source. The pure-tensor continuity and signed projection identities should be checked from definitions with exact finite polynomial examples, including degree2, wrong-factorial and characteristic-p controls. A separate fresh worker is deriving these assertions independently. Original source proofs and exact classical locators will be compared only after the relevant reconstructions are preserved.
