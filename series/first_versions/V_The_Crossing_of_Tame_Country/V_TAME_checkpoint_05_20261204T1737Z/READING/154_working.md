# Cote 154 — primary-reading checkpoint (incomplete)

This file is a working checkpoint, not a completed cote reconstruction. Agent `read_v2` has read every supplied source line of scans001–010 and012–015, alongside every available English counterpart. Scan001 has no English counterpart. No cote-154 secondary notes, index claims or volume result have yet been consulted. Identical bilingual formulas and drawing lines were displayed once, with differing language lines alongside each other; no source content was skipped. The authored TSV presently contains exactly these14 pages.

## First range: the five variants, scans002–010

The opening manuscript is dated18 January1984. It revises an already existing construction of a deployment/unfolding of relative positions of an additional pseudoline D against a fixed arrangement Σ in a projective surface X. Supersingular, later usually supercritical, means the limiting relative position in which D coincides with a base pseudoline D_i. The graph of relative positions is dual to the cell decomposition of the proposed surface: graph vertices correspond to deployment faces. This distinction between the transition graph and its dual map is necessary throughout.

The first model X0 excludes supercritical relative positions as graph vertices/faces. The omitted limit instead appears as a high-valence vertex of the dual surface. The text writes valence4n and draws a many-sector star; the relation of that n to later n_i and n−1 conventions must be checked across the remaining manuscript. Red pseudoline segments continue across antipodal sectors at this point, so they have no free ends there.

The second model X1 admits a supercritical face F_i and immediate transitions from neighboring sub-stable positions. These transitions use short combinatorial arcs of length1, now preferred to earlier longer choices. In a stable n-line arrangement the neighboring sub-stable faces number2(n−1), replaced by2n_i in general, where n_i is the number of vertices on D_i. Stable bigon faces fit between consecutive sub-stable faces and meet F_i in a vertex. The local drawing distinguishes transition edges, touching vertices, red continuation segments and yellow boundary arcs; its function is to specify these incidence types, not only to decorate the narrative.

Scan003 computes free ends created by this choice. For even n, each neighboring sub-stable face contributes two and each stable neighbor one, giving6(n−1). For odd n, the sub-stable faces each contribute one and stable faces none, giving2(n−1). The latter matches the number needed to reproduce an affinization of the original arrangement inside the exceptional face. The even surplus motivates a modified model X1′: replace the old high-valence vertex of X0 by a small disk and reconnect the ends inside it. The source intends2(n−1) ends in both parities. Its even-case sub-stable contribution is qualified1/0; zero is required if the stable neighbors each contribute one and the final total is correct. The diplomatic reading remains qualified.

On004, X1′ has trivalent vertices on its exceptional-face boundaries and quadrivalent ordinary vertices. Its gluing uses arcs of combinatorial length1/2, leading to a twice-refined barycentric subdivision. The writer explicitly says those specialization/generization arcs still need to be specified. All three models X0,X1,X1′ carry the polygon transport Pol(D) only off their supercritical vertices or faces, which are genuine ramification loci. A natural map from the deployment surface to X is uncertain, with X1′ singled out as a possible exception requiring examination. This is a declared construction problem, not an already proved naturality statement.

The third numbered variant, X2 on005 and007, removes the supercritical positions again but adds weight-two transitions sweeping below a coincident line. These are not ordinary weight-one specializations. Near D_i its quadrivalent vertices correspond to incident pairs(s,a) of a vertex and an edge of D_i, equivalently edges of the barycentric subdivision; there are2(n−1) in the stable case. The final005 line names X3 prematurely;007 and009 clarify that the embedded line belongs first to X2.

Topologically X2 replaces the supercritical point by a real projective blow-up: remove the interior of a corresponding disk and identify antipodal boundary points. In surface language this introduces a crosscap, with D_i as its one-sided core. The source says the red ends then match, the polygon data become a local system, and no natural map to X is present. It describes ramification index n around the corresponding X0 singularity. However a long margin immediately questions why the same argument would not falsely produce a local system on X0, and says an essential point has been lost. The claimed difference in monodromy is therefore explicitly unresolved at this point of the source; a later proof must actually compute the transport.

The fourth numbered variant X3, explained009, retains2n_i marked versions of the coincident position according to a virtual intersection point lying on a facet of a doubled/collared line. It replaces the line core of X2 by a Möbius band, or equivalently attaches a collar before the antipodal identification. The underlying surfaces of X2 and X3 are said to be homeomorphic, just as X0,X1,X1′ are mutually homeomorphic. A natural map X3→X is proposed, representing an appropriate tubular neighborhood of D_i on each exceptional face. Those faces no longer carry an affine copy of the whole original arrangement and do not have the same polygon order as ordinary faces; this weakens the intrinsic combinatorial description of the polygon local system.

Scan010 collects the five models X0,X1,X1′,X2,X3 and their principal dihedral covers associated to Pol(D), denoted by tildes. These are the ultimate deployments; the first three covers are ramified. The writer favors X1′ and its cover and now thinks it does map to X, but explicitly remains unconvinced about the gluing near an exceptional-face boundary. This update should be preserved as a change of assessment, not flattened into a uniform conclusion.

Scans001,006,008 are respectively an institutional cover and printed computing material on reused paper. Scan010 also carries extensive printed system notices. Every supplied line, including block-letter drawing code, was read. These support fragments supply no deployment theorem and their dates must not be used to date the handwritten mathematical argument.

## Second range begins: the transition graph, scans012–015

The sequence restarts with a date23 December1983, earlier than the opening revision. P=PR(Σ) is the set of relative positions of an additional line. Initially an immediate specialization arrow is a pair(D,T), with T a specialization triangle whose base lies on D and whose apex s is an old vertex not yet on D. Sweeping D across T creates D′ with D′∩S=(D∩S)∪{s}. The source excludes a trivial pencil arrangement and argues that the ordered pair(D,D′) determines s, the involved base intersections and the unique bounding line arcs; hence it determines T. The arrow-to-source/target map is therefore claimed injective, giving a strict directed graph Γ. This proof depends on the nonbigonal uniqueness of the relevant arcs; it is not an abstract assertion for every possible degeneration.

The immediate specializations Sp0(D) correspond to disjoint arcs on the side/orientation-cover polygon of D. The immediate generizations Gen0(D) correspond to choices of an old vertex on D and a local orientation there, giving two for each such vertex. Their sites alternate in a larger polygonal ordering and give the outgoing arcs of Γ at D. The source seeks valence at least3. For |D∩S|≥2 there are already at least4 generizations. For a stable moving line, |D∩S|=0, it appeals to at least three adjacent triangular regions and then to unique enclosing specialization triangles to obtain at least3 specializations. This invokes a geometric triangle fact, not proved from scratch on013.

The sub-stable case |D∩S|=1 initially seeks at least one specialization in addition to the two generizations. It perturbs D off the old vertex a and tries to transfer one of the resulting specialization triangles back. Scan014 explicitly finds a counterexample for the standard four-line arrangement: a sub-stable position can avoid both corridors incident to a and cut the third lengthwise. Thus the original triangle-only valence argument fails.

The correction is conceptual: the graph omitted the supercritical positions D=Δ for base lines Δ∈Σ. Immediate specialization to such a Δ comes from a sub-stable position sharing exactly one old vertex with Δ and bounding a global biangular corridor. The corridor collapse must be admitted alongside ordinary specialization triangles. Direct transitions from a stable position are not immediate, because they factor through a sub-stable one. This discovery explains why the later January revision devotes so much attention to exceptional faces, short arcs and weight-two transitions.

Scan015 recognizes that corridor sites do not immediately fit the previous natural polygonal order. Looking instead at generizations of the coincident line Δ clarifies the count: there are two sub-stable directions at every vertex of Δ, according to the two local surface orientations, and two stable directions at every edge. If Δ hasν vertices, the total is4ν but only2ν are immediate; the stable directions factor through the sub-stable ones. The manuscript initially inserts “immediate” beside4ν and then explicitly corrects the distinction in a margin. The appropriate covering polygon is associated with the orientation/tubular cover of Δ, and the source warns that identifying it with the earlier side polygon is not canonical without choosing an orientation of Δ. That choice issue is part of the future transport problem.

Previously next unread supplied file:154_scan016.tex. Secondary comparisons remain deferred until all174 primary files have been read.


## Scans 016–025: weighted local polygons and a retracted transport argument

The missing corridor transitions repair the substable case: the two lifts of its unique old vertex divide the side cover into two arcs, with at least one specialization on each side. Thus the local polygon has at least four vertices in a nonstable position, while the stable case has at least three. Scan 017 divides graph vertices according to incoming arrows: none at stable positions, two at substable positions, at least four at ordinary critical positions, and all arrows incoming at extremal positions. The blanket assertion that every specialization enlarges the generization set by exactly two is valid for an ordinary crossing of one old vertex; it does not extend unchanged to a supercritical collapse onto an entire base line. If that line has ν old vertices, the preceding pages give 2ν immediate generizations, compared with two at a substable neighbor.

Each incident transition and each intervening sector receives a combinatorial length. For a non-supercritical position the total is 2n, because a narrow parallel boundary meets each of n base lines twice. Expanding vertices according to transition weights and inserting points according to corner weights gives a regular abstract polygon with 2n sides. Its sides are indexed by oriented base lines, compatibly with antipodism. This is a fixed-size polygon, distinct from the varying incident-arrow polygon.

At Δ equal to a base line, the modified weight at a vertex s counts the other lines through s. Its sum over the double cover is 2(n−1). An orientation of Δ identifies this expanded polygon with the other oriented lines; changing orientation composes the identification with antipodism. For a corridor specialization, the ordinary weight ν₀ and modified weight ν satisfy ν₀+ν=n. Thus the special weight can be recovered from the ordinary weighted graph and n. Injectivity of the map from relative positions to compatible polygonal structures on the oriented line set is suggested, not proved in these pages.

Scans 020–025 record a substantive correction. An ordinary specialization permits transport between the full expanded polygons, characterized by the orientation transport and antipodal matching of the marked transition packet. The attempted simpler comparison of incident-arrow polygons is canceled: specializing one triangle can destroy neighboring specialization triangles. Merely adding antipodes is insufficient. The writer enlarges the polygon by pseudo-specialization arcs, represented by neutral free edges, and their antipodes. The resulting map is generally an inclusion of a subpolygon. Squares next to the moved triangle can create one or two antipodal pairs of extra pseudo-specialization vertices. Edge weights may be zero. When an intermediate vertex b disappears, the inherited weight on the merged edge ax is w(xb)+w(b)+w(ba); this is the correct additive rule for keeping the expanded polygon unchanged.

The proposed recovery of transition maps from weighted map data proceeds through a fixed-order expanded polygon: an orientation correspondence plus the image of a single vertex uniquely specifies its polygon isomorphism. This establishes uniqueness of an edgewise transport if the geometric data supply existence. The further claim at 025 that these transports automatically form a local system on the underlying surface is not justified by constant total weight alone. Face holonomy must be checked. The degree-2 phrase in that paragraph is also unclear. The later January discussion explicitly revisits ramification, so the exposition must retain the distinction between graph transport and extension across faces.

