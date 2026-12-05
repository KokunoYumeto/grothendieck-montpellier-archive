# Chapter 1 remaining mathematical scopes: statement-first derivations

5 December 2026. TOME_II_A / root, GPT-6 Astra (OpenAI), ChatGPT Pro mode designated; numerical effort not exposed. These derivations are written from the remaining statements before reading their previously printed proof steps. The earlier binary detector proof and the DVR calculation have already been exposed and checked; this is a new scope derivation, not a claim of blindness to those earlier special cases. Classical criteria already checked in the chapter are explicit inputs.

## V1 — The valuation computation does not need discreteness

Let K be a characteristic-zero field with a real-valued nonarchimedean valuation v, normalized by v(p)=1. Let pi be nonzero, and write a=v(pi). The restriction to Q is the p-adic valuation: every integer prime to p has valuation zero, because its residue in the valuation ring is nonzero (Bezout with p), while v(p)=1. Thus Legendre's identity gives

    v(pi^n/n!) = n(a-1/(p-1)) + s_p(n)/(p-1).

If a>=1/(p-1), this is positive for every n>=1 since s_p(n)>=1. If a<1/(p-1), take n=p^r; the displayed value is p^r(a-1/(p-1))+1/(p-1), eventually negative. Therefore positivity for every n is equivalent to the weak threshold, with no discrete-value-group assumption. Convergence of these values to +infinity holds at the strict threshold because of the positive linear term. At equality the p-power subsequence is constant, and below equality it tends to minus infinity along that subsequence. This proves the claimed exact distinction.

If V is the valuation ring of v and pi belongs to its maximal ideal, membership pi^n/n! in pi V is equivalent to

    (n-1)(a-1/(p-1)) + (s_p(n)-1)/(p-1) >= 0.

The same threshold is necessary and sufficient. The already checked torsion-free criterion therefore gives the unique divided powers on pi V at that threshold. A valuation bound on a proper subring of V alone is not enough for membership in its principal ideal; the existing nonnormal example retains that distinction. Finite-length quotient conclusions continue to use their separate DVR hypotheses.

## D1 — The all-prime finite divided-power detector

We use the exact source statement supplied by the inventory, without its proof. For a prime p, let

    B = F_p[x,y,u,v]/(x^3,x^2y,xy^2,y^3,xu,yu,xv,yv,u^2,v^2),
    K = (x^2,xy,y^2,u,v).

The monomial basis is 1,x,y,x^2,xy,y^2,u,v,uv. In particular uv is nonzero. On K the only nonzero basis product is u*v=uv; every product of three elements vanishes. The variables x and y annihilate K, and uv annihilates K.

Write z=a x^2+b xy+c y^2+d u+e v+f uv. The already verified binary operation is

    gamma_2(z)=a u+c v+d e uv.

For odd p, set pi(z)=a u+c v. This is additive. In the p-operation addition formula, every mixed term has total ordinary degree p>=3 in K, hence vanishes. If r is any element of B with constant coefficient alpha, then r*z=alpha*z plus a multiple of uv; therefore pi(rz)=alpha*pi(z). Also r^p=alpha for odd p: every nonconstant monomial has p-th power zero, including x and y when p>=3. Thus pi(rz)=r^p pi(z). Finally z^p=0=p! pi(z). The classical single-operation criterion, Stacks 07GS, supplies the unique full PD structure. This is a scope check of a known odd-prime construction, with the binary correction already established separately.

The complete generating polynomial is

    sum_n gamma_n(z) T^n
      = 1+zT+d e uv T^2+(a u+c v)T^p
        +(a e+c d)uv T^(p+1)+a c uv T^(2p),

where coincident degrees are added. Over F_p, a^p=a and c^p=c, so this is exactly the source's coefficient formula. For odd p, the digit reconstruction gives gamma_2=z^2/2=d e uv; gamma_p=pi; gamma_(p+1)=z*pi, since binom(p+1,p)=1 modulo p; and gamma_(2p)=pi^2/2=a c uv, since binom(2p,p)=2 modulo p. All other terms of positive degree vanish: they contain either three factors from K, a factor uv times K, or the iterated prime operation pi(pi(z))=0. For p=2 the coincident T^2 terms give the corrected binary formula; its next two operations are exactly the already checked gamma_3=(a e+c d)uv and gamma_4=a c uv.

Uniform PD nilpotence needs a product check in addition to the individual polynomial. A product of three positive-degree divided-power values vanishes because K^3=0. A nonzero product of two such values can use only degrees 1 or p in each factor: all values in the other degrees lie in F_p uv and annihilate K. Its total divided weight is therefore at most 2p. Hence K^[2p+1]=0 under the chapter's total-weight convention. The product gamma_p(x^2)gamma_p(y^2)=uv is nonzero and gamma_p(xy)=0, giving the source's detector inequality. The separate crystalline/Dieudonne application is not proved by this algebra alone.

## Remaining source comparison

The stronger valuation formulation and the all-prime polynomial are now derived. They still require the corresponding current statement placement, precise classical-source comparison and a successor referee reading. Polynomial-law refinement/reconstruction and the historical cartesian Q^i assertion are being extracted as exact statement-only packets separately; no conclusion about them is inferred from this file.
