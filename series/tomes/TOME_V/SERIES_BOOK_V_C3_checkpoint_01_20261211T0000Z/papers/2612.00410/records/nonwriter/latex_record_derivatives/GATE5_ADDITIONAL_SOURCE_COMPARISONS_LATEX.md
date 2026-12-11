# Additional primary-source comparisons for the singular-fibre review

Reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro mode; `/root/archive_inventory`.

Status: post-exposure nonwriter source review. This note records new literature comparison work after the all-dimensional and low-dimensional derivations were frozen. It does not modify those freezes or claim an independent discovery. The assembled manuscript remains subject to a final exact-version and PDF review.

## 1. Farber–Schütz: the map from closed one-forms to circle maps

M. Farber and D. Schütz, *Closed 1-forms with at most one zero*, Topology **45** (2006), no. 3, 465–473, DOI <https://doi.org/10.1016/j.top.2005.06.006>.

Primary author version: <https://maths.dur.ac.uk/users/dirk.schuetz/d10.pdf>, dated 31 August 2004. Local analysis-only copy: `primary_review_images/farber_schutz_d10.pdf`; SHA-256 `815e3344e7f9b46452140144b0bc8e8f8df1eae4c6838514e46d428fbbbe5854`. All nine pages have actually been read. The journal metadata were additionally checked at the publisher's page <https://www.sciencedirect.com/science/article/pii/S0040938305000637> and the institutional author record <https://durham-repository.worktribe.com/output/1561648/closed-1-forms-with-at-most-one-zero>. The locators below refer to the author PDF actually read, not an uninspected pagination of the journal PDF.

Theorem 1 on author p. 1 gives a smooth closed one-form with at most one zero in each nonzero real cohomology class on a closed connected manifold. Its proof in sections 2–5 uses weak completeness and dense leaves, changes the primitives near the Morse zeros without introducing new zeros, places those zeros in one singular leaf, and then uses a tree collapse and Takens's smoothing construction. The last step and the surface case are on pp. 8–9. The rank-one, hence integral, case is explicitly referred to Farber's 2002 Theorem 2.1; the argument on pp. 8–9 is not presented there as a new proof of that rank-one case. Neither that 2002 paper nor Takens's original proof has been newly read for this comparison, and neither becomes an unacknowledged proof import into the present construction.

The exact relation to the one-value smooth map in the reviewed article is as follows. Write the circle as \(\mathbb R/\mathbb Z\), and let \(d\theta\) denote its normalized closed one-form with integral 1 around the positive circle. For the map

\[
f_{\rm sm}:S^n\times S^1\longrightarrow S^1
\]

put \(\omega=f_{\rm sm}^*(d\theta)\). Since \(d\theta\) is an isomorphism from each one-dimensional tangent space of the circle to \(\mathbb R\),

\[
Z(\omega)=\{x:Df_{\rm sm}(x)=0\}
=\operatorname{Crit}(f_{\rm sm}).
\]

The source identifications in the article agree with the original product outside the finitely many replacement blocks. Choose \(x_*\) outside all of their page collars. The unchanged circle \(\gamma(t)=(x_*,t)\), transported by the stated source identification when necessary, satisfies \(f_{\rm sm}\gamma(t)=t\). Consequently \(\int_\gamma\omega=1\), so \([\omega]\) is nonzero and integral.

Conversely, for a smooth closed one-form with integral periods and a fixed point \(x_0\), the formula

\[
g_\omega(x)=\left[\int_{x_0}^{x}\omega\right]\in\mathbb R/\mathbb Z
\]

is independent of the piecewise smooth path modulo integers. Local primitives prove that it is smooth and \(g_\omega^*(d\theta)=\omega\). For the specific pullback above, lift \(f_{\rm sm}\) along each such path to a real-valued path starting at a lift of \(f_{\rm sm}(x_0)\). The integral of its derivative is the difference of its endpoints, yielding the exact identity

\[
g_\omega(x)=f_{\rm sm}(x)-f_{\rm sm}(x_0)\quad\text{in }\mathbb R/\mathbb Z.
\]

Thus the one-zero count belongs to the scope of Farber–Schütz's theorem under the displayed translation. The explicit maps from the standard smooth and PL products to the finite quotient, their fibre identifications, the punctured local fundamental groups, and the four strong-regularity estimates are the additional conclusions checked in the current manuscript. This comparison makes no claim that a new existence theorem for a single zero of a closed one-form has been discovered.

## 2. Funar–Pintea–Zhang: actual fibre maps in Proposition 4.1

L. Funar, C. Pintea, and P. Zhang, *Examples of smooth maps with finitely many critical points in dimensions (4,3), (8,5) and (16,9)*, Proceedings of the American Mathematical Society **138** (2010), no. 1, 355–365, DOI <https://doi.org/10.1090/S0002-9939-09-10028-X>.

