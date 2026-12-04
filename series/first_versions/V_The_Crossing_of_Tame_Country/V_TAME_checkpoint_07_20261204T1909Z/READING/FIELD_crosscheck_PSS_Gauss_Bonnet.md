# Pinheiro–Sampaio–da Silva: the current Gauss–Bonnet comparison

## Decision, version, and reading scope

**Usable, with its precise two-dimensional and Euclidean hypotheses retained.** This is a direct current comparison for the Euler discussion: a finite topological invariant is recovered from the integral of curvature together with quantitative contributions at isolated singular points and at infinity. It does not supply a formula for arbitrary stratified spaces, arbitrary metrics, or arbitrary real closed fields.

Pinheiro, L. H., Sampaio, J. E., & da Silva, E. C. (2026, November 18). *Gauss–Bonnet theorem for o-minimal surfaces with isolated singularities* (Version 1) [Preprint]. arXiv:2611.24879v1. https://arxiv.org/abs/2611.24879

The official arXiv PDF was downloaded from https://arxiv.org/pdf/2611.24879. Its cover identifies the three authors, identifier, version, and 18 November 2026 date. It has **24 pages**, **396,310 bytes**, SHA-256 **`4cd086fbbebf7d056812f17783f57449ac3e4df168fa12867b07895d45f47200`**. Local source: `external_sources/classical_forms/PinheiroSampaioSilva2026.pdf`; extraction: the matching `.txt`, 1,201 lines. Every page was read in five bounded, nontruncated batches, including the complete theorem, its full proof chain, examples, corollary proofs, acknowledgment, and references. Printed pages 3, 13, 20, and 21 were additionally inspected as images to confirm hypotheses, closure marks, and boundary signs.

The live official landing retrieval failed, but the official PDF and indexed primary arXiv record were available. The indexed submission time is 18 November 2026, 18:27:15 UTC. This check establishes a current preprint, **not journal refereeing**. The acknowledgment on p. 22 reports use of Claude, Gemini, and ChatGPT for arguments, references, drafting, and revision, and reports independent verification by the human authors. That is the paper’s provenance statement; this reading does not independently audit that production history. The primary evidence is the mathematical text read here.

## Exact theorem and conventions

**Theorem 1.2, p. 3**, concerns a subset (X\subset\mathbb R^n) that is closed in the Euclidean topology, definable in one fixed o-minimal expansion of the real field, and pure of dimension two. Its (C^2)-singular set is finite:

\[
\operatorname{Sing}_2(X)=\{p_1,\ldots,p_s\},\qquad s\ge0.
\]

Here a point is (C^k)-regular if some ambient neighbourhood cuts out a (C^k) submanifold; Definition 2.3, p. 7, allows regular pieces of different dimensions in the definition itself. Purity therefore matters: it requires dimension two at every (C^1)-regular point and excludes isolated zero-dimensional components. The regular locus (M=\operatorname{Reg}_2(X)) carries the metric induced from Euclidean space. Gaussian curvature is defined by the second fundamental form; this also makes sense continuously for a (C^2) embedding whose induced metric is only (C^1). No orientability assumption appears.

The densities are normalized by the area of a Euclidean disc (Definition 2.4, p. 8):

\[
\theta(X,p)=\lim_{r\downarrow0}\frac{\mathcal H^2(X\cap B_r(p))}{\pi r^2},
\qquad
\theta(X,\infty)=\lim_{R\to\infty}\frac{\mathcal H^2(X\cap B_R)}{\pi R^2}.
\]

The theorem establishes that the homology is finitely generated, that (K\in L^1(M)), and that these density limits exist. Its formula is

\[
\boxed{\displaystyle
\chi(X)=\frac1{2\pi}\int_M K\,dA
       +\sum_{i=1}^{s}\bigl(1-\theta(X,p_i)\bigr)
       +\theta(X,\infty).}
\]

The Euler characteristic is that of **ordinary singular homology**, as specified immediately before the theorem. For this class of closed surfaces it also equals the o-minimal Euler characteristic: the outer ends are products with circles and contribute zero, while a sufficiently large compact core has both Euler characteristics equal. This agreement is proved using the special geometry of these ends (Remark 1.4(4), p. 4); it should not be advertised as equality of the two Euler conventions for arbitrary noncompact definable sets. If (X) is bounded, its density at infinity is zero.

