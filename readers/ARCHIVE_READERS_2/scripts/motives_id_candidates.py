import re,json,collections,difflib
from pathlib import Path
O=Path('/workspace/scratch/11746215f628/final_work');S=O.parent/'archive_work';R=O/'reports'
KINDS={'unsure':'U','deleted':'D','inserted':'I','illegible':'L','margin':'M'}
def get(s):
 c=collections.Counter();out=[]
 for m in re.finditer(r'\\(unsure|deleted|inserted|illegible|margin)\s*\{',s):
  # Builder skips commented material.
  bol=s.rfind('\n',0,m.start())+1
  if re.search(r'(?<!\\)%',s[bol:m.start()]):continue
  kind=m[1];c[kind]+=1;i=m.end();d=1;j=i
  while j<len(s) and d:
   if s[j]=='\\':j+=2;continue
   d+=(s[j]=='{')-(s[j]=='}');j+=1
  out.append({'kind':kind,'n':c[kind],'line':s[:m.start()].count('\n')+1,'arg':s[i:j-1],'pos':m.start()})
 return out
allpages={};cands=[]
for p in sorted((O/'english_new').rglob('*.tex')):
 if p.parent.name not in ['10','12','13']:continue
 if p.stem.startswith('10_') and int(p.stem[-3:]) in list(range(2,18))+list(range(19,24)):continue
 en=p.read_text();fr=(S/'french'/p.relative_to(O/'english_new')).read_text();a=get(fr);b=get(en)
 allpages[p.stem]={'fr':a,'en':b}
 for kind in KINDS:
  aa=[x for x in a if x['kind']==kind];bb=[x for x in b if x['kind']==kind]
  assert len(aa)==len(bb),(p,kind)
  for line in sorted({x['line'] for x in aa}|{x['line'] for x in bb}):
   x=[z for z in aa if z['line']==line];y=[z for z in bb if z['line']==line]
   if len(x)<2 and len(y)<2:continue
   if len(x)!=len(y):cands.append({'page':p.stem,'kind':kind,'line':line,'reason':'line counts','fr':x,'en':y});continue
   xx=collections.Counter(z['arg'] for z in x);yy=collections.Counter(z['arg'] for z in y)
   moves=[]
   for z in x:
    arg=z['arg']
    if len(arg.strip())<2:continue
    if xx[arg]==1 and yy[arg]==1:
     w=next(t for t in y if t['arg']==arg)
     if z['n']!=w['n']:moves.append([z['n'],w['n'],arg])
   if moves:cands.append({'page':p.stem,'kind':kind,'line':line,'reason':'exact anchor moved','moves':moves,'fr':x,'en':y})
(R/'motives_ID_INVENTORY.json').write_text(json.dumps(allpages,ensure_ascii=False,indent=2))
(R/'motives_ID_CANDIDATES.json').write_text(json.dumps(cands,ensure_ascii=False,indent=2))
print('CANDIDATES',len(cands),collections.Counter(x['reason'] for x in cands))
for i,r in enumerate(cands):
 print('\n',i,r['page'],r['line'],r['kind'],r['reason'])
 for side in ['fr','en']:
  print(side,'; '.join(str(t['n'])+':'+t['arg'][:120].replace('\n',' ') for t in r[side]))
