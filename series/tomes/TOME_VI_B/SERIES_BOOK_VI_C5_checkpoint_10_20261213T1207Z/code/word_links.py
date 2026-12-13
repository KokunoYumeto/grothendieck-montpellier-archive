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
human={
 'Q':('Quillen','Quillen1973','Theorem A, p. 93, applied to the inclusion of the original object.'),
 'V':('Sweeney','Sweeney2026vTwo','Examples 5.2 and 5.3, pp. 16–17, multiplication and the integral resolutions.'),
 'F':('Fiedorowicz','Fiedorowicz2002','Lemma pp. 33–34, the four-element band with identity adjoined.'),
 'C':('Hatcher','Hatcher2002','Theorem 3.2 p. 195; Theorem 4.32 and Corollary 4.33 pp. 366–368.'),
 'I':('Hilton','Hilton1955Union','Height p. 154 and Theorem A p. 155; proof §4 pp. 157–162.'),
 'N':('The Stacks Project Authors','StacksWordNormalization','Simplicial Methods §14.23, Tags 019A, 0FKI and 019C.'),
 'A':('Hatcher','Hatcher2002','Proposition 4A.2 p. 422 and Proposition A.1 p. 520.'),
 'O':('Hatcher','Hatcher2002','§4.L pp. 489–490, the two naturality rules and Bockstein.'),
 'D':('Hatcher','Hatcher2002','Proposition 0.16 p. 15; Theorem 4.8 p. 349; Examples 4.44–4.45 pp. 377–378; Proposition 4.48 p. 379; Theorem 4.57 p. 393.'),
 'B':('Hatcher','Hatcher2002','Theorems 2C.1, 2C.5 pp. 177, 182; §4.1 Exercises 20, 22 p. 359.'),
 'T':('Hatcher','HatcherSerreSS','Example 1.18 pp. 29–30 and Theorem 1.28 p. 40.'),
 'M':('Miller','SullivanMiller1984; SullivanMiller1985Correction','Theorem A p. 39, read with correction pp. 605–609.'),
 'S':('Sweeney','Sweeney2026vTwo','Theorem 2.7 and Corollary 2.8 p. 7, §4 p. 15.')}

readings={}
for person,keys,scope in human.values():
 for k in keys.split('; '):
  a=readings.setdefault(k,dict(scope=''))
  if scope not in a['scope']:a['scope']+=scope+' '
lit=rows(B/'LITERATURE.tsv')
for row in lit:
 k=row['key']
 if k not in readings:continue
 row['access_tier']='a'
 ref='records/words/COMPARISON.md'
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
assert len(res)==49,len(res)
save(B/'LIBRARY_LINKS.tsv',res)
print(len(res),len(lit),len(readings))




