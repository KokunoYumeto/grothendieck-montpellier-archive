from pathlib import Path
from urllib.request import urlopen
import csv,json,hashlib,concurrent.futures,datetime
H=Path('/tmp/SERIES_BOOK_VI');A=H/'primary20';A.mkdir(exist_ok=True)
sources=dict(BenBassat='https://borowiecki.dev/pdf/2610.38760',Carcacia='https://arxiv.org/pdf/2611.09718v1',Cianci='https://arxiv.org/pdf/1512.06088',Barmak='https://arxiv.org/pdf/math/0611156',Miller='https://math.mit.edu/~hrm/papers/miller-sullivan-conjecture.pdf',MillerCorrection='https://math.mit.edu/~hrm/papers/miller-sullivan-conjecture-correction.pdf',BDH='https://math.uchicago.edu/~shmuel/lg-readings/Baumslag-Dyer-Heller.pdf',Luck='https://www.academia.edu/53860567/The_completion_theorem_in_K_theory_for_proper_actions_of_a_discrete_group',LuckPre='https://paperzz.com/doc/7085412/the-completion-theorem-in-k-theory-for-proper',Atiyah='https://www.numdam.org/item/PMIHES_1961__9__23_0.pdf',Serre='https://www.college-de-france.fr/media/jean-pierre-serre/UPL1337078477518797719_Serre_Cohomologie_mod_2_des_complexes_d_Eilenberg_MacLane.pdf',Bounded='https://hexagonmath.org/pdf/2611.01042v1',BoundedInfo='https://hexagonmath.org/2611.01042v1')
def fetch(x):
 k,url=x
 try:
  with urlopen(url,timeout=30) as q:v=q.read()
  p=A/(k+('.pdf' if b'%PDF' in v[:8] else '.html'))
  p.write_bytes(v)
  return dict(name=k,url=url,sha256=hashlib.sha256(v).hexdigest(),size=len(v),type=p.suffix)
 except Exception as e:return dict(name=k,url=url,error=str(e)[:100])
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:r=list(ex.map(fetch,sources.items()))
(A/'receipt.json').write_text(json.dumps(dict(at=datetime.datetime.now(datetime.timezone.utc).isoformat(),results=r),indent=2))
for x in r:print(x['name'],x.get('size'),x.get('type'),x.get('error',''))
