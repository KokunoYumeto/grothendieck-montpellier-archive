from c2_ch36 import *
D=A/'C2_XV43'
text=(B/'chapters/43_tests.tex').read_text()
seq=numbered(text); index={m[3]:(j+1,m)for j,m in enumerate(seq)}
names=['INVENTORY','CHECK_EVENTS','PROVENANCE','METHOD_CREDITS','READING_FLAGS','SOURCE_TIERS']
inv,ev,pr,mc,fl,ti=items=tables(*names);lens=list(map(len,items))
ix={x['row_id']:x for x in inv};decisions=[];sc=[];findings=[]
grp=sys.argv[1];p=A/('C2_XV43_'+grp)
nums={'RIGHT':(1,2),'TEST':(3,6),'CYL':(7,9)}
start,end=nums[grp]
assert lens[-1]==1669+start and len(seq)>=end,(lens,len(seq))
def standard(x):
 x=x.copy()
 if 'type'in x:
  x['type']={'additional proof and source check':'targeted proof check','same-model re-proof':'independent re-proof','targeted proof and source check':'targeted proof check','same-model independent re-proof':'independent re-proof'}.get(x['type'],x['type'])
 if 'names'in x:
  for v in ['Georges ','A. K. ','Alexander ','Denis-Charles ','Allen ']:
   x['names']=x['names'].replace(v,'')
  x['names']=x['names'].replace(', ',';')
  x['checked_by']+=' and coordinating comparison, '+who
 return x
for name,arr in zip(names[1:],items[1:]):
 for row in read(p/(name+'_candidate.tsv')):
  z=standard(row)
  assert set(z)==set(arr[0]),z
  arr.append(z)
for row in read(p/'INVENTORY_candidate.tsv'):
 x=ix[row['row_id']]
 assert x['source_id']==row['source_id'] and not x['status'],x
 x.update(row)
 s42=(B/'chapters/42_presheaves.tex').read_text()
 excerpt={
 'B-03427':('Given '+r'\(U\hookrightarrow T\)', 'Right lifting persists'),
 'B-03430':('The proposed direct proof','We next examine'),
 'B-03433':('The last membership on XV','In sets take'),
 'B-03434':('In the presheaf argument','In the abstract argument'),
 'B-03435':('In (8.4.2)--(8.4.3)','For '+r'\(B=A/a\) one can test'),
 'B-03437':('On XV, p.~108','The test applies'),
 'B-03438':('The reference on p.~112','There the attaching'),
 'B-03439':('On XV, p.~116','cancelled fibration axiom.'),
 'B-03441':('In the abstract argument','We use the name mapping cylinder'),
 'B-03425':(r'This is \emph{Pursuing Stacks}', 'See Maltsiniotis'),
 'B-03426':(r'In \emph{Pursuing Stacks}, p.~49', 'The proposed direct proof')}
 if x['row_id'] in excerpt:
  a,b=excerpt[x['row_id']];i=text.index(a);j=text.index(b,i)
  x['statement']=text[i:j+(len(b) if x['row_id']=='B-03439'else 0)].strip()
 elif x['row_id']=='B-03436':
  x['statement']=s42[s42.index('The first sign in (8.2.4)'):s42.index('The presheaf model criterion uses')].strip()
 else:x['statement']=index[x['printed_label']][1][4].strip()
 if x['row_id']=='B-03426':x['reason']+=' The two product computations refute the plural reading in the transcription. The parenthesis in the manuscript and the singular of the 2010 edition confine the assertion to the last example.'
 assert x['statement']in text+s42
 x['checks']+=' Compared at assembly by the coordinator, '+who+', '+now+'.'
 decisions.append(x)
if grp=='RIGHT':
 assert len(decisions)==2
 ev.append(make(seq[1][3],'C2_XV43/RIGHT_COMPARISON.md','targeted proof check','Read Cisinski 4.3.13–14, 4.4.30 and 6.1.11. The direct adjunction works without accessibility. The deck presentation has quotient free of rank two by monic division. Confirmed the degree zero and relative conventions.'))
 ev.append(make(seq[1][3],'C2_XV43_RIGHT/controls.py','computation or formal certificate','Reran byte-identically. Two automorphisms and two Smith forms, finite lifts and incompatible endpoints, disk relations at integer heights.'))
 ev.append(make(seq[1][3],'C2_XV43_STRONG/COMPARISON.md','targeted proof check','Compared the reverse direction of the square. The pullback along the splitting gives the universal bundle, while the other total space has a circle retract.','blind37 and coordinator'))
 if '## Message 009'not in (B/'PROGRESS_LEDGER.md').read_text():
  note='## Message 009 · 11 December 2026, 19:01:20 UTC\n\nReceived at the folder check while point 08 was already being packaged. Digest 112a0b4b96ee99db2d60969b53ccf40b0db092fecee863443e0c7e40cd2f1270. The series session reports only arXiv:2606.11030v1 of Cox, Kamsma and Rosický, Cellular generation revisited, and no correction found. No new source attached. The qualification in 40.2 and its comparisons remains confined to version 1. The request for a later version is closed. The three outside pages of 005 remain outstanding. This is a version report, with no new mathematical decision.'
  add('PROGRESS_LEDGER.md',note)
  with open('run/PROGRESS_LEDGER.md','a')as f:print('\n'+note,file=f)
