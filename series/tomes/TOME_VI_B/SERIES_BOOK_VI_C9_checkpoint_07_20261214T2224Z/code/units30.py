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
if unit=='stable30':
 F=B/'records/independent_coefficients30';blind=B/'records/independent_coefficientblind30'
 textfile='stable_coefficients.tex';num0=30;qty=12;nx=10;nbib=11
 sub='Loop algebras, covers and stable coefficients'
 tag='STABLE';who=BASE+'galois29 with fibrationblind29 and root'
 assert sha(F/'BEFORE.md') in (F/'BEFORE.sha256').read_text()
 assert sha(blind/'CHECKS_C6_C15.md') in (blind/'C6_C15.freeze').read_text()
 assert sha(F/'checks.json')==sha(H/'rootstable.out')
 assert sha(blind/'ctests.out')==sha(H/'rootstableblind.out')
elif unit=='fibrations30':
 F=B/'records/independent_fibration30';blind=B/'records/independent_fibrationblind29'
 textfile='fibration_comparisons.tex';num0=42;qty=12;nx=5;nbib=3
 sub='Homotopy fibres, reverse excision and fibrations'
 tag='FIBRATIONS';who=BASE+'fibration30 with fibrationblind29 and root'
 for k in ['BEFORE','BEFORE_E6']:assert sha(F/(k+'.md')) in (F/(k+'.sha256')).read_text()
 for k in ['UNIT_AND_SIZE','MV','FIBRATIONS','BARE_LOOP','WONE']:assert sha(blind/(k+'.md')) in (blind/(k+'.freeze')).read_text()
 assert sha(F/'checks.out')==sha(H/'rootfibration.out')
elif unit=='spectral30':
 F=B/'records/fibrations29';blind=B/'records/independent_fibrationblind29'
 textfile='spectral_tests.tex';num0=54;qty=7;nx=2;nbib=3
 sub='A common source and a primewise test for properness'
 tag='SPECTRAL';who=BASE+'root with fibrationblind29'
 for k in ['UNIT_AND_SIZE','PRIMARY','SPECTRAL']:assert sha(blind/(k+'.md')) in (blind/(k+'.freeze')).read_text()
 assert sha(F/'BEFORE_E79.md') in (F/'E79.freeze').read_text()
else:raise ValueError(unit)
assert len(tiers)==845+num0-30 and len(inv)==len(tiers)+4729
src=str(F.relative_to(B))+'/'
record='records/'+unit+'/COMPARISON.md'
ks=(F/textfile).read_text().strip()+'\n'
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
 if unit=='stable30':
  event(lab,e,'targeted proof check',why+' Writer proof before source, then comparison at '+x['statement_at']+' / '+x['proof_at']+'. See '+src+'PLACEMENT.tsv.',BASE+'galois29')
  event(lab,e,'independent re-proof','Separate same-model reconstruction. Scope and timestamp in records/independent_coefficientblind30/CHECKS_C6_C15.md and C6_C15.freeze. '+why,BASE+'fibrationblind29','2026-12-10T23:39:24Z')
  if e.endswith((':C.6',':C.7',':C.9',':C.12',':C.14',':C.15')):event(lab,e,'computation or formal certificate','Both control suites independently rerun. Earlier output and printed numbering compared. See '+src+'checks.json, records/independent_coefficientblind30/ctests.out. No formal certificate.')
 if unit=='spectral30':
  event(lab,e,'targeted proof check',why+' See records/fibrations29/BEFORE_E79.md for prior exposure and timing.')
  # Separate same-model reconstruction from the statements plus Bousfield. Scope and timestamp in records/independent_fibrationblind29/UNIT_AND_SIZE.md and UNIT_AND_SIZE.freeze.',BASE+'fibrationblind29','2026-12-10T23:43:18Z')
 z.update(statement=idx[e]['text'],place=place,printed_label=lab,status=st,checks=audit,credited_to=why+' Literature, attachments, our papers, web and Hexagon search in '+src+' and '+record+'.',reason=why,processing_state='mathematical scope recorded; production tracked separately',printed_components=comp)
 admitted[e]=dict(row=z['row_id'],label=lab,status=st)
