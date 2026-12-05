# Root derivations before the newly consulted comparisons

Date:5December2026, after checkpoint02. Model:GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed. The root has already read its own abstract kernel draft and earlier graded transpose calculation, and the index statements summarized by the comparison worker. It has not read that worker's post-source terminal-trace derivation or a source proof of the formal additive-envelope/corner clause. This is a new derivation with that prior exposure, not a wholly blind main-theorem reproof.

## Terminal trace without perfectness

Put kappa_X=pi_X* and kappa_XY=pi_XY*. Functoriality gives kappa_Y p_Y*=kappa_XY=kappa_X p_X*. The kernel action is T_K(a)=p_Y*(K p_X*a). The target pairing is <b,c>_Y=kappa_Y(bc). By the left projection formula,

<b,T_Ka>_Y=kappa_XY(p_Y*b K p_X*a).

Swap identification and the right projection formula give

<T_K^t b,a>_X=kappa_XY(K p_Y*b p_X*a).

For ungraded possibly noncommutative rings, subtracting gives precisely

<b,T_Ka>_Y - <T_K^t b,a>_X = kappa_XY([p_Y*b,K] p_X*a).

This statement needs both left and right projection formulas and additive traces, but no perfectness or cyclic trace. Centrality of K kills the commutator. In graded-commutative rings with the chapter's even pushforward shifts, commute b past K in the first expression. The result is

<b,T_Ka>_Y=(-1)^{|b||K|}<T_K^t b,a>_X.

No dual pairing is inverted. If one adds arbitrary noncommutative graded rings, the same unaltered two-integrand difference is valid under the stated two-sided projection identities, but a general super-adjunction claim requires additional conventions. The printed corollary should keep the graded-commutative and ungraded-noncommutative cases separate.

## Formal finite additive enlargement and corners

For a preadditive category K, define K^oplus objects to be finite lists (X_1,...,X_n). A morphism to (Y_1,...,Y_m) is an m-by-n matrix with entry u_ji in Hom_K(X_i,Y_j). Define (VU)_ki=sum_j v_kj o u_ji and identity diagonal matrices. Each entry of (WV)U and W(VU) is the same finite double sum by bilinearity and associativity in K. The empty list is zero; concatenation has the usual inclusion/projection matrices and is a biproduct. Singleton inclusion is fully faithful.

Inside End(X oplus Y), e_X=diag(id_X,0), e_Y=diag(0,id_Y). The corner e_Y End(X oplus Y)e_X consists exactly of lower-left matrices with an arbitrary u:X->Y and all other entries zero. The maps u->that matrix and extraction of its lower-left entry are inverse additive maps. On X oplus Y oplus Z the elementary matrices satisfy E_32(v)E_21(u)=E_31(v o u), so compatible matrix-block multiplication is precisely the original kernel convolution. This is the standard additive-envelope calculation, not a claimed new result; seek and open the exact classical additive-category source before printing the brief notation-specific explanation.
