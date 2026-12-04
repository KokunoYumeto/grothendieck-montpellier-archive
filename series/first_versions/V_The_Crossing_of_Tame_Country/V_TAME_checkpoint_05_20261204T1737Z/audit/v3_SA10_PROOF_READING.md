# Recovered SA10: primary anchors and their actual proofs

Reader: GPT-6 Astra Pro, `/root/read_v3`, 4 December 2026. All assigned Grothendieck pages were read before this secondary material. The original source was absent from the attached package. It was subsequently recovered by the parent reader from `91b_POLISH_TOPOLOGY_PERIODS_continue_cp13.zip`, SHA-256 `fce3c25acf8c56ec4ac67eb28f74aac39e3e3f41e9ff3cf5c844f3aa5ae2cddc`, at `external_sources/91b/91_POLISH_TOPOLOGY_PERIODS/ours/RESEARCH_SA10/`. The earlier records of an unavailable proof describe the earlier stage, not the present state.

The actual proof passages read are `sections_A.tex` 186–300 and 560–665; `B_levels.tex` 347–386; all of `B56.tex` 1–874; and `C_sections.tex` 104–185. The B5 scope audit and final B56 register audit were read completely. The check-event rows concerning these statements were compared. Earlier authors' reported finite computations, scan inspections, and source openings were not silently treated as fresh computations or image inspections by this reader.

## The nine anchored results

### A1.3: incidence stones do not determine sheaf gluing

The successor-only claim in cote151 is false even for the linear flag of the origin in a line in the plane. Give the origin and the two line rays singleton stalks, and an upper half-plane a two-element stalk. Prescribe the generization from one ray to the upper half-plane to select 0 and the other to select 1. Each prescribed successor piece has a sheaf. A section near the origin would have to be constant on the connected upper half-disk and take both values. Thus the local pieces do not descend to a sheaf on the ambient plane.

The original A1.3 all-pair example also prescribes the origin-to-top tube, but its comparison map disagrees with the map on the line-to-top tube. It checks every stone and triple incidence that the proposed diagram actually contains. The missing comparison is on the actual overlap of the two open tubes. The designated identifications along the shared strata prevent a relabelling from removing the discrepancy. Connected strata can be obtained from the flag of the origin in R² in R⁴. These are geometric counterexamples, not merely a formal noncommuting square.

The revised tubes proposition `prop-normal-map` strengthens the intrinsic obstruction: use D={0,1} on both strata of a Sierpiński normal model, with the attaching map constant on one tube and the identity on the other. The maps have image cardinalities 1 and 2, hence cannot become isomorphic even after independent permutations of stalks. Arbitrarily small actual overlaps still contain a normal half-ray detecting the difference. This is a more invariant version of the original proof, not evidence that the earlier fixed-comparison proof was unreadable or false.

The repair is an actual open intersection diagram with a sufficiently connected membership nerve, or a separately proved geometric exit presentation. Adding named pair and triple incidences to the original graph without their missing intersections does not supply that repair.

### A4.2 and A4.3: closed colimits need geometric meets

Take the seven proper subsets of {1,2,3}, ordered by inclusion. At the empty subset put {*}; at each other index put the discrete space {*,0,1}. All maps fix *, and every non-bottom inclusion is the identity except {1}→{1,2}, which interchanges 0 and 1. All composable strict two-step chains start at the bottom, so the maps form a genuine functor. Every map is a closed embedding. The associated ordered space is finite and discrete with closed order relation, satisfying the extra ordered-space conditions of cote151/053.

The six non-bottom indices form a hexagon. Transport around it exchanges 0 and 1. The colimit therefore has only two points, the * orbit and the combined 0/1 orbit; none of its three-point pieces embeds. A meet in the indexing poset did not force the intersection of two pieces inside a common upper piece to be that meet.

