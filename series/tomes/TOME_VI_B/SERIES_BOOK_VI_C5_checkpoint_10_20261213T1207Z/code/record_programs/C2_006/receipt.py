"""Verify source fingerprints and create a non-verbatim routing note on dependencies."""
from base import *
import sys,subprocess,fitz
rows=list(table(here/'SOURCE_RECEIPTS.tsv'))
keys=set(r['key'] for r in rows)
for r in rows:
 if r['key']=='GabrielZisman1967':r['pages_or_locus']='Chapter I, 1.1 and Lemma 1.2 pp. 6–7. PDF ordinal 8.'
for key,locus in [('Cisinski2006','Propositions 2.1.39 and 2.3.19, Theorems 5.2.15 and 6.1.18. OCR lines 10555ff, 12451ff, 23181ff and 24823ff.'),('Maltsiniotis2020','Proposition 1.1.21 and Example 1.1.30, pp. 25, 28. OCR lines 2475ff and 2747ff.'),('Thomason1980','Definition 4.1, Theorem 4.9, Corollary 5.5. Also Chapter 36 source check and C2_LATE_CHOICES receipt.')]:
 p=Path('input/B/library')/key/(key+'.txt')
 if key not in keys:rows.append(dict(key=key,source=str(p),format='supplied text',sha256=sha(p),byte_count=p.stat().st_size,pdf_pages='',pages_or_locus=locus))
if 'Groth2012v2' not in keys:
 rows.append(dict(key='Groth2012v2',source='https://arxiv.org/pdf/1112.3840v2',format='PDF',sha256='f38b404a3dc27f185c1963173d36a49b5cbd4bfb9744fa41b68e301718edd291',byte_count=756278,pdf_pages='',pages_or_locus='Theorem 1.34 and Proposition 1.36 pp. 24–25. Combinatorial hypothesis explicit.'))
for r in rows:
 if r['source'].startswith('https:'):
  if '--groth' in sys.argv and r['key']=='Groth2012v2':
   a=subprocess.check_output(['curl','-fsSL','--max-time','30',r['source']])
   assert hashlib.sha256(a).hexdigest()==r['sha256']
   d=fitz.open(stream=a,filetype='pdf')
   r['pdf_pages']=len(d)
   for s in ('Theorem 1.34.','Proposition 1.36.'):
    assert s in d[23].get_text()
    print(s,d[23].get_text().split(s)[1][:110])
 else:assert sha(r['source'])==r['sha256']
put('SOURCE_RECEIPTS.tsv',rows)
sources=[]
for i,ns in [(2,[307,318,324,338,340,347,353,354,362,363,364,367]),(4,[40,225,323,334,335,336,337,339,341,344,345,346,352,353,354,355,356,357,358,363,369,370,371,382,385,387,388,389,392,394,398,399,400,401,404,407])]:
 for n in ns:
  p=Path('input/B/his_french')/f'157-{i}'/f'157-{i}_scan{n:03}.tex'
  sources.append(dict(cote=f'157-{i}',scan=n,file=str(p),sha256=sha(p) if p.is_file() else 'missing',lines=len(p.read_text().splitlines()) if p.is_file() else 0))
assert [r['scan']for r in sources if r['sha256']=='missing']==[370,401]
put('FRENCH_LOCATORS.tsv',sources)
print('verified hashes for supplied excerpts',len(sources)-2)
