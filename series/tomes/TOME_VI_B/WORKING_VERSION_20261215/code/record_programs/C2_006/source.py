"""Primary readings for specific method credits. In-memory PDF access, no redistribution."""
from base import *
import subprocess,fitz,base64,sys
from concurrent.futures import ThreadPoolExecutor
urls={
 'Giraud1964':('https://www.numdam.org/item/MSMF_1964__2__R3_0.pdf','Equation (5.19) p.69, Prop. 5.6 and Lemma 5.7 pp. 70–71, Remark 5.12 pp. 74–75. PDF ordinals 76–78 and 81–82.'),
 'Kelly1982Finite':('https://www.numdam.org/item/CTGDC_1982__23_1_3_0.pdf','§2.9 pp. 8–9.'),
 'GabrielZisman1967':('https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/GZ.pdf','Chapter I §§1.1–1.2.'),
 'DwyerKan1980Calculating':('https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/dwyer-kan-2.pdf','§2.1 p. 19 and §4.1 p. 22.')}
def read(k):
 u,locus=urls[k]
 a=subprocess.check_output(['curl','-fsSL','--max-time','30',u])
 d=fitz.open(stream=a,filetype='pdf')
 return a,d,dict(key=k,source=u,format='PDF',sha256=hashlib.sha256(a).hexdigest(),byte_count=len(a),pdf_pages=len(d),pages_or_locus=locus)
def main():
 if len(sys.argv)==1:
  with ThreadPoolExecutor(3)as ex:
   data=list(ex.map(read,list(urls)))
  receipts=[row[2]for row in data]
  for k in list(urls)[:2]:
   txt=Path('input/B/library')/k/(k+'.txt')
   receipts.append(dict(key=k,source=str(txt),format='OCR text',sha256=sha(txt),byte_count=txt.stat().st_size,pdf_pages='',pages_or_locus='L6159–6250, 6587–6597' if k=='Giraud1964' else 'L457–469'))
  put('SOURCE_RECEIPTS.tsv',receipts)
  for a,d,r in data:
   print(r)
   for i,p in enumerate(d):
    t=' '.join(p.get_text().split())
    if (r['key']=='Giraud1964' and 74<=i<=89) or (r['key']=='Kelly1982Finite'and i<9) or r['key']=='GabrielZisman1967' and i<19 or r['key']=='DwyerKan1980Calculating' and i<8: print(i+1,t[:90])
 else:
  k=sys.argv[1];a,d,r=read(k)
  assert r['sha256']==next(x['sha256']for x in table(here/'SOURCE_RECEIPTS.tsv') if x['key']==k)
  for n in map(int,sys.argv[2:]):
   p=d[n-1];pix=p.get_pixmap(matrix=fitz.Matrix(1.3,1.3),colorspace=fitz.csGRAY)
   print(json.dumps([n,base64.b64encode(pix.tobytes('jpg')).decode()]))
if __name__=='__main__': main()
