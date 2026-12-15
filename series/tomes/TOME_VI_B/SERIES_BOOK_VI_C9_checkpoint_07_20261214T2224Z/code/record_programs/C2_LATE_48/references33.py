"""Targeted locators for the update. No PDF or text copies saved."""
import csv,sys,subprocess as sp,datetime as dt,hashlib,re
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
d=Path(__file__).resolve().parent
bib=(d.parents[1]/"TOME_references.bib").read_text()
targets=[('Maltsiniotis2011ExactSquares',8,'§1.5.5, p. 8'),('MazelGee2019Universality',24,'Theorem 3.8, Proposition 3.9, p. 3240'),('Quillen1973',9,'§1, Theorem A, book p. 93, scan p. 85')]
def fetch(target):
    key,page,place=target
    url=re.search(r'url\s*=\s*\{([^}]+)\}',bib.split('{'+key+',')[1].split('\n}')[0]).group(1)
    data=sp.run(['curl','-fsSL','--max-time','30',url],stdout=sp.PIPE).stdout
    if data[:4]!=b'%PDF':return None,'Failed '+key
    pages=sp.run(['pdftotext','-layout','-','-'],input=data,stdout=sp.PIPE).stdout.decode().split('\f')
    def read(i):
        txt=pages[i-1]
        if len(txt.strip())<150:
            img=sp.run(['pdftoppm','-png','-r','140','-singlefile','-f',str(i),'-l',str(i),'-'],input=data,stdout=sp.PIPE,check=True).stdout
            txt=sp.run(['tesseract','stdin','stdout'],input=img,stdout=sp.PIPE,check=True).stdout.decode()
        return txt
    out=read(page)
    if key=='MazelGee2019Universality' and 'Theorem 3.8' not in out:
        for i,q in enumerate(pages,1):
            if 'Theorem 3.8' in q and '3240' in q:
                out=q
    return [key,url,'PDF',hashlib.sha256(data).hexdigest(),len(data),len(pages)-1,place,dt.datetime.now(dt.timezone.utc).isoformat()],out[:3400]
with ThreadPoolExecutor(3) as w:
    rows=list(w.map(fetch,targets))
for row,out in rows: print(row,out)
if '--write' in sys.argv:
    with (d/'CH33_SOURCES.tsv').open('w') as f:
        q=csv.writer(f,delimiter='\t',lineterminator='\n')
        q.writerow(['key','source','format','sha256','byte_count','pdf_pages','pages_or_locus','checked_utc'])
        q.writerows(row for row,out in rows if row)
