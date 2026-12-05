# CT9 source attribution and scope audit

5 December 2026. Worker: TOME_II_A / sources, GPT-6 Astra (OpenAI), ChatGPT Pro mode; inherited effort setting not exposed. The CT9 statements were read from `BLIND_STATEMENTS_FIRST.md`. This worker did not read the supplied Cartier chapter or its proof audits before producing `BOUNDARY_BLIND_SOURCES.md`. The present record is subsequent source attribution, not an additional independent mathematical check.

## Disposition by statement

| Statement | Exact opened antecedent | What should be credited, and what remains specific to this edition |
|---|---|---|
| CT9-1, the quotient pairing | Raynaud 1982, §4.1, printed p.118; Tong 2010, Proposition 1.2.1.1, printed p.526 | The Cartier pairing and its perfection are established. The arbitrary commutative F_p-algebra presentation and the precise anti-diagonal coefficient calculation are an explicit scope and normalization check. The replacement of the manuscript's wrong exponent and its incorrect identity of forms is an editorial mathematical correction, not a newly invented pairing. |
| CT9-2, Pfaffian normalization | The ordinary Pfaffian identity and its exterior-power interpretation; opened Elkies's *Symplectic spaces*, final four paragraphs | The Pfaffian construction is standard. No source was found in the bounded search that prints the precise scalar c_p=(-1)^r r! in the supplied basis and target trivialization. Its calculation should be given as a normalization calculation for the known pairing. Search failure does not establish novelty. |
| CT9-3, characteristic-two theta line | Raynaud 1982, §4.1, printed p.118; Tong 2010, §1.2.2, printed p.527 | The canonical square root on the Frobenius twist is classical. Retaining the twist over an imperfect field is necessary. The supplied conic is an explicit test of that distinction; the generic norm-form construction is classical. |
| CT9-4, quantifier over imperfect fields | Stacks, Lemma 33.25.6, Tag 056U, statement and proof | Smooth nonempty schemes over a separably closed field have rational points. Thus imperfection alone does not force the existence of a pointless smooth conic. The field F_2(t)^sep supplies a standard counterexample to the manuscript's universal quantifier. |
| CT9-5, the two filtrations and ranks | Cartier's Proposition 9 in Serre 1958, §10, printed p.40; Oda 1969, Definitions 5.3 and 5.6, Propositions 5.4 and 5.7, printed pp.120–124; Katz 1970, Theorems 7.2 and 7.4, printed pp.200 and 203 | Cartier–Frobenius duality, the de Rham operators and the conjugate spectral sequence are established. The manuscript's conflation of full de Rham Frobenius with coherent-cohomology Frobenius is a correction. The relative version needs the stated cohomology/base-change hypotheses and the separately verified diagram; the perfect-field statements alone must not silently certify every family assertion. |

The statements above have prior mathematical substance even when an exact correction of the supplied manuscript has not been located in print. The book can identify a correction as made in this project without describing its classical ingredients as new theorems.

## Opened sources and precise scope

### Raynaud: exact pairing and theta characteristic

