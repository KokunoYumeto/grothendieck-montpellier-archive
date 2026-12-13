"""Pin the opened ACMV primary outside the deliverable and render its locators."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,urllib.request
import fitz
R=Path(__file__).resolve().parents[1]
out=R/'records/CH04_CODIM2_ACMV_PRIMARY_RECEIPT_2026-12-06.json'
assert not out.exists()
cache=Path('/tmp/tome_ch04_codim2_primary_20261206');cache.mkdir(exist_ok=True)
url='https://api.algebraicgeometry.nl/Article/19846/2023-1-003.pdf'
data=urllib.request.urlopen(url,timeout=60).read();assert data.startswith(b'%PDF-')
pdf=cache/'acmv_regular_2023.pdf';pdf.write_bytes(data)
doc=fitz.open(pdf);assert len(doc)==43
images=[]
for printed in [104,105,110,113,114]:
    page=doc[printed-87];path=cache/f'acmv_p{printed}.png'
    page.get_pixmap(matrix=fitz.Matrix(1.3,1.3),alpha=False).save(path)
    images.append({'printed_page':printed,'pdf_index':printed-87,'path':str(path),'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'status':'rendered; actual display/review not yet recorded'})
receipt={'utc':datetime.now(timezone.utc).isoformat(),'source':'Achter, Casalaina-Martin and Vial (2023), A functorial approach to regular homomorphisms, Algebraic Geometry 10(1),87--129','url':url,'raw_cache':str(pdf),'raw_bytes':len(data),'raw_sha256':hashlib.sha256(data).hexdigest(),'images':images,'root_prior_text_read':'Definitions4.1--4.2 p103; Proposition4.4 and Lemma4.7 pp104--105 with field-case proof ending p106; Proposition5.1 p110; Theorem5.10 and proof p113; Theorem6.1 and proof p114. Exact web refs in the separate root postfreeze review.','inside_deliverable':'Only this program and provenance/analysis receipts; raw primary, text extraction and renders remain outside.'}
out.write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({'utc':receipt['utc'],'raw_sha256':receipt['raw_sha256'],'bytes':len(data),'rendered_pages':[x['printed_page'] for x in images]},indent=2))
