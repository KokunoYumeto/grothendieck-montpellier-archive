"""Consult the cited editions directly without retaining external source copies."""
import subprocess as sp
import csv,hashlib,json,sys
from pathlib import Path
from datetime import datetime,timezone
from concurrent.futures import ThreadPoolExecutor
D=Path(__file__).resolve().parent
jobs=[
 ('QuillenLinear33','https://aareyanmanzoor.github.io/assets/books/homotopical-algebra-dyslexic.pdf',[19],'Chapter 1 §1.1, The axioms, Definition 1.1.4 of path object and right homotopy p. 19. Linked dyslexic edition.'),
 ('Thomason1980','https://www.numdam.org/item/CTGDC_1980__21_3_305_0.pdf',[15,16,17,18],'CM5 pp. 318–320 and Theorem 4.9 p. 321.'),
 ('Maltsiniotis2020','https://webusers.imj-prg.fr/~georges.maltsiniotis/ps/prstnewprov2020.pdf',[165,166,170,171],'Proposition 3.2.3, Corollary 3.2.4, Proposition 3.2.16 and Remark 3.2.19, pp. 159–160, 164–165.')]
def lookup(job):
    key,url,numbers,at=job
    data=sp.run(['curl','-fsSL','--max-time','25',url],stdout=sp.PIPE).stdout
    if not data.startswith(b'%PDF'):
        print('Failed',key);return None
    pages=sp.run(['pdftotext','-layout','-','-'],input=data,stdout=sp.PIPE).stdout.decode().split('\f')
    print(key,len(data),hashlib.sha256(data).hexdigest(),len(pages)-1,datetime.now(timezone.utc).isoformat())
    for n in numbers:
        p=pages[n-1]
        if key=='QuillenLinear33':
            print(n,p[:1150])
        else:
            print(key,n,p[:70].strip(),p[-60:].strip(),'\n'.join(x[:110] for x in p.splitlines() if any(k.lower() in x.lower() for k in ('CM5','theorem','factorization','3.2.3.','3.2.4.','3.2.16.','3.2.19.','proper','lisse')) )[:600])
    return [key,url,'PDF',hashlib.sha256(data).hexdigest(),len(data),len(pages)-1,at]
with ThreadPoolExecutor(3) as pool:
    checks=list(pool.map(lookup,jobs))
with (D/'PDF_RECEIPTS.tsv').open('w') as f:
    f.write((D/'SOURCE_RECEIPTS.tsv').open().readline())
    csv.writer(f,delimiter='\t',lineterminator='\n').writerows(c for c in checks if c)
