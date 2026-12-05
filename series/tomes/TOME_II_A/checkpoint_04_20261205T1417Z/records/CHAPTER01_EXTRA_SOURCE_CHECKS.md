# Chapter 1 additional source checks

**Run:** TOME_II_A, 5 December 2026. **Worker:** `/root/sources`, GPT-6 Astra (OpenAI), ChatGPT Pro mode as designated; inherited effort setting not exposed. **Check type:** targeted source and hypothesis comparison. This worker is source-exposed; none of the checks below is recorded as a blind re-proof. The chapter, main inventory and shared bibliography were not edited.

The initial scope was the extra-statement packet and inventory handoff. The primary-source openings below concern EX-8, EX-9 and EX-Q1–Q3. They do not certify every assertion EX-1–EX-7, the complete Chapter 1 draft, or all proofs in the cited works.

## Decisions supported by the openings

| Item | Result of the source comparison | Remaining qualification |
|---|---|---|
| EX-8; proposed `prop:ar-quotient` | Exact match to Liu's December 2, 2025 Definition 5.1 and Remark 5.3, p.16. | The original SGA5 proposition cited by Liu was not opened in this task. Cite the source actually read. |
| EX-9; proposed `prop:adic-recovery` | Directly covered by Stacks 031C, and by the stronger 05GG with finitely generated I and arbitrary M. | This is an adic specialization of cote 7/005, not a reconstruction of every historical sheaf/pro-object assertion. |
| EX-Q1; proposed `prop:pd-principal-sequence` | Cote 5/045:21–56 displays the complete identities, including iteration, and agrees with the root's preserved independent derivation. | This worker's comparison occurred after opening the historical source; the independence belongs to the root's earlier phase. |
| EX-Q2 | The clean adjacent-power question and the overwritten principal-ideal expression are distinguishable. | The overwritten formula on 5/035 does not determine one literal presentation. No completeness conclusion is inferred from a clean gamma-p criterion alone. |
| EX-Q3 | Fiorot's precise complex/coherent/ordinary-pro scope was opened; Liu additionally supplies a relative bounded-shift formalization functor. | These do not identify all historical cartesian Q^i maps in one specified category. Ordinary pro-reindexing and a uniformly bounded shift must be distinguished. |

## 1. Primary versions and access

### Liu

Haohao Liu, *Infinitesimal cohomology and singular cohomology*, author preprint dated **December 2, 2025**. The first page of the fetched PDF gives that date. The exact author copy opened is:

<https://irma.math.unistra.fr/~liu/Hinf%3DHSing.pdf>

The PDF has 62 pages, 813,931 bytes, SHA-256 `525599d95be94aa5714e338044cf5e267a1b436f858ee5500699c250440551ad`. Scratch copies: `external_sources/Chapter01_Liu2025Author.pdf` and its `.txt` extraction. The relevant supplied text is also present at `source/library/Liu2025/Liu2025.txt`, SHA-256 `f64df8573b4c1fb8613239e7480985db867a72943ba763305bf5facac8148ef7`.

An alternate current author-host URL returned HTTP 403. The successfully opened Strasbourg copy is the December version requested; no later replacement is silently substituted. Suggested citation key: `TomeALiu2025AR`.

### Fiorot

