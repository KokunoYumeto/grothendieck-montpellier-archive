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
from build_resume import diagnostics
D=Path('/workspace/library-files/SERIES_BOOK_VI_build/space39')
N=B/'records/spheres39';A=B/'records/telegram011'
v=json.loads((N/'PRODUCTION.json').read_text())
audit=json.loads((B/'build/BUILD_AUDIT.json').read_text())
edits=[]
for k,tag,page in [('TOME','c',445),('TOME_WITH_HIS_TEXT','r',449)]:
 if len(sys.argv)>1 and sys.argv[1]!=tag:continue
 for suf in ['.aux','.out','.bbl','.toc']:assert sha(D/(k+suf))==sha(B/(k+suf))
 di=diagnostics(D/(k+'.log'))
 assert di['overfull_all']==di['missing_characters']==0 and not di['undefined_references_or_citations']
 new=D/(k+'.pdf')
 prev=fitz.open(B/new.name);cur=fitz.open(new)
 assert len(prev)==len(cur)
 dif=[p.number+1 for p,q in zip(prev,cur) if p.get_text()!=q.get_text()]
 print(k,dif,flush=True)
 assert dif==[page]
 assert '. On the plan' in ' '.join(cur[page-1].get_text().split())
 def links(d):return sorted(l['uri'] for p in d for l in p.get_links() if 'results-library' in l.get('uri',''))
 assert links(prev)==links(cur)
 cur[page-1].get_pixmap(matrix=fitz.Matrix(1.15,1.15)).save(D/(tag+'space.png'))
 if len(sys.argv)>1:continue
 prev.close();cur.close()
 audit['final'][k]=dict(di,pdf_bytes=new.stat().st_size,pdf_sha256=sha(new))
 audit['commands'].append(dict(command=['lualatex','-interaction=nonstopmode','-halt-on-error',k+'.tex'],exit_code=0,transcript='build/'+k+'.space39.stdout'))
 edits+=[k+'.pdf',k+'.log','build/'+k+'.space39.stdout']
if len(sys.argv)>1:exit()
for f in ['BUILD_AUDIT.json','PRODUCTION.json']:shutil.copy2(N/f,A/('before_space_'+f))
for f in edits+['chapters/after_localization.tex']:shutil.copy2(D/f,B/f)
audit['finished_at_utc']=datetime.now(timezone.utc).isoformat()
v['after']=audit['final']
v['final_source_sha256']['chapters/after_localization.tex']=sha(B/'chapters/after_localization.tex')
v['space_check']='Single converged pass per edition after adding the missing space at the quotation boundary. Auxiliary, bookmark and contents files unchanged byte for byte. Same annotation sets. Only physical pages 445 and 449 differ in extracted text. Both re-rendered and reviewed.'
v['at_check']=audit['finished_at_utc']
js(N/'PRODUCTION.json',v)
js(N/'BUILD_AUDIT.json',audit)
js(B/'build/BUILD_AUDIT.json',audit)
add('REPORT','Space after the source of the closing slide',v['space_check']+' Both final logs again report zero overfull boxes, missing characters and unresolved references.')

