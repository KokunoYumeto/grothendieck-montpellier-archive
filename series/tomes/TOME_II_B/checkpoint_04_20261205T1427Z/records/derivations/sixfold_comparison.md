# Effective sixfold: post-derivation comparison and exact bound

## 1. Verdict and chronology

**The degree-14 construction is mathematically valid relative to the identified classical inputs.** The explicit quadric, generic hypersurface, integral cohomology vanishing, strengthened Lawson nonvanishing, and fixed elliptic family all check. There is no counterexample to the stated sixfold theorem and no remaining numerical gate at degree 14. The older inherited strengthening to every degree \(d\ge11\) is also supported by the same effective theorem and the actual cohomological degrees needed in the proof.

The bounded chapter presentation compresses several justifications that should be made explicit in a complete chapter: the excess intersection of the displayed planes; the regularity recurrence; clearing the degree of the lift of a cycle to a resolution; taking the full relation space; the exact scope of proper descent; and the distinction between a relation over an algebraic function-field extension and a relation with arbitrary additional complex coefficients. The complete versions are recorded below. None of these requires abandoning the construction.

This comparison occurred **after** the statement-first file sixfold_independent.md was saved with SHA256

43302f50431079fe243ce1e2b706b55c984a4b4a1fb998abb213b2d676c6f2f3.

That file is retained unchanged as the separately obtained existential proof. Date: 2026-12-05. Worker: /root/proof_structure. Model: GPT-6 Astra Pro, ChatGPT Pro mode; numeric reasoning effort is not exposed. This is a same-model comparison, not another blind reproof.

### Inherited material actually opened in this comparison

- The file source/draft/HEXAGON_SERIES_II_MOTIVES_2_checkpoint_26_20261205T1021Z/work/book/b_cycle_equivalence.tex, **lines 735–918 only**, SHA256 0ab0143679376b5219734e4cda2e7c71a9a17030aabc148555af513ee40c459d.
- Its bibliography entries BCE-Nagel2004 and BCE-SA06.
- Bounded provenance excerpts from its RESEARCH_READING.md, including the recovered-file description and the sixfold entry; the matching Nagel row in SOURCE_IDENTITIES.tsv.
- The complete statement and proof fields in source/index/LIBRARY_UNITS.jsonl, **lines 2034–2039**: thm-morphic-abel-counterexample, lem-morphic-quadric, prop-morphic-lawson-survival, prop-morphic-family-test, lem-morphic-elliptic-cylinder, and prop-morphic-adequate-relations. Their inherited check arrays were encountered as metadata; their recorded checks are not claimed as new checks here.
- The E.3t and E.3u excerpts in source/index/ENTRIES_TOME.tsv, **lines 5882–5883**. The E.3t excerpt contains a statement and a path to a separate missing proof. E.3u stops mid-sentence after 4,000 characters. These are not the complete original SA06 sections.
- A narrow search also exposed the statement/proof of library unit E:HODGE_SIGN:SG-07 at line 1046, concerning ordinary primitive restriction. It is not used as the authority for the effective Lawson assertion.

The original archived SA06 path named by these records is **absent from the supplied source tree**. Inventory independently confirmed this. No statement in this report should be read as a claim to have opened the complete original SA06 file. The available older sixfold proof is complete enough to compare the mathematical argument, and the classical inputs have been opened directly.

## 2. Primary effective input and its actual numerical conditions

Nagel's author version of Lectures on Nori's connectivity theorem, Definition of regularity and Exercise 5.8 on **p. 34**, and **Theorem 5.11 on p. 35**, is the cited input. Its hypotheses are:

\[
\dim W=n+r+1,\qquad d_0\ge\cdots\ge d_r>0,\qquad
0\le c\le n,\qquad
\mu=\left\lfloor\frac{n+c}{2}\right\rfloor,
\]

\[
m_W=\max_{0\le j\le\dim W}
\bigl(\operatorname{reg}\Omega_W^j-j-1\bigr).
\]

It imposes

\[
\sum_{\nu=\min(c,r)}^r d_\nu\ge m_W+\dim W-1 \tag{C}
\]

