"""Render exact primary pages outside the deliverable; retain only identities."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,fitz
R=Path(__file__).resolve().parents[1]
D=Path('/tmp/tome_kashiwara_kawai_primary_v1_20261207')
P=D/'Kashiwara_Kawai_PRIMS_23_1987.pdf'
def ident(p):return {'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
assert ident(P)=={'bytes':7269040,'sha256':'35e9d75fdf495eec111fbf0beb575c55b86171081e0d51fed78d2924ff214d21'}
doc=fitz.open(P);rows=[]
for number in range(6,10):
 out=D/f'primary_printed_{345+number}.png';assert not out.exists()
 doc[number].get_pixmap(matrix=fitz.Matrix(1.3,1.3)).save(out)
 rows.append({'physical_page':number+1,'printed_page':345+number,'external_path':str(out),**ident(out)})
receipt={'actual_rendered_utc':datetime.now(timezone.utc).isoformat(),'source_pdf':ident(P),'images':rows,
 'scope':'Rendered primary-source pages only; actual visual reading is separately recorded. Source PDF and its page images stay outside every deliverable.'}
out=R/'records/CH04_CONVEXITY_PRIMARY_RENDER_RECEIPT_V1_20261207.json';assert not out.exists()
out.write_text(json.dumps(receipt,indent=2)+'\n');print(json.dumps(receipt,indent=2))
