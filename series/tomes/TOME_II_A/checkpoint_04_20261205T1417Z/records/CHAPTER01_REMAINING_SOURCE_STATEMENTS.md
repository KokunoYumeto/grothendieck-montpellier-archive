# Chapter 1 remaining source statements: bounded reconciliation

**Purpose and exposure.** This is a proof-free, source-exposed statement packet by `/root/sources`, prepared after checkpoint 02. It reconciles the requested inventory rows with the supplied French transcriptions and the already downloaded Roby primary text. It does not certify new proofs, alter a chapter, or decide uncertain handwriting. The cartesian `Q^i` portion was reassigned to `/root/architecture` during this task; no competing reconstruction is proposed here.

## 1. Coefficient laws, refinement and reconstruction

**Rows:** `CL-SA15-050`, `CL-SA15-051`, `SA15-69`, `SA15-70`, `SA15-71`.

**Literal source:** `source/his_french/5/5_scan043.tex`, lines 2–14 define coefficients using independent indeterminates, lines 16–18 display refinement, line 20 says that splitting one argument into two terms suffices, line 21 adds symmetry, and line 23 only supposes that there is a converse. In line 17 the second row has an explicit `1|2` alternative; the final summation index has an `s_r|i_r` alternative. Line 18 has an uncertain final argument and no completed closing parenthesis in the supplied transcription. Line 8 also preserves uncertainty in the decorated module and arrow. This pass did not inspect a manuscript scan, and does not resolve these readings.

### Precise forward statement for the writer

Let `R` be a commutative unital ring, let `M,N` be arbitrary `R`-modules, and let `Phi` be a homogeneous polynomial law of degree `n`, meaning a family on **all** commutative `R`-algebras, natural in that algebra. For every finite tuple and multi-index `alpha` with nonnegative entries and total `n`, define the coefficient law by

\[
 \Phi_{B[t_1,\ldots,t_r]}\!\left(\sum_i t_i x_i\right)
 =\sum_{|\alpha|=n}\Phi_{\alpha,B}(x_1,\ldots,x_r)t^\alpha,
 \qquad x_i\in B\otimes_R M.
\]

The coefficient laws are natural in `B`, multihomogeneous of their indicated multidegree, and invariant under simultaneously permuting arguments and indices. The meaningful refinement identity is

\[
 \Phi_{p_1,\ldots,p_r;B}
  \left(\sum_jx_{1j},\ldots,\sum_jx_{rj}\right)
 =\sum_{\substack{q_{ij}\geq0\\\sum_jq_{ij}=p_i\ (1\leq i\leq r)}}
   \Phi_{(q_{ij});B}\bigl((x_{ij})\bigr),
\]

with any one fixed ordering of the pairs `(i,j)` used on both indices and arguments. This fixes the mathematical indexing without asserting which uncertain character was written. It is the general formula whose binary refinements are mentioned in the margin; a quadratic example alone does not print this scope.

### Precise reconstruction source, rather than an unspecified converse

Roby, *Lois polynomes et lois formelles en théorie des modules*, **Annales scientifiques de l'École Normale Supérieure**, series 3, **80** (1963), 213–348:

- Chapter IV, Proposition-and-Definition IV.1, printed p. 265 (local PDF page 54): the universal homogeneous law on an arbitrary module, with its scalar-extension naturality.
- **Theorem IV.1**, printed pp. 266–267 (PDF 55–56): homogeneous degree-`n` laws are represented by `Hom_R(Gamma_R^n(M),N)`. The explicit expansion on p. 266 identifies the coefficients as

\[
 \Phi_\alpha(x_1,\ldots,x_r)
 =u\!\left(\gamma_{\alpha_1}(x_1)\cdots
                 \gamma_{\alpha_r}(x_r)\right).
\]

- **Proposition IV.4**, printed p. 271, with setup on p. 270 (PDF 59–60): put `E(R)=R[T_1,T_2,...]` and `E(M)=E(R) tensor_R M`. A map `E(M) -> E(N)` comes from a polynomial law exactly when it commutes with **every `R`-algebra endomorphism of `E(R)`**. The introduction, printed p. 215 (PDF 4), specifies the countably many independent variables and polynomial substitutions.

Thus a clean reconstruction statement can use either an `R`-linear map `u` from the indicated divided-power module, or Roby's precise all-specializations condition. The manuscript's abbreviated refinement and symmetry conditions are not, by themselves, a fully specified replacement for that condition. If a separate theorem using only elementary coefficient axioms is desired, its complete axiom list still needs to be stated and proved. No such new theorem is claimed here.

**Inventory disposition:** the general forward coefficient formula can close the mathematical scope of `CL-SA15-050`/`SA15-69` once printed and checked. `CL-SA15-051` has a precise classical reconstruction theorem available. `SA15-70` remains an attributed proposal for testing/reconstructing the law; its three-summand test does not alone replace universal compatibility. `SA15-71` is documentary uncertainty even after the corrected formula is supplied.

