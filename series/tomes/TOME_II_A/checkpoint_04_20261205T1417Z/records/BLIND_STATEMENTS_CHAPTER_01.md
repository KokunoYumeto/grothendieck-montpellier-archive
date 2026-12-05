# Statement-only packet for mathematical Chapter 1

## Reading boundary and scope

Prepared on 5 December 2026 by the architecture worker, GPT-6 Astra Pro. The numerical effort setting is not exposed. The preparer has read the source proofs and cannot serve as a statement-blind re-prover of these results. A re-prover should read this packet alone, record which assertions were independently derived and the exact hypotheses used, and preserve that record before opening any cited proof, audit discussion, computation, or source-ledger key-step column.

This packet contains definitions, assertions, examples, source locators, and provenance. It contains no proposed proof steps, proof outlines, computational recipes, or mathematical verification verdicts from this run. The displayed constructions and formulas are parts of the assertions to be checked.

The intended Chapter 1 is **Divided powers, principal parts and infinitesimal transport**. Sections DP and TR below are its core packet. The CI statements retain the cohomology and infinitesimal-site outputs of the same transport source as an explicit provisional Chapter 2 handoff; they are not silently omitted. DOC-1 is a documentary statement about specified formalization versions, not a mathematical theorem or a request to reproduce their certificates. No new chapter has been drafted.

All source paths in this record are relative to /workspace/scratch/0e748bc84120/source. Put

**B** = draft/HEXAGON_SERIES_II_MOTIVES_2_checkpoint_26_20261205T1021Z/work/book/.

The canonical mathematical bodies are:

| Source shorthand | Exact path after B | Lines | SHA-256 |
|---|---|---:|---|
| DP | 03_divided_power_algebra.tex | 875 | 849f789ca4b376a682d8d6610a30cdd20f1b4fede149536815fd964113758d7c |
| TR | 01_infinitesimal_transport.tex | 710 | 2227f6d5b7529f79f62abc6530e02eea2d3c6f4d68affc0709e7302c5d61eb02 |

These hashes were recomputed for this packet and agree with the historical audit identities. Matching a historical hash does not constitute a fresh mathematical check.

### Earlier checks and attribution

The supplied unit3 audit reports 42 writer events, 51 auditor events, 72 unit-row judgments plus five diagnostic judgments, and a passing audit of the exact DP hash above on 4 December 2026. Its auditor is identified as /root/read_136_a, GPT-6 Astra Pro, inherited effort; the numerical setting is not given. The writer is identified as /root; the report does not supply a separate writer-model identifier. Exact records are B/unit3/CHECK_EVENTS.tsv, B/unit3/audit_a/CHECK_EVENTS.tsv, B/unit3/audit_a/ROW_OUTCOMES.tsv, and B/unit3/audit_a/REPORT.md. These reports do not establish that the earlier auditor had a statement-only exposure boundary.

The supplied unit1 audit reports 13 writer events, 15 auditor events, 79 assertion/page/record outcomes, and a passing audit of the exact TR hash above on 4 December 2026. It names the same auditor and inherited effort setting. Exact records are B/unit1/CHECK_EVENTS.tsv, B/unit1/audit_a/INDEPENDENT_CHECK_EVENTS_A.tsv, B/unit1/audit_a/INDEPENDENT_AUDIT_ROWS_A.tsv, and B/unit1/audit_a/INDEPENDENT_AUDIT_A.md. The historical rendering and source-opening claims remain those of their authors; this packet does not adopt them as current executions or source openings.

The 29 unit3 cited-result records and three unit1 cited-result records are all mapped in CHAPTER_01_STATEMENT_MAP.tsv. That table uses the existing inventory source IDs and exact physical ledger-row locators. Additional body statements and the five reserved diagnostic subjects are also mapped. Source citations below are the precise locators recorded in the supplied drafts and audits. They require a new opening when used as current publication evidence. Earlier labels such as known, cited, or independently checked do not remove the required current proof work for material belonging to our own archive, including the Hua coefficient-ring treatment.

## Conventions for divided powers

Rings in DP-1 through DP-16 are commutative and unital. A PD pair (A,I,gamma) consists of a ring A, an ideal I, and operations gamma_n:I to I for n at least 1, with gamma_0(x)=1 in A. The axioms, for a in A and x,y in I, are

\[
\gamma_1(x)=x,\quad \gamma_n(ax)=a^n\gamma_n(x),\quad
\gamma_n(x+y)=\sum_{i=0}^n\gamma_i(x)\gamma_{n-i}(y),
\]

\[
\gamma_m(x)\gamma_n(x)=\binom{m+n}{m}\gamma_{m+n}(x),\qquad
\gamma_m(\gamma_n(x))=\frac{(mn)!}{m!(n!)^m}\gamma_{mn}(x).
\]

A PD morphism is a ring morphism carrying the specified ideal into the specified ideal and commuting with every operation. The factorial ratio in the last formula is an integer. In particular n! gamma_n(x)=x^n. No division in a ring with torsion is part of the definition.

### DP-1. Forced powers in a torsion-free ring

Let A be torsion free as a Z-module, and let I be an ideal of A. There is a PD structure on I if and only if x^n/n! belongs to I, as a subset of A tensor_Z Q, for every x in I and n at least 1. Such a structure is unique and has gamma_n(x)=x^n/n!. If A is a Q-algebra, every ideal has this unique structure.

Source: DP lines 25–52; cited-result PD:TORSION_FREE; Stacks Tag 07GK, Lemma 23.2.2. Historical scope: the unit's PD-axiom pages, cote 5 scans 021–027; a finer primary locator is not asserted here.

### DP-2. Square-zero ideals and nonterminating powers

