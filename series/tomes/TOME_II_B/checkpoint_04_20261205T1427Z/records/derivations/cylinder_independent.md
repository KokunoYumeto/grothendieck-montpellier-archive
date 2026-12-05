# Integral Albanese-family vanishing and the ℓ-adic cylinder

Date: 5 December 2026. Worker: GPT-6 Astra Pro, `/root/proof_structure`, inherited effort setting (numeric setting not exposed). Run: TOME_II_B.

## Exposure record

The definitions and theorem statement were supplied by the parent. No supplied cycle-equivalence proof, research proof, or independent audit has been opened. The first derivation below is saved before consulting any source proof, including primary literature. Later source checks will be recorded separately and will not be represented as prior independent deductions. This is a same-model statement-only derivation.

## Definitions and target

Let k be algebraically closed. All varieties in the definition below are smooth, connected and projective, and Chow groups have integral coefficients. For a parameter T, write K_T=ker(CH_0(T)^0 -> Alb_T(k)). For a cycle Z of codimension i on T x X, use its proper intersection action on zero-cycles. Set N^i(X)=sum Z_* K_T and P^i(X)=CH_alg^i(X)/N^i(X).

For A an abelian variety, dim A=g, dim X=n, and Z in CH^i(A x X), the point-family homomorphism is u_Z(a)=Z_*([a]-[0]) in P^i(X). The assertion to prove is: if u_Z is zero integrally, then Z^t_*:H_et^(2n-2i+1)(X,Z_ell(n-i)) -> H_et^1(A,Z_ell) is zero for every ell invertible in k.

## First independent derivation: the torsion-annihilation lemma

The needed statement is that Bloch's torsion cycle map λ_ell kills N^i(X) intersect CH^i(X)[ell-infinity]. One cannot prove this merely by taking torsion in each correspondence image: a torsion element in a sum need not be a sum of torsion elements. The following reduction avoids that inference.

1. Over an algebraic closure of a finite field of characteristic p, every degree-zero zero-cycle on a smooth connected projective T is torsion. Indeed, each difference of points can be represented as the pushforward of a degree-zero divisor on a smooth projective curve mapping to T. The class of that divisor lies in the Jacobian over the algebraic closure of a finite field, whose points are all torsion. For a finite sum of differences, a common annihilating integer exists. The curve-selection step is classical and must be cited or justified.
2. The prime-to-p torsion theorem for zero-cycles says the Albanese map is injective on prime-to-p torsion. Therefore K_T over Fbar_p is p-primary torsion: for an element of finite order, remove its p-primary part and apply injectivity to the remaining prime-to-p component. Consequently every element of N^i(X), being a finite sum of correspondence images of K_T, is p-primary torsion. In particular its ell-primary torsion subgroup is zero when ell != p.
3. For a general algebraically closed k and x in N^i(X) with ell^m x=0, choose a finite expression x=sum Z_j* τ_j with alb(τ_j)=0, and a rational equivalence witnessing ell^m x=0. Descend all these data to a finitely generated field and spread them over a connected finite-type base admitting a finite residue field, shrinking so the varieties are smooth proper, the Albanese maps and their pointed normalizations extend, and the zero-cycle relations extend. Choose a closed point of residue characteristic p != ell. The specialized x_s remains ell-primary torsion and a sum of Albanese-kernel images, so step 2 gives x_s=0.
4. If Bloch's map is compatible with this specialization, and smooth proper base change identifies its target cohomology along the chosen specialization path, λ_ell(x) must be zero. A fully precise proof can avoid assuming every class of R^q f_*Q_ell/Z_ell lifts to a lisse section: spread the torsion cycle and its rational equivalence on a regular total space, apply Bloch's map there, then restrict its global cohomology class to geometric fibres. At the finite torsion level containing the class, the resulting section of R^q f_* μ_(ell^m)^tensor i is lisse and a zero fibre value forces a zero generic value.

