import urllib.request,concurrent.futures,hashlib,json
from pathlib import Path
sources=[
('Yuan','https://arxiv.org/pdf/1808.03960','Positivity of Hodge bundles of abelian varieties over some function fields'),
('KTYII','https://arxiv.org/pdf/2511.17270v1','Fedder type criteria for quasi-F-splitting II'),
('KTYI','https://arxiv.org/pdf/2204.10076v3','Fedder type criteria for quasi-F-splitting I'),
('KahnHeight','https://msp.org/ant/2024/18-6/ant-v18-n6-p01-p.pdf','Refined height pairing'),
('ACMV','https://api.algebraicgeometry.nl/Article/19846/2023-1-003.pdf','A functorial approach to regular homomorphisms'),
('BeauvilleInc','https://www.numdam.org/item/ASENS_1977_4_10_3_309_0.pdf','Varietes de Prym et jacobiennes intermediaires'),
('BhattdeJong','https://www.numdam.org/item/10.24033/asens.2228.pdf','Lefschetz for local Picard groups'),
('Qin','https://arxiv.org/pdf/2012.01681v2','On geometric Brauer groups and Tate-Shafarevich groups'),
('EKQ','https://arxiv.org/pdf/2012.01337v4','Comparison of different Tate conjectures'),
('Morrow','https://arxiv.org/pdf/1408.6783v2','A variational Tate conjecture in crystalline cohomology'),
('Ambrosi','https://arxiv.org/pdf/1810.06480','A note on the behaviour of the Tate conjecture under finitely generated field extensions'),
('Spink','https://people.math.harvard.edu/~hspink/ModifiedDiagonal.pdf','Modified diagonals and linear relations between small diagonals')]
def fetch(s):
 key,url,title=s
 p=Path('sources_external/cycles')/(key+'.pdf')
 try:
  b=urllib.request.urlopen(url,timeout=40).read()
  if b[:4]!=b'%PDF':return {'title':title,'key':key,'url':url,'error':'Not PDF','bytes':len(b)}
  p.write_bytes(b)
  return {'title':title,'key':key,'url':url,'sha256':hashlib.sha256(b).hexdigest(),'pages_used':'pending targeted read','local_path':str(p.resolve()),'read_extent':'downloaded; reading to follow'}
 except Exception as e:return {'title':title,'key':key,'url':url,'error':str(e)}
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex: out=list(ex.map(fetch,sources))
Path('work/cycles/source_receipts.json').write_text(json.dumps(out,indent=2))
for x in out:print(x['key'],x.get('sha256','ERROR '+x.get('error','')))
