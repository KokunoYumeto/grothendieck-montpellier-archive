"""Append exact manuscript-image reads without changing supplied texts."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json

R=Path(__file__).resolve().parents[1]
W=R.parent
now=datetime.now(timezone.utc).isoformat()
who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV root'
out=R/'records/sources/BASIS_AND_COTE119_ROOT_IMAGE_READS.json'
assert not out.exists()
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
uses={
66:r'Equations (170)–(175): signed-edge cofaces and ordered-frame maps for \(2=0\) and \(2\ne0\).',
67:r'Equation (176), the cancelled untyped clique criterion, and the explicit assertion including \(\mathbb Z\). The original image confirms this wording; the chapter coefficient proof corrects that case.',
68:r'Equation (178): equality of determinant types forces both basis coordinates to lie in \(\{1,-1\}\). The complete short coefficient proof was read.',
74:r'Actual-vector triangles: every basis edge has its unique third vertex; edge-to-face and determinant-type maps.',
75:r'The actual-vector determinant-type criterion holds for \(2=0\); the zero-sum requirement and the role of antipodality are explicit.',
81:r'Unit-equivariant frame fixing and elementary matrix moves; the additive generation by \(A^\times\) assumption is visible.',
82:r'The marginal verification question, proposed global reconstruction, partial additions in equation (21), and unit equivariance in equation (22).',
83:r'The abelian presentation in equations (23)–(24), its exactness question and the explicitly mentioned higher-rank question.',
84:r'Prime-ring linearity for \(\mathbb Z\) and \(\mathbb Z/n\mathbb Z\), and the asserted preservation of triangles by every additive automorphism, tested by the chapter finite-field example.'
}
reads=[]
for n,use in uses.items():
    p=W/f'source_tome/his_french/79/79_scan{n:03d}.tex'
    reads.append({'cote':79,'physical_pdf_page':n,'archive_page':n-1,
      'supplied_text':str(p.relative_to(W)),'text_sha256':sha(p),
      'actual_read':'Complete supplied transcription and complete original page image viewed; mathematical claims and formulas compared. No blanket decipherment of every uncertain cancelled word is asserted.',
      'mathematical_use':use})
image119=W/'source_telegrams/004/cote119/119_scan018.jpg'
text119=image119.with_suffix('.tex')
reads.append({'cote':119,'physical_pdf_page':18,'archive_page':17,'typescript_page':15,
 'image_sha256':sha(image119),'text_sha256':sha(text119),
 'actual_read':'Complete original JPEG and supplied TeX compared by root.',
 'mathematical_use':r'The page states Belyi ramification over \(0,1,\infty\), reports the Deligne letter and gives Grothendieck’s combinatorial interpretation. It contains no proof of Belyi’s theorem.',
 'transcription_flag':'The image has a space in “dingue en effet”; the supplied TeX joins the first two words. The mathematical statement agrees.'})
out.write_text(json.dumps({'read_by':who,'at':now,
 'cote79_original_url':'https://grothendieck.umontpellier.fr/79.pdf',
 'cote79_original_sha256':sha(W/'work_analysis/human_source_cache/grothendieck_79.pdf'),
 'source_images_excluded_from_deliverables':True,'reads':reads},ensure_ascii=False,indent=2)+'\n')
scope=R/'records/READING_SCOPE.tsv'
with scope.open(newline='') as f:
    rows=list(csv.DictReader(f,delimiter='\t'))
for n,use in uses.items():
    filename=f'79_scan{n:03d}.tex'
    match=[r for r in rows if r['cote']=='79' and r['scan']==str(n)]
    if match:
        row=match[0]
        row['read_scope']+=' Root subsequently read the complete original physical PDF page and the supplied text on '+now+'.'
        row['mathematical_use']=use
        row['reading_flag']='Original image comparison at the stated physical/archive page; the exact mathematical correction is given in Chapter4.'
        row['checked_by']+='; '+who
    else:
        rows.append({'cote':'79','scan':str(n),'page_file':filename,
          'read_scope':'Complete supplied French text and original manuscript image, physical PDF page '+str(n)+', archive page '+str(n-1)+'.',
          'mathematical_use':use,
          'reading_flag':'Original image comparison; cancelled and uncertain words retain their supplied notation.',
          'source_sha256':sha(W/'source_tome/his_french/79'/filename),'checked_by':who})
rows.append({'cote':'119','scan':'18','page_file':'119_scan018.tex',
 'read_scope':'Complete original JPEG and supplied text, physical18/archive17/typescript15.',
 'mathematical_use':reads[-1]['mathematical_use'],
 'reading_flag':reads[-1]['transcription_flag'],'source_sha256':sha(text119),'checked_by':who})
with scope.open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t');w.writeheader();w.writerows(rows)
flags=R/'READING_FLAGS.tsv'
with flags.open(newline='') as f:
    rows=list(csv.DictReader(f,delimiter='\t'))
rows.append({'cote':'119','page_file':'119_scan018.tex','line':'8',
 'transcription_has':'dingueen effet','likely_reading':'dingue en effet',
 'why':'Complete original JPEG read: a word space is visible. Supplied text preserved unchanged. This spacing issue does not alter the mathematical statement.',
 'how_sure':'confirmed from original image'})
with flags.open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t');w.writeheader();w.writerows(rows)
for filename in ['PROGRESS_LEDGER.md','REPORT.md']:
    p=R/filename
    p.write_text(p.read_text().replace('Chapter4','Chapter 4').replace('Its26','Its 26').replace('telegram002(c)','telegram 002(c)'))
print(json.dumps({'read_pages':len(reads),'receipt':str(out.relative_to(R))}))