Steps 1–3 are algebraic reductions. Step 4 is the exact primary-source gate: verify the definition and target of Bloch's torsion map, its relevant finite-level realization, and compatibility with restrictions/specialization. It is not enough merely to assume a target Q_ell/Z_ell local system, because maps from finite-coefficient cohomology to Q_ell/Z_ell cohomology can have a kernel. The source must justify either direct specialization compatibility with an isomorphism on the Q_ell/Z_ell target, or the stated global-family argument.

## First independent derivation: use of the lemma

Let ξ in CH_0(A)^0 be any ell-power torsion zero-cycle. Its image under the Albanese map is some a in A(k). The difference ξ-([a]-[0]) belongs to K_A. Hence zero of u_Z says Z_*ξ belongs to N^i(X). It is also ell-power torsion, so the lemma implies λ_ell(Z_*ξ)=0. Naturality of Bloch's map identifies this with the cohomological correspondence applied to λ_ell(ξ).

The zero-cycle theorem identifies ell-primary torsion in CH_0(A)^0 with A(k)[ell-infinity]. Its compatibility with the Kummer/Poincare-duality realization identifies λ_ell(ξ) with the full divisible torsion part of H_et^(2g-1)(A,Q_ell/Z_ell(g)). Therefore the covariant cohomological map induced by Z is zero on this divisible source. Passing to Tate modules gives zero on the integral H_1(A) lattice, after accounting for any torsion in the target lattice. Poincare duality then gives zero of the transpose map into H_et^1(A,Z_ell), which is torsion-free.

There is a lattice subtlety to resolve in the full proof: tensoring an integral homomorphism with Q_ell/Z_ell detects its rational/free part, but not a map landing in finite ell-torsion. That is sufficient here because the transpose has torsion-free target H_et^1(A,Z_ell), and Poincare duality pairs its free part perfectly with the appropriate dual free lattice. The exact twist and degree must be displayed. Z acts covariantly H^(2g-1)(A,Z_ell(g)) -> H^(2i-1)(X,Z_ell(i)), and the complementary degree of X is 2n-2i+1 with twist n-i. Their trace pairing is the required transpose into H^1(A,Z_ell).

## Rationalized-premise control derived from the statement

Let k=Fbar_p, let X=A=E be an elliptic curve and let Z=Delta_E. In codimension one, K_E=0, CH_alg^1(E)=Pic^0(E)(k)=E(k), and N^1(E)=0 by the Picard universal property. Thus u_Z is the identity on the torsion group E(k), hence u_Z tensor Q is zero. Nevertheless the transpose is the identity on H_et^1(E,Z_ell), a free module of rank two for ell != p. This refutes the replacement of the integral premise by its rationalization. It is also the negative control the eventual proof must reject: the actual integral point-family map is not zero, since E(k) has nonzero ell-torsion.

## Status after the first written derivation

A complete candidate proof is reduced to precise classical source inputs: prime-to-p Roitman/Bloch zero-cycle torsion; curve generation of CH_0^0; the torsion cycle map's target, naturality and specialization; and its zero-cycle Kummer identification. No supplied proof has been opened. Source verification and any repairs will be appended below with their actual order.

## Primary-source verification, performed after the first derivation

The decisive classical inputs were opened and matched to their stated uses:

- Bloch (1979), Proposition 3.5, p. 115: compatibility of the torsion cycle map with correspondences. The original printed page was rendered and read.
- Bloch (1979), Proposition 3.8, pp. 117–118: compatibility with specialization; the cohomology arrow is explicitly an isomorphism with Q_ell/Z_ell coefficients. Both printed pages were rendered and read, including the displayed diagram. This directly closes the first derivation's finite-level gate; no assumption about lifting arbitrary sections from a direct limit is needed.
- Bloch (1979), Proposition 3.9, pp. 118–119: zero-cycle compatibility with the Albanese realization. The printed diagram and proof were read.
- Bloch (1979), Theorem 4.2, p. 119: the proved prime-to-characteristic torsion form of the zero-cycle theorem. The distinction from the preceding announced full-torsion Theorem 4.1 is preserved. Only Theorem 4.2 is needed here.
- SGA 4, Exposé XVI, Theorem 2.1, with Exposé XV, Theorem 2.1: local constancy and specialization for the constant prime-to-characteristic coefficient sheaves of a smooth proper family. The supplied French LaTeX of the exact statements was read. We apply them only to constant or locally constant coefficient sheaves, as required by XVI 2.1.
- Charles and Poonen (2016; corrected author version 2017), Theorem 1.8 and Corollary 1.9, author p. 4: a geometrically irreducible curve can be chosen through any finite set of points of a geometrically irreducible variety. Normalizing its projective closure over a perfect field gives the smooth projective curve needed in the zero-cycle argument. The exact statement and short proof were read. This is a more general available source than the algebraically closed case needs.

The appendix of Achter, Casalaina-Martin, and Vial, arXiv:2007.07180v2, was also opened at its propositions headed “Bloch maps and correspondences,” “Bloch maps and specialization,” and “Bloch maps and Albanese morphism, Roitman's theorem” (source labels P:correspondences, E:BlSpe, P:Rojtman). It confirms the Tate-module target as integral cohomology modulo torsion. This is corroboration of the exact lattice distinction, not a substitute for the original Bloch locators.

Downloaded original source identities (kept outside the deliverable folder):

| Work | Address | SHA-256 | Used pages |
| --- | --- | --- | --- |
| Bloch, 1979 | https://www.numdam.org/article/CM_1979__39_1_107_0.pdf | 722a5321f9e9d059954e85b6d5e9f15d47e09fad1425ca8d38175516ff501dfb | 115, 117–119; contextual statement at 107 |
| Charles–Poonen, corrected 2017 author version | https://math.mit.edu/~poonen/papers/bertini_irred.pdf | 95afdb24169d7ad819e87382b4cbc4df53a179bd5df203f6ddcee317016a931d | author p. 4 and title/version page |

Supplied source identities: `library/arXiv_2007.07180/blochmap.tex`, SHA-256 `8b6c4e6fbd3b3d63b92788f6e2c08f02d2395e2699d1671c357591776a02ffae`; `latex_sources/SGA4_FR/current/16/16.tex`, SHA-256 `0907d928e10be000d04400cdb6eed8e1c7ee2551f9fdf4cd8f34d4a1e500e048`; `latex_sources/SGA4_FR/current/15/15.tex`, SHA-256 `6925b66bd1a03eaa7c4f9ba0e8ba74e92e63bf42d6ea69c64282d71fa0273ca5`.

## Completed re-proof of the torsion-annihilation lemma

**Lemma.** For ell invertible in k, λ_ell(N^i(X) intersect CH^i(X)[ell-infinity])=0.

**Proof.** Let x=sum from j=1 to m of (Z_j)_* τ_j be killed by ell^v, with τ_j in K_(T_j). We emphasize that this is a finite expression for x itself; no torsion decomposition of the summands is asserted.

First consider an arbitrary smooth connected projective variety T over Fbar_p. Any degree-zero cycle supported on a finite set is the pushforward of a degree-zero divisor on the normalization C of a geometrically irreducible projective curve containing that set. To see the asserted lifting precisely, choose one point of C above each point of the support. All residue fields are Fbar_p, so the resulting divisor has the same degree. Its degree-zero class is a point of Pic^0(C)(Fbar_p), and this point belongs to Pic^0(C)(F_(p^a)) for some a. The latter is a finite group, so the divisor class, and its pushforward, are torsion. Bloch's Theorem 4.2 then implies that K_T is p-primary torsion. Thus, over Fbar_p, N^i(X) has zero ell-primary torsion for ell != p.

