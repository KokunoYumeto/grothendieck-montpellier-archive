from pathlib import Path
import csv,re,json,collections,difflib,sys
ROOT=Path('/workspace/scratch/11746215f628'); SRC=ROOT/'archive_work'; OUT=ROOT/'final_work'
COTES={'156-3','156-4','156-5','149','148','142'}
PAGES=[r for r in csv.DictReader((SRC/'records/PAGES.tsv').open(),delimiter='\t') if r['cote'] in COTES]
HUNKS=[r for r in csv.DictReader((SRC/'changes/HUNKS.tsv').open(),delimiter='\t',quoting=csv.QUOTE_NONE) if r['page'].split('_scan')[0] in COTES]
# Nonletters are never translated. A phrase is bounded by TeX structural characters;
# macro names and comments are opaque. Math variables are opaque; wordy macros are traversed.
WORDMAC={'text','mathrm','textrm','textit','textbf','mbox','operatorname','uline','uuline','unsure','inserted','deleted','margin','handwritten','emph','textsf','texttt','underline'}
RAWARG={'begin','end','scanpage','mspage','cotefile','label','ref','pageref','hspace','vspace','fontsize','rotatebox','raisebox','scalebox','setlength','url','href','color','textcolor','includegraphics'}
MATHENV={'equation','equation*','align','align*','alignat','alignat*','gather','gather*','multline','multline*','aligned','array','matrix','pmatrix','bmatrix','cases','tikzcd'}
WORD=re.compile(r'[A-Za-zÀ-ÖØ-öø-ÿŒœ][A-Za-zÀ-ÖØ-öø-ÿŒœ0-9 .,:;!?\-\'’`~|()/]*')
def closing(t,i):
 d=1;j=i+1
 while j<len(t) and d:
  if t[j]=='\\':j+=2;continue
  if t[j]=='{':d+=1
  if t[j]=='}':d-=1
  j+=1
 return j

def spans(t,math=False,offset=0):
 out=[];i=0
 while i<len(t):
  c=t[i]
  if c=='%':
   j=t.find('\n',i);i=len(t) if j<0 else j;continue
  if c=='$':
   q='$$' if t[i:i+2]=='$$' else '$';j=i+len(q)
   while j<len(t):
    if t[j]=='\\':j+=2;continue
    if t.startswith(q,j):break
    j+=1
   out+=spans(t[i+len(q):j],True,offset+i+len(q));i=min(len(t),j+len(q));continue
  if c=='\\':
   m=re.match(r'\\([A-Za-z@]+|.)',t[i:],re.S)
   if not m:i+=1;continue
   cmd=m.group(1);j=i+m.end()
   if cmd in ['[','(']:
    end='\\'+(']' if cmd=='[' else ')');k=t.find(end,j)
    if k>=0:out+=spans(t[j:k],True,offset+j);i=k+2;continue
   if cmd=='begin' and j<len(t) and t[j]=='{':
    k=closing(t,j);env=t[j+1:k-1]; end='\\end{'+env+'}'
    z=t.find(end,k)
    if z>=0:
     # TikZ picture drawing syntax is protected separately, but text nodes continue through normal parsing.
     out+=spans(t[k:z],math or env in MATHENV,offset+k);i=z+len(end);continue
   if cmd in WORDMAC:
    while j<len(t) and t[j].isspace():j+=1
    if j<len(t) and t[j]=='{':
     k=closing(t,j); inner=t[j+1:k-1] if k>j and t[k-1:k]=='}' else t[j+1:k]
     # Short names inside mathematical notation stay in the author's form.
     if (cmd=='operatorname' or (cmd in {'text','mathrm','textrm','mbox'} and inner in {'él','él.','el','ens','conn','conn.','geom','géom','comp','comb','min','max','déc','ouv','ouv.','ferm','ferm.','dim',r'dim\,comb'})):
      i=k;continue
     # In math, marks can contain either math or prose. Detect ordinary words only, keep short notation.
     inner_math=math and cmd not in {'text','textrm','textit','textbf','mbox','emph','textsf','texttt'}
     out+=spans(inner,inner_math,offset+j+1);i=k;continue
   if cmd in RAWARG and j<len(t) and t[j]=='{':
    i=closing(t,j);continue
   i=j;continue
  if c=='{':
   j=closing(t,i);out+=spans(t[i+1:j-1] if t[j-1:j]=='}' else t[i+1:j],math,offset+i+1);i=j;continue
  m=WORD.match(t,i)
  if m:
   s=m.group(); end=m.end()
   # Keep leading/trailing whitespace and punctuation outside dictionary entries.
   ss=s.rstrip(' .,:;!?-~|()/')
   if ss and (not math or any(len(w)>2 for w in re.findall(r'[A-Za-zÀ-ÿ]+',ss))):
    out.append((offset+i,offset+i+len(ss),ss))
   i=end;continue
  i+=1
 return out

