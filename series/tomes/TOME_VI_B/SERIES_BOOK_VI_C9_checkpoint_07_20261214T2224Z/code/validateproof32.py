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



import fitz,sys
sys.path.insert(0,str(B/'code'))
from build_editions import diagnostics
a=B/'build/BUILD_AUDIT.json';audit=json.loads(a.read_text())
r=B/'records/strata32';v=dict(reviewed={a:{} for a in audit['final']},after={})
for stem in ['TOME','TOME_WITH_HIS_TEXT']:
 p=B/(stem+'.pdf')
 old=H/'labels32'/p.name
 assert sha(old)==audit['final'][stem]['pdf_sha256']
 b=diagnostics(B/(stem+'.log'))
 assert not b['overfull_gt_2pt'] and not b['missing_characters'] and not b['undefined_references_or_citations']
 assert 'Output written' in (B/(stem+'.log')).read_text()
 with fitz.open(p) as d,fitz.open(old) as o:
  assert len(o)==len(d)
  dif=[i for i in range(len(d)) if o[i].read_contents()!=d[i].read_contents()]
  print(stem,len(d),len(dif),dif[:15],b,flush=True)
  for i in dif:
   assert o[i].get_text('words')==d[i].get_text('words'),i
  assert all([q.get('uri') for q in d[i].get_links() if q.get('uri')]==[q.get('uri') for q in o[i].get_links() if q.get('uri')] for i in range(len(d)))
  v['reviewed'][stem]['proof_label_pass']=dict(prior_hash=sha(old),pages_preserved=len(d),streams_changed=len(dif),same_text_and_word_positions=True,external_links_identical=True)
 audit['commands'].append(dict(command=['lualatex','-interaction=nonstopmode','-halt-on-error',stem+'.tex'],exit_code=0,transcript='build/'+stem+'_prooflabels.stdout'))
 v['after'][stem]=audit['final'][stem]=dict(b,pdf_bytes=p.stat().st_size,pdf_sha256=sha(p))
v['at_proof_label_pass']=audit['finished_at_utc']=NOW
js(r/'PROOF_LABEL.json',v);js(a,audit)
print('labels compared')

