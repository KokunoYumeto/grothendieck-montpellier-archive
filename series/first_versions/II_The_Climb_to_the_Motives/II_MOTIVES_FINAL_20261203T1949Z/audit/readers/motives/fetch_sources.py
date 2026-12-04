from pathlib import Path
import urllib.request,concurrent.futures,hashlib,json
root=Path('sources_external/motives');root.mkdir(parents=True,exist_ok=True)
sources=[
('tc2022','Tannakian Categories','https://www.jmilne.org/math/xnotes/tc2022.pdf','sections 2.11, 2.21, 3.2, 4 and 6'),
('andre','Pour une theorie inconditionnelle des motifs','https://www.numdam.org/item/PMIHES_1996__83__5_0.pdf','Theorem 0.4; sections 1,4.6'),
('jannsen','Motives, numerical equivalence, and semi-simplicity','https://www.numdam.org/item/PMIHES_1992__76__131_0.pdf','Theorem 1'),
('egfs','Matroids and the integral Hodge conjecture for abelian varieties','https://arxiv.org/pdf/2507.15704v4','Theorems 1.1,1.3; Corollary1.2; section1.6'),
('es','On the degree of subvarieties on abelian varieties','https://arxiv.org/pdf/2606.31894v1','Theorem1.1; Corollary1.2'),
('egfs6','Optimality of the Prym-Tyurin construction for A6','https://arxiv.org/pdf/2512.04902v1','Theorem1.2'),
('ss','On direct summands of products of Jacobians over arbitrary fields','https://arxiv.org/pdf/2507.09821v2','Theorems1.1,1.2; Proposition3.4'),
('voisin','Cycle classes on abelian varieties and the geometry of the Abel-Jacobi map','https://webusers.imj-prg.fr/~claire.voisin/Articlesweb/abvaretcycles.pdf','Definition1.9; Proposition2.8; Theorems1.11,1.15,1.16'),
('cm','Complex Multiplication','https://www.jmilne.org/math/CourseNotes/CM.pdf','Theorem9.10; Remark9.11'),
('mf','Modular Functions and Modular Forms','https://www.jmilne.org/math/CourseNotes/MF.pdf','Theorem12.14; Corollaries12.15-12.16'),
('brown','Single-valued integration and double copy','https://arxiv.org/pdf/1810.07682v3','Definition2.6; Proposition2.9; Remark2.14'),
('bost','Some remarks concerning the Grothendieck period conjecture','https://arxiv.org/pdf/1307.1045v2','Corollary2.11; Conjecture2.12'),
('bakker','Functional transcendence of periods and the geometric Andre-Grothendieck period conjecture','https://arxiv.org/pdf/2208.05182v2','Theorem1.3; section1.1.4; section4.4'),
('mukai','Duality between D(X) and D(Xhat) with its application to Picard sheaves','https://projecteuclid.org/journals/nagoya-mathematical-journal/volume-81/issue-none/Duality-between-DX-and-DhatX-with-its-application-to-Picard/nmj/1118786312.pdf','section1; Theorem2.2'),
('cadoret','Integral and adelic aspects of the Mumford-Tate conjecture','https://webusers.imj-prg.fr/~anna.cadoret/IntegralAdelicMT.pdf','TheoremA(i)'),
('commelin','The Mumford-Tate conjecture for products of abelian varieties','https://content.algebraicgeometry.nl/2019-6/2019-6-028.pdf','main theorem; product stability'),
('dejong','A result of Gabber','https://www.math.columbia.edu/~dejong/papers/2-gabber.pdf','Theorem1.1'),
('kahn','Divided powers on abelian varieties','https://arxiv.org/pdf/2602.11135v2','Theorem1.7; equation2.1'),
('ct','Notes sur l application d Albanese pour les zero-cycles','https://arxiv.org/pdf/2504.21726v2','Theorems4.1,4.2,4.6; Remark4.9')]
def fetch(v):
 key,title,url,pages=v;p=root/(key+'.pdf')
 try:
  if p.exists() and p.stat().st_size>10000: b=p.read_bytes()
  else:
   req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'})
   b=urllib.request.urlopen(req,timeout=40).read()
   if not b.startswith(b'%PDF'):raise ValueError('not PDF: '+repr(b[:30]))
   p.write_bytes(b)
  return {'key':key,'title':title,'url':url,'sha256':hashlib.sha256(b).hexdigest(),'pages_used':pages,'local_path':str(p.resolve()),'read_extent':'targeted passages pending read','status':'downloaded','bytes':len(b)}
 except Exception as e:return {'key':key,'title':title,'url':url,'pages_used':pages,'status':'failed','error':str(e)}
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:r=list(pool.map(fetch,sources))
Path('work/motives/source_receipts.json').write_text(json.dumps(r,indent=2))
for x in r:print(x['key'],x['status'],x.get('bytes'),x.get('error',''))
