# Cartier chapter: sources, exposure and current proof comparison

5 December 2026. Worker: TOME_II_A / architecture, GPT-6 Astra Pro (OpenAI). The task's ChatGPT Pro designation is retained; the numerical reasoning-effort setting is not exposed. The worker did not choose or infer a hidden effort value.

## Status and scope

The authored chapter is chapters/01_cartier_pairing.tex, mathematically Chapter 12 of TOME_PLAN.md. Its filename records work order only. It covers the 34 result rows of the earlier Cartier unit. CARTIER_COVERAGE.tsv gives each original DRAFT_RESULT:C-TR:* source ID, its exact printed labels, its historical source locator, and the scope of any current statement-only reproof. No exact ENTRIES_TOME eid exists for this later cote-93 unit; no eid has been invented.

This record certifies what this writer read and compared. It does not certify the rest of Tome A. It does not substitute for the separate whole-chapter referee, both final builds, visual page review, or the user's full-tome completion gate. At the time this record was written those integration steps remained in progress.

## Exposure and independence

The architecture worker read the existing Cartier proof material and audits to select an initial unit, and is therefore a source-exposed writer and checker for this chapter. We make no claim of a statement-only reproof by this worker.

Before root read the source proof, this worker wrote BLIND_STATEMENTS_FIRST.md. Its CT9 packet contains the exact five correction statements, hypotheses and source identities without proof mechanisms. Root preserved ROOT_CARTIER_BLIND.md before comparing source proofs. That record gives independent derivations of CT9-1 through CT9-4 and the linear-algebra and geometric sample consequences of CT9-5, with the classical family duality input explicitly identified. The universal polynomial proof of coordinate invariance in the new chapter comes from that independent derivation. It was not the prior exposition's connected-fibre proof.

The sources worker was separately given only the higher-boundary pairing statement. It preserved BOUNDARY_BLIND_SOURCES.md before opening the Cartier proof. Its reconstruction proves the theorem over an arbitrary commutative F_p-algebra, including nonreduced and nonnoetherian algebras. The direct-summand extension of functionals is an essential part of that proof. Equal ranks and injectivity alone would not have sufficed over the coefficient ring.

These are different-worker checks by the same model family. They are not independent-model checks, human reviews, or formal proofs in a proof assistant. No source-exposed review is labelled statement-blind. In particular:

- Root did not independently reconstruct every classical lemma on residues, finite duality or Picard schemes before reading it.
- The connected-fibre coordinate proof, the explicit infinity charts of the elliptic examples, and the residue proof of family cup alternation are source-exposed writer checks.
- Root's CT9-5 reproof initially assumed the specified family pairing and exact sequences; the exact primary matches below supply that background.
- The sources worker subsequently opened the full authored chapter for its referee assignment. A later request to rederive characteristic-two family alternation was therefore declined as a blind-check designation. That audit belongs to CARTIER_REFEREE.md with source exposure acknowledged.

## Earlier checks preserved

The canonical starting body is source/draft/HEXAGON_SERIES_II_MOTIVES_2_checkpoint_26_20261205T1021Z/work/book/c_cartier_trace_pairing.tex. Its inherited passing TeX identity is 342a31ae8236bcc78e9fcba9f8ad317c85fab8a03e68fdf3b33f55c3ba037240.

The sibling directory's POST_AUDIT_STATUS.md reports 49 writer events and 39 bounded writer checks; its audit_b reports 147 individual row judgments, 34 independent events, 29 final pages, 45 source identities and 25 independent bounded computations. These numbers and passing statuses describe that earlier freeze, not the current chapter. Inventory provenance retains the historical event identities. The earlier ordinary and historical PDFs were not copied into the deliverable.

The older writer is recorded as “Agent C (writer)”; no unexposed model or effort value is supplied for that identity. The older auditor identifies itself as GPT-6 Astra Pro, /root/read_136_b, effort inherited. The numerical effort remains unknown. The earlier audit's proper-smooth repair was retained: smoothness of the Picard group does not replace smoothness of X in a transpose theorem expressed using top Kähler forms.

## Historical mathematical source

We opened the complete supplied French pages source/his_french/93/93_scan177.tex through 93_scan186.tex. Page 177 was separately reopened in the current continuation to remove a previously truncated-output uncertainty. No current reading of a missing scan image or of an absent cote is claimed.

