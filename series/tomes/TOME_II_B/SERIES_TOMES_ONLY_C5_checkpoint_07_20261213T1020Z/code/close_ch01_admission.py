"""Record the root's final Chapter 1 admission after the actual visual review.

This changes records only; it does not promote or rewrite inventory rows.
"""
from pathlib import Path
from datetime import datetime, timezone
import json, hashlib, csv

R = Path(__file__).resolve().parents[1]
def sha(p):
    return hashlib.sha256((R / p).read_bytes()).hexdigest()
now = datetime.now(timezone.utc).isoformat()
build = json.loads((R / 'records/BUILD_REPORT.json').read_text())
for name in ('TOME', 'TOME_WITH_HIS_TEXT'):
    b = build[name]
    assert not any(b[k] for k in ('horizontal_overflows', 'vertical_overflows',
                                  'missing_characters', 'unresolved_references'))
    render = json.loads((R / f'records/layout/ch01_final/{name}_render.json').read_text())
    assert render['sha256'] == sha(name + '.pdf')
assert (R / 'logs/tome_done_ch01_final.txt').read_text().strip() == 'complete'
assert sha('chapters/01_correspondences.tex') == '267ebd0b800b7a7367e586b4bc022d5e832de77886fd34124c22b5099da640c7'
visual = {
    'at_utc': now,
    'reviewer': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort not separately exposed; TOME_II_B/root',
    'method': 'Root viewed both final rendered contact sheets, including every formerly overflowing page and an eighteen-page spread sample in each edition.',
    'result': 'No clipped text, margin intrusion, missing glyph, overlapping formula, or unexpected blank continuation observed. New findings fits one page; the odd-trace counterexample, changed operator convention and residual questions are visibly separated.',
    'limits': 'This is a layout review of the stated rendered pages, not an independent mathematical reproof or a human inspection.',
    'pdfs': {n: json.loads((R/f'records/layout/ch01_final/{n}_render.json').read_text()) for n in ('TOME','TOME_WITH_HIS_TEXT')}
}
(R / 'records/layout/ch01_final/VISUAL_REVIEW.json').write_text(json.dumps(visual, indent=2)+'\n')
state = json.loads((R / 'records/CH01_ADMISSION_STATE.json').read_text())
link = json.loads((R / 'records/CH01_LIBRARY_LINKS_ADMISSION.json').read_text())
state['library_label'] = {'number': link['source_aux']['theorem_number'], 'page': link['source_aux']['page']}
state['chapter_admission'] = 'Admitted at the exact scopes recorded in CH01_CHAPTER_ADMISSION.json; later allocations remain pending.'
state['admitted_at_utc'] = now
(R/'records/CH01_ADMISSION_STATE.json').write_text(json.dumps(state,indent=2)+'\n')
receipt = {
    'at_utc': now,
    'decision': 'Chapter 1 admitted; Chapter 2 drafting may begin.',
    'mathematical_gate': 'Concrete local referee insertion requests closed at their exact hypotheses; the finite-perfect odd operator repair was exposed-refereed and its controls rerun. Unspecified nonperfect/monoid/universal constructions are printed separately as formulation questions, with proved reductions.',
    'coverage_gate': '126 primary indexed placements plus 6 supplemental indexed destinations; 152 individually reasoned supplemental decisions, 52 atomic literature decisions, 220 cote11 classifications; later chapter/appendix allocations are not treated as discharged mathematics.',
    'inherited_check_events_retained': 16799,
    'current_events': state['current_events'],
    'inventory_rows': state['inventory_rows'],
    'hashes': {p:sha(p) for p in ['chapters/01_correspondences.tex','INVENTORY.tsv','CHECK_EVENTS.tsv','LIBRARY_LINKS.tsv','TOME.pdf','TOME_WITH_HIS_TEXT.pdf','records/CH01_REVISED_REFEREE.md','records/CH01_SUPPLEMENT_ADMISSION_RECEIPT.json','records/CH01_FINAL_DELTA_RECEIPT.json']},
    'build_gate': {n:{k:len(build[n][k]) for k in ('horizontal_overflows','vertical_overflows','missing_characters','unresolved_references')} for n in build},
    'visual_gate': 'records/layout/ch01_final/VISUAL_REVIEW.json',
    'mechanical_checker': 'complete; this does not certify whole-tome substantive completeness.',
    'next_gate': 'Chapter 2: all algebraic-equivalence and Albanese-quotient obligations, including all distinct cylinder/sixfold methods, nonproper parameters, bounded families, surfaces and canonical sources.'
}
(R/'records/CH01_CHAPTER_ADMISSION.json').write_text(json.dumps(receipt,indent=2)+'\n')
with (R/'PROGRESS_LEDGER.md').open('a') as f:
    f.write(f'\n## {now} — Chapter1 admission\n\nMathematical movement:132 primary indexed rows now have explicit current placements; the supplemental152 decisions and52 literature destinations are applied, with all16,799 historical events retained and349 current events. The finite-perfect odd-trace operator repair is printed and checked. Chapter1 admission follows the complete local mathematical review, exact source/inventory decisions, clean59/61-page dual builds and final rendered-page inspection. Later-chapter and appendix obligations remain pending in their own rows.\n\nThe next main gate is Chapter2 integration and reconciliation. This is an admission state update, not the scheduled14:15UTC three-hour progress review.\n')
with (R/'REFEREE.md').open('a') as f:
    f.write(f'\n## Final Chapter1 answers, {now}\n\nThe subsequent exposed referee and every response are in records/CH01_REVISED_REFEREE.md, through Section14. R1 and R2 above were rechecked after revision; S2 was resolved by the source-version comparison. The necessary unit-generator counterexample, epsilon framework credit, singular-cycle inputs and finite-perfect odd operator normalization were each checked at their stated scopes. The final inventory supplement and both clean PDF layouts have now been admitted by the root; exact hashes and counts are in records/CH01_CHAPTER_ADMISSION.json. This supersedes earlier pending local-review language while retaining its chronology. Whole-tome review and the final expert/newcomer readings remain future gates.\n')
print(json.dumps(receipt, indent=2))