For the general field, choose representatives for the finitely many τ_j and Z_j and for x, rational equivalences witnessing the displayed expression and ell^v x=0, a base point of each T_j, and its normalized Albanese morphism a_j:T_j -> B_j. All these finite data descend to a finitely generated field. They extend, after shrinking a connected integral finite-type base S, to smooth projective families X_S,T_(j,S), abelian schemes B_(j,S), and morphisms a_(j,S). The relations a_j*(τ_j)=0 are equalities in the group B_j and hence extend as equalities of sections after shrinking. The Chow relations also extend after shrinking, because each is given by finitely many subvarieties and rational functions. Invert ell on S and choose a closed point s. Its residue field is finite of characteristic p != ell. A specialization place, or a valuation ring dominating the chosen local ring, supplies the smooth-proper specialization maps used in Bloch's Proposition 3.8.

One minor specialization issue deserves an explicit argument: it is unnecessary to assume without proof that B_(j,s) equals the Albanese variety of T_(j,s). On the geometric generic fibre, a_j induces an isomorphism

    H^1_et(B_j,Z_ell) -> H^1_et(T_j,Z_ell).

This is the usual Albanese realization, also obtained by dualizing the zero-cycle identification in Bloch's Proposition 3.9 and Theorem 4.2. The two H^1 systems are locally constant torsion-free Z_ell systems for the smooth proper families. Therefore the map is an isomorphism on the special fibre as well. If the specialized map a_(j,s) factors through f_j:Alb(T_(j,s)) -> B_(j,s), then T_ell(f_j) is an isomorphism. Consequently f_j induces an isomorphism on ell-primary torsion points. This conclusion needs only the Tate-module isomorphism: a homomorphism of abelian varieties with this property is an isogeny with kernel of order prime to ell.

Now τ_(j,s) is torsion by the finite-field argument. Let τ_(j,s),ell denote its ell-primary component. Since a_(j,s)*(τ_(j,s))=0, its ell-primary image is zero. The preceding injectivity on Albanese ell-primary torsion implies alb(τ_(j,s),ell)=0. Bloch's prime-to-p zero-cycle theorem then gives τ_(j,s),ell=0. Thus each τ_(j,s) has finite order prime to ell, even without identifying the specialized Albanese scheme. Its image under Z_(j,s) has order prime to ell; a finite sum of such elements also has order prime to ell. But x_s is killed by ell^v. Hence x_s=0.

Finally Bloch's Proposition 3.8 gives an isomorphism τ_H on the target cohomology with

    τ_H(λ_ell(x)) = λ_ell(x_s) = 0.

Therefore λ_ell(x)=0. This proves the lemma without asserting that any original τ_j was torsion, and without taking torsion separately in a sum of images. QED.

## Completed re-proof of the cylinder theorem

**Theorem.** Under the definitions and hypotheses above, integral vanishing of u_Z implies integral vanishing of the stated transpose cylinder for every ell invertible in k.

**Proof.** Let ξ be any ell-power torsion zero-cycle of degree zero on A, and let a=alb_A(ξ). The cycle ξ-([a]-[0]) lies in K_A. Its image under Z belongs to N^i(X) by definition. The vanishing assumption u_Z(a)=0 therefore gives Z_*ξ in N^i(X). It is ell-primary torsion because ξ is. The lemma gives λ_ell(Z_*ξ)=0.

By Bloch's Proposition 3.5, this equals Z_* λ_ell(ξ). By Proposition 3.9 and Theorem 4.2, λ_ell is an isomorphism from CH_0(A)[ell-infinity] to H_et^(2g-1)(A,Q_ell/Z_ell(g)). Thus

    Z_*:H_et^(2g-1)(A,Q_ell/Z_ell(g))
        -> H_et^(2i-1)(X,Q_ell/Z_ell(i))

is zero on its whole source.

Set V=H_et^(2g-1)(A,Z_ell(g)), a finite free module, and W=H_et^(2i-1)(X,Z_ell(i))/torsion. Universal coefficients embed W tensor (Q_ell/Z_ell) into the target above, and identify the source with V tensor (Q_ell/Z_ell). It follows that the integral map f:V->W induced by Z satisfies f tensor (Q_ell/Z_ell)=0. Such a map of finite free Z_ell-modules is zero: a nonzero matrix coefficient c has finite ell-adic valuation, and acts nontrivially on the class of ell^(-m) for m larger than that valuation. Therefore the integral cohomological image Z_*(V) is torsion.

