from pathlib import Path
from datetime import datetime,timezone
import csv,json,re,shutil,hashlib
B=Path(__file__).resolve().parents[1];H=Path('/tmp/SERIES_BOOK_VI');R=B/'records/diagrams'
NOW=datetime.now(timezone.utc).isoformat()
BASE='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; ';WHO=BASE+'root'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def save(p,a):
 with p.open('w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=list(a[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(a)
def js(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
A=B/'records/height';I=H/'source_b/index'











N=B/'records/telegram009';cons='records/telegram009/RECEIPT.md'
data=json.loads((N/'ATTRIBUTION.json').read_text());pr=rows(B/'PROVENANCE.tsv')
lit=rows(B/'LITERATURE.tsv')
p=B/'code/build_statement_status.py';s=p.read_text()
for k,basis in data['previous'].items():
 c,d=data['changes'][k]
 if basis in s:s=s.replace(basis,d)
 assert d in s,k
 z=next(x for x in pr if '['+k+']' in x['statement'])
 if cons in z['read']:continue
 z['new_and_whose']=z['new_and_whose'].replace(basis,d)
 z['read']+=' '+cons
 z['sources']+='; IsbellMitchell1976Exact' if k.endswith('exactness') else '; Isbell1974ExactI; IsbellMitchell1976Exact'
 z['locators']+=' '+c;z['checked_at']=NOW
for k,sco,authors in [('Isbell1974ExactI','Introduction p. 633 and numbered paragraphs (1)–(3), pp. 633–634, sign-word construction and equation (*), pp. 634–636. References p. 637. Read through the printed page images.','John Isbell'),('IsbellMitchell1976Exact','Abstract p. 289, conditions I–V pp. 291–292, Theorem 3.1 and Proposition 3.3 pp. 294–295, extension to commutative rings p. 296 and Theorem 4.1. Corollary 4.6 and attribution to Adámek and Reiterman pp. 297–298. Read through the printed page images.','John Isbell and Barry Mitchell')]:
 x=next((q for q in lit if q['key']==k),None)
 if x is None:x=dict.fromkeys(lit[0],'');lit.append(x)
 x.update(key=k,access_tier='a',source='TOME_references.bib',authors=authors,reading_record=cons,scope=sco)
p.write_text(s);save(B/'PROVENANCE.tsv',pr);save(B/'LITERATURE.tsv',lit)
print(len(pr),len(lit))
