"""Check the Chapter 32/33 source receipts against the 11 December retrievals.
Run from the workspace root, with b, d, input and runtime/sources mounted.
A changed site or edition may produce a different digest. A mismatch is
reported without altering the historical files. Verifying the file digests
does not establish any claim made in the book.
"""
import hashlib,re,csv,json
from pathlib import Path
import html,io
def tag(k):
 s=(files/k).read_text(errors='replace')
 return html.unescape(' '.join(re.sub('<[^>]+>',' ',s).split()))
files=Path('runtime/sources')
r32=Path('b/records/C2_32')
r33=Path('b/records/C2_33')
def rows(p):
 with open(p) as f:return list(csv.DictReader(f,delimiter='\t'))
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,h,rows):
 # Reconstruct in a buffer and verify the historical file without changing it.
 with io.StringIO() as fh:
  w=csv.writer(fh,delimiter='\t',lineterminator='\n')
  w.writerow(h)
  w.writerows(rows)
  assert fh.getvalue()==p.read_text(),p
  print(p,len(rows),'rows matched')
rec32=rows(r32/'bibliography_reconciliation.tsv')
def write_receipts(p,d):
 rows=[]
 for key,reading in sorted(d.items()):
  bib,loc=reading
  if key.startswith('input/'):
   path=Path(key)
   rows.append([bib,key,'supplied source',digest(path),path.stat().st_size,'',loc])
   continue
  m=json.loads((files/(key+'.json')).read_text())
  status='PDF' if m['pdf_pages'] else 'HTML'
  if m['bytes']:
   assert digest(files/key)==m['sha256']
  else:
   assert key in ['KKprinted','Hochster46']
   status='read in web PDF viewer only, file unavailable for digest'
  rows.append([bib,m['url'],status,m['sha256'],m['bytes'] or '',m['pdf_pages'] or '',loc])
 save(p/'SOURCE_RECEIPTS.tsv',['key','source','format','sha256','byte_count','pdf_pages','pages_or_locus'],sorted(rows))
 assert all(r[0] and r[6] for r in rows)
loci={r['restored_key']:(r['key'],r['original_locators']) for r in rec32}
renames={'CisinskiSA42':'input/B/library/Cisinski2010D/Cisinski2010D.txt','BauesSA42':'input/B/library/Baues1989/Baues1989.txt','TotalAI47':'input/B/our_papers/public/2611.01026v1/exact_total_filtered_small_categories.tex','Bass44':'BassALT','Cohn45':'CohnALT'}
loci={renames.get(k,k):v for k,v in loci.items()}
loci['KSSjournal']=('KSSA42','Printed §1, p.229')
loci['KSSA42']=('KSSA42','arXiv v2, Example 2.1, p.2')
loci['BRjournal']=loci['BR44']
loci['BR44']=('BR44','Author version p.7, Theorem 3.1')
loci['KKprinted']=('KKSA42','Print pp.119–120, 124–125, 129–130. Theorems 1.1, 1.3, 1.5, 3.6 and Corollaries 1.6, 5.4')
loci['KKSA42']=('KKSA42','Author preprint v3, introductory results pp.2–3, including arXiv Corollary 1.6')
loci['BHS44']=('BHS44','Author preprint, Example 5.7, p.13. Print p.760 inherited')
loci['Lazard45']=('Lazard45','Chapter I, Theorem 1.2, p.84')
loci['XII']=('GrothendieckDerivateursXII','Version of 7 December 2002, print pp.71–72, 74–85, 103. See SECTIONS_10_11_19.md')
loci['XIIApp']=('GrothendieckDerivateursAppendix','Version of 20 June 2003, print pp.7–13, notes 5–10')
loci['Hatcher2002']=('Hatcher2002','§§10, 11, 19. Theorem 1.20 p.43, Example 2.38 p.142, pp.149–150, Theorem 2C.5 p.182, Corollary 4.33 pp.367–368, Proposition A.1 p.520, Theorem A.6 p.524')
for k in sorted(files.glob('tag????')):
 if k.name=='tag04VB':continue
 loci[k.name]=('Stacks45',tag(k.name).split('—')[0])