The chapter follows the mathematical scope of these pages: trace and residues on 178–179, global transpose and the Picard calculation on 180–182, the one-variable pairing on 182–185, and the curve diagram on 186.

| Issue | Source locator | Current disposition |
|---|---|---|
| Coefficient ring and rank | 93/182:16; 93/183:15–17 | Rank p−1 is over Lambda; the differential target uses Frobenius scalars. |
| Pairing exponent | 93/183:19–31 | Differentiation gives i+j=p. The supplied reading at line 20 is p−1. |
| Exact differential | 93/183:19–31 | C(d(fg))=0; d(fg) itself need not vanish. |
| Determinant sign | 93/183:31; 93/184:19 | Delta_p=(−1)^((p+1)/2). |
| Pfaffian versus ordered wedge | 93/184:14–19; 93/185:2–18 | Pf^2=delta_b, while psi^2=Delta_p^(−1)delta_b. |
| Imperfect-field twist and quantifier | 93/184:8–12 | Theta line on X'; explicit conic retained; universal imperfect-field assertion rejected by a separably closed example. |
| Higher exact-form duality | 93/185:20–22 | Full arbitrary-coefficient-ring statement, proof, sign and rank supplied. |
| Curve Frobenius rank | 93/186 diagram and margins | Full de Rham rank g distinguished from coherent Frobenius rank. |

Suspected transcription ambiguities are not silently corrected in the immutable supplied text. Root records the reading “sur 1” on 93/183:17 and the p−1 versus p issue on 93/183:20 as requiring the original scan to distinguish an author's slip from a transcription slip. The mathematical corrected statement is established independently of that palaeographic attribution.

The reader edition uses only root's three checked selections in HIS_PASSAGES.tsv: cartier-pairing, cartier-normalization and cartier-curve-diagram. The main edition contains no historical excerpt. This writer did not add different or broader excerpt selections.

## Opened classical sources and actual imported scope

All bibliography entries in CARTIER_REFERENCES.bib correspond to opened material. “Verified” in the note field means that the stated locator and its use were matched; it does not mean that an entire source book was re-proved.

