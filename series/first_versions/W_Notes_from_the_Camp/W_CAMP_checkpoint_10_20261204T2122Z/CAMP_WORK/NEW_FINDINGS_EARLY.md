# Corrections noticed while writing the early functional-analysis sections

These are elementary consistency checks, not claims of new mathematical theorems or priority. The book explains the corrected mathematics without claiming discovery. They are reserved here for the edition's separate source-correction work. Unless otherwise stated, the calculations were checked by the writer; an independent audit of sections 2–3 remains to be done.

## NF-EARLY-1 — The published Weyl continuity condition and powers below one

Source: Grothendieck, *Réarrangements de fonctions et inégalités de convexité dans les algèbres de von Neumann munies d'une trace*, Exposé113, printed p.130, visually collated against the primary Numdam PDF. The printed weak-star lower semicontinuity condition for W conflicts with the accompanying example W_p(f)=integral f^p when0<p<1.

On the unit interval let f_n be the indicator of the first half of each of the n equal cells. Then f_n converges weak-star in L-infinity to the constant1/2: first test against continuous functions by uniform continuity, then against L1 functions by approximation and the uniform bound. But integral f_n^p=1/2, whereas integral(1/2)^p=2^(-p)>1/2. Thus W_p is not weak-star lower semicontinuous in f.

The precise usable convention in section sec:symmetric-functionals is that h↦W(e^h) is symmetric, convex and weak-star lower semicontinuous on L-infinity. For positive f bounded away from zero this gives the logarithmic-coordinate representation. Symmetry, log-coordinate convexity and bounded convergence-in-measure lower semicontinuity of W are sufficient to establish this convention. No converse at the zero boundary is asserted: uniformly bounded h gives a uniform positive lower bound for e^h, whereas bounded nonnegative f may approach zero. The manuscript's measure-convergence formulation on scans012–014 is closer to the viable convention. This is a distinction between the functional and its logarithmic pullback, not a change to the finite positive-variable inequalities.

## NF-EARLY-2 — Truncating a convex rearranged integral requires monotonicity

The example on the same printed p.130 suggests that integral from0 to t of alpha(f-decreasing(s))ds is convex for convex alpha without requiring alpha to be increasing. For t smaller than the full mass, take two equal cells, f=(1,0), g=(0,1), and alpha(r)=(r-1)^2. The top-one-coordinate functional has value0 on f and g, but value1/4 at their midpoint(1/2,1/2). It is therefore not convex. The full integral is convex without monotonicity; the truncated formula is convex under the additional assumption that alpha is increasing and convex. Section sec:symmetric-functionals states exactly these two cases.

## NF-EARLY-3 — Convexity after exponentiation is not logarithmic convexity

For alpha(r)=max(0,log r), alpha(exp h)=max(0,h) is convex, but alpha does not satisfy the geometric interpolation bound alpha(a^(1-theta)b^theta)≤alpha(a)^(1-theta)alpha(b)^theta. Set a=1,b=e^2,theta=1/2: the left side is1 and the right side is0. The correct nonnegative C2 condition for convexity after exponentiation is r²alpha''(r)+r alpha'(r)≥0. Logarithmic convexity requires convexity of log(alpha(exp h)) on its positive domain and is a stronger, separate hypothesis. This corrects an implication under consideration in the raw Weyl-functional pages; it is not presented as a new theorem.

## NF-EARLY-4 — Borel functional calculus does not identify all compact sets pointwise

Cote1 scan022 lines5–7 infers K⊂K' from equality of spectral projections associated with a compact K and a clopen representative K'. In the faithful diagonal representation of l-infinity=C(betaN) on l2, a nonprincipal singleton K⊂betaN has spectral projection0. Its continuous projection representative is the empty set, so that inference fails. The faithful normal finite trace tau(a)=sum2^(-n)a_n does not change the example. Faithfulness on continuous functions implies full support of the corresponding measure, but not that every nonempty Borel set has positive measure.

The corrected trace-ideal discussion uses equality modulo spectral null sets and the Stonean nature of finite-projection commutative corners. It does not assert that every compact subset of a Stonean space is open. The French transcription remains unchanged; FLAGS_1.tsv records the suspected source-level error for later scan review.

## NF-EARLY-5 — Uniform boundedness in the scalar Fatou formulation

Cote1 scan012 line18 omits a uniform L-infinity bound from a sequential convergence-in-measure condition; line33 gives the bounded formulation. For P(f)=integral f, which is weak-star continuous, f_n=-n times indicator(0,1/n) converges in measure to0 but P(f_n)=-1. Hence unrestricted measure convergence cannot be the intended condition. Section sec:symmetric-functionals uses the uniformly bounded condition and proves its equivalence with weak-star lower semicontinuity for finite-valued symmetric convex functionals on finite Lebesgue L-infinity, by dyadic conditional expectations and averaging within cells.

