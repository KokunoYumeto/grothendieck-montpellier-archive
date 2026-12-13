from c2_ch36 import *
names=['INVENTORY','PROVENANCE','METHOD_CREDITS','CHECK_EVENTS','READING_FLAGS']
iv,pr,mc,ev,fl=t=tables(*names)
D=A/'C2_R35';rd=read(D/'DECISIONS.tsv')
ids={x['row_id']for x in rd};raw={x['eid']:x for x in read(Path('input/B/index/ENTRIES_TOME.tsv'))}
for x in iv:
 if x['row_id']not in ids:continue
 if x['source']=='index':
  msg=json.loads(raw[x['source_id']]['text'].strip().rstrip(','))['statement']
  x['reason']=x['reason'].replace(' Indexed scope — '+msg+' ',' ')
 x['credited_to']=x['credited_to'].replace('lines 235–296, 301–360','lines 183–203, 235–296, 301–360 and 384–401')
for x in mc[878:]:
 x['locator']=x['locator'].replace('lines 301–338','lines 183–203, 301 and 340–360').replace('lines 340–360','lines 384–401')
for x in pr[2300:]:
 if x['role'] in ('corrects','extends'):
  x['new_and_whose']=('Correction. 'if x['role']=='corrects'else'Extension. ')+x['new_and_whose']
  x['role']='uses'
 x['names']=x['names'].replace('Schaefer and Wolff','Schaefer; Wolff')
 if 'Chapter 12' in x['statement'] or x['statement'].startswith(('Proposition 12.','Counterexample 12.','Theorem 12.')):
  if x['sources'] in {m['key'] for m in read(D/'SOURCE_RECEIPTS.tsv')}:
   x['sources']+=' — '+next(m['pages_or_locus'].split(',')[0] for m in read(D/'SOURCE_RECEIPTS.tsv') if m['key']==x['sources'])
for x in [x for x in iv if x['row_id']in ids]+ev[10270:]:
 field='reason' if 'reason'in x else 'outcome';s=x[field]
 for a,b in [('X→Y along Y′→Y ends at Y′',r'\(X\to Y\) along \(Y^\prime\to Y\) ends at \(Y^\prime\)'),('Q(X→e) isomorphic to X→e',r'\(Q(X\to e)\) isomorphic to \(X\to e\)'),('Meet with 2',r'Meet with \(2\)'),('of W outside A',r'of \(W\) outside \(A\)'),('on [3]',r'on \([3]\)'),('on [2]',r'on \([2]\)'),('identify L.',r'identify \(L\).'),('inside W,',r'inside \(W\),'),('element p in P',r'element \(p\) in \(P\)'),('generator in Q.',r'generator in \(Q\).'),('require p,',r'require \(p\),'),('Both endpoints must be allowed as the chosen starting endpoint.','One orientation suffices for all base isomorphisms. A fixed base diagram with only its first endpoint tested would miss the reverse case.')]:
  s=s.replace(a,b)
 x[field]=s
for x in fl[295:]:
 if x['line']=='52':
  x['transcription_has']=r'\(\alpha_0:P\to Q\), \(\beta_0:Q\to P\)'
  x['likely_reading']=r'\(\beta_0:P\to Q\), \(\alpha_0:Q\to P\)'
 if x['line']=='18':
  x['transcription_has']=r'\((i,j)\)';x['likely_reading']=r'\((i,p)\)';x['why']=r'The square and the same line specify \(p\).'
assert all(x['role']in ['uses','idea','completes','new'] for x in pr[2300:])
update(*zip(names,t))
write(D/'DECISIONS.tsv',[x for x in iv if x['row_id']in ids])
for n,rows,l in zip(names[1:],t[1:],[2369,878,10373,295]):write(D/('APPLIED_'+n+'.tsv'),rows[l:])
