# Independent audit of104: affine rotation, closure and exact order

Auditor: root, GPT-6 Astra Pro, inherited effort; independent of main writer read_quadratic and insert writer read_rings. Audit completed4 December2026UTC. The editorial date is3 December2026.

## Decision

**PASS: mathematical coverage, source comparison, expert reading and newcomer reading.**

Final main: chapters/104_polygon_periods.tex, SHA256 fd9401bcf667e8352fb3d4cc7926ced2e7f0574155e13e0b1bf3726963baeb22.

Final insert: chapters/inserts/104_rings.tex, SHA256 694fa232383305bc21378936780ca8da6561e3aac7a6eb307d6ee5b90b048b8e.

The complete audit has111 manually authored row decisions:92 primary pages,6 ideas,REG-A,4 literature items,4 field dispositions and4 passage hooks. They are in104_independent_rows.tsv. The independent calculation and its results are checks/audit_104_periods.py and.json. These files do not import the writer's checks.

This closes the unit, not the future assembled book. Whole-book cross references, the real bibliography, both text-layer builds and their final page-by-page inspections remain separate obligations. The standalone citation placeholders and external-reference question marks are not certified as final book output.

## Primary and derivative source scope

Every line of the entire main and insert was read. The auditor independently reopened all92 assigned primary pages in full French beside English:78/002–009,013–021,023–040,050–053,063–067,070–072,075–093,095–096,102–107,109–125;82/034. Context pages010–012,022 and101 were also read. A first output truncated part of017–018; those pages were explicitly reopened in an untruncated read and only then counted. The gaps in the supplied scan sequence were respected rather than treating sorted indices as scan numbers. Existing source flags remain separate from the immutable text of record.

The auditor personally viewed all22 relevant source graphic pages:78/004,005,008,009,015,018,030,035,051,078,079,082,087,093,096,101,106,110,121,122,123 and82/034. The full text of110 was read; its sole opening embedding diagram was viewed in the rendering-only copy because a later malformed display prevents a complete source-page compilation. An earlier failed image tool output for082/087 was not counted; both were opened again successfully. Rendered sketches, cancellation marks, tables and quotient diagrams were compared with the algebra, not merely counted by filename.

The complete actual current regular_figures Definition1,Theorem A and Sections5–9 were read, together with the full ring_normal_forms input. The section numbering was checked by expanding its actual input order. The main current proof goes from integral closure through trace factorization, exact-order localization, affine orders at every prime, inherited open-scheme structures, exceptional fibers and both scope examples. No version's theorem locator was inferred from the older posted paper.

The four classical/later sources were opened directly at these scopes:

- Korchmáros–Szőnyi2008, complete Sections2–3, printed pp21–25. Its classification is a survey report with references to original papers. This audit does not claim those original papers were independently read. The book states that scope and explains the conic and recurrence mechanisms actually used.
- Tangsupphathawat–Komatsu–Laohakosol2018, Section1 equation1 and Section2 Proposition1 with its proof. The article explicitly corrects a previous misuse at n=2. The book keeps n>2 and now gives the classical fixed-field degree argument.
- Conley–Ovsienko2017, introduction, complete Sections1–2 and Section5 through the trace formula. The actual continuant product, cyclic trace, matching rule and Chebyshev specialization were read. The full Pfaffian treatment is assigned to106 and is not imported as an unexplained input here.
- Short–van Son–Zabolotskii2025, complete Sections3 and6. The recurrence, uniqueness, itinerary reconstruction, tame-tiling criterion, determinant-pair construction and correspondence proofs were read at the source.104 uses the explicitly bounded recurrence and construction; the full Farey and frieze results retain their other destinations.

The extra Zabolotskii2026 and Lángi search leads are excluded from mathematical reliance. They provide no claim in this unit. This disposition is not misrepresented as a full reading of sources that were only found as leads.

## Proof and hypothesis review

### Frame, involutions and the two branches

