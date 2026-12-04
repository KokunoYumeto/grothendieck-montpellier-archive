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
