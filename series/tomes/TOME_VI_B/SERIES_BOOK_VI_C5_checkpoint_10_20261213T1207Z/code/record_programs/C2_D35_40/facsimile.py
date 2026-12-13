"""Obtain and compare a small set of reference scans of Montpellier 157-2.
Keep PNGs in a temporary folder only. Date 2026-12-11 UTC.
GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C2, TOME_VI_B, blind31.
"""
import hashlib,datetime,urllib.request,fitz,csv
from pathlib import Path
d=Path(__file__).resolve().parent
out=d/'temp';out.mkdir(exist_ok=True)
url='https://grothendieck.umontpellier.fr/157-2.pdf'
raw=urllib.request.urlopen(url,timeout=90).read()
digest=hashlib.sha256(raw).hexdigest()
print(url,len(raw),digest,datetime.datetime.now(datetime.timezone.utc))
doc=fitz.open(stream=raw,filetype='pdf')
print(len(doc))
with (d/'FACSIMILE_HASHES.tsv').open('w') as stream:
 w=csv.writer(stream,delimiter='\t',lineterminator='\n')
 w.writerow(['page','source','pdf_sha256','png_sha256','text_excerpt'])
 for n in (77,88,111,175,181,201,209,211,213,217,219,223,224,255,256,257,258):
  page=doc[n-1];img=page.get_pixmap(matrix=fitz.Matrix(1.25,1.25),alpha=False)
  data=img.tobytes('png')
  (out/f'{n}.png').write_bytes(data)
  w.writerow([n,url+'#page='+str(n),digest,hashlib.sha256(data).hexdigest(),' '.join(page.get_text().split())[:120]])