## Checked current results for the front findings list

These are results of the cited authors, not findings claimed by this monograph: Gao–Huang's preprint Theorem1.2 (label thm:ideals-gao-huang) and symmetrization Theorem1.3 (thm:ideals-symmetrization), both dated30November2026, with their new proofs read and checked relative to the identified classical inputs. Foralewski–Kolwicz–Piszczek's published Theorem3.1 (prop:ideals-pointwise-algebra) appeared online6November2026; its complete proof was read. Whether the algebra criterion itself is new in that paper is not claimed. Source hashes, exact read portions and standing are in the early FIELD, LITERATURE, FETCHED_SOURCES and CHECK_EVENTS records.


## NF-EARLY-6 — Two gaps in a published singular-trace argument

Source: Delgado, Posada, and Ruzhansky (2025), DOI10.1007/s11868-025-00721-7, published Theorem5.6, pp17–19. The complete proof was read and pp18–19 visually collated. Source hash bea9d8aaee22284e531f412d2ce2ab058eb33af6c08fdd8b46381fe524197447.

The hypotheses allow A=M_a beta(D) for bounded nonnegative a and nonnegative beta in every ell-p,p>1. The proof asserts A is positive. Let the circle have normalized Haar measure, a(x)=2+cos x, beta(n)=indicator(n=0). Then beta(D)=P0, A1=a, while A*1=P0 a=2. Thus A is not self-adjoint and cannot be positive. The stated source limit is (p-1)3^p→0, so all its hypotheses hold, but this example only refutes the positivity step: the final finite-rank trace conclusion still holds. Do not label the full theorem refuted.

Independently, its final displayed inequality bounds a normalized trace expression by a quantity assumed to have a limit; the text concludes that the trace expression has a limit. Such domination proves boundedness, not convergence, unless the bound tends to0 or an additional Tauberian or comparison argument is given. A positive nonzero limiting majorant does not supply that missing argument. The book therefore relies on the direct tensor and finite-block formulas, not Theorem5.6. Root was sent the exact source for an independent audit.

A separate typographical repair in published equation(3.2), p7, replaces A tensor B by its positive modulus in the diagonal singular expansion. The direct singular-vector proof establishes Theorem3.5 with that repair. Its trace proof can use arbitrary orthonormal product bases and absolute summation; it need not assume the two singular families can both be completed with a single matched zero index set.

Independent check,4December2026: /root (GPT-6 Astra Pro, inherited setting) read published pp17–19 directly and verified both defects and the exact counterexample to positivity. Root also observed that the source sentence calling beta(D) trace class is stronger than(A1), which only supplies every S_p for p>1; the later S_p estimate is valid. Full final theorem remains unrefuted by these checks.

## NF-EARLY-07. The unrestricted fractional-power constant one is false

Raw references: cote1 scans143 and146. The questions suggest monotonicity in r of Tr|H^r−K^r|^(p/r), for arbitrary p>0, and a constant-one bound by Tr|H−K|^p. Take P=diag(1,0), v=(24/25,7/25), Q=vv*, H=P and K=P+Q. Direct multiplication gives sqrt(K)=[[172,21],[21,28]]/125. Thus D=sqrt(K)−P=[[47,21],[21,28]]/125 is positive definite with trace3/5 and determinant7/125. At p=1/4,r=1/2, Tr D^(1/2)=sqrt(3/5+2sqrt(35)/25)>1, whereas Tr|K−H|^(1/4)=Tr Q=1. The strict comparison is exact: 7/125>1/25. This also disproves increasing dependence on r, since the value at r=1 is1. The established constant-one statement has p≥r; Ricard2018 supplies a parameter-dependent constant for all p>0. This computation was derived and algebraically checked during the present run; no novelty claim or priority conclusion is made. Parent nonauthor verification requested.

Independent nonauthor verification: /root, GPT-6 Astra Pro, inherited reasoning setting,4 December2026. Root checked the exact square, K entries, trace/determinant of D and strict radical inequality. The new exact check remains in this findings file.

## NF-EARLY-8 — Two false finiteness claims in a 2026 Matlis-duality exposition