and, for every \(0\le i\le\min(c-1,r)\),

\[
\sum_{\nu=i}^r d_\nu+(\mu-c+i)d_r
\ge m_W+\dim W+c-i. \tag{\(C_i\)}
\]

The conclusion is rational relative-cohomology vanishing through degree \(n+c\) after **every smooth morphism to the smooth complete-intersection parameter open**. This uniform smooth-base-change scope is essential; a statement just on individual fibers is insufficient here.

The earlier detailed article, Nagel (2002), Theorem 3.13, author PDF **p. 23**, has the same displayed numerical conditions, but omits \(c\le n\) in its standalone statement. The 2004 author version explicitly says to add that condition to the earlier theorem. Both \(c=4\) and \(c=5\) used below satisfy it. The correction must remain in any citation of the earlier theorem.

### A direct sufficient regularity bound

Only \(m_{Q^6}\le1\) is needed. It follows without importing an unexplained numerical table. For a short exact sequence \(0\to A\to B\to C\to0\), use

\[
\operatorname{reg}C\le
\max\{\operatorname{reg}B,\operatorname{reg}A-1\}.
\]

The projective Euler resolution gives
\(\operatorname{reg}\Omega_{\mathbb P^7}^a=a+1\) for \(a\ge1\).
Restriction along the degree-two hypersurface gives

\[
0\to\Omega_{\mathbb P^7}^a(-2)\to
\Omega_{\mathbb P^7}^a\to i_*(\Omega_{\mathbb P^7}^a|_Q)\to0,
\]

so \(\operatorname{reg}(\Omega_{\mathbb P^7}^a|_Q)\le a+2\).
The exterior conormal sequence is

\[
0\to\Omega_Q^{a-1}(-2)\to
\Omega_{\mathbb P^7}^a|_Q\to\Omega_Q^a\to0.
\]

Starting with \(\operatorname{reg}\mathcal O_Q\le1\), induction yields

\[
\operatorname{reg}\Omega_Q^a
\le\max\{a+2,\operatorname{reg}\Omega_Q^{a-1}+1\}
\le a+2.
\]

Thus \(m_Q\le1\). These inequalities produce sufficient upper bounds; this argument is not a computation of the exact regularity of every exterior cotangent power. Nagel's Exercise 5.8 states the quadric value, but equality is unnecessary for any conclusion here.

### Recomputed bounds

Here \(n=5\), \(r=0\), \(\dim Q=6\), and there is only one degree \(d\).

| Purpose | \(c\) | \(\mu\) | Conditions using \(m_Q\le1\) | Relative vanishing | Consequence |
|---|---:|---:|---|---|---|
| Range displayed in the draft | 5 | 5 | \(d\ge6\), \(d\ge12\) | \(q\le10\) | Degree 14 works; so does degree 12 |
| Range actually sufficient for the sixfold proof | 4 | 4 | \(d\ge6\), \(d\ge11\) | \(q\le9\) | Every degree \(d\ge11\) works |
| Insufficient shorter range | 3 | 4 | \(d\ge6\), \(2d\ge10\) | \(q\le8\) | Does not give surjectivity of restriction in degree 8 |

The last row is a useful negative control. A unique lift of a degree-eight class requires relative vanishing in degrees **8 and 9**. Vanishing only through degree 8 gives injectivity but not the needed surjectivity. The degree-11 strengthening in the older index is therefore valid for a precise reason; it does not come from silently replacing an isomorphism by an injection.

The original degree-14 equation remains unchanged. The bound \(d\ge11\) applies to the analogous geometric generic construction in those other degrees. No optimality claim about the intrinsic threshold is made.

## 3. Explicit geometry and monomial calculation

The displayed planes in draft lines 748–749 meet in a **projective plane**. They do not form the transverse pair used in the separately obtained existential proof. Their intersection number is nevertheless one.

For either maximal three-plane,

\[
c(N_{\mathbb P^3/Q^6})=\frac{(1+h)^4}{1+2h},
\qquad c_3=0.
\]