Let A be an F_p-algebra and I an ideal with I squared zero. A PD structure on I is equivalent to an additive map phi:I to I satisfying phi(ax)=a^p phi(x) for a in A and x in I. The operations are gamma_1=id, gamma_(p^e)=phi iterated e times for e at least 1, and gamma_n=0 for n greater than 1 which is not a power of p.

For A=F_p[epsilon]/(epsilon squared) and I=(epsilon), the two choices phi=0 and phi(c epsilon)=c^p epsilon give distinct PD structures. In the second one gamma_(p^e)(epsilon)=epsilon for every e at least 0, although I squared is zero.

Source: DP lines 54–70, ex:pd-square-zero; further general coefficient-ring formulation in DP-17.

### DP-3. Free PD algebras, base change, and module quotients

For a commutative ring R and an R-module M, let Gamma_R(M)=direct-sum_(n at least 0) Gamma_R^n(M) denote the graded divided-power algebra. It has degree-zero part R and generators x^[n], subject to the divided-power addition, scalar, and product relations. Its positive-degree ideal Gamma_R^+(M) has a canonical PD structure, and naturally

\[
\operatorname{Hom}_{\mathrm{PD}/R}
 ((\Gamma_R(M),\Gamma_R^+(M)),(B,J))
 \simeq \operatorname{Hom}_R(M,J).
\]

For M free on x_1,...,x_r, the elements product_i x_i^[a_i], with all a_i nonnegative, are an R-basis. For any R-algebra S there is a natural graded S-algebra isomorphism

\[
S\otimes_R\Gamma_R(M)\simeq\Gamma_S(S\otimes_R M).
\]

If L maps onto M with kernel N, the kernel of Gamma_R(L) to Gamma_R(M) is the ordinary ideal generated by z^[n] for z in N and n at least 1; that ideal is stable under the PD operations on Gamma_R^+(L). No flatness assumption is imposed on M or S.

For a cyclic generating module with generator u and proposed images d_n of u^[n], the necessary scalar-relation condition is

\[
(a-b)u=0\quad\Longrightarrow\quad(a^n-b^n)d_n=0.
\]

It is not a general requirement that every annihilator of u also annihilate d_n.

Source: DP lines 78–116, 281–298, 840–851; cited results PD:FREE, PD:BASE_CHANGE, PD:MODULE_QUOTIENT. Recorded references: Roby 1968, Theorem 6, pp.110–111; Roby 1963, Theorem III.3, pp.261–262; Chambert-Loir–Frutos 2026, Proposition 3.5. Historical scope: cote 5 scans 032–033, 035, 039, 041, 043.

### DP-4. Homogeneous polynomial laws and the torsion example

Let M,N be R-modules and d a nonnegative integer. A polynomial law M to N is a family of maps f_S:S tensor_R M to S tensor_R N, natural for all commutative R-algebras S. It is homogeneous of degree d when f_S(sm)=s^d f_S(m). There is a natural bijection

\[
\operatorname{Hom}_R(\Gamma_R^d(M),N)
\simeq\{\text{homogeneous degree-d polynomial laws }M\to N\},
\]

whose universal law is m to m^[d]. Naturality is required for every scalar extension, not only for evaluation on M.

For M=R x direct-sum R y, a degree-two law is specified by arbitrary a,b,c in N and has value a s squared+b s t+c t squared on s x+t y after each scalar extension. In characteristic 2 the associated polarization does not determine a and c.

There is an isomorphism Gamma_Z^2(Z/2)=Z/4, with x^[2] corresponding to 1. The symmetric invariant tensor module ((Z/2) tensor_Z (Z/2))^(S_2) is Z/2. The canonical map from the former module to the latter has kernel generated by 2x^[2].

Source: DP lines 136–189, eq:roby-polynomial-laws and ex:gamma-two-torsion; cited result PD:POLYNOMIAL_LAWS; Roby 1963, Theorems I.1 and IV.1, pp.220–221 and 265–267. The coefficient example is part of the stated result, not a proposed proof.

### DP-5. Quotient criterion, envelopes, and gluing

Let (B,J,gamma) be a PD pair and K an ordinary ideal of B. The PD structure descends to the image of J in B/K if and only if K intersection J is stable under every gamma_n for n at least 1.

For a ring A and ideal I, there exists an initial PD pair receiving a ring map from A which carries I into its specified PD ideal. This is the PD envelope of (A,I); its initial property is among pairs with an explicitly chosen PD structure.

If I and J are ideals of a ring B with PD structures whose values agree on I intersection J, there is a unique PD structure on I+J restricting to both structures. For x in I and y in J it satisfies

\[
\gamma_n(x+y)=\sum_{i=0}^n\gamma_i^I(x)\gamma_{n-i}^J(y).
\]

Source: DP lines 191–218, 746–754, 819–825; cited results PD:QUOTIENT_CRITERION, PD:ENVELOPE, CLF2025:PD_GLUING. Recorded references: Stacks Tag 07GZ, Lemma 23.4.3; Tag 07H7, Lemmas 60.2.1–60.2.5; Chambert-Loir–Frutos 2025, the sections on sums of ideals and sub-PD-ideals. The envelope statement does not impose compatibility with a previously chosen PD structure on a base ideal unless that compatibility is explicitly added to its category.

### DP-6. A single pth operation

Let p be prime, A a Z_(p)-algebra, I an ideal, and pi:I to I a map. There is a unique PD structure on I with gamma_p=pi if and only if, for all a in A and x,y in I,

\[
\pi(ax)=a^p\pi(x),\qquad
\pi(x+y)=\pi(x)+\pi(y)+\sum_{i=1}^{p-1}\frac{x^iy^{p-i}}{i!(p-i)!}.
\]

The condition p! pi(x)=x^p is a consequence, not an additional hypothesis. If n=sum_i a_i p^i with 0 at most a_i less than p, then

