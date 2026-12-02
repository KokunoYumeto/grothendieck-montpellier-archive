import re,csv,json
from pathlib import Path
R=Path('archive_work');O=Path('final_work');cs=set('15 16 53 45 46 48 26 35 97 63 136 120 104 66 71 75 141 143 145 147 150 156-6 162-1 32 36 129'.split());out=[]
class Mark:
 def __init__(self,pos,body):self.pos=pos;self.body=body
 def __getitem__(self,k):return self.body
 def start(self):return self.pos
class Leaf:
 def finditer(self,s):
  out=[]
  for m in re.finditer(r'\\unsure\{',s):
   i=m.end();j=i;depth=1
   while j<len(s) and depth:
    if s[j]=='\\' and j+1<len(s) and not s[j+1].isalpha():j+=2;continue
    if s[j]=='{':depth+=1
    if s[j]=='}':depth-=1
    j+=1
   out.append(Mark(m.start(),s[i:j-1]))
  return out
leaf=Leaf()
for p in csv.DictReader((R/'records/PAGES.tsv').open(),delimiter='\t'):
 if p['cote'] not in cs:continue
 f=(R/'french'/p['cote']/(p['page']+'.tex')).read_text();e=(O/'english_new'/p['cote']/(p['page']+'.tex')).read_text();aa=list(leaf.finditer(f));bb=list(leaf.finditer(e))
 if len(aa)!=len(bb):print('UNPAIRED',p['page'],len(aa),len(bb));continue
 for x,y in zip(aa,bb):
  if x[1]==y[1]:continue
  words=re.findall(r'(?<!\\)[A-Za-zÀ-ÖØ-öø-ÿ]+',re.sub(r'\\[A-Za-z]+','',x[1]))
  if not words or max(map(len,words))>2:continue
  bef=f[:x.start()]; math=(len(re.findall(r'(?<!\\)\$',bef))%2==1 or bef.rfind('\\[')>bef.rfind('\\]') or bef.rfind('\\(')>bef.rfind('\\)') or bef.rfind('\\begin{tikzcd}')>bef.rfind('\\end{tikzcd}'))
  if not math:continue
  n=bef.count('\n')+1;fl=f.splitlines()[n-1];el=e.splitlines()[n-1];out.append([p['page'],n,x[1],y[1],fl,el])
(O/'reports/other_math_mark_candidates.json').write_text(json.dumps(out,ensure_ascii=False,indent=2));print('Math short-mark candidates',len(out))
for i,r in enumerate(out):print(i,*r[:4],sep=' | ')
