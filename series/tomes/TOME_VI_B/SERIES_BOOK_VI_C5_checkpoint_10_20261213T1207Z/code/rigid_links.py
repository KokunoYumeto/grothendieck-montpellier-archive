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
'T':('Thomason; Raptis','Thomason1980; Raptis2010Posets','Definitions 2.1–3, Propositions 2.4–6 pp. 309–312, 4.2–3 pp. 313–314, 4.6–10 pp. 317–321; Raptis 2.2 p. 215 with horns in positive dimensions.'),
'C':('Cisinski','Cisinski1999Dwyer','Counterexample pp. 228–229; definition p. 230; Lemma 4, Proposition 2 p. 231.'),
'H':('Hovey','Hovey1999','Lemma 1.1.12 p. 6, Lemma 3.1.8 p. 77, Proposition 3.2.2 p. 79, Theorems 3.6.5 and 3.6.7 pp. 98–99; Lemma 4.2.2 p. 108 and Proposition 4.2.8 pp. 109–110.'),
'G':('Grothendieck','GrothendieckFreeTests','Montpellier 157-2 Chapter V ms. 44–50, scans 046–052, esp. ms. 47–49.'),
'I':('The Stacks Project Authors','StacksInd05PW','Categories, Remark 4.22.4, Tag 05PW.'),
'L':('Lurie','Lurie2009HigherTopos','Proof of Proposition 5.3.3.3, pp. 323–324.'),
'S':('Stong','Stong1966','§4, Theorems 2–4, pp. 329–330.'),
'M':('May; Stephan; Zakharevich','MayStephanZakharevich','Lemma 7.1 pp. 17–18; compare Proposition 7.9 pp. 20–21 with the extra partial model hypothesis.'),
'W':('Hatcher','Hatcher2002','Theorem 4.5 p. 346.'),
'D':('Dwyer; Kan','DwyerKan1980Simplicial','Definition 4.1 and 4.2 p. 273.')}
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
 ref='records/rigid/COMPARISON.md'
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
assert len(res)==62,len(res)
save(B/'LIBRARY_LINKS.tsv',res)
print(len(res),len(lit),len(readings))





