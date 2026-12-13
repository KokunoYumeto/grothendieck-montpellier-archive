from pathlib import Path
import csv,json,hashlib,re,collections
from datetime import datetime,timezone
B=Path(__file__).resolve().parents[1]
R=B/'records/patches';H=Path('/tmp/SERIES_BOOK_VI');S=H/'source_b'
P=H/'editorial_primary';A=H/'recovery_after_outage/editorial_galois/editorial_ii6/primary'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def save(p,a):
 with p.open('w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=list(a[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(a)
utc=datetime.now(timezone.utc).isoformat()
readings={}
for k in ['Raptis2010Posets','Fiedorowicz2002','Fiedorowicz1984','Sweeney2025vOne','Sweeney2026vTwo','Distler2010','Hovey1999','Lurie2009HigherTopos','Hatcher2002','WeibelKBook','ChacholskiScherer2001','Quillen1973']:
 selected=[x for x in rows(B/'PROVENANCE.tsv') if k in x['sources'].split('; ') and any(('4.'+str(n)+' [') in x['statement'] for n in range(34,50))]
 assert selected,k
 readings[k]=dict(scope=next(u.strip() for u in selected[0]['locators'].replace('. Version 2:', '; Version 2:').split('; ') if u.strip().startswith(dict(Raptis2010Posets='Theorem 2.2',Hovey1999='Corollary 1.2',Hatcher2002='Theorem 4.32',WeibelKBook='IV.',ChacholskiScherer2001='Theorem 26.8',Quillen1973='Theorem A',Lurie2009HigherTopos='Appendix A.2',Fiedorowicz2002='2002,',Fiedorowicz1984='1984,',Sweeney2025vOne='Version 1:',Sweeney2026vTwo='Version 2:',Distler2010='Appendix A.3')[k])))
readings['Raptis2010Posets']['scope']+=' Proposition 3.4 and Theorem 3.5, pp. 219–220.'
readings['Quillen1973']['scope']+=' Theorem B and corollary pp. 96–97.'
readings['Hatcher2002']['scope']+=' Theorem 4.57 pp. 393–394; §4.3 pp. 398–399.'
lit=rows(B/'LITERATURE.tsv')
for row in lit:
 k=row['key']
 if k not in readings:continue
 row['access_tier']='a'
 ref='records/patches/COMPARISON.md'
 if k.startswith(('Fiedorowicz','Sweeney','Distler')):ref+='; records/independent_monoids_review/sources.md'
 row['reading_record']=ref+'; '+row['reading_record'] if ref not in row['reading_record'] else row['reading_record']
 scope=readings[k]['scope']
 if row['scope'].startswith('Metadata registration only'):row['scope']=scope
 elif scope not in row['scope']:row['scope']+=' '+scope
save(B/'LITERATURE.tsv',lit)
lib={r['eid']:r for r in rows(S/'index/LIBRARY.tsv')}
aux={k:(num,page) for k,num,page in re.findall(r'^\\newlabel\{([^}]+)\}\{\{([^}]*)\}\{([^}]*)\}',(B/'TOME.aux').read_text(),re.M)}
res=[]
for x in rows(B/'INVENTORY.tsv'):
 eid=x['source_id'];label=x['printed_label']
 if x['source']=='index' and eid in lib and label in aux:
  num,page=aux[label];res.append(dict(eid=eid,library_number=lib[eid]['library_number'],tome='TOME_VI_B',label=label,theorem_number=num,page=page))
assert len(res)==30,len(res)
save(B/'LIBRARY_LINKS.tsv',res)
print(len(res),len(lit),len(readings))



