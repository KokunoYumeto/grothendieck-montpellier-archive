# Chapter 2 site findings: exact source comparison after frozen reconstruction

## 0. Phase boundary and conclusion

Worker: /root/site_findings_reproof, the same inherited model as in the reconstruction record.

The statement-only reconstruction was frozen at **2026-12-05 13:55:29 UTC**, before the parent authorized this source-exposed phase. Its path is deliverables/records/SITE_FINDINGS_STATEMENT_ONLY_REPROOF.md and its SHA-256 remains:

96b29cd55e4e41203f54dea5528c98f3fa569de3c429ab61bee09d2be5e10a02

The present file is separate. The frozen reconstruction was not amended after source exposure. No book, chapter, master inventory, or bibliography was edited by this worker.

**Results:** the exact supplied derived-differential-operators text contains the unrestricted boundedness assertion targeted by U2-NF2, and its body separately requires perfection. Antieau's exact v1 HTML and the official PDF contain the ordinary-completed-derived-de-Rham versus scaled-complex identification targeted by U2-NF1. Bhatt's exact arXiv v1 supplies the comparison input at the required scope. The supplied cote 7/036 transcriptions explicitly use the full exterior algebra. The Legendre calculation agrees with the inherited finding, with the frozen reconstruction supplying an additional justification needed for passage to characteristic three.

Two provenance limits remain explicit: the supplied DDO TeX is hash-identified but its public arXiv v2 page/PDF could not be retrieved in this phase; and no byte hash is asserted for PDFs accessed only through the web reading service. These limits do not obscure which supplied text was tested.

## 1. Local source identities and actual exposure

All paths below are relative to /workspace/scratch/0e748bc84120. Let D denote:

source/draft/HEXAGON_SERIES_II_MOTIVES_2_checkpoint_26_20261205T1021Z/work/book/unit2

| Opened local source | SHA-256 | Scope actually read |
|---|---|---|
| source/library/arXiv_2610.23778/DDO_arxiv.tex | 3dc7cd179ea73b8e3a5b0f2c3535bcd98b9c8403bb4565dce1fba6eebc73a833 | Title/authors; introduction lines 53–135; definitions/proofs lines 650–865; perfect-object comparison lines 1161–1180; Section 6 lines 1606–1665; targeted text searches elsewhere. |
| source/library/arXiv_2610.23778/header.tex | 8409cfb06dce22928720164455fc5d80a000e30a4ecadb1046c83257821822d2 | Theorem-counter definitions, to verify Theorem A and body numbering. |
| source/his_french/7/7_scan036.tex | 63a86f60ada007873afd25e6aa35cc739f93acbe2220933ce5ab4e5962f8ceb1 | Complete supplied French transcription, especially lines 15–20. |
| source/his_english/7/7_scan036.tex | a223a5d3c4d9215492200c5aa97c2fa2c59df675305b173ab045c04918597bea | Complete supplied English transcription, especially lines 15–20. |
| D/NEW_FINDINGS_UNIT2.md | 8f93903259a2bcc70c1b460e9ea1726ed58706dbdf126ba208369be813329e66 | Complete original finding proofs, opened only after freeze. |
| source/library/Katz1970/Katz1970.txt | 1cf7fe80fca2be06fdb5749a70cbb78b5c5024fd293e0ed7397ba7da3f815c49 | Bibliographic header; Legendre spreading example; Section 3.4; Theorem 5.10; targeted searches. |
| source/library/KatzOda1968/KatzOda1968.txt | 9b51b25e941212491f98381deca28e5ad1e40d053d76d8a7f20f14eae9bbf19b | Bibliographic header/introduction and Theorem 2 around printed pages 209–210; targeted searches. |
| D/SOURCE_IDENTITIES.tsv | 2706525351772369f293acd2a83ecc315f07409ce384a4b48b1dc9892df5103e | Matching historical locator rows for Antieau, Bhatt, DDO. |
| D/SOURCES.tsv | 56335b6787104e2bfed715d54bde47433a018e18d0292b19f62ff2541d676232 | Matching source-locator rows only. |
| D/PRIMARY_MANIFEST.tsv | 3febf7fa704e9ade77b3af5a973f68cd150d388de528deb6ef145a388934348c | Searched for the three target papers; no proof reliance. |

