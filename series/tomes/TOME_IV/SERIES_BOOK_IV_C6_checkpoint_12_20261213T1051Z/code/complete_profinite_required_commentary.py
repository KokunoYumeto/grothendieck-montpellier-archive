"""Supply the nonempty, nonrepeated comments required by tome_done.py."""
from pathlib import Path
from datetime import datetime,timezone
import csv,hashlib,json,fitz
R=Path(__file__).resolve().parents[1];W=R.parent/'work_analysis/profinite_chapter'
H=W/'pre_required_comment_build';H.mkdir(exist_ok=False)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
visual=json.loads((R/'records/build/VISUAL_REVIEW.json').read_text())
(H/'VISUAL_REVIEW.json').write_text(json.dumps(visual,indent=2)+'\n')
pixels={'render_scale':1.3,'pdfs':{}}
for stem in ['TOME','TOME_WITH_HIS_TEXT']:
    assert sha(R/(stem+'.pdf'))==visual['pdfs'][stem]['sha256']
    pages=[]
    for n,p in enumerate(fitz.open(R/(stem+'.pdf')),1):
        pix=p.get_pixmap(matrix=fitz.Matrix(1.3,1.3),alpha=False)
        pages.append({'physical_page':n,'pixel_sha256':hashlib.sha256(pix.samples).hexdigest(),'width':pix.width,'height':pix.height,'channels':pix.n})
    assert len(pages)==len(visual['pdfs'][stem]['inspected_pdf_pages'])
    pixels['pdfs'][stem]={'pdf_sha256':sha(R/(stem+'.pdf')),'pages':pages}
(H/'APPROVED_PAGE_PIXELS.json').write_text(json.dumps(pixels,indent=2)+'\n')
p=R/'HIS_PASSAGES.tsv';before=sha(p)
with p.open(newline='') as f:rows=list(csv.DictReader(f,delimiter='\t'))
comments={
 'profinite-generation':r'The manuscript\textquotesingle s question marks are retained in both transcriptions. The group of order \(256\) used in this chapter supplies a concrete test of the full-image question.',
 'profinite-tetrahedral':r'The leaf leaves the faithful quotient groups to be computed. Its four order types are retained in Theorem~\ref{thm:prof-A4}, and the two proofs identify the groups by explicit conjugation maps.'}
changes=[]
for row in rows:
    if row['id'] in comments:
        assert not row['commentary'];row['commentary']=comments[row['id']]
        changes.append({'id':row['id'],'before':'','after':row['commentary']})
assert len(changes)==2
with p.open('w',newline='') as f:
    wr=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t');wr.writeheader();wr.writerows(rows)
out=R/'records/PROFINITE_REQUIRED_COMMENTARY_COMPLETION.json';assert not out.exists()
d={'at':datetime.now(timezone.utc).isoformat(),'reviewer':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV root','reason':'The unchanged completion checker requires nonempty commentary even though fill_his permits empty optional cells. These two short comments give source-reading context without repeating the immediately following mathematical paragraphs.','changes':changes,'before_his_table_sha256':before,'after_his_table_sha256':sha(p),'chapter_unchanged_sha256':sha(R/'chapters/07_profinite.tex'),'admission_unchanged_sha256':sha(R/'records/PROFINITE_ADMISSION_RECEIPT.json'),'new_mathematical_events':0,'scope':'Reader-only commentary completion after admission. Original French and English source lines, every chapter statement and proof, CC0 pagination and authoritative status tables are unchanged.'}
out.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(d,ensure_ascii=False,indent=2))