Source: Behruz Sadeqi, *On the Matlis Reflexive Modules*, arXiv:2609.06297v1, 5 September 2026. Entire 12-page primary preprint read; printed pp.8 and11 also visually collated. SHA-256: `8994aa902bc03fbb1788addeb3a283dd222df0f71790921e52dc4142653e82fc`. These are elementary source corrections, not claims of mathematical novelty. The correct complete-local minimax criterion was checked in Henning Krause, *On Matlis reflexive modules*, Pacific Journal of Mathematics337(2)(2025),257–272, §§2–6, especially Proposition6.1 and Lemmas5.1–5.3. The chapter explains that criterion and does not rely on the two false assertions.

### (a) Example2.7 is not minimax

Let A=Z_p and P=⊕_{n≥1} A/p^nA. The paper asserts that A⊕P is minimax because the quotient by A is Artinian. But P has the strict decreasing chain P_N=⊕_{n≥N} A/p^nA, so it is not Artinian. The stronger minimax claim also fails, independent of the particular proposed submodule: for any finitely generated A-submodule N⊂A⊕P, the projection of N to P is contained in the sum of finitely many summands. Choose N0 beyond those indices. Then A⊕P=(A⊕P_{<N0})⊕P_{≥N0} and N lies in the first factor. Hence (A⊕P)/N has the infinite tail P_{≥N0} as a direct summand, and cannot be Artinian. Thus no finitely generated submodule gives an Artinian quotient. A correct comparable example is A⊕(Q_p/Z_p), or the nonsplit extension 0→A→Q_p→Q_p/Z_p→0: its quotient is the Artinian injective hull.

### (b) Proposition2.15's final equivalence imposes an incorrect chain condition

The proposition's final sentence asserts, as an equivalent condition for Matlis reflexivity, pure-injectivity together with the property that every family of nonzero submodules has a maximal element under inclusion. Let A be a complete DVR with fraction field K and E=K/A. The ordinary Matlis theorem gives D(E)=A and D(A)=E, with canonical biduality, so E is reflexive (and injective, hence pure-injective). Its submodules E[π^n]=π^{-n}A/A, n≥1, form a strict ascending chain. That family has no maximal member. This directly refutes the final equivalence. The checked replacement is absence of an infinite direct sum of nonzero modules as a **subquotient**, together with the complete Noetherian local hypotheses of Krause's Proposition6.1. No claim is made here that the first sentence of Proposition2.15 has been independently classified in every stated generality.

### A separate proof-level error, without a theorem-level refutation

In the implication (3)⇒(2) of Theorem2.1, p.7, the preprint says that absence of infinite direct-sum subquotients forces Supp(M) to be a finite set of prime ideals. This is false: M=R=k[[x,y]] is Noetherian, so every subquotient is Noetherian and cannot be an infinite direct sum of nonzero modules, while Supp_R(R)=Spec R is infinite (for example the distinct primes (x−y^n), n≥1). Krause's proof uses finite support among the **maximal-ideal completion factors**, a different notion defined at p.260; it does not assert finite ordinary prime support. This invalid sentence does not refute the correct minimax equivalence itself.

Status: checked by /root/read_early, GPT-6 Astra Pro, inherited setting, 4 December2026. Parent was notified; an independent nonauthor reading remains required before labelling this an independently audited correction.

## NF-EARLY-9 — A published Fitting-ideal decomposition fails globally

Source: Somayeh Hadjirezaei, *A note on the first nonzero Fitting ideal of a module*, Categories and General Algebraic Structures with Applications 25(1) (2026), 25–34, DOI10.48308/cgasa.25.1.25, Theorem2.2, pp.27–28. The complete ten-page paper was read. SHA-256: `7d3c6792666f0b69ef6593c00502794d41470d4599325b32d2fdb830bbcbc067`. This is an exact source check; no novelty or priority claim is made. The theorem is excluded from reliance in the book. Its independent elementary Lemma4.1 and Theorem4.2 have separate valid proofs and can still be used.

Let R=Z[x], f=x²+5, P=(f), S=R/P=Z[s] with s²=−5, and M=I=(2,1+s)⊂S. The ring R is a Noetherian UFD and P is prime. In the Z-basis e1=2,e2=1+s of I, multiplication by s has matrix A=[[-1,−3],[2,1]], with A²=−5I. Therefore an exact R-module presentation is R² --(xI−A)--> R² --> I -->0, where xI−A=[[x+1,3],[−2,x−1]]. Exactness follows by reducing every polynomial vector using x=A to a unique constant vector in Z². Its determinant is x²+5, so the first nonzero Fitting ideal is Fitt0(M)=P. Moreover M_P is nonzero and is killed by f; it is one-dimensional over Frac(S), the residue field of R_P. All hypotheses of the published theorem hold.