Michel Raynaud, *Sections des fibrés vectoriels sur une courbe*, Bulletin de la Société Mathématique de France **110** (1982), 103–125, DOI [10.24033/bsmf.1955](https://doi.org/10.24033/bsmf.1955). [Original PDF](https://www.numdam.org/article/BSMF_1982__110__103_0.pdf).

The standing curve is proper, smooth and connected over an algebraically closed field (printed p.103). Section 4.1, printed p.118, uses the relative Frobenius X→X_1, writes both exact sequences defining the locally exact differentials B, constructs the quotient of (f,g)↦C(f dg), and states its canonical self-duality. It explicitly obtains a canonical square root of the canonical sheaf on X_1 when p=2. The source says antisymmetric; it does not assert that a nonzero rank-one form in characteristic two is alternating. It also explicitly invokes perfection of the field to identify the projection X_1→X as a scheme isomorphism. These exact locators directly cover the classical core of CT9-1 and CT9-3.

SHA-256 of fetched PDF: `8bc367e65d410bba08ef19eac7effe91de8227d6cb92cd6ce30caf5172cfff32`.

### Tong: relative version and a wording qualification

Jilong Tong, *Diviseur thêta et formes différentielles*, Mathematische Zeitschrift **264** (2010), 521–569, DOI [10.1007/s00209-009-0478-y](https://doi.org/10.1007/s00209-009-0478-y). [Author's published PDF](https://www.math.u-bordeaux.fr/~jtong/Recherche/Theta.pdf); [arXiv:0712.2046v2](https://arxiv.org/pdf/0712.2046), dated 4 May 2010.

The published §1.2 standing hypotheses on p.526 allow every positive characteristic and a locally Noetherian base, with proper smooth geometrically connected curves of genus at least one. Proposition 1.2.1.1 on that page credits Raynaud §4.1 for nondegeneracy. Section 1.2.2, p.527, explicitly applies it in characteristic two. The preprint has corresponding material on pp.5–6. Initial conventions, these section assumptions and the document's occurrences of odd-characteristic restrictions were checked; no restriction to odd p applies here.

Both versions call the pairing “alternée”. In characteristic two that adjective is incorrect in its usual mathematical sense: locally, for a p-basis x, C(x dx)=dx' is nonzero. The self-duality and theta-line conclusion remain valid. Record this as a narrowly located wording qualification, not a claim that the paper's main theorems fail. A bounded search found no separate erratum; this is not a claim that none exists.

Published PDF SHA-256: `7802ca477e891ff420a05a60a1c2c68cfb9da60a543009362955511d70f95b3e`. Preprint SHA-256: `ef9c527e6fe74fe8d884487a5068ace036b2bd6dcadefa9aa1421ddcd64b3f7c`.

### Pfaffian scalar: a calculation, not a new construction

[Noam Elkies, *Symplectic spaces*, Math 55a notes](https://people.math.harvard.edu/~elkies/M55a.99/pfaff.html), final paragraphs, was opened through the web service. It describes the determinant as the square of the Pfaffian and the exterior-algebra interpretation q^r/r!. The byte fetch returned HTTP 403; no local hash is asserted. Only the odd-characteristic use is needed here.

For the independently checked matrix A_ij=j·δ_(i+j,p), the only nonzero matching in its Pfaffian pairs i with p−i, 1≤i≤r. The order (1,p−1,2,p−2,…,r,r+1) has r(r−1) inversions, an even number. Therefore the Pfaffian is ∏_(i=1)^r(p−i)=(-1)^r r!, rather than an unspecified sign. Wilson's theorem gives (r!)²=(-1)^(r+1) in F_p, so the determinant is Δ=(-1)^((p+1)/2). Since r<p, division by r! is valid over every F_p-algebra. These are elementary consequences of the standard Pfaffian construction and the chosen basis. The determinant-line identification and changes of p-basis must use the target-line convention from CT9-2; this source note does not replace that verification.

### The imperfect conic and the separably closed field

[John Voight, *Quaternion Algebras*, GTM 288 (2021), Chapter 6](https://link.springer.com/chapter/10.1007/978-3-030-56694-4_6), Definition 6.2.1 and Theorem 6.4.11, was opened. In characteristic two it gives the quaternion symbol [a,b), the binary form [1,a], and the equivalence between splitness and representation of b. Thus the ternary equation x²+xy+s y²+t z² is a standard norm-form conic associated with a quaternion symbol. The theorem supplies that interpretation, not the particular anisotropy assertion over F_2(s,t); the latter is verified by the manuscript-specific valuation argument. An exact publication of this parameter choice with the intended theta-line application was not located. It should not be advertised as a novel type of conic.

[Stacks Tag 056U](https://stacks.math.columbia.edu/tag/056U), Lemma 33.25.6, states density of closed points with finite separable residue field on a smooth scheme over a field. For a separably closed field, those residue fields are the field itself. The field k=F_2(t)^sep is imperfect: a square root of t would give a nontrivial purely inseparable subextension of a separable algebraic extension. Hence every nonempty smooth k-variety has a k-point although k is imperfect. This proves precisely the quantifier correction in CT9-4.

### Cartier, Serre, Oda and the two Frobenius maps

Jean-Pierre Serre, *Sur la topologie des variétés algébriques en caractéristique p*, Symposium internacional de topología algebraica, Mexico (1958), 24–53. [Scan hosted by Matthew Emerton](https://www.math.uchicago.edu/~emerton/prismatic/Serre-mexico.pdf). Printed p.36 gives the standing curve hypotheses: smooth, complete and irreducible over an algebraically closed field. The scan of printed p.40 was rendered and read visually. In §10, Proposition 9 identifies Cartier on global one-forms with the transpose of Frobenius on H¹(O), and the displayed identity is ⟨r^p,ω⟩=⟨r,Cω⟩^p. The preceding sentence credits both Propositions 8 and 9 to Cartier. Use “Cartier's duality, as recorded by Serre” for precise attribution. This fills the attached catalogue's source-availability gap; it is not evidence that the paper treats arbitrary bases.

Tadao Oda, *The first de Rham cohomology group and Dieudonné modules*, Annales scientifiques de l'École Normale Supérieure, series 4, **2** (1969), 63–135. [Original PDF](https://www.numdam.org/item/ASENS_1969_4_2_1_63_0.pdf). Definitions 5.3 and 5.6 and Propositions 5.4 and 5.7, pp.120–123, give the maps and their kernels; the paragraph following Definition 5.8, p.124, records their image/kernel relations for smooth proper curves or abelian varieties over a perfect field. These imply rank g of full H¹_deRham Frobenius for a genus-g curve. Corollary 5.11, p.131, identifies the abelian-variety de Rham module with its p-torsion Dieudonné module. None of these assertions makes the Hasse–Witt map on H¹(O) invertible for every curve.

Nicholas M. Katz, *Nilpotent connections and the monodromy theorem: applications of a result of Turrittin*, Publications mathématiques de l'IHÉS **39** (1970), 175–232. [Author-hosted PDF](https://web.math.princeton.edu/~nmk/old/nilpconn.pdf). Theorem 7.2, p.200, is the relative Cartier isomorphism. Theorem 7.4, p.203, expresses the conjugate spectral sequence using Frobenius pullbacks provided either the indicated Hodge cohomology commutes with arbitrary base change or absolute Frobenius on the base is flat. The introductory attribution on p.177 credits Section 7 to Deligne. For smooth proper curve families, the required cohomology and base-change input must be stated when using the first alternative; do not assume the base is perfect or reduced.

Jeffrey D. Achter and Everett W. Howe, [*Hasse–Witt and Cartier–Manin matrices: A warning and a request*](https://www.math.colostate.edu/~achter/math/hwcm0618.pdf), §1.3, p.5, and §2.4, p.7, equation (2.2), were opened. They explicitly distinguish the two coherent-cohomology operators and their semilinearity. With column-vector semilinear matrices over a perfect field, if B is the Cartier–Manin matrix then (B^σ)^T is the Hasse–Witt matrix. An ordinary transpose without the Frobenius twist describes the correctly linearized maps, not an arbitrary pair of semilinear conventions. This is a useful safeguard for the final formulation of CT9-5.

## Higher-dimensional boundary pairing: established antecedent

V. B. Mehta and V. Srinivas, *Varieties in positive characteristic with trivial tangent bundle*, Compositio Mathematica **64**, no.2 (1987), 191–212. [Original PDF](https://www.numdam.org/item/CM_1987__64_2_191_0.pdf). The proof of Lemma 1.1, printed pp.193–194, identifies Cartier with finite-flat duality and explicitly displays the perfect pairing

\[
B_X^j\otimes(F_*\Omega_X^{n-j}/Z_X^{n-j})\longrightarrow\Omega_X^n,
\qquad F_*\Omega_X^{n-j}/Z_X^{n-j}\simeq B_X^{n-j+1}.
\]

The p.194 scan was visually checked. The lemma's ambient setting has algebraically closed ground field and trivial cotangent bundle; the displayed local Cartier duality is the relevant established ingredient. The arbitrary coefficient-ring theorem in our independent derivation does not follow merely by pretending that these global hypotheses were absent. It has its own explicit finite-free calculation, now credited as an algebraic form of known boundary duality. In the source the pairing is written using dα∧β; Stokes converts this to the normalization C(α∧dβ), with its degree sign.

This locator was found through Jagadish Pine, *ACM, almost Ulrich, and Ulrich vector bundles arising from Frobenius*, [arXiv:2610.28464v1](https://arxiv.org/pdf/2610.28464), 20 October 2026, §2.2, p.4, equation (2.2.2). The primary PDF was fetched and read. It states the boundary duality for smooth projective varieties over an algebraically closed field and explicitly cites the above Mehta–Srinivas proof page. Its new ACM/Ulrich results were not checked in this audit. The literal arXiv identifier did not occur in the initial six-paper list; this is an additional relevant contemporary source, not a proof endorsement.

Mehta–Srinivas PDF SHA-256: `36832dbda49fbd2813f8ce4e9a3c9eef561b622822dfb4027328b330040e43d8`. Pine PDF SHA-256: `c63e4c4bf0defe5b9d92b08171888c266349c7fb3e3c7ff376b1b5d8c4c40d74`.

## What this search does not certify

No exhaustive priority claim is made. The search did not identify every earlier occurrence of the normalized Pfaffian scalar, the precise conic, or the exact corrections to Grothendieck's manuscript. None of those negative search outcomes turns an elementary calculation or known geometric construction into a new mathematical theorem. The correspondence between each correction and the supplied manuscript passage is handled by the statement/proof audit, separately from this source record. No external scan, extracted source text or unchanged source file should enter the deliverable archive.