Luisa Fiorot, *Differential complexes and stratified pro-modules*, **Mathematische Zeitschrift 267 (2011), nos.1–2, 433–452**, DOI [10.1007/s00209-009-0628-2](https://doi.org/10.1007/s00209-009-0628-2). The [publisher page](https://link.springer.com/article/10.1007/s00209-009-0628-2) independently confirms the metadata, online publication on 11 December 2009, and issue date February 2011.

The primary full text actually opened is **arXiv:0710.0448v1, 2 October 2007**, <https://arxiv.org/pdf/0710.0448>. Its PDF has 16 pages, 220,500 bytes, SHA-256 `70e2fd2e7a3906feaa7a493e13f206e43ba93d7020f5b32da6aa47f79e3836fa`. Scratch copies: `external_sources/Chapter01_FiorotArxiv2007.pdf` and `.txt`. The supplied TeX, `source/library/Fiorot2011/main.tex`, has SHA-256 `fc5f6940ef91fe0dc07e36fc1f02313ff09a37ecb779af182b2b4d03d7f3edc0`.

The publisher full text is subscription content; its nominal PDF endpoint returned an HTML access page. The Padua repository identifies its publisher PDF as restricted. Consequently **all internal page locators below refer to the opened arXiv version**, not to unverified printed pages in the journal article. Theorem numbers 5.6 and 6.2 are present in this version. Suggested key: `TomeAFiorot2011` with an explicit opened-version note, or a separate `TomeAFiorot2007Arxiv` key.

Raw source PDFs, source text and captured HTML remain outside `deliverables/`. The JSON companion records source hashes and retrieval outcomes. No source copy was added to the deliverable archive by this task.

## 2. EX-8: the bounded-shift AR category

**Opened locator:** Liu, §5, Definition 5.1 and Remarks 5.2–5.3, **p.16**; supplied text lines 1360–1374. This is the intended December version, not a search-snippet attribution.

The category in Definition 5.1 has inverse sequences indexed by nonnegative integers as objects. For X[k]_n=X_(n+k), its morphisms are

\[
\operatorname{Hom}_{AR(C)}(X,Y)
=\mathop{\rm colim}_{k\geq0}\operatorname{Hom}_{C^{\mathbf N}}(X[k],Y).
\]

Remark 5.3 assumes only that C is abelian. It defines AR-zero by the vanishing of one transition morphism X[d]→X **as a morphism of sequences**, hence with one d working at every index. It identifies the functor from the sequence category with the quotient by its AR-zero Serre subcategory and states the abelian-category conclusion. This exactly matches EX-8. No coherence, quasi-coherence, noetherian ring, or module finiteness hypothesis is introduced by this categorical result.

The same remark credits SGA5, Exposé V, Proposition 2.4.4. That original page was not opened here, so the record does not upgrade the secondary pointer to an original-source verification.

Remark 5.2 concerns the inverse-limit right adjoint when the required limits exist. It does **not** make inverse limits an equivalence or justify recovery of arbitrary pro-objects from a sheaf limit. The historical questions occur at `source/his_french/7/7_scan009.tex:2–3`, with the bounded-order convention explicit at `7_scan007.tex:9` and `7_scan059.tex:7–11`.

## 3. EX-9: completion and recovery of the quotients

**Opened sources:**

- [Stacks Lemma 10.96.3, Tag 05GG](https://stacks.math.columbia.edu/tag/05GG), complete statement and proof.
- [Stacks Lemma 10.97.4, Tag 031C](https://stacks.math.columbia.edu/tag/031C), complete statement and proof.
- [Stacks Lemma 10.97.1, Tag 00MA](https://stacks.math.columbia.edu/tag/00MA), statement and Artin–Rees proof.

Tag 05GG applies to an arbitrary ring A, a **finitely generated ideal I**, and an arbitrary A-module M. It identifies the kernel of the projection of the I-adic completion to M/I^nM with I^n times the completion. Thus

\[
\widehat M/I^n\widehat M\simeq M/I^nM\qquad(n\geq1).
\]

The proof uses finite generators of I^n, surjectivity of completion on a surjection, and commutation of completion with a finite direct sum. This is the stronger form requested for the draft. It is an already stated result in the primary source, not a new improvement claimed by this run.

Tag 031C states the noetherian-ring specialization and still permits arbitrary M. Tag 00MA supplies the different facts often used nearby: exactness of completion on short exact sequences of finite modules over a noetherian ring, and the identification of a finite module's completion with its tensor product with the completed ring. Its proof uses Artin–Rees. These finiteness hypotheses should not be transferred to 05GG, nor should 05GG be described as exactness of completion on every short exact sequence.

The original historical scope was reopened at `source/his_french/7/7_scan005.tex:2–6`: tensoring the principal-parts system using the extreme-right coefficient action is to be interpreted as a pro-object; sheaf-limit recovery requires extra conditions. EX-9 is therefore an explicit adic specialization. The openings above do not establish an unrestricted equivalence between arbitrary pro-sheaves and their limits. No unexamined EGA theorem is used as an additional verified citation in this record.

## 4. EX-Q3: which formalization and which category?

### The opened Fiorot statements

All locators in this paragraph refer to **arXiv:0710.0448v1**. The introduction and Definition 2.1, pp.1–2, assume a smooth separated scheme of finite type over C. Definition 1.1, p.2, uses the usual category Pro(Coh(O_X)), with Hom given by a limit of colimits, rather than one uniformly shifted sequence map.

The following exact internal locators were read:

| Locator | Result/scope inspected |
|---|---|
| §2, Definition 2.3, pp.3–4 | A stratification is a coaction on the pro-object satisfying counit and coassociativity; it is not merely a pro-system of levelwise stratified modules. |
| Definition 2.5 and Proposition 2.6, p.4 | Induced objects have form {P_X^m}⊗L; the formalization/coextension functor is right adjoint to forgetting the coaction. |
| Theorem 2.10, pp.5–6 | The horizontal-sections statements for induced objects. These must be read with the preceding pro-category conventions. |
| §3, Definition 3.1 and Remark 3.2, p.6 | Differential-operator morphisms and their formalization; the AR-type observation is made in this context for coherent input modules. |
| Definition 3.3, p.6 | Bounded differential complexes localized at the morphisms becoming quasi-isomorphisms after Q^0. |
| Theorem 5.6, statement p.12 and proof pp.13–14 | The de Rham and formalization functors yield the stated localized bounded derived equivalence. |
| Definition 6.1, p.14; Theorem 6.2, p.15 | The crystal condition is the cartesian pullback condition on infinitesimal thickenings; stratified pro-coherent modules correspond to crystals in pro-coherent modules. |

These are genuine matches for a **specified complex, coherent, ordinary-pro formulation**. They do not by themselves replace C by an arbitrary base ring, coherence by arbitrary coefficients, ordinary pro-isomorphisms by bounded-shift isomorphisms, or bounded derived categories by unrestricted complexes. In particular the localization in Theorem 5.6 is part of the statement.

### A more direct bounded-shift source: Liu

In the already opened December Liu PDF, Definition 5.9, **p.18**, and Lemmas 5.11–5.13, **pp.19–20**, give additional precise support for TR-5. For a morphism Y→S and an O_Y-module E, define Q^0(E)_n=P^n_(Y/S)⊗E using the right action for the tensor and the left action for the resulting module. The canonical stratification is Lemma 5.11. An order-k operator is sent to compatible left-linear maps Q^0(E)_(i+k)→Q^0(F)_i; Lemmas 5.12 and 5.13 verify independence of k, horizontality, and composition. Thus this functor has the required bounded-shift meaning for arbitrary coefficient modules. Remark 5.10, p.19, distinguishes stratifications on AR objects from AR of levelwise stratified objects.

This verifies the formalization-functor component more directly than widening Fiorot's hypotheses. It is not a statement that all possible pro-module morphisms have bounded order, or that every cartesian cosimplicial identity has already been checked in this category.

### The historical cartesian component remains distinct

The supplied historical text was opened at `7_scan006.tex:2–7`, `7_scan007.tex:2–10`, `7_scan008.tex:2–9` and `7_scan009.tex:2–3`. It contains the shifted Q^i construction, cartesian assertions under simplicial operations, stationary-section recovery, and a question about the abelian category. The source IDs `SA15-205` and `CL-SA15-182` cover this composite scope. The componentwise current statements must be matched separately; a citation to either modern paper is not a whole-row equivalence certificate.

There is a concrete reason not to erase the order convention. Put B=k[u,v]. The systems

\[
B/(u,v)^{n+1},\qquad B/(u^{n+1},v^{n+1})
\]

have cofinal defining ideals and the familiar canonical comparison in the ordinary pro-category. However, the reverse identity comparison cannot be represented using any **fixed** shift n↦n+r: for n≥r+1, the monomial u^n v^(r+1) lies in (u,v)^(n+r+1) but not in (u^(n+1),v^(n+1)). A linearly growing reindexing does work. This is a targeted algebraic check of the **canonical comparison failure**. It is not a proof that no abstract AR-isomorphism between the two systems could exist.

Accordingly, the exact category and the actual cartesian maps must be specified before accepting that full part of EX-Q3. This is a scope-identification boundary, not a claim that Fiorot's theorem or Liu's Lemma 5.11 is false.

## 5. EX-Q1: normalized powers on a principal ideal

The original supplied transcription `source/his_french/5/5_scan045.tex:21–56` was opened before comparing the root's `ROOT_PD_EXTRA_BLIND.md`. It gives d_0=1, d_1=pi, d_n in pi A for n≥1, the same-element multiplication identity, and the iteration identity

\[
d_m b_n^m=\frac{(mn)!}{m!(n!)^m}d_{mn},\qquad d_n=\pi b_n.
\]

The iteration identity appears at lines 42–45; line 47 expressly addresses the ambiguity in dividing d_n by pi. Lines 51–56 define gamma_n(pi y)=d_n y^n and assert its independence of y. Renaming the source's iteration indices p,q as m,n avoids confusing them with a fixed prime. There is no torsion-free assumption in this statement; the separate torsion-free example begins at line 58.

This exactly matches the complete normalized-sequence criterion independently derived by the root before exposure. The present worker's result is **source identification and targeted comparison**, not an additional blind reconstruction. In particular, membership d_n∈pi A is retained; ambient divisibility in A alone is a different claim.

## 6. EX-Q2: the two visible p-typical passages

The transcription contains two different stages, which should not be combined into an invented clean formula:

1. **Cote 5/032:22–34 and 5/033:2–22.** The text works over Z_(p), decomposes n into base-p digits, defines general Gamma^n through Gamma^(p^i), displays selected addition/scalar/product relations, and asks whether adjacent p-power relations suffice. The marginal adjacent identity on 5/033:21–22 has a clear transcription. Its necessity in a PD structure does not settle completeness of the proposed presentation.
2. **Cote 5/035:2–27.** The principal-ideal version includes annihilator relations `(x^n-y^n)Gamma^n(lambda)` when `(x-y)lambda=0`. The later box is overwritten: its exponent is transcribed `p+a|p^a`, its factorial index and Gamma index have `a|e` alternatives, and the following interval endpoint has `<|≤`. The text also retains deletions. The exact expression, index range and proposed reduction cannot be uniquely identified from this transcription.

No choice among those alternatives is silently made. A proved self-contained principal PD-envelope presentation can settle a clean, explicitly stated mathematical component while this literal historical formula remains a reading problem. The original source row must retain that distinction. This report does not classify the unidentified expression as a mathematically open theorem or certify it as a valid presentation.

## 7. Reproducibility and review boundary

The JSON companion gives the exact source IDs, hypothesis comparisons, URLs, source hashes and opened locators. External PDFs were fetched to scratch and read through `pdftotext -layout`; selected pages were also requested from the web PDF viewer. Stacks statements and their complete proofs were opened at their individual tags. The retrieved publisher page is used for bibliographic metadata only.

The root's and the fresh proof worker's derivations remain separately attributed. The KKM v2 presentation-sign correction was reported by the root and architecture but was **not independently opened in this task**. No acceptance or rejection of that different correction is implied here. A later chapter referee must inspect the actual integrated statements and proofs; this source-scope record is not a substitute for that review.
