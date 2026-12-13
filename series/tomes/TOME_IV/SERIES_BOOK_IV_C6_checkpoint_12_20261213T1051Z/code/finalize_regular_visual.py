"""Bind the actual complete Chapter 3 visual passes; preserve the older receipt."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, shutil

R=Path(__file__).resolve().parents[1]
W=R.parent/'work_analysis'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
build=json.loads((R/'records/build/BUILD_CHECK.json').read_text())
reader_path=W/'regular_figures/chapter_final_visual/FINAL_VISUAL_REVIEW.json'
reader=json.loads(reader_path.read_text())
assert reader['result']=='passed'
assert reader['viewed_physical_pages']==list(range(1,120))
assert reader['pdf_sha256']==build['TOME_WITH_HIS_TEXT']['pdf_sha256']==sha(R/'TOME_WITH_HIS_TEXT.pdf')
assert reader['log_sha256']==build['TOME_WITH_HIS_TEXT']['log_sha256']==sha(R/'TOME_WITH_HIS_TEXT.log')
assert build['TOME']['pdf_sha256']==sha(R/'TOME.pdf')=='c62a79ad2020516d9cfb1b17b1c38bf04c4854d86d5411d8bf709abbbcc6069d'
assert build['TOME']['log_sha256']==sha(R/'TOME.log')=='cb9e3d16a055ceba7046143977eca549288e3a082d228df11fb1000d7feafd57'
old=R/'records/build/VISUAL_REVIEW.json'
previous=R/'records/build/VISUAL_REVIEW_CHAPTERS_1_2_20261211T000119.json'
assert not previous.exists()
shutil.copyfile(old,previous)
contacts=[]
for n in range(1,118,4):
    p=W/f'pdf_review/TOME_contact_{n:03}.png'
    contacts.append({'path':str(p),'sha256':sha(p),'pages':list(range(n,min(n+4,118)))})
root={'sha256':build['TOME']['pdf_sha256'],'log_sha256':build['TOME']['log_sha256'],
      'reviewer':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV root',
      'inspected_pdf_pages':list(range(1,118)),'viewed_contact_sheets':contacts,
      'viewed_full_pages':[{'physical_page':n,'path':str(W/f'pdf_review/TOME_{n:03}.png'),
                           'sha256':sha(W/f'pdf_review/TOME_{n:03}.png')} for n in (85,86)],
      'method':'Actual visual inspection of all117 physical pages in30 contact sheets, with full-page inspection of the two finite-field incidence tables. A truncated earlier call for73–96 was repeated successfully and contributes no unviewed page claim.',
      'result':'passed; no visible clipping, overlap, missing glyph, or obstructed table'}
public_reader={'sha256':reader['pdf_sha256'],'log_sha256':reader['log_sha256'],
      'reviewer':reader['checker'],'inspected_pdf_pages':reader['viewed_physical_pages'],
      'receipt_path':str(reader_path),'receipt_sha256':sha(reader_path),
      'method':reader['method'],'result':reader['result']}
out={'reviewed_at':datetime.now(timezone.utc).isoformat(),'pdfs':{'TOME':root,'TOME_WITH_HIS_TEXT':public_reader},
     'scope':'All117 CC0 and119 reader physical pages actually inspected on the exact stable final PDFs. Mathematical review, log checks, and geometric bounds remain separate evidence.',
     'previous_visual_receipt':str(previous),'previous_visual_receipt_sha256':sha(previous)}
save(old,out)
save(R/'records/REGULAR_CC0_FINAL_VISUAL_REVIEW.json',root)
shutil.copyfile(reader_path,R/'records/REGULAR_READER_FINAL_VISUAL_REVIEW.json')
print(json.dumps({'CC0_pages':117,'reader_pages':119,'result':'passed','receipt_sha256':sha(old)}))