def norm(s):return re.sub(r'\s+',' ',s).strip()
def skeleton(t):
 s=spans(t);o=[];p=0
 for a,b,w in s:o.extend([t[p:a],'@']);p=b
 o.append(t[p:]);return re.sub(r'\s+','', ''.join(o))

def aligned(a,b):
 aa=a.splitlines();bb=b.splitlines()
 if len(aa)==len(bb):return list(zip(aa,bb))
 # Omitted leading/trailing blank lines are common; preserve interior line pairing.
 al=len(aa)-len(a.lstrip('\n').splitlines());bl=len(bb)-len(b.lstrip('\n').splitlines())
 ac=a.strip('\n').splitlines();bc=b.strip('\n').splitlines()
 if len(ac)==len(bc):return list(zip(ac,bc))
 return []

def collect_memory():
 mem=collections.defaultdict(collections.Counter);examples=collections.defaultdict(list)
 for p in PAGES:
  rel=Path(p['cote'])/(p['page']+'.tex'); f=SRC/'french_before'/rel
  if not f.exists():f=SRC/'french'/rel
  e=SRC/'english'/rel
  if not e.exists():continue
  for a,b in aligned(f.read_text(),e.read_text()):
   if not a.strip():continue
   sa,sb=spans(a),spans(b)
   if len(sa)==len(sb) and skeleton(a)==skeleton(b):
    for (_,_,fr),(_,_,en) in zip(sa,sb):
     mem[norm(fr)][norm(en)]+=1
     if len(examples[norm(fr)])<3:examples[norm(fr)].append(p['page'])
 return mem,examples

if __name__=='__main__' and '--apply' not in sys.argv:
 mem,examples=collect_memory()
 (OUT/'reports/topology_memory.json').write_text(json.dumps({k:v.most_common() for k,v in mem.items()},ensure_ascii=False,indent=1))
 missing=collections.Counter(); loc=collections.defaultdict(list)
 for p in PAGES:
  rel=Path(p['cote'])/(p['page']+'.tex');f=SRC/'french'/rel
  for a,b,w in spans(f.read_text()):
   n=norm(w)
   if n not in mem:
    missing[n]+=1
    if len(loc[n])<3:loc[n].append(p['page']+':'+str(f.read_text()[:a].count('\n')+1))
 (OUT/'reports/topology_missing_spans.json').write_text(json.dumps([{'fr':k,'n':v,'pages':loc[k]} for k,v in missing.most_common()],ensure_ascii=False,indent=1))
 print('memory',len(mem),'unmapped',len(missing),'unmapped chars',sum(len(x)*v for x,v in missing.items()))
 print('top unmapped',list(missing.most_common(35)))

def raw_line(s):
 return bool(re.match(r'\s*(%|\\(?:draw|path|coordinate|fill|filldraw|clip|pgfmathsetmacro|pgfmathtruncatemacro|definecolor|tikzset|usetikzlibrary|foreach)\b)',s)) and '\\node' not in s and 'node' not in s

def phrase_trans(s,mem,custom):
 n=norm(s)
 if n in custom:return custom[n],True
 if n in mem:
  return mem[n].most_common(1)[0][0],True
 if '|' in n:
  aa=[phrase_trans(z,mem,custom) for z in n.split('|')]
  if all(ok for _,ok in aa):return '|'.join(x for x,_ in aa),True
 # Technical drawing and TeX language, not French prose.
 if re.fullmatch(r'(?:[xyz]|pt|mm|cm|em|ex|height|width|line width|column sep|row sep|align|draw|text|circle|minimum size|inner sep|outer sep|gray|black|red|blue|brown|green|orange|yellow|white|thin|thick|very thin|solid|dashed|dotted|rotate|left|right|above|below|center|east|west|north|south|round|baseline|overlay|scale|no head|bend left|bend right|in|out|controls|cycle|and|to|bend|line cap|line join|description|phantom|ampersand replacement|anchor|pos|near start|near end|font|shift|at|double|looseness|arrows|matrix|rectangle|cross out|text width|right of|left of|rounded corners)[.!0-9,:; ()/\-]*',n):
  return s,True
 if re.fullmatch(r'[A-Za-z](?:_[A-Za-z0-9]+)?',n):return s,True
 return s,False

