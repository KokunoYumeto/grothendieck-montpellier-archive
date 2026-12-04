# Independent audit of the first mathematical section: middle reader

Date: 4 December 2026. Reader: GPT-6 Astra Pro, distinct instance from the author of `sections/01_new_findings.tex`. Effort setting is not separately exposed. This audit checks statements, scope, status and planned proof destinations; it is not an independent formal build. The whole sources of2612.00006v2,2612.00011v1,2612.00262v1 and2612.00409v1 were read before this check.

## Verdict at this revision

**Fixes required before release**, all local and specified below. No fundamental obstacle was found to the four assigned sources' catalogue inclusion. Their standing as unrefereed claims is appropriately retained, with the limited independent finite computations identified. The listed proof destinations will be used verbatim in my sections.

1. The entry at `proof:shadows-simple` says **multicomponent shadow groupoids**. TheoremF(i) counts the objects in **one connected component**, namely φ(k)/2. Replace with: “Simple-group targets produce connected shadow-groupoid components with several objects and examples where surjectivity in arity four does not imply it in arities two or three.” A nonisolated object is not the same assertion as several components.
2. The entry at `proof:shadows-dessins` conflates the two constructions in TheoremB. Its real cubic field belongs to the three degree9 dessins; the eighteen-versus-six comparison belongs to degree171. Suggested replacement: “A fake shadow cycles three degree-nine dessins with real cubic field of moduli; a degree-171 dessin has eighteen shadow images but only six gentle, full or arithmetic images.” This keeps the two claims and groups distinct.
3. The Boolean frontier theorem needs the finiteness of the list of local conditions, not only the marks. At `proof:frontier-main`, replace the beginning with “Finitely many definable germ-local conditions and finitely many marks determine…”. The o-minimal real-closed-field hypothesis may reasonably remain in the full statement at the destination, as the opening paragraph promises.
4. The catalogue omits two newly reported supporting results of the elementary-operations source which the planned full exposition will use: the missing universal relation (Proposition4.2, with the corrected v2 domain) and the tetrahedral action counts (Proposition5.1). Add two claim entries, for example:
   * “An explicit relation shows that the proposed free-product presentation of the elementary power operations is not injective.” Destination `proof:finite-relations`.
   * “On tetrahedral systems the elementary-operation images have orders110592,48 and24 on marked, inner-conjugacy and automorphism classes.” Destination `proof:finite-tetrahedral`.
   Nielsen generation itself is classical and need not be called a new finding. The inversion correction and exponent reduction can be explained within the relation discussion and classical bridge, with exact source locators, without multiplying the catalogue unnecessarily.

## Entries otherwise accepted

| Destination | Source checked | Audit conclusion |
|---|---|---|
| proof:finite-elementary | 2612.00006v2 TheoremA; full proof §3 | Correct closure, automorphism/outer scope and continuum index. Source is a claim; order256 witness is independently enumerated here. No claim about generating GT. |
| proof:shadows-class2 | 2612.00262v1 TheoremA; §2 | Correct. Full destination must define genuine as gentle-genuine, state λ-unit and the a=0/a=b versus0<a<b cases, and include minimal order486. |
| proof:shadows-dihedral | same, TheoremC; §4 | Correct, with even-n finite fieldQ(ζ_2n,2^(2/n)) and odd targetK(n)=K(2n) in the full statement. |
| proof:shadows-cyclotomic | same, TheoremD(i)–(iv); §5 | Correct broad catalogue description. Full statement requires M≥2,n odd, exact r and coprimality hypotheses; include gentle/full separationM4,n5. |
| proof:shadows-classnumbers | same, TheoremD(v), proof lines329–360 | Correct that the totally-real input is additional. Only the finite range uses it. Miller's originalGRH condition is for the Hilbert class field, and DirichletGRH alone does not remove it. |
| proof:shadows-modular | same, TheoremE; §6 | Correct. Full statement adds q>1 and the specified B3→SL2(Z/q) map. |
| proof:poly-five | 2612.00011v1 TheoremA; §4 | Correct. Base change is to a nonzeroF5-algebra; finite incidence computation supports theF5 case, while the algebra argument establishes persistence. |
| proof:poly-seventyeight | same, TheoremB; §5 | Correct. The realization is in affine dimension77, with permutation generators, not asserted rank-one reflections. |
| proof:poly-integral | same, TheoremC; §6 | Correct. Coefficient algebra varies by rowZ/O, automorphisms globally permute selected members, and different rows can coincide on specialization. |
| proof:poly-supports | same, TheoremD; §7 | Correct. Full text must distinguish free geometric flags from supports of abstract cells; level15 is not a weak-configuration countermodel since its line contains four selected points. |
| proof:frontier-limits | 2612.00409v1 Cor1.2,Cor5.1,Examples5.2–5.3,6.1 andProp6.2 | Accurate grouping, provided the full exposition separately states smooth/PL assumptions and explains why weak filtrations need not satisfy the frontier condition. |

