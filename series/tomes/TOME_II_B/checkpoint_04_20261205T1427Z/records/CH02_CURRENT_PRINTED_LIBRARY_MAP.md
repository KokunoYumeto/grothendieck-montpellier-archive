# Current Chapter 2 printed labels and result-library survivors

This is a source crosswalk, not an admission. Empty library fields mean that no exact standalone entry was found in the supplied catalogue. Related theorem links are explicitly distinguished from identity of statements. All source EIDs and survivor URLs are copied from supplied index data, not invented.

| Current label | Library link | Exact relationship |
|---|---|---|
| `prop:albanese-correspondence-ideal` | No standalone catalogue entry | No exact standalone Library entry in the supplied catalogue. The retained E.3a and atomic manuscript records contain the ideal/endpoints. Library435.1 has a different, stronger parameter-independence conclusion and is not substituted. |
| `prop:albanese-rectangle` | No standalone catalogue entry | No exact standalone Library entry. Library435.9 is about products in the rational-equivalence Chow group over finite-field closures and specified complex rectangles; it is not the quotient square-zero proposition. |
| `prop:albanese-parameter-multiplier` | No standalone catalogue entry | No exact standalone Library entry for the fixed Alb(T) multiplier assertion. Ordinary abelian parametrization is known; Library437.3 contains that known parameter clause over C but does not state this fixed-multiplier theorem. |
| `known:regular-representative-dimension` | No standalone catalogue entry | Known literature result, not a result-library theorem. Exact primary source: ACMV2023 Lemma4.7 pp104–106, Corollary4.8 p106, Proposition5.3 p110. |
| `ex:integral-point-division` | No standalone catalogue entry | No exact standalone Library entry. The indexed torsion test is the same group obstruction: a nonzero2-torsion point prevents an additive half of the identity. |
| `lem:bloch-kills-albanese-ideal` | [435.2](https://kokunoyumeto.github.io/results-library/c/0435/index.html#e-vol-iii-a-motives-papers-thm-albanese-torsion) | Exact first clause of the surviving theorem435.2: invertible ell; integral N intersect ell-primary Chow torsion; Q_ell/Z_ell target. |
| `thm:integral-albanese-cylinder` | [435.2](https://kokunoyumeto.github.io/results-library/c/0435/index.html#e-vol-iii-a-motives-papers-thm-albanese-torsion) | Exact second clause of435.2 with actual integral u_Z=0 and ell invertible. Historical characteristic-zero Abel–Jacobi route and uniform specialization route are separately retained in the present proof. |
| `ex:rationalized-albanese-cylinder` | No standalone catalogue entry | Exact mechanism of retained E.3f and the unindexed canonical example ex-albanese-rationalized-premise. The present elliptic equation uses +x rather than source -x; both are smooth elliptic curves over F5 and supply the same torsion-point argument. |
| `prop:morphic-albanese-detection` | [401.4](https://kokunoyumeto.github.io/results-library/c/0401/index.html#e-vol-iii-a-motives-prop-morphic-family-test) | Exact full-morphic family-test clause of401.4, including nontorsion detection. Its chain through Walker and ordinary targets is also printed nearby. |
| `eq:morphic-walker-ordinary` | [401.4](https://kokunoyumeto.github.io/results-library/c/0401/index.html#e-vol-iii-a-motives-prop-morphic-family-test) | Exact chain in401.4; only the last arrow J_W to J_a is asserted to be an isogeny. |
| `lem:elliptic-countable-periods` | [401.1](https://kokunoyumeto.github.io/results-library/c/0401/index.html#e-vol-iii-a-motives-thm-morphic-abel-counterexample) | Extracted subargument from the proof of401.1 and the countability argument in401.4; no exact separately numbered Library lemma. The current abstract statement isolates its hypotheses. |
| `thm:albanese-sixfold-family` | [401.1](https://kokunoyumeto.github.io/results-library/c/0401/index.html#e-vol-iii-a-motives-thm-morphic-abel-counterexample) | The present existential theorem is a consequence of the stronger library401.1 statement. The current proof uses Friedlander existence; the library fixes degree14, coefficients, a specified transcendental point and every embedding. |
| `eq:lawson-elliptic-contraction` | [401.5](https://kokunoyumeto.github.io/results-library/c/0401/index.html#e-vol-iii-a-motives-lem-morphic-elliptic-cylinder) | Same cap-product identity and injectivity mechanism as401.5. Current argument applies to the existential gamma; the source statement fixes the effective quadric family. |
| `ex:albanese-numerical-factor` | [401.1](https://kokunoyumeto.github.io/results-library/c/0401/index.html#e-vol-iii-a-motives-thm-morphic-abel-counterexample) | Direct consequence of the sixfold construction401.1: alpha=p_E^*([a]-[0]), beta=p_Y^*gamma. It answers the exact14/030 numerical-factor question. No independent numbered Library corollary exists. |

## Suggested insertion syntax

Use the existing `\resultlibrary{number}{URL}` macro for exact theorem-clause matches. For extracted lemmas or consequences, add the words “argument extracted from” or “consequence of” before the link. The TSV preserves source EIDs and the limits of each match.

No new Chapter 2 inventory rows or check events are written by this program.