The asserted decomposition M≅R/P⊕N with N projective of constant rank would imply rank_R(N)=0, because M is R-torsion. A projective module of rank zero over a domain is zero, so it would give I≅S. But [S:I]=2, and a principal ideal of index2 would have a generator a+bs with |N(a+bs)|=a²+5b²=2, which has no integral solution. Thus I is not principal and I≇S. In fact I²=(2): all products are even, and the generators4 and (2+2s)−(−4+2s)=6 generate2.

The proof's invalid step draws a conclusion about the original presentation row after a basis change performed only over the localization R_P. Such local row operations need not descend to a global basis change. A valid general replacement is Stacks tag07Z6, Lemma15.8.10: a principal regular first nonzero Fitting ideal gives a projective quotient after the indicated torsion submodule is removed; it does not make that torsion submodule globally cyclic.

Independent nonauthor verification,4 December2026: /root, GPT-6 Astra Pro, inherited setting, read the definitions and complete original proof on pp.25–28 and viewed pp.27–28; checked the matrix, exactness, Fitting ideal, nonzero localized torsion, projective-rank argument and norm obstruction. PASS.

## NF-EARLY-10 — A degenerate localization hypothesis in a formalization exposition

Ramos, de Queiroz and de Oliveira, *A Prime-Generated Formalization of Nagata’s Factoriality Theorem in Lean4*, arXiv:2604.05238v1,6 April2026, has been read in full (23pages). Its main prime-generated theorem and its mathematical proof are sound in the checked portions; its formal artifact has not been run here. In §2.4, Remark3.4 and §6.1, the prose says the condition that every element of a multiplicative submonoid is prime or a unit can serve the single-prime-generator case, degenerating only with several prime generators. In fact that condition forces **every member to be a unit**: if a nonunit prime p belongs to the submonoid, then p² belongs too, and is neither prime nor a unit. The paper itself correctly observes the obstruction X² in §8.1. This is an internal inconsistency of the informal explanation, not a counterexample to its corrected prime-generated theorem or to a Lean-checked implication. No novelty claim is made; independent audit has not yet been requested.

## NF-EARLY-11 — The scope of irreducible-component uniqueness

Jacob Miller, *Primary decompositions via exponent matrices*, arXiv2609.25409v1, p.2 §2.1, says that any minimal irreducible decomposition is unique up to permutation. The sentence needs the restriction to **monomial components**; it is false for arbitrary irreducible components, even when the ideal being decomposed is monomial. In k[x,y],

m²=(y,x²)∩(x,y²)=(y,x²)∩(x+y,y²), with m=(x,y).

All three components have quotient k[t]/(t²), hence simple socle and are irreducible. Both decompositions are irredundant. For the second equality, both components contain m², each quotient has length2, and their sum is m; the exact intersection/sum sequence gives intersection colength3, the colength of m². The components (x,y²) and (x+y,y²) are distinct. The complete eight-page preprint and its main Theorem3.1 were read; pp4–5 were visually collated. The main exponent-subset theorem is valid and proved in sec:primary-decomposition. This scope correction does not refute it. No novelty or priority claim is made; checked by /root/read_early, GPT-6 Astra Pro, inherited setting,4 December2026; nonauthor audit pending.

## NF-EARLY-12 — An invariant-ring claim in Yuan’s ancillary example

Source: Shuen Yuan, *On logarithmic derivatives* (1968), printed p.50, Remark2.11, read in the original Numdam PDF and visually collated at PDF page11. In characteristic two the displayed derivation is δ′x=y⁴, δ′y=x², δ′z=xyz. The remark then identifies its kernel with E[x²,y²,z²]. But

δ′(x³+y⁵)=3x²y⁴+5y⁴x²=0,

while x³+y⁵ cannot lie in that square-variable polynomial subring: its two monomials have odd exponents. Thus the displayed invariant ring is incorrect. This check is restricted to that assertion and consequences asserted from it. It does not refute Theorems2.6 or2.9 under their stated hypotheses, nor the independent §3.1 example or §3.2 computation used in the book. No novelty or priority claim is made.

Author check: /root/read_early, GPT-6 Astra Pro, inherited setting,4 December2026. **Independent nonauthor audit PASS:** /root, same model and inherited setting,4 December2026, after reading original pp49–50 and viewing Yuan1968_page11.png. The audit verifies the derivative and the monomial obstruction over every field E of characteristic two.

## NF-EARLY-13 — A missing determinant twist in binary-form duality

