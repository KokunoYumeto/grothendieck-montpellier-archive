from c2_ch36 import *
from c2_labels import aux_labels
iv,pr,mc,ev,fl=tables('INVENTORY','PROVENANCE','METHOD_CREDITS','CHECK_EVENTS','READING_FLAGS')
D=A/'C2_production46';ed=aux_labels((D/'TOME.aux').read_text())
s=(B/'chapters/45_descent.tex').read_text();ms={m[3]:m[4].strip() for m in numbered(s)}
ind={x['row_id']:x for x in iv}
def clip(i,j):
 return '\n'.join(s.splitlines()[i-1:j]).strip()
def oldclip(i,j):
 return '\n'.join([x for x in s.splitlines() if not x.startswith(r'\resultslibrary')][i-1:j]).strip()
heads={'sec:xvi-fib':(410,453),'par:xvi-split':(562,593),'par:xvi-composition':(595,634),'sec:xvi-eighteen':(638,681),'par:xvi-two-units':(834,884),'par:xvi-arrows':(886,924),'sec:xvi-transfer':(771,783),'par:xvi-finer':(1305,1344)}
def letter(x):
 lab=x['printed_label']
 j=int(x['row_id'][2:])
 if j in [3543,3544,3549,3550,3552,3558,3561]:return oldclip(740,765)
 if j in [3537,3545,3548,3560,3565,3539]:return oldclip(665,681)
 if j in [3546,3547,3541,3535]:return oldclip(638,664)
 if j==3551:return oldclip(740,753)
 if lab in ms:return ms[lab]
 return oldclip(*heads[lab])
patch=[]
for folder in ['C2_XVI_LIMITS','C2_XVI_FIB']:
 for z in read(A/folder/'DECISIONS.tsv'):
  x=ind[z['row_id']]
  if x['statement']in s:continue
  a=letter(x)
  assert a in s and a and a.count('{')==a.count('}') and a.count(r'\(')==a.count(r'\)'),(x['row_id'],a[:135],a[-135:])
  patch.append(dict(row_id=x['row_id'],prior_scope=x['statement'],statement=a,label=x['printed_label']))
  x['statement']=a
  x['checks']+=' Exact typeset passage in C2_production46/WORDING.tsv. Further conclusions are at the component labels in this row.'
for x in iv[-8:]:
 if x['kind']=='counterexample':x['status']='proved'
for x in pr[2300:]:
 if x['role']in ('rests_on','question')and x['statement']!='paper':x['role']='uses'
 if x['statement'].startswith('Chapter 12 ['):
  k=x['statement'].split('[')[1][:-1]
  x['statement']=dict(zip(['sec:biloc33-polarity','prop:biloc33-principal','prop:biloc33-transport','ce:biloc33-transport','par:biloc33-examples','par:biloc33-lift','par:biloc33-read','thm:biloc33-comma'],['Chapter 12, The polarity of two classes of arrows','Proposition 12.4 (The join in the principal case)','Proposition 12.5 (Transport and stabilization)','Counterexample 12.6 (The two changes of domain in II)','Chapter 12, What is closed?','Chapter 12, From lifting to pullback','Chapter 12, The target of the test','Theorem 12.7 (Maximal comma tests)']))[k]+' ['+k+']'
print('exact',len(patch))
for i in patch:print(i['row_id'],i['statement'][:38],i['statement'][-50:])
if '--apply'in sys.argv:
 write(D/'WORDING.tsv',patch);update(('INVENTORY',iv),('PROVENANCE',pr))
