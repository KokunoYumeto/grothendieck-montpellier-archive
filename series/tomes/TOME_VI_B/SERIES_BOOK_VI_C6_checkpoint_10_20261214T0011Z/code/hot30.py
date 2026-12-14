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











rx=r'\\begin\{(lemma|theorem|proposition|corollary|counterexample|remark)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}\s*(.*?)\\end\{\1\}'
idx={x['eid']:x for x in rows(I/'ENTRIES_TOME.tsv')}
lib={x['eid']:x for x in rows(I/'LIBRARY.tsv')}
si={i:json.loads(l) for i,l in enumerate((I/'STACKS_INTEGRATION.jsonl').read_text().splitlines(),1)}
inv,prov,tiers,events,integr,lit=[rows(B/name) for name in ['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv','INTEGRATION_LINKS.tsv','LITERATURE.tsv']]
assert len(integr)==355
ic={x['source_id']:x for x in inv if x['source'] in ['index','idea']}
def event(label,eid,t,why,who=WHO,at=NOW):
 events.append(dict(statement_id=label,date=at,who=who,type=t,outcome=why,original_statement_id=eid))
flags=rows(B/'READING_FLAGS.tsv')
updates={};receipts=[];nbib=0;status=[];sections=[];finds=[];parts=[]
def edit(p,a,b):
 t=updates.get(p) or p.read_text()
 assert t.count(a)==1,a
 updates[p]=t.replace(a,b,1)




import sys
unit=sys.argv[1]
N=B/('records/'+unit)
assert unit=='hot30'
F=B/'records/independent_hot30';blind=B/'records/independent_hotblind30'
N.mkdir(exist_ok=True)
textfile='hot_fibrations.tex';num0=61;qty=15;nx=13;nbib=1
sub='Fibre comparisons and finite failures of composition'
tag='HOT';who=BASE+'galois29 with fibrationblind29 and root'
for k in ['BEFORE','BEFORE_9']:assert sha(F/(k+'.md')) in (F/(k+'.sha256')).read_text()
for k,v in [('MANUSCRIPT','MANUSCRIPT'),('HOT','HOT_PROOFS')]:assert sha(blind/(v+'.md')) in (blind/(k+'.freeze')).read_text()
assert sha(blind/'hot_controls.out')==sha(H/'roothotblind30.out')
savefile=F/'scope.txt';shutil.copy2(savefile,N/'scope.txt')
assert len(tiers)==845+num0-30 and len(inv)==len(tiers)+4729
src=str(F.relative_to(B))+'/'
record='records/'+unit+'/COMPARISON.md'
ks=(F/textfile).read_text().strip()+'\n'

newenv=[
 ('mark','The marked fibre','counterexample',r'An automorphism of the reflected circle bundle can fix the marked fibre pointwise without being the identity.'),
 ('sign','Signs in the quotient','proposition',r'In the six-object sphere construction the signs of the two arrow orbits multiply. The diagonal quotient with the reflected circle has rational Betti numbers \(1,0,0,1\).'),
 ('proper','A proper inclusion','counterexample',r'The fibre formula for a proper functor does not imply local constancy of the right image of a constant.'),
 ('internal','The internal Hom argument','proposition',r'With locally constant internal Homs preserved by restriction and tensor unit pulled back from the point, cohomological equivalence implies full faithfulness on local systems. Constant equivalence alone does not suffice.')]
for k,title,env,st in newenv:
 pat=r'\\paragraph\{[^}]+\}\\label\{par:hot30-'+k+r'\}\s*'
 m=re.search(pat,ks);assert m
 t=ks[m.end():];pos=re.search(r'\\paragraph\{|\\begin\{counterexample\}',t)
 end=pos.start() if pos else len(t)
 ks=ks[:m.start()]+r'\begin{'+env+'}['+title+']\n'+r'\label{par:hot30-'+k+'}\n'+st+'\n\\end{'+env+'}\n\\begin{proof}\n'+t[:end].strip()+'\n\\end{proof}\n\n'+t[end:]