\[
\gamma_n(x)=\frac{(p!)^{v_p(n!)}}{n!}
              \prod_i(\pi^{\circ i}(x))^{a_i},
\qquad\pi^{\circ0}(x)=x.
\]

The displayed scalar is a unit of Z_(p).

Source: DP lines 220–265, eq:pd-p-operation and eq:pd-p-operation-reconstruction; cited result PD:P_OPERATION; Stacks Tag 07GS, Lemma 23.5.3. Historical scope: cote 5 scans 039–041.

### DP-7. The digit coefficient and the free algebra in characteristic p

For a PD ideal in a Z_(p)-algebra and n=sum_i a_i p^i as above,

\[
\gamma_n(x)=u_n\prod_i\gamma_{p^i}(x)^{a_i},\qquad
u_n=\frac{\prod_i((p^i)!)^{a_i}}{n!}\in\mathbf Z_{(p)}^\times,
\qquad u_n\bmod p=\prod_i(a_i!)^{-1}.
\]

The residue need not be 1: it is 2 for p=3,n=2. In particular the algebra map taking u_i to x^[p^i] is an isomorphism

\[
\mathbf F_p[u_0,u_1,\ldots]/(u_0^p,u_1^p,\ldots)
 \simeq\Gamma_{\mathbf F_p}(\mathbf F_p x).
\]

Thus x^p=0 while x^[p] is nonzero. When p=2 the monomial u_0u_2 equals x^[5].

Source: DP lines 118–134 and 267–280; cited result PD:DIGIT; Roby 1963, Appendix I, pp.343–345; cote 5 scan 041. The manuscript's question whether the coefficient is always one is a question, not an asserted theorem.

### DP-8. Integrality and convergence at the factorial boundary

Let V be a mixed-characteristic discrete valuation ring, normalized by v(p)=1. Let u be a nonzero element of its maximal ideal, and put a=v(u)>0. Then

\[
v(u^n/n!)=n\left(a-\frac1{p-1}\right)+\frac{s_p(n)}{p-1},
\]

where s_p(n) is the sum of the base-p digits. The ideal (u) admits a PD structure if and only if a at least 1/(p-1). The sequence u^n/n! tends to zero in the valuation topology if and only if a greater than 1/(p-1). At equality its values for n=p^j have constant valuation 1/(p-1).

If varpi is a uniformizer and v_varpi(p)=e, the conditions on (varpi) are respectively e at most p-1 and e less than p-1. Any assertion about evaluating an infinite sum additionally assumes the required completeness and separatedness of the receiving ring.

Source: DP lines 301–351; cited results PD:VALUATION and PD:CONVERGENCE; cote 5 scans 011 and 013.

### DP-9. Ambient integrality does not imply membership in the PD ideal

Let A=Z_(2)[t squared,2t] inside Q[t], and I=(2t)A. For every n at least 1, (2t)^n/n! belongs to A. Nevertheless (2t)^2/2!=2t squared does not belong to I, and I admits no PD structure.

Source: DP lines 324–335; also the first reserved diagnostic in B/unit3/audit_a/DIAGNOSTICS_INDEPENDENT_A.md. The inherited audit identifies this as an earlier Part-A observation, not a new priority claim.

### DP-10. Finite truncated divided-power algebras

Let p be prime, W a characteristic-zero integral domain which is a Z_(p)-algebra, with p not invertible, and nu a nonnegative integer. Set N=p^(nu+1) and

\[
c_i=\frac{(p^{i+1})!}{((p^i)!)^p},\qquad
A_\nu=W[\Lambda_0,\ldots,\Lambda_\nu]/
 (\Lambda_i^p-c_i\Lambda_{i+1}\ (i<\nu),\ \Lambda_\nu^p).
\]

Then v_p(c_i)=1, and the box monomials product_i Lambda_i^(a_i), with 0 at most a_i less than p, are a W-basis. With Lambda_i corresponding to X^[p^i], this is the free divided-power algebra on X modulo all basis elements X^[n] with n at least N. Its positive-weight ideal J_nu inherits a PD structure.

Assign weight p^i to Lambda_i. Every Lambda-monomial of total weight at least N vanishes in A_nu.

Source: DP lines 353–390, eq:pd-truncated-free-algebra; cited result HUA:PD:TRUNCATED; Hua, Hexagon 2611.00125v3, part 17, displayed source lines 9–24; cote 5 scans 005–009. This is an existing source attribution, not an assertion of a new result by this packet.

### DP-11. The universal coefficient ring with a cutoff on p

Retain DP-10 and put W^(nu)=A_nu/(Lambda_0-p). The PD structure on J_nu descends to its image. The resulting pair is initial among W-algebras B equipped with a PD ideal J containing the image of p and satisfying gamma_n(p)=0 for every n at least N. The unique map sends Lambda_i to gamma_(p^i)(p).

The target condition applies to the distinguished element p. It does not impose a uniform cutoff on every element of J. Compatibility with a separately fixed canonical PD structure on (p) in W is not part of this initial problem.

Source: DP lines 392–420; cited result HUA:PD:UNIVERSAL; Hua v3, part 17, displayed source lines 15–30; cote 5 scans 005–009.

### DP-12. Exact coefficient normal forms and shifted ordinary quotients

Retain DP-10 and set

\[
\lambda_i=\frac{p^{p^i}}{(p^i)!},\quad
m_i=p^i-\frac{p^i-1}{p-1},\quad
\Theta_i=\Lambda_i-\lambda_i,\quad C_\nu=\nu+p m_\nu.
\]

The elements lambda_i belong to pW; their rational p-adic valuations are m_i, and lambda_i^p=c_i lambda_(i+1) for i less than nu. The box monomials Theta^a, with 0 at most a_i less than p, form a W-basis of A_nu. For a nonzero multi-index a let i(a) be its least nonzero index. The ideal (Theta_0) consists exactly of combinations whose constant coefficient belongs to (p^C_nu), and whose coefficient of Theta^a belongs to (p^i(a)). Consequently, as W-modules,