Scan 021 is a mathematical local-transition drawing on reused printed computer notices. The mathematical sheet 027 contains lens decompositions labeled by triangle/quadrangle counts and a local p,p′,q,q′ comparison, but no standalone proposition. All printed material was read and excluded from mathematical attribution.

## Scans 026–034: dual disks, bordered gluing, and general flag formulas

On 24 December the writer switches to the dual construction. A moving projective pseudoline L has a narrow Möbius neighborhood; its exterior is a closed disk Δ_L. Its boundary is a double cover of L. The dual polygon is therefore much more concrete than the incident-arrow polygon. Folding each neutral boundary edge through its midpoint would create an interior slit, but it also creates artificial intersections between red base-line traces. Scan 028 rejects this as undesirable. Instead glue only transition arcs, retaining a surface with boundary, then cap boundary components by disks. Contracting each cap recovers the first untruncated construction. This is a truncation-and-capping relationship, not an assertion that the red arrangements remain unchanged under folding.

The 25 December supercritical discussion constructs a canonical segment I(Δ,s). The two lifts of s cut the lifted line into two half-circles. Antipodism identifies these combinatorial arcs; the bank swept by a corridor specialization identifies with I(Δ,s). An earlier attempted reflection fixing both endpoint lifts is deleted. Scan 030 supplies five detailed disk charts tracking boundary strands and p,s,q labels, without a separate algebraic claim.

Scans 031–033 interrupt the particular construction with a general map construction. Let a finite graph have a polygonal order on the outgoing arcs A_s at each vertex and orientation torsors Ω_s. For each arc a:s→t provide an equivariant transport φ_a:Ω_s→Ω_t with φ_−a=φ_a⁻¹. Degree one and two require explicit two-element orientation data, since a bare set does not recover them. Realize the dual link polygon as a disk Dis_s and identify its side labeled a with the side labeled −a at t. The gluing reverses boundary orientations when the disk orientations correspond under φ_a. This yields the map, with a common barycentric subdivision for it and its dual.

On flags (a,ω), the formulas are

- σ₀(a,ω)=(−a,−φ_aω);
- σ₂(a,ω)=(a,−ω);
- σ₁(a,ω)=(ρ_ω(a),−ω).

These are involutions and σ₀ commutes with σ₂. Face rotation is σ₁σ₀, giving (ρ_{φ_aω}^{−1}(−a),φ_aω); vertex rotation is σ₂σ₁. Consequently their product is σ₂σ₀, the edge transport (−a,φ_aω). The display translating vertex rotation into the local polygon involutions reverses their order and is flagged. The general construction itself is sound once the torsor and polygon data are stated correctly.

Truncating each disk corner doubles its boundary polygon and leaves alternate gluing and inertia edges. After gluing only the former, the remaining boundary components correspond to face orbits of ⟨σ₁,σ₀⟩; each is combinatorially dual to the corresponding original face polygon. For the arrangement example, quadrangular face behavior is asserted and then investigated locally. This must not yet include the unresolved supercritical attachments.

## Scans 034–040: chord systems and the corrected orientation convention

A complementary disk for L carries one chord d_i for each base line. Distinct chords meet at most once, at a transverse interior intersection. Nonintersection, together with equality, is an equivalence relation: its nonsingleton classes are the lines that met at an old vertex on L. Each class has two consecutive packets of boundary endpoints, one endpoint from each chord in each packet. The manuscript asserts that these conditions also suffice to recover a relative position, but provides only the constructional rationale here. A bracketed uniqueness comment is deleted, so it should not be quoted as an established lemma.

Each nonsingleton parallel class supplies two generization arcs. Ordinary specialization arcs consist of a consecutive endpoint packet from distinct chords meeting at one old interior vertex, including all chords through that vertex and avoiding the generization packets. The union of the small triangles between consecutive chords is the full specialization triangle. Exceptional specialization arcs come from corridors to a coincident base line. Two exceptional arcs occur precisely when L bisects a corridor; then there are two generization arcs and no other specialization arcs, giving a four-sided characteristic polygon.

The characteristic boundary arcs are transitions (generization or specialization) and inertia arcs. Normally transitions and inertia alternate. At an exceptional corridor endpoint an inertia arc can collapse to a point; shrink the exceptional transition slightly to restore a positive inertia interval and uniform alternation. Generization is then visualized by crossing the associated parallel strands in the complementary disk. The full structural polygon remains canonically the same, while the marked generization interval becomes a specialization interval.

The gluing convention is corrected on scan 039. Matching the endpoints by continuing the same red line induces the tautological orientation transport, which the writer rejects. The chosen rule uses its opposite; in the two-strand picture D continues as D′ and D′ as D. The surrounding ordinary face cycle then has four corners. Scan 040 identifies the four inertia types in order: specialization–specialization, generization–specialization, generization–generization, specialization–generization. Thus there is one pure specialization corner, one pure generization corner and two mixed corners. Faces can be indexed by a relative position together with a pure specialization inertia arc, equivalently a pure generization inertia arc. A proposed description through two noncollinear old vertices still requires classifying the positions and suitable inertia intervals through them.

The last sentence of 040 is an explicit limitation: supercritical relative positions, their polygons, and all transition arcs to them have been left out of this gluing. Consequently the preceding quadrangle discussion proves neither completion nor the topology of the full deployment surface.

**Current primary coverage:** all supplied scans 001–040 except absent 011, with every supplied English counterpart; 39 page rows. Next unread: 154_scan041.tex. Secondary material remains deferred.


## Scans 041–047: exceptional completion and the two-graph description

The ordinary gluing gives a compact bordered surface, with exceptional transitions represented by free graph edges. After ordinary quadrangular boundary components are capped, the exceptional boundary circuits still need filling. Treating a base line Δ as a relative position for Σ\{Δ} gives a disk with n−1 chords and a 2(n−1)-gon boundary. Pulling a corridor across Δ identifies its transition interval with an interval of this smaller polygon. The obstacle is explicit: the intervals for the different vertices of Δ overlap. Scan043 proposes replacing Δ by contact elements (Δ,s). A simple old vertex gives a bigon attachment, while a higher-multiplicity vertex gives a square with two exceptional and two ordinary generization arcs. This contact-marked completion is a different convention from a single supercritical face.

The next dated draft (plausibly31December1983, with the month uncertain) describes a compact surface carrying green K and red L. K is four-valent before later subdivision. Some green edges are exceptional because they carry no red vertex; their union K₀ forms circle components. Opposite exceptional branches continue into one another, and ordinary branches have a selected bank. Red L has even valence and constrained transversal intersections with K. At an ordinary green crossing, the red multiplicities in the four neighboring strips agree. The reduced red intersection count on an ordinary face boundary is2n. Several statements are overwritten or syntactically incomplete; they describe a proposed structure, not a clean axiomatization.

Scan045 gives the incidence interpretation. Faces are non-supercritical relative positions. Ordinary edges are immediate specializations; exceptional edges are sweeps between nearby positions on opposite sides of a base line. An ordinary four-valent vertex represents two compatible specialization triangles: its four faces correspond to doing neither, either, or both moves. Exceptional vertices correspond to flags (s,a), equivalently oriented edges of the original arrangement. Each base line supplies an exceptional component, related to its lift in the orientation cover; this must be distinguished from its bank cover without an orientation choice.

The proposed structural map φ:𝓧→X is immersive in face interiors, folds across green edges, and double-folds at green vertices. The formula L=φ⁻¹(⋃D_i) is qualified in the margin: it only applies away from the exceptional corridors. Critical red intersections require small bulges in the face boundary to recover the intended affine arrangement chart. The suggested criterion for the preferred bank is that all red branches through the critical point meet again at the corresponding opposite boundary point. Scan047 then proposes local reflection symmetries, red-line indexing by the oriented set Ĩ, and reconstruction of Σ from K and its numerical weights. Those are tasks to establish, not fully executed reconstruction theorems on this sheet.

## Scans 048–055: colored subdivisions, critical arcs, and sign propagation

A7February1984 sheet is interleaved with canceled2January drafts. Its new K has degree-two subdivision points in addition to the original degree-four crossings. Red and black vertices alternate along each face, furnishing dual2n-gonal subdivisions of a4n-gon. A chosen bank gives signs ε_F(a)=±1. Signs reverse across a shared edge, agree along a degree-two continuation, and satisfy the stated opposite-branch rule at a degree-four crossing. Equal face orders determine a polygon reflection σ_a fixing the endpoints of the common edge; it fixes the whole common large edge. The final statement that it exchanges red and black colors is incompatible with fixed colored endpoints and is flagged, not adopted.

Critical points are degree-two points, one per large edge in this revised model. Their positive integer weight ν has even parity at black points and odd parity at red points. A critical arc has total combinatorial amplitude2ν, red endpoints andνblack vertices; its center is the critical point. Such arcs are disjoint, and the degree-four green crossings sit halfway between neighboring critical arcs. The preferred sign is encoded intrinsically: ε_F(a)=+1 precisely when the antipode of its critical point is also critical, of the same weight. There are at least three critical points per face, and a positive pair forces another on each intervening open half-boundary, giving at least four.

For adjacent ordinary faces, the local reflection preserves the critical data except in a controlled interval. The shared critical point s remains but changes sign. Its positive antipode t ceases to be critical on the other face. In the complementary interval there may appear zero, one or two new negative critical points. Thus the number of large sides changes by−1,0or+1. The source has several coordinate slips: α is the interval through s, β the one through t; x′must beσ_a(x), notσ_a(F); adjacent-face signs require the F′subscript. Its claimed absence of positive points on the antipodal interval also needs excluding s itself.

Scans054–055 recast this without critical-arc positions. Let A be the union of large sides that remain large sides after reflection; its complement B supports the change. The two subdivisions of B have lengths(3,2),(3,3)or(3,4), up to exchange. The specialized side is the one with three intervals. Corresponding outside signs agree. The interior intervals, numbering(1,0),(1,1)or(1,2), have one common sign on one face and its opposite on the other. Hence the signs on one ordinary face determine those on an adjacent ordinary face. Connectedness gives uniqueness of a global sign assignment if such an assignment exists and if every relevant adjacency is covered. The writer explicitly says the supercritical-face case was omitted. The following suggestion that the bare colored map determines all signs therefore remains provisional.

Scans049and051are canceled subdivision attempts, not additional compatible axioms. Scan053contains mathematical local-transition drawings on reused computer output; all printed material was read but has no mathematical role.

## Scans 056–064: reflection arithmetic, canceled loops, and corrected parity

The useful algebra on056is independent of the later geometric cancellation. If a sequence of polygon reflections isσ_j(t)=ℓ_j−t onℤ/Nℤ, then