if grp=='TEST':
 for i,body in enumerate(['The counit comma is the category of elements for the slice. Extension is forced by the terminal value of the functor on the slice.', 'All 364 tested classifiers extend. 18 projections have the indicated sections and homotopies, 42 fail the section requirement.', 'Both adjoints exist, yet the middle object has no constant lift. The test domains through dimension four were checked.', 'Seven sieves for each shape. Endpoint and inverse image tests under extensions, with failures for the negative controls. Product counts 10 against 9 and 8 against 9.'],2):
  ev.append(make(seq[i][3],'C2_XV43_TEST/controls.py'if i>2 else 'C2_XV43/TEST_FIRST.md','computation or formal certificate'if i>2 else'targeted proof check',body))
if grp=='CYL':
 ev.append(make(seq[8][3],'C2_XV43/pairs.py','computation or formal certificate','Formed both set pushouts as quotients. Of 2,495 tests, 1,976 fail the weak projection. In the two singleton coordinate target case only singleton middle coordinates pass.'))
 ev.append(make(seq[8][3],'C2_XV43_CYL/controls.py','computation or formal certificate','Verified the prescribed folds, opposite composites, complement, conjugation and monoid tests. Rerun byte-identical.'))
 ev.append(make(seq[7][3],'C2_XV43/CYL_FIRST.md','independent re-proof','Agreement on the test for the attaching endpoint, before consulting this proof. The prior exposure to the full short 8.6 proof is explicit. The additional obstruction for arbitrary factorization uses pairs rather than the prescribed injection calculation.'))
for n in range(start,end+1):
 m=seq[n-1];k=m[3];nr='43.'+str(n)
 rr=[x for x in pr[lens[2]:]if x['statement'].endswith('['+k+']')]
 assert rr and all(nr in x['statement']for x in rr),[k,rr[:1]]
 tx=next(x for x in ti[lens[-1]:]if x['printed_label']==k)
 why=tx['basis'];tier=tx['tier']
 known=tier=='a' or n==1;kind='k'if known else'o'if n==2 else'r'
 details=tx['search_record']
 if n==2:details+=' The search for a simultaneous strict square on all reversible localizers found no matching statement. See records/C2_XV43_RIGHT/COMPARISON.md and C2_XV43_STRONG/COMPARISON.md for the independent comparison and earlier internal results.'
 ref=' / '.join(t['sources']+' '+t['locators'] for t in rr)
 desc='known, cited'if known else'false as stated, with counterexample and corrected statement'if m[1]=='counterexample'else'proved'
 inv.append(dict(row_id='B-PRINTED-C2-'+nr.replace('.','-'),source='printed statement',source_id=k,kind=m[1],statement=m[4].strip(),place='Chapter 43, '+nr,printed_label=k,status=desc,checks=who+' and section reviewers, '+now+'. '+details,credited_to=('Known result as in the sources. 'if known else'Combined scope, '+who+'. ')+ref,reason=why,processing_state='Checked at stated scope.',source_title=m[2],printed_components=k))
 sc.append('|'.join([k,kind,why.replace('\n',' ')]));findings.append('- '+nr+' ['+k+'] '+desc.capitalize()+'. '+why)
for arr in items:assert all(set(x)==set(arr[0]) for x in arr)
print(lens,list(map(len,items)),[x['row_id']for x in decisions])
if '--apply'in sys.argv:
 update(*zip(names,items))
 for name,arr,l in zip(names,items,lens):
  if arr[l:]:write(p/('INSERTED_'+name+'.tsv'),arr[l:])
 write(p/'DECISIONS.tsv',decisions)
 insert_scopes('\n'.join(sc));add('NEW_FINDINGS.md',('## Chapter 43. Test categories and change of base\n\n'if start==1 else '')+'\n'.join(findings))
