# Source qualifications found in the nonauthor audit

These are bounded checks of the exact cached versions. They are not claims of novelty and do not replace the independently qualified status of the book's theorems.

## Guerzhoy: integral scaling in the cached author PDF

The seven-page author PDF `Guerzhoy_2006_Atkin.pdf` has provisional printed pagination 10001–10007. Page 10004 was visually collated. Theorem 1 allows rational Fourier coefficients but asks for an approximating eigenform with coefficients in Z_p. Without first scaling the input to integral coefficients, that unnormalized conclusion fails. For example, take p=13 and F=j/13. The paper's own Corollary 1 gives v_13(c(j,13^m))=0, so the coefficient of q in (F-c(F,0))|U_13^m has valuation −1. It cannot be congruent modulo 13^a, a≥1, to the coefficient of an integral form.

The normalized coefficient ratios used in r14 are invariant under a fixed scaling of F. The prose now explicitly clears such a denominator before applying the integral ordinary projector. This qualification concerns the cached author version; the separately verified final publication metadata does not establish whether the published typesetting corrected the issue. The same cached page prints alpha where Theorem 2's parameter is beta; the proof uses beta and the book does too.

## Lauder: diagonal changes and precise truncation

The published primary PDF, pp.214–224, was independently read in full. On p.221 the proof uses diagonal entries delta_i=r^i p^{-floor(i/(p+1))}, with v_p(r)=1/(p+1+epsilon), and states that their valuations are nonnegative. At i=p+1 this valuation is (p+1)/(p+1+epsilon)−1<0. The comparison is repaired without changing the algorithm: for the finitely many i retained, choose epsilon sufficiently small that all valuations lie in an interval of length less than one, and multiply the diagonal matrix by a common scalar if desired. Conjugation is unaffected by that scalar. This gives the required precision loss of less than one; integrality of determinant coefficients then recovers precision p^m. The r15 prose uses this interval formulation.

The discarded-row argument for a Fredholm determinant requires an integral operator matrix. A row divisible by p^m can otherwise enter a minor with another entry of negative valuation. Lauder separates the integral U_p case from the always integral pU_p case in Note 3.1 and the correctness proof; r15 now makes that condition explicit at the truncation step, as well as in its final precision paragraph.

At general level the coefficient at the Sturm index B must be retained. Thus a truncation modulo q^L needs L>B. This is stated explicitly in r15; no assertion is made that an ambiguously named 'Sturm bound' in another implementation already counts the same number of coefficients.

## Bringmann and collaborators: bounded independent corroboration

Theorem 1.1 on p.3 and the complete proof/context on pp.6–18 of arXiv2606.14020v1 were independently read. The existing independent audit `BRINGMANN_2026_INDEPENDENT.md` correctly identifies the p=5 counterexample to Lemma 2.1 and the strict-slope/cuspidality problem in Proposition 2.4. The six-point reduction calculation was independently repeated in `R14_ARITHMETIC_INDEPENDENT.txt`.

Coleman's complete printed Section 6, pp.346–351, was read and visually collated during this audit. Its strict inequality and classical-modular conclusion agree with the corrected r14 wording. The current book does not treat the meromorphic theorem as proved. Its conditional low-slope mechanism additionally excludes the sole low-slope level-p Eisenstein component by its nonzero constant term. The final spectral-rate discussion uses the weaker stated rate (k−2)m/2, without importing stronger intermediate rates or an unaccounted scaling factor from the proposed proof.
