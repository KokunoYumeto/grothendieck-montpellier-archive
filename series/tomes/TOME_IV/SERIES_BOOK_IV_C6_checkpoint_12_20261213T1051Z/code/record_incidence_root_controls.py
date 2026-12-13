"""Record actual source reads and the completed root interval reconstruction."""
from pathlib import Path
from datetime import datetime, timezone
import csv
import hashlib
import json

R = Path(__file__).resolve().parents[1]
W = R.parent
NOW = datetime.now(timezone.utc).isoformat()
WHO = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV root'
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
target = R / 'records/sources/INCIDENCE_ROOT_TOPOLOGICAL_CONTROL.json'
assert not target.exists()
proof = W / 'work_analysis/incidence_order/TOPOLOGICAL_INTERVAL_CONTROL.md'
computation = W / 'work_analysis/incidence_order/TOPOLOGICAL_INTERVAL_MAP_CHECK.json'
record = {
    'at': NOW, 'who': WHO,
    'derivation': str(proof.relative_to(W)), 'derivation_sha256': sha(proof),
    'check': str(computation.relative_to(W)), 'check_sha256': sha(computation),
    'exposure': 'Source-guided reconstruction after the inherited control was identified; no previously unexposed independent-proof claim.',
    'inventory_rows': ['IV-I-03825', 'IV-D-00136'],
    'sources': [
        {'author': 'James W. Cannon', 'title': 'The recognition problem: what is a topological manifold?',
         'year': 1978, 'url': 'https://webhomes.maths.ed.ac.uk/~v1ranick/papers/cannon2.pdf',
         'pdf_sha256': sha(W / 'source_external/Cannon1978.pdf'),
         'supplied_text_sha256': sha(W / 'source_tome/library/Cannon1978/Cannon1978.txt'),
         'read': 'Theorem 1.5 p.833 and discussion p.834; complete section 7 pp.844–847; complete Supplement10 pp.854–857 through the opening of Supplement11. Text read from supplied extraction and fetched PDF. Original PDF pages833 and855 viewed as images.',
         'use': 'The general double-suspension theorem, its author-given proof route, and the Poincare homology sphere with its binary icosahedral fundamental group of order 120.',
         'scope_limit': 'The section7 proof outline is read as the author presents it; the full underlying shrinking proof is not independently reproved here.'},
        {'author': 'James W. Cannon', 'title': 'Shrinking cell-like decompositions of manifolds. Codimension three',
         'year': 1979, 'doi': '10.2307/1971245',
         'url': 'https://annals.math.princeton.edu/1979/110-1/p02',
         'read': 'Entire publisher landing page; bibliographic data and double-suspension statement in the abstract.',
         'scope_limit': 'The full 1979 paper was not opened. The mathematical citation leads with the inspected open 1978 author account.'},
        {'author': 'Alexander Grothendieck', 'cote':87,
         'url':'https://grothendieck.umontpellier.fr/87.pdf',
         'pdf_sha256':sha(W/'source_external/grothendieck_87.pdf'),
         'physical_pages':[38,39], 'archive_pages':[37,38],
         'read':'Both complete supplied French leaves and both complete original images; strict-lower convention, rank proof, interval proposition, and all three lemma clauses compared.',
         'comparison':'The source dimension in lemma(a) is visibly the value d-minus-delta-minus-two. No transcription correction is inferred; the mathematical counterexample addresses the original formula.',
         'texts':[{'path':f'source_tome/his_french/87/87_scan{n:03d}.tex',
                   'sha256':sha(W/f'source_tome/his_french/87/87_scan{n:03d}.tex')}
                  for n in [38,39]]}
    ],
    'root_wording_correction': 'The initial bounded-poset suggestion was corrected before the frozen proof: a strict-lower-sphere convention requires omitting an empty-face minimum. The negative control records why.',
    'source_bytes_excluded_from_deliverables': True,
    'admission': 'Working proof and source checks complete; exact printed chapter statement and separate final review still required.'
}
target.write_text(json.dumps(record, ensure_ascii=False, indent=2)+'\n')

