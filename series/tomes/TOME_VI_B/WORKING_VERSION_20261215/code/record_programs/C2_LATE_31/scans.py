"""Montpellier facsimile, 11 December 2026 UTC. GPT-6 Astra (OpenAI), ChatGPT Pro mode
(project attribution), SERIES_BOOK_VI_C2, TOME_VI_B, blind31. Transient review images only.
"""
import fitz,subprocess,hashlib,datetime,csv
from pathlib import Path
p=Path(__file__).resolve().parent
d=p/'temp'
d.mkdir(exist_ok=True)
url='https://grothendieck.umontpellier.fr/157-3.pdf'
data=subprocess.check_output(['curl','-fsSL','--max-time','100',url])
sha=hashlib.sha256(data).hexdigest()
print(datetime.datetime.now(datetime.timezone.utc),len(data),url,sha)
with fitz.open(stream=data,filetype='pdf') as doc,(p/'SCANS.tsv').open('w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n')
 w.writerow('page pdf_url pdf_sha256 jpg_sha256'.split())
 for n in (129,200,312,313,314,315,316,322,323,324,325,326):
    page=doc[n-1]
    z=(1540 if n in (313,315,316,323) else 1075)/page.rect.height
    a=page.get_pixmap(matrix=fitz.Matrix(z,z),colorspace=fitz.csGRAY).tobytes('jpg',jpg_quality=85)
    (d/f'{n}.jpg').write_bytes(a)
    w.writerow([n,url+'#page='+str(n),sha,hashlib.sha256(a).hexdigest()])