loci['kerodon00S6']=('Kerodon',tag('kerodon00S6').split('—')[0])
loci['GoerssJardine22']=('GoerssJardine22','III, Corollary 2.3 p.149. IV, Lemma 5.2 pp.234–235, identity specialization p.236')
loci['input/B/library/D11_C2_Quillen1973/D11_C2_Quillen1973.txt']=('Quillen1973','§1, Theorem A and dual, book p.93')
loci['XIIc']=('GrothendieckDerivateursXIIc33','Version of 30 March 2003, XII, VI, no.4, print pp.138–139, manuscript pp.215–218')
loci['Hatcher2002']=('Hatcher2002','Theorems 1.20 p.43, 1A.4 p.85, 2C.5 p.182, 4.41 p.376 and A.6 p.524, Examples 1.45 p.77 and 2.38 p.142, Propositions 1B.9 p.90 and A.1 p.520, Corollary 4.33 pp.367–368, pp.76–77, 149–150, 312')
write_receipts(r32,loci)
assert len({r['key'] for r in rec32}-{t[0] for t in loci.values()})==0
keys={'HSFB42':'HopkinsSmith1998','GrothendieckDerivateursXII':'GrothendieckDerivateursXIIc33'}
loc33={'HSFB42':'Theorem 2 case (iii), print p.2. Additional comparison to Theorem 7 p.3, §1.2 p.11','CisinskiCatLRChains29':'30 July 2026. Definitions 7.4.6 and 7.4.12 pp.360–361, 365–366 and Theorem 7.5.18 p.380','Lurie2009HigherTopos':'Corollary 3.3.4.6 p.221 and Propositions 5.5.4.15–16 pp.482–483','Hatcher2002':'Theorem 4.8 p.349','HatcherSerreSS':'Theorem 1.3 p.8','MazelGee2019Universality':'Theorem 3.8 and Proposition 3.9 p.3240','Bousfield1975Integral':'Proposition 4.1 p.136','LurieHA2017':'Lemma 4.8.4.2 p.731 and Corollary 7.2.1.23 p.1237','GrothendieckDerivateursXVI':'18 March 2019. Ms.36, 38–39, 60, print pp.22–24, 34','GrothendieckDerivateursXII':'30 March 2003, part c. Ms.215–218, 240–242, print pp.138–139, 155–156, nn.128–130','Cisinski2006':'Theorem 4.2.15 and Remark 4.2.16 pp.186–187, Corollary 9.2.15 and Proposition 9.2.17 pp.369–370','Maltsiniotis2020':'Definition 3.2.1 and Proposition 3.2.3 pp.159–160, Theorem 3.2.15 and Remark 3.2.19 pp.163–165'}
d={('input/B/library/'+k+'/'+k+'.txt' if k in ['Cisinski2006','Maltsiniotis2020'] else 'XIIc' if k=='GrothendieckDerivateursXII' else k):(keys.get(k,k),v) for k,v in loc33.items()}
for cote,sheets,k in [('157-3','265 266 267 268 290 291','GrothendieckDerivateursXII'),('157-4','312 314 315 336','GrothendieckDerivateursXVI')]:
 for sheet in sheets.split():
  d['input/B/his_french/'+cote+'/'+cote+'_scan'+sheet+'.tex']=(keys.get(k,k),'Transcribed sheet '+sheet)
write_receipts(r33,d)
items=[]
for l in (r33/'components/scope.txt').read_text().splitlines():
 if not l.strip():continue
 label,t,stmt,refs=l.split('|')
 for k in refs.split():items.append([label,k,keys.get(k,k),loc33[k]])
assert len(set(r[0] for r in items))==22
save(r33/'bibliography_reconciliation.tsv',['printed_label','scope_key','key','locus_or_background'],items)

extra=json.loads((files/'BHSjournal.json').read_text())
assert digest(files/'BHSjournal')==extra['sha256']
assert extra['sha256'] in (r32/'BIBLIOGRAPHY_READING.md').read_text()
print('BHS44 printed text digest matched')
