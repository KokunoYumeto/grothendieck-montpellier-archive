from pathlib import Path
import re,csv,difflib,json,collections,sys
ROOT=Path('/workspace/scratch/11746215f628'); R=ROOT/'archive_work'; O=ROOT/'final_work'
COTES=set('15 16 53 45 46 48 26 35 97 63 136 120 104 66 71 75 141 143 145 147 150 156-6 162-1 32 36 129'.split())
TOK=re.compile(r'\\[A-Za-z]+|\\.|[A-Za-zÀ-ÖØ-öø-ÿ]+|\d+|[^\s]|\s+')
def toks(s):
 out=[];i=0
 while i<len(s):
  if s[i]=='$':
   j=i+1
   while j<len(s):
    if s[j]=='\\':j+=2;continue
    if s[j]=='$':break
    j+=1
   if j<len(s):out.append(s[i:j+1]);i=j+1;continue
  m=re.match(r'\\(?:unsure|illegible)\{',s[i:])
  if m:
   j=i+m.end();depth=1
   while j<len(s) and depth:
    if s[j]=='\\' and j+1<len(s) and not s[j+1].isalpha():j+=2;continue
    if s[j]=='{':depth+=1
    if s[j]=='}':depth-=1
    j+=1
   out.append(s[i:j]);i=j;continue
  m=TOK.match(s,i)
  if m:out.append(m[0]);i=m.end()
  else:out.append(s[i]);i+=1
 return out
def write_tsv(path,fields,rows):
 with path.open('w') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(fields);w.writerows(rows)
def lines(p):return p.read_text().splitlines()
def align(a,e):
 if len(a)==len(e):return e
 # Most original discrepancies are blank separator lines.
 aa=[(i,x) for i,x in enumerate(a) if x.strip()];ee=[x for x in e if x.strip()]
 if len(aa)==len(ee):
  out=['']*len(a)
  for (i,_),x in zip(aa,ee):out[i]=x
  return out
 return None
# translation replacements can be extended in other_lexicon.json; prose mapping is explicit.
LEX={}
LOCAL={}
lexfile=O/'scripts/other_lexicon.json'
if lexfile.exists():LEX=json.loads(lexfile.read_text())
# Learned exact whole marked phrases with identical structure and one translatable leaf.
MEM=collections.defaultdict(collections.Counter)
MARK=re.compile(r'\\(unsure|deleted|inserted|margin|uline|uuline|text|textrm|textit|textbf|emph|handwritten)\{([^{}]*)\}')
def learn(a,e):
 am=list(MARK.finditer(a));em=list(MARK.finditer(e))
 if [x[1] for x in am]==[x[1] for x in em]:
  for x,y in zip(am,em):
   MEM[x[0]][y[0]]+=1
   if x[2] and y[2]:MEM[x[2]][y[2]]+=1
 # Whole lines for duplicated headings.
 if a and e:MEM[a][e]+=1
 # Record aligned plain-prose spans between retained LaTeX/mathematical anchors.
 at,et=toks(a),toks(e)
 for op,i,j,k,l in difflib.SequenceMatcher(None,at,et,autojunk=False).get_opcodes():
  if op=='replace':
   x=''.join(at[i:j]);y=''.join(et[k:l])
   if x.strip() and y.strip() and not any(q in x+y for q in '\\${}'):
    MEM[x][y]+=1
pages=[p for p in csv.DictReader((R/'records/PAGES.tsv').open(),delimiter='\t') if p['cote'] in COTES]
for p in pages:
 base=R/'french_before'/p['cote']/(p['page']+'.tex')
 if not base.exists():continue
 a=lines(base);e=align(a,lines(R/'english'/p['cote']/(p['page']+'.tex')))
 if e:
  for aa,ee in zip(a,e):learn(aa,ee)
def translate_body(s):
 if s in LOCAL:return LOCAL[s]
 if s in LEX:return LEX[s]
 if s in MEM and len(MEM[s])==1:return next(iter(MEM[s]))
 if s.strip() in LEX:return s[:len(s)-len(s.lstrip())]+LEX[s.strip()]+s[len(s.rstrip()):]
 # Alternatives never coalesce, even when they have the same translation.
 if '|' in s:
  return '|'.join(translate_body(x) for x in s.split('|'))
 return s

def transfrag(s):
 if s in LOCAL:return LOCAL[s]
 if s in LEX:return LEX[s]
 if s in MEM and len(MEM[s])==1:return next(iter(MEM[s]))
 out=s
 for _ in range(1):
  new=MARK.sub(lambda m:'\\'+m[1]+'{'+translate_body(m[2])+'}',out)
  if new==out:break
  out=new
 return out