Source: Soham Mondal and T. E. Venkata Balaji, *Classifying binary quadratic forms using Clifford invariants*, arXiv2602.16815v1 (18February2026), Theorem5.4 and its complete proof, printed pp30–31; published in Proceedings of the Mathematical Sciences136, article20,17July2026, DOI10.1007/s12044-026-00862-9. The accepted arXiv proof was read and its pp30–31 visually collated; the subscription-only published full text was not read. SHA256: f092607a751047b844634a2e37b0dda6ad7f34dbde65429463e510b4b55a68a2.

The theorem asserts a natural bijection between classical L-valued quadratic forms on a rank-two bundle E and on E-dual, with the same L. Take S=P1 over a field k, E=O(-1)⊕O(-1), and L=O. Quadratic maps E→O are sections of Sym²(E-dual)=O(2)³, giving a nine-dimensional k-vector space. Quadratic maps E-dual→O are sections of Sym²(E)=O(-2)³, so there is only the zero map. Thus the asserted bijection fails, even as a bijection of sets over a finite field, where the cardinalities are |k|^9 and1. The source's local formula reverses the coefficients (a,b,c) to(c,-b,a), but its globalization paragraph omits the determinant twist.

The canonical rank-two identification E-dual≅E⊗det(E)^(-1) instead gives q-ad:E-dual→L⊗det(E)^(-2). Applying this twice restores the original bundle and target line, and the coordinate formula is exactly cx²-bxy+ay². A same-L version requires extra trivialization data. This correction is limited to Theorem5.4's same-L assertion and any consequences that use it; it does not refute the main traceable Clifford-pair classification Theorem3.1, whose full proof was read and reconstructed in the book. No novelty or priority claim is made. Author check: /root/read_early, GPT-6 Astra Pro, inherited setting,4December2026. Independent nonauthor audit PASS: /root, GPT-6 Astra Pro, inherited setting,4December2026, read pp30–31 and viewed originalp31, verified the P1 counterexample and the determinant twist. Audit: MONDAL_BALAJI_DUALITY_INDEPENDENT.md. The claim is restricted to the actually read deposited v1.

## NF-EARLY-14 — A removed tower-structure assertion in a deposited version

Source: Srinivasan Srimathy, *Artin-Schreier-Witt lifts of purely inseparable extensions*, arXiv2410.21612v2 (14January2025), LemmaA.8 and proof, p14, and its consequence TheoremA.1. Complete16-page preprint read; originalp14 visually collated. SHA256:e28e712470ab254c656984663c62d4ef291bdb077ab2f753f0be2d6dbb0dcf09. **Version boundary:** the work was published25July2026 in Mathematische Zeitschrift313,article80,DOI10.1007/s00209-026-04105-5. Its publicly readable AppendixA is now the four-item Artin–Schreier valuation discussion and no longer contains the old structure theorem or LemmaA.8. The published subscription main text was not read. This finding concerns the depositedv2 only, and the removal is acknowledged.

Let K=F2(t) with the valuation t=0. Define u²+u=t and v²+v=1+tu, and put L=K(u),M=L(v). The first polynomial is irreducible overK: t has an odd-order pole at infinity, while any negative pole of b²+b has even order. At t=0 it reduces to U²+U, with two distinct F2 roots, so L/K is split. At either prime above0, the second polynomial reduces to V²+V+1, irreducible overF2; its derivative is1. Hence M/L is unramified quadratic at each chosen valuation. The second polynomial is irreducible overL because Tr_L/K(1+tu)=t; if1+tu=b²+b, taking trace would give t=Tr(b)²+Tr(b), impossible.

The map sigma(u)=u+1,sigma(v)=v+u respects both equations, since (v+u)²+(v+u)=1+tu+t=1+t(u+1). Moreover sigma²(v)=v+1, so sigma has order4 and M/K is cyclic of degree4. This contradicts the split-then-unramified half of deposited LemmaA.8 and the corresponding unrestricted structure conclusion. The invalid step asserts that an unramified residue lift must occur as a degree-p subfield of the given global cyclic extension over a nonhenselian base. The decomposition subgroup need not supply such a global subfield. The other direction of A.8 is not refuted by this example.

The valid main cyclic-lifting theorem4.1 depends on Theorems5.9/6.7 and AppendixB, not this removed AppendixA argument. Its proof is reconstructed in the book. A minor sign repair in the leading coefficient of AppendixB.3 is also explicit there: reducing t^(-p^ell)(f^p-f) gives -b_s^(1/p^s)t^(-p^(ell-s)) plus lower-pole terms, not the displayed positive coefficient for oddp; its valuation argument is unchanged. No novelty or priority claim is made. Author check:/root/read_early,GPT-6 Astra Pro,inherited setting,4December2026. Independent nonauthor PASS: /root/read_documents, GPT-6 Astra Pro, inherited setting,4December2026; see audit/EARLY_NF14_17_INDEPENDENT_READ_DOCUMENTS.md for exact ranges and scope.