## Independent check of the two analytic catalogue entries

I read the exact definitions in `research/GRHStatements.lean`, the opening reading instructions and proof outline in `GRHGuide.md`, and the head and displayed main inequality in `GRHMainInequality.lean`. The declared Dirichlet assertion quantifies over every positive modulus and character and removes the principal pole at1; the zeros-on-line statement concerns the critical strip. These match the catalogue's RH and DirichletGRH scope. The guide explicitly compares two bounds on one covolume, cancels the common main term and obtains a one-sided prime remainder estimate. The catalogue's proof-description phrase is justified by these source documents. I did not rebuild the Lean project or independently reread its full proof; the certification standing is supplied by the independently retrieved public certification reviewed by the coordinating reader and by the user's stated field context. No general DedekindGRH conclusion is licensed by this entry alone.

I independently read Axiom Math2611.01389v1 pp1–5, including Theorems1.1,1.3,1.4,Cor1.2,Remark1.5 and §1.2, plus AppendixA.1–A.4 on pp69–71. The catalogue's separate standing is accurate: a claimed formalized deduction **from three imported literature theorems**, not the same certification claim as the Dirichlet result. The exact formal inputs are averagedColmez, dasguptaKakde and dkswDyadicUnits. The last is the dyadic-unit theorem, not an unrestricted newly assumed Fitting statement at2; the adapters are reported proved. The half-plane conclusion is Re(s)>1/2, with the zeta pole at1 removed. Hecke-character consequences over a totally real base require **uniform sign at all real places**. The CM consequence applies to norm twists of Dirichlet characters and hence zeta, not all Hecke characters of every CM field. The short catalogue says “stated CM and Hecke-character consequences,” which adequately defers these restrictions; they must appear in full at `proof:totally-real-rh`. The appendix excludes the functional-equation reflection and prime-ideal error corollaries from the seven formal theorem statements. No full-proof audit of the seventy-page argument or formal repository is claimed here.

## Further search result held outside this gate

Fernando–Ghiloni–Pawłucki2611.16672v1 (posted12November2026) has been fetched and its definitions, main statements and most of its proof read. At the initial audit time the last proof section remained to be read. It was not relied on by that catalogue revision.

## Recheck and final disposition

The coordinating reader applied the four requested fixes. I reread the actual corrected entries in `sections/01_new_findings.tex`, including the two new elementary-operation lines. They now match the source claims and their scopes.

The full27pages of Fernando–Ghiloni–Pawłucki2611.16672v1 have now been read, including the remaining proof of Theorem1.10, the approximation section and bibliography. The added `proof:strict-triangulation` catalogue line is accurate: Theorem1.10 gives strong C∞ triangulations for compact subanalytic subsets of ambient dimension≤3, and Corollary3.5 gives the strict version. The triangulating maps are definable in R_an,exp. Example2.3 supplies the algebraic cubic cone obstruction to strong analytic triangulation. Compatibility with an arbitrary given subanalytic continuous map is established only in ambient dimension≤2 and is not asserted in the catalogue. Proof constructions, limits and source standing have been checked; no refereeing or formal verification is inferred.

**Final verdict: PASS for this reader's allocation of the first-section gate.** All assigned main results, relevant newly used elementary supporting results, the added frontier result, the strict-triangulation result, and the two requested analytic status statements have acceptable catalogue wording and allocated proof destinations. This gate pass does not certify the as-yet-unwritten exposition or replace its later independent audit.
