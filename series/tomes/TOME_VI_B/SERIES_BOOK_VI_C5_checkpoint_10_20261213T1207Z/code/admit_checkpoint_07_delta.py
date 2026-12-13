"""Record completed mathematical, source and actual visual gates for twelve additions."""
from pathlib import Path
import csv,datetime,hashlib,json
B=Path(__file__).resolve().parents[1]
P=Path('/tmp/SERIES_BOOK_VI/preview_checkpoint_07')
OLD=Path('/tmp/SERIES_BOOK_VI/preview_checkpoint_07_before_front')
NOW=datetime.datetime.now(datetime.timezone.utc).isoformat()
TARGET=B/'records/CHECKPOINT_07_DELTA_ADMISSION.json';assert not TARGET.exists()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
audit=json.loads((B/'build/BUILD_AUDIT.json').read_text())
render=json.loads((P/'RENDERED_PAGES.json').read_text())
old_render=json.loads((OLD/'RENDERED_PAGES.json').read_text())
pixels=json.loads((P/'PIXEL_COMPARISON.json').read_text())
assert audit['build_success'] and audit['typesetting_log_gate']
assert len(pixels)==14 and all(x['same'] for x in pixels)
for stem,r in render.items():
    assert sha(B/(stem+'.pdf'))==r['pdf_sha256']==audit['final'][stem]['pdf_sha256']
    assert r['physical_pages']==old_render[stem]['physical_pages']
    for name in r['contact_sheets']:
        q=Path(name);assert sha(q)==sha(OLD/q.name)
visual=dict(at_utc=NOW,reviewer='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; root',
    scope='All fourteen contact sheets were actually viewed individually, covering every page of the twelve additions, the one overfull heading and a spread of front matter, older chapters and bibliography. Both final front-findings pages were additionally viewed individually.',
    all_listed_contact_sheets_actually_viewed_by_root=True,
    actual_view_sequence='Root viewed TOME sheets 1–5 before the front update, then TOME sheets 6–7 and reader sheets 1–7 from the retained pre-update renders during the rebuild. Every final regenerated contact sheet is byte-identical to the actually viewed image. The changed physical page5 in both final PDFs was then rendered and actually viewed.',
    prior_pdf_sha256={k:v['pdf_sha256'] for k,v in old_render.items()},
    pdf_sha256={k:v['pdf_sha256'] for k,v in render.items()},pixel_identity_checks=pixels,
    extra_final_pages={stem:dict(physical_page=5,image_sha256=sha(P/(stem+'_front5.png'))) for stem in render},
    findings='No clipped formula, overlapping text or missing glyph found. The CC0 section heading has a logged 1.13622pt overflow, below the stipulated two-point threshold, and was actually inspected. The reader edition has no overfull box.',
    limit='This is production inspection at the specified added scope, not a whole-tome referee, expert or newcomer read.')
(B/'records/CHECKPOINT_07_VISUAL_REVIEW.json').write_text(json.dumps(visual,ensure_ascii=False,indent=2)+'\n')
reviews=['records/free_fibre/ROOT_REVIEW.md','records/finite_loops/ROOT_REVIEW.md','records/editorial_foundations/ROOT_REVIEW.md','records/finite_generation/ROOT_REVIEW.md','records/degree_two/ROOT_REVIEW.md']
for p in reviews:assert (B/p).is_file()
with (B/'INVENTORY.tsv').open(newline='') as f:rows=list(csv.DictReader(f,delimiter='\t'))
pending=[r for r in rows if 'production delta pending' in r['processing_state']]
numbered=[r for r in pending if r['source']=='printed statement']
originals=[r['source_id'] for r in pending if r['source']=='index']
assert len(numbered)==12 and len(pending)==15
assert set(originals)=={'E:DER_EDITORS_ANSWERS:I.'+str(n) for n in (3,4,5)}
assert len(rows)==4826
for r in pending:r['processing_state']='admitted at exact twelve-statement checkpoint 07 delta scope '+NOW
with (B/'INVENTORY.tsv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t');w.writeheader();w.writerows(rows)
review=json.loads((B/'records/PROGRESS_REVIEW_03.json').read_text())
gates=review['main_question_gates']
for g in gates:
    if g['question']=='Unrestricted strict-bifibration existence':
        g['gate']=r'The ordinary free total is the homotopy fibre of \(BC\to B_2\Pi_2(C)\). For the rectangular band the map is now an isomorphism on homotopy groups through degree two; the higher comparison remains unresolved. The degree-three cokernel is not computed. A new higher-category argument remains WIP and is not admitted here.'
    if g['question']=='Non-fixed stable closure with zero finite part':
        g['gate']=r'Nonfixedness under \(RT\) remains open. Infinite-loop witnesses at the stated threshold are excluded; finite-loop witnesses with \(m\geq2\), if nonzero, cannot have finitely generated unstable cohomology. The arithmetic proof has passed a separate comparison with the join explicitly in reversible localizers; its unrestricted fundamental-join reading has a counterexample. The corrected full arithmetic reduction and the single-generator continuation are not yet printed or admitted.'
receipt=dict(at_utc=NOW,scope='Propositions 2.18–2.20, Lemma 4.17, Propositions 4.18–4.19, Corollary 4.20, Propositions 5.39 and 5.41–5.42, Lemma 5.40, Corollary 5.43: twelve complete numbered statements.',
    numbered_labels=[r['printed_label'] for r in numbered],original_eids=originals,printed_total=128,
    chapter_counts=[18,20,27,20,43],full_targeted_proof_and_source_reviews=reviews,
    actual_visual_review=visual,rendered_pages=render,final_pdf_sha256={k:v['pdf_sha256'] for k,v in render.items()},
    final_log_gate=audit,human_expert_review='none recorded',formal_proof_certificate='none recorded',
    prior_scope='The 116-statement checkpoint06 admission remains recorded and is not re-adjudicated.',
    remaining_mathematical_gates=gates,
    movement_accounting='The three original editorial decisions were counted at their mathematical integration, not again here. The other additions do not settle their original whole existence questions. Source review, build and production admission are not counted as additional movement.')
TARGET.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
p=B/'records/EULER_RUNTIME_MAP_REPAIR.json';r=json.loads(p.read_text())
r['successful_rebuild']=True;r['final_validated_pdf_sha256']=receipt['final_pdf_sha256'];r['production_admitted_at_utc']=NOW
p.write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n')
with (B/'REPORT.md').open('a') as f:f.write('\n## Twelve-statement production admission before checkpoint07\n\n'+NOW+' — The installed Euler font mapping was repaired after a failed compilation. The final CC0 log has one overflow of 1.13622pt, no overflow above two points, no missing character and no unresolved reference. The reader edition has zero overflows, missing characters and unresolved references. All fourteen sheets of the delta and sample pages were actually viewed; final regenerated images were identical, and both changed front pages were additionally viewed. The exact hashes and reading boundary are in records/CHECKPOINT_07_DELTA_ADMISSION.json.\n')
print(json.dumps(dict(numbered_admitted=len(numbered),original_rows=len(originals),at_utc=NOW,receipt=str(TARGET)),indent=2))
