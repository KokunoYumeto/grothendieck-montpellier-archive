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
'M':('Grothendieck','GrothendieckFreeTests','Montpellier 157-2, Chapter V, ms. 37–42, scans 039–044, Propositions 1 and 2 and the intervening corollary.'),
'G':('Grothendieck','GrothendieckFreeTests','Montpellier 157-2, Chapter V, ms. 44–49, scans 046–051; the local stages and the unions.'),
'I':('The Stacks Project Authors','StacksInd05PW','Categories, Remark 4.22.4, Tag 05PW.'),
'Y':('The Stacks Project Authors','StacksYoneda','Categories, Lemma 4.3.5, Tag 001P.'),
'T':('Thomason','Thomason1980','Proposition 2.4 with the preceding identification of the fundamental groupoid, p. 310, Theorem 4.9 p. 321.'),
'H':('Hovey','Hovey1999','Lemma 3.1.8 p. 77; Theorems 3.6.5 and 3.6.7 pp. 98–99; Lemma 4.2.2 p. 108 and Proposition 4.2.8 pp. 109–110.'),
'Q':('Quillen','Quillen1973','Section 1, Theorem A p. 93, used in the proof of the last-vertex comparison.'),
'F':('Hatcher','Hatcher2002','Proposition A.1 p. 520; Proposition 1B.9 p. 90, Theorem 4.57 pp. 393–394.')}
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
 ref='records/relations/COMPARISON.md'
 if k.startswith(('Fiedorowicz','Sweeney','Distler')):ref+='; records/independent_monoids_review/sources.md'
 row['reading_record']=ref+'; '+row['reading_record'] if ref not in row['reading_record'] else row['reading_record']
 scope=readings[k]['scope']
 if k=='Hovey1999':row['scope']=row['scope'].replace('pp. 12–13','pp. 11 and 13')
 if row['scope'].startswith('Metadata registration only'):row['scope']=scope
 elif scope not in row['scope']:row['scope']+=' '+scope
save(B/'LITERATURE.tsv',lit)
lib={r['eid']:r for r in rows(S/'index/LIBRARY.tsv')}
aux={k:(num,page) for k,num,page in re.findall(r'^\\newlabel\{([^}]+)\}\{\{([^}]*)\}\{([^}]*)\}',(B/'TOME.aux').read_text(),re.M)}
res=[]
for x in rows(B/'INVENTORY.tsv'):
 eid=x['source_id'];label=x['printed_label']
 if x['source']=='index' and eid in lib and label in aux:
  num,page=aux[label];res.append(dict(eid=eid,library_number=lib[eid]['library_number'] or lib[lib[eid]['survivor']]['library_number'],tome='TOME_VI_B',label=label,theorem_number=num,page=page))
assert len(res)==396,len(res)
save(B/'LIBRARY_LINKS.tsv',res)
print(len(res),len(lit),len(readings))





