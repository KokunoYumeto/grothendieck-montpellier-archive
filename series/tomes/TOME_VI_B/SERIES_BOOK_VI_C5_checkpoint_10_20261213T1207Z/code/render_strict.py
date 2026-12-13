from pathlib import Path
import fitz,sys,hashlib,json
from datetime import datetime,timezone
dest=Path('/tmp/SERIES_BOOK_VI/root_production_review/v11')
dest.mkdir(parents=True,exist_ok=True)
for name,tag in [('TOME','c'),('TOME_WITH_HIS_TEXT','r')]:
 if tag not in sys.argv[1]:continue
 f=Path(name+'.pdf');d=fitz.open(f)
 samples=([1,3,4,11,25,73,103,111]+list(range(119,129))+[151,182,len(d)]) if tag=='c' else ([2,12,29,76,109]+list(range(124,131))+[169,len(d)])
 for n in samples:
  p=d[n-1]
  p.get_pixmap(matrix=fitz.Matrix(.85,.85),alpha=False).save(dest/(tag+str(n)+'.png'))
 print(name,len(d),samples)
 (dest/(tag+'.json')).write_text(json.dumps(dict(name=name,at=datetime.now(timezone.utc).isoformat(),sha256=hashlib.sha256(f.read_bytes()).hexdigest(),samples=samples,pages=len(d)),indent=2)+'\n')
