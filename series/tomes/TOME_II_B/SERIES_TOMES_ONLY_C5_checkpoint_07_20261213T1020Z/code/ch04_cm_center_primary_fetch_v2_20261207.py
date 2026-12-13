"""Fetch exact opened primary sources externally and retain only their receipts."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, urllib.request
import fitz
R=Path(__file__).resolve().parents[1]
D=Path('/tmp/tome_cm_center_primary_v1_20261207')
D.mkdir(exist_ok=False)
def now():return datetime.now(timezone.utc).isoformat()
def fp(p):
 b=p.read_bytes();return {'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
specs=[('Tate1966','https://pazuki.perso.math.cnrs.fr/index_fichiers/Tate66.pdf','Tate1966.pdf',[(6,140),(7,141)],'Theorem2(a),(d3)-(d5), printed140; proof141.'),('Milne2008','https://www.jmilne.org/math/CourseNotes/AV.pdf','Milne_AV_2008_v2.pdf',[(81,76),(82,77),(83,78)],'ChapterII Section1: Lemma1.2,76-77; Lemma1.3 and Remark1.4,77-78.')]
rows=[]
for key,url,name,pages,locator in specs:
 p=D/name;row={'key':key,'url':url,'locator':locator,'actual_started_utc':now()}
 h=hashlib.sha256();n=0
 try:
  with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=45) as src,p.open('xb') as dst:
   row['http_status']=getattr(src,'status',None);row['resolved_url']=src.geturl()
   for chunk in iter(lambda:src.read(65536),b''):
    n+=len(chunk)
    if n>12000000:raise ValueError('Bounded primary fetch exceeded12MB')
    h.update(chunk);dst.write(chunk)
  assert p.read_bytes()[:5]==b'%PDF-'
  row.update(status='FETCHED_PRIMARY_PDF',external_path=str(p),bytes=n,sha256=h.hexdigest(),rendered_pages=[])
  with fitz.open(p) as pdf:
   for index,printed in pages:
    out=D/(key+'_printed_'+str(printed)+'.png')
    pdf[index].get_pixmap(matrix=fitz.Matrix(1.35,1.35),alpha=False).save(out)
    row['rendered_pages'].append({'physical_page':index+1,'printed_page':printed,'external_path':str(out),**fp(out)})
 except Exception as e:
  row.update(status='FAILED_NO_SOURCE_ACCEPTANCE',error=repr(e),retained_partial_bytes=p.stat().st_size if p.exists() else 0)
 row['actual_completed_utc']=now();rows.append(row);print(json.dumps(row),flush=True)
receipt=R/'records/CH04_CM_CENTER_PRIMARY_FETCH_V1_20261207.json'
with receipt.open('x') as out:json.dump({'actual_utc':now(),'source_files_excluded_from_all_deliverables':True,'records':rows,'visual_reading_claimed':False},out,indent=2);out.write('\n')