Primary publisher offprint on the author's site: <https://www-fourier.univ-grenoble-alpes.fr/~funar/2010pams.pdf>. Local analysis-only copy: `primary_review_images/funar_pintea_zhang2010.pdf`; SHA-256 `d0c35c8ead52ecbe799625bd335587cfae4cd6b2aca2727879e18beceef3b05b`. The introduction and statement context on pp. 355–356, the complete Proposition 4.1 and its proof on p. 363, and the adjacent continuation and bibliography on pp. 364–365 have been read. Additional excerpts from pp. 361–362 were inspected for context; no complete-paper read is claimed.

The paper's introduction fixes compact manifolds with dimensions \(m\ge n\ge2\). Proposition 4.1 constructs at most one critical point by composing a smooth homeomorphism with a smooth bundle projection. The argument cites Huebsch–Morse for that smooth homeomorphism; no new read of Huebsch–Morse is claimed here. The explicit relationship relevant to fibre topology can be checked directly without extending the proposition outside its printed scope.

Write their two maps as

\[
h:\Sigma^m\mathbin{\#}N^\#\longrightarrow N^\#,
\qquad q:N^\#\longrightarrow N,
\qquad f=q\circ h.
\]

The first map is their smooth homeomorphism. For each \(b\in N\), its restriction

\[
h_b:f^{-1}(b)\longrightarrow q^{-1}(b),\qquad h_b(x)=h(x)
\]

has inverse \(h^{-1}|_{q^{-1}(b)}\). Both are continuous because they are restrictions of the displayed homeomorphisms, and \(qh(x)=b\) is exactly the condition determining their domains. If \(\theta:q^{-1}(U)\longrightarrow F\times U\) is a bundle chart with \(\operatorname{pr}_U\theta=q\), then

\[
\Theta=\theta\circ h:f^{-1}(U)\longrightarrow F\times U,
\qquad
\Theta^{-1}=h^{-1}\circ\theta^{-1}
\]

are mutually inverse homeomorphisms over \(U\). These formulas prove the fibre and local-product relationship for that construction. They do not assert that every isolated-critical-point construction has this form.

For the singular fibre \(Y\) in the current manuscript, the already checked nested-cone neighbourhoods have nontrivial fundamental group with isomorphisms as transition maps. An identification \(h_b:Y\longrightarrow S^n\) would carry those neighbourhoods to a cofinal system of neighbourhoods of a sphere point. Factoring a sufficiently small cone inclusion through a punctured Euclidean ball would then factor its nontrivial isomorphism on fundamental groups through the trivial group (\(n\ge4\)), which is impossible. This is the specific obstruction to identifying the current fibre with the sphere fibre by an \(h_b\) of the preceding form. No broader categorical separation is asserted.

## 3. Other search leads, with access limits

The external search also located Gaël Meigniez's 2002 paper *Submersions, fibrations and bundles* and Steve Ferry's 1991 *Hurewicz fibrations and the Hilbert cube*. The AMS primary PDF endpoints returned access errors in both the browser retrieval and the local download attempt. Guessed older author endpoints for Meigniez were unavailable. These unsuccessful attempts do not constitute a read of those two original proofs.

The complete one-page primary Meigniez abstract *The nature of fibrations and of bundles*, <https://im0.p.lodz.pl/konferencje/bedlewo2005/abstrakty/Meigniez.pdf>, was read. It states a submersion example with a Whitehead-manifold fibre and other fibres \(\mathbb R^3\), and distinguishes several sufficient conditions for being a bundle. It explicitly uses a fibration convention for polytopes. This is a source lead, not a replacement for the unaccessed 2002 proof or a new Hurewicz import.

The primary page at <https://www.persee.fr/doc/cras_0764-4442_1995_num_321_10_26401> supplied the complete printed first page, 1363, of Meigniez's 1995 note *Submersions et fibrations localement triviales* (C. R. Acad. Sci. Paris 321,1363–1365). Its Serre-fibration statements were read at that scope only. Pages 1364–1365 were not newly read in this review. The bibliographic discovery also used the MathOverflow discussion <https://mathoverflow.net/questions/331194/examples-of-smooth-hurewicz-fibrations-which-are-not-smooth-fiber-bundles>; that discussion is not used as a primary proof source.

The nearest construction already in the article remains Husch's arc quotient, related there by the explicit quotient factor \(R:E_\alpha\longrightarrow E_W\) over the circle. The inherited exact Husch1976 access receipt is preserved separately, and no fresh copy of that source is claimed. The current full Husch1978 read and current Funar section2.1–2.3 read are recorded in `PRIMARY_SOURCE_REVIEW_PROGRESS.json`.

Search establishes these named comparisons and the recorded access limits. It does not establish absence of all further related literature. The gate5 assessment must therefore concern the exact attribution, formulas and distance statements supported by these reads, rather than an unrestricted priority claim.

## 4. Packaging

The two primary PDFs and all human source images are analysis-only. They stay under `primary_review_images/` and must be excluded from delivered archives. This authored note, the URLs, exact hashes, and access locators are the material to preserve in the review record.
