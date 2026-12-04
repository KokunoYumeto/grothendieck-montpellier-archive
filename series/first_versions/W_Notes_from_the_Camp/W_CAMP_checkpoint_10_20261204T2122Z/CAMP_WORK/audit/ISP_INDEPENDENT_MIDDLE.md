# Independent audit of the invariant-subspace contribution

**Auditor:** `/root/read_middle`, GPT-6 Astra Pro, inherited reasoning setting. **Date:** 4 December 2026. **Outcome:** the explanatory proof and its statement check in the scopes below. This is the nonauthor audit of `subsec:invariant-subspace-2026` in `03_functional_ideals.tex`, not an assertion that this auditor has checked every other subsection of that chapter.

## Reading and source comparison

The entire 22,064-byte primary `Anthropic_2026_ISP_paper.tex` was independently read, including both lemmas, the complete construction and contradiction, formalization differences, credits, and bibliography. Its SHA-256 is `68309d3639d304c17cf2cd2f089fad299250f39ec47640c0ddeaa39bf6c626c1`. The full book contribution was read and checked against it. Raw pages 1/019 and 1/027 were reread with their supplied English counterparts to check the limited bridge from trace/compact-ideal hypotheses to unrestricted bounded operators. No invariant-subspace theorem is attributed to those manuscript leaves.

The primary Hexagon record for 2612.00240v1 was opened on the audit date and confirms the 2 December posting, the complex Hilbert-space theorem, and the Lean/Mathlib versions. The current public `Statement.lean`, `Solution.lean`, `Minimal/Main.lean`, `README.md`, and `DEVIATIONS.md` were all read. The statement defines L2 as complex square-summable sequences, quantifies over complex linear submodules, requires topological closedness and T-invariance, and permits only bottom and top. Solution maps that proposition to the actual development; Main assembles the proved tower, embedding, limit and no-invariant-subspace implications. These files were inspected, not compiled here. The underlying full Lean dependency graph and independent checker logs were not replayed. The book appropriately attributes those reported public checks instead of claiming a local build.

## Finite algebra

A cyclic nilpotent block has a basis e,t e,...,t^(d−1)e. Writing v=t^k p(t)e with p(0) nonzero and inverting p(t) by a finite geometric series proves C[t]v=ran(t^k). The three-dimensional example in the book is correct. The weighted coefficient bound is a norm on the finite-dimensional ideal t²C[t], with the zero-dimensional cases harmless. Telescoping powers proves all three Lipschitz bounds, including the factor2 for evaluation of z²p_A.

For the multiplier lemma, choose nu≥d tau^(−d). The truncated series g for (1−z²)^(−1/nu) has constant term1 and other coefficients bounded by1/nu. A reciprocal root larger than tau would give 1≤sum|c_m||lambda|^(−m)<d tau^(−d)/nu≤1. Repeating the roots and adding endpoints ±1 yields the required product congruence and enough zero multipliers for D≥2d+1. The source's construction works also when g=1, by padding with zeros.

The commuting operators x and y satisfy the triangular flag-factor identity product(y−u_i x)=0. Its expansion, the multiplier congruence and x^d=0 give y^D=0. The dD vectors x^i y^j[e]_0 span every slot by the triangular shift argument and hence form a basis. Defining R only after this basis and then choosing epsilon makes the norm estimate noncircular. The single chain for S=x+epsilon R gives S^(dD)=0 and S^d=epsilon y.

Reach uses ran(S^(d²)) having zero first slot and the last slot lying in ker(S^(d²))=ran(S^(Q−d²)). Since Q−d²≥d²+d, the orbit S²C[S]v contains that last slot whenever v has a nonzero first slot. Choosing its image to be the last component of w gives a positive pairing. Compactness of the explicitly bounded pair set makes the minimum positive.

Split uses Z²±xZ=2x²E_±, ||y−Z||≤2tau, ||y²−Z²||≤6tau and ||Sy−xZ||≤3tau. The resulting endpoint polynomial error is at most11Ltau, safely bounded by beta=12Ltau. Division by1+beta gives the claimed24Ltau error while preserving the operator unit ball. Membership in S²C[S] follows from S^d=epsilon y, including d=1.

## Infinite argument

The order of choices is valid: L_n and earlier reach constants are known before tau_(n+1), while each new reach constant is allowed to be arbitrarily small. The schedule bounds every later splitting-error tail by mu_n/4. Equal endpoint embeddings are isometries; repeating an operator on all slots is a compatible isometric unital extension. Their norm-Cauchy sequence produces a contraction. These are infinite amplifications, not finite-rank zero extensions, so no compactness conclusion follows.

For a fixed pair of unit vectors in a hypothetical invariant subspace and its orthogonal complement, choose one early approximation within1/8. Averaging the squared endpoint-branch deviations gives at most1/64. At most one quarter of branches fail each1/4 threshold, leaving at least half good for both vectors. Their endpoint norms exceed1/2 because7/8−sqrt(2)/4>1/2. Reach therefore gives an average pairing at least mu_n/2.

Splitting incurs the sum of stage errors, rather than a factor exponential in the number of branches: the norm of the endpoint direct sum is the maximum of its two norms, and each binary average is exactly that endpoint operator. Evaluation of the final polynomial at the limit costs at most4L_N tau_(N+1), bounded by gamma_(N+1). The two projection errors tend to zero independently of that polynomial because its amplified finite-stage representative has norm at most1. Thus the positive lower bound mu_n/4−delta_N contradicts invariance. The formal route's2delta_N bound is equally sufficient.

## Repairs made and rechecked

The book now states the extension-lemma hypothesis ||t||+tau≤1 and the exact Reach norm thresholds. The ambiguous description 'high fractional power' was replaced by the explicit large-denominator binomial construction and reciprocal-root estimate. The Reach explanation now says that the span of powers S^jv, j≥2, contains the last slot, avoiding any implication that one power maps a single vector onto a whole subspace. The mathematical conclusion and public-checking qualification were retained.

The relevant LITERATURE and FIELD rows pass with these local precision repairs. No independent anchored RESULTS row is attached to this current-source contribution; no new manuscript result was invented to create one.
