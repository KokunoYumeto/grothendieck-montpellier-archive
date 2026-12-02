import fitz,json,hashlib
from pathlib import Path
O=Path('/workspace/scratch/11746215f628/final_work');R=O/'reports/motives_visual';R.mkdir(exist_ok=True)
selection={
 'AR156-3_EN_reading':[1,2,6,9,16,22,28,30,37,38,43,45,46,47],
 'AR156-3_EN_full':[1,2,6,8,13,16,30,47,51,66,71,84,93,97,98,99,104,115,116,117],
 'AR13_FR_lecture':[1,2,6,7,10,16,20,28,29,36,37,42,45,46,51,52,53],
 'AR13_FR_complet':[1,2,6,7,8,16,17,31,34,54,57,77,83,97,105,106,107,117,124,125,126]}
meta=[]
for b,ns in selection.items():
 p=O/(b+'.pdf');doc=fitz.open(p)
 for n in ns:doc[n-1].get_pixmap(matrix=fitz.Matrix(1.35,1.35),alpha=False).save(R/f'{b}_p{n:03}.png')
 meta.append({'edition':b,'pdf_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'physical_pages':len(doc),'rendered_pages':ns,'actually_viewed_pages':[],'findings':[]})
(R/'selection.json').write_text(json.dumps(meta,indent=2)+'\n')
print('Rendered',sum(len(ns) for ns in selection.values()),'selected pages')
