# Cote 119: the entry through curves, surfaces and Galois actions

Reader: GPT-6 Astra Pro, delegated reader `read_early`; inherited effort setting, no numeric or named effort asserted. Reading date: 4 December 2026. Scope: scans 003–020 and 079–096, each read in full in French and the line-aligned English before the index, notes or inherited plan was consulted. The files are two witnesses of the same beginning of the *Esquisse*, not thirty-six independent mathematical essays. Individual page records are in `early.tsv`; no row was inferred by a text-extraction programme. The supplied translation status calls every page in this range current. Both languages were compared nonetheless.

## 1. Contents and a change of mathematical starting point: 003–006 / 079–082

The contents is itself a map: surfaces and arithmetic first, regular polyhedra next, then tame topology, differentiable theories, higher stacks, and two-dimensional geometry. The introductory application material establishes that this is a programme being proposed in 1984, with mathematical writing resumed in February 1983 and an earlier report from 1972 supplied separately. Those dates matter to the research history. Personal circumstances and judgements about other people have no role in the mathematical account and should neither be repeated nor selected as passages.

The mathematical turn starts in scan005. A graph drawn on a surface can be handled without schemes, but a complex structure on the surface returns the problem to algebraic curves. Three levels must be kept separate: an oriented topological surface determines its genus; a conformal structure determines a compact Riemann surface; and an embedded combinatorial object with the appropriate covering data can single out an algebraic curve. The bare topological surface does not determine the curve. For example, complex tori C/(Z+tau Z) all have genus one, while their conformal classes vary with tau modulo SL2(Z).

Scan006 identifies the moduli object as one that remembers automorphisms. In modern language the basic object is the Deligne–Mumford stack of stable pointed curves and its open substack of smooth curves. A coarse space records geometric isomorphism classes but not their stabilizers. The example y²=x³−x over C carries the order-four automorphism (x,y)↦(−x,iy): applying it twice gives (x,−y), and applying it four times gives the identity. Its coarse j-invariant is 1728. The stabilizer is additional structure, and it affects the fundamental group of the moduli object. This is why replacing a stack by its coarse space at the beginning would invalidate the later tower discussion.

The second witness deletes the heading in scan080 and corrects a letter in scan081. Neither change alters the mathematics. It retains the full rationale for stack-level moduli. Nothing in these pages asserts that stacks alone solve the reconstruction problems that follow.

## 2. Arithmetic on the tower and the need for groupoids: 007–008 / 083–084

The system has objects indexed by (g,n), with stability 2g−2+n>0, and maps induced by forgetting markings, clutching two marked points on different curves, and self-clutching two points on one curve. Forgetting a point generally requires stabilization. Clutching naturally lands in the boundary of the compactification, rather than in the smooth open moduli stack. These distinctions are implicit in the short programme but must be explicit in exposition.

The geometric fundamental groupoid of a moduli stack, taken with enough base points, retains paths between natural configurations and admits operations compatible with the geometric ones. For a curve X/K, the arithmetic exact sequence is

`1 → pi_1(X_Kbar) → pi_1(X) → G_K → 1`.

Conjugation by a lift of gamma in G_K gives an automorphism of the geometric group. Choosing a different lift changes it by an inner automorphism, so the canonical datum is an outer action. With several base points, one can retain the intervening path torsors instead of selecting arbitrary identifications with a single group. The passage is structural, not merely a preference in notation.

The first nontrivial genus-zero level is the ordered moduli space M_0,4. A projective transformation sends the first three ordered markings to 0,1,infinity; the fourth becomes t in P¹ minus those points. Thus M_0,4 is the three-punctured projective line, with geometric étale fundamental group Fhat_2. The page records the faithful homomorphism G_Q→Out(Fhat_2), while explicitly distinguishing the unsolved task of characterizing its image. Faithfulness means no nonidentity arithmetic automorphism acts trivially; it does not mean every automorphism preserving some selected relations is arithmetic.

There is a convention warning. Ordered marked P¹ has trivial automorphism group once three points are fixed. The exceptional symmetries discussed on the following pages therefore concern mark permutations or the associated quotient groupoids, not stabilizers of the ordered scheme itself. The six cross-ratio transformations t, 1−t, 1/t, 1/(1−t), (t−1)/t and t/(t−1) form the anharmonic S3 action. At t=1/2, 1−t fixes t; the values −1,1/2,2 lie in its special orbit. The equation t²−t+1=0 gives the fixed points of an order-three transform. This makes the proposal for a symmetry-stable collection of bases concrete, while keeping the ordered and unordered versions distinct.