The frame argument first shows why the preceding, current and succeeding vertex must be independent. If they lie on one line, both generators preserve it, contrary to spanning. Over a ring the three actual global sections give an invertible frame map because its determinant is nonzero in every residue field and therefore is a unit. The frame is not a purely pointwise substitute for a trivialization.

The generator values force r1(x,y)=(y,x) and r0(x,y)=(1-x+alpha*y,(1+beta)*y). Squaring the latter gives exactly alpha*beta=0 and beta*(beta+2)=0. The second equation also makes1+beta a unit. Properness is beta=0, while the geometric incidence condition is a separate assertion. The dual-number characteristic-two example demonstrates why field points do not recover this whole two-parameter scheme. In odd characteristic the other branch has square equal to translation by(1,-1), so its actual order is2p and its vertices alternate between the two specified parallel lines.

The fixed-center equation uses the unit2-alpha. The fixed axes and characteristic-two translation fiber are computed rather than assumed from a general reflection picture. In the rank-one centralizer calculation, the value phi(e2)=1 makes the coefficient comparison valid even over rings with zero divisors. The resulting planar form is checked independently on4,470 invertible matrices over residue rings of moduli2–8.

### Field orders, incidences and changing the generator

The ordinary model has reciprocal eigenvalues and a nonzero marked component on each eigenline. Centering and normalization are justified before asserting the orbit on XY=1. On the tame finite locus, averaging requires an invertible period, semisimplicity uses a separable order polynomial, and reversal excludes an arbitrary nonreciprocal eigenvalue pair. The example(z^i,z^(2i)) illustrates the weaker cyclic problem with exactly its stated scope.

For the repeated-root cases, the homogeneous affine matrix at alpha=2 has a nonzero length-three nilpotent block. The binomial calculation includes p=3 and gives order4 in characteristic two. At alpha=-2 in odd characteristic, the centered linear matrix has a nonzero square-zero part and order2p. The parabola and square examples compute their vertices and explain why linear order can lose the affine translation period.

Conic intersection proves the side condition on the smooth loci. On the reducible locus the affine function x+y alternates between0 and1, so every selected side crosses the two distinct components and contains exactly its endpoints. A rotation stabilizing a side cannot exchange its endpoints without forcing period dividing two. A flag-fixing affine automorphism fixes the adjacent frame; thus no additional automorphism of the selected polygon has been silently admitted. The independent certificate constructs all77 parameter models over prime fields of orders2,3,5,7,11,13,17,19 and verifies all selected incidences and predicted periods.

Stellation uses a unit step; arbitrary trace powers are still defined outside that geometric operation. The tame fixed classes have step plus or minus one. Parabolic scaling and negative-unipotent odd powers prove the exceptional fixed-class assertions. The pentagon/star computation and characteristic-five collision are correct. The revised prose expressly locates the scan040 question at the loss of an affine frame, without announcing a new classification theorem for collapsed realizations.

### Integral closure and primitive factors

The finite Laurent sums are integral identities, so their apparent rational geometric-series notation is never evaluated by illegal division. They prove the product formulas for both vertex coordinates and the complete affine power matrix. The return-to-origin argument uses all three frame points. Its converse multiplies a correct Bezout identity by F_n; no zero divisor is canceled. The n=1 and zero-ring cases are included.

The coefficient in that identity is F_(n-2)-U*F_n, not the neighboring expression in the source transcription. The triangle calculation distinguishes them directly. The preserved source passage also ends with an erroneous value1; the surrounding new prose explicitly says the value must be zero, consistent with the vanishing products. Neither source file was changed.

Reciprocal Laurent invariants give the integral primitive factors. The minimal-polynomial identification now has its degree mechanism: a primitive root has cyclotomic degree phi(n), lies in a quadratic extension of its trace field, and nontrivial conjugation makes that extension degree exactly two for n>2. The complete factorization of the closure polynomial then follows from the finite sums. Independent matrix-entry gcds agree with F_n for n=1–18; independent cyclotomic resultants equal Psi_n squared for n=3–24.

