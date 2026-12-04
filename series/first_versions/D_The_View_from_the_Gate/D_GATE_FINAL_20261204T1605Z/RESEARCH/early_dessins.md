# Dessins: primary proof readings and a fresh 2026 update

Reader: GPT-6 Astra Pro (`read_early`), 4 December 2026. These are authored notes, not extracted source pages. The relevant French and English manuscript pages 119:012–018/088–094 had already been read in full in Part A.

## Classical foundations

Guillot's author version of *An elementary approach to dessins d'enfants and the Grothendieck–Teichmüller group* was read at §§1.4–1.6 (triangle and orientation construction), §§2.3–2.7 (covering, analytic and algebraic dictionaries), §4.3/Theorem4.8 (elliptic j proof of faithful action), and §5.6/Theorem5.7 (regular-dessin faithfulness, not used as a separately asserted result). The full general bipartite flag construction has three involutions with its own local hypotheses; it does not impose the commuting pair appropriate to ordinary maps. The chapter separates these presentations explicitly.

Köck, *Belyi's theorem revisited*, arXiv:math/0108222v2, was read at introductory scope, §1.1–1.6 (field automorphism fixed-field and finite-index facts), Theorem2.2 and complete proof pp7–8, and Proposition3.1 through Lemma3.6 with complete proofs pp9–11. The constructive proof reduces irrational branch values using a rational polynomial and then compresses rational values with normalized X^a(1−X)^b. Deopurkar's 2021 notes pp1–4 were independently read; only his explicit irrational-subset induction and Lemmas2.1–2.2 are used. The stack/Hurwitz argument in those notes is not imported as a proof of descent.

The reverse Belyi implication is stated for the map as well as the curve. Finitely many permutation representations give a finite orbit. Köck's marked unramified point removes automorphism ambiguity. A function with its least possible unique pole, normalized by leading and constant Laurent coefficients, is invariant under the pointed stabilizer. Together with the covering function it generates the whole function field: the intermediate extension is both unramified and totally ramified at that point. Its minimal polynomial descends to a finite extension of the field of moduli. This is the step that a bare finite-orbit slogan would omit.

The faithful Galois action is proved through an elliptic curve with j moved by the selected nontrivial automorphism. The equation used in the chapter is y²=x³−3kx−2k with k=j/(j−1728); direct computation gives the prescribed invariant. Composing a Belyi map with 4T(1−T) makes all white valencies two without changing the source curve. Thus faithfulness also holds on clean dessins, matching the archive's ordinary-map entry.

The degree-two and degree-six examples were worked out by hand. For degree six the triple is (123), (14)(25)(36), (163524), with right-to-left composition. Its first two permutations multiply to (142536), the inverse of the third. The passports give genus zero. The first map has two black leaves and a white midpoint; the second has a three-valent black centre and three arms, each subdivided at a white vertex.

## Newly located Schneps–Tiwari source

Primary source: https://hexagonmath.org/src/2611.01472v1 (a ZIP containing a single LaTeX source). The site metadata identifies version1, posted30November2026. Archive SHA256 `370721e166bc6e81069cb440ab41fc1e922c7d3eb677fec87c74c390a4d7b8f5`. All mathematical sections, proofs and conclusion were read, along with the authors' declaration and bibliography. The standard PDF URL initially returned403; the source URL succeeded. This is a posted unrefereed claim, not an independently certified result.

Exact title: *Cyclotomic Galois Actions on Nonregular Dessins*. Authors Leila Schneps and Devendra Tiwari. Main Theorem1.3, label `thm:degree20main`, and Theorem1.4, label `thm:generalkummer`, are included in sec:dessins. Their destination proof labels are `proof:dessins-degree20` and `proof:dessins-transport`. The main catalogue was sent to the coordinating reader for independent statement audit before final release.

### General mechanism

For odd prime l≥5 take K=Q(zeta_l), w_i²=(z−zeta_l^i)/(z−1), t=z^l. Valuation at each distinct zero proves the l−1 square classes independent. The resulting sign group is T=F₂^l/<all ones>. The lift rho(z)=zeta_l z, rho(w_i)=w_(i−1)/w_(l−1) has order l and induces S(e_i)=e_(i−1). Thus the regular cover has group T⋊C_l, degree l2^(l−1), branch orders(l,2,l), and genus1+2^(l−3)(l−4).

For H nonzero and core-free, normal-closure lifting proves that quotient Belyi pairs are isomorphic exactly when H differs by a cyclic shift. The semilinear maps kappa_k fixing z and taking w_i to w_(ki) implement arithmetic transport and induce mu_k(e_i)=e_(ki). Their multiplier stabilizer A_H is therefore the exact stabilizer of the Belyi class. This proves field of moduli K^A_H and orbit size(l−1)/|A_H|.