if unit=='fibrations30':
 events.extend(rows(F/'CHECK_EVENTS.tsv'))
 for r in rows(F/'INHERITED.tsv'):
  event(ic[r['source_id']]['printed_label'],r['source_id'],'historical: '+r['type'],r['scope']+' '+r['status'],r['who'],r['date'])
if unit=='spectral30':
 save(F/'PLACEMENT.tsv',places)
 save(F/'PRIMARY_LOCATORS.tsv',rows(N/'PRIMARY_LOCATORS.tsv'))
 q=ic['E:GALOIS:B.14']; assert q['status'].startswith('open in part')
 st='open in part. Both bare assertions proved. Exact one-source criterion for spectral properness. The finite-transition classification remains open'
 why=' At 8.54–8.60 a fixed source and one ordinary cohomology group at each finite transition give a necessary and sufficient condition. No assumption on the number of coefficients. Finite transition by itself is not settled. See sec:spec30-open.'
 q['status']=st;q['reason']+=why;q['credited_to']+=why+' '+record;q['checks']+=' '+record;q['printed_components']+='; '+'; '.join(labs.values())+'; sec:spec30-open'
 admitted['E:GALOIS:B.14']=dict(row=q['row_id'],label=q['printed_label'],status=st)
 for i,l in labs.items():
  k='UNIT_AND_SIZE' if i in (54,59,60) else 'PRIMARY' if i==58 else 'SPECTRAL'
  t=(blind/(k+'.freeze')).read_text().splitlines()[0]
  e='E:REVLOC:E.7' if i==59 else 'E:REVLOC:E.9' if i==60 else 'E:GALOIS:B.14'
  event(l,e,'independent re-proof','Same-model derivation before comparison, '+str(blind.relative_to(B))+'/'+k+'.md. See '+record+' for differences and scope.',BASE+'fibrationblind29',t)
  if i==60:event(l,e,'independent re-proof','Primewise extension including the calculation at 2 in '+str(blind.relative_to(B))+'/PRIMARY.md.',BASE+'fibrationblind29',(blind/'PRIMARY.freeze').read_text().splitlines()[0])
  if i==54:event(l,e,'independent re-proof','Independent derivation for the countability bound. See records/independent_coefficients30/E_COUNTABLE_BEFORE.md.',BASE+'galois29','2026-12-10T23:59:24Z')
  if i!=56:event(l,e,'computation or formal certificate','Finite controls only. '+['finite arrows under fixed domain','finite residues and exterior powers','', 'Hom and Ext terms','two-denominator gluing','p-division and torsion kernels','modified section versus ordinary'][i-54]+'. See records/fibrations29/controls30.json and controls30.py.')
 t=B/'TOME.tex'
 assert t.read_text().count('10 December 2026')==2
 updates[t]=t.read_text().replace('10 December 2026','11 December 2026')
 t=B/'chapters/fibration_comparisons.tex';s=t.read_text()
 a=s.index('Alternatively a finite\npresentation complex suffices.');b=s.index('\\end{proof}',a)
 updates[t]=s[:a]+'Equivalently use either finite\npresentation complex in Counterexample~\\ref{ce:coeff30-strict}.\nIts suspension is contractible and the point inclusion still\nfails surjectivity on fundamental groups.\n'+s[b:]
for z in inv:
 if z['source']=='printed statement' and z['row_id'].startswith('B-PRINTED-GALOIS29-'):z['checks']=z['checks'].replace('source_check.tsv','PLACEMENT.tsv')
s=B/'code/build_statement_status.py';v=s.read_text();marker='\n"""\n\ndef read(path)'
assert v.count(marker)==1
updates[s]=v.replace(marker,'\n'+'\n'.join(status)+marker,1)
p=B/'chapters/coefficient_tests.tex'
edit(p,r'\endgroup',r'\input{chapters/'+textfile[:-4]+'}\n\n'+r'\endgroup')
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