## NF-EARLY-15 — Naturality in the finite-subdiagram homotopy-limit proof

Source: Leovigildo Alonso Tarrío, Raúl Alvite Pazó and Ana Jeremías López, *Homotopy limits of complexes*, arXiv2607.28117v1 (30July2026), Theorems2.6–2.7, printed pp20–23, using the evaluation maps of Proposition2.2, pp12–13. Complete Sections1–3, pp1–26, were read; original pp20,21,23 visually collated. SHA256:2f601660750ed144e241250b4cb734ff3e19ece93e3aa0bb6da41f0af62b58ed.

The proof uses the poset of finite subsets E with maximum μ_E and maps φ_E:holim(F|E)→F(μ_E) given by evaluation at that maximum. It then treats their cones as a diagram fitting into a short exact sequence of diagrams and takes the inverse limit of φ_E. With the stated restriction maps, φ_E is not natural. Take the two-element poset a<b and the constant complex F=Z in degree zero. For E={a,b} and E'={a}, degree-zero Roos cochains are (x_a,x_b). Restriction to E', followed by φ_E', yields x_a; applying φ_E and then the constant transition yields x_b. The square does not commute.

The theorem is not refuted. The opposite map ψ_E:F(μ_E)→holim(F|E), defined by all transition maps from the maximum in Roos degree zero, is natural under inclusions. It is the homotopy equivalence already constructed in Proposition2.2. Replace the nonnatural φ_E diagram by ψ_E and use Cone(ψ_E). The flabbiness/finite-cohomological-dimension proof then applies to an actual diagram of complexes. Alternatively an explicit homotopy-coherent replacement of the printed φ_E would be needed; it is not supplied in that argument. The book presents the natural augmentation and its proof architecture; the exact newly checked two-object defect is retained here. The finding is a repairable proof gap, not a counterexample to Theorems2.6–2.7 or Corollary3.2. No novelty or priority claim is made. Author check:/root/read_early,GPT-6 Astra Pro,inherited setting,4December2026. Independent nonauthor PASS: /root/read_documents, GPT-6 Astra Pro, inherited setting,4December2026; see audit/EARLY_NF14_17_INDEPENDENT_READ_DOCUMENTS.md for exact ranges and scope.

## NF-EARLY-16 — Closure of a tail-variable product ideal

Source: Francesco Baldassarri, *Closed exact categories of modules over generalized adic rings. Part1: The bounded case*, arXiv2510.00848v4 (31March2026), Example2.4.8 second example, printed p18. Complete Sections2.2–2.4 were read; original pp17–18 visually collated. SHA256:e82392ed91b7336100ab644c1127fd43f16f2609394715ba05086e2a0eb2f604.

The example takes R=Z[X_i:i∈N], with fundamental open ideals I_j=(X_i:i≥j), and asserts that closure(I_j1 I_j2)=I_max(j1,j2), concluding that R is clop but not op. The closure assertion is false. Let J=I_j1 I_j2. It is a monomial ideal generated by degree-two monomials with the indicated tail conditions. For any f outside J, choose n larger than every index of a variable appearing in f. Modulo I_n, the polynomial f is unchanged, and at least one of its monomials remains outside the image of J. Hence f is not in J+I_n. Since closure(J)=intersection_n(J+I_n), this proves closure(J)=J.

In particular, for m=max(j1,j2) and n>m, the degree-one monomial X_m belongs neither to J nor to J+I_n, even though X_m∈I_m. The product J is not open, because it contains no degree-one tail variable and therefore contains no I_n. Thus the proposed ring is not clop. The invalid step takes the intersection only of the displayed basic ideals containing J, instead of all open neighborhoods J+I_n of J. This finding concerns the second example only. Proposition2.4.4, that separated completion preserves the clop property, has an independent correct closure-inclusion proof, and the first example of2.4.8 is correct; both are used in the book. No global refutation of the categorical theory or novelty claim is made. Author check:/root/read_early,GPT-6 Astra Pro,inherited setting,4December2026. Independent nonauthor PASS: /root/read_documents, GPT-6 Astra Pro, inherited setting,4December2026; see audit/EARLY_NF14_17_INDEPENDENT_READ_DOCUMENTS.md for exact ranges and scope.

## NF-EARLY-17 — Signed multiplicities in overlapping current charts

Source: Nicola Cavallucci, Denis Marti, Andrea Mondino and Raquel Perales, *Orientability of metric manifolds and metric spaces with curvature bounds*, arXiv2610.03968v1 (2October2026), Definition4.6 p22, equation(4.1) and Lemma4.10 p23. These pages were read and visually collated. SHA256:3ed4399f180c9f414ea4ea86c5055c2955e7ea00424b3491ccfcc41c268f15ba.