Descent is additional. The shift taking mu_k(H) back to H is unique: a nonzero shift generating C_l would otherwise make H normal, violating core-freeness. Its exponent b(k) satisfies b(kh)=b(k)+k b(h). Hence delta_k=rho^b(k)kappa_k is an actual semilinear group action preserving L^H and t. Its invariant field descends the pair. This proves the claimed field of definition without assuming that all fields of moduli are fields of definition.

Tangential basepoint: parameteru=1/t, v=u^(1/l); z=v^-1 and each w_i=sqrt((1−zeta_l^iv)/(1−v)) expanded with constant1. Coefficient action gives sigma j=j kappa_k. Sheets jg|L^H are labelled by gH. Transport between conjugates is gH↦theta_k(g)mu_k(H). On the descended model the actual arithmetic action is P_k(gH)=theta_k(g)rho^(−b(k))H. Re-pointing to fix H gives Q_k(gH)=rho^b(k)theta_k(g)rho^(−b(k))H. Both obey the group law; they differ by a translation unless b(k)=0. Ordinary rational fibres need not be cyclotomic: t=2 already contains l-th roots of2. The chapter preserves this qualification.

### Degree20 classification

T_5 is irreducible since ord_5(2)=4. All35planes are core-free, each cyclic orbit has5members, hence7classes. Source representatives H1–H7 were all checked. mu2 swaps(1,2),(3,4),(6,7), fixes5; mu4 fixes each representative. Thus6classes have stabilizer{1,4} and fieldQ(sqrt5), while5has full stabilizer and fieldQ. Each quotient normalizer isT, so pair automorphism groupF₂². If r is the number of inertia elements inH, the degree4 intermediate cover has genus2−r and composite passport(5⁴,2^{2(5−r)}1^{4r},5⁴). Valuesr=2,1,0 occur in2,3,2classes.

Every explicit equation in the source was read. For six cases, two Kummer monomials representing a basis ofH^perp generate L^H. PutU=m+n,V=(m−n)/(zeta−zeta^-1). Their squares give the chapter's table of S_i,T_i overQ(sqrt5). ForH5 take m=w2w3,n=w1w4, U=m+n,V=(m−n)/sqrt5; the rational equations areUV(z−1)²=z andU²+5V²=4+10UV. These are field-generation arguments, not just equations with the same genus. The chapter includes all seven representatives and all models.

The source's rank-two l=7 proposition was also read and independently recomputed (651planes,93cyclicclasses, stabilizer counts2,4,33,54 for orders6,3,2,1; r/g counts3,25,65). It is not separately expounded in the chapter; the general theorem and full l=5classification give the chosen finite example.

### The degree-seven warning is classical

The source identifies the degree-seven example as Bétréma–Zvonkin, not a novelty. Their original author-hosted journal PDF pp53–54 was then read in full. F_a=X³(X²−2X+a)² has derivativeX²(X²−2X+a)(7X²−10X+3a). Requiring the two remaining critical values to agree gives49a²−476a+400=0, a=(34±6sqrt21)/7. Dividing by the common nonzero critical value makes a Belyi polynomial. The two pairs cannot be isomorphic: unique triple zero and pole force a scaling, and the sum2 of the other black zeroes fixes that scaling. Their fields and arithmetic exchange follow directly.

An exact script enumerated all permutations with the required cycle type, deduced the second permutation from the fixed7cycle and product relation, and found14labelledtriples in2centralizerorbits. It verified that all12unitsmod42 preserve each pair up to simultaneous conjugacy. Thus simultaneous powering fails to realize this arithmetic exchange even though the orbit is abelian. The script also checked the critical polynomial remainder and its normalized constant. Files: `VERIFICATION/dessins_checks.py` and its JSON output. These are meaningful independent finite checks, not tests mirroring a purported proof of the general theorem.

## Decisions and limits

The two new main claims are included with full statements and proof mechanisms. The general cocycle proof is elementary and no defect was found in the reading. No formal certification or refereeing is claimed. The degree-seven obstruction is background, not a newfinding. The Paley degree11 example in the source is explicitly incomplete and is excluded; no intrinsic graph surgery or general algorithm for f_sigma is claimed.

The original Belyi1980 Mathnet PDF was attempted but returned403. Köck's complete proof supplies the classical theorem. A further search hit, arXiv2609.19053, *Belyi's theorem: coverings, dessins, fields of definition*, was not used: only metadata was considered, its main source was not read, and the requisite theorem is already covered by checked primary proofs. No mathematical conclusion relies on that hit.