Primary URL: <https://www.numdam.org/item/ASENS_1963_3_80_3_213_0/>. The exact already downloaded PDF opened here is `external_sources/pd_chapter/Roby1963.pdf`, SHA256 `1679797ecbd2a655d8d0dfe38ffe28bc8c49b881bf84bb965d018190c331e330`; its text is `external_sources/pd_chapter/Roby1963.txt`, SHA256 `906cce2a9231630b0a9cbb3eb8a0a085d4c10bdd9dd0acf3f52cb3af90a99b1c`. These source files remain outside deliverables.

## 2. Valuation threshold without discreteness

**Rows:** `CL-SA15-018`, `SA15-20`.

**Precise proposed scope:** let `K` be a characteristic-zero field with a real-valued nonarchimedean additive valuation `v`, normalized by `v(p)=1` for a prime `p`; thus its valuation ring has residue characteristic `p`. Let `pi` be nonzero. Discreteness of the value group is not required for the following statement:

\[
 v(\pi^n/n!)
 =n\left(v(\pi)-\frac1{p-1}\right)+\frac{s_p(n)}{p-1}.
\]

Consequently the following three conditions are equivalent:

\[
 \forall n\geq1:\ v(\pi^n/n!)\geq0;
 \qquad \forall n\geq1:\ v(\pi^n/n!)>0;
 \qquad v(\pi)\geq\frac1{p-1}.
\]

The values tend to `+infinity` exactly when `v(pi)>1/(p-1)`. At equality the subsequence `n=p^h` has constant value `1/(p-1)`. This is a rank-one/real-valued assertion; the phrase “any nonarchimedean valuation” should not silently introduce arbitrary ordered value groups and an unspecified meaning of this limit. No completeness premise is needed just to state that these terms tend to zero in the valuation topology.

**Exact source locators:** `5_scan011.tex:43–56` contains the factorial digit formula. `5_scan013.tex:3–12,39–54` contains the positivity and convergence questions, the equivalence at the weak threshold, and the strict convergence threshold. `5_scan047.tex:6` explicitly assumes discrete valuation; lines 14–34 then use the integral ramification index and specialize to a uniformizer. The final unit-times-power-of-a-uniformizer reformulation at `5_scan013.tex:54` is not part of the nondiscrete extension. This packet states the broader clean target; root is deriving its proof independently.

## 3. The I/J indexing and scalar-domain defect

**Row:** `SA15-40`.

At `source/his_french/5/5_scan032.tex:2`, the input is a ring `A` and ideal `I`, and the target has a new PD ideal `J`. Line 4 nevertheless indexes generators by `x in J`; line 14 again uses `x in J` in the description of the generated target ideal. Most decisively, line 9 writes

\[
 \Gamma^n(xy)-x^n\Gamma^n(y),\qquad x\in I,\quad y\in A.
\]

Under the stated meaning of a PD operation on `I`, this need not be defined: `y` is not required to lie in its domain. The clear mathematical scalar relation is

\[
 \gamma_n(ax)=a^n\gamma_n(x),\qquad a\in A,\ x\in I.
\]

If the displayed ordering `Gamma^n(xy)-x^n Gamma^n(y)` is retained, its side conditions must instead be `x in A, y in I`. Alternatively, retaining the source's side conditions changes the right side to `y^n Gamma^n(x)`. In an envelope presentation, the generators are indexed by elements of the **source ideal `I`**, and the distinguished **target ideal `J`** is generated by their positive divided powers. These are precise meaningful replacements, not a handwriting verdict.

The related uncertainties remain separately visible in `5_scan023.tex:4` (raised exponent and ideal letter), `5_scan024.tex:14–18` (I/J and plus/star alternatives), and `5_scan025.tex:8–19` (pushout-domain decoration and cancelled product). The surviving formula on `5_scan032.tex:9` has an actual domain problem in the supplied transcription; mathematical correction does not settle those other literal readings. No new proof of the envelope construction is supplied here.

## Source snapshot hashes

All locators above refer to `source/his_french/5/`.

| File | SHA256 |
|---|---|
| `5_scan011.tex` | `205bee5d1bc2da4120752356370ec14b4079518f9bdee0d1ad36c39941550dcd` |
| `5_scan013.tex` | `324c9d1e0890e12e79ceb40b1ad50b6e0269bcee712105ad814b023e6afa20ad` |
| `5_scan047.tex` | `980f3b30569ed7749d6e9bc4b4a9628cb3430be83172df74c74fe63a53dd9a2d` |
| `5_scan023.tex` | `ca84972cc6a9b70dca526aa94a4b0d4228c21f3f0fe6a5c88d3f86fe4e46bbb6` |
| `5_scan024.tex` | `03db07fadb22dabc39e84b0d5d74963a84c21094dc3e3300825083d20fe76aef` |
| `5_scan025.tex` | `73fe4b40b1d7efa1550d7b5fbb3e02f1edf8338dbe348eefaa41bb36118c7c76` |
| `5_scan032.tex` | `53d86655e09c00383d95132ce6b40fe353a126f54f8067e11525c67bd339e284` |
| `5_scan043.tex` | `66be0ea5325a77014dac26a9d6978b5c11efa00bc2b10bed4f287e6813fb6b00` |