| Reference | Material actually opened | Use and qualification |
|---|---|---|
| EGA IV, first part | Supplied latex_sources/EGA_FR/source/ega0/ega0-21.tex, 0-IV 21.1.5–21.1.7, printed-page markers 155–156; surrounding 21.2.4–21.2.5 also inspected | Finite-type p-basis criterion. Despite the directory name, this supplied file is English. No current claim of reading a newly fetched original French PDF is made. |
| Katz 1970 | Supplied library/Katz1970/Katz1970.txt, title page; Theorem 7.2 and its normalization, pp.200–202; §7.3 conventions | Relative Cartier isomorphism and Frobenius-twisted coefficients. The exact used statements, not all 58 printed pages, were read. |
| Gabriel, SGA 3 VII_A | Supplied complete English reader, exposition heading, §4.3 and §6.2 | Verschiebung for flat commutative groups; symmetric square-zero-variable construction of the restricted p-operation. The chapter assumes smooth representable Pic^0. Original section numbers are verified; no newly verified original page number is asserted. An attempted §6.4.5 citation was not retained because that locator was not matched. |
| Stacks 49.5, Tag 0FKW | Section statement and finite-Hom/counit descriptions | Finite-duality counit is evaluation at 1; the elementary Hom transitivity used for residues is also written out. |
| Stacks 49.12.2, Tag 0BWD | Full displayed lemma and proof | The ring A is arbitrary. Quasi-finiteness and n equations in the indicated smooth dimension imply flatness and a relative complete intersection. No unnecessary noetherian hypothesis remains in the chapter's finite-intersection statement. |
| Stacks 49.13.2, Tag 0FKD | Proposition statement, normalization, base-change conditions and proof | Its stated scheme scope is locally noetherian. The chapter explicitly explains extension of the needed Frobenius normalization from the universal polynomial model by coefficient and étale base changes of finite free modules. |
| Stacks 50.19.5, Tag 0FW2 | Lemma and polynomial trace normalization in its section | Relative Frobenius is finite syntomic; its de Rham trace vanishes below top degree and is surjective in top degree. |
| Stacks 48.12.6, Tag 0G81; 48.15.7, Tag 0BRT | Remark and lemma with their proofs | Proper smooth relative duality with the actual trace, and omega[n]=f!O. Used with noetherian base and perfect coefficients. |
| Stacks 50.24.2–50.24.3, Tags 0G8H–0G8I | Exact statements and proof input | Local perfect splitting and relative Hodge duality. Together with connected curve fibres these give vector bundles and base change; no general nonreduced constant-dimension shortcut is used. |
| Stacks 50.24.4, Tag 0G8J | Statement and its relative proof | Vanishing of the top relative Hodge differential, including nonreduced bases. The de Rham differential is not treated as O_X-linear. |
| Stacks 50.24.5, Tag 0G8K | Proposition and proof, reopened after a bibliographic correction | Derived de Rham duality. The reference type was corrected from “Lemma” to “Proposition” in both the chapter and source bibliography. The normalized pairing used in the proof is separately fixed by the Serre trace. |
| Stacks 53.5.2, Tag 0BS6 | Riemann–Roch statement and proof | Canonical degree and the degree-one-line argument for the pointless conic. |
| Stacks 33.25.6, Tag 056U | Statement and proof | Smooth schemes have dense closed points with finite separable residue field, giving rational points over a separably closed field. |
| Stacks 37.38.6, Tag 055U | Statement and both given proofs | Étale local sections, applied to the complement of the diagonal in X×_S X. |
| Stacks 33.44.14, Tag 0B5X; 37.50.3, Tag 0D2S | Statements and proofs | Positive fibre degree and openness of ampleness justify the two-affine cover in the family alternation argument. |
| Nayak–Sastry 2019 | Fetched author PDF, title/date; §§4.1 and5.1; Propositions4.2.2,9.1.10,9.2.11; Theorems5.4.8,7.2.4,9.2.14 | Exact normalized duality compatibility used in the referee repair below. All schemes in this source are noetherian; the finite formula is then extended by its universal model. |
| Sastry 2004 | Publisher PDF title and §1.1; Remark2.3.2 and equation(2.5), pp738–739; Theorem2.3.5(a)–(b), p740 | Normalized smooth duality and proper traces under arbitrary, possibly nonflat, base change of noetherian schemes. |
| Raynaud 1982 | Fetched PDF, printed pp.103 and 118, §4.1 | Classical quotient pairing, self-duality and characteristic-two theta line. Standing field is algebraically closed; that exact scope is stated. |
| Mehta–Srinivas 1987 | Fetched PDF, title and first page; printed p.194 visually and as extracted text | The proof of Lemma 1.1 displays boundary duality. The ambient paper assumes algebraically closed field and trivial tangent bundle; our arbitrary-Lambda proof is separate. Stokes supplies the degree sign between the source's order and our order. |
| Serre, Mexico 1958 | Fetched scan, printed pp.36 and 40 visually | Curve hypotheses are algebraically closed field, smooth complete irreducible curve. §10 Proposition 9 is explicitly credited to Cartier. This is not a family theorem over arbitrary bases. |
| Oda 1969 | Fetched PDF, title page and printed pp.120–124 | Definitions 5.3 and 5.6; Propositions 5.4 and 5.7; paragraph after Definition 5.8. The relevant full operator/image-kernel relations are over a perfect field; the chapter's family statement has its own proof. |

The sources worker's EXTERNAL_CT9_ATTRIBUTION.md supplies further primary antecedents and limits of its search. We do not infer novelty from not finding a printed version of a particular scalar or conic. The chapter credits the pairing, theta line, higher boundary duality and curve operators as classical; its findings are exact editorial corrections and explicit scope/normalization calculations.

Raw hashes of opened local inputs are in CARTIER_OPENED_IDENTITIES.json. For web-only Stacks openings, a URL/tag and opened locator are recorded; no raw HTML byte hash is invented. A hash of extracted text, if separately stored, would not be a hash of the source HTML.

## Current mathematical comparisons