\[
W^{(\nu)}\simeq W/(p^{C_\nu})\ \oplus\!!!
\bigoplus_{\substack{\mathbf a\ne0\\0\le a_i<p}}
 W/(p^{i(\mathbf a)})\,\Theta^{\mathbf a}.
\]

For 0 at most r at most nu, put I_r=(Theta_0,...,Theta_r) and R_(nu,r)=A_nu/I_r. In the full Theta-box basis, the coefficient ideals of I_r are W for monomials whose first nonzero index is at most r, (p^(i(a)-r)) for the remaining nonconstant monomials, and (p^(C_nu-r)) for the constant monomial. As W-modules,

\[
R_{\nu,r}\simeq W/(p^{C_\nu-r})\ \oplus\!!!
\bigoplus_{\substack{\mathbf a\ne0,\ 0\le a_i<p\\a_0=\cdots=a_r=0}}
 W/(p^{i(\mathbf a)-r})\,\Theta^{\mathbf a}.
\]

These are additive decompositions; their summands are not asserted to be subrings. The kernel of W to W^(nu) is exactly (p^C_nu). If W is a DVR with uniformizer p, length_W(W^(nu))=p^(nu+1).

For p=2,nu=1, with theta=Lambda_1-2,

\[
W^{(1)}=W[\theta]/(8,2\theta,\theta^2-4),\qquad
W^{(1)}\simeq W/8\oplus(W/2)\theta.
\]

For p=3,nu=1, the additive form is W/p^7 direct-sum (W/p)Theta_1 direct-sum (W/p)Theta_1 squared. The length in the DVR case is 9.

The statements about R_(nu,r) are statements about ordinary rings. They do not assert PD descent.

Source: DP lines 423–448 and 493–545; cited results HUA:PD:NORMAL_FORM, HUA:PD:ANNIHILATOR, HUA:PD:LENGTH, HUA:PD:QUOTIENT; Hua v3, part 17, displayed source lines 41–74, and normal-form/length corollaries; cote 5 scans 006–009. Existing dossier leads are CL-SA15-005 through CL-SA15-011, whose distinct claims are preserved in CARTIER_ROW_MAP.tsv; they are not interchangeable identifiers for the whole theorem.

### DP-13. Two PD compatibility failures for finite coefficient rings

Take p=2,nu=1 in DP-12, with the descended structure of DP-11. The principal ideal (theta) of W^(1) is not PD-stable. In the quotient by theta, which is W/4, the image of gamma_2(theta) is -2 and is nonzero.

For general p and nu=0, W^(0)=W/(p^p) has its cutoff structure gamma_p(p)=0. The value of the canonical rational divided power on (p) in W is p^(p-1)/(p-1)!, whose image in W/(p^p) is nonzero. The cutoff structure therefore is not compatible with that canonical base structure.

Source: DP lines 528–545 and B/unit3/audit_a/DIAGNOSTICS_INDEPENDENT_A.md, diagnostic headed An ordinary coefficient quotient that is not a PD quotient. The first assertion is an additional diagnostic supporting the ordinary-ring qualification; it does not attribute a false PD-quotient claim to the cited source.

### DP-14. Generator bounds for PD nilpotence

For a PD ideal J, let J^[n] be the ideal generated by all products gamma_(n_1)(x_1)...gamma_(n_r)(x_r) with x_i in J and sum_i n_i at least n. This filtration contains J^n. If J is generated as an ordinary ideal by x_1,...,x_r and gamma_n(x_i)=0 whenever n>N_i, then

\[
J^{[1+\sum_iN_i]}=0.
\]

In particular J^(1+sum_i N_i)=0. No finite-generation or uniformity conclusion is implicit in the weaker assumption that the cutoff depends on each individual x in J.

Source: DP lines 547–575; cited result PD:NILPOTENCE_BOUND; cote 5 scan 027 and filtration convention cote 129 scan 113.

### DP-15. Finite exponential and logarithm

Let (A,J,gamma) be a PD pair such that, for every x in J, gamma_n(x)=0 for all sufficiently large n, with a bound allowed to depend on x. Then 1+J is a subgroup of A units, and the finite formulas

\[
\operatorname{Exp}(x)=\sum_{n\ge0}\gamma_n(x),\qquad
\operatorname{Log}(1+y)=\sum_{n\ge1}(-1)^{n-1}(n-1)!\gamma_n(y)
\]

give mutually inverse group isomorphisms from (J,+) to (1+J,multiplication). In particular the logarithm has linear term +y.

Source: DP lines 577–597, eq:pd-exp-log; cited result PD:EXP_LOG; cote 5 scan 027.

### DP-16. A finite logarithm need not be an inverse

The condition (n-1)! J^[n]=0 for every sufficiently large n makes the formula for Log in DP-15 finite, but need not make Exp finite or Log injective. For the canonical rational PD structure on (2) inside Z/4, gamma_(2^e)(2)=2 for every e at least 0, the weighted-cutoff condition holds, and Log(3)=0. For the different structure on the same ideal with gamma_n=0 for all n at least 2, Exp(2)=3 and Log(3)=2.

Source: DP lines 599–623; cited result PD:WEAK_LOG; cote 129 scan 113 compared with cote 5 scan 027.

## Nonunital PD algebras and differential modules

For DP-17 through DP-22, a PD algebra A means a commutative, possibly nonunital R-algebra with divided powers on all of A. Its unitalization is A_+=R direct-sum A with multiplication (r,a)(s,b)=(rs,rb+sa+ab). Ordinary Omega_(A/R) means the module representing R-linear ordinary derivations from the nonunital algebra A to A_+-modules, equivalently Omega_(A_+/R).

