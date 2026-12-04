# Independent check of two statements in Bringmann et al. (2026)

**Reviewer:** `/root/read_documents`, GPT-6 Astra Pro, inherited reasoning setting. **Date:** 4 December 2026. **Outcome:** the proposed counterexample to Lemma 2.1 passes. Proposition 2.4 also misstates the classicality conclusion. These findings do **not** establish that the final Theorem 1.1 is false.

## Exact source and scope of reading

The checked version is arXiv:2606.14020v1, local `CAMP_WORK/literature_cache/Bringmann_et_al_2026_Up.pdf`, SHA-256 `76da04d32794c8f5dbc9b556d5c171ae6953349fedb37e26a1558dfdf4ec527a` (449435 bytes). I read its title/introduction and Theorem 1.1, the complete context and proof of Lemma 2.1 on printed pp. 6–8, Proposition 2.4 with its surrounding paragraph on p. 13, and the portions of the main proof using the small-slope cutoff on pp. 15–17. I also visually inspected the rendered original pp. 7–8; the defect is in the source, not a missing OCR bar or inequality.

For the elementary modular-form facts I read Peter Bruin and Sander Dahmen, *Modular Forms* (Spring 2024), the complete valence-formula proof and consequences, printed pp. 24–28, Theorems 2.8–2.12. This is an authored primary lecture source, available at <https://websites.math.leidenuniv.nl/algebra/modularforms.pdf>; local `WEB_SOURCES_DOCUMENTS/BruinDahmen2024.pdf`, SHA-256 `226b5449ba7cb38403b8cc907917ce64d3f4c6f920b11338e89633d305801cfb`.

For the classicality comparison I read Robert F. Coleman, “Classical and overconvergent modular forms,” *Journal de Théorie des Nombres de Bordeaux*, **7**(1) (1995), 333–365, the introduction on p. 333, the precise statement and setup of Theorem 6.1 on p. 346, and the boundary-case discussion and examples on pp. 352–353. The full proof of Theorem 6.1 is **not** claimed read in this short audit. Original primary PDF: <https://www.numdam.org/item/JTNB_1995__7_1_333_0.pdf>; local `WEB_SOURCES_DOCUMENTS/Coleman1995.pdf`, SHA-256 `f42fbb75631ebd33e091abdbdd8aa5842e1f851be5b531801713cc682347a459`.

## Lemma 2.1: complete counterexample calculation

Set p=5 and E/Q: y²=x³+5x+1. For the integral short Weierstrass equation,

- 4a³+27b²=4·125+27=527;
- Δ=−16(4a³+27b²)=−8432, which is a unit at 5;
- j(E)=1728·4a³/(4a³+27b²)=864000/527, which is nonzero.

The equation therefore has good reduction at 5. Its reduction is y²=x³+1. For x=0,1,2,3,4 the numbers of affine solutions in y are respectively 2,0,2,0,1. Including the point at infinity gives #E(F5)=6, hence a5=5+1−6=0. Thus the reduction is supersingular (equivalently, the coefficient of x^4 in (x³+1)^2 is zero, so the elliptic Hasse invariant vanishes).

Choose a complex period point z representing E(C). Every weight-four level-one modular form with rational Fourier coefficients is cE4 for c∈Q, where E4 is normalized to have constant term 1. This follows from dim M4(SL2(Z))=1. The nonzero form E4 has its only zero modulo SL2(Z) at the elliptic orbit with j=0, as follows directly from the valence formula. Since j(z)=864000/527≠0, E4(z)≠0.

Consequently no nonzero g∈M4(SL2(Z),Q) vanishes at z. In particular there is no such g with g≡1 (mod 5). This contradicts the exact universal statement of Lemma 2.1 while satisfying all its hypotheses.

### Exact failed step in the printed proof

For p=5 the decomposition on p. 7 is p−1=12m+4δ+6ε with (m,δ,ε)=(0,1,0). The supersingular j-value 0 is already accounted for by the forced factor j^δ in the polynomial identity (2.2). The subsequent displayed factorization extracts an **additional** factor j−j̄(z), although here j̄(z)=0. It therefore counts that same root twice. In this example the product over the remaining supersingular values is empty, and the p. 8 construction becomes

    g = E4 · (j − j(z)).

Its q-expansion has a q^(−1) term, so it has a pole at the cusp and does not belong to M4. This locates the failure in the supplied proof independently of the dimension argument. No judgment about the possibility of a different proof of Theorem 1.1 follows from this observation.

## Proposition 2.4: strict cutoff and cuspidality

The source p. 13 asserts that every F in the full overconvergent space M_k^*(r) of slope y≤k−1 lies in the cuspidal classical space S_k(Γ0(p),Cp).

Coleman's actual Theorem 6.1 uses **strictly less than k−1** in weight k, and concludes **classical modular**, not automatically cuspidal. His introduction states this distinction explicitly; §7 discusses nonclassical forms at the boundary, and p. 353, Remark 4, gives a level-one weight-two slope-one example at p=13. Thus replacing < by ≤ is not a harmless general formulation of his theorem.

The cuspidality problem is logically separate from the endpoint. For instance, for k=4 the ordinary p-stabilization

    F(q)=E4(q)−p³E4(q^p)

is a classical modular form of level Γ0(p), hence gives the corresponding overconvergent form on an admissible ordinary neighborhood. It has U_p eigenvalue 1 and therefore slope 0, while its constant term is 1−p³≠0. The calculation uses U_pE4=(1+p³)E4−p³V_pE4 and U_pV_pE4=E4, so U_pF=F. It is not cuspidal. This refutes the unqualified implication from the full overconvergent space to the cuspidal space even with a strict slope bound.

The main proof in Bringmann et al. uses cutoffs strictly below (k−2)/2, which are strictly below k−1 in its stated positive-weight range. Therefore the endpoint error alone does not obstruct that particular application. An application to a cuspidal subspace needs its cuspidality hypotheses or a separate argument checked; this short audit does not certify or disprove that part of the final proof.

## Reporting restriction

Record the counterexample and precise proof defect in `NEW_FINDINGS.md` and the literature audit trail. The book may identify the current paper's final result as a preprint claim with the stated proof limitation. Do not label its final theorem refuted, and do not infer a replacement theorem from the present calculations.
