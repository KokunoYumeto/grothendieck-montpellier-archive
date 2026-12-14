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



X=B/'records/independent_intrinsic32';D=B/'records/independent_galf30'
assert sha(X/'BEFORE.md') in (X/'BEFORE.freeze').read_text()
for f in ['DECISIVE_STEPS','NOTATION','HOW_THE_RUN_WORKED']:
 add(('records/' if f=='HOW_THE_RUN_WORKED' else '')+f,'Chapter 9, recovery from systems','\n'.join((D/(f+'.md')).read_text().splitlines()[1:]))
p=B/'CHECK_EVENTS.tsv';events=rows(p)
for n,t,d,m in [('intrinsic32','independent re-proof',X/'BEFORE.freeze','Separate statement-only proof of the stronger assertion. Covers detected by components, torsor change by left Kan extension. See records/independent_intrinsic32/BEFORE.md.'),('fibration30','targeted proof check',B/'records/independent_evalblind31/F4_EXPOSED.freeze','After access to the proof, derived another argument by connected covers. See records/independent_evalblind31/F4_EXPOSED.md and independent_galf30/intrinsic_cover.tex. The latter awaits typesetting.')]:
 if not any(x['who']==BASE+n and x['outcome']==m for x in events):
  events.append(dict(statement_id='thm:galf31-torsors',date=d.read_text().splitlines()[0],who=BASE+n,type=t,outcome=m,original_statement_id='E:GALOIS:F.4'))
save(p,events)
note="""F.4 lines 213–227 suggest a need for additional covering data without a conservative family of points. For the full locally constant category the stronger result 9.22 removes that need. Compare records/independent_intrinsic32/BEFORE.md, a separate statement-only derivation by detection on components and left Kan extension, against the proof printed in 9.22. Both agree on the intrinsic criterion for a covering family and on the groupoid-valued universal property. This check is distinct from the exposed connected-cover proof in records/independent_evalblind31/F4_EXPOSED.md, which is scheduled for insertion as an additional proof. See records/independent_galf30/COMPARISON.md, CREDIT.md and READING_NOTES.md for full source details and method comparison."""
add('REPORT','Intrinsic covers in 9.22',note)
p=B/'records/reconstruct31/COMPARISON.md'
if note not in p.read_text():p.write_text(p.read_text()+'\n'+note+'\n')
