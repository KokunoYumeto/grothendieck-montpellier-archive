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
'P':('Hatcher; Quillen','Hatcher2002; WeibelKBook','Hatcher 4.40 p. 374, 4.73 p. 417 and 4C.1 pp. 429–430; Quillen plus property, Weibel IV Theorem 1.5(2) and Lemma 1.6 p. 5.'),
'K':('Kirby; Melvin; Teichner','KirbyMelvinTeichner2012','Theorem 3 p. 163, proof §3 pp. 183–187.'),
'H':('Hatcher','Hatcher2002','Propositions 1.33 and 1.39 pp. 61, 71; Example 4.46 p. 378; Propositions 4.22 and 4.66 pp. 357, 408.'),
'F':('Hatcher','Hatcher2002','Theorems 2C.1 and 2C.5 pp. 177 and 182; Proposition A.1 p. 520.'),
'L':('Lawson','Lawson2011','MathOverflow answer 55428, item (2), 14 February 2011.'),
'A':('Hatcher','Hatcher2002','Proposition 1B.9 p. 90, Propositions 4A.1–2 pp. 421–422.'),
'G':('Grothendieck','GrothendieckFreeTests','Montpellier 157-2, Chapter V, manuscript pp. 51–52, scans 053–054.'),
'R':('Hatcher','Hatcher2002','Theorem 3.19 p. 220, real projective space.'),
'C':('Arlin; Christensen','ArlinChristensen2019','arXiv:1910.04141v3, Theorem 2.1 and proof, pp. 4–5.'),

'W':('Wofsey; Antolín-Camarena','Wofsey2013MO; AntolinCamarena2013MO','MathOverflow comment 315895 on 122643 and answer 122693; related finiteness and groupoid tests.'),
'T':('The Stacks Project Authors','StacksInd05PW','Remark 4.22.4, Tag 05PW.'),
'S':('Chachólski; Scherer','ChacholskiScherer2001','Theorem 26.8 and Corollary 26.9, pp. 59–63.'),
'V':('Hovey','Hovey1999','Corollary 1.2.6 p. 11 and Theorem 1.2.10(ii) p. 13; Theorem 3.6.7 pp. 98–99 for the geometric argument.'),
'B':('Brown; Henry','Brown1992Rewriting; Henry2026Rewriting','Brown §3 pp. 144–148; Henry Construction 4.2, Proposition 4.4, Lemma 4.6 pp. 11–14.')}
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
 ref='records/compact/COMPARISON.md'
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
assert len(res)==58,len(res)
save(B/'LIBRARY_LINKS.tsv',res)
print(len(res),len(lit),len(readings))




