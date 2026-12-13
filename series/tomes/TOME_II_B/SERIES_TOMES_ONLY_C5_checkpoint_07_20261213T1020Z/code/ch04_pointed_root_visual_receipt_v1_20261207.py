"""Record the root's completed image inspection; do not infer a reader inspection."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
R=Path(__file__).resolve().parents[1]
def ident(p):return {'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
render=R/'records/layout/ch04_surface_pointed_v1_20261207/RENDER_RECEIPT.json'
data=json.loads(render.read_bytes());main=data['editions']['TOME']
assert ident(R/'TOME.pdf')==main['pdf'];assert ident(R/'TOME.aux')==main['aux']
assert len(main['contacts'])==10 and len(main['selected_pages'])==39
for row in main['contacts']:
 assert ident(R/row['path'])=={k:row[k] for k in ('bytes','sha256')}
build=R/'records/CH04_POINTED_FIBRATION_DUAL_BUILD_FIFTH_GC_20261207/ACTUAL_RUNTIME_RECEIPT.json'
b=json.loads(build.read_bytes());assert b['status']=='BUILD_COMPLETED_VISUAL_REVIEW_PENDING'
for stem in ('TOME','TOME_WITH_HIS_TEXT'):
 for key in ('horizontal_overflows_above_2pt','vertical_overflows','missing_characters','unresolved_references'):assert not b['editions'][stem][key]
 assert b['editions'][stem]['auxiliary_bytes_stable']
receipt={'actual_completed_utc':datetime.now(timezone.utc).isoformat(),
 'reviewer':'root; GPT-6 Astra (OpenAI), ChatGPT Pro; reasoning effort not separately exposed; TOME_II_B; no human verification',
 'status':'MAIN_VISUAL_PASS_READER_SEPARATE_PENDING','render_receipt':ident(render),'actual_build_receipt':ident(build),
 'pdf':main['pdf'],'aux':main['aux'],'physical_page_count':main['pages'],
 'viewed_contact_batches':[[1,2],[3,4],[5,6],[7,8],[9,10]],
 'viewing_method':'Each of the ten exact PNGs was returned as an actual image by view_image in five bounded calls; no image output was truncated.',
 'viewed_contacts':main['contacts'],'physical_pages_viewed':main['selected_pages'],
 'findings':['Title and authorship pages, contents, whole-book samples, every selected overflow-adjacent page and all new pointed-fibration pages were visually inspected.',
 'Corollary4.58 and Lemma4.59 display their hypotheses and equations within the text block; the reflowed intermediate-variety paragraph fits.',
 'The finite-extension calculation and Jacobian alternative continue cleanly through printed page404; the next section starts on405.',
 'No clipping, missing glyph, overlapping text, damaged formula, or problematic equation number was observed in the inspected pages.',
 'The final bibliography page is intentionally sparse; it is not an overflow or missing-content defect.'],
 'scope_limits':['This records a visual sample and all requested new/overflow pages, not an image inspection of every page of the tome.','The reader edition has its own pending visual reviewer; root does not claim to have viewed its contacts.','No Chapter4 admission or full-tome completeness claim.']}
p=R/'records/CH04_POINTED_FIBRATION_ROOT_VISUAL_INSPECTION_V1_20261207.json';assert not p.exists()
p.write_text(json.dumps(receipt,indent=2)+'\n');print(json.dumps({'record':str(p.relative_to(R)),**ident(p),'actual_completed_utc':receipt['actual_completed_utc']},indent=2))