The already-created Chapter 2 inline mapping and identity files were opened to locate sources after freeze. Broad filename searches and archive member-name listings were also used to locate missing source copies; no unrelated mathematical file contents were opened through those searches. No older auditor report or inherited computation program was read or executed.

The historical identity file lists downloaded Antieau/Bhatt/DDO objects in an additional_sources directory. Those objects were not present in the extracted source tree found by this worker. Their historical byte hashes are not promoted to freshly verified byte identities.

## 2. U2-NF2: exact boundedness target and perfect-object boundary

### 2.1 What the supplied introduction actually says

The supplied title and authors agree with Jeffries, Mallory, Miller, Pollitz, and Quinlan-Gallego, *Dg models for derived differential operators*. At line 85 the introduction explicitly fixes a commutative Noetherian base \(k\) and an essentially finite-type \(k\)-algebra \(R\). Theorem A starts at lines 87–88 under the same general-base hypotheses. Its normalization bullet, lines 90–93, says that for an \(R\)-module \(M\), the graded cohomology algebra of \(\mathsf R D_{R\mid k}(M,M)\) is bounded and identifies degree zero with ordinary differential operators.

There is no perfection, finite-projective-dimension, regular-base, or field-base qualification in that bullet. The abstract's initial field-base formulation at line 54 does not replace the explicit more general hypotheses of Theorem A.

Theorem A is the first introduction theorem, and the header's introductory theorem counter uses alphabetic numbering. Thus the packet's locator to Theorem A and the normalization bullet is correct.

### 2.2 The paper's own definition verifies the identity-base reduction

The actual definition, label def_diff_op, is at lines 682–687:

\[
\mathsf R D_{R\mid k}(M,N)=D_{R\mid k}(F,J),
\]

where \(F\) and \(J\) are semiprojective and semi-injective resolutions over \(R\).

For \(k=R\), every \(k\)-linear map is \(R\)-linear and all operators have order zero. The definition therefore becomes

\[
D_{R\mid R}(F,J)=\operatorname{Hom}_R(F,J)
\simeq\mathsf R\operatorname{Hom}_R(M,N).
\]

This is now verified against the actual supplied definition, rather than only a generic principal-parts convention.

There is a second independent check within the source: the flat-base theorem at lines 781–785 identifies the complex with
\(\mathsf R\Gamma_\Delta(\mathsf R\operatorname{Hom}_k(M,N))\). The identity map is flat, its diagonal ideal is zero, and \(\Gamma_0\) is the identity exact functor. It gives the same reduction.

The frozen dual-number resolution proves \(\operatorname{Ext}^n_R(K,K)=K\) for every \(n\geq0\). All hypotheses of the supplied normalization bullet hold. Consequently the **boundedness assertion in this exact supplied introductory statement is false**.

This conclusion concerns boundedness only. The degree-zero identification survives this example.

### 2.3 What the body actually requires

The proposition labeled Yangs_model, lines 1163–1167, assumes \(M\) is perfect over the essentially smooth ambient algebra \(S\). Its proof immediately chooses a bounded complex of finitely generated projective \(S\)-modules at line 1171.

Section 6 begins at line 1606. After Notations 6.1 and 6.2, Theorem 6.3, label kashiwara_ess_smooth, appears at lines 1627–1642. It explicitly assumes a **perfect \(S\)-complex** \(M\) with the specified support. The numbering follows directly from the shared subsection theorem counter in the header.

The earlier corollary at lines 836–842 bounds the cohomology using projective or injective dimension over \(S\). That is consistent with the example: these finite-dimension bounds are unavailable for \(M=K\) over the dual-number ring.

For the example \(S=R=K[\epsilon]/(\epsilon^2)\), \(M=K\) is not perfect. Therefore this example does not contradict Theorem 6.3 at its stated scope. It also does not by itself establish the failure of every abstract Morita equivalence that might be proposed with the same objects.