## Proof chain and checks

### 1. Absolute integrability of curvature

**Proposition 3.2, pp. 10–12**, works more generally with the two-dimensional components of the regular locus of a definable set. In codimension (q=n-2\ge1), average the determinant of the shape operator over the unit normal sphere. The elementary quadratic average in **Lemma 3.1, p. 10**, gives

\[
\int_{S(N_xM)}\det A_\nu\,d\sigma_x(\nu)
 =\frac{s_{q-1}}q K(x).
\]

Consequently (|K(x)|) is bounded by the same positive constant times the average of (|\det A_\nu|). In a local orthonormal normal frame, the generalized Gauss map sends ((x,t)) to the corresponding unit normal. Its differential is block triangular with tangent block (-A_\nu), so its Jacobian is (|\det A_\nu|). The area formula, applied over a countable Borel partition of frame charts, converts the integrated average into the integral over directions of the number of critical points of height functions.

The normal incidence manifold has dimension (n-1). The directions with positive-dimensional critical-point fibres form a definable set of dimension at most (n-2), hence have spherical measure zero. Off that set the fibres are finite, and o-minimal uniform finiteness bounds their cardinalities by one integer (N_0). The sphere-volume identity then yields

\[
\int_M|K|\,dA\le2\pi N_0.
\]

The argument checks both noncompactness and arbitrary codimension; it does not assume finite area of all of (M). The case (n=2) is separately immediate because (K=0). The area formula is a named classical input (Federer), not a newly proved result in this reading.

### 2. Uniform radial transversality and link products

**Lemma 4.1, pp. 12–13**, proves that the norm of the tangential gradient of the distance function tends to one near a point of the closure of a positive-dimensional definable manifold, and also at infinity. A contrary definable set admits a definable curve parametrized by its radial distance. Eventual differentiability/monotonicity and l’Hôpital’s rule identify the limits of its normalized position and tangent vectors, contradicting a fixed angle away from tangency. The limit is uniform in the sense required for the supremum along each compact link.

**Setting 4.2 and Lemma 4.3, pp. 13–15**, retain closedness of (X). Near an isolated singular point, or outside a large ball, radial level sets are nonempty compact (C^2) curves, hence finite unions of circles. The radial vector field

\[
V=\frac{\nabla\rho}{|\nabla\rho|^2}
\]

has radial derivative one. Its flow exists across every finite subannulus because the trajectory remains in a compact subset of the regular locus. It gives a (C^1) product parametrization of the end. At a finite singular point, extending this product by its limiting point gives an open cone on the link and hence a contractible neighbourhood. The proof does not need to claim the ODE flow is definable.

This is the topological reason each deleted singular neighbourhood contributes one to Euler characteristic, whereas each cylindrical end and overlap contributes zero. Closedness is used to make links and finite annuli compact; purity ensures that each listed singular point is approached by the two-dimensional locus.

### 3. The bound that controls the moving boundary

**Lemma 4.4, pp. 15–16**, proves a uniform bound on the total absolute curvature of all sufficiently small or sufficiently large links. Its argument is useful because link length and curvature integrals need not themselves be definable functions in the original structure.

The tangent-line projection along the links is definable and (C^1), so the link curvature vector is continuous and definable. For each coordinate, uniform finiteness bounds the number of connected arcs on which that coordinate of curvature is nonzero. Its sign is constant on each such arc, and the integral of its absolute value is a change in one coordinate of the unit tangent, at most two. Summing over coordinates gives a uniform bound (C). In the local case, cutting a link into arcs whose tangent turns by at most (\pi/3), then using the link’s diameter at most (2r), also gives 

\[
\ell(r)=\mathcal H^1(L_r)\le C_1r.
\]

**Lemma 4.5, pp. 16–17**, establishes three identities. Set (u=\nabla\rho/|\nabla\rho|) and (I(t)=\int_{L_t}k_g^u\,ds), with (u) pointing toward increasing radius. First variation and the uniform curvature bound give