ks=ks.strip()+'\n'
flags.append(dict(cote='157-1',page_file='157-1_scan087.tex',line='11',transcription_has=r'H^{\cdot}(Z,k)^G\longrightarrow H^{\cdot}(Z,k)^G',likely_reading=r'H^{\cdot}(Z,k)^G\longrightarrow H^{\cdot}(Z,k)',why='The assumption on the inclusion in lines 8–14 requires a nonisomorphism. A repeated superscript would make that premise impossible. Compare the sign example on scan 88. Could be a slip in the manuscript.',how_sure='possible'))
ps=list(re.finditer(rx,ks,re.S));assert len(ps)==qty,[m[3] for m in ps]
labs={j+num0:m[3] for j,m in enumerate(ps)}
scope={s.split('|')[0]:s.split('|')[1:] for s in (N/'scope.txt').read_text().splitlines() if s}
assert [l.split('-',1)[1] for l in labs.values()]==list(scope),labs
labno={v:i for i,v in labs.items()}
pm=rows(B/'HIS_PASSAGES.tsv')
bib=(F/'addition.bib').read_text().rstrip()
newkeys=re.findall(r'@\w+\{([^,]+),',bib)
lr={x['key']:x for x in lit}
assert len(newkeys)==nbib and not set(newkeys)&set(lr),newkeys
for k in newkeys:
 x=dict.fromkeys(lit[0],'')
 x.update(key=k,access_tier='a',source='TOME_references.bib',authors=re.search(r'author\s*=\s*\{(.*?)\},\s*(?:title|\n)',bib.split('{'+k+',',1)[1],re.S)[1].strip('{}'))
 lit.append(x);lr[k]=x
lp={}
for y,k in re.findall(r'\\cite\[([^\]]*)\]\{([^}]+)\}',ks):
 assert k in lr,k
 lp.setdefault(k,dict(locator=''))
 y=' '.join(y.split())
 if y not in lp[k]['locator']:lp[k]['locator']+=y+' / '
for k in set(t for args in scope.values() for t in args[-1].split()):
 assert k in lr,k
 if k not in lp:lp[k]=dict(locator=lr[k]['scope'][:250])
for k,h in lp.items():
 entry=lr[k];entry['access_tier']='a'
 entry['reading_record']=(entry['reading_record']+' '+src+' and '+record+'.').strip()
 entry['scope']=(entry['scope']+' Chapter 8. '+h['locator']).strip()