**Source acceptance:** verified for the exact supplied TeX hash. Cite the introduction's precise normalization bullet and the body theorem's precise perfection hypothesis together.

**Version limit:** the supplied package designates this text arXiv:2610.23778v2. Official abstract, PDF, HTML-v2, and export-arXiv requests were attempted and failed in the web service. A search result from a mirror described v2, but it is not used as primary evidence. This record therefore verifies the supplied artifact and its statement, while leaving independent public certification of the v2 label open.

## 3. U2-NF1: Antieau v1 and the exact comparison input

### 3.1 Primary documents opened and later-version search

The following primary locations were opened on 5 December 2026:

- [Official arXiv record](https://arxiv.org/abs/2511.14731).
- [Version-locked v1 HTML](https://arxiv.org/html/2511.14731v1).
- [Official PDF reached from that record](https://arxiv.org/pdf/2511.14731).
- [Author's research page](https://antieau.github.io/research/).

The official record displayed only v1, submitted 18 November 2025. The author's research entry linked the same arXiv record and did not supply a separate correction. A targeted search for a v2/correction found no later primary version in the checked locations. This is a bounded search result, not a claim that no correction could exist elsewhere.

The explicit version-suffixed PDF URL initially failed, but the official record's PDF link succeeded. Version-locked HTML independently confirms the relevant mathematical text. No raw PDF bytes were supplied to the local filesystem, so this phase does not assert a freshly computed PDF SHA-256.

### 3.2 Exact target text and locator

Definition 10.1 assumes a commutative \(\mathbb Q\)-algebra \(k\), \(A=k[[t]]\), and \(R\) smooth over \(\overline A=A/t\). Theorem 10.2(i) displays the \(t\,d\) complex. Theorem 10.3 identifies the site's cohomology with ordinary Hodge-completed derived de Rham and says its Gauss--Manin connection recovers that model. After displaying filtration shifts \(t^\star\to t^{\star-1}\), the proof concludes: “This proves that \(\nabla\) is divisible by \(t\).” It then gives \(\nabla(x)=t\,dx\) in the polynomial case.

These are on **printed page 25** of the opened PDF. Printed page 26 begins Remark 10.5 and references. The inherited pages 25–26 locator is a broad context range; page 25 is the precise locator for Theorem 10.3 and the disputed inference.

### 3.3 Mathematical consequence, separated from source paraphrase

The frozen example satisfies those hypotheses:

\[
k=\mathbb Q,\quad A=\mathbb Q[[t]],\quad R=\mathbb Q[x].
\]

Its ordinary completed derived de Rham complex has zero degree-one cohomology, while the displayed scaled model has \(\mathbb Q[x]\,dx\) in degree one. The two cannot be identified as underlying complexes.

The filtration inference also fails directly. Ordinary \(x\)-differentiation preserves \(t^nB\); hence it certainly sends \(t^nB\) into \(t^{n-1}B\). Such a one-step transversality condition cannot imply divisibility of the operator by \(t\), and its value on \(x\) is \(dx\).

**Source acceptance:** the v1 proof's identification of ordinary completed derived de Rham with the scaled complex is refuted by this example. In conjunction with the independently stated Theorem 10.2 model, this also obstructs Theorem 10.3's claimed comparison as written. This worker has not independently recomputed the prismatic site's cohomology, re-proved Theorem 10.2, or audited Theorem 4.12. The diagnostic should not be broadened to those tasks. No Rees or décalage replacement is established here.

### 3.4 Bhatt: exact theorem, hypotheses, and a minor printed typo

Primary documents opened:

- [Official arXiv record for 1207.6193](https://arxiv.org/abs/1207.6193).
- [Official arXiv PDF](https://arxiv.org/pdf/1207.6193), whose first-page text explicitly identifies **arXiv:1207.6193v1, 26 July 2012**.
- [Version-locked v1 HTML](https://arxiv.org/html/1207.6193v1).
- [Author-hosted PDF](https://websites.umich.edu/~bhattb/math/completions-ddr.pdf), used as an initial primary cross-check.

In *Completions and derived de Rham cohomology*, **Theorem 4.10, printed page 8**, applies to a finite-type map of Noetherian \(\mathbb Q\)-algebras and gives a filtered map from Hodge-completed derived de Rham to Hartshorne's complex that is an equivalence on underlying algebras. Construction 4.7 on the same page computes Hartshorne's complex using a polynomial presentation and completion. Theorem 4.10's proof is on printed page 11.

Construction 4.7 literally writes \(I=\ker(F\to A)\), although its chosen presentation is \(F\to B\). This is a printed target typo: the proof on page 11 explicitly completes along \(F^{\otimes_A n}\to F\to B\), and Construction 4.25 on page 12 uses the defining ideal of the embedded scheme. Thus the intended ideal is \(\ker(F\to B)\).

For the present example, both \(A=\mathbb Q[[t]]\) and \(R=\mathbb Q[x]\) are Noetherian \(\mathbb Q\)-algebras, and \(A\to R\) is finite type because \(R=A[x]/(t)\). Taking the polynomial presentation \(A[x]\to R\), the intended completion ideal is \((t)\). The resulting underlying Hartshorne complex is exactly

\[
\mathbb Q[x][[t]]
\xrightarrow{\partial_x}
\mathbb Q[x][[t]]\,dx.
\]

**Classical input acceptance:** Theorem 4.10 applies without requiring \(A\) itself to be finite type over \(\mathbb Q\), without requiring the map to be flat, and without asserting a filtered equivalence. It supplies a fully source-checked route to the example's underlying model.

The frozen proof instead used the standard rational dg-model computation rule. Bhatt's Construction 4.1 and Remark 4.2, printed page 7, describe the simplicial-resolution/Hodge-completion construction; the passages opened here do not themselves prove the rational simplicial/dg comparison. The chapter can cite Theorem 4.10 for the needed underlying comparison without claiming that the worker re-proved its general theorem. The frozen direct calculation remains preserved as its own argument with its explicitly named modeling input.

## 4. U2-NF3: the manuscript convention and attribution limit

Both supplied cote 7, scan 036 transcriptions explicitly state

\[
\bigwedge^*\underline\Omega^1_{X/S}
=\underline\Omega^*_{X/S}
\]

at line 15 and define de Rham hypercohomology using that full complex at lines 19–20. There is no truncation after one-forms in this definition.

**Source acceptance:** the full exterior-algebra convention is verified against the exact supplied French and English files and their hashes. No handwritten scan image was independently read in this phase; the acceptance is at the supplied-transcription level.

The page does not itself state a cusp counterexample. Therefore the correct editorial use is to show that torsion in \(\Omega^1\) does not by itself imply positive-degree cohomology under this full-complex convention. The full rational cusp computation in the frozen record is valid; the two-term quotient is a different calculation. One must not attribute an explicit false cusp assertion to the manuscript on the basis of this page alone.

The original finding's calculation agrees with the frozen reconstruction: the same weighted contraction works; the two-form quotient is two-dimensional; \(d\tau=-5\,du\wedge dv\) and \(d(u\tau)=-7u\,du\wedge dv\). For precise exposition, describe these as noncycles when the outgoing differential is restored, and describe \(\Omega^1/dA\cong\Omega^2\) as a vector-space isomorphism.

## 5. U2-NF4: source-proof comparison and classical credit

The original finding agrees with the frozen rational identity, connection matrix convention, and exact characteristic-three p-curvature. Its calculation is identified as classical and makes no priority claim. No inherited symbolic program was opened or executed by this worker.

There is an expository justification to retain from the fresh reconstruction. The original finding proceeds from a characteristic-zero rational differential identity to reducing the connection matrix modulo three. In characteristic three, rational forms modulo rational exact forms need not faithfully model the smooth proper curve's de Rham cohomology. The displayed second-order primitive has a pole of order three at the moving branch point. Therefore the reduction of that identity alone is not a sufficient justification of the characteristic-three Gauss--Manin matrix.

The frozen reconstruction supplies a valid first-order argument: establish the basis \((dx/y,x\,dx/y)\) by a Čech representative at infinity; use the simple-pole primitive \(y/(x-\lambda)\) to compute first derivatives; change basis to \((\omega,\nabla_{\partial_\lambda}\omega)\); then reduce the matrix. Every coefficient denominator involves only 2, \(\lambda\), and \(1-\lambda\), and the meromorphic corrections use simple-pole functions with residue-free double-pole differentials. This validates the reduction in characteristic three.

This is a clarification of the inherited justification, not a failure of its final formula.

For classical background, the supplied primary texts support the following limited credits:

- Katz and Oda, *On the differentiation of De Rham cohomology classes with respect to parameters*, J. Math. Kyoto Univ. 8-2 (1968), 199–213: Theorem 2 around printed pages 209–210 gives the explicit cochain construction inducing Gauss--Manin.
- Katz, *Nilpotent connections and the monodromy theorem: applications of a result of Turrittin*, Publ. Math. IHÉS 39 (1970), 175–232: Section 3.4, printed pages 184–185, describes local lifts and Čech corrections. Theorem 5.10, printed pages 196–197, gives the general nilpotence result. The introduction's equation (0.5.2) discusses the Legendre family and its model with 2 inverted.

These are credits for the classical construction and nilpotence framework. No claim is made that either opened passage prints this exact characteristic-three \(2\times2\) matrix. Its nonzero rank-one square-zero value is established by the frozen derivation and fresh exact computation. The obstruction to ordinary stratification uses the elementary Taylor iteration identity; no general Cartier converse is required.

**Source acceptance:** retain as a classical worked calculation with the added characteristic-three-safe justification. Do not assign new priority to the formula or overstate the exact-matrix contents of the cited classical papers.

## 6. Per-claim disposition

| Claim | Mathematical reconstruction | Exact source comparison | Disposition and remaining boundary |
|---|---|---|---|
| U2-NF1: ordinary completed derived de Rham differs from the \(t\)-scaled model | Passed; explicit completed dg calculation and coefficientwise integration. | Antieau v1 target confirmed; Bhatt v1 comparison confirmed at needed scope. | Accept the version-specific diagnostic. Cite Antieau p.25 and Bhatt Thm 4.10 p.8, proof p.11. Do not claim a prismatic-site recomputation or general Bhatt reproof. |
| U2-NF2: singular identity base has unbounded derived differential-operator cohomology | Passed; all-degree free resolution. | Exact supplied definition, general-base introduction, and perfect-object body theorem confirmed. | Accept the boundedness counterexample against the hash-identified supplied text. Public v2 metadata binding remains unretrieved in this phase. No blanket Morita conclusion. |
| U2-NF3: full cusp complex is acyclic above constants; the two-term complex differs | Passed; all-weight Euler contraction and explicit torsion differentials. | Full exterior-algebra convention confirmed in supplied French and English transcriptions. | Accept as editorial mathematics under that convention. Do not attribute a cusp claim to scan 036 or claim fresh handwritten-scan verification. |
| U2-NF4: Legendre identity and nonzero square-zero characteristic-three curvature | Passed; exact identities and two connection-iterate computations. | Inherited finding agrees; classical construction and nilpotence credits opened. | Accept as classical calculation. Preserve the fresh basis/Čech justification for characteristic three. No exact-matrix priority attribution. |

## 7. Retrieval limits and preservation

Primary web sources were used for all external mathematical reliance. Nonprimary search hits were treated only as discovery results. The only statements about absence of later corrections concern the official arXiv record and author research page actually checked.

The failed public DDO endpoint requests are a retrieval limitation, not evidence that the paper or a version does not exist. Likewise, the missing historical additional_sources files are not treated as freshly opened sources merely because their names and old hashes appear in a historical manifest.

The original proof file was opened only after the statement-only derivations and program output were frozen. All four reconstructed outcomes survived this comparison. The newly identified precision points are the Antieau page locator, Bhatt's printed kernel-target typo, the manuscript attribution boundary, and the justification for reducing the Legendre connection to characteristic three.
