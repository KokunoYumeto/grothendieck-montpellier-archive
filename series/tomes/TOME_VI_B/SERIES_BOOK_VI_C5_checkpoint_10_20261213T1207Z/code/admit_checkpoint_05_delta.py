"""Record the reviewed mathematical delta and the actual final visual checks."""
from pathlib import Path
import csv, datetime, hashlib, json

b = Path(__file__).resolve().parents[1]
now = datetime.datetime.now(datetime.timezone.utc).isoformat()
target = b / 'records/CHECKPOINT_05_DELTA_ADMISSION.json'
assert not target.exists(), 'Admission is a one-time event'
audit = json.loads((b / 'build/BUILD_AUDIT.json').read_text())
assert audit['build_success'] and audit['typesetting_log_gate']
proof_records = ['bounded_enlargement', 'proper_class_boundary', 'free_bifibration_cone',
                 'countable_primary', 'derivator_recollement', 'gem_suspension', 'corollary_registry']
for name in proof_records:
    assert (b / 'records' / name / 'ROOT_REVIEW.md').exists(), name
rows = list(csv.DictReader((b / 'INVENTORY.tsv').open(), delimiter='\t'))
pending = [r for r in rows if 'production delta pending' in r['processing_state']]
numbered = [r for r in pending if r['source'] == 'printed statement']
assert len(numbered) == 14 and len(pending) == 25
for r in pending:
    r['processing_state'] = 'admitted at exact checkpoint05 delta scope ' + now
with (b / 'INVENTORY.tsv').open('w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]), delimiter='\t'); w.writeheader(); w.writerows(rows)

receipt = {
    'at_utc': now,
    'reviewer': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; root',
    'scope': 'Fourteen numbered additions only: 2.9; 3.24–3.27; 4.13; 5.26–5.33. The eleven routine full-scope corollaries have separate complete proofs and root reviews in RESULTS_REGISTRY.tsv and records/corollary_registry. Earlier admissions remain at their recorded scopes.',
    'numbered_labels': [r['printed_label'] for r in numbered],
    'full_targeted_proof_and_source_reviews': ['records/' + p + '/ROOT_REVIEW.md' for p in proof_records],
    'pre_methods_full_mathematical_delta_visual_check': {
        'TOME_sha256': '85eb36a058ba91ddc8d0f10948259d7dc4d59199134baf1f9232e6510b4f7993',
        'TOME_WITH_HIS_TEXT_sha256': 'c3938b07d98b4993b552ff669a667fe4208666b5d1eae957b088141c1c838763',
        'TOME_physical_pages_actually_viewed': [2,3,4,5,27,28,29,30,57,58,59,60,71,72,73,90,91,92,93,94,95,96,97,98,99],
        'reader_physical_pages_actually_viewed': [27,57,94,97],
        'finding': 'All pages of the fourteen-statement mathematical delta were visually checked in the clean pre-Methods build. No mathematical TeX changed after that build; subsequent changes add Methods, chapter opening paragraphs, and the shorter abstract.'
    },
    'final_visual_check': {
        'TOME_physical_pages_actually_viewed': [4,7,8,9,28,58,59,61,72,96,98],
        'reader_physical_pages_actually_viewed': [4,7,8,29,59,60,62,73,97,99],
        'images': 'Rendered contact sheets under /tmp/SERIES_BOOK_VI/preview_cp05_final; all six sheets actually viewed by root.',
        'finding': 'The final Methods pages, abstract, opening paragraph, and representative shifted mathematical pages are readable, with intact formulae, margins and references. This is a final layout sample, not a claim to have reread the whole final tome.'
    },
    'final_pdf_sha256': {s: hashlib.sha256((b / (s + '.pdf')).read_bytes()).hexdigest() for s in ['TOME','TOME_WITH_HIS_TEXT']},
    'final_log_gate': audit,
    'human_expert_review': 'none recorded',
    'formal_proof_certificate': 'none recorded',
    'unchanged_open_boundaries': ['The unrestricted proper-class five-hypothesis inclusion is open in this run.', 'No all-degree acyclicity proof over the full rectangular-band base is admitted.', 'The strict primary intermediate and stronger stable-separation question remain distinct open gates.', 'The unrecovered inherited sphere-null convention is not identified with the explicitly defined one.'],
    'origin_corrections': 'Twelve separately reviewed editorial proposals accepted; origin fields are independent of source-access tiers. They are not mathematical movement.',
}
for s, sha in receipt['final_pdf_sha256'].items():
    assert sha == audit['final'][s]['pdf_sha256']
target.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + '\n')

