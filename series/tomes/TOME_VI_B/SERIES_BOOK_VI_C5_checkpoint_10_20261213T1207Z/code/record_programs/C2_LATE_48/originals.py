"""Inspect paper pages through pipes. Only receipts persist."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime,timezone
import hashlib,re,subprocess as sp,csv,sys
D=Path(__file__).resolve().parent
data={
'Levy48':(['https://arxiv.org/pdf/2510.00262v1','https://arxiv.org/pdf/2510.00262'],[3,4,5],'Definition 1.4, Theorem 1.5 p. 3, both proofs pp. 4–5.'),
'MatG48':(['https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/Mathew-Galois.pdf'],[96,97,98,99],'Definition 7.7, Proposition 7.8 pp. 498–499, regular action p. 500.'),
'MatG48v2':(['https://arxiv.org/pdf/1404.2156v2','https://arxiv.org/pdf/1404.2156'],[64,65],'Definition 7.7, Proposition 7.8 pp. 64–65.'),
'MNN48':(['https://arxiv.org/pdf/1507.06869v2','https://arxiv.org/pdf/1507.06869'],[39,40,46],'Definition 7.1 and Example 7.3 p. 39, Remark 7.34 p. 46.'),
'DFR48':(['https://math.huji.ac.il/~farjoun/dwyer%20Ravanel%20farjoun.pdf','https://www.ams.org/proc/1999-127-06/S0002-9939-99-05194-1/S0002-9939-99-05194-1.pdf'],[1,2,3,4],'Orientation p. 1855, Theorem 3 p. 1856, Lemmas 4–6 and proof pp. 1857–1858.'),
'Bousfield1997':(['https://webhomes.maths.ed.ac.uk/~v1ranick/papers/bous1.pdf','https://www.maths.ed.ac.uk/~v1ranick/papers/bous1.pdf'],[26,27],'Transitional dimension and Theorem 10.2(i), p. 1346.')}
def fetch(key):
    urls,pages,locus=data[key]
    for url in urls:
        obj=sp.run(['curl','-fsSL','--max-time','25',url],stdout=sp.PIPE).stdout
        if obj.startswith(b'%PDF'):break
    else:return key,None,'Failed'
    raw=sp.run(['pdftotext','-layout','-','-'],input=obj,stdout=sp.PIPE).stdout.decode().split('\f')
    info=[key,url,'PDF',hashlib.sha256(obj).hexdigest(),len(obj),len(raw)-1,locus]
    out=[key+' '+url+' '+str(len(raw)-1)+' '+datetime.now(timezone.utc).isoformat()]
    for i in pages:
        if i>len(raw):continue
        text=raw[i-1]
        if len(text.strip())<200:
            img=sp.run(['pdftoppm','-png','-r','180','-singlefile','-f',str(i),'-l',str(i),'-'],input=obj,stdout=sp.PIPE,check=True).stdout
            text=sp.run(['tesseract','stdin','stdout'],input=img,stdout=sp.PIPE,check=True).stdout.decode()
        out.append(str(i)+' '+text.strip()[:75])
        if len(sys.argv)>1:
            out.append(text)
        else:
            out.append('\n'.join(x.strip() for x in text.splitlines() if re.search(r'7\.8|7\.7|7\.1\.|7\.3\.|1\.5\.|1\.4\.|10\.2|unipotent|localizing|Theorem 3|transitional',x,re.I))[:510])
    return key,info,'\n'.join(out)
with ThreadPoolExecutor(4) as workers:
    rows=list(workers.map(fetch,sys.argv[1:] or list(data)))
for k,info,text in rows:print(text)
if not sys.argv[1:]:
    with (D/'SOURCE_RECEIPTS.tsv').open('w') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(['key','source','format','sha256','byte_count','pdf_pages','pages_or_locus'])
        w.writerows(info for k,info,text in rows if info)