### DP-17. PD structures on zero-product algebras

Let M be an R-module with zero multiplication. PD structures on M are equivalent to collections of additive maps phi_p:M to M indexed by primes, satisfying

\[
p\phi_p=0,\qquad\phi_p(rm)=r^p\phi_p(m),\qquad
\phi_p\phi_q=0\quad(p\ne q).
\]

The associated operations are gamma_1=id, gamma_(p^e)=phi_p iterated e times, and gamma_n=0 for n>1 not a prime power.

Source: DP lines 652–685; cited result KKM:ABELIAN; Kmail–Kozak–Miller, arXiv:2502.05956v2, Section 3.

### DP-18. Beck modules and their operations

A Beck module over a nonunital PD R-algebra A is an abelian group object in the category of PD algebras over A. Such objects are equivalent to A_+-modules M with additive operations phi_p satisfying the three relations in DP-17 and the additional relation phi_p(am)=0 for a in A.

Let U(0) be the ring generated by R and the symbols phi_p with relations p phi_p=0, phi_p r=r^p phi_p, and phi_p phi_q=0 for distinct primes. Scalars need not be central. There is a ring U(A) with underlying left A_+-module A_+ tensor_R U(0) and additional multiplication relation phi_p a=0 for a in A. Beck modules are precisely left U(A)-modules.

Put phi_1=id, phi_(p^e)=phi_p^e, and phi_n=0 for n>1 not a prime power. The corresponding PD semidirect extension has underlying R-module A direct-sum M and operations

\[
(a,m)(b,n)=(ab,an+bm),
\]

\[
\gamma_k(a,m)=\left(\gamma_k(a),\ \phi_k(m)+
 \sum_{\substack{i+j=k\\i,j\ge1}}\gamma_i(a)\phi_j(m)\right).
\]

Source: DP lines 644–707; cited result KKM:BECK_MODULES; Kmail–Kozak–Miller v2, Proposition 4.2, pp.5–6.

### DP-19. The full PD derivation identity

Let M be a Beck module over A. An R-linear map s:A to M defines a PD section a to (a,s(a)) of A semidirect M to A if and only if

\[
s(ab)=a s(b)+b s(a),\qquad
s(\gamma_n(a))=\sum_{j=1}^n\gamma_{n-j}(a)\phi_j(s(a)),
\quad\gamma_0(a)=1.
\]

In particular, over a Z_(p)-algebra,

\[
s(\gamma_p(a))=\gamma_{p-1}(a)s(a)+\phi_p(s(a)).
\]

The formula with the first summand omitted is false in general. It is already false for the nonunital ideal x Q[x] with its rational divided powers, M=Q[x] dx, all prime operations zero on M, and s ordinary differentiation.

Source: DP lines 709–722, eq:beck-pd-derivation; cited result KKM:DERIVATION; Kmail–Kozak–Miller v2, Lemma 5.2, pp.6–7; the fourth reserved diagnostic concerns the following degree-p specialization on printed p.7, not the full lemma or an unseen publisher revision.

### DP-20. Ordinary Kähler differentials as a Beck module

For every nonunital PD R-algebra A, Omega_(A/R) has a canonical U(A)-module structure such that its universal ordinary derivation d is a PD derivation. It represents PD derivations into Beck modules:

\[
\operatorname{Hom}_{U(A)}(\Omega_{A/R},M)
\simeq\operatorname{Der}_{\mathrm{PD}/R}(A,M).
\]

If A=Gamma_R^+(V) for an arbitrary R-module V, there is a natural U(A)-module isomorphism Omega_(A/R)=U(A) tensor_R V. No flatness hypothesis is imposed on A or V.

Source: DP lines 724–738, thm:beck-pd-differentials; cited results KKM:DIFFERENTIALS and KKM:FREE_DIFFERENTIALS; Kmail–Kozak–Miller v2, Theorem 5.4, Lemma 6.1 and Corollary 6.2, pp.7–9.

### DP-21. The free-variable differential module and its restricted quotient

For A=Gamma_R^+(R x), as an A_+-module,

\[
\Omega_{A/R}=A_+\,dx\ \oplus\!!!
\bigoplus_{\substack{p\ \mathrm{prime}\\e\ge1}}
(A_+/p)\,\phi_p^e(dx).
\]

For every n at least 1,

\[
d\gamma_n(x)=\sum_{j=1}^n\gamma_{n-j}(x)\phi_j(dx),\qquad
\phi_n(dx)=\sum_{i=0}^{n-1}(-1)^i\gamma_i(x)d\gamma_{n-i}(x).
\]

For a general A, quotienting Omega_(A/R) by the U(A)-submodule generated by all images of the phi_p gives the module representing ordinary derivations satisfying

\[
d\gamma_n(a)=\gamma_{n-1}(a)\,da.
\]

This is the PD-compatible differential module. For the free algebra on a free module with basis x_1,...,x_r, this quotient is free over A_+ on dx_1,...,dx_r. Over Q the ordinary and PD-compatible modules agree.

Source: DP lines 778–814, ex:pd-free-differentials; cited results KKM:ONE_VARIABLE and PD:RESTRICTED_DIFFERENTIALS; Kmail–Kozak–Miller v2, Example 6.3, pp.9–10, together with the stated restricted differential convention.

### DP-22. PD indecomposables do not carry the claimed factorization

Let A=Gamma_(F_p)^+(F_p x). Let Q_PD(A) be the quotient of A by the F_p-subspace generated by products ab and by gamma_n(a) for a in A and n at least 2. In Omega_(A/F_p) with its structure from DP-20,

\[
\phi_p(d\gamma_p(x))=\phi_p^2(dx)\ne0.
\]

