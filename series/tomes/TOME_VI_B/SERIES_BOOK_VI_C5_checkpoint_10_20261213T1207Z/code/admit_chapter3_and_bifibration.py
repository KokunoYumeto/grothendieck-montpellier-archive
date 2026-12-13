"""Record completed chapter 3 and the three-statement chapter 4 delta.

Run after the 79-page build and actual root visual review, before further edits.
"""
from pathlib import Path
import csv, datetime, hashlib, json
import fitz

b = Path(__file__).resolve().parents[1]
now = datetime.datetime.now(datetime.timezone.utc).isoformat()
who = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; root'
audit = json.loads((b/'build/BUILD_AUDIT.json').read_text())
assert audit['build_success'] and audit['typesetting_log_gate']
for name in ['TOME', 'TOME_WITH_HIS_TEXT']:
    assert len(fitz.open(b/(name+'.pdf'))) == 79
    assert hashlib.sha256((b/(name+'.pdf')).read_bytes()).hexdigest() == audit['final'][name]['pdf_sha256']
receipt = {
    'at_utc': now, 'reviewer': who,
    'chapter3': {'printed_statements':23, 'admitted':True,
        'mathematical_review':'records/intervals/chapter_review/CHAPTER3_GATES_REVIEW.md',
        'independence':'The coordinator reuses the explicitly named distinct-writer reviews; it does not self-certify its own sections.'},
    'chapter4_delta': {'statements':['prop:free-bifibration-localization','prop:raw-comma-alternation','prop:free-bifibration-faithful-base-change'],
        'admitted':True, 'prior_nine_statements_rechecked':False,
        'mathematical_review':'records/free_bifibration/root_review/ROOT_REVIEW.md'},
    'actual_visual_sample': {'TOME':[3,40,46,58,59,60,61,62], 'TOME_WITH_HIS_TEXT':[61]},
    'visual_result':'No clipping, collision, missing material or illegible formula found in the actual raster sample.',
    'pdf_sha256': {k:v['pdf_sha256'] for k,v in audit['final'].items()},
    'full_tome_complete':False, 'ready_to_post':False,
}
(b/'records/CHAPTER3_AND_BIFIBRATION_ADMISSION.json').write_text(json.dumps(receipt,indent=2)+'\n')
with (b/'GATES.md').open('a') as f:
    f.write('\n## Chapter 3 — single whole-chapter admission\n\n'+now+'\n\n')
    f.write((b/'records/intervals/chapter_review/CHAPTER3_GATES_REVIEW.md').read_text())
    f.write('\n### Production completion\n\nThe comparison with Gambino–Sattler is now printed and its exact source provenance recorded. Both 79-page editions compile with zero overfull boxes, missing glyphs and undefined references. The root actually inspected the revised corollary, source-comparison page, front findings and new bifibration pages. Chapter 3 is admitted at its 23-statement scope. This is one consolidated chapter admission, not a repeated proof audit. The proper-class B1 inclusion remains unresolved.\n')
    f.write('''
## Chapter 4 — three-statement addition

This delta concerns Propositions 4.10–4.12 only. The nine earlier statements
retain their existing whole-chapter admission without another pass.
Writer: alpoge_source_audit. Distinct reviewer: root, both GPT-6 Astra
(OpenAI), ChatGPT Pro mode. Exact proof, primary-source and computational
evidence is in records/free_bifibration/root_review/ROOT_REVIEW.md.

| Gate | Answer at this precise added scope |
|---|---|
|0. Human provenance|The four-rule ordinary construction is Clarke–Scherer–Zeilberger, v3, §§1.1–1.9, pp.8–23; Appendix A.1 pp.87–89 has two overstrong induction phrases whose local repairs are recorded separately. Quillen Proposition1 p.90, Proposition3 pp.92–93 and TheoremB p.97, Hatcher4.33 pp.367–368 and Bourke–Garner Example29(ii) pp.40–41 were read at the recorded scope. Every printed proposition has a provenance row.|
|1. Use|The localization computes the actual candidate's fundamental group and isolates its remaining homology condition. Raw comma alternation cannot supply the missing simultaneous lift properties. A faithful base functor need not induce relative faithfulness of the free construction.|
|2. Idea|Recursive lift isomorphisms compare the localization with the atomic category. A later comma object demands a nonexistent one-sided inverse. Making a base arrow invertible collapses a nonidentity monad idempotent.|
|3. Attacked step|Root checked all four unary derivation cases, the later-stage fully faithful obstruction, the exact rank-four idempotent on sixty-four elements, and the adjoint-equivalence collapse after group completion. The finite witness script was separately executed. These checks neither compute all homology nor prove the general existence assertion.|
|4. Right statement|Ordinary localization determines only the fundamental groupoid here. The homology criterion is for this candidate. Raw alternation is not the coherent coproduct construction. The disproved Proposition5.4 is explicitly the unrestricted statement in the inspected v3, without an assertion about later versions.|
|5. Nearest work|The construction paper and its entire local Proposition5.4 proof were inspected; the bounded exact-phrase and construction searches are retained. No exact prior counterexample was located in that bounded search, and no priority claim follows.|
|6. Reader use|All definitions, three quotable statements and full proofs are printed; both editions pass the log gate and the new pages were raster-inspected. The abstract names the construction's authors.|
|7. Length|The localization, raw-comma boundary and faithful-base-change example have distinct functions. They occupy one additional section of the path chapter; the source's full sequent calculus is cited rather than copied.|
|8. Reader cost|Keep this material in the reference tome. The unrestricted strict-bifibration question stays open. No separate publication decision is made.|

These three statements are admitted at their printed scopes. The total
written Chapter4 scope is now twelve statements. The positive cone
criterion, still in work notes at this admission, is not included.
''')
rows=list(csv.DictReader((b/'INVENTORY.tsv').open(),delimiter='\t'))
for r in rows:
    if r['place']=='Chapter 3' and r['status']:
        r['processing_state']='admitted in whole chapter at exact printed scope '+now
    if r['printed_label'] in receipt['chapter4_delta']['statements']:
        r['processing_state']='admitted in three-statement chapter delta '+now
temp=b/'INVENTORY.tsv.tmp'
with temp.open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t');w.writeheader();w.writerows(rows)
temp.replace(b/'INVENTORY.tsv')
with (b/'records/VISUAL_REVIEW.md').open('a') as f:
    f.write('\n## Seventy-nine-page production — '+now+'\n\nActual root raster review: CC0 physical pages3,40,46,58–62; reader page61. No defects found in this sample. Exact hashes and admission scope: CHAPTER3_AND_BIFIBRATION_ADMISSION.json. No full-page-by-page audit is claimed.\n')
with (b/'PROGRESS_LEDGER.md').open('a') as f:
    f.write('\n## Chapter 3 admission — '+now+'\n\nThe coherent 23-statement chapter is now admitted after its single consolidated mathematical review and the production gate. Three additional Chapter4 statements are admitted, without a new inherited-row decision. Printed total77; inherited exact-scope decisions44. The latter three results do not close the unrestricted bifibration gate. This is not a formal hourly review.\n')
print(json.dumps(receipt,indent=2))