ρ_p(t)=σ_{p−1}⋯σ₀(t)=(−1)^p(t−χ_p),  χ_p=ℓ₀−ℓ₁+⋯+(−1)^{p−1}ℓ_{p−1}.

This follows directly by composition. The sheet uses the standard incidence identityΣ_{s∈D_i}(ν(s)−1)=n−1, because every other line meetsD_iat one vertex. It proposes a circuit translationt↦t−(n−1). One auxiliary equalityν_t−1=1holds only for a simple vertex. The last displayed product has an extraσ_pand is unfinished. Scan057contains the corrected elementary sumν(n−1)+ν(n−3)=2ν(n−2), plus exploratory polygon diagrams.

The3January text058–059is canceled. Its first group-theoretic observation is arithmetically correct: gcd(n−1,2n)is1for evenn and2for oddn. Its next gcd statement needs modulus2n, notn. More importantly, the geometric circuit passes through supersingular polygons of order2(n−1), outside the fixed2n-gon transport system. The4January margin explicitly explains this invalidity. The pivot count is also revised: instead of an always-even quantity it becomes twice the number of vertices unaligned with the pivot plus the pivot multiplicity. None of these canceled claims should be used to assert surjectivity.

Scan061restarts on4January. Polygon transport is the composition of intrinsic reflections between adjacent faces. It induces three two-element torsors: polygon orientationΩ, alternating vertex classesε_s, and alternating edge classesε_a. There is a canonical contracted-product identityΩ≃ε_s∧ε_a, henceχ_X=χ_sχ_a. The source also distinguishes the orientation characterχ_𝓧of the deployment surface and a parity characterχ_c. Their relation isχ_𝓧=χ_Xχ_c. Several symbol slips are flagged. The prose convention assigning+1to reversed orientation is also reversed relative to its own later formulas.

The crucial correction is that an exceptional sweep has weight2, while an ordinary specialization/generization has weight1. Define sing(D)to be the number of original vertices lying on a non-supercritical relative positionD. Along one ordinary transition this number changes by1; along an exceptional sweep it has the same parity. Therefore for any pathc:D→D′,

weight(c)≡sing(D′)−sing(D) mod2.

This is a coboundary calculation, so every closed path has even weight andχ_c=1. Consequentlyχ_𝓧=χ_X. Unlike the preceding canceled parity calculations, this argument states the correct weights and telescopes edge by edge.

Scan064also describes two geometric circuit families: a half-circuit near an exceptional component, giving translation byn−1(up to orientation), and a half-turn around a point in a face, edge or vertex, said to fix its corresponding facet and induce the appropriate reflection. If all these loops exist in the chosen completed deployment and the stated transport follows them, they realize all dihedral reflections and generateAut(Pol(D)). The source asserts surjectivity on this basis. A rigorous exposition must still specify the chosen completion and establish the geometric loop construction; the group-theoretic generation step alone is straightforward. The word“fundamental”here is not a proved presentation of the whole fundamental group.

## Scans 065–070: four distinct disk-gluing conventions

A3January return to elementary gluing explains why the earlier construction had become confused. There are two transition arcs on each relevant boundary and two endpoint matchings, giving eight local choices. Simultaneous antipodism on both disks pairs these into four underlying surface conventions; the red embedded graph can still differ. Fix the specialization arcb on the first disk. The second disk has a transported banka and its facing antipodea′.

TheAconventions use orientation transition opposite to ordinary moving-line transport and admit a natural map toX. A1gluesbtoa′, continuing facing banks, and gives a local immersion. A2gluesbtoaafter adjusting disk boundaries through the old vertex; the resulting map folds along the shared seam. TheBconventions use the same orientation transition as moving-line transport and do not have that natural target map; B1usesa′andB2usesa. The writer reports that their iterated face circuits are hard to interpret and can move away from a nearby exceptional line. These observations are not a proof that such combinatorial maps cannot be formed.

The explicit correction on067–068has two parts: the orientation of a disk transported continuously through a seam induces the opposite line orientation, and the arc encoding a generization depends on whether one uses the bank that pulls the line or the bank that pushes it. These choices must not be conflated. The draft's self-corrections are essential to reconstructing the later January variants; a single final-looking construction assembled from incompatible pages would be misleading.

**Current primary coverage:** all supplied scans001–070except absent011;69authoredpage rows. Next unread:154_scan071.tex. Secondary material remains deferred.


## Scans 071–077: corrected exceptional circuits and the stable-only restart

Scan 071 explicitly revises the preceding verdict: A1, A2 and B1 give the expected circuits near a coincident line, whereas B2 still fails. The writer cautions that earlier errors have already occurred. A1 remains interesting after A2, but the general face circuits are not understood. Accordingly the negative report about B1 on scan 070 cannot be treated as the final assessment.

The next restart retains stable relative positions only. Adjacent stable positions are separated by a sweep across an old vertex; the intermediate substable position is omitted. Each disk has an actual specialization arc and an antipodal arc. Bulging the two disks to the pivot gives several possible pairings. Symmetry rejects the mixed pairings, while simultaneous antipodism identifies pairs of choices. The two remaining endpoint conventions are tested on scan 074. The convention giving an immersion into the original projective surface has the wrong exceptional circuits. The opposite endpoint convention, whose induced line orientation agrees with moving-line transport, now gives the expected exceptional circuits. This is a local circuit test, not yet a proof of a globally satisfactory deployment.

Scan 073 is a calculation sheet. Its final algebra takes N=4n, involutions σ₀,…,σ_{N−1} with cyclic σ_N=σ₀, and ρ_i=σ_{i−1}σ_i. The condition ρ_i²=1 is precisely σ_{i−1}σ_i=σ_iσ_{i−1}. The product ρ₁ρ₂ telescopes to σ₀σ₂. Nothing on the sheet proves that this presentation is the fundamental group or monodromy group of the proposed surface.

Scans 075–076 ask whether the correct boundary polygon should live on D itself, rather than its two-sided cover. Since actual specialization arcs on D are disjoint, this would replace a 2n-gon by an n-gon. The disk interpretation and simultaneous antipodal attachments are explicitly questions. The earlier surface is conjectured to cover the antipodal quotient two to one, with branching at face centers. A graph with two distinct transition edges between adjacent stable positions is then described. Each directed arc has a reversal determined by the corresponding bank on the other line; this is different from identifying the two geometric transition edges.

The first reversal rule on scan 077 sends the orientation label to the antipode of its transported label. Disk orientation transport is opposite to continuous line orientation. This again gives the wrong exceptional circuits. A cross-gluing modification removes that antipode and gives a folded map to X, but scan 078 immediately observes that the antipodal quotient and sequence of positions are unchanged: it does not repair the circuit problem. Assertions of an immersion or fold at this stage concern the proposed local charts. The text does not establish that the map extends across every cap of a closed completed surface.

## Scans 078–084: the concrete dual-plane comparison and discarded character tables

For an actual straight-line arrangement in real projective space, each original line D_i becomes a point δ_i of the dual plane. Lines joining pairs δ_i are dual to old vertices. The discussion assumes no three δ_i are collinear and uses generic perturbation so that dual intersections away from the distinguished δ_i are simple. A dual face F gives a relative position of a moving primal line. Its sides encode certain specializations, but they need not enumerate every specialization available to a pseudoline with the same relative position.

The orientation comparison on scans 079–080 is explicit. Moving continuously through adjacent dual faces transports the orientation of the primal moving line in the usual parallel sense. Moving along an oriented dual face boundary pivots the primal line about the old vertex dual to that side. The induced orientation is opposite to the boundary orientation on the privileged primal sweep bank. At the next dual vertex the pivot changes. Several permissible pseudoline specialization arcs may lie cyclically between these two encountered arcs without ever being traversed by a straight-line pivot. Thus the literal dual arrangement does not automatically identify the complete cyclic order of all pseudoline extensions with dual-face adjacency.

Scan 081 is a large four-panel drawing, read in full together with its identical English transcription. It overlays pencil curves, marked intersections and heavy, dashed or dotted paths. Its caption distinguishes half-circuits around points of order zero, one or two. Scan 083 is another extensive drawing sheet: four circular arrangements, shaded triangular regions, corridor strips and heavy zigzag paths, plus a small local inset. Neither sheet contains a written theorem that would justify extracting a universal circuit count from the pictures alone. Scan 084 gives further local chord and two-pencil diagrams; after cancellations its displayed counts include n−(ν′−1) and 2n−[(ν−1)+(ν′−1)].

All the character calculations on scan 082 are canceled. They compare moving-line orientation, alternating inscribed polygons and parity, and speculate about independence and a product monodromy group. The notation mixes additive parity with multiplicative characters. These discarded calculations must not displace the corrected weighted-coboundary argument on scan 064, where exceptional transitions have weight two. The printed computer output on this sheet has no mathematical role.

**Current primary coverage:** all supplied scans 001–084 except absent 011; 83 authored page rows. Next unread: 154_scan085.tex. Secondary material remains deferred.


## Scans 085–087: completed versus cut monodromy

Scan 085 is a detailed corridor drawing with shaded interior, two heavy zigzag banks, an intermediate trace and a dashed path. Scan 086, dated 5 January, makes a distinction that must be preserved in the exposition. The completed surface permits crossing a supercritical locus, here assigned weight zero, whereas the cut surface excludes that crossing. Ordinary specializations and generizations have signed weight ±1. The exceptional value zero has the same parity as the earlier weight two, but it belongs to a different integer-weight convention.

The claimed completed monodromy contains every reflection of the 2n-gon. For the cut surface, the argument initially provides only reflections through edge axes. Writing the polygon as ℤ/(2n), the edge-axis reflections are r_{2k+1}(t)=2k+1−t. Products are even rotations. They generate the subgroup of order 2n inside the full dihedral group of order 4n. The analogous vertex-axis subgroup and the full rotation subgroup are the other two subgroups of index two. This elementary group calculation is sound once the stated geometric loops are available.

The source then compares an exceptional crossing with a half-turn avoiding it. Its initial difference is a rotation of amplitude n+1. A margin changes the amplitude to +1 in every case and says that the argument works the same. The subsequent odd/even argument on scans 086–087, however, still depends on n+1 being even for odd n. On an even polygon an odd rotation exchanges both alternating vertex and alternating edge classes, whereas an even rotation preserves them. Thus the literal correction changes precisely the parity used in the proof. Scan 087 concludes that the principal dihedral cover of the cut surface is connected, using an even-order old vertex for even n. This conclusion is reported as the writer's claim, not established here from an internally consistent proof. The margin also admits that the exceptional gluing was not specified carefully enough. The missing geometric attachment and the unreconciled amplitude are independent issues.

## Scans 088–093: arbitrary cellular surfaces and the limits of facet support