A4.3 gives the exact repair for any finite poset diagram of closed embeddings: every map into the colimit is a closed embedding precisely when no zigzag identifies two distinct points of the same piece. Injectivity is immediate from the set colimit. Under injectivity a zigzag revisiting an index revisits the same point, so loops can be deleted. Only finitely many simple index paths remain. A closed subset transported along one path remains closed, using images or inverse images of closed embeddings. Its saturation in each piece is a finite union of such closed sets. The quotient topology then proves closedness of each injective piece map.

For a finite meet-semilattice a useful sufficient condition is

\[X_{i\wedge j}\simeq X_i\times_{X_k}X_j\qquad(i,j\leq k).\]

Follow a zigzag while retaining a point in a common lower piece. Upward steps preserve it; downward steps lift it uniquely through the displayed pullback. This proves both nonidentification inside one piece and the exact intersection formula in the colimit. Finite indexing is used in the closedness argument; the result does not assert the same criterion for arbitrary infinite diagrams without further local finiteness.

### B2.2: an ordinary topos bicolimit does not preserve the full shape

Let G=C₂, and let BG be the topos of G-sets. The geometric morphism q:BG→Set has fully faithful inverse image, the trivial-action functor. In the bicategory of ordinary topoi, the pushout of Set←BG→Set is Set. Indeed a pseudocone into a target topos consists of two geometric morphisms from Set and an isomorphism after composing with q; full faithfulness identifies this with two such morphisms and an isomorphism before composition, a category equivalent to the category of one morphism.

The associated infinity-topos of G-actions on spaces has shape BG. The homotopy pushout of the three shapes is ΣBC₂. Its reduced H₂ with integer coefficients is H₁(BC₂;Z)=Z/2, whereas the shape of the ordinary bicolimit Set is a point. This refutes the general assertion after the example in scan043. It does not refute the preceding correct calculation H²(S²;A)=A, nor does it refute higher descent for actual open covers.

### B5.2: the forest comparison scheme loses isotropy

For a small category A and φ:A→X, let L:Psh(A)→X be the colimit-preserving coend extension. The primary terminal, product, and cospan comparison epimorphisms are exactly the tests used in B5.1. In Set take A=BC₂, φ(*)=*, so L is the orbit functor on C₂-sets. Products are covered by pairs of representatives. For a pullback over an orbit quotient, adjust one representative by the group element relating their images; this proves surjectivity of the pullback comparison. Thus all forest comparisons pass.

On the regular C₂-set T, the equalizer of identity and the nontrivial translation is empty. On their orbit sets both maps are the identity of a point. The equalizer comparison is ∅→*, which is not epic. Moreover the derived colimit of the constant point over BC₂ is BC₂, whose H₁ over F₂ is F₂. The counterexample supplies both the failed ordinary finite-limit comparison and the surviving homotopy information.

### B5.5: exact ordinary and symmetric hypercover implications

The statement refuted is a secondary proposal that hypercover conditions occupy a strict intermediate position between the forest scheme and flatness. It is not a blanket refutation of everything on primary scans011–018.

For ordinary simplicial indexing, the Čech nerve of {0,1}→* is a hypercover but fails the specified cospan comparison. Use the span of finite ordinals [0]←[1]→[2], with the right arrow selecting the endpoints. The pair consisting of 0 on [0] and (0,1,0) on [2] is compatible on [1]. Every monotone amalgam identifies the endpoints of [2], hence all its vertices; it cannot represent this pair. Conversely the flat functor represented by [1] has degree-one matching target containing (1,0), which no nondecreasing 1-simplex represents. Thus flatness and the hypercover condition are incomparable for ordinary indexing.

For symmetric indexing use U(S)=Cont(Δ(S),R), contravariant under affine maps induced by functions of nonempty finite sets. Every boundary map to R extends, so the ordinary simplicial restriction is a hypercover. On the span 1←2→3 use the constant zero map and b(t₀,t₁,t₂)=t₁(t₀−t₂). They agree on the endpoint edge. Any finite-set amalgam identifies vertices 0 and 2, hence identifies (1/2,1/2,0) with (0,1/2,1/2), but b has opposite values ±1/4 there. The cospan comparison fails.

