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
assert (len(inv),len(tiers),len(integr))==(5532,803,350)
ic={x['source_id']:x for x in inv if x['source'] in ['index','idea']}
def event(label,eid,t,why,who=WHO,at=NOW):
 events.append(dict(statement_id=label,date=at,who=who,type=t,outcome=why,original_statement_id=eid))
flags=rows(B/'READING_FLAGS.tsv')
updates={};receipts=[];nbib=0;status=[];sections=[];finds=[];parts=[]
def edit(p,a,b):
 t=updates.get(p) or p.read_text()
 assert t.count(a)==1,a
 updates[p]=t.replace(a,b,1)



V=B/'records/coefficients28';F=B/'records/independent_coeffblind28';G=B/'records/independent_galoisblind29'
record='records/coefficients28/COMPARISON.md'
src='records/coefficients28/'
alt='records/independent_coeffblind28/'
for sub in ['','_H5','_B13']:
 assert sha(V/('BEFORE'+sub+'.md')) in (V/('FREEZE'+sub+'.txt')).read_text()
 if sub!='_B13':assert sha(F/('BEFORE'+sub+'.md')) in (F/('BEFORE'+sub+'.sha256')).read_text()
ks=(V/'assembled_draft.tex').read_text()
ps=list(re.finditer(rx,ks,re.S))
assert len(ps)==16,len(ps)
labs={i:m[3] for i,m in enumerate(ps,1)}
scope={s.split('|')[0]:s.split('|')[1:] for s in (V/'scope.txt').read_text().splitlines() if s}
assert list(scope)==[lab.split('-',1)[1] for lab in labs.values()]
pm=rows(B/'HIS_PASSAGES.tsv')
bib=(V/'addition.bib').read_text().rstrip()+'\n'+(F/'addition.bib').read_text()
newkeys=re.findall(r'@\w+\{([^,]+),',bib)
lr={x['key']:x for x in lit}
assert len(newkeys)==4 and not set(newkeys)&set(lr)
for k in newkeys:
 x=dict.fromkeys(lit[0],'')
 x.update(key=k,access_tier='a',source='TOME_references.bib',authors=re.search(r'author\s*=\s*\{(.*?)\},\s*(?:title|\n)',bib.split('{'+k+',',1)[1],re.S)[1].strip('{}'))
 lit.append(x);lr[k]=x