The 5 January generalization starts with a compact surface X and a cellular embedded graph X₁. A standard circle D is an embedded circle meeting X₁, crossing all local branches at each point it meets; such an encounter must have even local order. Isotopies are required to remain standard and to keep the subset of graph vertices on D fixed. The sheet claims that equality of Φ(D), the SET of facets met by D, is equivalent both to this isotopy and to an isotopy through automorphisms of (X,X₁).

The set criterion is false for the stated arbitrary-surface definition. A complete counterexample uses X=ℝ²/ℤ² and X₁ the union of the horizontal and vertical coordinate circles. It has one four-valent vertex, two open edges, and one open square face. For t∈ℝ/ℤ take

D₁(t)=(t,t+1/3),   D₂(t)=(t,2t+1/3) modℤ².

Both maps are embeddings: equality of first coordinates already implies equality of t modulo one. Both avoid the unique vertex and meet the graph transversely. D₁ meets the vertical edge at t=0 and the horizontal edge at t=2/3. D₂ meets the vertical edge at t=0 and the horizontal edge at t=1/3 and5/6. All these points are in open edges. Each curve also meets the open face. Consequently both facet supports are exactly {the open face, the two open edges}; neither contains the vertex. Yet their homology classes are (1,1) and(1,2), unequal even after overall sign, so no isotopy of unparameterized circles can identify them. An automorphism isotopic to the identity cannot do so either. This tests the literal cellular-graph hypotheses, which do not require a regular cell structure or forbid repeated visits to a facet. It is not a counterexample to a more restrictive pseudoline or normal-curve definition.

Scan 090 subsequently restricts to one-sided D, so its bank cover is a single circle and transition arcs inherit a polygon order. This later restriction does not repair the earlier unrestricted equivalence. Choosing a generization bank that pulls D and taking disk-orientation transport opposite to moving-line transport gives the preferred candidate map. If cutting X along D is a disk, the cut pieces can serve directly as face charts. For a closed compact surface and a one-sided circle this disk condition identifies the projective-plane situation. The sheet initially says every resulting vertex has order four; scan 092 explicitly retracts this, identifying exceptional configurations.

The broader gluing of all cut surfaces still makes sense as a proposal when pieces are not disks or the bank cover is disconnected. In that case the seam graph K′ need not be cellular, and the original graph L′ must also be retained. No finiteness of the set of relative positions is proved for arbitrary surfaces; the torus example already shows why the set-of-facets quotient would discard essential information.

Scans 092–093 attempt the extra condition PS specific to pseudolines. Every semicircle of the doubled boundary should contain an ordinary transition arc away from its endpoints, except for two configurations near a base line: a small rotation around an old vertex, and a position attached to an old edge. The first is described through (D_i,v,ω); the second is unfinished and has ambiguous antipodality wording. A marginal equivalence relates nonalignment of two old vertices, non-antipodality of endpoint labels, combinatorial distance at most n−1, and persistence of a subsequent specialization. Its final clause is too uncertain to use as a complete theorem. The author says these circumstances suggest only ordinary four-valent and exceptional vertices indexed by(D_i,β,ω), then explicitly acknowledges that general vertex circuits and the descent of polygon transport to a local system are not controlled. Scan 089 is an unlabelled path sheet. Scan 091 contains a small implication diagram between marked banks, corners, edge subarcs and face weights on reused computer output.

## Scans 094–103: exceptional twists, pentagonal flags, and degenerations

Scan 094 separates two supercritical completions. A band suited to the map into X does not simultaneously preserve the desired fixed 2n-gonal face structure. In the alternate completion the supercritical band is flattened onto its axis. Parallel transport across it is the antipode of the side-identification transport used to glue the surface. The displayed relation is τ_X=a^ντ_𝓧, where a is antipodism andν counts supercritical crossings. On the cut surface there are no such crossings, so this discrepancy disappears. The final statement about connected associated local systems is textually uncertain and does not resolve the preceding monodromy proof.

Scan 095 starts a separate combinatorial idea. A map with even vertex orders and even face orders has the usual flag involutions σ₀,σ₁,σ₂, together with the half-turns σ_f andσ_s in the corresponding even face and vertex cycles. The intended cyclic order is σ₀,σ_f,σ₁,σ_s,σ₂. Neighboring involutions commute, suggesting a pentagonal flag construction whose local vertex cycles have order two or four. The literal words “two by two commuting” must mean consecutive members: arbitrary even maps do not make all five involutions pairwise commute. The author cannot yet visualize the resulting pentagonal map intrinsically. This is a useful proposed construction, not a fully worked equivalence. Scan 096 supplies numbered operation sketches without a proof.

Scans 097–098 explicitly expose zero-length exceptional arcs. A pair of designated old points is assumed not to cover all pseudolines; when exactly one pseudoline avoids the pair, the exceptional arcγ has length zero. The first excluded family is labeled III_{pq} on this sheet, while other cotes use different I/II labels for two-pencil arrangements; the mathematical incidence condition is safer than silently identifying those names. The second picture excludes the pencil family I_m. Several half-length pieces and zero-lengthγ are drawn. A final definition based on disjoint nondegenerate transition arcs must explain how these degenerate cases are incorporated.

Scans 100–103 are substantial diagram sheets, all read in full in French and English. They compare branching vertices, disk and strip cuttings, highlighted boundary pieces, closed dashed curves, and candidate triangle moves. Scan 100 has explicit question marks. Scan 102 has several uncertain abbreviated labels that do not support a reliable additional axiom. Scan 103 contains a large disk with eight dark strands labeled1,…,8 and opposite endpoints1′,…,8′, marked pairwise crossings and shaded regions, plus smaller disk and sector studies. Its many light auxiliary traces should not be confused with the eight numbered strands. The surrounding printed computer notices are unrelated support material. Supplied scan099 is absent; no invented row or continuity claim fills that gap.

**Current primary coverage:** all supplied scans001–103 except absent011and099;101 authored page rows. Next unread:154_scan104.tex. Secondary material remains deferred.


## Scans 104–110: a concrete rotation permutation and its ordinary circuit

Scan104 finally states a combinatorial operation rather than only drawing possible gluing banks. Its state is(D,ω,a), where D is a relative position,ω its orientation, and a a transition arc on the bank cover. Transition along a gives D′. Setω′ opposite to the continuously transportedω, transport a to b, and let a′ be the successor of b in theω′ direction. This defines the proposed rotationρ(D,ω,a)=(D′,ω′,a′). The sheet compares four local cases, paired according to whether the starting arc specializes or generizes. Equivalently, one can take the transition arc following a in the−ω direction first and then sweep or antisweep it. This equivalence is justified only by a restricted arc correspondence: scan105 completes the sentence by excluding arcs adjacent to a and excluding the antipodal exceptional arc on the other side. The statement is not a bijection of every possible unexpanded transition datum.

The large upper diagram on105 shows a four-step cycle, returning at the fifth displayed state to state1. It tracks two pivots and intermediate oriented strands λ,α,β,γ,μ, whose signs reverse during the transition. Its geometric meaning is the ordinary commuting pair of local operations. The page expressly says the exceptional specialization corresponding to a corridor sweep must be checked separately and merely expects no difference. Consequently the ordinary diagram does not close the outstanding exceptional circuit proof. The bottom multiplicity formula is arithmetically inconsistent as transcribed:ν−2+(2+2)=ν+2, not2ν+2. The intended geometric count is not recoverable from that line alone.

Scans106–110 are supporting diagram studies rather than an uninterrupted proof. Scan106 has adjoining oval charts and continued meridians. Scan107 labels a generalized regionI and specialized regionII: their common arc is specialization forI and generization forII, and the dotted cutting contour stops at this attachment. The caption distinguishes the next general/special move according to whether the path meets a triangle or a vertex. Scan108 keeps endpoint labelsx₀,x₁ and oriented strandsλ,α,β,μ through one sweep. Scan109 is a sparse crossing-and-bent-path sketch. Scan110 traces several numbered local moves and return paths on reused computer output; no written rule establishes that every possible circuit is one of those drawn.

## Scans 111–115: multiplicity lengths, endpoint labels, and vertex preservation

The length scratchwork on111 includes the consistent identity

n−(ν+ν′−1)=(n−1)−(ν−1)−(ν′−1).

It also compares boundary pieces of length n−ν andν−1 and lists several candidate total counts, some canceled. These totals belong to different sketches and are not an asserted common formula. The signε is set to+1 when the special face is of vertex type, and−1 otherwise. The question “How to findε?” asks for an intrinsic recovery rule, linking this sheet to the earlier attempt to recover marked banks from the bare weighted map. The question remains unanswered here.

Scan112 is a full endpoint-tracking sheet. Its labels a,barred a, primed labels and triple labelsx,y,z follow the two sides of a crossing. The explicit warning is thatx and barred x need not lie on the same original line; the same holds forx′ and barred x′. This matters when comparing a boundary antipodism with continuation of named original lines. They cannot silently be treated as the same identification.

Scan113 compares local gluing choices. One destroys the old vertexs and exchangesD₁ withD₂. A second preserves the vertex and the line continuation, which the writer regards as attractive; however, the circuits around a hole still cannot be followed. A third again removes the vertex near the seam. The source therefore gives concrete reasons for preferring or rejecting local conventions, while keeping the global circuit problem open. The notation in the vertex-preserving continuation likely drops the original-line index in its target term, and is flagged.

Scans114–115 refine the transition-subdivision picture. Withα′,α″≥1 andγ≥2, the merged interval has lengthα′+α″+γ≥4. N denotes the number of four-valent green vertices on a face; adjacent sketches exhibitN′=N−1 andN′=N. The colored continuation on115 shows shortened chains of critical subdivisions and positive/negative transition markings on two joined disks. These are local cases of the changing reduced face order already discussed on052–054, not a proof that every supercritical case satisfies the ordinary reflection rule.

**Current primary coverage:** all supplied scans001–115 except absent011and099;113 authored page rows. Next unread:154_scan116.tex. Secondary material remains deferred.


## Scans 116–119: signed boundaries, uncertain strand continuation, and a canceled collar proposal

Scan116 uses colored half-boundary profiles to distinguish a marked positive critical point, two side signs ε₁ and ε₂, and profiles with zero, one, or two negative critical points introduced inside the displayed arc. These drawings fit the alternatives from052, but they add no written theorem and do not resolve the exceptional gluing convention. Scan117 makes the continuation issue concrete: four charts I–IV surround a quadrilateral, with boundary intervals a, b and their primed counterparts, and strands λ, μ and further Greek labels continued across the seams. Several labels are canceled and some continuation points bear question marks. This is a calculation still being decided, not a finished demonstration of trivial four-step transport.

The entire mathematical content of118 lies within a single deletion command. This scope matters: the subsequent prose paragraphs are also canceled, even though the typography may make them look like new paragraphs. The abandoned construction proposes a canonical collar C of K and replaces a face F by F₀*=F∖(F∩int C). It compares C, in an isotopy category, with tubular neighborhoods of lifted original lines in a lifted surface, and tries to recover an affine arrangement by cutting above an auxiliary pseudoline and adding critical pieces. The last paragraph of the same canceled draft revises the earlier assertion that an exceptional edge contains no L-vertices: it may contain several after the correction. That observation should be reported as part of this rejected construction, not silently installed as the definitive meaning of K₀ from044.

