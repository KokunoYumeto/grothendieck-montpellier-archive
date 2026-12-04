# Targeted determinant-source audit (4 December 2026)

Reader: GPT-6 Astra Pro, `/root/read_early`, inherited model reasoning setting. This is a targeted proof reading, not a formal certificate and not an independent referee report. All five assigned cotes had been read directly before this research. The complete public Hexagon source was read; the much larger legacy research return was read only at the portions identified below. External source copies remain outside the deliverable tree; hashes and addresses are in `FETCHED_SOURCES_READ_EARLY.tsv`.

## Exact identification of the two supplied anchors

The packaged `ours/` and `volumes/` contain no manuscript for these two anchors. The public repository has the old return at `raw/research_returns/TRACE_DET_final_20261121T0218Z_unzipped/TRACE_DET.tex`. This is not a guessed correspondence: stripping the body of the fourth proposition and hashing it gives SHA-1 prefix **3ecc6280**, exactly the supplied identifier. The source calls the proposition **DET-05**; it is unnumbered in the source environment and occupies lines 164–176. The other result is explicitly headed **ARC-01**, lines 3885–3903. The two manuscript scans 111–112 are two locations for that one ARC-01 result, not two different theorems.

### DET-05: positivity and determinant limits

Hypotheses: positive finite-rank operators `A_N` on one Hilbert space, with `||A_N−T||_1→0`. The claim is that `T` is positive and the Fredholm determinants `det(I−wA_N)` converge locally uniformly to `det(I−wT)`. If a separate argument identifies their locally uniform limit as an entire function `G`, the conclusion is a positive trace-class realization of `G`.

Trace-norm convergence implies operator-norm convergence, and the cone of positive operators is operator-norm closed. For the determinant, write its degree-n coefficient as the diagonal value of the symmetric n-linear polarized exterior trace. The factorial trace-norm bound, applied to the n telescoping differences, gives

`|a_n(A)−a_n(T)| ≤ ||A−T||_1 M^(n−1)/(n−1)!`, where `M=max(||A||_1,||T||_1)`.

Hence on `|w|≤R` the determinant difference is at most `R exp(RM)||A−T||_1`. This proves local uniform convergence. There is no identification of any number-theoretic function in this proposition, and positivity cannot be obtained merely from coefficient convergence without the stated operator construction. **Outcome: the exact anchored proposition is proved under its stated hypotheses; its proof checks.**

### ARC-01: an entire-function majorant

Hypotheses: `f` is nonzero and entire; each coefficient is bounded in absolute value by the corresponding nonnegative coefficient of an entire genus-zero function `h`; the nonzero zeros of `f`, counted with multiplicity, have summable reciprocals in absolute value. The conclusion is that `f` itself has genus zero.

The majorant gives `|f(z)|≤h(|z|)`. A finite-head/summable-tail estimate on the genus-zero product gives exponential type zero: for every `ε>0`, `h(r)≤C_ε exp(εr)`. Hadamard factorization then leaves only a possible factor `exp(az+b)` multiplying a genus-zero canonical product `g` with the zeros of `f`. If `a≠0`, rotate by `conj(a)/|a|`; the sign and conjugation matter. In a sector of half-width strictly between `π/3` and `π/2`, the exponential factor would force `g` to decay exponentially. The product of its three rotations by cube roots of unity decays on every direction: at least one rotated argument lies in the decay sector, while the other factors have arbitrarily small exponential growth. The entire product is bounded and tends to zero at infinity, contradicting Liouville and nonzeroness. Thus `a=0`.

The radial argument `h(|z|)`, multiplicities of zeros, rotation by the conjugate, and a sector wide enough to cover the plane after three rotations are all necessary details. The legacy proof and the public Lemmas 3.2–3.3 contain a valid argument with them. **Outcome: targeted proof check passed.**

## Public Hexagon 2611.01497v2

Title: *Lidskii’s trace formula in Grothendieck’s archive and the Fuglede–Kadison determinant*. Complete source read (local source lines 1–1088), including the bibliography, examples and priority qualifications. The source is dated 2 December 2026 in version 2. It credits GPT-6 Astra as author, Claude Opus 5.5 at effort max as checker, and Floris Alderliefste as contributor. These credits are source assertions; this reading is an additional targeted check, not human refereeing or formal verification.

### Theorem A and the trace identity

