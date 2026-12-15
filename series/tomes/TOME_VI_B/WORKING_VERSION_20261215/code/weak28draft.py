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












v=B/'records/weak27'
f=B/'records/independent_weak27'
k='lem:wk27-access'
p=B/'chapters/weak_localizers.tex'
t=p.read_text()
a=r'For generation, let'
assert t.count(a)==1 and 'In a finite colouring of a filtered category some' not in t
t=t.replace(a,(f/'cofinal.tex').read_text().split('\n',1)[1].strip()+'\n\n'+a)
a='base and take the filtered colimit over countable subsets.'
assert t.count(a)==1
t=t.replace(a,r"""base and take the colimit over countable subsets. This index
is \(\aleph_1\)-filtered by countable unions. Thus \(\wkK\) is
not closed in arrows even at this rank.""")
p.write_text(t)
credit='The two additional accessibility bounds are previous work of GPT-6 Astra Pro in the draft of 4 December 2026, NEW_FINDINGS.md, section Two accessibility entries in the table of weak localizers, lines 70 ff. and editorial/result-sources/LOCALIZER_ACCESSIBILITY_INDEPENDENT.md. Compare Hexagon 2611.01424v1 §7 question 3. The current proofs include the previous cofinal colour proof and the direct obstruction on a tail.'
for file,key,column in [('INVENTORY','printed_label','credited_to'),('SOURCE_TIERS','printed_label','basis'),('PROVENANCE','statement','new_and_whose')]:
 q=B/(file+'.tsv');z=rows(q)
 for x in z:
  if k in x[key]:x[column]+=' '+credit
 save(q,z)
q=B/'CHECK_EVENTS.tsv';z=rows(q)
z.append(dict(statement_id=k,date='2026-12-04',who='GPT-6 Astra Pro, earlier draft of 4 December 2026',type='earlier independent proof recorded by the source',outcome=credit,original_statement_id='LOCALIZER_ACCESSIBILITY_INDEPENDENT'))
z.append(dict(statement_id=k,date=NOW,who=BASE+'root and weakedit28',type='used and rechecked in this run',outcome=credit,original_statement_id='LOCALIZER_ACCESSIBILITY_INDEPENDENT'))
save(q,z)
for q in [v/'COMPARISON.md',B/'NEW_FINDINGS.md']:
 with q.open('a') as g:g.write('\n\n### Accessibility and credit\n\n'+credit+'\n')
js(v/'PREVIOUS_DRAFT.json',dict(at=NOW,sha256=sha(p),scope=credit))
