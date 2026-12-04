# Direct literature checks requiring explicit qualification

## LF-POL-1: compatibility is stronger than the Weil-form condition

The2022 online text of Deligne–Milne, Proposition4.6(b,c),pp40–41, and Milne's7November2026 expanded draft,VI.4.5(b,c),p252, contain a literal assertion contradicted by their own simple-object example. Let C=Vec_R, let X=C after scalar extension, phi(x,y)=x conjugate(y), and alpha=-1. Then phi_alpha=-phi has the same parity as phi and the same adjoint involution on End(X)=C. Hence Tr(u u^phi_alpha)=|u|²>0 for u!=0: it is a Weil form. But alpha is not a square in R[alpha]=R, and phi+(-phi) is indefinite on X+X, so the two forms are not compatible. The correct positivity criterion concerns forms compatible with phi. The book will use the compatibility definition and prove the elementary distinction directly; it will not quote the erroneous literal intermediate implication as support. The published1982 print version and any errata have yet to be checked. This is a source audit, not a claim of priority.

## LF-NEG-1: missing oddness in a recent threshold claim

Gherman–Moss, arXiv2611.08942v1,Theorem4.3,p11, claims finite negligible threshold for every finitely generated trivial coefficient group if the base contains roots of unity of orders|G| and exp(M_tors). For G=C2,M=Z/2,F=Q the hypotheses hold. Taking K=R and the identity Gal(C/R)=C2 shows every nonzero power of the degree-one generator survives, so the threshold is infinite. The same paper's Remark4.6,p12, states that formally real bases give an infinite mod2 threshold for even-order groups. Its proof of Theorem4.3 applies Lemma4.1, which explicitly assumes odd exponent, to even torsion as well. Theorem4.3 must not be used without correction. Its Corollary4.2 likewise needs attention when|G| is even. This is a source audit; separate arguments and research disposition belong to NEW_FINDINGS.md.

## LF-NEG-2: weighted degree in the finiteness proof

In the proof of Lemma4.1,p11, homogeneous generators u_j of differing degrees need sum_j deg(u_j)*s_j=n, not sum_j s_j=n. Finiteness remains recoverable by a weighted bound sum_j (r_j-1)deg(u_j)+1 once powers u_j^{r_j} vanish. The explicit estimate in Theorem4.4 must be rechecked with this degree weighting before it is cited. We do not rely on that printed numerical estimate.

## LF-NEG-3: the elementary-abelian mod2 threshold formula

Theorem5.1,pp12–13, prints n(r+1)+1 for a base of level2^r. Its proposed top monomial need not survive the full ideal merely because it survives each family of generators separately. For n=2,r=1, the cited ideal is(x^3,y^3,x²y+xy²); x²y²=y(x²y+xy²)+x y³ lies in it. All monomials of degree4 vanish and x²y survives in degree3, giving threshold4 rather than the printed5. A direct field realization can use F=F3 and the symbol(-1,t,u) overF3((t))((u)), detected by successive residue maps. This argument needs an independent check and goes into the separate findings record. The book may discuss the reliable characteristic-p bound and published negligible-cohomology theory, but will not present the printed theorem as established.
