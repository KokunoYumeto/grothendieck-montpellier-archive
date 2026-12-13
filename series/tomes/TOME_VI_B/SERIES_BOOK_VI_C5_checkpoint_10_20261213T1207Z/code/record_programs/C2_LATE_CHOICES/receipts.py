"""Primary references and sheet collation. From project workspace, python -B b/records/C2_LATE_CHOICES/receipts.py"""
import hashlib,json,csv,re
from read_images import ns
from pathlib import Path
out=Path(__file__).resolve().parent
def digest(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def write(file,header,rows):
 with open(out/(file+'.tsv'),'w') as f:
  for r in [header,*rows]:
   assert len(r)==len(header)
   print(*r,sep='\t',file=f)
def pdf(k,u,h,b,p,where):return [k,u,'PDF',h,b,p,where]
originals=[pdf('Montpellier157-3','https://grothendieck.umontpellier.fr/157-3.pdf','32a011404755f0833bbf62b84f3c774b0d743e59a223740ded9ac5b4affb3b5b',144168556,356,'XII and appendix. See SCANS.tsv.'),pdf('Montpellier157-4','https://grothendieck.umontpellier.fr/157-4.pdf','b4ee7c61575e75a814622f0ab285ab66fadb986affc637273a5a993256ecb11d',169177193,409,'XV and XVI. See SCANS.tsv.')]
scans=[]
for k,nsheet in ns.items():
 for n in nsheet:
  ref='157-%d'%k
  p=Path('input/B/his_french')/ref/(ref+'_scan%03d.tex'%n)
  pages=re.findall(r'\\mspage\{(.*)\}',p.read_text())
  scans.append([ref,n,originals[k-3][1]+'#page='+str(n),','.join(pages),str(p.relative_to('input/B')),digest(p),'image and supplied transcription'])
write('SCANS',['cote','pdf_page','url','mspage_in_transcription','sheet','sha256_transcription','comparison'],scans)
extra=[
pdf('PursuingStacks134Hot','https://arxiv.org/pdf/2111.01000v2','7336e9d27fdfb35e19cb76db93aeb9eaeaf29b32fdf0142c43a8be071c0329bc',4035284,528,'§48 Remark on p.132, after Comp(I), PDF p.143. Parallel only.'),
pdf('BrownBiloc33','https://pi.math.cornell.edu/~kbrown/scan/1973.0186.pdf','b2dd710f80d0a31e26906ac38fc4877fda8698521325a90d7e89588376ccc681',5282440,40,'I §1 pp.421–422, PDF 3–4. Proof ends on p.421.'),
pdf('RadulescuWk27','https://arxiv.org/pdf/math/0610009v4','06562a3314059cb89f3a95a0961a63c2d561de68e4041fdfd9e592ba5ad4b37d',1366873,160,'§1 Definition 1.1.1, Lemmas 1.3.3 and 1.4.1–3, pp.2,5–10, PDF 10,13–18.'),
pdf('SegalMC','https://www.numdam.org/item/PMIHES_1968__34__105_0.pdf','10d84b6de849398e59128ee2dd2db4d63e5414ffbb9a7ac9e16dfb8c74b9245d',1086636,'9','Proposition 2.1 and proof, p.106.'),
pdf('Quillen1973','https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/Quillen-Higher-I.pdf','5d2db42d3fec06156da4e6f6d5a85fb9a04358df59141d3abe74a57b815bae04',4647407,63,'§1 Proposition 2, book p.92. Rochester scan p.84, PDF 8.'),
pdf('Thomason1980','https://www.numdam.org/item/CTGDC_1980__21_3_305_0.pdf','83f7b85ebbf92db8bcd69cfd0e0802eab6a767e681dd23d6e06c3afb2639baf7',1339436,21,'Definition 4.1, Propositions 4.2–3 and Corollary 4.4 pp.313–314, PDF 10–11.')]
assert extra[3][3]==digest('input/mc/SegalMC.pdf')
for k,where in [('GoerssJardine22','IV §5 p.235, Lemma 5.2 and formula (5.3).'),('Hatcher2002','Theorems 3.2, 3.15, Example 3.16, §3.H, Theorems 4.32 and 4.41 pp.195,216–217,328,333–334,366,376.')]:
 p=Path('runtime/sources')/k
 m=json.loads(p.with_suffix('.json').read_text())
 assert digest(p)==m['sha256']
 extra.append(pdf(k,m['url'],m['sha256'],m['bytes'],m['pdf_pages'],where))
for k,p,l in [('BauesSA42','Baues1989','2160–2257,2373–2415,2703–2908'),('Quillen1973','D11_C2_Quillen1973','1325–1365'),('Thomason1980','Thomason1980','485–521')]:
 q=Path('library')/p/(p+'.txt')
 src=Path('input/B')/q
 extra.append([k,str(q),'supplied text',digest(src),src.stat().st_size,'','Lines '+l+('. The PDF has its own row.' if k!='BauesSA42' else '. Supplied transcription. Diagrams incompletely represented.')])
locators={'Serre1954K47':'Exposé 1, §1 p.1-01, PDF 2. Mapping cylinder and path projection.','GrothendieckDerivateursXII':'XII, ms.78,99–100,109–110,168–169, including printed p.114.','GrothendieckDerivateursXIIc33':'XII, ms.171–201, 228–231,233–234,239–240,263–267 and 272. Notes 113–114,134,136,137.','GrothendieckDerivateursXVI':'XVI ms.3,19–22, printed pp.2 and 14–15.','GrothendieckDerivateursAppendix':'Appendix to XII, ms.1–4 and 7–10, especially retained drawing on ms.9 printed p.6.'}
for d in csv.DictReader(open('b/records/C2_LATE_LIT/SOURCE_RECEIPTS.tsv'),delimiter='\t'):
 if d['key'] in locators:
  d['pages_or_locus']=locators.pop(d['key'])
  extra.append(list(d.values()))
assert not locators
write('SOURCE_RECEIPTS',['key','source','format','sha256','byte_count','pdf_pages','pages_or_locus'],originals+extra)
print(len(scans),'paired sheets',len(originals+extra),'receipts')