Symmetric flat systems are exactly the inhabited powers U(S)=E^S: finite products of the singleton object force this form, and the terminal cover says E→1 is epic. These are Čech hypercovers with positive matching maps invertible. Therefore symmetric flatness strictly implies hypercover, while hypercover does not imply the forest scheme. The word “symmetric” changes the implication diagram and must stay in the statement.

### B6.1: the proposed finite-set relations omit a mixed identity

Use the manuscript generators δₙ:n→n+1, the fold Kₙ:n+1→n fixing 1,…,n and taking n+1 to n, and all symmetric groups. Besides the four written families, impose even both additional global invariance families suggested by the low-degree pages. There is still a contravariant model with E₁={0}, Eₙ={0,1} for n≥2, trivial symmetric group actions, p₁:E₂→E₁ the unique map, d₁:E₁→E₂ selecting 0, and pₙ=dₙ=id for n≥2. Every asserted family holds in every degree.

In actual finite sets the two maps

\[(12)K_2(13)\delta_2=\delta_1K_1:2\longrightarrow2\]

are both constant at 1. Their contravariant interpretations are respectively the identity of E₂ and the constant map at 0. They differ at 1. This is a complete all-degree countermodel, not just a finite check that failed to find a derivation.

The countermodel does not satisfy the extra block-product epimorphism condition: its map E₄→E₂×E₂ has only two possible values. The proved conclusion concerns the proposed presentation by generators and equations. It must not be enlarged into a counterexample to a theory with that additional condition without a new argument.

### C2.01: incidence does not force source composition

For the three labels 0<1<2, put a two-point space at every object and identify all incoming pieces with their targets. Let s₀₁ and s₁₂ be identities and s₀₂ the transposition. All bare intersection and pullback identities hold, while source composition fails. The geometric enhancement uses A=S¹, Σ₀=A, Σ₁=A×I, Σ₂=A×I², the two opposite faces in each boundary direction, and a half-turn g of A in s₀₂. Sources are proper smooth bundles, all boundary pieces are accounted for, and the corner maps still disagree by g.

Primary scan065 already calls its displayed hexagon commutative. If this is an axiom, its source equality is present. The refuted inference is that this commutativity follows from the preceding subset equations. Adding sᵢₖ=sᵢⱼsⱼₖ on the triple intersection repairs transitivity. The source and target of the printed inverse-image formula must also be corrected as recorded in the page flags.

### C2.04: weak flag axioms do not force manifold links

A one-label Cantor space makes all inter-stratum clauses vacuous but is not a manifold. If one adds manifold object and arrow spaces and proper Hurewicz sources, that still does not imply manifold fibres: the singular-fibre construction gives smooth manifold total space and base with a nonmanifold exceptional fibre. Neither example contradicts a theorem assuming smooth submersions or actual locally trivial bundles with manifold fibres. Such hypotheses are substantive strengthening, not consequences of the bare flag equations.

## The surrounding B5 results needed for the exposition

B5.1 first proves that the three representable comparison schemes are equivalent to epic comparisons for every finite oriented forest, including the empty diagram. Internally, local elements have common predecessors and complete cospans. A finite zigzag can therefore be replaced locally by a common cone. This extends the comparisons from representables to arbitrary presheaves, after which leaf deletion proves the forest assertion. The statement concerns the collection of forest tests; it does not classify every individual nonforest indexing category as obstructed.

Full comparison epimorphisms for all finite diagrams are equivalent to left exactness. To see the nontrivial direction, take a comparison c:L(lim F)→lim LF and adjoin two copies of its limiting cone. The new comparison is the diagonal of c. An epic diagonal, already monic, is invertible, so c is monic as well as epic. This directly answers the primary question: the full scheme has no genuinely weaker examples than flatness.

B5.3 treats U(S)=G^S/G. Concatenation and coordinate amalgamation prove the forest conditions, but an equalizer fails. The derived symmetric colimit and the ordinary simplicial realization both give BG. For finite G the naive affine symmetric coend is Δ(G)/G and is contractible by barycentric contraction. These are different realizations; a statement about one cannot be transferred to another.