for k in set(re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',ks))|set(newkeys)|{k for r in scope.values() for k in r[-1].split()}:
 assert k in lr,k
 entry=lr[k]
 entry['reading_record']=(entry['reading_record']+' '+alt+'literature.tsv, '+record+', '+src+'retrieval_primary.tsv.').strip()
 entry['scope']=(entry['scope']+' Chapter 8. '+' / '.join(v[-2] for v in scope.values() if k in v[-1].split())).strip()
p=B/'TOME_references.bib';updates[p]=p.read_text().rstrip()+'\n\n'+bib+'\n'
docs=[];admitted={};notes=[];leads=[];places=[]
for j,m in enumerate(ps,1):
 lab=m[3];key=lab.split('-',1)[1];role,suffix,a,origin,extra=scope[key];head=m[2];place='Chapter 8, 8.'+str(j)
 part=ks[m.start():(ps[j].start() if j<len(ps) else len(ks))]
 ss=sorted(set(re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',part))|set(extra.split()))
 for k in ss:assert k in lr,k
 loc=origin+' '+' / '.join(' '.join(y.split())+' '+k for y,k in re.findall(r'\\cite\[([^\]]*)\]\{([^}]+)\}',part))
 what=m[1].capitalize()+' 8.'+str(j)+' ['+lab+']'
 stxt=re.sub(r'\\resultslibrary\{[^}]+\}\{[^}]+\}\s*','',m[4]).strip()
 docs.append(dict(n=j,label=lab,env=m[1],title=head,statement=stxt))
 attribution=('Known. ' if role=='k' else ('Ours. ' if role=='o' else 'Refinement and verification. '))+origin
 credit=attribution+' See '+src+'scope.txt and '+record+'.'
 who=BASE+('root and galoisblind29' if key=='literal' else ('root and coeffblind28' if j<=4 else 'root and coeffverify28'))
 audit=who+' '+NOW+' targeted proof check. See '+record+', '+alt+'COMPARISON.md and CHECK_EVENTS.tsv at '+lab+'.'
 st='known, cited' if role=='k' else 'proved'
 fields=dict(statement=stxt,place=place,printed_label=lab,status=st,checks=audit,credited_to=credit,reason=a,processing_state='mathematical scope recorded; production tracked separately',printed_components=lab)
 inv.append(dict(row_id='B-PRINTED-COEFF28-'+str(j),source='printed statement',source_id=lab,kind=m[1],source_title=head,**fields))
 event(lab,lab,'targeted proof check',a+' '+record,WHO)
 if suffix!='-':
  e=('E:GALOIS:' if key=='literal' else 'E:REVLOC:')+suffix
  u=ic[e];assert not u['status'],e
  x=idx[e];u.update(fields)
  u.update(statement=x['text'],reason=origin+' '+a,checks=audit+' Original statements '+x['statement_at']+' / '+(x['proof_at'] or 'open question without source proof')+'.')
  if e.startswith('E:REVLOC:'):u['checks']+=' Prior return, GPT-6 Astra (OpenAI), ChatGPT Pro mode, 15–16 November 2026, RF.csv and report.md lines 5, 34–49, 119 as applicable.'
  if key in ['six','components']:
   u['status']='false as stated'
   u['reason']=('The refuted claim is equivalence between reverse excision and integral containment. ' if key=='six' else 'The refuted claim is unrestricted classification by local groups. ')+'The corrected assertion in the source is proved. '+u['reason']
   event(lab,e,'refuted',u['reason'],WHO)
  if key=='literal':
   u['status']='proved under hypotheses of relative Vopěnka or absence of measurable cardinals in the indexing universe'
   u['reason']='Both size hypotheses are stated explicitly. No absolute independence result. The affirmative conclusions for presentable settings in B.4 are separately indexed. '+u['reason']
   l=lib[e];i=279;z=si[i];assert z['id']==e and z['action']=='keep' and '{'+l['library_number']+'}' in ks
   integr.append(dict(row=i,source_id=e,integration_id=z['id'],result_number=l['library_number'],short_tag_in_library=l['as_tag'],printed_label=lab))
  else:assert e not in lib and not any(z['id']==e for z in si.values())
  if key=='countable':u['printed_components']+='; '+labs[11]+'; '+labs[13]
  if key=='literal':u['printed_components']+='; '+labs[3]+'; '+labs[4]
  if key=='reflectors':u['printed_components']+='; '+labs[8]
  if key=='vp':u['printed_components']+='; '+labs[5]
  admitted[e]=dict(row=u['row_id'],label=lab,status=u['status'])
  places.append(dict(eid=e,statement_at=x['statement_at'],proof_at=x['proof_at'],row_id=u['row_id'],label=lab,comparison=u['reason']))
  event(lab,e,'targeted proof check',u['reason']+' '+record,WHO)
  if e.startswith('E:REVLOC:'):
   hwho='GPT-6 Astra (OpenAI), ChatGPT Pro mode, REVLOC, report.md line 5'
   event(lab,e,'historical: source result register','RF.csv '+suffix+' and section at '+x['statement_at']+' / '+x['proof_at']+'. Source result '+('Refuted for the question, with its correction proved.' if key in ['six','components'] else 'Proved.')+' Historical entry, not an additional independent event.',hwho,'2026-11-15/16')
   if key in ['reduced','unipotent']:
    event(lab,e,'historical: targeted proof check',('Monadic restriction and bounded cochains. Source report line 47.' if key=='reduced' else 'Rational unipotent reduced product. Source report lines 49 and 119.')+' Independent review reported. No separate effort for reviewer supplied.',hwho,'2026-11-15/16')
  if role!='k':
   w=('galoisblind29' if key=='literal' else ('coeffblind28' if j<=4 else 'coeffverify28'))
   event(lab,e,'independent re-proof','Same model, separate derivation before the source. See records/independent_'+('galoisblind29/' if key=='literal' else 'coeffblind28/'+('BEFORE.md' if j<=4 else 'BEFORE_H5.md'))+' and '+record+'.',BASE+w)
 else:
  if key=='arrows':event(lab,'PrzezdzieckiCoeff28, after Definition 10','refuted','Nonfaithful arrow comparison. No conclusion against Theorem 19.',WHO)
 if key in ['ordinary','reduced','six','literal','unipotent','fibrations','countable','arrows','reflectors','laws','compact','stable','components']:
  event(lab,lab,'computation or formal certificate','Finite controls only. See DECISIVE_STEPS.md and '+record+'. No computation is used as a proof of an unbounded assertion.',WHO)
 prov.append(dict(statement=what,role='uses' if role=='k' else 'extends',names='; '.join(lr[k]['authors'] for k in ss),sources='; '.join(ss),locators=loc,new_and_whose=attribution+' '+a,read=src+'scope.txt, '+record,checked_by=who,checked_at=NOW))
 tiers.append(dict(printed_label=lab,tier='a' if role=='k' else 'd',scope=head,human_inputs_access='a: '+loc,basis=attribution+' '+a,search_record=record))
 status.append(lab+'|'+role+'|'+a)
 if role!='k':
  notes.append('- '+what+' — proved with the hypotheses in the statement. '+a+' '+credit)
  leads.append(a.rstrip('.')+r' (proved, \ref{'+lab+r'}, p.~\pageref{'+lab+'}).')
assert len(integr)==351
integr.sort(key=lambda r:int(r['row']))

s=B/'code/build_statement_status.py';v=s.read_text();marker='\n"""\n\ndef read(path)'
assert v.count(marker)==1
updates[s]=v.replace(marker,'\n'+'\n'.join(status)+marker,1)
updates[B/'chapters/coefficient_tests.tex']=ks
mk=r'\input{chapters/weak_localizers}'
edit(B/'TOME.tex',mk,mk+'\n'+r'\input{chapters/coefficient_tests}')
mk='These are the proved deductions and constructions supplied in this text.'
edit(B/'TOME.tex',mk,r'\noindent\textit{What locally constant coefficients detect.}'+'\n'+'\n\n'.join(leads)+'\n\n'+mk)
assert len(tiers)==819 and len(inv)==5548 and len({r['row_id'] for r in inv})==len(inv) and len(admitted)==14
assert all(set(row)==set(lst[0]) for lst in [inv,prov,tiers,events,integr,lit] for row in lst)
print(len(inv),len(tiers),len(events),len(labs),len(places))
import sys
if '--stage' in sys.argv:
 temp=H/'stage29'
 temp.mkdir(exist_ok=True)
 for d in ['code','chapters']:
  shutil.copytree(B/d,temp/d,dirs_exist_ok=True)
 for suffix in ('*.tex','*.bib','*.sty','*.tsv','*.aux','*.bbl','*.toc','*.out'):
  for file in B.glob(suffix):
   if file.is_file():shutil.copy2(file,temp/file.name)
 (temp/'records').mkdir(exist_ok=True)
else:
 assert '--admit' in sys.argv
 assert (V/'COMPARISON.md').exists() and (G/'REGISTER.json').exists()
 temp=B
save(temp/'LITERATURE.tsv',lit)
save(temp/'HIS_PASSAGES.tsv',pm)
save(temp/'READING_FLAGS.tsv',flags)
for p,a in updates.items():(temp/p.relative_to(B)).write_text(a)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv','INTEGRATION_LINKS.tsv'],[inv,prov,tiers,events,integr]):save(temp/n,a)
if temp!=B:quit()
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## What locally constant coefficients detect — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(V/'statements.json',docs)
save(V/'PLACEMENT.tsv',places)
js(V/'COEFFICIENTS_RECEIPT.json',dict(at=NOW,who=WHO,numbered=len(tiers),labels=labs,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256={str(p.relative_to(B)):sha(p) for p in updates}))
