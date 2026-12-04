"""Fetch named sources for reading, hash their original bytes, and keep source copies outside the deliverables."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.request import Request, urlopen
import csv,hashlib,time,subprocess
root=Path(__file__).resolve().parents[1]
directory=root/'working/web'
sources={
'MS148.pdf':'https://grothendieck.umontpellier.fr/148.pdf',
'MS159.pdf':'https://grothendieck.umontpellier.fr/159.pdf',

'HatcherAT.pdf':'https://pi.math.cornell.edu/~hatcher/AT/AT.pdf',
'LochakFive.pdf':'https://webusers.imj-prg.fr/~pierre.lochak/textes/eigenloci.pdf',
'Fortman.pdf':'https://olivierfortman.github.io/realmoduli.pdf',
'Nakamura.pdf':'https://www.ms.u-tokyo.ac.jp/journal/pdf/jms010103.pdf',
'StixCusps.pdf':'https://www.math.uni-frankfurt.de/~stix/research/preprints/STIXcuspsec20120802homepage.pdf',
'TaoFourier.pdf':'https://arxiv.org/pdf/math/0308286',
'Kostant.pdf':'https://projecteuclid.org/journals/american-journal-of-mathematics/volume-81/issue-4/The-Principal-Three-Dimensional-Subgroup-and-the-Betti-Numbers-of/10.2307/2372999.pdf',
'Asada.pdf':'https://www.jstage.jst.go.jp/article/jmath1948/48/1/48_1_13/_pdf',

'GKM.pdf':'https://www.math.ucdavis.edu/~kapovich/EPR/GaKaMa.pdf',
'McMullen.pdf':'https://people.math.harvard.edu/~ctm/papers/home/text/papers/kahler/kahler.pdf',
'Landesman.pdf':'https://arxiv.org/pdf/1911.02187',
'Hatcher.pdf':'https://pi.math.cornell.edu/~hatcher/Papers/TriangSurf.pdf',
'Opers.pdf':'https://arxiv.org/pdf/math/0501398',
'CaoTan.pdf':'https://arxiv.org/pdf/2611.01928',
'BelyiDinamo.pdf':'https://arxiv.org/pdf/2609.19053',
'HuaApp.pdf':'https://hexagonmath.org/pdf/2611.01016v1',
'GRH_Sutherland.html':'https://math.mit.edu/~drew/shortgrh/',
'GRH_LeanFRO.html':'https://leanprover-community.github.io/blog/posts/riemann-hypothesis/',
'Statements.lean':'https://raw.githubusercontent.com/lsernau/grh-lean/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Statements.lean',
'Main.lean':'https://raw.githubusercontent.com/lsernau/grh-lean/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Main.lean',
'MainInequality.lean':'https://raw.githubusercontent.com/lsernau/grh-lean/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/MainInequality.lean',
'OneSidedBound.lean':'https://raw.githubusercontent.com/lsernau/grh-lean/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean',
}
def get(item):
 name,url=item
 p=directory/name
 for trial in range(2):
  try:
   if not p.exists():
    data=urlopen(Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=15).read()
    if name.endswith('.pdf') and b'%PDF' not in data[:10]:raise ValueError('not a PDF')
    p.write_bytes(data)
   data=p.read_bytes()
   if p.suffix=='.pdf':subprocess.run(['pdftotext','-layout',p,p.with_suffix('.txt')],check=True)
   return name,url,hashlib.sha256(data).hexdigest(),'retrieved'
  except Exception as e:last=str(e)
 return name,url,'',last
with ThreadPoolExecutor(8) as pool:
 rows=list(pool.map(get,sources.items()))
with (root/'deliver/planning/external-retrieval-root.tsv').open('w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['local_working_name','address','sha256','fetch_result']);w.writerows(rows)
for name,url,digest,detail in rows:print(name,detail)
