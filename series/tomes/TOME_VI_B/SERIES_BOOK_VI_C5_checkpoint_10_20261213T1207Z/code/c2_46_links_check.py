from c2_ch36 import *
import fitz
D=A/'C2_production46b'
v=[]
for name,id in (('TOME','CC0'),('TOME_WITH_HIS_TEXT','reader')):
 f=fitz.open(D/(name+'.pdf'))
 for z in read(D/'STATEMENTS.tsv'):
  page=int(z[id])+82
  t=f[page-1].get_text()
  no=z['number']
  print(id,no,page,next((x for x in t.splitlines() if no in x),'MISSING'))
  assert re.search(r"(?:Counterexample|Proposition|Corollary|Lemma|Theorem)\s+"+re.escape(no)+r"\s*\(",t),no
  v.append(dict(edition=id,result=no,pdf_page=page,folio=z[id],check='Number on reported page'))
 for n in ['300307','300309','300320']:
  lib=next(x for x in read(Path('input/B/index/LIBRARY.tsv'))if x['eid']=='E:SA32:C-SA32-'+n)
  finds=[(i+1,y['uri']) for i in range(len(f)-100,len(f))for y in f[i].get_links()if y.get('uri','').endswith(n)]
  print(id,lib['library_number'],finds)
  assert finds and all(url==lib['url']for i,url in finds)
  v.append(dict(edition=id,result=lib['library_number'],pdf_page=finds[0][0],folio=finds[0][0]-82,check='Exact destination '+lib['url']))
write(D/'PAGE_CHECK.tsv',v)