Consequently the additive function a to phi_p(da) does not factor through Q_PD(A). It does annihilate ordinary products, so it factors through the ordinary quotient A/A squared. The latter statement is an additive/Frobenius-semilinear factorization, not an assertion of ordinary scalar linearity over a general base ring.

Source: B/unit3/audit_a/DIAGNOSTICS_INDEPENDENT_A.md, fifth reserved diagnostic; it identifies Kmail–Kozak–Miller arXiv v2, Remark 6.4, printed p.10, as the assertion requiring correction. No claim is made about an unconsulted final publisher version. This exact diagnostic is preserved even though it is absent from the source chapter's main prose.

### DOC-1. Version-specific formalization reports

The supplied source reports the following documentary facts about the versions it read: Chambert-Loir–Frutos 2025 develops the PD axioms and ideal/quotient/gluing infrastructure; the 2026 paper, Sections 3.4–3.5, printed pp.82–83, states that its formal proof of Proposition 3.6 is incomplete and uses the free-basis Proposition 3.7 as an axiom in the formalized construction. The classical mathematical assertions in DP-3 and DP-4 are not thereby stated to be open. The cited Hua v3, part 17, reports formal verification of its basic finite-ring normal form and scalar annihilator, but excludes the arbitrary-r quotient family from that reported verification.

These are reports tied to the specified source versions. This packet has not executed a Lean repository, checked a proof certificate, or verified the state of a later release. The formal-source reports require source/version verification, not a blind mathematical proof. Source: DP lines 816–862; cited result CLF2026:FORMAL_SCOPE and the formal-scope qualifications attached to the HUA:PD records.

## Principal parts and infinitesimal transport: Chapter 1

### TR-1. Principal parts represent differential operators

Let R to A be a homomorphism of commutative rings, I the kernel of multiplication A tensor_R A to A, and n a nonnegative integer. Set

\[
P^n_{A/R}=(A\otimes_R A)/I^{n+1},\qquad
P^n_{A/R}(M)=P^n_{A/R}\otimes_{A,\mathrm{right}}M.
\]

The left A-action comes from a to a tensor 1; the right action comes from a to 1 tensor a. Regard P^n_(A/R)(M) as an A-module by the left action. The universal map j_M^n:M to P^n_(A/R)(M), m to 1 tensor m, is R-linear.

For A-modules M,N, define an R-linear map D:M to N to have order at most zero when it is A-linear, and order at most n when every commutator [D,a](m)=D(am)-aD(m) has order at most n-1. Only the zero map has order at most -1. There is a natural bijection

\[
\operatorname{Hom}_A(P^n_{A/R}(M),N)
\simeq\operatorname{Diff}^n_{A/R}(M,N),\qquad
\phi\longmapsto\phi\circ j_M^n.
\]

For differential operators D:M to N and E:N to L of orders at most r and s, E composed with D has order at most r+s. No flatness or finite-generation hypothesis is imposed on the three modules.

For A=R[x], writing u=y-x,

\[
P^n_{A/R}=A[u]/(u^{n+1}),\quad
j_A^n(x^r)=\sum_{m=0}^{\min(n,r)}\binom rm x^{r-m}u^m,
\]

and the right action sends a(x) to a(x+u). The coefficient operator partial^[m] satisfies partial^[m](x^r)=binom(r,m)x^(r-m). If m! is invertible it is partial^m/m!. Over F_p, partial^[p](x^p)=1 whereas partial^p(x^p)=0.

Source: TR lines 23–93, eq:principal-parts-universal and ex:principal-parts-line; idea CR01; cote 7 scans 003–010. Recorded references: EGA IV4, 16.7.2–16.7.5 and 16.8.1–16.8.4; Stacks Section 10.133, Lemmas 10.133.3 and 10.133.9.

### TR-2. Stratification identities and the induced connection

Let X to S be smooth and E a finite locally free O_X-module. A stratification is a compatible family of isomorphisms epsilon:p_2^*E to p_1^*E on all finite-order diagonal neighbourhoods in X times_S X, equal to the identity on the diagonal, and satisfying epsilon_12 epsilon_23=epsilon_13 on all finite-order small-diagonal neighbourhoods in X times_S X times_S X.

On an étale coordinate chart x_1,...,x_d, put u_i=y_i-x_i and write

\[
\epsilon(1\otimes e)=\sum_{\alpha\in\mathbf N^d}u^\alpha D_\alpha(e).
\]

The corresponding operators satisfy

\[
D_0=\mathrm{id},\qquad
D_\alpha(ae)=\sum_{\beta+\gamma=\alpha}
\partial^{[\beta]}(a)D_\gamma(e),\qquad
D_\alpha D_\beta=\binom{\alpha+\beta}{\alpha}D_{\alpha+\beta}.
\]

Here partial^[beta] is the multivariable Hasse operator on the étale coordinate chart. Conversely, an operator family satisfying these identities determines the stratification on that chart. Its degree-one part

\[
\nabla e=\sum_i D_{e_i}(e)\otimes dx_i
\]

is an integrable S-connection, with the positive sign determined by u=y-x and transport from the second vertex to the first.

Source: TR lines 102–157, eq:stratification-cocycle, eq:stratified-leibniz, eq:stratified-iterativity; EGA IV4, 16.11.2–16.11.3. The finite locally free and smooth scope is part of this statement.

### TR-3. Equivalence over a rational base

Let S be a Q-scheme and X to S a smooth morphism. The functor taking the degree-one part of a stratification is an equivalence between finite locally free stratified O_X-modules and finite locally free O_X-modules with integrable S-connection. It identifies their morphisms. In local étale coordinates, the operators for the stratification corresponding to an integrable connection are

\[
D_\alpha=\frac{\nabla_1^{\alpha_1}\cdots\nabla_d^{\alpha_d}}
 {\alpha_1!\cdots\alpha_d!}.
\]