B5.6 states the exact shape criterion using slice shapes. For H=colimₐUₐ in the selected infinity-topos, the map colimₐShape(X/Uₐ)→Shape(X) is an equivalence precisely when Map(1,ΔK)→limₐMap(Uₐ,ΔK) is an equivalence for every space K. This follows by pro-Yoneda and the formula for a constant object in a slice. Terminality H=1 suffices. Full ordinary flatness gives it already in the associated 1-localic infinity-topos; hypercover local weak equivalences give it after hypercompletion. The latter must not be used to claim full nonhypercomplete shape descent. The Artin–Mazur comparison is the image of the hypercomplete shape in Pro(Ho Spaces), with locally connected topos hypotheses and π₀ taken after the mapping-space limit.

B5.7 identifies the proper-face representable limit with the n-simplex representable for ordinary indexing in degrees n≥2 and symmetric indexing in degrees n≥1. The low omitted degrees are separate conditions. The functor from ordinary to symmetric indexing is homotopy final: for any finite nonempty S, prepend a chosen element to every tuple; deletion and selection supply natural transformations contracting its comma nerve.

B5.8 shows that every matching degree is needed. The empty system fails only degree0; the constant two-point system fails only degree1. For m≥2 use n=m−1 cocycles Zⁿ(Δᵏ;F₂). Restriction to the boundary fails only at k=n+1, by the one relation that the boundary values sum to zero. The normalized complex has F₂ in degree n only, so the realization has nonzero πₙ. The construction extends to arbitrary finite-set maps over F₂.

B5.9 uses the terminal diagram in Sh(S²): all ordinary comparisons are isomorphisms, but its component-set diagram is a point. Slice shapes or the full hypercover pro-system retain the sphere. B5.10 gives an exact arbitrary-index local descent test: for the simplicial replacement N, every map colimᵣ[SdʳΔⁿ,N]→colimᵣ[Sdʳ∂Δⁿ,N] must be epic. Sectionwise Ex-infinity, finite presentation of the boundary, and exact sheafification reduce this to the local acyclic-fibration test. Subdivision depth may vary locally. This characterizes terminality after hypercompletion, a stronger demand than equality of shapes alone.

## The complete finite-set repairs

B6.2 substitutes the manuscript terminal inclusion and fold into Grandis's coface, codegeneracy and adjacent-transposition presentation. Imposing all translated relations gives a category Q receiving Grandis's presented category P surjectively on hom-sets. The composite P→Q→Fin is the known isomorphism. Lifting two parallel arrows to P proves faithfulness of Q→Fin; the same composite proves fullness. This avoids assuming that a list of true equations is automatically complete. No minimality is claimed.

B6.3 settles the corrected three-object presentation. With q(x,y,z)=(x,y), e(x,y)=(y,x,x), p(x,y)=x and d(x)=(x,x), the corrected identities reduce every peak qge to one of a transposition, dp, or identity. Peaks through the bottom reduce by pd=1. The number of top transitions, then lower transitions, decreases, so reduction terminates. The surviving valleys and permutation stabilizers bound the hom-set counts by the matrix with rows (1,1,1), (2,4,8), (3,9,27). The coordinate interpretation already surjects onto all 56 finite-set maps, so the bounds are exact and the presentation is complete. The last doubtful subscript on primary005 is treated in both readings: σ₁ gives the valid presentation; σ₃ equates different coordinate projections and is false. No fresh inspection of that ink is claimed here.

## Disposition relative to the revised volume

The supplied tubes manuscript re-proves or strengthens A1, A4, the required higher descent distinctions, and the conditional recursive geometric constructions. Its archive-disposition file expressly leaves B5.1–10 and B6.1–3 outside its geometric remit. The singular-fibres manuscript supplies a stronger smooth counterexample for the weak-fibration issue in C2.04. Each original anchor has therefore been checked at its recovered proof, and its relationship to the later paper is explicit; no unavailable proof is now being inferred from an index edge.