## 3. Reconstruction from low complexity and from infinity: 009–010 / 085–086

The quantity N=3g−3+n is the dimension of smooth marked-curve moduli. The programme suggests that N=1 supplies generating moves and N=2 supplies all their relations after gluing. The four named types are (0,4),(1,1),(0,5),(1,2). The page says the proposed tower reconstruction is not proved there. It compares it with rank-one/rank-two reconstruction phenomena for reductive groups, but the analogy is not an argument.

For the once-pointed torus, the oriented mapping class group is SL2(Z). A torus has H_1≅Z² with its unimodular intersection form. A mapping class acts by a matrix of determinant one; conversely primitive simple closed curves and Dehn twists produce the elementary matrices, and the geometric classification identifies the group. The central element −I is geometrically significant and is lost on passing to PSL2(Z). This is another place where coarse moduli cannot be substituted silently.

The suggested geometric proof uses the boundary of the stable-curve compactification. If a suitable punctured tubular neighbourhood V of the boundary has pi_1(V)≅pi_1(M_g,n) for N≥3, then stratified descent might allow all fundamental-group information to be assembled from the small-dimensional pieces. The page proposes a finite cover by N−2 affine opens as a sufficient condition. It does not construct such a cover or establish the required descent statement. An exposition must separate the Lefschetz-type intuition from the modern theorems that actually prove particular reconstruction statements.

The phrase that M_0,5 and M_1,2 are almost isomorphic is not a literal isomorphism of their standard ordered stacks. It refers to relations through elliptic double covers and branch points, with finite group actions and stabilizers. A precise comparison must specify the quotient or level structure. For example, E→E/{±1} has four branch points; a second marked point on E contributes an image on the quotient and an ambiguity in lifting. The geometry explains the proximity but also the missing choices.

The rational exceptional-automorphism loci in dimension two are singled out as additional structure. They should not be converted into a claim that every point with an extra involution is an isolated distinguished base. This is the reason for the exclusion mentioned in the footnote.

## 4. Assembly, elementary paths and a correction visible only in the second witness: 011–012 / 087–088

The small assembly system consists of pairs of pants, each a sphere with three boundary circles. Euler characteristic is additive under gluing circles. A genus-g surface with n boundary components has chi=2−2g−n; a pair of pants has chi=−1, so a decomposition has 2g−2+n pairs of pants. Counting boundary circles gives 3(2g−2+n)=2c+n, hence c=3g−3+n internal seams. These are exactly the dimensions appearing in the tower discussion.

Changing a decomposition produces elementary paths. On a four-holed sphere, replacing one separating curve is the basic genus-zero move; on a one-holed torus there is a genus-one analogue. Five triangulations of a labelled pentagon are joined by flips in a cycle of length five. This is the elementary combinatorial source of a pentagon relation. It does not on its own prove all tower relations are generated by that pentagon: it is the example that makes the proposed two-level principle understandable.

The larger system has twelve stated pieces, six in genus zero and six in genus one. These pages do not enumerate all twelve. They describe distinguished symmetric configurations and cell decompositions fixed by their symmetries, obtained using real loci and appropriate geodesic arcs. The exposition should neither manufacture an enumeration from this brief description nor present an unnamed existence claim as a completed classification. Its purpose here is to compare fewer objects with more complicated relations against more objects with more transparent relations.

The most important textual variant is mathematical. Scan012 prints

`rho^3=sigma^2, rho^4=sigma^6=1`.

Taken literally, this collapses the intended modular group: z=rho³=sigma² satisfies z⁴=z³=1, so z=1; rho³=rho⁴=1 forces rho=1 and only sigma²=1 remains. In scan088 the author has interchanged the names in the final two powers, yielding sigma⁴=rho⁶=1. Put

`sigma = [[0,-1],[1,0]]`, `T=[[1,1],[0,1]]`, `rho=sigma*T=[[0,-1],[1,1]]`.

Direct multiplication gives sigma²=−I, rho³=−I and therefore sigma⁴=rho⁶=I. This corrects the typescript by an authorial correction already present in the supplied witness. It is not a new result of this project. A short modular passage can show the correction without publishing unrelated private material.

Scan087 also shows a phrase moved by hand, preserved by the diplomatic transcription in both locations with an explanatory comment. The ordinary reader should understand one moved phrase, not two independent mathematical restrictions.

## 5. From embedded graphs to operator sets: 012–014 / 088–090

The starting object is a finite graph K embedded in a compact surface X with disk complements. A flag chooses incident local data, and the three involutions change the vertex, edge or face incidence in turn. Two changes affecting independent incidences commute, giving the presentation