Scan119 returns to orientation transport. Its diagrams distinguish an ordinary transport sign α from a combinatorial sign β obtained through the polygon, and display candidate identifications between orientation torsors denoted ρ and ω at successive positions. Some parity expressions are incomplete, and several tuple indices are uncertain. The page supplies a record of what is being compared, but no complete new formula supersedes the earlier character calculation on061–064.

## Scan 120: the cell-count calculation and its normalization

Let sᵢ be the number of i-cells in the proposed completed cellulation. Under the stated four-valence condition, every vertex contributes four half-edges and every edge contributes two, hence

\[
2s_1=4s_0,\qquad s_1=2s_0,\qquad
\chi=s_0-s_1+s_2=s_2-s_0.
\]

The source writes χ=1−g, so its parameter satisfies

\[
g=1+s_0-s_2.
\]

This is a correct Euler-defect calculation once the chosen completion is a finite closed cellular surface and all vertex types have been counted. It does not by itself prove those geometric hypotheses. Nor should g automatically be called the usual genus: if the surface is closed and orientable of genus h, this g is 2h−1; if it is nonorientable with k crosscaps, this g is k−1. The source's normalization is retained rather than emended without evidence.

The faces are said to correspond to nonsupercritical relative positions. The vertices are counted in two classes: ordinary pairs (D,a), where a is a generization–generization inertia arc, and exceptional vertices indexed by vertex–edge flags of the original arrangement. In a stable arrangement of n projective lines, each line has n−1 edge segments, so there are n(n−1) edges and 2n(n−1) such flags. This explains the second displayed contribution. It remains necessary to verify that the particular completed gluing has exactly these cells; the ordinary and exceptional constructions have been revised several times. The scratch expressions (n−2)+(n−3)=2n−5 and 2(n−1)(2n−5) occur separately and are not enough to derive a global numerical Euler characteristic.

## Scans 121–126: geometric tests without a completed classification

The following six sheets contain no continuous verbal proof. Scan121 combines a lens of pencil-like arcs, local pivot pictures, a cube-like incidence diagram and a configuration labeled St₆. A label alone does not determine a theorem about six-line arrangements. Scan122 follows moving positions D₀,D₁,D₂ through pivots s₀,s₁,s₂, and compares rectangular cut charts, chord disks and paths along piecewise linear boundaries. These diagrams continue the search for compatible local transitions.

Scan123 includes a conspicuously self-intersecting orange trace in a disk with two marked boundary poles, followed by several smaller local replacements. Its uncertain label can be read as a negative verdict or as a symbol Nₘ; no definite conclusion is inferred from it. Scan124 places complicated orange traces against gray families of disk arcs, several of which share the two distinguished boundary endpoints. Darkened subsegments pick out possible routes through the drawing. The point that can safely be recovered is the comparison of candidate continuations; the page does not state that all those curves are pseudolines, all crossings are transverse, or a proposed foliation exists.

Scan125 gives two more explicitly numbered local circuits: the fifth displayed state is identified with the first. These furnish concrete illustrations of a four-step return for the pictured configurations, related to104–105. The remaining panels compare disks with pencils, distinguished paths and pivot moves. They do not prove that the local alternatives exhaust every exceptional case. Scan126 studies star neighborhoods: radial germs are surrounded by a thin, highly indented ribbon trace, then related to adjacent polygonal edges and selected band pieces. This is naturally read as regular-neighborhood and cutting data, but the absence of a written gluing law prevents extracting a new global surface theorem.

**Current primary coverage:** all supplied scans001–126 except absent011 and099;124 authored page rows. Next unread:154_scan127.tex. Secondary material remains deferred.


## Scans 127–132: detailed boundary experiments and a local interval comparison

The diagram run continues before the next conceptual restart. Scan127 labels corresponding intervals on a narrow strip p,p′ through z,z′, places paired crossings at selected positions, and follows several possible transverse strands. Its additional star neighborhoods, polygonal outline with gaps at marked points, and four-lobed thickening are further tests of local continuation. The boxed sequence σ₁,σ,σ₂,σ₀ is not yet a definition; its meaning is supplied later. Scan128 compares three adjoining rounded charts and several independently drawn strand-filled disks. Scan129 superimposes polygonal and star-shaped graphs, marking six dark quadrilateral crossing patches and comparing small vertex disks and open caps. The faint reverse-side printing and show-through are part of the supplied transcription, not mathematical premises.

All411 lines of130 were read in four bounded batches. Its upper-left open graph, central pair of indented disk charts, upper-right pair of tangent disks, two lower-left disks, single pencil chart and lower-right retraced boundary are distinct panels. Hatched bands and dark marked pieces record potential collars and seam choices. There is no verbal statement from which a common equivalence or a global extension theorem can be extracted. The drawings are evidence of the sustained testing of conventions, and should appear in the reconstruction as such, rather than disappear because they are large.

Scan131 contains a small explicit calculation. For interval counts written α,β,σ, the two halves contribute

\[
\frac{\alpha+\sigma+1}{2}+\frac{\beta+\sigma+1}{2}
=\frac{\alpha+\beta+2\sigma+2}{2}.
\]

The comparison count is α+β+σ+1. Subtracting the displayed sum gives (α+β)/2. Thus the suggested inequality is equivalent to α+β≥0, and a difference at least1 requires α+β≥2. The sheet does not fully identify which arc classes are being counted, nor prove that each half-count is integral. Those geometric and parity hypotheses must be supplied before using this as an enumerative result. It resembles the earlier comparison of ordinary arcs outside two privileged portions, but it does not explicitly identify its α,β with those older variables.

Scan132 labels boundary points and transported positions in much greater detail. One disk follows1 through10 and writes11=1; other panels use primed points and a distinguished inserted0,0′ pair. A rectangular strip lists the two orders1,…,5 and1′,…,5′. The separate indexed circle writes ζₙ₋₁=ζ′₀, and later lines list powers of u beginning at uⁿζ₀ and refer to uⁿ⁻¹. These are attempts to encode the shift caused by passing a critical position. The one unambiguous size calculation is2(n−1)+2=2n: the uncertain sign in its transcription must be minus. Another diagram's40 is very probably10, given the surrounding complete sequence. The differing endpoints of the power lists remain unresolved scratchwork; they are not enough to assert one globally consistent monodromy formula.

## Scan 133: spindle torsors and reversal of a circuit

A spindle is treated as a bigon with two banks and two ends, attached to a critical relative position together with a chosen contact vertex. Let a be the two-element torsor of banks and σ the two-element torsor of ends. Let Ω denote its orientation torsor. Here ∧ is the contracted product of two \(\mathbf Z/2\)-torsors: simultaneous reversal of the two inputs represents the same output. A bank and an end orient the spindle, giving

\[
\Omega\simeq a\wedge\sigma.
\]

The local ambient orientation torsor Ω′ at the spindle's vertex is identified with Ω∧σ, hence with a. Choosing one bank D trivializes a and identifies Ω with σ and with the orientation torsor ω of that chosen line. These are identifications dependent on the stated extra choices. The last paragraph of the sheet also describes a spindle orientation together with a distinguished end; that retained end is necessary when comparing Ω with Ω′. It would be incorrect to discard the end and simply identify the two torsors.

The long second drawing follows an eight-state circuit D₁,…,D₈,D₉=D₁. Its starting data are a nonstable position D, a contact point s∈S_D, a choice of one-step generization or bank ρ at s, and an orientation ω of D. The latter orders the successive triangle sweeps. Given ρ, ω determines an ambient orientation ω̄ at s. Reversing both ρ and ω reverses the circuit, while preserving ω̄. This is the interpretation assigned to σ₂ on frames. The source alternates the descriptions “critical position” and “nonstable starting position” on this sheet, so the exact permitted range of D must remain attached to the local construction; the formula is not a justification for identifying every earlier type of critical completion.

## Scans 134–136: four involutions and the proposed cell dictionary

Scan134 is a collection of small line arrangements and disk tests with region labels3,4,5. Those labels have no accompanying definition on the page. They can support the account of the small examples under exploration but cannot establish a general chamber enumeration.

Scan135 continues the spindle interpretation by calling (D,ω̄,ω) a pinning of the corresponding bigon. It first asks whether σ₀ is the operation opposite to σ₂ on the two distinguished elements of a frame, then rejects that identification. The relevant operation is instead σ, central symmetry about the frame's origin. Four involutions are now arranged in the order

\[
\sigma_1,\ \sigma,\ \sigma_2,\ \sigma_0,
\]

with consecutive pairs commuting. This means the three indicated adjacent commutators vanish; it does not say all six pairs commute. The usual noncommuting face/vertex rotations are still available.

The quotient by σ₁ is tentatively interpreted through an angular sector associated with a stable relative position and two closed triangles described as anticonsecutive. Sweeping the two triangles produces two quasistable positions, each with a line orientation and an ambient orientation at its contact vertex. A chosen orientation of the intervening bigon induces those orientations. On the local spindles σ₁ is called central symmetry. The larger orbit quotient by the pair (σ₁,σ) still requires interpretation, and the final correspondence table is tentative. Thus the page gives several precise local actions but not a finished global flag system.

Scan136 repeats the consecutive commutation relations and proposes the following cell dictionary: stable positions are faces, semistable positions are edges, and critical positions are vertices. Oriented cells retain the corresponding line orientation. A frame is written (D,s,ω,ω̄), where D is critical, s∈D∩S, ω orients D, and ω̄ orients the ambient surface at s. The map from such frames to oriented stable faces is begun and then stops after saying that the stable position is to be obtained by a procedure. No procedure is actually completed on the sheet. This is an important boundary between the proposed combinatorial data and the missing reconstruction map.

**Current primary coverage:** all supplied scans001–136 except absent011 and099;134 authored page rows. Next unread:154_scan137.tex. Secondary material remains deferred.


## Scans 137–140: testing the frame iteration and a finite permutation model

Scan137 follows a much longer chain of positions than the earlier four-step examples. The lower drawing lists D₁ through D₂₀ and repeatedly traverses the old contact labels s₁,…,s₅,s₆=s₁. Later passes insert additional pivots t₂ and t₃. An upper panel explicitly identifies D₅ and D₁₉, but the terminal return in the bottom row remains marked with a question. This is useful evidence of what the iteration has to control: a sweep can expose extra pivots, so the first pass through the original contacts does not establish a uniform circuit length. The page does not furnish a completed periodicity or convergence argument.