For the intersection \(K=\mathbb P^2\), the rank-two excess bundle has

\[
c(E_{\mathrm{exc}})
=\frac{c(N_{\Pi_+/Q}|_K)}{c(N_{K/\Pi_-})}
=\frac{(1+h)^3}{1+2h}
=1+h+h^2 \pmod{h^3}.
\]

Therefore \(\Pi_+\cdot\Pi_-=\int_K c_2(E_{\mathrm{exc}})=1\), and
\(\zeta^2=-2\).

There is a second calculation avoiding excess terminology. The three coordinate hyperplanes \(x_1=x_2=x_3=0\) cut the reduced union \(\Pi_+\cup\Pi_-\), since the remaining quadric equation is \(x_0y_0=0\). Hence

\[
[\Pi_+]+[\Pi_-]=h^3,\qquad \zeta=2[\Pi_+]-h^3,
\]

and \(4\cdot0-4\cdot1+2=-2\) gives the same square. The class \(h\operatorname{cl}(\zeta)\) is zero integrally: it pairs trivially with the generator \(h^2\) of complementary cohomology, and the quadric cohomology is torsion-free.

A monomial order with leading term \(x_0y_0\) gives the advertised quotient-ring basis. Direct enumeration and an independent Hilbert-function subtraction agree:

\[
h^0(Q,\mathcal O_Q(14))
=\binom{21}{7}-\binom{19}{7}
=116\,280-50\,388
=65\,892.
\]

After normalizing the coefficient of \(x_0^{14}\), there are 65,891 algebraically independent coefficients. The resulting point is geometric generic in that affine chart of the complete linear system. The smooth and proper-intersection conditions hold on a nonempty open defined over the coefficient ground field, so every indicated embedding preserves them.

Integral weak Lefschetz identifies \(H_4(Y,\mathbb Z)\) with \(H_4(Q,\mathbb Z)\simeq\mathbb Z\), detected by degree against \(h^2\). Both surfaces have degree 14; their difference is integrally homologically zero. This argument proves ordinary vanishing for the specified cycle and does not itself prove the Lawson assertion.

## 4. Effective Lawson nonvanishing: complete dependency-sensitive argument

The relevant primary statements are Friedlander (2000), Theorem 3.2, pp. 1081–1082; Proposition 5.1, pp. 1093–1095; relative characteristic classes and trace compatibility in Propositions 4.5–4.7; and the proof of Theorem 3.4, **pp. 1095–1097**. The last three printed pages were opened in full for this comparison.

Assume for contradiction that a nonzero multiple \(M\gamma\) has zero suspension in \(L_1H_4(Y)\). Friedlander's cycle-level kernel description gives finitely many projective threefold parameters \(W\), possibly singular, one-cycles \(\delta\) with zero rational homology class, and relative curve correspondences whose traces produce \(M\gamma\). Disjoint unions combine finite sums.

Fix a complex embedding of the generic coefficient field. The auxiliary complex coefficients need not be algebraic over that field. They do, however, generate a finitely generated field extension. A model of this extension is dominant over the coefficient parameter open. In characteristic zero, shrinking the model and the parameter open makes the morphism smooth. The original chosen complex realization maps to the generic point over \(\overline{\mathbb Q}\), so lies in each chosen nonempty open defined over that field.

The finite equations for the cycles, Chow correspondences, and trace identities spread on this model. If the identity is only specified modulo rational equivalence, include the finitely many rational functions witnessing it. Removing vertical components makes the trace identity hold on the total space. This is the finite-type mechanism behind Friedlander's Proposition 5.1.