`C_2=<s0,s1,s2 | s0²=s1²=s2²=(s0s2)²=1>`.

The even-word subgroup has index two. Set r_v=s2s1, r_f=s1s0 and e=s0s2=s2s0. Then r_v r_f=s2s0=e and e²=1. Eliminating r_f gives C_2^+≅Z*C_2. Finite transitive actions correspond to connected map data; disconnected actions correspond to disjoint unions. In reconstruction one must retain the local nondegeneracy and incidence conventions that produce a surface rather than an arbitrary quotient with unintended singularities. The page's broad categorical wording is not a licence to omit those conventions.

The graph-isotopy discussion invokes an existing theorem about embeddings of graphs or compact bordered surfaces into oriented surfaces, in terms of combinatorial data and induced fundamental-group data. It reports a possible further extension to arbitrary compact triangulable spaces, rather than proving that extension. The exact literature statement still needs reading before it is relied upon.

The subgroup C_2^+ is a quotient of the free group on two generators, viewed as the fundamental group of a sphere with three punctures. Requiring the local monodromy about 1 to have order dividing two means that all ramification indices above 1 are 1 or 2. This is the clean-map convention, allowing the unramified exceptional possibility described by folded or half edges. Standard bipartite dessins do not impose that order-two condition; the distinction must be explained rather than erased.

The order of loops in scan014 is informal relative to the preceding displayed definitions. With fixed representatives, r_v r_f=e does not imply r_v e r_f=1. One may change loop orientation or conjugate the choices, but one must state a convention. The flag formulas themselves are algebraically consistent. A possible reading flag records the ambiguity; no source text was changed.

## 6. The covering map computes the graph: 014–016 / 090–092

A finite cover of P¹ minus {0,1,infinity} determines finite permutation monodromies (a,b), with the third (ab)^−1. Riemann existence completes the cover to a compact Riemann surface, with local coordinate t=u^e at a ramification point. Consequently cycle lengths of a,b,(ab)^−1 are exactly the local degrees above 0,1,infinity. The preimage of [0,1] is the embedded graph; its black and white vertices are the first two fibres, and the complementary faces correspond to the third. The local model makes this dictionary a computation, not a metaphor.

For beta(z)=4z(1−z), the fibre at 0 is {0,1}, unramified; beta−1=−(2z−1)² gives one double point over1; infinity is a double pole. The degree is two, the ramification defects sum to 0+1+1=2, and Riemann–Hurwitz yields 2g−2=−4+2=−2. The dessin is one ordinary edge with its midpoint over1, after the clean convention contracts the bivalent white vertex.

A slightly larger computation is beta(z)=4z³(1−z³), of degree six. Above0 there is one point of degree3 at zero and three simple roots of z³=1; above1, beta−1=−(2z³−1)² gives three points of degree2; infinity has degree6. The passports are (3,1,1,1), (2,2,2), (6), and their defects sum to 2+3+5=10. Thus 2g−2=−12+10=−2. All coefficients are rational, so its Galois orbit consists of one isomorphism class. This example computes both combinatorics and a simple arithmetic orbit.

For a spherical map, choosing three distinct marked source points fixes a coordinate on P¹. A rational map then has the form P/Q with P,Q coprime and Q monic, and the three-branch-point condition becomes algebraic equations on the coefficients. Finite covering classification gives the rigidity needed to deduce algebraicity; algebraic equations alone would not suffice if they had positive-dimensional families. Galois conjugation applies to coefficients after choosing a model, and the resulting isomorphism class does not depend on coordinate choices.

The real variant uses an antiholomorphic involution compatible with the cover. The quotient X(C)/tau is a surface possibly with boundary; real points give the boundary. For P¹ with ordinary conjugation, the quotient is a disk. Complex conjugation reverses the orientation of a dessin. A dessin may be isomorphic to its conjugate, but the existence of a real model is a descent question and should not be conflated with mere equality of an invariant.

## 7. Belyi, modular groups and arithmetic reconstruction: 017–019 / 093–095

Belyi's theorem is presented as the turning point: every smooth projective curve over Qbar supports a finite cover of P¹ with at most three prescribed branch values. Conversely, a complex curve admitting such a cover is definable over Qbar. The theorem identifies arithmetic curves equipped with a covering, not bare curves with a unique dessin: one curve generally supports many different coverings.

