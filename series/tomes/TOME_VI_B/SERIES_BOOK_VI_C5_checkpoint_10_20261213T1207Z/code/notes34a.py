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











def add(n,h,t):
 p=B/(n+'.md')
 marker='## '+h+'\n'
 if marker in p.read_text():return
 with p.open('a') as g:g.write('\n\n'+marker+'\n'+t.strip()+'\n')




D=B/'records/independent_biA33'
N=B/'records/bisite34'
for k in ['DECISIVE_STEPS','NOTATION','HOW_THE_RUN_WORKED']:
 add(('records/' if k=='HOW_THE_RUN_WORKED' else '')+k,'Chapter 12, sections 1–3','\n'.join((D/(k+'.md')).read_text().splitlines()[1:]))
add('REPORT','Universal tests, reference localizers and diagram structures',(D/'COMPARISON.md').read_text()+'\n\n'+(N/'COMPARISON.md').read_text())
add('OPEN_DECISIONS','Chapter 12 and the wording of the admissibility statement',(N/'COMPARISON.md').read_text().split('## Right extensions')[1].split('## Other checks')[0])
add('DECISIVE_STEPS','Pointwise existence for genuine inclusions',"""The sieve test presheaves are only substitutes for copowers of representables. Testing a single object gives a section, which alone would not suffice to prove the limit assertion. Varying that object gives an endomorphism of the right adjoint value diagram. The counit detects its equality with the identity. The two-object variant with rational action shows that a fully faithful original functor does not replace the inclusion hypothesis on its comma projections. See records/cube34/THIN.md and records/independent_biB34/thin.md.""")
add('REFEREE','The proofs and the failed implications in Chapter 12',(N/'COMPARISON.md').read_text())
add('NOTATION','Projections and the presheaf used in the proof of 12.25',"""The object denoted by c_i X in the second calculation is P_i A in the text. The object RY is G, and ε denotes the counit. Sieve means a full subcategory closed under passage to the source of any incoming arrow. The arrow a→b in the second example refers to any member of the indicated regular orbit.""")