Scan138 specifies the frame data more clearly. The moving position has specialty at least2, is oriented, and carries a chosen old vertex s together with an orientation of the ambient surface at s. The latter is also described as a bank of the punctured line D∖{s}. This is consistent with the earlier need for two independent sign choices. The sheet identifies σ₂ with reversal of the line orientation and again leaves σ₀ unresolved. Its lower long lens is explicitly labeled a crossing spindle. The many intermediate chord diagrams supply local tests, not the missing definition of σ₀.

Scan139 is a diagram of the four involutions and their orbit constructions. It displays the six unordered pairs

\[
(\sigma_1,\sigma),\ (\sigma_1,\sigma_2),\ (\sigma_1,\sigma_0),\
(\sigma,\sigma_2),\ (\sigma,\sigma_0),\ (\sigma_2,\sigma_0),
\]

together with the associated products and arrows from the single-involution quotients. The distinction between quotienting by the group generated by a pair and following the orbit of its product remains essential: they do not carry the same orientation data. The diagram does not identify every quotient with a geometric cell class.

Scan140 gives an entirely explicit four-state example. Write the states as a⁺,a⁻,b⁺,b⁻, the two banks of each of two displayed edge pieces. Then

\[
\begin{aligned}
\sigma'&=\sigma_0=\sigma_2=(a^+\ a^-)(b^+\ b^-),\\
\sigma_1&=(a^+\ b^+)(a^-\ b^-),\\
\sigma&=(a^+\ b^-)(a^-\ b^+).
\end{aligned}
\]

These are the three nonidentity elements of the Klein four group, so σ and σ′ commute and σ₁=σσ′. For example, σ′ sends a⁺ to a⁻ and σ then sends a⁻ to b⁺, exactly as σ₁ does. The same calculation works on the other three states. A proposed new triple is (σ′₀,σ′₁,σ′₂)=(σσ′,σ′,σ). The surrounding spherical sketches mark−1,0,+1 and∞, suggesting a small model for a subdivision or change of presentation.

The sheet also writes one vertex, one face and two edges next to these four bank states. This should not be turned into an Euler-characteristic assertion about an ordinary closed cellular map without further definitions: ordinary complete barycentric flags include both endpoint and side choices, whereas these states were explicitly introduced only as banks. The algebra of the four permutations is secure; the intended geometric normalization is not supplied in full.

## Scans 141–145: named sweep paths, a quartic count, and wiring orders

Scan141 tracks eleven successive moving-line traces through a fixed picture with old strands labeled A through G and a marked central point o. Individual intersection labels record persistence: for example a₈=a₉=a₁₀, and b₋₁=b₁₀. Thickened segments indicate selected pieces of the successive detours. A smaller rectangular chart shows five levels through the same strand names. The labels make this a concrete test of the sweep mechanism, but there is no written claim that the test proves termination or covers all relative positions.

Scan142 continues the local comparison of D,D′,D″ and places two combinatorial expressions at the foot of the sheet. Their simplification is

\[
\binom{\binom n2}{2}-n\binom{n-1}{2}
=\frac{n(n-1)(n-2)(n-3)}8
=3\binom n4.
\]

One precise interpretation is available independently of the uncaptioned diagram. Regard the \(\binom n2\) unordered pairs of old line indices as the edges of Kₙ. There are \(\binom{\binom n2}{2}\) unordered pairs of distinct edges. Those sharing a vertex are counted exactly once by n\(\binom{n-1}{2}\). The remainder is the set of unordered disjoint edge pairs. Each four-element set of indices has three pairings, giving3\(\binom n4\). Thus n=4 gives3, n=5 gives15 and n=6 gives45. This proves the arithmetic and explains the leading term n⁴/8.

In the straight-line dual-plane picture, the same count can enumerate pairwise crossings of joins of the dual points away from those points, provided the joins have no unintended triple concurrence and the initial points have the relevant general-position properties. Without that extra condition, several disjoint edge pairs can produce the same geometric intersection; the formula then counts pairs with multiplicity rather than distinct vertices. The source does not spell out those genericity conditions on142, so they cannot be silently assumed in a later global count.

Scan143 turns the pictures into wiring diagrams. A small rectangular boundary model lists A,…,H on one side and H,…,A on the other. The larger seven-strand chart follows eleven marked levels and ends, as written, in G,A,E,D,C,F,B. This is a different test, not the full reversal displayed in the smaller idealized model. Another panel puts the two circular orders on the rims of a cylinder; a final partially drawn grid and branching arrow diagram track only some successor paths. Scan144 then isolates local two-pivot detours, comparing a direct route and a bent route, with two differently colored dashed alternatives in the last panel. No general equivalence is stated.

Scan145 makes the successive orders particularly explicit. The first six rows read

\[
\begin{gathered}
ABCDEFG,\quad ABCEDGF,\quad ABCEGDF,\\
ABCGEDF,\quad ABGCEDF,\quad AGBCEDF.
\end{gathered}
\]

The first change simultaneously interchanges D,E and F,G; the following changes move G past D, then E, C and B through adjacent exchanges. Afterward the sheet circles a block transcribed alternately as AG or GA, highlights changing blocks among B,C,E,D,F, and branches the arrows at crossings. The last displayed order is GAEDCFB, with one uncertain letter. These later rows are retained as a partially resolved calculation, rather than forced into a unique permutation algorithm. The lower diagrams show the local directed crossing network responsible for the simultaneous exchanges.

**Current primary coverage:** all supplied scans001–145 except absent011 and099;143 authored page rows. Next unread:154_scan146.tex. Secondary material remains deferred.


## Scans 146–150: extended wiring tests and directed blocking pictures

Scan146 gives another large disk drawing with seven old strands A through G and many candidate pole-to-pole moving arcs. Red arrows and numbers1–19 select a directed network. To its right, a rectangular wiring chart records adjacent transpositions σ₁,…,σ₆. This notation denotes swaps of neighboring strand positions; it must not be confused with the earlier frame involutions σ₀,σ₁,σ₂. Several operations are uncertain or deleted. Reading the first chart's written operations as

\[
3,4,5,(2,6),1,2,3,4,(3,5),(2,6),3
\]

and applying them successively to ABCDEFG gives

\[
\begin{gathered}
ABDCEFG, ABDECFG, ABDEFCG, ADBEFGC,\
DABEFGC, DBAEFGC, DBEAFGC, DBEFAGC,\
DBFEGAC, DFBEGCA, DFEBGCA.
\end{gathered}
\]

The lower continuation is headed DFBEGCA, which is the penultimate state in this literal calculation; it can therefore overlap the preceding chart rather than begin after its last swap. Its final displayed order is GFEDCBA, but its written operation labels do not by themselves yield that order: some labels are canceled or uncertain, and the actual paths include additional crossings. The finite calculation checks the legible word, not the entire drawing. There is no basis for treating the sheet as a proved universal sorting or sweep algorithm.

Scan147 returns to several round charts, with old chords and dark or red paths joining marked poles. A nearly empty oval, a larger multiply traced disk, two lower strand pictures and a highlighted boundary portion compare local choices. Scan148 greatly enlarges this experiment: a dense pencil picture carries a directed crossing graph, with labels1–19, repetitions at several different points and an explicit17=1. A small three-line crossing with two hatched sectors and a separate unlabelled arrow network occupy the right margin. The labels describe the intended stages and repetitions of the test; they do not supply a proof that every directed circuit has the stated period or that every choice yields the same endpoint.

Scan149 combines a small arrangement of crossing lines, a pole-to-pole family inside an oval, faint broken angular constructions and a long dashed moving line through several marked multiple vertices. A rotation arrow at one vertex singles out a local blocking direction. Scan150 uses related lens and chain-of-loop pictures. Its central two-pivot example distinguishes two colored dashed detours and marks small triangular sectors. Other panels show a quadrilateral between two marked points and narrow pairs of arcs. None of these five pages supplies an additional verbal theorem. All printed job headers and accounting tables have been read but are excluded from the mathematical reconstruction.

## Scan 151: the endpoint obstruction is stated explicitly

The source writes \(X^*=\operatorname{Rel}(\underline\Sigma)\) for the intended cellular surface. A proposed vertex ρ corresponds to a critical position Dρ and has old contact set \(S_\rho=D_\rho\cap S(\Sigma)\). Its outgoing arcs are indexed by pairs (s,ω), where s belongs to this set and ω is the relevant local orientation. The associated semistable position gives an edge \(a_{s,\omega}\). After choosing a surface orientation, its dual edge is directed so that the pair of tangent directions is positive; that dual direction passes from the left stable generization to the right one.

The important limitation follows in the prose below the diagrams. The local faces incident to a semistable edge and their edge circuits are regarded as understood. The difficult part is determining the edge's two endpoint vertices; the source itself adds a question mark to “two.” The orientation correspondences exchange the roles of the moving line and the parameter surface:

- An ambient orientation along the parameter edge aL corresponds to an orientation of the moving line L.
- An orientation of aL corresponds to an ambient orientation at the old contact s on L.
- A bank of the moving line therefore corresponds to a bank of aL, hence to an incident stable face.

These are local torsor correspondences, not a proof of the global surface. One would like to obtain the endpoint of an oriented aL by blocking L around s in the direction determined by the chosen local ambient orientation, or equivalently by the appropriate bank of L minus s. The source then states that several natural blocking choices exist and that it is not certain that any works. Thus later exposition cannot cite this sheet as having constructed the endpoint map: it identifies exactly the missing global compatibility needed for the proposed stable/semistable/critical cellular dictionary.

## Scans 152–153: small examples and the spindle proposal

Scan152 is a large collection of circular arrangement tests, often with banks highlighted in green and regions labeled3,4 or5. Some panels have an ordinary transverse triple of chords, others include repeated bends or a central pencil; the lower half contains additional small arrangements and an unlabelled radial fan. The labels are local data rather than a universal face-degree bound. No explanatory text identifies every example or states a classification.

Scan153 develops the spindle idea in prose. Its upper long lens carries candidate dashed routes and directed edges between old vertices. A note says that even after adding adjacent spindles the arrow graph remains disconnected, because it has a noncontractible component described as a spindle boundary. This statement concerns the graph in the construction; it does not contradict connectedness of a completed surface, and the source does not prove a global graph decomposition here.

Three spindle types are distinguished. A corridor has both banks supracritical. A semi-corridor has exactly one supracritical bank and is also called unilateral. The remaining type is ordinary. The numbering accidentally repeats3 for the second and third items; the mathematical distinction is clear.

The later definition takes a component C bounded by two distinct pseudolines D,D′ such that adding both to Σ again gives a pseudoline system, their intersection is an old vertex s (written with antipodal signs in the lifted picture), C is a corridor for a modified arrangement whose subscript is not legible enough to reconstruct securely, and both banks are critical for Σ. The source states that criticality means that every contraction arc on a free bank is attached to a vertex, and that every vertex on one bank is connected inside the spindle to a vertex on the other. It asserts a bijection between isotopy classes of these spindles and semistable relative positions. It also says that, outside the trivial cases, the isotopy classes of the two banks determine the spindle.