The modular group provides a second organizing object. PSL2(Z)≅C_2*C_3 has a torsion-free index-six subgroup, the image of Gamma(2), which is free of rank two. Its profinite completion therefore contains a corresponding open Fhat_2. Finite-index subgroups are essential: restricting to congruence subgroups would discard much of the covering theory and would not express the universality stated here. The full profinite completion of SL2(Z) must likewise be distinguished from SL2(Zhat), its congruence quotient.

For a hyperbolic curve X/K with 2g−2+n>0, the geometric group is nonabelian. Its arithmetic extension records how G_K interacts with all finite covers. The page asks whether X can be reconstructed from this extension. Over an algebraic closure, topological type determines the profinite surface group: for example, all four-punctured projective lines have Fhat_3. The extension, not that abstract group alone, is the candidate geometric invariant. The page also asserts faithful Galois action for hyperbolic curves over number fields. This is a separate statement from the reconstruction conjecture, and its general form requires the appropriate literature proof, not merely the elementary Belyi argument for the standard three-punctured line.

The moduli stacks of curves are proposed as higher-dimensional anabelian examples. The word proposed matters. The pages do not prove an anabelian theorem for all such stacks, nor do they identify which group-theoretic automorphisms are geometric.

## 8. Covers, filling punctures and linear realizations: 020 / 096

An open subgroup of the profinite fundamental group corresponds to a finite étale cover of the punctured curve. Compactifying a cover and restoring some of its missing points induces a surjection on geometric fundamental groups. Its kernel is the closed normal subgroup generated by the inertia groups at the restored points. Each inertia group in characteristic zero is procyclic, isomorphic to Zhat(1) with its arithmetic action. The normal subgroup they generate need not be abelian and is not their direct product.

The simplest counterexample to the literal footnote is U=P¹ minus {0,1,infinity}→P¹. The target geometric fundamental group is trivial, so the kernel is Fhat_2. This group is nonabelian because its two generators can map to (12) and (23) in S3, which do not commute. Thus the failure is visible without a subtle arithmetic example. Scan096 adds question marks both beside the quotient discussion and beside the abelian-product description. These marks make the passage a particularly good case for preserving a reader's ability to see the author's own hesitation. It is a standard correction in exposition, not a claim to new research.

Once the correct open subgroup and filling quotient have been retained, abelianization produces the Tate modules associated with the Jacobian or generalized Jacobian. Passing to an abelian quotient loses commutator information, so all these linear representations together arise from parts of the nonabelian structure without replacing it. The assertion is one of organization and universality; it does not remove the need to identify the relevant subgroup, quotient, base field and Galois action.

## 9. Comparison after the page reading

The supplied `index/ANCHORS_D.tsv` has no data rows. `ANCHORS_D_SUMMARY.md` confirms zero anchors and zero indexed results assigned by that mechanism. The full `ENTRIES_BOOK_D.tsv` and `LINKS_BOOK_D.tsv` were read after the pages: their source locators concern scans145–160 and related material, including quotient topoi, collars, foliation claims and combinatorics. None is anchored in scans003–020 or079–096. The table therefore cannot serve as a substitute for the present reading, and those entries should be placed with the later books when their manuscripts are actually treated.

The page keys of `notes/cote119_rest__NOTES.tsv` range over material outside both Esquisse witnesses. There is no note row for any page assigned here. The headings and scope of the second notes file explicitly concern scans144–161 and276–281, likewise outside the present range. Consequently there is no inherited per-page claim to confirm or contradict here. The comparison result is a scope exclusion, not a negative assessment of those separate notes.

The inherited map essay was then read in full. Its bridge B6 correctly points toward the map–cover–arithmetic-curve correspondence, while its B4 and B11 distinguish linear information, anabelian morphisms and sections. Its statements about current proofs, GT equality, genus bounds, polyhedra and higher homotopy are leads to primary-source reading. In particular, the page reading does not justify importing its early research-status labels unchanged. The claim that all books form one reconstruction problem is a useful editorial interpretation, but this range supplies several genuinely different reconstruction questions with different hypotheses, not a single theorem.

There are no papers under `ours/` and no volume manuscripts supplied for this range. Future field readings must be recorded separately and must not retrospectively turn the handwritten programme into a proved theorem.

## 10. Passage and section decisions

The provisional labels are `sec:orientation`, `sec:moduli`, `sec:tower`, `sec:dessins` and `sec:anabelian`. They follow the mathematics rather than a list of papers. Six proposed passages are recorded with exact source line ranges in `early_passages.tsv`. No passage comes from the application context or repeats private information. The second-witness modular correction and inertia question mark were selected because the manuscript itself adds mathematical information that an unannotated summary would miss.