Over the generic fiber choose a projective resolution \(W'\to W\). A one-cycle need not have an integral lift of degree one. For each curve component of its support, take a generically finite multisection of its inverse image in \(W'\), obtained by hyperplane cuts. Clear the finitely many degrees and absorb the common multiple into \(M\). This supplies an algebraic lift \(\delta'\).

Resolve the **full reduced relation space** \(W'\times_W W'\), component by component, including exceptional components, to obtain \(W''\) with maps \(p_1,p_2\). After spreading and shrinking, \(W'\to T\), each remaining component of \(W''\to T\), and \(T\to U\) are smooth; the former maps are projective. Thus Nagel's uniform theorem applies with base \(W'\), with each component of \(W''\), and with \(T\).

Let \(b_Y\in H^8(W'\times_TY_T,\mathbb Q)\) be the relative characteristic class of the curve correspondence. Its degree is eight because the curves have codimension four in each fivefold. Let \(a'=\operatorname{cl}(\delta')\in H^4(W',\mathbb Q)\); the spread cycle has relative codimension two. Trace compatibility gives

\[
q_*(b_Y\smile\operatorname{pr}_{W'}^*a')
=M\operatorname{cl}(\zeta\times T)|_{Y_T}.
\]

The degree-eight isomorphism from connectivity uniquely lifts \(b_Y\) to \(b\in H^8(W'\times Q,\mathbb Q)\). Its two pullbacks to \(W''\times Q\) agree: both restrict to the same correspondence pulled back from \(W\), and degree-eight restriction on \(W''\) is injective.

The pushforward along a threefold fiber decreases degree by six, so

\[
8+4-2\cdot3=6.
\]

Degree-six injectivity for \(T\), compatibility of proper pushforward with restriction, and the trace identity therefore imply

\[
\bar q_*(b\smile\operatorname{pr}_{W'}^*a')
=M\operatorname{cl}(\zeta\times T).
\]

Now restrict to the original complex fiber \(t_*\). It is enough that \([\delta_{t_*}]=0\); no unproved assertion about transport of singular cohomology by field automorphisms is needed. Proper homological descent is used only in the following precise form:

\[
H_2(W''_{t_*},\mathbb Q)
\xrightarrow{p_{1*}-p_{2*}}
H_2(W'_{t_*},\mathbb Q)
\longrightarrow H_2(W_{t_*},\mathbb Q)
\quad\text{is exact at the middle term}.
\]

This is the exact form used by Friedlander on printed p. 1097. It follows from the pure weight-two part of a proper hypercover; surjectivity onto the full homology of a singular \(W\) is not asserted. The full relation space is what makes the first two levels sufficient for this kernel statement.

Consequently \([\delta'_{t_*}]=(p_{1*}-p_{2*})\eta\). Pairing the preceding trace identity with an arbitrary complementary cohomology class on \(Q\), the projection formula turns the result into a pairing against \(p_1^*b-p_2^*b=0\). Therefore \(M\operatorname{cl}(\zeta)=0\), contradicting \(\zeta^2=-2\).

This proves \(s\gamma\ne0\) rationally for the specified geometric generic section after the originally chosen embedding, hence after every embedding. The argument works with relative vanishing through degree nine, so the verified \(d\ge11\) bound is retained.

The imported classical foundations remain identified as such: Friedlander's kernel description, relative characteristic-class construction and compatibility, Nagel's connectivity theorem, and proper homological descent. Their application and all degree arithmetic have been checked here. This comparison does not claim to re-prove the entire foundations of Lawson homology, mixed Hodge structures, or Nagel's filtered de Rham argument.

## 5. Comparison with the separately saved existential proof

Both proofs correctly distinguish the full morphic Jacobian from the finite Walker Jacobian. Both use the morphic cap identity

\[
(p_Y)_*((\gamma\times v)\cap p_E^*w)
=\langle w,v\rangle\,s\gamma.
\]

The suspension on the right is essential. Ordinary cap product would not give the needed conclusion.

The independently saved proof uses a full degree-one projector
\(\Delta-\{0\}\times E-E\times\{0\}\). The inherited proof uses
\(\Delta-E\times\{0\}\). The extra vertical correspondence acts trivially on degree-zero zero cycles and on \(H_1(E)\). Both choices therefore give the same family and Lawson cylinder; their full Chow classes need not be equal, and no such equality is required. Multiplication by the integrally homologically trivial \(\gamma\) makes both total correspondence classes zero.

The independently saved argument obtains the necessary cycle from Friedlander's published existence theorem and gives its own fixed-family countable-kernel lemma. The effective inherited proof establishes nonvanishing for the particular restriction \(\zeta|_Y\) by explicit connectivity and descent. These are different routes to the needed cycle and must remain separate proof records. Their subsequent morphic detection mechanism agrees.

The exact older index proof of prop-morphic-family-test also agrees with the independent lemma: the Lawson period group is countable, strictness supplies a nonzero vector-space image, and its rational period span is countable. The stronger formulation for the elliptic family gives countable kernel and countable inverse image of torsion. This is not a finite-dimensional algebraic-representative argument.

## 6. Marked point and ordinary-to-morphic consequences

Draft lines 864–875 specify \(a=(t,\sqrt{t^3-t})\) over \(\overline{\Omega(t)}\). A finite cover suffices to spread a relation whose finitely many coefficients already lie in that algebraic extension. If the intended statement concerns a relation after an arbitrary embedding into \(\mathbb C\), auxiliary coefficients may have positive transcendence degree over \(\Omega(t)\); the model must then be allowed positive relative dimension. The complete older proof in library line 2034 makes this distinction explicitly.

There is also a complete algebraic transport proof for the strongest marked-point assertion. The field \(\Omega\) is countable. The countable exceptional set leaves a point \(a_0\in E(\mathbb C)\setminus E(\Omega)\) with non-torsion image in \(P^4\). All points of \(E(\mathbb C)\setminus E(\Omega)\) are generic points over the algebraically closed \(\Omega\) and form one orbit under \(\operatorname{Aut}(\mathbb C/\Omega)\): the isomorphism between their copies of \(\Omega(E)\) extends to algebraic closures and then to \(\mathbb C\) by matching transcendence bases. The relation \(m u_Z(a)=0\) in \(P^4\) is algebraic and is preserved by this transport, including the Albanese-kernel condition. Thus every such transcendental point has non-torsion image. This transports the algebraic quotient relation, not the transcendental morphic Jacobian under a discontinuous field automorphism.

The remaining consequences in the bounded source pass:

- The family map to the ordinary algebraic intermediate Jacobian vanishes because its ordinary cylinder vanishes. Its map to the finite Walker Jacobian lands in the finite kernel over that ordinary Jacobian and is zero. One can justify the last step just with divisibility of \(E(\mathbb C)\): a homomorphic image that is both finite and divisible is zero.
- The complementary transpose has the correct type \(P^3(X)\to\operatorname{Pic}^0(E)\). Composing with any curve family produces a divisor correspondence with zero \(H^1\) map, hence the induced homomorphism of Jacobians is zero. The curve families generate algebraically trivial cycles, giving the asserted noninjectivity of this transposition construction.
- With \(\alpha=p_E^*([a]-[0])\) and \(\beta=p_Y^*\gamma\), the second factor is homologically and numerically zero, while \(\alpha\beta\) is nonzero even in \(P^4(X)\otimes\mathbb Q\). This checks the claimed failure of the numerical strengthening without asserting a different definition of the previously proved square-zero relation.

## 7. Findings by exact locator

| Locator | Severity | Finding and required treatment |
|---|---|---|
| Draft lines 735–862; theorem thm:bce-sixfold | Pass | Effective degree-14 proof is valid relative to its specified classical inputs. |
| Draft lines 748–758 | Expository correction | The actual planes meet in \(\mathbb P^2\). Retain the intersection number one, supplying the excess calculation or the \(h^3\) union calculation. Do not describe this pair as transverse. |
| Draft lines 789–795 | Required proof expansion | Write the exact regularity recurrence and Nagel inequalities. The numbers 6 and 12 are correct. |
| Draft lines 820–833 | Required proof expansion | Clear degrees when lifting the one-cycle; resolve all components of the relation space; use exactness only at the smooth middle homology group; evaluate on the selected fiber. These details are supplied by the available older proof and the primary argument. |
| Library line 2036, final sentence of statement | Retain stronger inherited result | The \(d\ge11\) variant is verified using \(c=4,\mu=4\), relative vanishing through degree nine. Do not lose this statement when choosing degree 14 as the displayed example. |
| Draft lines 864–871 | Scope clarification | Finite-cover spreading is sufficient over \(\overline{\Omega(t)}\). For all complex realizations, permit a dominant model with positive relative dimension or use the verified algebraic orbit argument. |
| SA06 E.3t/u archive locators | Provenance gap, not a mathematical disproof | The complete original files are absent. Retain the surviving excerpt status; do not turn inherited full-source readings into current-run readings. |
| Walker (2007), Theorem 6.1 citation | Bibliographic correction already isolated | “Friedlander [Fri00b, 4.5]” must point to the published Theorem 3.4 for existence. The source's Proposition 4.5 is a different result. |

## 8. Exact program, output, and negative controls

The independent post-comparison program is code/sixfold_effective_bound.py, SHA256

6e04aa7a518875fe47c03dd7b9a7896a069fd1a5c48296275dfa1f6c72a348c4.

Its output is code/sixfold_effective_bound_output.json, SHA256

4c8897d2b17562c5b4f0aa08c2b48974f4c2ceb4f18f783aade9e9b3723425cd.

All exact tests passed. The program propagates the regularity upper bounds, evaluates the full indexed Nagel inequalities, independently enumerates the 65,892 monomials, computes the normal and excess Chern coefficients, and checks \(8+4-6=6\). It rejects \(c>n\), rejects degree 11 for the unnecessarily larger \(c=5\) range, rejects degree 10 for the needed \(c=4\) range, and shows why vanishing only through degree eight cannot provide the degree-eight isomorphism. These checks do not purport to prove connectivity computationally.

## 9. New primary receipts

1. Nagel, J. (2004). Lectures on Nori's connectivity theorem. In S. Müller-Stach and C. Peters (Eds.), Transcendental aspects of algebraic cycles (London Mathematical Society Lecture Note Series, Vol. 313, pp. 235–275). Cambridge University Press. Opened author version: https://nagel49.perso.math.cnrs.fr/grenoble.pdf. Local read copy: tmp_sources/nagel2004_grenoble.pdf; 275,754 bytes; SHA256 698698745be12e286dbc0dff07e72b0b5b56ca45590c074e4b1cf5c8f9851035. Actual opened scope: notation and Theorem 4.1 on author p. 20; regularity, Exercise 5.8 and theorem discussion on p. 34; Theorem 5.11 and its correction note on p. 35, also inspected as an image. Author and published page numbering differ.
2. Nagel, J. (2002). Effective bounds for Hodge-theoretic connectivity. Journal of Algebraic Geometry, 11(1), 1–32. https://doi.org/10.1090/S1056-3911-01-00302-2. Opened author version: https://nagel49.perso.math.cnrs.fr/connect.pdf. Local read copy: tmp_sources/nagel2002_connect.pdf; 283,340 bytes; SHA256 dc71cd9a68e4e36f6c151f0bfb640a8a6b97ac9b8c4367f4cb12308ff88fbd3a. Actual opened scope: regularity and Theorem 2.4 on author p. 5; Theorem 3.13 on p. 23 and adjacent proof opening; the final bound derivation and Remark 3.14 on pp. 25–26; the immediate applications transition on p. 27. This is not a full-paper proof reading.
3. Friedlander, E. M. (2000). Relative Chow correspondences and the Griffiths group. Annales de l'Institut Fourier, 50(4), 1073–1098. https://doi.org/10.5802/aif.1785. Receipt hash is unchanged from the independent derivation: 9c75208c021bc0fe502fe7e3472f25615dd5e4524e8adc78ea371a1eb721c225. New opened scope for this comparison: Proposition 5.1 and the complete printed proof of Theorem 3.4, pp. 1093–1097. Proper descent is imported in the precise form explicitly used on p. 1097; Deligne's complete original proof was not reopened in this comparison.

The temporary primary PDFs are research inputs rather than deliverables. The complete original SA06 archive remains unavailable; its absence is not concealed by these primary receipts.