The trace-class determinant is entire. The exterior coefficients give absolute bounds and, after splitting an operator into a finite-rank part and an arbitrarily small trace-class tail, exponential type zero. Weyl inequalities give absolute summability of the eigenvalues with algebraic multiplicity. The determinant zero theorem identifies the zeros and their multiplicities. ARC-01 then removes an otherwise possible exponential factor. Differentiation at zero identifies the trace with the eigenvalue sum.

The arbitrary-Hilbert-space formulation reduces to the separable reducing subspace generated by the ranges of the trace-class operator and its adjoint. The complement contributes the identity to the determinant and zero to the trace. There is no need to assume the original Hilbert space separable.

### Theorem B: the semifinite spectral-log determinant

Let `J=M∩L¹(M,τ)` be the bounded trace ideal and let `A∈1+J`. Since

`|A|−1=(A* A−1)(|A|+1)^(−1)`,

we have `|A|−1∈J`. The positive part of `log|A|` is trace integrable, while the negative part may have infinite trace. Thus `Δτ(A)=exp τ(log|A|)` is well defined in `[0,∞)` with `exp(−∞)=0`.

The proof’s main analytic lemma concerns a positive `C` with `C−1∈J` and `ℓ(C)=τ(log C)`. For `δ>0`, normalized regularization uses `f_δ(s)=log((s+δ)/(1+δ))`, so the background identity has logarithm zero; an unnormalized `C+δI` would have infinite background trace in an infinite-trace algebra. The resolvent formula gives a trace-norm Lipschitz bound `δ^(−1)||C′−C||_1` for the regularized functional. The remaining one-sided error is at most `δ||C′−1||_1`. Letting first `C′→C` and then `δ→0` proves upper semicontinuity of `ℓ` for positive trace-class perturbations.

For the normalized path `(C+εD)/(1+ε)`, if `ℓ(D)>−∞`, operator concavity of the logarithm supplies the lower estimate `(ℓ(C)+εℓ(D))/(1+ε)`. Together with upper semicontinuity this gives the needed limit; the `−∞` case is included. This is the point at which the positive-log normalization must be retained.

The invertible multiplicativity input is read at Hochs–Kaad–Schemaitat (2018), Propositions 7.5–7.6. For arbitrary `A` and invertible `B`, regularize `|A|` by the normalized square root of `(A* A+εI)/(1+ε)` and apply the invertible law. The normalized lemma passes to the limit in the congruence `B* A* AB`. Adjoint invariance then reverses the order. The adjoint identity uses equality of the nonzero spectral parts under polar decomposition and equality of the finite kernel traces; for `A=I+K`, trace cyclicity identifies the trace of `A* A−I` with that of `AA*−I`.

When `Δ(B)=0`, positivity gives `B* A* AB≤||A||² B*B`. A finite spectral projection near zero detects the divergent negative logarithm of `B*B`; operator monotonicity of `log` transfers that divergence to the congruence. This proves zero-determinant propagation rather than treating `0` as a cancellable scalar. When both determinant values are nonzero, the normalized lemma handles the remaining regularization. The alternative spectral-floor proof in the paper is also consistent: a floor below 1 changes only a finite-trace small-spectrum projection, and both trace norm and operator norm converge.

**Outcome:** the stated full multiplicativity theorem checks. The version-2 attribution to earlier semifinite work is mathematically necessary: this is not a new multiplicativity theorem of 2026.

### Theorem C: the finite-rank/small-tail route

The theorem explicitly assumes continuous symmetric polarized coefficients with the factorial trace-norm bound, mixed-rank vanishing, the determinant zero theorem, and the Riesz multiplicity identification. In the trace-class setting these are the inputs established in the determinant theory, not additional properties of an arbitrary formal entire function.

Write `T=F+R`, with `F` finite rank and `||R||_1` as small as desired. Mixed coefficients with too many `F` inputs vanish; the remaining binomial sum is a polynomial times `exp(|z|||R||_1)`. A quasinilpotent operator therefore has a zero-free determinant of minimal exponential type. Its entire logarithm has real part bounded above by `ε|z|+log C_ε`; the Borel–Carathéodory/Schwarz estimate makes its derivative zero. Its determinant is constant and its trace vanishes.

For a general compact operator, take the closed span of all nonzero Riesz primary spaces. Finite primary blocks give an orthonormal triangularization on that span; its trace is the absolutely convergent eigenvalue sum. The induced quotient operator has no nonzero spectral value: a fixed nonzero primary block has already been removed, while the inverse on its complementary spectral space preserves the sum of all the other primary spaces and its closure. The quotient is quasinilpotent, so contributes trace zero. This argument does not assert that generalized eigenvectors span the whole Hilbert space.