INLINE=re.compile(r'\$(?:\\.|[^$\\])*\$')
def mathtranslate(b,a='',e=''):
 # Mathematical tokens are retained, only known translated word macros change.
 mp={}
 am=list(MARK.finditer(a));em=list(MARK.finditer(e))
 if len(am)==len(em):
  for x,y in zip(am,em):
   if x[1]==y[1]:mp[x[0]]=y[0]
 for x,y in sorted(mp.items(),key=lambda z:-len(z[0])):
  b=b.replace(x,y)
 b=transfrag(b)
 # If a changed text macro needs a fresh translation, defer.
 for m in MARK.finditer(b):
  if m[1] in ('text','textrm','textit') and re.search(r'[A-Za-zÀ-ÿ]{2,}',m[2]):
   if m[0] not in e and m[2] not in LEX and m[2] not in MEM and m[2] not in ('Hom','Aut','Isom','End','Spec','Ker','Im','dim','id','mod','ad','adm','ab','gr','ens'):
    return None
 return b

def mathpatch(a,b,e):
 aa=list(INLINE.finditer(a));bb=list(INLINE.finditer(b));ee=list(INLINE.finditer(e))
 if not aa or len(aa)!=len(bb) or len(aa)!=len(ee):return None
 if INLINE.sub('$M$',a)!=INLINE.sub('$M$',b):return None
 out=e
 for x,y,z in reversed(list(zip(aa,bb,ee))):
  if x[0]==y[0]:continue
  val=mathtranslate(y[0],x[0],z[0])
  if val is None:return None
  out=out[:z.start()]+val+out[z.end():]
 return out

def patch(a,b,e):
 global LOCAL
 LOCAL={}
 am=list(MARK.finditer(a));em=list(MARK.finditer(e))
 if [x[1] for x in am]==[x[1] for x in em]:
  for x,y in zip(am,em):
   LOCAL[x[0]]=y[0];LOCAL[x[2]]=y[2]
 if a==b:return e,'unchanged'
 mp=mathpatch(a,b,e)
 if mp is not None:return mp,'math'
 # Whole-line known translation.
 if b in LEX:return LEX[b],'explicit'
 # Atomic replacements at LaTeX-aware token granularity. An edit is accepted only
 # if all changed source material can be found with enough unchanged context.
 at,bt=toks(a),toks(b);ops=[op for op in difflib.SequenceMatcher(None,at,bt,autojunk=False).get_opcodes() if op[0]!='equal']
 if not ops:return e,'layout'
 ranges=[]
 for _,i,j,k,l in ops:
  # Grow replacement to cover balanced syntax and whole changed command.
  left,right=i,j
  def balanced(x):return x.count('{')==x.count('}') and x.count('$')%2==0
  for n in range(30):
   old=''.join(at[left:right]);new=''.join(at[left:i]+bt[k:l]+at[j:right])
   if old and balanced(old) and balanced(new):break
   if left>0:left-=1
   if right<len(at):right+=1
  ranges.append([left,right])
 # Merge overlapping; map source positions into destination tokens by opcodes.
 merged=[]
 for x in ranges:
  if merged and x[0]<=merged[-1][1]:merged[-1][1]=max(merged[-1][1],x[1])
  else:merged.append(x)
 fullops=difflib.SequenceMatcher(None,at,bt,autojunk=False).get_opcodes()
 def pos(p,right=False):
  vals=[]
  for op,i,j,k,l in fullops:
   if i<=p<=j:
    if op=='equal':vals.append(k+p-i)
    else:
     if p==i:vals.append(k)
     if p==j:vals.append(l)
  return (max(vals) if right else min(vals)) if vals else len(bt)

 edits=[]
 for i,j in merged:
  success=None
  # Entire words included by tokenization. Extend context until unique target.
  for radius in range(0,20):
   l=max(0,i-radius);r=min(len(at),j+radius)
   x=''.join(at[l:r]);y=''.join(bt[pos(l):pos(r,True)])
   tx=transfrag(x);ty=transfrag(y)
   if not tx or not e.count(tx):continue
   occ=a[:sum(len(v) for v in at[:l])].count(x)
   if e.count(tx)>1 and a.count(x)!=e.count(tx):continue
   # Don't import untranslated French: each newly added alphabetic prose token
   # must be unchanged, a LaTeX control word, or explicitly mapped.
   old_words=set(re.findall(r'(?<![\\A-Za-zÀ-ÿ])[A-Za-zÀ-ÿ]{2,}',x))
   new_words=set(re.findall(r'(?<![\\A-Za-zÀ-ÿ])[A-Za-zÀ-ÿ]{2,}',y))
   add=new_words-old_words
   # Plain letter identifiers in math/LaTeX retained, ordinary words reviewed.
   unknown=[w for w in add if w not in ('pt','cm','mm','overlay','baseline','gray','no','head','to','by','l','r','s','very','thin','bend','left','right','dotted','dashed','row','column','sep','ampersand','replacement','small','footnotesize','scriptsize') and w not in LEX and not re.search(r'\\'+re.escape(w)+r'\b',y)]
   if unknown and ty==y:continue
   idx=[m.start() for m in re.finditer(re.escape(tx),e)][occ] if e.count(tx)>1 else e.index(tx)
   # Avoid replacing a fragment cutting a word.
   if tx[0].isalpha() and idx>0 and e[idx-1].isalpha():continue
   if tx[-1].isalpha() and idx+len(tx)<len(e) and e[idx+len(tx)].isalpha():continue
   success=(idx,idx+len(tx),ty);break
  if success is None:return None,'manual'
  edits.append(success)
 if any(edits[i][1]>edits[i+1][0] for i in range(len(edits)-1)):return None,'manual'
 for i,j,y in reversed(edits):e=e[:i]+y+e[j:]
 if e.count('{')-e.count('}') != b.count('{')-b.count('}'):return None,'manual'
 return e,'surgical'

