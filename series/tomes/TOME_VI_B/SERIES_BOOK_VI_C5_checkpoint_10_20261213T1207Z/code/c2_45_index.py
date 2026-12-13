from c2_ch36 import *
D=A/('C2_XVI_'+sys.argv[1])
names=['INVENTORY','CHECK_EVENTS','PROVENANCE','METHOD_CREDITS','READING_FLAGS','SOURCE_TIERS']
iv,ev,pr,mc,fl,ti=t=tables(*names);old=list(map(len,t))
ix={x['row_id']:x for x in iv}
path=B/'chapters/45_descent.tex';text=path.read_text()
dec=[]
for n,a in zip(names,t):
 srcf=D/(n+'_candidate.tsv')
 if not srcf.exists():continue
 for x in read(srcf):
  if n=='INVENTORY':
   y=ix[x['row_id']]
   assert not y['status'] and x['source_id']==y['source_id']
   y.update(x)
   if x['printed_label']!='not printed':assert r'\label{'+x['printed_label']+'}'in text,x['printed_label']
   y['checks']+=' Coordinating comparison in records/C2_XVI_OPEN and '+D.name+', '+who+', '+now+'.'
   dec.append(y)
  else:
   if n=='PROVENANCE':
    x['names']=x['names'].split()[-1];x['checked_by']+=' and coordinator, '+who
   if n=='READING_FLAGS' and x in a:continue
   if n=='SOURCE_TIERS':
    if x['printed_label']not in [m[3] for m in numbered(text)]:continue
    assert x['printed_label']not in [w['printed_label']for w in ti]
    x['search_record']+=' See also records/C2_XVI_OPEN/PRIOR.md.'
   a.append(x)
if sys.argv[1]=='LIMITS':
 assert src('XVI_LIMITS','limits.tex') in text
 ev.append(make('thm:xvi-fibre-size','records/C2_XVI_OPEN/FILTERED_COMPARISON.md','targeted proof check','Checked on the fixed integer fence. No separate support implies P(e)=e. Thus repleteness is enough, without homotopy invariance. The simultaneous cocone technique proves the stronger sequential version.'))
 ev.append(make('prop:xvi-perfect-colimits','records/C2_XVI_OPEN/FILTERED_COMPARISON.md','targeted proof check','Maltsiniotis, Propositions 3.2.3 and 3.2.18, Remark 3.2.19. Filtered closure is already known. This corrects the negative parenthesis of XVI and supports the positive reduction to perfect maps.'))
for a in t:assert all(set(x)==set(a[0])for x in a)
print(old,list(map(len,t)),[(x['row_id'],x['status'])for x in dec])
if '--apply'in sys.argv:
 update(*zip(names,t));write(D/'DECISIONS.tsv',dec)
 for n,a,l in zip(names,t,old):
  if len(a)>l:write(D/('APPLIED_'+n+'.tsv'),a[l:])