gates = r'''
## Checkpoint 05 — fourteen-statement mathematical delta

DATE. This admission concerns Theorem 2.9, Statements 3.24–3.27,
Proposition 4.13 and Statements 5.26–5.33. Their complete targeted reviews
are in the seven directories named by CHECKPOINT_05_DELTA_ADMISSION.json.
The writers and the distinct root reviewer are GPT-6 Astra (OpenAI),
ChatGPT Pro mode; this is not human expert review. The eleven additional
routine consequences have their complete exact-scope arguments in
RESULTS_REGISTRY.tsv and a separate distinct review.

| Gate | Finding at this added scope |
|---|---|
| 0. Human provenance | Recollement uses Groth's published mapping-cylinder and exceptional-adjoint proofs, with the recollement locator explicitly assigned to the inspected arXiv version. The class boundary uses the actual Cisinski function-complex and generating-set theorems, Smith's proof in Beke, the Casacuberta–Scevenels–Smith example and Bousfield's universal acyclic. The cone proof uses the actual four rules and retraction of Clarke–Scherer–Zeilberger v3. Bounded enlargement uses Hatcher's compact-subcomplex argument and the cited cellular/localizer results. Countable enlargement uses Sullivan's represented compact inverse systems and May–Ponto's arithmetic square; it does not exchange a homotopy limit with components. The suspension bounds use Bousfield's exact generalized Eilenberg–Mac Lane hypotheses, including the divisible-group clause. Complete root source-read limits and locators are retained in the corresponding review files. |
| 1. Use | Theorem 2.9 completes coherent open–closed decompositions with the actual strength boundary. Statements 3.24–3.27 isolate a positive class-detection case and the precise obstruction to small lifting generators without claiming to settle the general inclusion. Proposition 4.13 solves the homotopy comparison over a base with a natural cone. Statements 5.26–5.33 supply the integral minimum, finite-loop operations, bounded accessibility, countable primary enlargement and explicit suspension tests needed to decide eleven further original indexed scopes. |
| 2. Idea | Pointed coherent mapping cylinders construct the exceptional adjoints. Tensor–cotensor lifting against Kan targets detects the left lifting class; Smith's solution set and a universal acyclic expose the size boundary. Recursive cartesian factors construct the cone contraction. Compact CW subcomplexes and filtered enlargement control cardinality, while Sullivan's finite coordinates give the countable improvement. Bousfield's generalized Eilenberg–Mac Lane closure turns the primary generators into bounded ordinary-nullification tests. |
| 3. Attacked step | Distinct reviews check every exceptional adjunction, coherent fibre/cofiber sequence and use of strength; each quantifier over a possibly proper class; the difference between absence of set generators and failure of an inclusion; every free-bifibration recursion and comma contraction; closure under all three cofiber implications; the countable simultaneous homology and mapping-space enlargement; and the Prüfer degree-one cone, its bottom homology, symmetric-product retract and required connectivity shifts. The eleven routine consequences were also compared with their full original statements and all quantifiers. |
| 4. Right statement | Recollement is triangulated only under the stated strong stable hypothesis; the coherent pointed constructions require no strength. The proper-class inclusion is still open in its unrestricted five-hypothesis form. The cone criterion does not solve the full rectangular-band case. Countable accessibility concerns the primary sphere-null intersection, not the entire sphere-null class. The explicit generator equalities use ordinary unstable nullification and impose no unstated cardinality or exponent bound. Neither the strict primary intermediate nor the stronger stable-separation problem is decided. |
| 5. Nearest work | Each full review records the exact primary results used and its bounded nearest-work search. Known constructions remain credited to their human authors. The current complete formulations and deductions make no priority or exhaustive-literature claim. The twelve editorial origin corrections are recorded separately and do not change source-access categories automatically. |
| 6. Reader use | All fourteen statements and their complete application proofs are printed and linked. Both editions pass the final log gate with zero overfull boxes, missing glyphs or unresolved references. All mathematical-delta pages were actually viewed in the preceding clean build; after the front-matter changes, the final Methods pages and shifted mathematical sample were actually viewed. The exact distinct PDF hashes and page lists prevent conflating those two checks. |
| 7. Length | The additions remain within the five existing chapters. The four detector/size statements share one section; the enlargement and suspension arguments reuse the proved cofiber criterion. Routine consequences use a full-proof registry instead of eleven additional numbered repetitions. The Methods section supplies source lineage and actual theorem/page links; the abstract is 151 words. |
| 8. Reader cost | These linked additions belong in the reference tome and decide exact inherited scopes. The rest of the 4,623-entry original index is not marked decided by proximity. The volume remains incomplete and has not received its final whole-volume expert, referee or newcomer reviews. No independent-publication claim is made. |

The fourteen-statement delta is admitted. The five chapters now contain
18, 9, 27, 13 and 33 numbered statements. The separately printed general
inclusion remains an explicitly unresolved paragraph, not a proved theorem.
'''.replace('DATE', now)
with (b / 'GATES.md').open('a') as f: f.write(gates)
print(json.dumps({'at_utc': now, 'numbered_admitted': 14, 'inventory_processing_states_updated': len(pending), 'receipt': str(target)}, indent=2))
