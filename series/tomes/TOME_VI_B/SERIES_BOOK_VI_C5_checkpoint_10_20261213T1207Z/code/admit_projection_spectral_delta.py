"""Record only the nine additions actually reviewed and visually inspected."""
from pathlib import Path
import csv, datetime, hashlib, json

b = Path(__file__).resolve().parents[1]
now = datetime.datetime.now(datetime.timezone.utc).isoformat()
target = b / 'records/PROJECTION_SPECTRAL_DELTA_ADMISSION.json'
assert not target.exists(), 'Admission is a one-time event'
audit = json.loads((b / 'build/BUILD_AUDIT.json').read_text())
assert audit['build_success'] and audit['typesetting_log_gate']
expected = {
    'TOME': 'ecb07863408baae4489122f9316c9c48833a9869943594b6d3634b5f09803b10',
    'TOME_WITH_HIS_TEXT': '4877ca61f301f6abba835436b0bb05df9957a8e461f20e4ccabea6e679b8844c',
}
for stem, sha in expected.items():
    assert hashlib.sha256((b / (stem + '.pdf')).read_bytes()).hexdigest() == sha
    assert audit['final'][stem]['pdf_sha256'] == sha
proof_records = ['records/projection_formulas/ROOT_REVIEW.md',
                 'records/spectral_chain/ROOT_REVIEW.md']
for rel in proof_records:
    assert (b / rel).exists(), rel
integration = json.loads((b / 'records/PROJECTION_SPECTRAL_INTEGRATION.json').read_text())
originals = set(integration['new_original_decisions'])
rows = list(csv.DictReader((b / 'INVENTORY.tsv').open(), delimiter='\t'))
pending = [r for r in rows if 'production delta pending' in r['processing_state']]
numbered = [r for r in pending if r['source'] == 'printed statement']
assert len(numbered) == 9 and len(pending) == 18, (len(numbered), len(pending))
assert {r['source_id'] for r in pending if r['source'] != 'printed statement'} == originals
for r in pending:
    r['processing_state'] = 'admitted at exact projection and spectral delta scope ' + now