def translate_line(s,mem,custom,math=False):
 if raw_line(s):return s,[]
 ss=spans(s,math); out=[];unknown=[];k=0
 for a,b,w in ss:
  v,ok=phrase_trans(w,mem,custom)
  if not ok:unknown.append(w)
  out.extend([s[k:a],v]);k=b
 out.append(s[k:]);return ''.join(out),unknown

def base_lines(fr,en):
 a=fr.splitlines();b=en.splitlines()
 if len(a)==len(b):return b
 # align blank lines via nonblank line order, preserving required current positions
 aa=[x for x in a if x.strip()];bb=[x for x in b if x.strip()]
 if len(aa)==len(bb):
  it=iter(bb);return [next(it) if x.strip() else '' for x in a]
 raise ValueError('baseline alignment '+str((len(a),len(b),len(aa),len(bb))))

def run():
 mem,examples=collect_memory()
 cp=OUT/'reports/topology_custom.json'; custom=json.loads(cp.read_text()) if cp.exists() else {}
 op=OUT/'reports/topology_overrides.json'; overrides=json.loads(op.read_text()) if op.exists() else {}
 pp=OUT/'reports/topology_patches.json';patches=json.loads(pp.read_text()) if pp.exists() else {}
 unresolved=[]; changes=[]; summary=collections.Counter(); written=[]
 for p in PAGES:
  done=OUT/'reports/topology_completed.json'
  if done.exists() and p['cote'] in json.loads(done.read_text()):continue
  page=p['page'];rel=Path(p['cote'])/(page+'.tex'); f=(SRC/'french'/rel).read_text(); fn=f.splitlines()
  mathflags=[];depth=0
  for line in fn:
   mathflags.append(depth>0)
   depth+=line.count(r'\[')-line.count(r'\]')
   for env in MATHENV:
    depth+=line.count('\\begin{'+env+'}')-line.count('\\end{'+env+'}')
  ep=SRC/'english'/rel; fb=SRC/'french_before'/rel
  epout=OUT/'english_new'/rel
  if p['state of the English']=='already English':epout.write_text(f);continue
  en=ep.read_text() if ep.exists() else ''
  if fb.exists():old=fb.read_text()
  elif 'not at hand' not in p['state of the English'] and ep.exists():old=f
  else:old=''
  if old:
   ol=old.splitlines(); el=base_lines(old,en)
   res=[]; srcmap={}
   for tag,a,b,c,d in difflib.SequenceMatcher(None,ol,fn,autojunk=False).get_opcodes():
    if tag=='equal':
     for k in range(c,d):srcmap[k]=el[a+k-c]
   for i,line in enumerate(fn):
    key=f'{page}:{i+1}'
    if key in overrides:target=overrides[key];unknown=[];summary['override']+=1
    elif i in srcmap:target=srcmap[i];unknown=[];summary['unchanged line']+=1
    else:target,unknown=translate_line(line,mem,custom,mathflags[i]);summary['translated changed line']+=1
    if key in patches:
     for oldtxt,newtxt in patches[key]:
      if oldtxt not in target and newtxt not in target:raise ValueError(f'Stale patch {key}: {oldtxt!r}')
      target=target.replace(oldtxt,newtxt)
     unknown=[]
    if unknown:unresolved.append({'page':page,'line':i+1,'fr':line,'draft':target,'unknown':unknown})
    res.append(target)
  else:
   res=[]
   for i,line in enumerate(fn):
    key=f'{page}:{i+1}'
    if key in overrides:target=overrides[key];unknown=[]
    else:target,unknown=translate_line(line,mem,custom,mathflags[i])
    if key in patches:
     for oldtxt,newtxt in patches[key]:
      if oldtxt not in target and newtxt not in target:raise ValueError(f'Stale patch {key}: {oldtxt!r}')
      target=target.replace(oldtxt,newtxt)
     unknown=[]
    if unknown:unresolved.append({'page':page,'line':i+1,'fr':line,'draft':target,'unknown':unknown})
    res.append(target)
   if not ep.exists():written.append((page,len(fn)))
  epout.parent.mkdir(exist_ok=True,parents=True);epout.write_text('\n'.join(res)+ ('\n' if f.endswith('\n') else ''))
 (OUT/'reports/topology_unresolved.json').write_text(json.dumps(unresolved,ensure_ascii=False,indent=1))
 print('Summary',summary,'unresolved lines',len(unresolved),'spans',sum(len(x['unknown']) for x in unresolved))
 print(collections.Counter(x['page'].split('_scan')[0] for x in unresolved))
if __name__=='__main__' and '--apply' in sys.argv:run()
