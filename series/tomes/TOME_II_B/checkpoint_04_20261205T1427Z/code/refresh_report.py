"""Refresh a truthful construction-state report from current mechanical records."""
from pathlib import Path
import csv,json,hashlib
from datetime import datetime,timezone
import fitz
ROOT=Path(__file__).resolve().parents[1]
csv.field_size_limit(10**8)

def table(name):
 with (ROOT/name).open() as f:return list(csv.DictReader(f,delimiter='\t'))
rows=table('INVENTORY.tsv');events=table('CHECK_EVENTS.tsv')
state=json.loads((ROOT/'records/CH01_ADMISSION_STATE.json').read_text())
build=json.loads((ROOT/'records/BUILD_REPORT.json').read_text())
counts=[]
for name,record in build.items():
 p=ROOT/(name+'.pdf')
 counts.append(f"- {name}: {len(fitz.open(p))} pages; {len(record['horizontal_overflows'])} horizontal overflows ({len(record['horizontal_overflows_above_2pt'])} above 2pt), {len(record['vertical_overflows'])} vertical overflows, {len(record['missing_characters'])} missing characters, {len(record['unresolved_references'])} unresolved references. PDF SHA-256 {hashlib.sha256(p.read_bytes()).hexdigest()}.")
report=f'''INCOMPLETE

# TOME II B — construction report

State recorded {datetime.now(timezone.utc).isoformat()}. The complete monograph specified in the prompt has not yet been established. This report is not a completion certificate.

## Coverage and preserved evidence

The structural inventory has {len(rows):,} rows, including all 8,436 primary index rows, all enumerated IDEA occurrences, additional canonical statements, inherited findings and supplemental correspondence obligations. The index has 4,958 claims, 2 conjectures and 3,476 entries of the remaining result kinds. There are {state['explicit_index_decisions']} explicit current indexed source-to-proof decisions: 126 in the primary Chapter 1 packet and six additional supplemental destinations. Twelve further primary rows have exact later-chapter relocations. The supplemental packet records 152 occurrence/statement decisions, 220 cote11 scope classifications and 52 atomic literature decisions, including 43 new or finer literature destinations. Its admission receipt records the master rows actually updated. These overlapping counts are not added as a theorem total. All unlisted rows remain at their recorded prior status and await current reconciliation.

CHECK_EVENTS.tsv retains {sum(e['provenance'].startswith('inherited') for e in events):,} inherited check events and records {sum(e['provenance']=='current run' for e in events)} current events. The original census found 27,830 occurrences of 16,799 distinct historical check records. Prior checks remain attributed to their original models, settings and dates; a historical phrase such as “this run” is not relabelled as a present verification. No human has checked this mathematics.

## Current mathematical gate

Chapter1 contains the full special bivariant equivalence, its morphism proof and signed kernel calculus; the abstract multiplicative kernel category; stable-family/subcategory equivalence; trace and gauge results; finite-coordinate closure and stable-seed generation; the odd-seed counterexample; site-cohomology comparisons; and the abelian-cohomology and primitive-sign calculations. The final exposed referee closes the concrete insertion requests at their stated scopes. The central-epsilon monoid construction, necessary unit generators, terminal trace adjunction, additive-envelope corners, singular-cycle inputs, explicit odd-trace obstruction and finite-perfect operator-normalized repair are printed. Chapter1 has been admitted after its mathematical, individual inventory, source-to-label, dual-build and visual checks; records/CH01_CHAPTER_ADMISSION.json fixes the exact admitted state and remaining formulation questions. Chapter2 is now the sequential writing gate. No later chapter was drafted before Chapter1 admission.

Chapter2 now prints the integral correspondence ideal and endpoints, rectangle and tau-product assertion, fixed-Albanese multiplier, known regular-representative criterion, elementary integral point-map counterexamples, both torsion-kernel proof methods, integral cylinder theorem, rationalized-premise counterexample, full morphic family test, countable-period lemma and existential sixfold counterexample with its numerical-factor consequence. Thirteen exact check records have been added without promoting all154 source obligations. The effective degree14/degree-at-least11 proof, nonproper parameter equality, surfaces, bounded K-theory, pencils, defect and one-motivic sheaf statements, all source-leaf joins and the full Chapter2 referee/layout admission remain in progress.

The full tome, its index, the whole-book referee report and the two final whole-book readings remain unfinished. The supplied checker is a mechanical gate, not evidence that these substantive obligations have been satisfied. Local Lean and Lake are absent; no local formal replay is claimed.

## Proof protocol and controls

The special bivariant theorem has a fresh same-model statement-only derivation saved before source comparison, followed by an exact comparison and rational computations. Four positive controls and five deliberately failing compatibility/order controls have the expected outcomes. The abstract-kernel derivation was also saved before its new source comparison, with the worker's prior special-system exposure explicitly recorded; it is not mislabelled as wholly blind.

The ordinary tensor-adjoint sign was tested by an independently solved rational pairing matrix and 1,458 exhaustive pairing checks. The unsigned candidate and a constant-minus candidate fail in the prescribed examples. The E^4 seed example has its complete six-dimensional span proof and rank-seven omitted product, with the allowed finite-set coordinate maps stated exactly. The structural kernel tests cover 4,096 tensor cases per convention and 1,024 composition cases per convention, including nonzero negative controls. These finite checks support their stated decisive steps, not an unrestricted geometric theorem by themselves.

Independent saved derivations establish the integral cycle-cylinder implication and the existential sixfold counterexample; both are now printed in Chapter2 after root comparison and exact control reruns. The characteristic-zero Abel–Jacobi proof is retained alongside specialization, with the precise integral-homology domain of Bloch3.7. The effective degree14 construction has received a separate comparison and source analysis and a further statement-only application check is in progress; its distinct method has not yet been incorporated into the chapter. Those unprinted effective records are not counted as a completed effective theorem.

## Corrections, disagreements and unresolved statements

1. The first local referee found a real scope error in the new draft's cycle-generation sentence. Resolving a subvariety outside the allowed object category does not make its class available inside that category. The corrected proposition requires both resolution domain and map to be allowed. Codimension divisibility on powers of a polarized abelian variety gives the counterexample to the omitted condition.
2. The seed theorem requires precise allowed morphisms and parity conditions. The E^4 counterexample is for finite-set coordinate maps. Adding multiplication-by2 separates the seed's degree components and changes the example; this is explicit.
3. The trace adjoint for a degenerate target requires representability, and uniqueness requires an injective target pairing. Without injectivity a linear lifting problem remains. The weakened paragraph now expressly allows an arbitrary source algebra. The gauge-isomorphism/trace-preservation equivalence retains the nondegeneracy premise, with a zero-trace counterexample outside it.
4. The degree-zero endpoint correction explicitly assumes a nonzero nonnegatively graded unital algebra. The mathematical interval [0,d] is distinguished from adjudication of a handwritten glyph. Other suspected readings remain in READING_FLAGS.tsv, with the attached text unchanged.
5. The indexed site-acyclicity summary adds fibre-product assumptions absent from the complete manuscript Proposition3.1. The five conditions are printed and matched to SGA4 V Proposition4.3. The indexed site-functor summary also reverses cofinality: good covers must refine every source covering sieve. The actual represented-intersection comparison is proved, and the geometric-morphism interpretation remains conditional.
6. Full base-change stability of a pushforward class containing every diagonal and projection forces that class to contain every morphism. The abstract theorem therefore states exactly the product and graph squares it uses. A same-object full subcategory is not the intended stable-subtheory construction: the necessary condition is a wide subcategory closed under tensor products and transpose and containing structural graphs. Scalar-complete subalgebras require all of A(e), whereas subrings need not.
7. The central-epsilon graded-monoid theorem supplies a coherent sufficient system with odd components and even pushforward shifts. Bertram's balanced central-C2 tensor category and signed symmetry are credited as known; only the selected conditional push-pull application is proved here. The unchanged ordinary-trace extension to odd trace dimensions is false: the one-generator exterior model has parity as diagonal action and a nonzero convolution associator. It also violates the unsigned product square, which is expressly excluded from the counterexample's claimed axioms. The printed finite-perfect operator normalization is a post-comparison derivation, not a blind reproof or a universal nonperfect monoid theorem. Its transported product and adjoint have complete proofs and independently rerun controls. Unspecified universal-construction proposals remain separately identified.
8. Exact-ID editorial statements were recovered for the nine SA06 stubs from the volume inventory, with their weaker witness strength retained. The original item bodies remain unavailable and are not represented as recovered. The additional SA05-1059 editorial lead identifies the cycle-class assertions and chosen-realization definition; it does not recover the absent original body. No mathematical refutation follows from an absent document.
9. The original library table has 479 blank survivor fields despite explicit merge records elsewhere. Each placement must reconcile these individually. The bivariant theorem's alias is now printed once using survivor number442.109, with both eids recorded in LIBRARY_LINKS.tsv.
10. Diagonal transposes and forward graphs alone do not generate all structural kernels: the FinSet-op singleton model has no morphism from the empty object to a nonempty object in the generated subcategory. Explicit point/unit kernels repair the generator statement. If a source's initial unital family already supplies these units, it has no such defect; the counterexample is not attributed indiscriminately to the manuscript.
11. The older indexed trace-identification formula used phi_A, whereas both current supplied page036 transcriptions already have phi_B. The correct statement is printed as a corollary; the report records a version discrepancy, not a new error in the current transcription or a new reading flag.
12. Hua's opened November2026 primary manuscript already proves the ungraded arbitrary-source/special-target theorem and tensor-power construction over an arbitrary field. Its partition example disproves fullness/reconstruction, not faithfulness alone. These known scopes are credited separately from the present graded finite-projective variants. No local Lean replay is claimed.
13. SGA4 V Proposition3.1 is on printed p.26 and Corollary3.4 on p.27 under the source's page-counter convention; provisional pagination was corrected. SGA4-half supplies semipurity/Gysin singular-cycle classes and algebraic-equivalence invariance. Milne's Theorem23.4 is explicitly stated without its long proof; this limitation is retained. The Stacks0DNK proof's common-tensor-power adjustment was already noted in its August2026 public comment and is not presented as a new discovery.

## Source versions and attribution

The frozen4December2026 Milne v3 PDF, SHA-256 3256d932fcfa6c0495bdf39b88fcd6e15c9bda9c2b80b4d9bbbd6a81017c36a9, omits the primitive-intersection sign and range in Section3.7. The live author PDF dated5December, SHA-256 48ec29354695e1188bb16efbe10065dd132228709f7d80851e9b8c1a96de07b7, includes them. Both formula images were inspected. The root's provisional bibliography conflated these versions; that citation error was repaired. There is no evidence that the live URL changed during this run. An earlier supplied diagnostic already has the elliptic-product correction, and no newness or priority is attributed to the same argument here.

Milne's acknowledged2008 errata were opened. The chapter uses the corrected2022 Hom-injectivity statements and the explicit c1(L)=−e_L pairing convention. Kock's short notes are undated; the January2002 course origin is not treated as a publication date. SGA statements and proofs were read in the supplied primary LaTeX; original printed scans were not newly inspected. The Wlodarczyk resolution input and the Stacks Riemann–Roch statement were opened with their exact scopes; a new proof audit of those large known results is not claimed. Current literature and authorship audits retain source/version limitations individually.

## Typesetting: before and after

The first checkpoint's partial manuscripts had no overflow or missing-character findings. An expanded build later had two horizontal overflows per edition (11.30226pt and16.81989pt), repaired by sentence reflow and a displayed sign formula. The first abstract/site expansion then had three per edition (2.11238pt,18.24236pt,2.13254pt), repaired by rewording and displaying the Hom equality. The next expansion had 1.46826pt,3.79483pt and0.8003pt overflows; a first reflow left one5.20522pt overflow, requiring another prose adjustment. The final Chapter1 front-matter reflows successively exposed 1.18271pt and28.30095pt overflows; both were removed by rewriting the affected sentences. All stages and subsequent reports are preserved in records/BUILD_REPORT_HISTORY.jsonl. Current build results:

{chr(10).join(counts)}

Rendered pages and per-PDF hash receipts are in records/layout. The final visual-review record states exactly which pages were inspected. A clean partial-manuscript build does not certify the full tome.

## Reproducible environment

The supplied LuaHBTeX binary initially lacked format files, OpenType font data and font maps. code/local_tex.py records the local extraction and format/map configuration. Subsequent builds use LuaLaTeX with BibTeX and three passes per edition. Runtime dependency copies and other authors' fetched papers are outside the deliverable folder. Checkpoints exclude unchanged attached files and nested ZIPs and carry a full file-hash manifest.
'''
(ROOT/'REPORT.md').write_text(report)
print('Updated REPORT.md with',len(rows),'rows and',state['explicit_index_decisions'],'explicit index decisions')
