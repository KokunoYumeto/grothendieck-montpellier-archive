"""One-time production admission after actual root visual inspection."""
from pathlib import Path
import csv, datetime, hashlib, json

b=Path(__file__).resolve().parents[1]
target=b/'records/CHECKPOINT_06_DELTA_ADMISSION.json'
assert not target.exists()
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
audit=json.loads((b/'build/BUILD_AUDIT.json').read_text())
assert audit['build_success'] and audit['typesetting_log_gate']
render=json.loads(Path('/tmp/SERIES_BOOK_VI/preview_checkpoint_06/RENDERED_PAGES.json').read_text())
visual=json.loads((b/'records/CHECKPOINT_06_VISUAL_REVIEW.json').read_text())
assert visual['all_listed_contact_sheets_actually_viewed_by_root'] is True
for stem,v in render.items():
    sha=hashlib.sha256((b/(stem+'.pdf')).read_bytes()).hexdigest()
    assert sha==v['pdf_sha256']==audit['final'][stem]['pdf_sha256']==visual['pdf_sha256'][stem]
reviews=['records/ordinal_adjoints/ROOT_REVIEW.md','records/unpointed_fracture/ROOT_REVIEW.md','records/equivalence_transports/ROOT_REVIEW.md','records/reconstruction/ROOT_REVIEW.md']
for x in reviews:assert (b/x).exists()
rows=list(csv.DictReader((b/'INVENTORY.tsv').open(),delimiter='\t'))
pending=[r for r in rows if 'production delta pending' in r['processing_state']]
numbered=[r for r in pending if r['source']=='printed statement']
originals=[r['source_id'] for r in pending if r['source']=='index']
assert len(numbered)==7 and len(pending)==9
assert set(originals)=={'E:DER_EDITORS_ANSWERS:I.1','E:DER_EDITORS_ANSWERS:I.2'}
for r in pending:r['processing_state']='admitted at exact seven-statement checkpoint 06 delta scope '+now
with (b/'INVENTORY.tsv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t');w.writeheader();w.writerows(rows)
receipt={'at_utc':now,'reviewer':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; root',
 'scope':'Theorems 2.16–2.17, Propositions 4.14 and 4.16, Corollary 4.15, Lemma 5.37 and Proposition 5.38; seven complete numbered statements only.',
 'numbered_labels':[r['printed_label'] for r in numbered],'original_eids':originals,
 'full_targeted_proof_and_source_reviews':reviews,'actual_visual_review':visual,'rendered_pages':render,
 'final_pdf_sha256':{k:v['pdf_sha256'] for k,v in render.items()},'final_log_gate':audit,
 'human_expert_review':'none recorded','formal_proof_certificate':'none recorded',
 'prior_scope':'The prior nine-statement production admission remains recorded separately in PROJECTION_SPECTRAL_DELTA_ADMISSION.json. Together there are sixteen additions since checkpoint 05.',
 'unchanged_open_boundaries':['Strictness or collapse of the primary reversible chain is not decided.','No nonzero null witness or non-RT-fixed localizer in the stipulated stable class has been constructed.','The unrestricted proper-class inclusion and the ordinary free rectangular-band bifibration homotopy gate remain open.','The finite-loop and free-adjoint-fibre packets are WIP, not printed or admitted here.'],
 'movement_accounting':'The two original decisions were counted at their integration events. Source review, compilation and this production admission do not count them again.'}
target.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
with (b/'GATES.md').open('a') as f:f.write('''
## Seven-statement production delta before checkpoint 06

The four distinct root proof/source reviews and the actual rendered-page
inspection are recorded in CHECKPOINT_06_DELTA_ADMISSION.json. They concern
Theorems 2.16–2.17, Propositions 4.14 and 4.16, Corollary 4.15,
Lemma 5.37 and Proposition 5.38. Earlier admissions are not reopened.

| Gate | Finding at this exact added scope |
|---|---|
| 0. Human provenance | Groth and Groth–Šťovíček supply the derivator and mesh inputs; Lurie's fracture theorem supplies the expressly compared infinity-categorical pattern. Cegarra supplies the actual fibre comparison, Fiedorowicz the precise sphere monoid, and Clarke–Scherer–Zeilberger the free bifibration. May, Hatcher and Bousfield supply the bar, stable-range and nullification inputs; Bachmann–Elmanto supply the explicitly limited methodological comparison. All exact readings and unread external dependencies are retained in the four reviews. |
| 1. Use | Two original editorial questions are decided. The other five statements narrow the bifibration and primary null-witness searches. |
| 2. Idea | Mesh translation continues the adjunction string. Parameter-wise Kan extension constructs the coherent fracture square. Factoring equivalence transports through a two-groupoid kills higher connecting maps. Bar and telescope reconstruction controls the stable class of an infinite-loop witness. |
| 3. Attacked step | The reviews check endpoints and singleton exceptions, coherent units without a strength assumption, presheaf variance, strict replacement and the based fibre comparison, the exact rectangular-band presentation, and the divisible-bottom cofiber case without a compactness assumption. |
| 4. Right statement | The unqualified ordinary adjunction assertion is corrected at its singleton boundary. The fracture square precedes pointedness; exceptional adjoints require the stated pointedness condition. Transport equivalence is an actual restriction. Finite-loop witnesses remain possible; neither existence nor the full universal reduction is decided. |
| 5. Nearest work | The human constructions retain their authors and exact locators. The resulting deductions make no unsupported novelty or priority claim. |
| 6. Reader use | Every added statement has its full proof, citations and inventory/provenance rows. Both final PDF logs and every page of the new mathematical delta have passed inspection at the recorded hashes. |
| 7. Length | Four compact sections are placed in the existing chapters, reusing admitted results. No old chapter receives a passage-by-passage gate pass. |
| 8. Reader cost | The claims decide their actual original scopes or prove the stated necessary restrictions. The five additional WIP statements are not admitted by association. The tome remains incomplete. |

The seven-statement production delta is admitted. There are now 116
numbered statements, distributed across the five chapters as
18, 17, 27, 16 and 38. This admission is not another movement event.
''')
with (b/'REPORT.md').open('a') as f:f.write('\n## Checkpoint 06 seven-statement production check\n\n'+now+' — The initial transport headings produced two CC0 overfull lines (21.88402pt and 12.35825pt); they were shortened without changing mathematics. Both final editions have zero overfull boxes, missing glyphs or unresolved references. All pages of the seven-statement delta and the sampled front matter/bibliography were actually viewed. Exact hashes, page ranges and limits are in records/CHECKPOINT_06_DELTA_ADMISSION.json. This is not a whole-volume referee or expert review.\n')
print(json.dumps({'numbered_admitted':len(numbered),'original_rows':len(originals),'receipt':str(target),'at_utc':now},indent=2))