For α in H_et^(2n-2i+1)(X,Z_ell(n-i)) and β in V, the projection formula gives

    trace_A(β cup Z^t_*α) = trace_X(Z_*β cup α),

with the common orientation convention on both sides. The right side vanishes because Z_*β is torsion and the trace takes values in the torsion-free module Z_ell. The left pairing between H_et^(2g-1)(A,Z_ell(g)) and H_et^1(A,Z_ell) is perfect, since abelian cohomology is an integral exterior algebra at ell != char(k). Hence Z^t_*α=0. This is the asserted integral conclusion, including for torsion α. QED.

The cohomological correspondence degrees are essential. A codimension-i cycle on A x X sends degree 2g-1, twist g to degree 2i-1, twist i. Its transpose sends the complementary degree 2n-2i+1 and twist n-i to degree 1, twist 0. No rationalization of the point-family hypothesis occurred.

## Known-answer test and negative controls

Take E/F_5 given by y^2=x^3+x and use ell=2. Direct enumeration gives E(F_5)={O,(0,0),(2,0),(3,0)}, a group of exponent two. Over Fbar_5 every point belongs to a finite group E(F_(5^m)), so E(Fbar_5) tensor Q=0. For the diagonal correspondence, u is the identity on this point group, and the cylinder is the identity on H^1_et(E,Z_2), of rank two. The three displayed rational two-torsion points prove that the integral u is not zero. Thus the rationalized premise passes while the proposed conclusion fails; the genuine integral premise fails, exactly as required.

The independently written program `code/cylinder_controls.py` enumerates the finite curve points and verifies their group operations from the chord-and-tangent formulas. It also checks the lattice detection claim at several exact levels: a matrix 2^r I vanishes modulo 2^r but remains nonzero modulo 2^(r+1). This prevents mistaking a single finite-level vanishing calculation for zero of the full Tate-module map. The code checks the elementary relatively-prime annihilator argument and includes a control where it must fail if an ell-primary summand is admitted.

These computations test the explicit example and the finite algebra in the argument. They do not purport to execute an etale-cohomology computation or formally verify Bloch's theorem.

## Verdict and comparison boundary

**Re-proof completed, conditional only on the cited established classical theorems with their exact prime-to-characteristic scope.** No new conjecture is used. The supplied cylinder proof and its supporting proof have not been opened as of this verdict; comparison with them is a separate later check event. This worker's independent derivation closes the torsion-of-a-sum gate by specializing the entire witnessed relation, and explicitly avoids assuming unproved compatibility of Albanese varieties with the chosen reduction.

## References

Achter, J. D., Casalaina-Martin, S., & Vial, C. (2021). *On the image of the second l-adic Bloch map* (arXiv:2007.07180v2). https://arxiv.org/abs/2007.07180

Artin, M. (1973). Théorème de changement de base par un morphisme lisse, et applications (Exposé XVI). In M. Artin, A. Grothendieck, & J.-L. Verdier (Eds.), *Théorie des topos et cohomologie étale des schémas*, Tome 3 (SGA 4, Lecture Notes in Mathematics, Vol. 305). Springer. Exact input: Theorem 2.1, with Exposé XV, Theorem 2.1; supplied French LaTeX.

Bloch, S. (1979). Torsion algebraic cycles and a theorem of Roitman. *Compositio Mathematica, 39*(1), 107–127. https://www.numdam.org/item/CM_1979__39_1_107_0/

Charles, F., & Poonen, B. (2016). Bertini irreducibility theorems over finite fields. *Journal of the American Mathematical Society, 29*(1), 81–94. Corrected author version dated May 3, 2017, Theorem 1.8 and Corollary 1.9, author p. 4. https://math.mit.edu/~poonen/papers/bertini_irred.pdf