save(N/'PRIMARY_LOCATORS.tsv',[dict(key=k,locators=h['locator']) for k,h in lp.items()])
assert set(re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',ks))<=set(lp)
p=B/'TOME_references.bib';updates[p]=p.read_text().rstrip()+'\n\n'+bib+'\n'
docs=[];admitted={};notes=[];leads=[]
places=rows((F if unit!='spectral30' else N)/'PLACEMENT.tsv')
assert len(places)==nx
for j,m in enumerate(ps):
 num=j+num0;lab=m[3];key="types-failure" if lab=="ce:coeff29-types" else lab.split('-',1)[1];role,a,extra=scope[key];head=m[2];place='Chapter 8, 8.'+str(num)
 part=ks[m.start():(ps[j+1].start() if j+1<len(ps) else len(ks))]
 ss=sorted(set(re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',part))|set(extra.split()))
 for k in ss:assert k in lr,k
 loc=' / '.join(' '.join(y.split())+' '+k for y,k in re.findall(r'\\cite\[([^\]]*)\]\{([^}]+)\}',part))+' '+' / '.join(k+' '+lp[k]['locator'] for k in extra.split())
 what=m[1].capitalize()+' 8.'+str(num)+' ['+lab+']'
 stxt=m[4].strip()
 docs.append(dict(n=num,label=lab,env=m[1],title=head,statement=stxt))
 zlist=[x for x in places if x['label']==lab]
 attribution=('Known. ' if role=='k' else ('Ours. ' if role=='o' else 'Refinement and verification. '))+' '.join(dict.fromkeys(z['comparison'] for z in zlist))

 credit=attribution+' See '+src+'source registers, PLACEMENT.tsv and '+record+'.'
 audit=who+' '+NOW+' targeted proof check. See '+record+', '+src+'PLACEMENT.tsv and CHECK_EVENTS.tsv at '+lab+'.'
 st='known, cited' if role=='k' else 'proved'
 fields=dict(statement=stxt,place=place,printed_label=lab,status=st,checks=audit,credited_to=credit,reason=a,processing_state='mathematical scope recorded; production tracked separately',printed_components=lab)
 inv.append(dict(row_id='B-PRINTED-'+unit.upper()+'-'+str(num),source='printed statement',source_id=lab,kind=m[1],source_title=head,**fields))
 event(lab,lab,'targeted proof check',a+' '+record,WHO)
 prov.append(dict(statement=what,role='uses' if role=='k' else 'extends',names='; '.join(lr[k]['authors'] for k in ss),sources='; '.join(ss),locators=loc,new_and_whose=attribution+' '+a,read=src+'PRIMARY_LOCATORS.tsv, '+record,checked_by=who,checked_at=NOW))
 tiers.append(dict(printed_label=lab,tier='a' if role=='k' else 'd',scope=head,human_inputs_access='a: '+loc,basis=attribution+' '+a,search_record=record))
 status.append(lab+'|'+role+'|'+a)
 if role!='k':
  notes.append('- '+what+' — proved with the stated hypotheses. '+a+' '+credit)
  leads.append(a.rstrip('.')+r' (proved, \ref{'+lab+r'}, p.~\pageref{'+lab+'}).')
for x in places:
 e=x['eid'];z=ic[e];assert z['row_id']==x['row_id'] and not z['status'],e
 lab=x['label'];place='Chapter 8, 8.'+str(labno[lab])
 assert not any(t.get('eid')==e for t in si.values())
 if e in lib:assert e=='E:GALOIS:B.14' and r'\resultslibrary{615.4}' in ks
 why=x['comparison']
 audit=who+' See '+src+' (including proof and search records), '+str(blind.relative_to(B))+' and '+record+'. '+x['statement_at']+' / '+x['proof_at']+'.'
 comp=lab;st='proved'
 if e in ('E:GALOIS:C.6','E:GALOIS:C.13','E:GALOIS:B.8'):st='known, cited'
 if e=='E:GALOIS:C.7':comp+='; rem:coeff30-components'
 if e=='E:GALOIS:C.14':comp+='; rem:coeff30-toen'
 if e=='E:GALOIS:B.6':st='false as stated'
 if e=='E:GALOIS:B.7':comp+='; thm:fib30-bare; thm:fib30-loop; thm:fib30-literal; thm:fib30-section; thm:fib30-proper; thm:fib30-ring'
 if e=='E:GALOIS:B.14':
  comp+='; thm:fib30-bare; thm:fib30-loop'
  st='open in part. Both bare assertions proved. Spectral properness under study'
  why+=' No survivor is recorded for the dropped public unit. The live page contains an empty anchor. Link by the original number as instructed. Both bare clauses proved, spectral part tracked separately.'
 if unit=='hot30':
  if e=='E:GALOIS:D.1':st='proved under invariance by isomorphism of arrows. False without this for a fixed choice of pullbacks'
  if e in ['E:GALOIS:D.6','E:GALOIS:D.8']:st='known, cited'
  if e in ['E:GALOIS:D.3','E:GALOIS:D.4','E:GALOIS:D.5','E:GALOIS:D.9','E:GALOIS:D.12','E:BISITE:A.20']:st='false as stated'
  if e.endswith(':D.9'):comp+='; par:hot30-mark; par:hot30-sign; par:hot30-proper; par:hot30-internal'
  if e.endswith(':D.5'):comp+='; ce:hot30-twist; ce:hot30-section'
  event(lab,e,'targeted proof check',why+' '+x['statement_at']+' / '+x['proof_at']+' '+src+'PLACEMENT.tsv.',BASE+'galois29')
  event(lab,e,'independent re-proof','Independent same-model check, records/independent_hotblind30/HOT_PROOFS.md and MANUSCRIPT.md. '+why,BASE+'fibrationblind29','2026-12-10T23:54:59Z')
  if e.endswith((':D.1',':D.3',':D.4',':D.5',':D.9',':D.12')):event(lab,e,'computation or formal certificate','Finite controls and recorded comparisons. See records/independent_hotblind30/hot_controls.out and '+record+'.')
 z.update(statement=idx[e]['text'],place=place,printed_label=lab,status=st,checks=audit,credited_to=why+' Literature, attachments, our papers, web and Hexagon search in '+src+' and '+record+'.',reason=why,processing_state='mathematical scope recorded; production tracked separately',printed_components=comp)
 admitted[e]=dict(row=z['row_id'],label=lab,status=st)
for key in ('mark','sign','proper','internal'):
 event('par:hot30-'+key,'E:GALOIS:D.9','independent re-proof','Separate worker on the version and the qualification of the manuscript assertions. See records/independent_hotblind30/MANUSCRIPT.md.',BASE+'fibrationblind29','2026-12-10T23:54:59Z')
for z in inv:
 if z['source']=='printed statement' and z['row_id'].startswith('B-PRINTED-GALOIS29-'):z['checks']=z['checks'].replace('source_check.tsv','PLACEMENT.tsv')
s=B/'code/build_statement_status.py';v=s.read_text();marker='\n"""\n\ndef read(path)'
assert v.count(marker)==1
updates[s]=v.replace(marker,'\n'+'\n'.join(status)+marker,1)
p=B/'chapters/spectral_tests.tex'
mk=r'\section{What remains open for spectral coefficients}'
edit(p,mk,r'\input{chapters/hot_fibrations}'+'\n\n'+mk)
updates[B/'chapters'/textfile]=ks
mk='These are the proved deductions and constructions supplied in this text.'
edit(B/'TOME.tex',mk,r'\noindent\textit{'+sub+r'.}'+'\n'+'\n\n'.join(leads)+'\n\n'+mk)
assert len(tiers)==845+num0-30+qty and len(inv)==4729+len(tiers) and len({r['row_id'] for r in inv})==len(inv) and len(admitted)==nx+(unit=='spectral30')
assert all(set(row)==set(lst[0]) for lst in [inv,prov,tiers,events,integr,lit] for row in lst)
print(len(inv),len(tiers),len(events),len(labs),len(places))
import sys
if '--stage' in sys.argv:
 temp=H/('stage_'+unit)
 temp.mkdir(exist_ok=True)
 for d in ['code','chapters']:
  shutil.copytree(B/d,temp/d,dirs_exist_ok=True)
 for suffix in ('*.tex','*.bib','*.sty','*.tsv','*.aux','*.bbl','*.toc','*.out'):
  for file in B.glob(suffix):
   if file.is_file():shutil.copy2(file,temp/file.name)
 (temp/'records').mkdir(exist_ok=True)
else:
 assert '--admit' in sys.argv
 assert (N/'COMPARISON.md').exists() and ((F/'REGISTER.json').exists() or unit=='spectral30')
 temp=B
save(temp/'LITERATURE.tsv',lit)
save(temp/'HIS_PASSAGES.tsv',pm)
save(temp/'READING_FLAGS.tsv',flags)
for p,a in updates.items():(temp/p.relative_to(B)).write_text(a)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv','INTEGRATION_LINKS.tsv'],[inv,prov,tiers,events,integr]):save(temp/n,a)
if temp!=B:quit()
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## '+sub+' — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(N/'statements.json',docs)
save(N/'PLACEMENT.tsv',places)
js(N/(tag+'_RECEIPT.json'),dict(at=NOW,who=WHO,numbered=len(tiers),labels=labs,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256={str(p.relative_to(B)):sha(p) for p in updates}))