**Outcome:** proof checked under the explicit determinant inputs, which hold in its application.

## Primary background readings and local corrections

### Simon (1977), pp. 244–261

Read the definitions, singular-value and exterior-power arguments, determinant construction, Theorem 4.1 and Corollary 4.3, the regularized-determinant estimates and the beginning of §6. The proof of Theorem 4.1 (pp. 257–258) directly verifies the genus-zero implication used above. Its zero-free logarithm is controlled after removing the zeros in a half-radius disk; the remaining tail tends to one because the reciprocal zeros are summable.

Equation (3.2), printed p. 253, was checked visually in the primary PDF. In its intermediate expression it repeats a sum over strictly increasing indices after multiplying by `1/k!`, and its last equality treats the elementary symmetric sum as the full k-th power sum. The corrected argument sums over ordered distinct k-tuples and then bounds that sum by the unrestricted sum. The valid conclusion is `|Tr(∧^k A)|≤||A||_1^k/k!`. For a rank-one nonzero operator and k=2, the elementary symmetric sum is zero while the unrestricted squared norm is positive, which makes the printed equality impossible. The final bound, and the subsequent determinant argument, remain correct. This correction was already identified by the public Hexagon paper; it is not a new claim of this book.

### Hochs–Kaad–Schemaitat (2018), mathematical pp. 193–205

Read the relative Banach-ideal K-theory, path Chern character, trace quotient, connectedness of the trace-ideal general linear group, determinant definition and proof of Propositions 7.5–7.6. Their ideal norm is operator norm plus trace norm. Their main determinant law is an invertible law; it should not be cited alone for the noninvertible extension.

A possible local path typo in Lemma 3.2 is not used as an unverified criticism: text extraction has a path ending at the inverse endpoint followed by a second inverse, where a loop requires the product without that inverse. This needs visual collation before it is promoted to a confirmed source correction. The relative K-theory conclusion and determinant construction have the standard repair available.

### Azamov (2008), pp. 18, 29–32, 54–65

This thesis supplies the earlier multiplicativity on all `1+J`, Proposition 1.7.19, including the nonfactor case. Page 18 explicitly equips bounded `J` with `||x||_1+||x||`. Consequently its claims of local analyticity and upper semicontinuity in the `L¹(N,τ)` topology are not claims of analyticity in the pure trace norm on the bounded intersection. The distinction matters in diffuse algebras.

Theorem 1.5.7, pp. 29–32, proves that kernels of `I−K` and `(I−K)*` are equivalent for trace-compact K by reduction to finite support and an invertible factor. This supplies the unitary extension in Lemma 1.7.7. It is stronger than merely equating scalar traces, which alone would not prove projection equivalence in an arbitrary nonfactor algebra.

The source contains several readily identifiable presentation slips, so its formulas should not be transcribed without checking. Lemma 1.7.8 uses an argument on `[0,2π]` to claim the logarithm of a unitary trace-class perturbation is trace class. One needs the branch in `[−π,π]` (with a consistent endpoint convention) to control the logarithm by `|U−I|`; phases approaching `2π` otherwise give a counterexample to that intermediate claim. Proposition 1.7.18(B) writes `A_δ=max(δ,A)` for an arbitrary nonselfadjoint A: this must be the spectral floor of `|A|`. The same paragraph omits `1+` in its ideal membership and later omits the limit in ε in its upper bounds. After these corrections, its spectral-floor/monotonicity/upper-semicontinuity proof gives the stated multiplicativity, and the independent normalized-log proof in Hexagon version 2 avoids these notational issues.

No book-level novelty is inferred from finding such local slips. The reliable statements, their precise topologies and their valid proof mechanisms are what the exposition should use.

## Editorial consequence

The determinant chapter should first distinguish finite-trace logarithmic determinants, decreasing-rearrangement profiles in infinite trace, and Fredholm determinants. The rank-one example `A=I−P/2`, `B=I+P` has decreasing rearrangement value 1 for A, value 2 for B, and product I; this refutes multiplicativity of that naive profile while the spectral-log determinant gives `1/2` and `2`. It should then develop exterior coefficients, minimal type, ARC-01 and Lidskii, followed by the separate semifinite spectral-log extension. Neither the recent formal RH result nor a positive-operator realization claim removes the need to check DET-05’s actual hypotheses in any arithmetic application.