\[
|\ell'(t)+I(t)|\le C\delta(t),
\quad
\delta(t)=\sup_{L_t}\bigl(|\nabla\rho|^{-1}-1\bigr)\longrightarrow0.
\]

Coarea, derived directly from the flow parametrization and the area formula, expresses annular area as 

\[
\mathcal H^2(U_{(a,b)})
=\int_a^b\int_{L_t}|\nabla\rho|^{-1}\,ds\,dt.
\]

Finally, Gauss–Bonnet on a finite union of annuli gives

\[
I(b)-I(a)=\int_{U_{(a,b)}}K\,dA.
\]

The signs were checked: the inward conormal of the annulus is (u) on its inner boundary and (-u) on its outer boundary. The compact (C^2) Gauss–Bonnet statement is **Theorem 2.5, p. 9**; the paper explains reduction to smooth embeddings by (C^2) approximation, and handles nonorientability with the orientation double cover.

### 4. Recovering densities from boundary curvature

Because (K) is absolutely integrable, the annular identity makes (I(t)) Cauchy at either end. First variation then makes (\ell'(t)) converge. Locally the linear link-length bound ensures (\ell(t)\to0), so (\ell(t)/t) has the same limit as (\ell'(t)). At infinity the same conclusion follows by integrating from a fixed radius. Coarea and (\delta(t)\to0) turn this length asymptotic into an area asymptotic.

The resulting statements are **Proposition 4.6, pp. 17–18**, at a finite singular point, and **Proposition 4.8, pp. 18–19**, at infinity:

\[
\lim_{r\downarrow0}\int_{L_r}k_g^u\,ds=-2\pi\theta(X,p),
\qquad
\lim_{R\to\infty}\int_{L_R}k_g^{-u}\,ds=2\pi\theta(X,\infty).
\]

Their stronger finite-radius identities are

\[
\int_{L_r}k_g^u\,ds
=-2\pi\theta(X,p)+\int_{X\cap B_r(p)}K\,dA,
\]

\[
\int_{L_R}k_g^{-u}\,ds
=2\pi\Theta_\infty+\int_{X\setminus\overline B_R}K\,dA.
\]

Proposition 4.8(c) identifies (\Theta_\infty) with the area density only if the area inside one sufficiently large ball is finite. The main proof supplies this condition using the local (O(r^2)) area bounds at the finitely many singularities and the compact smooth remainder. Omitting that condition from the standalone proposition would overstate what was read.

### 5. Compact-core topology and the global formula

**Section 5, pp. 19–21**, removes disjoint small balls about the singular points and truncates at a sufficiently large sphere. The remainder (X_{r,R}) is a compact (C^2) surface with boundary. An explicit open cover of (X) consists of a slightly thickened core and the singular cones plus outer ends. Their intersection is a finite union of cylinders. Mayer–Vietoris, together with finite triangulation of the compact definable core, proves finite generation and

\[
\chi(X)=\chi(X_{r,R})+s.
\]

Apply Theorem 2.5 to this core. At an inner boundary its inward conormal points **away** from the deleted singularity; at the outer boundary it points **toward** the origin. Substituting the two finite-radius identities above restores exactly the curvature integrals removed from the core. This produces the stated formula without a final interchange of uncontrolled limits. **Remark 5.1, p. 21**, explicitly records that the compact-core identity is already exact for all sufficiently chosen radii.

No decisive gap was found in this chain. The proof uses standard external inputs—o-minimal choice/dimension/uniform finiteness and triangulation, the area formula, ordinary ODE existence/continuation, compact smooth Gauss–Bonnet with approximation, and Mayer–Vietoris—which were identified here but not all independently reread from their original books. This is a complete reading and check of the paper’s argument, not a foundational reproof of every imported theorem.

## Worked example: the cuspidal horn

Example 1.3(7), p. 4, lists the semialgebraic surface

\[
X=\{(x,y,z)\in\mathbb R^3:x^2+y^2=z^6,\ z\ge0\}.
\]

The following calculation independently supplies its values. For (z>0), parametrize by

\[
F(z,\phi)=(z^3\cos\phi,z^3\sin\phi,z).
\]

The first fundamental form and area element are

