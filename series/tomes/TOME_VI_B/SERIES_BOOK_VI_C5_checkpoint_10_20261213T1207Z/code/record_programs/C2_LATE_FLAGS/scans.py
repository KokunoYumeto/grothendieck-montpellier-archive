"""Montpellier 157-3 targeted readings, 11 December 2026 UTC. GPT-6 Astra (OpenAI), ChatGPT Pro mode
(project attribution), SERIES_BOOK_VI_C2, TOME_VI_B, blind31. PDF in memory. Renders temporary.
"""
import fitz,subprocess,hashlib,datetime,csv,tempfile
from pathlib import Path
p=Path(__file__).resolve().parent
d=Path(tempfile.mkdtemp(prefix='flags31_'))
print(d,flush=True)
url='https://grothendieck.umontpellier.fr/157-3.pdf'
data=subprocess.check_output(['curl','-fsSL','--max-time','100',url])
sha=hashlib.sha256(data).hexdigest()
assert sha=='32a011404755f0833bbf62b84f3c774b0d743e59a223740ded9ac5b4affb3b5b'
print(datetime.datetime.now(datetime.timezone.utc),len(data),url,sha)
with fitz.open(stream=data,filetype='pdf') as doc,(p/'SCANS.tsv').open('w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n')
 w.writerow('page pdf_url pdf_sha256 jpg_sha256'.split())
 for n in (182,209,210,213,214,216,217,218,*range(281,297),299,300,308,309,310):
    page=doc[n-1]
    z=(1370 if n in (281,282,283,286,288,292,293,299,300,308,309,310) else 1100)/page.rect.height
    a=page.get_pixmap(matrix=fitz.Matrix(z,z),colorspace=fitz.csGRAY).tobytes('jpg',jpg_quality=85)
    (d/f'{n}.jpg').write_bytes(a)
    w.writerow([n,url+'#page='+str(n),sha,hashlib.sha256(a).hexdigest()])
