# Supports: posted version and locator check

## Version and reading event

On 4 December 2026 the complete posted source of *Jenča’s conjecture on interval orthogonality and Grothendieck’s support lattices*, Hexagon **2612.00411v1**, was read after the complete supplied manuscript and its review records. The public source is:

https://hexagonmath.org/api/v1/works/2612.00411v1/source?path=jencas_conjecture_on_interval_orthogonality.tex

The landing record is https://hexagonmath.org/2612.00411v1 and the source inventory is https://hexagonmath.org/src/2612.00411v1/files. The landing record dates posting to **4 December 2026**; the manuscript itself remains dated **3 December 2026**. Its title has no human author line. Floris Alderliefste is the contributor/submitter, not an author inferred by this reading. The provenance identifies GPT-6 Astra in ChatGPT Pro mode as producing the text, a separate instance as checking it, and Claude Opus 5.5 at effort max as a further checker. The record explicitly states that no human checked it and nothing in this paper was formalized. These internal checks are not journal refereeing.

The source API was read in three overlapping, nontruncated windows covering every displayed source line: 0–84, 45–178, and 133–284. All mathematical statements, proofs, closing discussion, and bibliography were visible. Direct byte retrieval of the PDF and TeX was rejected with HTTP 403; therefore this record does **not** assert an original-byte checksum or a byte-identical comparison. The inventory displays only the checksum prefix `d8f237fcac051828…`; that prefix is not promoted to a full checksum.

## Comparison with the supplied manuscript

The supplied source is `source/volumes/VOL_IV_A_STRATIFIED/papers/supports/VOL_IV_A_STRATIFIED_supports.tex`, previously read in full. The full posted-source reading confirms the same mathematical statements, hypotheses, proofs, examples, and theorem order. Visible changes concern paragraph wrapping, the title’s AI-production/public-domain footnote, wording about independent checks, and closing provenance. No mathematical change requiring a revised proof reconstruction was found.

In particular, the section titled **Proof overview** remains Section 2; quotients and completion are Section 3, the classification is Section 4, Boolean calculus is Section 5, configurations and cells are Section 6, and correspondence spaces are Section 7. The existing forms locators already count this overview section and require no renumbering.

## Exact crosswalk

| Source label | Supplied locator | Posted 2612.00411v1 locator | Mathematical use |
|---|---|---|---|
| `thm-forms-puncture` | Theorem 1.1 | Theorem 1.1 | Countable punctured-grid example; interval and full point-and-interval supports |
| `thm-forms-class` | Theorem 1.2 | Theorem 1.2 | Chain-finite conditional-lattice characterization; unrestricted Boolean characterization |
| `thm-forms-completion` | Theorem 1.3 | Theorem 1.3 | Split-order trace and MacNeille completion of the Kalmbach orthoposet |
| `cor-forms-harding` | Corollary 1.4 | Corollary 1.4 | Bounded-lattice interval-intersection criterion and ladder comparison |
| `lem-forms-delete` | Lemma 3.1 | Lemma 3.1 | Deleting a two-sided order-limit point preserves quotient logic |
| `lem-forms-trace` | Lemma 4.1 | Lemma 4.1 | Chain-finite conditional lattices without global bounds |
| `cor-forms-kcomplete` | Corollary 4.2 | Corollary 4.2 | Completeness of the Kalmbach lattice exactly under chain-finiteness |
| `ex-forms-square` | Example 4.3 | Example 4.3 | Four-point square obstruction and scoped correction of Jenča v1 Corollary 4.5 |
| `prop-forms-block` | Proposition 4.4 | Proposition 4.4 | Arbitrary bases span principal blocks in a lattice; bounded nonlattice failure |
| `prop-forms-flags` | Proposition 5.1 | Proposition 5.1 | Finite flag Boolean calculus and its infinite failure |
| `ex-forms-openparts` | Example 5.2 | Example 5.2 | Earlier open-support calculus fails even inside one finite figure |
| `prop-forms-events` | Proposition 6.1 | Proposition 6.1 | Finite configurations require distributive principal ideals |
| `prop-forms-cells` | Proposition 6.2 | Proposition 6.2 | Signed regular-cell realization with spherical lower intervals |
| `ex-forms-torus` | Example 6.3 | Example 6.3 | Signed diamonds do not imply the sphere condition |
| `rem-forms-powerset` | Remark 6.4 | Remark 6.4 | Singleton shadows give the full powerset support lattice |
| `prop-forms-cellrefine` | Proposition 6.5 | Proposition 6.5 | Closed-part extension and finite common definable subdivision |
| `prop-forms-corresp` | Proposition 7.1 | Proposition 7.1 | Rectangular atom/coatom counts and the 114/234 comparison |
| `cor-forms-span` | Corollary 7.2 | Corollary 7.2 | Failure of complement-preserving span factorization; two-sided positive case |

The reconstructed proofs and source limitations in `SUPPORTS_reconstruction.md` therefore apply to these posted locators. The independently read classical inputs are recorded separately. No full-source rereading of an imported classical reference is implied merely by rereading this paper.

## Bibliographic corrections external to the mathematical version

The posted bibliography still identifies Jenča’s correction by arXiv identifier alone. A separate publisher check establishes the journal version: Jenča (2026), *Correction: N-free posets and orthomodularity*, **Order, 43**, Article 28, published 11 August 2026, https://doi.org/10.1007/s11083-026-09742-3. Our complete proof reading was of the supplied arXiv correction, and its journal PDF was not obtained. The forms bibliography preserves this distinction.

The statement in the posted introduction about the Harding–Jenča–Lindenhovius coreflection is a literature comparison, not a dependency of any checked proof above. The unresolved proof steps recorded in `FIELD_forms_classical_current.md` remain scoped to that external preprint and are not silently promoted to established inputs.
