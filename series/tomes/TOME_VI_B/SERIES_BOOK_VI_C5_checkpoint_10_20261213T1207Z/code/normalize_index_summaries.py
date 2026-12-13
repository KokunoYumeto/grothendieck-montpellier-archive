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



lst=rows(B/'INVENTORY.tsv')
m={x['printed_label']:x for x in lst if x['source']=='printed statement'}
conv={};out=[]
sub={'n≥1':r'\(n\ge1\)','n=1':r'\(n=1\)','S³':r'\(S^3\)','BC₂':r'\(BC_2\)','rational H₀':r'rational \(H_0\)','initial→M and M→terminal':r'\(0_{\mathrm{in}}\to M\) and \(M\to1\)','W7⇒W7bis':r'\(W(7)\Rightarrow W(7\mathrm{bis})\)','p:fork→terminal extension':r'\(p\) from the fork to its terminal extension','S3 target':r'\(S^3\) target'}
def norm(s):
 for k,v in sub.items():
  if k=='n=1':continue
  s=s.replace(k,v)
 return s.replace('even at n=1.','even at '+sub['n=1']+'.')
for x in lst:
 if not x['status'] or x['source']!='index':continue
 if x['source_id'].startswith('E:SA32:') and ' — ' in x['reason'] and re.search('[^ -~]',x['statement']):
  u=x['statement'];h=x['printed_label'];s=x['reason'].split(' — ',1)[1]
  assert s and h in m,h
  assert u in x['reason'],x['row_id']
  out.append(dict(id=x['source_id'],verbatim_index_summary_sha256=hashlib.sha256(u.encode()).hexdigest(),printed=h))
  conv[u]=s
  x['statement']=m[h]['statement'].strip()+'\n'+s
  x['reason']=s
  x['checks']=x['checks'].replace(u+' — ','').replace(u,s)
 for k in ('reason','checks'):x[k]=norm(x[k])
ev=rows(B/'CHECK_EVENTS.tsv')
for x in ev:
 for k,s in conv.items():
  if k in x['outcome']:x['outcome']=x['outcome'].replace(k+' — ','').replace(k,s)
 x['outcome']=norm(x['outcome'])
print(len(out))

save(B/'records/overlaps19/normalization.tsv',out)
save(B/'INVENTORY.tsv',lst)
save(B/'CHECK_EVENTS.tsv',ev)