1. **Quotient pairing.** The current derivation and earlier proof agree on monic freeness, C d=0, descent modulo Lambda, and the unit anti-diagonal. The p=2 diagonal value is retained. The source's literal differential identity is corrected only after applying C.
2. **Pfaffian.** Reversal and Wilson give the determinant sign; the single nonzero Pfaffian matching gives c_p. Root's independent universal polynomial identity validates arbitrary nilpotent coefficients. The prior connected-fibre proof is also retained with the étale mu_2 argument, which does not use a reduced-base inference.
3. **Theta and conic.** The line belongs to X'. The valuation proof works over F_2(s)((t)); finite-field searches would not test this imperfect-field obstruction. The twist point is substituted exactly. The perfect-field identification is an isomorphism of schemes, generally semilinear over k.
4. **Quantifier.** The separable-closure field is imperfect but every nonempty smooth finite-type scheme has a point. This refutes the universal assertion without weakening the explicit conic example.
5. **Exact forms.** The independent reconstruction agrees with the source after normalizing the primitive and wedge order. Prime-field differential matrices give split finite free boundaries. Extension of functionals from a direct summand proves surjectivity of the pairing map. The sign is i(n+1−i), and Pascal's recurrence gives the rank.
6. **Curve diagram.** The total-complex sign and the slot z↦⟨−,z⟩ are fixed. The two compositions vanish for different exact-sequence reasons. Coherent Frobenius/Cartier invertibility is equivalent to complementarity; full de Rham Frobenius always has rank g. Characteristic-two alternation is proved by a residue identity over the ring, not only over reduced fibres.
7. **Classical extensions.** Residue transitivity uses actual ordered Koszul denominators; the derived transpose carries the coefficient dual and shift [n]; Picard cancellation requires smooth Pic^0; the top-form transpose separately requires smooth X. The nonsmooth construction is a counit on dualizing complexes and on each cohomology sheaf. Replacing entire complexes by shifted sheaves needs concentration; a Frobenius-base-change description separately needs base change.

## Referee repairs incorporated

The separate referee identified a normalization gap in the initial citation apparatus: the cited Stacks existence/up-to-unit formulations did not by themselves fix the exact residue convention. The chapter now fixes Verdier normalization by residue one along a section and cites Nayak–Sastry (2019), body diagram (4.1.5), Proposition 4.2.2, Theorem 5.4.8, Proposition 9.1.10 and Proposition 9.2.11(iv). The fetched author PDF was opened by both workers. The Frobenius presentation verifies the orientation sign directly; its Tate functional selects the top coefficient. The referee accepted that repair. Sastry2004, Theorem2.3.5(a)–(b), and the proper-trace definition in equation(2.5) additionally verify arbitrary, possibly nonflat, base change; both workers opened that exact source. The chapter uses the full coefficient-extraction residue functional along every section after étale base change, not only the value of its simple-pole symbol. The introduction's pointer to Theorem 9.1.7 was not used in place of the actual residue comparison in Proposition 9.1.10.

The referee also improved the inherited C-TR:NONSMOOTH-TRACE statement. For finite F the counit always induces a map on each cohomology sheaf H^{-n}, because finite pushforward is exact on quasicoherent sheaves. Concentration is necessary only to replace the entire dualizing complexes by single shifted sheaves. The chapter now states this distinction; the original source-ledger wording is retained as provenance and is not silently overwritten.

These are current repairs, not claims that the earlier checked freeze already included them. The final separate referee verdict and production checks remain separate evidence.

## Computation and static coverage

Root's code/check_cartier_from_definitions.py produced checks/cartier_from_definitions.json: 41 quotient matrices, 3,318 independently compared matrix entries, 377 constant-quotient controls, 754 coordinate transformations, 12 exact-sequence models and four negative controls. These computations use quotient-polynomial arithmetic rather than merely regenerating the claimed anti-diagonal.

Root's code/check_exact_form_pairings.py produced checks/exact_form_pairings.json: 34 pairing matrices in 16 finite cases, 1,068 d² checks and six wrong-sign rejections. These are bounded checks supplementing the arbitrary-base proof, not a proof over all rings.

checks/cartier_coverage.json records that all 34 source-ledger rows map to existing labels, all 19 cited keys exist, and all three historical IDs occur in the selected passage ledger. It records a chapter hash at the moment of that static check, not an immutable final freeze; later referee or typography repairs require a new final hash.