with (b / 'INVENTORY.tsv').open('w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]), delimiter='\t')
    w.writeheader(); w.writerows(rows)

receipt = {
    'at_utc': now,
    'reviewer': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; root',
    'scope': 'Nine numbered additions only: Theorem 2.10, Propositions 2.11–2.15 and 5.34–5.35, Corollary 5.36; nine exact original indexed decisions.',
    'numbered_labels': [r['printed_label'] for r in numbered],
    'original_eids': sorted(originals),
    'full_targeted_proof_and_source_reviews': proof_records,
    'additional_independent_check': 'records/projection_formulas/INDEPENDENT_F6_CHECK.md; statement-only reproof by a distinct worker, with its actual reading limits retained',
    'typesetting_adaptation': 'records/projection_formulas/TYPESETTING_ADAPTATION.json; only the TikZ column separator was adapted to the existing global setting',
    'final_pdf_sha256': expected,
    'final_page_counts': {'TOME': 116, 'TOME_WITH_HIS_TEXT': 117},
    'actual_visual_check': {
        'TOME_physical_pages': [4,7,8,9,32,33,34,35,36,37,38,39,105,106,107,108,109,110,111],
        'TOME_WITH_HIS_TEXT_physical_pages': [33,34,35,36,37,38,39,106,107,108,109,110,111,112],
        'new_math_complete_page_coverage': {'TOME': [32,33,34,35,36,37,106,107,108,109], 'TOME_WITH_HIS_TEXT': [33,34,35,36,37,38,107,108,109,110]},
        'images': '/tmp/SERIES_BOOK_VI/preview_projection_spectral; all five TOME and all four TOME_WITH_HIS_TEXT contact sheets were actually viewed individually by root',
        'finding': 'The full new mathematical delta is readable in both final PDFs. Diagrams, formulae, citations, page numbers and margins are intact. The current abstract and Methods pages were also viewed in TOME. This is not a whole-volume visual or mathematical review.'
    },
    'final_log_gate': audit,
    'human_expert_review': 'none recorded',
    'formal_proof_certificate': 'none recorded',
    'unchanged_open_boundaries': [
        'The strictness or collapse of the primary reversible chain is not decided.',
        'Existence of a non-RT-fixed reversible localizer in the stipulated stable class remains open.',
        'The unrestricted proper-class five-hypothesis inclusion and the all-degree rectangular-band bifibration gate remain open.',
        'The inherited unrecovered Nul convention is not identified with the explicit current convention.'
    ],
    'movement_accounting': 'The nine original decisions were counted at integration. This production admission does not count them again.'
}
target.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + '\n')
gates = r'''
## Projection and spectral delta — nine additional statements

DATE. This admission concerns Theorem 2.10, Propositions 2.11–2.15,
Propositions 5.34–5.35 and Corollary 5.36. The two full distinct root
reviews, source-read ledgers and exact original-statement comparisons
are named in PROJECTION_SPECTRAL_DELTA_ADMISSION.json. A further worker
independently re-proved the right projection formula from its statement.
These checks are by GPT-6 Astra (OpenAI), ChatGPT Pro mode. No human
expert or proof-assistant certification is recorded.

| Gate | Finding at this added scope |
|---|---|
| 0. Human provenance | Maltsiniotis supplies the precise smooth/proper lifting conventions; Groth–Ponto–Shulman supply the space-detected exactness criterion; Quillen supplies the comma comparison. Fausk–Hu–May's published Proposition 3.2 supplies projection duality. Ponto–Shulman's Theorem 7.1 and its Reedy-weight proof supply the homotopy-finite exactness input. Bousfield supplies the precise spectral truncation and unstable comparison inputs, May the actual Moore-loop bar, and Lee's stable cohomotopy theorem is used through Yuan's inspected reproof. Each source and actual reading limit is recorded. |
| 1. Use | The six derivator statements settle the exact smooth/proper base-change, projection, internal-Hom and opposition questions. The three spectral statements identify a connective nullification bound, a descending accessible reversible chain on one nonzero stable class, and the zero-stable-class boundary together with a nonzero example having no nonzero finite spectra. |
| 2. Idea | Incoming and outgoing lifting categories control the two comparisons. Duality converts a right projection map into natural Hom bijections. Spectral nullifications with successively shifted generators give a bounded-fiber telescope; bar constructions control the descending unstable chain. Sphere duality excludes finite members of the common stable class. |
| 3. Attacked step | The reviews check comma orientations, the whole adjunction mate, coherent local constancy, dualizability in the entire diagram category, and the distinction between homotopy-finite shapes and finite homotopy types. They check the shifted spectral telescope without commuting a noncompact mapping functor with a filtered colimit, the unit–counit retraction rather than a false spectrum equivalence, the complete cofiber join recurrence, and reduced rather than unreduced suspension spectra in the Lee–Yuan application. |
| 4. Right statement | Strength is not required for these derivator claims. The internal left formula needs its stated hypotheses, and the unrestricted right formula has explicit failures. The spectral bottom modulo-prime homology and connectivity bounds are essential and have counter-tests. The primary chain is proved descending with one stable class; neither strictness nor equality of its members is inferred. The stronger fixed-class separation gate stays open. |
| 5. Nearest work | Published formal duality remains credited to Fausk, Hu and May. The exact smooth/proper and coherent-exactness results remain credited to the cited human sources. The common-class chain is distinguished from the inspected changing-class family in Carmeli. No exhaustive search, priority claim or attribution to a merely remembered source is made. |
| 6. Reader use | All nine full statements and proofs are printed and linked. Both final PDFs pass the log gate, with zero overfull boxes, missing glyphs or unresolved references. Every page of the new mathematics was actually viewed in both editions; the receipt gives exact hashes and physical-page lists. |
| 7. Length | The additions occupy one projection section and two adjacent spectral sections in the existing chapters. The proofs reuse the existing cofiber criterion and accessibility theorem. The 161-word abstract and sixth recurring Methods paragraph were updated and visually checked. |
| 8. Reader cost | These additions decide nine exact original indexed scopes. They do not decide nearby inventory entries by analogy. Earlier admissions remain at their recorded scopes, and the volume remains incomplete pending its outstanding mathematical and editorial gates. |

The nine-statement delta is admitted. The five chapters now contain
18, 15, 27, 13 and 36 numbered statements, for a total of 109.
This production receipt does not count a second movement for the nine
original decisions already recorded by the integration event.
'''.replace('DATE', now)
with (b / 'GATES.md').open('a') as f:
    f.write(gates)
print(json.dumps({'at_utc': now, 'numbered_admitted': len(numbered), 'inventory_processing_states_updated': len(pending), 'receipt': str(target)}, indent=2))