The assumption is that S is a scheme over Q; it is not the weaker assertion that its rings have characteristic zero.

Source: TR lines 159–188, thm:connection-stratification-Q; cited result CLASSICAL:GROTH_CRYSTALS:APPENDIX; Grothendieck, Crystals and the de Rham cohomology of schemes, Appendix, p.357, with EGA IV4, 16.11.2 and 16.12.2 for the stated coordinate formula. EGA 16.12.3 is not the locator for this equivalence.

### TR-4. Two characteristic-p failures

Let A=F_p[x] and E=A squared, with a fixed basis. Let N be a nonzero constant two-by-two matrix with N squared zero. The rule on constant basis vectors

\[
\epsilon(1\otimes e)=(1+u^pN)e,
\]

extended by the right scalar rule, is a stratification to every order. It and the canonical constant-basis stratification induce the same connection. The identity map on E is horizontal for these two connections but is not a morphism between the two stratifications. This example does not assert that the stratified objects are nonisomorphic.

On the rank-one module F_p[x] e, the connection

\[
\nabla(fe)=(f'+f)e\otimes dx
\]

is integrable and does not arise from an ordinary stratification. Thus the forgetful functor in characteristic p can fail both to be full and to be essentially surjective.

Source: TR lines 190–226, ex:zero-connection-higher-stratification and ex:connection-not-stratified; idea CR02. The second example concerns an integrable connection, not a nonintegrable one.

### TR-5. Prolongation changes the order index

Let R to A be as in TR-1, and D:M to N an R-linear differential operator of order at most r. Acting by D in the final factor defines, for every n at least zero, natural maps

\[
P^{n+r}_{A/R}(M)\longrightarrow P^n_{A/R}(N).
\]

These are compatible with the transition maps and are linear for the unchanged left A-action. The same assertion holds with any number of unchanged factors, using the powers of the small-diagonal ideal. On the inverse limits the induced operator is continuous. It is not asserted to preserve each fixed index or to be linear for the final scalar action.

For A=R[x], M=N=A and D=partial_x, this is partial_u from A[u]/(u^(n+2)) to A[u]/(u^(n+1)). It obeys partial_y(yf)-y partial_y(f)=f.

Source: TR lines 228–271, eq:prolonged-order-shift; idea CR01; cote 7 scan 059. No same-index endomorphism is asserted.

### TR-6. The augmented extra-vertex complex

For R to A, put

\[
J_q=\ker(A^{\otimes_R(q+1)}\to A),\quad
P^q_n=A^{\otimes_R(q+1)}/J_q^{n+1},\quad
Q^q_n(M)=P^{q+1}_n\otimes_{A,\mathrm{last}}M\quad(q\ge0).
\]

The last vertex is the coefficient vertex. The cofaces insert 1 among the first q+1 ordinary factors, and their alternating sum gives the differential. With augmentation m to 1 tensor m, the complex

\[
0\longrightarrow M\longrightarrow Q^0_n(M)
\longrightarrow Q^1_n(M)\longrightarrow\cdots
\]

is exact as a complex of additive groups and of modules for the final scalar action. The complexes of inverse systems and the compatible inverse-limit complex have the same augmentation exactness. Stationary elements of Q^0_n(M), namely the equalizer of its two cofaces, are exactly the image of M; the analogous assertion holds for the inverse system and its limit.

This assertion does not make the entire complex linear for one common left scalar action. It also makes no claim that its exactness data commute with an arbitrary differential operator on M, or that arbitrary unrelated inverse limits are exact.

Source: TR lines 273–344; idea CR01; cote 7 scans 003–010.

## Cohomology and infinitesimal sites: explicit Chapter 2 handoff

The following statements belong to the same inherited TR unit, but their provisional placement is Chapter 2 because they concern cohomology, site coefficients, and comparisons. Their status is preserved independently of whether that editorial placement is later changed.

### CI-1. A conditional stratified spectral sequence

Let X to S be a scheme morphism and M^bullet a bounded-below complex of O_X-modules whose differentials are S-linear differential operators of finite order. Let Q^p(M^q) be the sheafified construction of TR-6, with the order shifts of TR-5 for its vertical differential and the usual total sign. Choose either its inverse-system derived realization, or a completed realization for which the indicated derived limits and cohomology comparisons are justified. In that realization the augmented total complex represents M^bullet as a complex of additive sheaves, so

\[
\mathbb H^n(X,M^\bullet)\simeq
\mathbb H^n(X,\operatorname{Tot} Q^\bullet(M^\bullet)).
\]

Put V^q=H^q of the realized Q^0(M^bullet). Assume additionally that formation of V^q commutes with every pullback to every higher completed diagonal used by Q: the natural maps from the corresponding completed pullbacks of V^q to H^q of the realized Q^p(M^bullet) are isomorphisms, with the same completion convention throughout. Then the V^q carry induced stratifications.

For a stratified module V let C_str^bullet(V) be its cosimplicial complex on the infinitesimal nerve, with cofaces using the specified transport, and put H_str^p(X/S,V)=hypercohomology^p(X,C_str^bullet(V)). There is a spectral sequence

\[
E_2^{p,q}=H_{\mathrm{str}}^p(X/S,V^q)
\ \Longrightarrow\ \mathbb H^{p+q}(X,M^\bullet).
\]

If V^q=0 for q different from q_0, it yields natural isomorphisms

\[
\mathbb H^n(X,M^\bullet)
\simeq H_{\mathrm{str}}^{n-q_0}(X/S,V^{q_0}).
\]

Finite differential order alone is not a substitute for the realization and cohomology/base-change hypotheses.

Source: TR lines 346–421, eq:formalization-total, eq:stratified-formalization-ss, eq:single-row-stratified; idea CR02; cote 7 scans 011–014. This remains a conditional assertion, not an unconditional theorem in every completion formalism.

### CI-2. Continuous formal de Rham cohomology over Q

Let A be a Q-algebra, E a finite projective A-module, and d a nonnegative integer. For the formal power-series algebra A[[u_1,...,u_d]], with its (u)-adic topology, use continuous relative differential forms and differential acting only in the u-variables. The complex

\[
E\otimes_A A[[u]]\longrightarrow
E\otimes_A\Omega^1_{A[[u]]/A,\mathrm{cont}}
\longrightarrow\cdots
\]

has cohomology E in degree zero and zero in positive degrees. Equivalently, constant coefficients give a quasi-isomorphism from E in degree zero to that complex.

For a locally Noetherian Q-scheme S, a smooth morphism X to S, and a finite locally free stratified E, the corresponding formalization of the de Rham complex has sole cohomology E in degree zero, with its original stratification.

The analogous conclusions fail on the formal line over F_p: u^p is a nonconstant horizontal function and u^(p-1) du is not exact. Over Z[[u]], the class of u^(p-1) du in degree-one continuous relative de Rham cohomology is nonzero and is killed by p.

Source: TR lines 422–500, eq:formal-power-series-de-rham and ex:formal-integration-denominators; cote 7 scans 011–014. Differential forms here are continuous forms; no degreewise fixed truncation is asserted to be preserved by differentiation.

### CI-3. The general stratified-to-de Rham comparison

Let X to S be a morphism, E a finite locally free stratified O_X-module, and use the cosimplicial stratified complex and its compatible completion realization as in CI-1. The first-order connection gives a de Rham complex. There is a canonical natural comparison map

\[
H^i_{\mathrm{str}}(X/S,E)\longrightarrow H^i_{\mathrm{dR}}(X/S,E).
\]

After transporting coefficients to vertex zero, its affine degree-q formula is

\[
(a_0\otimes\cdots\otimes a_q)\otimes e
\longmapsto a_0e\otimes da_1\wedge\cdots\wedge da_q.
\]

There is no factorial factor. The formula is compatible with the cochain differentials and is defined on the completed diagonal system. Its construction does not require smooth coordinates. No injectivity or surjectivity is asserted in this generality. In the smooth locally Noetherian rational-base setting with the realization used in CI-2, it is an isomorphism.

Source: TR lines 501–532, eq:general-stratified-de-rham-map; idea CR02; cote 7 scan 015. This statement concerns the specified stratified complex; it does not assert a general identification with all infinitesimal-site cohomology outside the scope of CI-5.

### CI-4. Smooth crystals and stratifications

An object of the ordinary infinitesimal site (X/S)_inf is a nilpotent closed immersion U into T, with U open in X and T an S-scheme. Coverings are induced by open coverings of T. A crystal assigns an O_T-module E_T to every such object and pullback isomorphisms f^*E_T to E_(T') for morphisms f:T' to T, compatibly with composition.

If X to S is smooth, evaluation on X with its diagonal transport gives an equivalence between finite locally free crystals on this site and finite locally free stratified O_X-modules. The equivalence identifies morphisms. This is a coefficient-category assertion; no cohomological comparison is part of this statement alone.

Source: TR lines 534–564; Grothendieck 1968, Sections 4.1–4.3 and 5.1 as recorded in the source. No divided powers occur in this ordinary infinitesimal site.

### CI-5. The smooth rational cohomology comparison

Let S be a locally Noetherian Q-scheme, X to S a smooth separated morphism of finite type, and E a finite locally free crystal on (X/S)_inf. Let E_X be its value on X with its induced stratification and connection. There are natural isomorphisms

\[
H^i((X/S)_{\mathrm{inf}},E)
\simeq H^i_{\mathrm{str}}(X/S,E_X)
\simeq H^i_{\mathrm{dR}}(X/S,E_X).
\]

Properness is not a hypothesis.

Source: TR lines 580–610, thm:infinitesimal-de-rham-Q; cited result CLASSICAL:GROTH_CRYSTALS:4.1; Grothendieck 1968, Theorem 4.1, printed p.334, and Sections 6.2–6.5, pp.345–351.

### CI-6. Positive-characteristic infinitesimal cohomology and elliptic curves

Let k be an algebraically closed field of characteristic p and Y a proper k-scheme admitting a closed immersion into a smooth k-scheme. For the structure crystal on the ordinary infinitesimal site, the Witt-length-one form of Ogus's comparison gives

\[
H^i((Y/k)_{\mathrm{inf}},\mathcal O)
\simeq H^i_{\mathrm{et}}(Y,\mathbf F_p)\otimes_{\mathbf F_p} k.
\]

In particular, for an elliptic curve C over k, the dimensions of ordinary infinitesimal cohomology are 1 in degree zero, 1 in degree one if C is ordinary and 0 in degree one if C is supersingular, and 0 in every degree at least two. The de Rham cohomology dimensions of both kinds of elliptic curve are instead 1,2,1 in degrees 0,1,2.

Source: TR lines 612–673, eq:ogus-elliptic-inf; cited result CLASSICAL:OGUS1975:4.7:n1; Ogus, Cohomology of the infinitesimal site, Corollary 4.7, printed p.314, specialized to Witt length one. Historical question: cote 7 scan 016. No statement for arbitrary nonproper schemes or arbitrary Witt length is included here.

## Deliverable boundary

This packet is ready to assign for a new statement-only derivation, with the worker's actual prior exposure recorded first. The finite coefficient theorem was already included as PD-FINITE in BLIND_STATEMENTS_FIRST.md; merely moving it into this packet does not make a worker blind again. The present preparer has read the complete DP and TR source bodies and the diagnostic/audit passages cited above. No completed current proof, current literature opening, independent-model review, formal certificate execution, final pagination, or Chapter 1 publication gate is claimed by this extraction.