def run():
 overrides={}
 of=O/'scripts/other_overrides.json'
 if of.exists():overrides=json.loads(of.read_text())
 pending=[];events=[]
 for p in pages:
  name=p['page'];c=p['cote'];fr=R/'french'/c/(name+'.tex');cur=lines(fr);orig=lines(R/'english'/c/(name+'.tex'));bp=R/'french_before'/c/(name+'.tex')
  if not bp.exists():
   # No-base pages must be reviewed as a whole; root passes are not invented.
   bp=fr
  old=lines(bp);en=align(old,orig)
  if en is None and name+':ALL' in overrides:en=cur
  if en is None:
   pending.append({'id':name+':ALL','page':name,'line':0,'old_fr':'\n'.join(old),'new_fr':'\n'.join(cur),'old_en':'\n'.join(orig),'kind':'alignment'})
   continue
  out=[]
  for tag,i,j,k,l in difflib.SequenceMatcher(None,old,cur,autojunk=False).get_opcodes():
   if tag=='equal':out.extend(en[i:j]);continue
   if tag=='delete':continue
   oldpart=old[i:j];enpart=en[i:j];newpart=cur[k:l]
   if tag=='replace' and len(oldpart)==len(newpart):
    for offset,(a,b,e) in enumerate(zip(oldpart,newpart,enpart)):
     key=name+':'+str(k+offset+1)
     value,kind=patch(a,b,e)
     if key in overrides:value=overrides[key];kind='explicit'
     if value is None:
      pending.append({'id':key,'page':name,'line':k+offset+1,'old_fr':a,'new_fr':b,'old_en':e,'kind':'line'});value=e
     out.append(value);events.append([key,kind])
   else:
    key=name+':'+str(k+1)+'-'+str(l)
    if key in overrides:
     v=overrides[key].split('\n');assert len(v)==len(newpart),(key,len(v),len(newpart));out.extend(v);events.append([key,'explicit'])
    elif '\n'.join(newpart) in LEX:
     v=LEX['\n'.join(newpart)].split('\n');assert len(v)==len(newpart);out.extend(v)
    else:
     # Safe matching layout blocks with unchanged prose are resolved explicitly next.
     pending.append({'id':key,'page':name,'line':k+1,'old_fr':'\n'.join(oldpart),'new_fr':'\n'.join(newpart),'old_en':'\n'.join(enpart),'kind':'block'});out.extend(newpart)
  assert len(out)==len(cur),(name,len(out),len(cur))
  # Page-level overrides for no-base/current review and checker repair.
  if name+':ALL' in overrides:out=overrides[name+':ALL'].splitlines();assert len(out)==len(cur)
  for n in range(len(out)):
   key=name+':'+str(n+1)
   if key in overrides:out[n]=overrides[key]
  (O/'english_new'/c/(name+'.tex')).write_text('\n'.join(out)+ ('\n' if fr.read_text().endswith('\n') else ''))
 (O/'reports/other_pending.json').write_text(json.dumps(pending,ensure_ascii=False,indent=2))
 (O/'reports/other_events.json').write_text(json.dumps(events))
 print('Pages',len(pages),'pending',len(pending),'events',collections.Counter(x[1] for x in events))
if __name__=='__main__':run()