Definition4.6 calls any collection with T=sum(phi_i#[[theta_i]]) and additive masses a parametrization, without requiring disjoint image charts. Equation(4.1) then sets theta=sum(theta_i composed with phi_i inverse), and claims ||T||=|theta|lambda_E H^k on E. This signed formula fails for allowed overlapping charts with opposite coordinate orientations.

Take X=R, K1=K2=[0,1], phi1(t)=t, phi2(t)=1−t, theta1=1_[0,1], theta2=−1_[0,1]. For any test (f,pi), phi2#[[theta2]](f,pi)=integral_0^1 (−1)f(1−t)(−pi'(1−t))dt=integral_0^1 f(x)pi'(x)dx, the same positive interval current as phi1#[[theta1]]. Thus T=2[[0,1]] and its mass is2 times Lebesgue measure on[0,1]; the two chart masses add exactly, satisfying Definition4.6. But the displayed theta is1−1=0 almost everywhere on(0,1), and lambda_E=1, so the claimed mass formula would give zero.

The repair is to use pairwise disjoint image charts, or incorporate the relative orientation signs before adding signed coefficients. The absolute multiplicity is well defined after this correction. This is a defect in the general signed parametrization formula and the formulation of Lemma4.10 using it, not a counterexample to the orientation correspondence of Section6: construction(6.1) explicitly uses pairwise disjoint compact charts and degree signs, so its mass calculation has the required convention. The book uses that disjoint-chart construction and the independently reconstructed elementary dense-length-submanifold result, Proposition6.10. No novelty or priority claim is made. Author check:/root/read_early,GPT-6 Astra Pro,inherited setting,4December2026. Independent nonauthor PASS: /root/read_documents, GPT-6 Astra Pro, inherited setting,4December2026; see audit/EARLY_NF14_17_INDEPENDENT_READ_DOCUMENTS.md for exact ranges and scope.

## NF18 — Kuhlmann preprint Lemma 3.15 requires an irreducibility restriction

**Origin and status:** first identified by the middle writer; independently checked by /root/read_early, GPT-6 Astra Pro, inherited setting, 4 December 2026. This is a defect in the inspected author preprint dated 22 November 2021, not a claim about an unread published revision. It does not invalidate Theorem 3.16, whose associated minimal polynomial is irreducible.

**Primary source:** F.-V. Kuhlmann, *Approximation types describing extensions of valuations to rational function fields*, https://www.valth.eu/at.pdf, cached `WEB_SOURCES_MIDDLE/Kuhlmann_approximation_types.pdf`, SHA256 `df1a8b063425860f883b9459fd767aa39b49451825672e96934e08f2f30298af`. Independently read definitions pp.12–16 and all pp.19–24, including complete Lemmas 3.11–3.12 and Theorems 3.13/3.16. Lemma 3.15 and its proof are on p.23.

**Exact defect:** the lemma takes an arbitrary polynomial f whose value is not fixed by an algebraic immediate approximation type and an arbitrary root a. Its proof finds another root a_i realizing the type, then asserts an automorphism of the algebraic closure over K carrying a to a_i. Roots in different irreducible factors need not be conjugate.

**Concrete counterexample:** take K=Q with v_3 and the Newton family a_0=1, a_(n+1)=(a_n+7/a_n)/2 from section m08. Its limit theta in Q_3 satisfies theta^2=7 and is not rational. The associated immediate approximation type has empty intersection in Q. Set f(X)=X(X^2-7). Each a_n is a 3-adic unit, so v_3(f(a_n))=v_3(a_n^2-7)=2^n, which is not eventually constant. Yet the permitted root a=0 lies in Q, so K(a)=Q and no extension of the valuation can make a realize this type. For example all a_n are 1 modulo 3 while v_3(0-a_n)=0, below every displayed positive approximation radius.

**Book disposition:** m08 already limits the lemma to the irreducible/minimal-polynomial use and proves the constructions by a direct root-factor argument. The counterexample is retained here, outside the exposition.


## NF19 — A pure-cyclic selection step in Kaplansky1952

The middle writer had already noticed that the raw exercise's smallest-annihilator hint needs a qualification. Independent audit by /root/read_early, GPT-6 Astra Pro, inherited setting,4December2026, now checks that the original Theorem14 proof itself contains this inference (printed339–340). Primary article: Irving Kaplansky, *Modules over Dedekind rings and valuation rings*,1952, https://scispace.com/pdf/modules-over-dedekind-rings-and-valuation-rings-5f2hjvdkub.pdf. Complete Section5 and Lemma2p329 were independently read through the web PDF; no local download/hash is claimed.

The statement that a generator with smallest annihilator among an arbitrary finite generating list necessarily spans a pure submodule is false. Let A be a maximal valuation ring with value group Z×Z lexicographic, J the prime of elements with positive first valuation coordinate, and s have value(0,1). In M=A/J, the generating list(s,1) has equal annihilators J. But sM is not pure: its intersection with sM is sM, whereas s(sM)=s²M is strictly smaller. A full Hahn field with this value group supplies such a maximal valuation ring. This refutes the indicated selection inference, not the cyclic-decomposition theorem.

A complete repair is included in m11. Put J=Ann(M), the minimum of the finitely many generator annihilators. Some generator x with annihilator J cannot be replaced within x+mM by an element with larger annihilator: otherwise replace all generators having annihilator J, retain the others, and apply Nakayama. The new list still generates M but the intersection of its finitely many linearly ordered annihilators strictly contains J, a contradiction. If bx=az violates purity of Ax, comparability gives a=bc with c in m and b not in J. Then b(x−cz)=0, while x−cz is congruent to x modulo mM and has annihilator strictly containing J. This is impossible by the choice of x. The original correct annihilator-preserving congruence lift then splits this pure cyclic submodule after induction on the quotient. Parent independent check requested; no novelty or priority claim.


## NF20 — Product over a cover in the 1968 approximation proof

Source: P.R. Chernoff, R.A. Rasala and W.C. Waterhouse, *The Stone–Weierstrass theorem for valuable fields*, Pacific Journal of Mathematics27(2)(1968),233–240, Lemma3 proof printed235–236. Original publisher PDF https://msp.org/pjm/1968/27-2/pjm-v27-n2-p03-s.pdf, cached WEB_SOURCES_MIDDLE/Chernoff_Rasala_Waterhouse_1968.pdf, SHA256ff5845f16a161615cc95848234dbeecb46e57fa9b00a6b8d6cfe34e934d6bf5d1. All valued-field arguments233–236 read independently; original234–236 visually collated. The middle writer first identified and repaired the inference; independent /root/read_early audit, GPT-6 Astra Pro, inherited setting,4December2026, confirms it.

For fixed y outside a clopen V, the printed proof takes functions g_xy bounded by one, equal to one at x and zero at y. It covers V by neighborhoods where the respective function is near one, then claims their product is near one throughout V. This is false. In K={0,1,2} inside Q3, take V={1,2}, y=0, g_10(T)=T(2−T), and g_20(T)=T(T−1)/2. Both polynomials are integral-valued on K and have exactly the required endpoint values. Singleton neighborhoods cover V, but their product vanishes at both points of V instead of being near one.

The repair is h_y=1−product_x(1−g_xy), which is near one when any one factor g_xy is near one and remains zero at y. The subsequent product over the complement cover then works. Equivalently reverse the cover order, as m13 does: a product controls the complement first, then a complement of product controls V. The approximation theorem and its hypotheses remain valid. No novelty or priority claim.


## NF21 — Residue counting sees the closure of a set

Source: P. Bürgisser, A. Kulkarni and A. Lerario, *Nonarchimedean integral geometry*, Selecta Mathematica32,article10(2026), published5January2026, DOI10.1007/s00029-025-01120-y, equation2.1.5 on p13. Primary PDF https://link.springer.com/content/pdf/10.1007/s00029-025-01120-y.pdf, cached WEB_SOURCES_MIDDLE/Burgisser_Kulkarni_Lerario_2026.pdf, SHA25691d5ef98bfad3214638f7feacc826a17370b6dfce8e4cceb283c93e94fbb6166. Middle writer first identified the defect; independent /root/read_early audit, GPT-6 Astra Pro, inherited setting,4December2026, read12–13 and visually collated13.

Equation2.1.5 claims normalized counts of residue classes met by X converge to its Haar measure for every Borel subset X of R^n. Let R=Zp,n=1,X=Z. This is a countable dense Borel subset with Haar measure zero; every singleton has measure zero because it lies in balls of measures p^(−k). Yet X meets all p^k residue classes at every level, so the claimed limit equals one. In general the residue neighborhoods decrease to the closure of X, and the limit computes the measure of that closure. The closed-set statement2.1.4 and the closed-set use inside the radial-moment proof remain valid. The book uses precisely that scope and independently sums annuli for Proposition2.1.3(2). This does not refute the later integral-geometric theorem, whose proof is not relied on here. No novelty or priority claim.