The characteristic-p reduction uses characteristic-zero root orders and Frobenius. Its only cancellation is in F_p[Z], a domain. The trace reduction has full exponent away from inversion-fixed roots and half exponent at plus or minus two. The degree table and all exceptional exponents agree with those identities.

### REG-A and all-ring scope

The specified functor imposes an actual global identity and exact order at every geometric point. Closure is an equation; excluding all proper divisors is a finite product of unit conditions. Passing to the primitive factor is legitimate only after the other factors become units. Geometric order computations then identify D(g_n) and D(nu_n) as open subsets of the same primitive-factor scheme. Because both carry the inherited structure sheaf, this is equality of schemes including nilpotents, not merely a field-point argument for two unrelated schemes.

The proof correctly separates odd primes, twice odd primes, the integral square and all remaining periods. The characteristic-p trace identities give the full length(p-1)/2 fibers, and the characteristic-two square remains reduced and nonempty. The F5 dual-number example is an actual family satisfying global closure. The Q dual-number and Q-times-Q examples prove the independent necessity of the two functor conditions.

For every parameter over Z/m with2<=m<=30 and every degree3<=n<=30, the independent certificate compares three direct tests: matrix closure plus all geometric residue-field orders; closure plus lower-period units; and the asserted primitive quotient with its stated integer localization. All12,992 cases agree. Direct matrix products over F_p[epsilon]/epsilon squared for p=2,3,5,7 check2,610 further closure cases. These finite certificates support the general proof that was separately read; they are not its substitute.

### Invariants and recurrence theory

The mu_n coaction, rather than just rational roots of unity, detects all weights in bad characteristic. Distinct normal monomials prove the cyclic invariant relation and completeness over any base. Coefficient symmetry and the trace recurrence give the dihedral invariant algebra without division by2n. The two weight-module relations reduce to two disjoint monomial families, proving that they generate every relation. The degree-five example checks both exponents.

Continuant expansion and the three-factor trace give the two different cyclic behaviors explicitly. Unimodular adjacent frames give the itinerary recurrence and its uniqueness over rings. Factoring a two-by-two tiling block through the alternating-form matrix gives determinant one with the correct sign. The row recurrence forces adjacent three-by-three determinants to vanish. Four residue-ring examples verify144 adjacent determinants independently; the source proof supplies the general ring statement.

## Expert and newcomer readings

The expert reading finds the relevant base restrictions and categories of objects explicit: finite indexing versus finite image, framed versus unframed, determinant versus incidence, eigenvalue versus affine order, and geometric fibers versus global closure. It checks the primitive localization without reducing the base, and it does not transfer a generic eigenline argument onto the repeated-root locus. The actual current proof locator and the bounded classical-source claims are accurate.

The newcomer reading was performed through the complete rendered unit. Each change in abstraction has a worked example: the infinitesimal extra branch, the two parallel lines, shifted small-period equations, the five-cycle parabola, the characteristic-two square, the pentagon star, the triangle Bezout calculation, the first nonreduced parameter fiber and both scope counterexamples. The later invariant and frieze constructions return to the recurrence already established. The three requested clarifications supply the only missing short explanatory links; they have all been incorporated and reread.

## Layout, passages and originality

All17 original standalone pages were personally read, including the blank verso and temporary bibliography. After the revisions all ten changed pages7–16 were rendered afresh from the final PDF and personally viewed. The final build has16 mathematical pages and the unchanged temporary bibliography page17. Pages1–6 and17 are unchanged. The current log has no overfull boxes and no missing characters. All full-width tables and display matrices remain within the text area.

The four passage ranges were checked directly in both languages and include balanced structures. Each hook occurs once, with the square passage solely in the insert. The source113 slip is explicitly corrected in the clean exposition while remaining untouched in the preserved source layer. The chapter contains no literal source passage. The mandated unchanged-normalizer comparison is recorded separately and reports zero ten-word matches.

No new research claim arose in this audit. The requested changes concern classical proof explanation, scope and a source error already recorded in the transcription flags. No unit-level blocker remains.