The corridor condition and criticality are substantial restrictions: an arbitrary pair of intersecting pseudolines and a component of their complement is not automatically one of these spindles. Because the modified-arrangement subscript is uncertain and no full inverse construction is supplied on this page, the asserted bijection remains a construction claim awaiting clarification and proof. This caution agrees with151, where the endpoint operation is explicitly not settled. Nor should the source's type-I/type-II references here be silently identified with the differently named exceptional arrangements of cote80.

## Scan 154: principal specializations and the local cube

Let D be a nonprincipal relative position with at least two old contacts, \(S_D=D\cap S\). The page asks whether every principal, hence critical, position passing through S_D is a specialization of D. The question is not answered. For a principal specialization D′ indexed by δ, the extra contacts \(S_{D'}\setminus S_D\) carry orientation arrows pointing toward δ; old contacts in S_D also acquire traversal directions. The assertion is that these arrows, once δ is fixed, determine D. This is a proposed recovery rule, not a proof that every principal position through S_D occurs.

The stable generizations are described as the vertices of a canonical cube of dimension ν, with semistable generizations as its edges. Here the intended ν is the number of old contacts being independently resolved. The local mathematical mechanism is straightforward under that interpretation. Choose pairwise disjoint small disks about the contact points. In each disk the moving curve crosses a central star of old branches; avoiding the center gives two local bypasses, one on either side. Each old line is crossed once by either bypass. A choice at one disk does not affect the choices in the others, so the complete resolution choices form a product of ν two-element torsors. Keeping one contact unresolved while resolving all others produces an edge of this product cube. Consequently the counts are

\[
V=2^\nu,\qquad E=\nu2^{\nu-1}.
\]

This verifies the local resolution count and explains why no preferred identification with {0,1}^ν is required: the cube is a product of two-element sets, with its coordinate labels given by the contacts. Calling these all stable generizations uses the source's intended local specialization notion; it does not solve the earlier global principal-specialization question. The last phrase about a product of diagonals of a convex or star-shaped polygon of degree2ν is not developed enough to supply a further construction. The uncertain trailing plus in the printed exponent2^{ν+} is incompatible with the complete cube count and is flagged as likely spurious.

**Current primary coverage:** all supplied scans001–154 except absent011 and099;152 authored page rows. Next unread:154_scan155.tex. Secondary material remains deferred.


## Scans 155–156: elementary sweeps and the limits of the local tests

Scan155 separates three elementary band moves. In type I₁, a single old vertex a lies on one of the two proposed positions, and no other old vertex or old-line trace occurs in the depicted region except the lines through a. The move is asymmetric and position1 is explicitly declared noncritical. In type I₂, two vertices a,b occur on opposite banks, with their joining trace among the old lines; the move is symmetric and position1 is critical if and only if position2 is critical. Type I₃ has two contacts a,b on one bank and c on the other, linked by the indicated traces. The picture is asymmetric but the criticality equivalence is still asserted. These statements require the written absence of all other vertices and all unpictured line traces in the band: they are not unrestricted local replacements in an arbitrary arrangement.

The sheet then illustrates type Iₙ with n=7, an alternating chain of contacts along the two banks, and identifies the odd case as asymmetric. The caption calls this an elementary sweep between critical positions. A general proof that the alternating chain preserves criticality is not written here. In particular, the exceptional behavior of I₁ must not disappear under an unqualified assertion for all odd n.

Scan156 contains a large collection of detailed tests of these band patterns. Its upper long family has directed paths through a succession of marked crossings and a second lens joining two fixed endpoints. The middle panels include an alternating zigzag between opposite banks, small crossing detours and a horizontal trough compared with an oblique crest. At the foot, several profiles place old vertices on one or both banks. The final panel labels a on the upper bank and b,c on the lower bank, explicitly requiring no other old vertices in those respective regions. All294 lines, including the long Bézier paths, were inspected; the sheet gives geometric examples and supporting restrictions, not a missing general induction or uniqueness argument.

## Scans 157–158: two sign conventions and dual triangles

Scan157 returns to the flag algebra with the relations

\[
\rho_s=\sigma_2\sigma_1,\qquad
\rho_f=\sigma_1\sigma_0,\qquad
\rho_s\rho_f=\sigma.
\]

Because σ₁ is an involution, the product on the left reduces to σ₂σ₀. The displayed action on the local tuple makes this identity concrete:

\[
\begin{aligned}
\sigma(D_0,\beta^*,\omega^*)&=(D_0,-\beta^*,\omega^*),\\
\sigma_0(D_0,\beta^*,\omega^*)&=(D_0,\beta^*,-\omega^*),\\
\sigma_2(D_0,\beta^*,\omega^*)&=(D_0,-\beta^*,-\omega^*).
\end{aligned}
\]

The three operations commute on these sign coordinates and form a Klein-four action. The fourth operation σ₁ is illustrated by movement to a neighboring triangle configuration, with two alternatives drawn. The upper panels also show the vertex and face rotations; the face-rotation picture passes through a stretch called free of triangles. These examples do not yet define σ₁ on every possible relative position.

The torsor convention is explicit. In one picture the triple(α,β,ω) is associated and satisfies \(\omega=\alpha\wedge\beta\). In the starred comparison the analogous triple is declared unassociated, with \(\omega^*=-\alpha^*\wedge\beta^*\). Here the wedge is the contracted product of two sign torsors, not the Cartesian product. The prose says that σ₀ reverses α while preserving the ordered bank data σD,σD′ and β. It says that σ₂ interchanges those bank data, reverses β and preserves α. These are compatible local descriptions once the change of convention between the two pictures is retained; dropping the minus sign would create an artificial contradiction.

Scan158 explains the related point–line duality convention. For dual real projective planes X and X̌, a triangle T and its dual T′ carry corresponding orientation choices. Such a choice determines orientations of the supporting projective lines and local orientations of the planes at the vertices, and the intended correspondence matches the orientation at a point with the orientation of its dual line. The two large triangles make this rule visible with labels1,2,3 and opposite local arrow conventions. The small comparison again declares(α,β,ω) associated and(α′,β′,ω′) unassociated. The lower five-point dual configuration and three parallel transverse positions provide additional local tests.

This is a compatibility prescription for orientation torsors, not an assertion that the whole real projective plane is orientable. Nor does it equip every pseudoline arrangement with the literal linear dual plane: the straight-line duality here serves as a comparison model for the more general combinatorial construction.

## Scans 159–162: boundary matching and a canceled exceptional correction

Scan159 uses rectangular and rounded versions of a three-strand chart, tracking u,v,u′,v′ and the marked banks a,b′,a′,a. A lower thickened junction compares several continuations through a common meeting region. The uncaptioned paths should be retained as matching tests; the fact that a curve can be drawn across these local charts does not prove that the global quotient has the required vertex links.

Scan160 is dated1January1984, but the **entire leaf is crossed out** by two diagonal strokes. Its mathematical proposals must therefore be recorded with that status. The text first corrects an earlier preimage formula to

\[
\varphi^{-1}(X_1)=L\cup K_0,
\]

with the exact decoration on X₁ uncertain. The exceptional circles K₀ are included as well as the red graph L. It then chooses a principal branch δ at a multiple L-vertex s in an exceptional face and proposes that the remaining branches meet a common boundary point t on K₀, with symmetric multiplicity. A further symmetry statement concerns L-vertices on ordinary edges incident to an exceptional vertex. The bank rule takes the bank opposite the face on most ordinary edges, and the bank of the unstable face for an ordinary edge through an exceptional vertex. Finally, to recover the relative position from the boundary of an inflated face, the exceptional boundary arc should first be replaced by a parallel path inside the face.

These are substantial attempted repairs to the earlier φ-and-exceptional-face picture. Their deletion means they cannot be promoted to final theorem hypotheses or used silently to repair the uncanceled pages. They do, however, document why simply writing L=φ⁻¹(X₁) throughout the exceptional region was not secure.

Scan161 gives further explicit boundary matching examples. An upper crossing network names strands1–5 and their primed counterparts, with a distinguished moving strand0. Paired fan pictures label a,a′ and b,b′, and a rectangular assembly moves selected strands between the two fans. The lower charts retain x,x′,y,y′ and an additional attempted continuation to z,z′. Some labels are uncertain or overwritten. These are precise local diagrams but no text establishes that their proposed matches determine every global endpoint.

Scan162 starts with a small disk of chords and a larger five-strand disk containing seven shaded regions. It compares a fan with several oval and half-disk models, retaining opposite bank labels a,b and ordered boundary indices2,3,4,5 and their primed versions. Lower drawings compare orientations α,β and ω on paired caps and then draw interlaced strands in a skew rectangle. No new proposition accompanies these examples. They remain part of the effort to understand bank transport and the exceptional gluing, consistent with the earlier explicit uncertainty rather than resolving it by themselves.

**Current primary coverage:** all supplied scans001–162 except absent011 and099;160 authored page rows. Next unread:154_scan163.tex. Secondary material remains deferred.


## Scans 163–166: marked boundaries, signs and exceptional channels

Scan163 contains two joined lobes with hatched regions and thick crossing bands, followed by a round chart whose strands are indexed0–5 and their primed partners. A large faint oval at the right compares boundary orders1–5 on one side with5′,4′,2′,3′,1′ on the other. The different order of2′ and3′ is part of the supplied drawing and should not be corrected without further evidence. A lower rectangular cap model continues four dark tracks through a lens-shaped joining region, with dashed alternatives outside. These pictures provide concrete tests of gluing and strand continuation, but no verbal claim makes them a proof that all vertex links close correctly. All350 lines of the page, including hatching and faint retraced contours, were read in both versions.

Scan164 draws a long crossing network with seven marked crossing neighborhoods. Each has two outgoing arrows and a short local sector stroke. Six plus signs and five minus signs occur along the drawn strands. The lack of a legend matters: the symbols alone do not specify a signed incidence graph, a parity law or a rule that can be transported to a different arrangement. They can support a discussion of the experiments with local turning choices, but not a theorem about global orientations.

Scan165 compares several colored crossing replacements. Green diagonals and orange transverse branches carry marked blue pieces, with hatched sectors and black dashed reroutes around their meeting points. Joined two-lobe and single-lobe pictures label D and D′ and compare a short seam with an exterior dashed boundary. A small rectangular model retains x₀,x,y,y₀ and x₀′,x′,y′,y₀′. Further isolated pieces label u₀,b,u,y,a,x₀, and the bottom panels compare disjoint detours of a baseline around the old vertices a and b. The repeated endpoint labels make these more informative than unmarked sketches, but they still do not select a single global seam convention or prove uniqueness.

Scan166 is the one page in this group with an explicit conceptual caption. Its large channel diagram combines a wandering green network, orange local stars and hatched regions, selected dark routes, marked blue boundary pieces and a long yellow transversal. The caption proposes a correspondence between the blue marked boundaries and unstable exceptional edges, identified by the yellow highlighting. The heading can be read as “Canali” or “Canaux.” The supplied prose does not define the domain and codomain as sets of isotopy classes, say how the correspondence handles endpoints, or prove that it is bijective. It records the intended geometric relationship and its color convention. Printed computer-account material on the reused paper has no mathematical role here.

## Scans 167–170: further tests of the channel and bank correspondence

Scan167 tests these markings in two large circular charts. Thick green rim portions distinguish banks, orange strands cross or bend through marked contacts, and yellow regions include triangles as well as a larger polygonal region. In the first chart a black dashed polygonal route closes around several interior contacts and also has branches reaching the boundary. The adjacent long strip has five green posts and four intervening cells, with alternating lens and crossing patterns. These are local models of the proposed correspondence. Their presence does not establish that each drawn curve is an admissible pseudoline in a globally completed arrangement; that would require checking the full incidence and endpoint conditions separately.

Scan168 extends the comparison through several disk and rectangular charts. A particularly explicit fan labels three transverse positions D,D′,D″. Four upper arcs are ordered3,2,1,0 from top toward the central edge, while the lower arcs are ordered0,3,2,1 from that edge downward. This shows a nontrivial ordering comparison and must not be silently replaced by simple reversal. The neighboring strip has blue endpoint markers and partially uncertain indices. The lower half of the leaf contains two more disks with highlighted triangular and larger polygonal regions, followed by a three-cell strip with zero labels along selected arcs. A final small grid selects dark segments from a green network. There is no accompanying formula identifying these examples as powers of one universal permutation. All293 lines were read, including the repeated printed job banner between the upper and lower figures.

Scan169 centers on a large many-strand disk with numerous highlighted regions, paired blue boundary marks and one thick green bank. Several boundary traces have α-indices, but a number of them are explicitly uncertain; even the apparent equality α₈=α₀ has an uncertain first index. It would therefore be unsound to extract a definitive orbit period from this panel. At the right, a vertical chain of circular charts is drawn, and one intermediate chart with two red strands is explicitly deleted and overwritten. The chain cannot be treated as an uninterrupted completed proof. Below are a fan based at one point and a local crossing comparison labeled a,b,a′,b′, with an alternate dashed bank. The latter shows how a proposed detour changes the local approach to the crossing, without resolving the global circuit problem.

Scan170 compares two large disk configurations with many shaded regions. Each distinguishes seven black marked contacts from additional green boundary marks. Dashed paths perturb the bank near several contacts; in the second chart a long stretch of the outer boundary is especially emphasized. Blue short segments mark selected local boundary pieces. These drawings are compatible with the ongoing study of the channel correspondence, but there is no prose specifying an isotopy between the two whole diagrams, an invariant preserved by the comparison, or a proof that all exceptional endpoints have been accounted for. A small isolated pencil stroke at the foot is also part of the supplied page and contains no additional mathematical statement.

**Current primary coverage:** all supplied scans001–170 except absent011 and099;168 authored page rows. Next unread:154_scan171.tex. Secondary material remains deferred.


## Scan171: a late abstract axiom system

After two large diagrams decorated with local crossed symbols, short transverse marks and selected blue pieces, scan171 writes a more systematic candidate definition. The setting is a surface X with boundary and cellular graphs K and L. The text is partly uncertain, but its main requirements can be reconstructed without silently supplying a realization theorem.

1. Every interior vertex of K has degree four, and a vertex on the boundary has degree one. Passing straight through opposite branches at each interior crossing gives an immersed topological one-manifold K′, its normalization or “unfolding.” Boundary endpoints are allowed.
2. The two-sheeted cover of K′ consisting of its local banks is supplied with a section. This is a chosen continuous bank along every component, not a consequence of degree four alone: a one-sided immersed component would obstruct such a section. The notation distinguishes K′ from its bank cover only imperfectly in the transcription.
3. Every vertex of L has even degree. The intersection K∩L is finite, and at an intersection every branch of K crosses every branch of L. The phrase after finiteness is uncertain; it is not safe to infer an additional unnamed local regularity axiom from it.
4. On each K-edge there is exactly one vertex of L, with incidence multiplicity written ν_a or ℓ_a. Other intersections of that edge with regular points of L are not ruled out.
5. At an interior K-vertex s, the numbers of L-intersection points along its four outgoing edges, counted to a distinguished endpoint, agree; the common number is ν_s or ℓ_s. The literal transcription calls that endpoint a K-vertex. The immediately preceding condition and the final weight formula strongly suggest that the intended endpoint is the unique L-vertex on the edge. This likely repair is flagged, not silently adopted as established text.
6. Either an interior K-vertex s avoids L, or s is an L-vertex of “incident order2,” a phrase whose exact convention is uncertain. The sheet defines ε_s=0 in the former case and ε_s=1 in the latter. It would be premature to replace “incident order2” by graph degree two: elsewhere incidence multiplicity and total branch number differ by a factor of two.
7. For every K-face F, the sheet requires the common total

\[
\sum_{s\in S(K)\cap\overline F}(2\nu_s+\varepsilon_s)
+\sum_{a\subset\overline F}\nu_a=2n,
\]

with n independent of F. The letters ν and ℓ remain alternative readings in the source.

The form of the last expression is meaningful. At a corner s of a face, the two adjacent edge portions contribute ν_s intersections each, with an additional contact ε_s at s itself; each distinguished L-vertex on a K-edge contributes its multiplicity ν_a. This explains why the likely L-endpoint reading in condition5 fits the intended decomposition. It does not settle the literal text. For a face whose attaching walk visits an edge or vertex more than once, the sum must be interpreted with boundary-incidence multiplicity, or regularity hypotheses must be added; a set-theoretic sum over the closure alone would lose repetitions. No such qualification is explicitly written here.

This axiom list is a genuine abstraction of the earlier colored pictures. It still does not give a converse saying that every system satisfying these conditions arises from a pseudoline arrangement, a proof that the proposed construction always satisfies them, or the missing global endpoint rule from scan151. The diagrams contain numerical labels21, an uncertain27/17,12,24,17,12,14,15, but no legend identifies these as face weights or counts. They therefore cannot be used to verify the displayed formula numerically.

## Scans172–175: numbered bank assemblies and peripheral completions

Scan172 contains a ten-strand disk with twenty boundary labels0–9 and0′–9′, nested inside a larger marked disk. Its initial written cyclic list begins3,2,1,0,4,5,6,7,8,9,0′,1′,2′,3′,4′,5′,6′,7′,8′,9′. A second large disk compresses several endpoints to common poles. The later written order begins1′,2′,3′,0,4′,5′,7′,6′,8′,9′,0′,3,2,1,4,5,7,6,8,9. The6/7 interchange is explicitly corrected in one occurrence and repeated in a later line, so it is part of the mathematical experiment rather than a typographical order to normalize away. Brackets select different subintervals of these lists. At the foot, a corridor compares several nested arcs and a central crossing labeled6,7, with blue marked side banks. Numerous labels there remain uncertain. The page supplies no general rule identifying the whole transformation as a reflection, a fixed rotation or an arbitrary generator of the dihedral group.

Scan173 includes printed computer banners and faint isolated strokes, all of which were inspected but have no mathematical content for the reconstruction. Its substantial drawings compare a small two-crossing detour, a long band with alternative dashed banks, and three adjoining disk-like charts whose strands continue across two thick green seams. Blue marks select boundary pieces, and yellow regions distinguish several local cells. There is no new proposition or proof attached to these examples.

Scan174 is an extended cyclic assembly. Eight thick inner bank pieces alternate with paired green arcs; sixteen radial attachments lead toward a ring of peripheral lobes, whose outer boundaries are dashed. The upper portion is worked out in greatest detail, with highlighted triangular sectors, multiple strand continuations, local direction arrows and labels0–7 and primed counterparts. Some continuation paths are dashed or retraced. Smaller drawings at the side compare a disk with several chords and a common-pole resolution that reverses the order1,2,3 to3,2,1. The final row also displays a6/5 interchange within a seven-symbol comparison. The full358-line description was read. The large assembly suggests how peripheral pieces might be fitted around a central chart, but the absence of a precise quotient rule prevents deriving a closed surface, a monodromy representation or a global equality of labeled circuits from the picture alone.

Scan175 varies the sizes of these constructions. An upper five-strand disk carries labels1–5 and their primed partners with a few attached peripheral arcs. A larger four-strand chart is surrounded by sixteen lobe-like green arcs, thick radial attachments and selected blue banks. Smaller pictures show a three-strand disk, a disk with additional dashed alternatives, and a partly drawn chain of peripheral caps around another small arrangement. At the foot are a cube-like drawing and a six-sided model with internal diagonals and hatching. These remain uncaptioned comparison models. In particular, the presence of a cube-like sketch cannot by itself be identified with the full generization cube asserted in scan154, since no vertices, dimensions or correspondence are specified here.

## Scan176: the closing circuit test and the surviving gap

The final supplied page opens with the explicit four-step chain

\[
1\xrightarrow{\mathrm{sp\acute ec}}2
\xrightarrow{\mathrm{g\acute en}}3
\xrightarrow{\mathrm{g\acute en}}4
\xrightarrow{\mathrm{sp\acute ec}}5=1.
\]

Two labels are uncertain in the transcription, but the intended specialization/generization pattern is clear from the alternatives given. The large corridor below numbers the corresponding positions1–4 and marks the return as5=. This is consistent with the earlier ordinary four-step tests. It is not a proof that every exceptional or global circuit has this period.

The remainder compares a pair of opposed local detours, a seven-strand disk with highlighted regions, small band and rectangular attachments, and a much larger three-lobe construction. The latter explicitly labels D₀,D₁ and Δ on several branches, and it interchanges α and β in the central band. One Δ-label is uncertain between an equality and an approximate relation to0; no theorem should depend on choosing between these readings. The bottom-right hatched strip compares a horizontal green bank with an oblique red trace and several solid or dashed transversals, marking two selected intervals in black. These local illustrations are part of the same search for compatible endpoint and bank transport rules. The file ends with these diagrams, not with a statement resolving the outstanding construction problems.

## Primary-reading completion and scope

Every supplied French page of cote154 has now been read in full together with its available English counterpart. There are174 supplied pages:001–010,012–098 and100–176. Scans011 and099 are absent;001 has no English counterpart. Large diagram pages were read in bounded, nontruncated segments, including all path, label, cancellation and margin data. The page-level register now has174 authored entries. Purely administrative print, blank material and uncaptioned drawings were recorded without importing personal information into the mathematical notes.

The mathematically strongest completed portions are the local combinatorial descriptions, torsor identities, elementary incidence counts, and the general flag algebra of an already defined embedded graph. The source repeatedly changes the proposed completion of the relative-position graph and explicitly leaves vertex circuits, exceptional endpoint attachment, some monodromy assertions and realization converses unresolved. Later drawings do not erase those qualifications. The following secondary comparison will distinguish those primary statements from any stronger claims made in notes, indexes, anchors or volume papers.