\[
ds^2=(1+9z^4)\,dz^2+z^6\,d\phi^2,
\qquad
dA=z^3\sqrt{1+9z^4}\,dz\,d\phi.
\]

For a surface of revolution with radius (f(z)=z^3), the Gaussian curvature is

\[
K=-\frac{f''}{f(1+f'^2)^2}
 =-\frac6{z^2(1+9z^4)^2}.
\]

Hence

\[
\int_XK\,dA
=-2\pi\int_0^\infty\frac{6z}{(1+9z^4)^{3/2}}\,dz
=-2\pi\left[\frac{3z^2}{\sqrt{1+9z^4}}\right]_{0}^{\infty}
=-2\pi.
\]

For an ambient ball of radius (r), let (Z(r)\ge0) solve (Z(r)^2+Z(r)^6=r^2). Its enclosed area is

\[
A(r)=2\pi\int_0^{Z(r)}z^3\sqrt{1+9z^4}\,dz.
\]

As (r\downarrow0), (Z(r)\sim r) and (A(r)\sim(\pi/2)r^4), so (\theta(X,0)=0). As (r\to\infty), (Z(r)^6\sim r^2) and (A(r)\sim\pi Z(r)^6), so (\theta(X,\infty)=1). The vertex is the sole (C^2)-singularity. The whole surface is contractible, so (\chi(X)=1), and the theorem becomes

\[
1=(-1)+(1-0)+1.
\]

This example shows separately the curvature term, the singular-point correction, and the contribution from infinity. The negative curvature diverges pointwise near the vertex but remains absolutely integrable against the vanishing area element. It is a stronger explanatory example than merely cancelling equal cone densities.

## Corollaries and scope cautions

**Corollary 1.5, pp. 4–5, proof pp. 21–22**, adds minimality of the regular locus. The Gauss equation gives (K=-\tfrac12|\mathrm{II}|^2\le0), so deleting the integral yields an upper bound for (\chi(X)). Equality forces the second fundamental form to vanish. Each regular component is then an open subset of an affine plane; closedness of (X) and finiteness of the singular set fill in the finitely missing points, making (X) a finite union of affine two-planes. The theorem’s finite-singularity hypothesis still applies; arbitrary arrangements with one-dimensional intersection loci are not included.

**Corollary 1.6, p. 5, proof p. 22**, specializes to pure complex algebraic curves. Its use of (\theta(X,p)=m(X,p)) and (\theta(X,\infty)=\deg X) imports classical density/multiplicity and degree facts (Thie; Stoll and the cited density-at-infinity work). The resulting formula is

\[
\chi(X)=\frac1{2\pi}\int_XK\,dA
       -\sum_i\bigl(m(X,p_i)-1\bigr)+\deg X.
\]

Complex curves are minimal, and equality in the resulting upper bound is characterized by unions of distinct complex affine lines. These density identifications were read as imports, not independently rechecked from those original sources; the general surface theorem and the horn example do not depend on them.

Two counterexamples in **Remark 1.4(1), p. 4**, explain the exact scope. The open unit disc has (K=0), no singularity and zero density at infinity, but ordinary Euler characteristic one; thus closedness cannot be dropped. A plane together with an isolated point has Euler characteristic two and the same curvature/density data as a plane under the paper’s singular-set convention; thus purity cannot be dropped.

One minor wording issue should not be repeated: Example 1.3(8), p. 4, describes a zero-density cusp’s correction (1) as what a smooth point would contribute. Under the theorem’s own convention a smooth point has density one and correction zero (also stated in Remark 1.4(3)); the numerical cusp correction is correct, but that phrase is misleading. It does not enter the proof or the worked horn computation.

## Placement and ownership

Recommended placement is one bounded current-literature comparison in the Euler chapter, after the two Euler conventions and finite additivity have been made explicit. It should include Theorem 1.2 with its actual hypotheses, explain the compact core plus boundary-curvature mechanism, and compute the horn or upper-cone example. The comparison may connect the book’s topological decomposition to local and asymptotic metric data, but should not imply that this paper solves the general workshop/support questions.

This reader has read the complete source and can author that comparison after the first-section gate. The source-writing ownership requirement should be respected if another writer takes it over. No further literature discovery was initiated beyond retrieval of this specifically assigned lead.
