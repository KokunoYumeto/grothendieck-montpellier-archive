# Focused repair of the scales in section 24

Reader: GPT-6 Astra Pro, `/root/read_early`. Date: 4 December 2026. A separate numerical effort setting is not exposed. The independent newcomer review found that `f`, `a` and `L` were used before definition, and that the transition from the determinant inequality to the exponent −1/2 + 6ε omitted its normalization.

## Primary passages read for the repair

- `research/GRHGuide.md`: complete source reread, especially §§2–3 and the sizes table.
- `research/GRHMainInequality.lean`: complete file reread, especially its definition table and `star_inequality`.
- `research/GRHOneSidedBound.lean`: complete file reread, especially `Data.primeRemainder_le`, `eventually_exists_data_scales`, `eventually_abs_primeRemainder_exp_le` and `eventually_primeRemainder_natCast_le`.
- `research/AxiomTotReal.pdf/.txt`: Table 1 and §2.3, pp.10–11; exact field and CM-type definitions at §4, p.14; §5.2, equation (5.4) and Lemma 5.1, pp.49–50; Proposition 5.4's conclusion (5.12) and Proposition 5.5, including (5.13)–(5.14), pp.63–64. Page 50 was also rendered and read visually to verify the two square roots in W. This adds a focused reading; it does not assert that the entire auxiliary-data proof has now been audited.

The first argument uses the readable Alpöge–Claude RH development. Its parameter meanings are not borrowed from the separate OpenAI CM Hodge paper.

## Rational-base normalization

The actual meanings are:

| Symbol | Meaning |
|---|---|
| `f` | `[E:Q]/2`, the number of complex infinite places of `E = Q(√−d, ζ_q1)` |
| `b` | The weight on the selected heavy places `Φ_b` |
| `a = xb` | The derivative order at the distinguished places `Φ_a` |
| `L = log b` | The logarithmic weight scale |

All depend on x. The source supplies `f = φ(q0)|Φ_a|` and `|Φ_a| ≤ L|Φ_b|`.

Write `A = |Φ_a|` and `B = |Φ_b|` only in this note. The total-remainder identity is

\[
\Delta=a[B(R_{q_0}(x)-R_{q_0}(x_1))+A R_1(x_1)].
\]

Thus \(m\Delta\le faL^5\) gives

\[
R_{q_0}(x)\le\frac{\varphi(q_0)L^6}{m}
                  +|R_{q_0}(x_1)|+L|R_1(x_1)|.
\]

The extra power of L comes from `A/B ≤ L`. No small bound on `fa` is required: `a` cancels, and `f/B` is controlled by the place-count identity. The source chooses `0 < ε < 1/100`, `m ≥ √x`, `L ≤ 2x^ε`, and `log x1 ≥ x^(ε/12)`. The two tails are at most `x^(−2)`. Therefore

\[
\frac{\varphi(q_0)L^6}{m}
\le64\varphi(q_0)x^{-1/2+6\varepsilon}.
\]

The two tails add at most \(3x^{-1/2+6\varepsilon}\) for \(x\ge1\). The displayed exponent and constant were correct; their omitted derivation was the defect.

## Totally real normalization

For \(E_j=k(\sqrt{-\delta},\zeta_{q_1(j)})\), the definitions are \(f=|\Phi_j|=[E_j:\mathbb{Q}]/2\), \(a=xb\) and \(L=\log b\). Put \(\nu=[k:\mathbb{Q}]\) and \(h_Q=[k(\zeta_Q):k]\). Source equation (5.4) is \(f=\nu A h_Q\), together with \(A\le BL\).

Crucially, source equation (5.13) has **B/ν**, rather than νB:

\[
\Delta=a\left[\frac B\nu(R_Q(x)-R_Q(x_1))+A R_0(x_1)\right].
\]

Dividing by \(aB/\nu\) gives the main error \(\nu^2h_QL^6/m\) and tails at most \((1+\nu L)x^{-2}\). This equals the source's coefficient \(\nu[k:k_{\rm ab}]\varphi(Q)\), because Q contains the conductor of the maximal abelian subfield \(k_{\rm ab}\), and \(h_Q=\varphi(Q)/[k_{\rm ab}:\mathbb{Q}]\).

The determinant elimination gives \(m\Delta\le7V+2U\), with \(U=faL^3\) and \(V=faL^4\). For \(L\ge8\), the inequality \(7L^4+2L^3\le L^5\) gives the recorded main inequality. The target dimension is now denoted \(D_T\) in the book to avoid reusing d, which later denotes the prime norm of δ.

The actual Axiom scales are

\[
c_P=\sqrt{100Qd+2},\qquad
W=\exp(c_P\sqrt{\log x\log\log x}),\qquad
x_1=\lfloor\exp W\rfloor,
\]

and \(W^6\le L\le W^6+1\), with \(\sqrt{x}\le m\le2\sqrt{x}\). Thus

\[
\frac{L^6}{m}
\le64\exp(36c_P\sqrt{\log x\log\log x})x^{-1/2}
\]

for sufficiently large x. For fixed P, the exponential factor is \(x^{o(1)}\), so the final error is \(x^{-1/2+o(1)}\). The book now states this actual choice separately from the rational-base ε-dependent construction.

## Outcome

Section 24 now defines all three requested quantities before use, displays the missing normalized prime-remainder bound, computes the exponent explicitly, and gives exact primary locators. No claim status or formalization boundary changed. The new text was returned to the newcomer reader for an independent comparison before final compilation.
