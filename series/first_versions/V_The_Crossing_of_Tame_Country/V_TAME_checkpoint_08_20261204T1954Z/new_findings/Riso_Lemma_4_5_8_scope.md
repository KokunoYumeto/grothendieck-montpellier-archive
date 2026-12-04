# The full-rank hypothesis in the riso transverse-fibre argument

## Source, reading and status

Bradley-Williams, D., & Halupczok, I. (2025). Riso-stratifications and a tree invariant. *Selecta Mathematica, 31*, Article 52. https://doi.org/10.1007/s00029-025-01040-x. The proof inspected here is the downloaded arXiv:2206.03438v2 text, Proposition 4.5.7 and Lemma 4.5.8, printed pp. 42–45. The whole proof passage was read as text; printed p. 42 was also inspected as a rendered image. PDF SHA-256: `f9a51fdfa4475dc5a3c489fc64e2b2bb473205b4d2624c14b6a3d7d920fbbcd5`.

**Status:** an explicit scope correction for a lemma used inside the proof. No novelty is claimed, and this is not a refutation of Proposition 4.5.7 or of the Whitney-stratification theorem. The book's applications all satisfy the needed full-rank hypothesis. Both the independent reader and the root author reread the operative proof; the exposition now states that hypothesis before making the transverse-fibre argument.

## The missing qualification

Work in the fields and languages fixed in the source's §4.1 and Convention 4.4.8. Let \(X\subseteq\mathbb A^n\) be an \(L_0\)-definable set of dimension \(d\), let \(x_0\in X(K_0)\), and put

\[
B=B_{<1}(x_0),\qquad \bar U=\operatorname{rtsp}_B(X(K)).
\]

Lemma 4.5.8 chooses a linear space \(W\subseteq K^n\) whose reduction complements \(\bar U\), and asserts that every transverse fibre \((z+W)\cap B\cap X(K)\) is a singleton. Its printed statement does not explicitly assume

\[
\dim\bar U=d.
\]

That equality is required by the proof's dimension argument. With \(r=\dim\bar U\), the transverse dimension is \(d-r\); it need not be zero when \(r<d\). For example, at the origin of the crossing \(xy=0\), the riso-triviality space on the infinitesimal two-dimensional ball is zero. Its leading directions are the two coordinate axes, whose union is invariant under no nonzero translation direction: a direction off the axes already moves the origin off their union, while a nonzero horizontal or vertical direction moves a point on the other axis off both. Taking \(W=K^2\), the proposed transverse fibre is the whole infinitesimal crossing, not a singleton. This is the same elementary node calculation developed in `sec:risostrata`, used here to make the scope issue concrete.

## Why the use in the book is valid

Under \(\dim\bar U=d\), the source's argument applies. Riso-triviality identifies the parallel transverse fibres, and the dimension formula makes them finite. One may choose the fibre through \(x_0\) and a coordinate transverse space, so that this fibre is definable over \(K_0\). The set of its distances from \(x_0\) is finite and base-definable. The source's property (P8), together with the ordering of the value group, forces these values into \(\{0,1\}\). Every such distance is strictly below one, hence zero. This fibre is therefore \(\{x_0\}\), and every parallel transverse fibre is a singleton.

Proposition 4.5.7(2) explicitly imposes the full-rank equality. For the stabilized stratum \(S_r\), Lemma 4.4.5 gives precisely \(\dim\operatorname{rtsp}_B(S_r)=r=\dim S_r\). Thus the uses in the manifold proof, the secant argument and the clopen-compatibility argument have the required hypothesis. The revised exposition explains the singleton-fibre step, the resulting graph, the leading-term difference estimate and its first-order transfer to strict differentiability, while keeping the deeper straightening lemmas as named source inputs.

This finding concerns the local statement and its explicit use. It supplies no claim about priority, undiscovered errata, or the validity of unrelated parts of the article.
