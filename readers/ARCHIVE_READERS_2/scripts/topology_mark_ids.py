"""Generate semantically auditable within-line mark permutation candidates."""
from pathlib import Path
import re,json,collections,difflib
from topology_merge import SRC,OUT,PAGES,translate_line
D=OUT/'reports'
mem={k:collections.Counter(dict(v)) for k,v in json.loads((D/'topology_memory.json').read_text()).items()};custom=json.loads((D/'topology_custom.json').read_text())

def clean_comments(t):
 return re.sub(r'(?<!\\)%[^\n]*',lambda m:' '*len(m[0]),t)
def end(t,j):
 depth=1;k=j+1
 while k<len(t):
  if t[k]=='\\':
   m=re.match(r'\\[A-Za-z@]+|\\.',t[k:]);k+=len(m[0]) if m else 1;continue
  if t[k]=='{':depth+=1
  if t[k]=='}':
   depth-=1
   if not depth:return k
  k+=1
 return k

def marks(t):
 t=clean_comments(t);counts=collections.Counter();out=[]
 for m in re.finditer(r'\\(unsure|illegible|deleted|inserted)\s*\{',t):
  kind=m[1];counts[kind]+=1;j=m.end()-1;k=end(t,j);line=t.count('\n',0,m.start())+1
  out.append({'kind':kind,'n':counts[kind],'line':line,'content':t[j+1:k],'start':m.start()})
 return out
pairs=[];train=collections.defaultdict(collections.Counter);linebad=[]
for p in PAGES:
 rel=Path(p['cote'])/(p['page']+'.tex');fm=marks((SRC/'french'/rel).read_text());em=marks((OUT/'english_new'/rel).read_text());f=collections.defaultdict(list);e=collections.defaultdict(list)
 for m in fm:f[(m['line'],m['kind'])].append(m)
 for m in em:e[(m['line'],m['kind'])].append(m)
 for key in f.keys()|e.keys():
  a=f[key];b=e[key]
  if len(a)!=len(b):linebad.append([p['page'],key,a,b]);continue
  if len(a)==1:train[a[0]['content']][b[0]['content']]+=1
  if len(a)>1:pairs.append((p['page'],key,a,b))

def expected(s):
 if s in train:return train[s].most_common(1)[0][0]
 try:return translate_line(s,mem,custom,False)[0]
 except Exception:return s

def norm(s):return re.sub(r'\s+',' ',s).strip().lower()
def score(s,t):
 if norm(s)==norm(t):return 1.0
 return difflib.SequenceMatcher(None,norm(s),norm(t),autojunk=False).ratio()
def assignment(scores):
 # Dynamic programming is adequate after exact same-position matches have been removed.
 n=len(scores);dp={0:(0,[])}
 for row in scores:
  nd={}
  for mask,(cost,assign) in dp.items():
   for j,s in enumerate(row):
    if mask>>j&1:continue
    mm=mask|1<<j;cc=cost+s
    if mm not in nd or cc>nd[mm][0]:nd[mm]=(cc,assign+[j])
  dp=nd
 return dp[(1<<n)-1]
candidates=[];total=0
for page,key,a,b in pairs:
 total+=1;xp=[expected(x['content']) for x in a]
 unresolved=[i for i in range(len(a)) if norm(xp[i])!=norm(b[i]['content'])]
 if not unresolved:continue
 if len(unresolved)>13:
  candidates.append({'page':page,'line':key[0],'kind':key[1],'reason':'large unresolved set','FR':a,'EN':b,'expected':xp});continue
 ss=[[score(xp[i],b[j]['content']) for j in unresolved] for i in unresolved]
 value,order=assignment(ss);same=sum(ss[k][k] for k in range(len(ss)))
 if order!=list(range(len(ss))) and value-same>.20:
  perm=list(range(len(a)))
  for ii,jj in enumerate(order):perm[unresolved[ii]]=unresolved[jj]
  candidates.append({'page':page,'line':key[0],'kind':key[1],'gain':round(value-same,3),'FR_to_EN_local':perm,'FR':a,'EN':b,'expected':xp})
(D/'topology_MARK_ID_CANDIDATES.json').write_text(json.dumps(candidates,ensure_ascii=False,indent=1))
(D/'topology_MARK_LINE_MISMATCHES.json').write_text(json.dumps(linebad,ensure_ascii=False,indent=1))
print('multi-mark line groups',total,'candidate permutations',len(candidates),'line count discrepancies',len(linebad))
for q in candidates:
 print('\n'+q['page']+':'+str(q['line'])+' '+q['kind']+' gain '+str(q.get('gain')))
 for lang in ['FR','EN']:
  print(lang,'; '.join(f"{m['n']}: {m['content'][:220]}" for m in q[lang]))