scope=R/'records/READING_SCOPE.tsv'
with scope.open(newline='') as stream:
    rows=list(csv.DictReader(stream,delimiter='\t'))
fields=list(rows[0])
for n in [38,39]:
    row=next((r for r in rows if r['cote']=='87' and r['scan']==str(n)),None)
    addition='Root read complete supplied French text and original physical PDF page '+str(n)+', archive page '+str(n-1)+', on '+NOW+'.'
    if row:
        row['read_scope']+=' '+addition
        row['checked_by']+='; '+WHO
        row['reading_flag']+=' Original-image comparison confirms the mathematical formulas; no transcription edit made.'
    else:
        rows.append({'cote':'87','scan':str(n),'page_file':f'87_scan{n:03d}.tex',
            'read_scope':addition,
            'mathematical_use': 'Strict principal-lower sphere convention and intrinsic rank.' if n==38 else 'Exact interval proposition and the three manifold lemma clauses; topological and dimension controls reconstructed.',
            'reading_flag':'Original image confirms the formulas; no transcription edit made.',
            'source_sha256':sha(W/f'source_tome/his_french/87/87_scan{n:03d}.tex'),
            'checked_by':WHO})
with scope.open('w',newline='') as stream:
    writer=csv.DictWriter(stream,fieldnames=fields,delimiter='\t')
    writer.writeheader();writer.writerows(rows)

receipt=R/'records/TELEGRAM_DATE_CORRECTIONS_20261211.json'
assert not receipt.exists()
items=[]
for number,drive_id in [('002','1r_y8NjyHWWRz988TIdbENtrb_wo5mpkU'),('003','1PxP-bXXRUkBrMc3-Ep62rDivIKUqZzvW')]:
    p=W/f'source_telegrams/revisions/{number}_20261211T0124.md'
    items.append({'number':number,'drive_id':drive_id,'read_at':NOW,'saved_input_sha256':sha(p),
       'change':'The sender corrected the date line from 11 December to 10 December; the message explicitly says its remaining content is unchanged.',
       'action':'The applied mathematical instructions and the movement rule remain unchanged. Original receipt preserved; this addendum records the updated source date.'})
receipt.write_text(json.dumps(items,indent=2)+'\n')
ledger=R/'PROGRESS_LEDGER.md'
with ledger.open('a') as stream:
    stream.write('\n## '+NOW+' — source checks for incidence and corrected telegram dates\n\n')
    stream.write('The original cote 87 pages 38–39 were compared in full with their supplied text. The root reconstructed the inherited topological interval control with exact face-removal and insertion maps, checked the triangular-circle dimension formula, and recorded the inspected Cannon source. These are preparation records; no inventory admission or movement is claimed for them. Telegrams 002 and 003 were reread because their modification times changed; the sender corrected only their date lines to 10 December. The movement rule and source instructions already applied remain unchanged.\n')

structural=R/'records/STRUCTURAL_CHECK_AFTER_CHAPTER_04.json'
assert not structural.exists()
structural.write_text(json.dumps({'at':NOW,'command':'python ../source_tome/tools/tome_done.py ../source_tome',
 'working_directory':'TOME_IV','unchanged_checker':True,'empty_or_placeholder_statements':5530,
 'required_results_library_url_heuristic_matches':98,'result':'not complete: 2 problems',
 'interpretation':'The inventory remains incomplete. The98 flagged source lines carry required results-library URLs; the explicit conflict with the broad host-name heuristic is preserved in OPEN_DECISIONS.md.'},indent=2)+'\n')
with (R/'REPORT.md').open('a') as stream:
    stream.write('\n## Structural check after Chapter 4 admission\n\n')
    stream.write('The unchanged checker was rerun after all four admissions. It reports 5530 empty or placeholder statement fields and 98 lines matching its broad repository/transcription heuristic, all carrying the required results-library URLs. Its result is `not complete: 2 problems`. This records the current inventory limit and the already documented URL-rule conflict; the mathematical and PDF admission receipts for Chapters 1–4 are unaffected.\n')
print(json.dumps({'source_receipt':str(target.relative_to(R)),'proof_sha256':sha(proof),'at':NOW}))
