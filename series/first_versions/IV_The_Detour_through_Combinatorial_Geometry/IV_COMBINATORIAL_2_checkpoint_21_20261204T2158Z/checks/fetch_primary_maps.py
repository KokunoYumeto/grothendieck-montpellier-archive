from pathlib import Path
import urllib.request,hashlib,csv
from concurrent.futures import ThreadPoolExecutor
root=Path(__file__).resolve().parents[2]
out=root/'source_reading_maps/external';out.mkdir(parents=True,exist_ok=True)
items=[
('Hall2007.pdf','https://users.math.msu.edu/users/halljo/research/prague.pdf'),
('Cameron2015.pdf','https://cameroncounts.wordpress.com/wp-content/uploads/2015/04/pps1.pdf'),
('Voevodsky1990.pdf','https://www.math.ias.edu/Voevodsky/other/Voevodsky1990.pdf'),
('Edwards1980.pdf','https://www.maths.ed.ac.uk/~v1ranick/papers/rde001.pdf'),
('Thompson1994.pdf','https://math.ucdavis.edu/~thompson/thin-paper.aat.pdf'),
('AlayranguesConference.pdf','https://jacquesolivierlachaud.github.io/publication/alayrangues-08-a/alayrangues-08-a.pdf'),
('CardozeMillerPhillips2006.pdf','https://www.cs.cmu.edu/~glmiller/Publications/Papers/CardozeMillerPhillips06.pdf'),
('Wilson1979.pdf','https://msp.org/pjm/1979/81-2/pjm-v81-n2-p23-s.pdf'),
('JonesOperations.pdf','https://www.mat.univie.ac.at/~slc/s/sc13jones.pdf'),
('Guillot2014.pdf','https://arxiv.org/pdf/1309.1968'),
('Schulte2017.pdf','https://arxiv.org/pdf/1711.02297')]
def fetch(item):
 name,url=item
 p=out/name
 if not p.exists() or p.read_bytes()[:4]!=b'%PDF':
  try:
   data=urllib.request.urlopen(url,timeout=35).read()
   if data[:4]!=b'%PDF':return(name,url,'NOT_PDF',len(data))
   p.write_bytes(data)
  except Exception as e:return(name,url,'FETCH_ERROR:'+str(e),0)
 data=p.read_bytes()
 if data[:4]!=b'%PDF':return(name,url,'NOT_PDF',len(data))
 return(name,url,hashlib.sha256(data).hexdigest(),len(data))
with ThreadPoolExecutor(max_workers=3)as ex:rows=list(ex.map(fetch,items))
p=root/'deliverables/literature_notes/read_maps_fetched_sources.tsv'
with p.open('w')as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['file','address','sha256','bytes']);w.writerows(rows)
for r in rows:print(*r,sep='\t')
