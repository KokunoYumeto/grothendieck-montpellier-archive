"""Remove two optional reader comments duplicated by the following book text."""
from pathlib import Path
from datetime import datetime,timezone
import csv,hashlib,json,fitz
R=Path(__file__).resolve().parents[1];W=R.parent/'work_analysis/profinite_chapter'
H=W/'pre_reader_comment_build';H.mkdir(exist_ok=False)
V=W/'final_visual'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def load(p):return json.loads(p.read_text())
ident=load(V/'PAGE_IDENTITY_AND_PENDING_REVIEW.json')
root=load(V/'CC0_VISUAL_REVIEW.json');reader=load(V/'READER_VISUAL_REVIEW.json')
assert root['approved'] and reader['approved']
assert root['identity_receipt_sha256']==reader['page_identity_manifest_sha256']==sha(V/'PAGE_IDENTITY_AND_PENDING_REVIEW.json')
visual={'at':datetime.now(timezone.utc).isoformat(),'scope':'Every page of the prior reader-comment build has actual visual coverage; root and writer page views remain separately dated.','pdfs':{}}
pixels={'render_scale':1.3,'pdfs':{}}
for stem,rec,rp,viewkey in [('TOME',root,V/'CC0_VISUAL_REVIEW.json','newly_actually_viewed_pages'),('TOME_WITH_HIS_TEXT',reader,V/'READER_VISUAL_REVIEW.json','newly_viewed_physical_pages')]:
    i=ident['pdfs'][stem]
    assert sha(R/(stem+'.pdf'))==i['pdf_sha256']==rec['pdf_sha256']
    assert rec[viewkey]==i['pending_new_page_views']
    allpages=sorted(rec[viewkey]+[x['current_physical_page'] for x in i['prior_identical_pages']])
    assert allpages==list(range(1,i['total_pages']+1))
    visual['pdfs'][stem]={'sha256':i['pdf_sha256'],'log_sha256':i['log_sha256'],'inspected_pdf_pages':allpages,'actual_view_receipt':str(rp.relative_to(R.parent)),'actual_view_receipt_sha256':sha(rp),'prior_identity_manifest_sha256':sha(V/'PAGE_IDENTITY_AND_PENDING_REVIEW.json')}
    pages=[]
    for n,p in enumerate(fitz.open(R/(stem+'.pdf')),1):
        pix=p.get_pixmap(matrix=fitz.Matrix(1.3,1.3),alpha=False)
        pages.append({'physical_page':n,'pixel_sha256':hashlib.sha256(pix.samples).hexdigest(),'width':pix.width,'height':pix.height,'channels':pix.n})
    pixels['pdfs'][stem]={'pdf_sha256':i['pdf_sha256'],'pages':pages}
for name,d in [('VISUAL_REVIEW.json',visual),('APPROVED_PAGE_PIXELS.json',pixels)]:
    (H/name).write_text(json.dumps(d,indent=2)+'\n')
p=R/'HIS_PASSAGES.tsv';before=sha(p)
with p.open(newline='') as f:rows=list(csv.DictReader(f,delimiter='\t'))
changes=[]
for row in rows:
    if row['id'] in ['profinite-generation','profinite-tetrahedral']:
        assert row['commentary']
        changes.append({'id':row['id'],'old_optional_commentary':row['commentary'],'new_optional_commentary':'','reason':'The following unchanged chapter paragraph already states this comparison in both editions.'})
        row['commentary']=''
assert len(changes)==2
with p.open('w',newline='') as f:
    wr=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t');wr.writeheader();wr.writerows(rows)
receipt={'at':datetime.now(timezone.utc).isoformat(),'reviewer':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV root','before_his_table_sha256':before,'after_his_table_sha256':sha(p),'changes':changes,'chapter_unchanged_sha256':sha(R/'chapters/07_profinite.tex'),'fill_his_tool_sha256':sha(R.parent/'source_tome/tools/fill_his.py'),'rule_checked':'The unchanged fill_his.py documents an empty commentary cell as no optional commentary and wraps only nonempty cells. The original French and English passage lines and the following mathematical paragraphs are unchanged.','raw_margin_note_findings':'Reader physical page224 has two source margin question marks at x432.171..436.520pt, visibly outside the body but within the page. Both come from literal margin{?} source commands and the unchanged archive.sty marginpar rule. The final bounds receipt will preserve these raw measurements separately.'}
out=R/'records/PROFINITE_READER_COMMENTARY_REPAIR.json';assert not out.exists();out.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'receipt_sha256':sha(out),'new_his_table_sha256':sha(p)},indent=2))
