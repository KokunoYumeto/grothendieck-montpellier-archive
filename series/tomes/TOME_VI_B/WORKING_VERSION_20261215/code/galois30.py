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
assert (len(inv),len(tiers),len(integr))==(5561,832,355)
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
N=B/'records/galois29';F=B/'records/independent_galois29';blind=B/'records/independent_galoisblind29'
src='records/independent_galois29/'
record='records/galois29/COMPARISON.md'
ks=(F/'coefficient_comparisons.tex').read_text().strip()+'\n'
for name in ['BEFORE','BEFORE_C']:assert sha(F/(name+'.md')) in (F/(name+'.sha256')).read_text()
for name in ['blind_proofs','presentable']: assert sha(blind/(name+'.md')) in (blind/'FREEZE.sha256').read_text()
assert sha(N/'C_BEFORE_ROOT.md') in (N/'C_FREEZE.txt').read_text()
assert sha(F/'checks.json')==sha(H/'galoisrootchecks.json')
assert sha(blind/'finite_outputs.txt')==sha(H/'galoisblindcheck.out')
ps=list(re.finditer(rx,ks,re.S));assert len(ps)==13,len(ps)
labs={j+17:m[3] for j,m in enumerate(ps)}
scope={s.split('|')[0]:s.split('|')[1:] for s in (N/'scope.txt').read_text().splitlines() if s}
labno={v:i for i,v in labs.items()}
pm=rows(B/'HIS_PASSAGES.tsv')
bib=(F/'addition.bib').read_text().rstrip()
newkeys=re.findall(r'@\w+\{([^,]+),',bib)
lr={x['key']:x for x in lit}
assert newkeys==['ChuangLazarevCoeff29'] and not set(newkeys)&set(lr)
k=newkeys[0]
x=dict.fromkeys(lit[0],'')
x.update(key=k,access_tier='a',source='TOME_references.bib',authors='Chuang, Joe and Lazarev, Andrey',identifier='url: https://arxiv.org/abs/1908.11283v2')
lit.append(x);lr[k]=x
lp={}
for h in rows(F/'PRIMARY_LOCATORS.tsv'):
 k=h['key']
 if k=='Montpellier157-1':continue
 assert k in lr,k
 entry=lr[k]
 entry['access_tier']='a'
 entry['reading_record']=(entry['reading_record']+' '+src+'PRIMARY_LOCATORS.tsv, '+record+'.').strip()
 entry['scope']=(entry['scope']+' Chapter 8. '+h['locators']+' '+h['application']).strip()
 lp.setdefault(k,dict(locator=''))
 lp[k]['locator']+=h['locators']+' '
assert set(re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',ks))<=set(lp)
p=B/'TOME_references.bib';updates[p]=p.read_text().rstrip()+'\n\n'+bib+'\n'
docs=[];admitted={};notes=[];leads=[];places=rows(F/'PLACEMENT.tsv')
assert len(places)==16
who=BASE+'galois29 with galoisblind29 and root'
for j,m in enumerate(ps):
 num=j+17;lab=m[3];key="types-failure" if lab=="ce:coeff29-types" else lab.split('-',1)[1];role,a,extra=scope[key];head=m[2];place='Chapter 8, 8.'+str(num)
 part=ks[m.start():(ps[j+1].start() if j+1<len(ps) else len(ks))]
 ss=sorted(set(re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',part))|set(extra.split()))
 for k in ss:assert k in lr,k
 loc=' / '.join(' '.join(y.split())+' '+k for y,k in re.findall(r'\\cite\[([^\]]*)\]\{([^}]+)\}',part))+' '+' / '.join(k+' '+lp[k]['locator'] for k in extra.split())
 what=m[1].capitalize()+' 8.'+str(num)+' ['+lab+']'
 stxt=m[4].strip()
 docs.append(dict(n=num,label=lab,env=m[1],title=head,statement=stxt))
 zlist=[x for x in places if x['label']==lab]
 attribution=('Known. ' if role=='k' else ('Ours. ' if role=='o' else 'Refinement and verification. '))+' '.join(dict.fromkeys(z['comparison'] for z in zlist))

 credit=attribution+' See '+src+'PRIMARY_LOCATORS.tsv, PLACEMENT.tsv and '+record+'.'
 audit=who+' '+NOW+' targeted proof check. See '+record+', '+src+'source_check.tsv and CHECK_EVENTS.tsv at '+lab+'.'
 st='known, cited' if role=='k' else 'proved'
 fields=dict(statement=stxt,place=place,printed_label=lab,status=st,checks=audit,credited_to=credit,reason=a,processing_state='mathematical scope recorded; production tracked separately',printed_components=lab)
 inv.append(dict(row_id='B-PRINTED-GALOIS29-'+str(num),source='printed statement',source_id=lab,kind=m[1],source_title=head,**fields))
 event(lab,lab,'targeted proof check',a+' '+record,WHO)
 prov.append(dict(statement=what,role='uses' if role=='k' else 'extends',names='; '.join(lr[k]['authors'] for k in ss),sources='; '.join(ss),locators=loc,new_and_whose=attribution+' '+a,read=src+'PRIMARY_LOCATORS.tsv, '+record,checked_by=who,checked_at=NOW))
 tiers.append(dict(printed_label=lab,tier='a' if role=='k' else 'd',scope=head,human_inputs_access='a: '+loc,basis=attribution+' '+a,search_record=record))
 status.append(lab+'|'+role+'|'+a)
 if role!='k':
  notes.append('- '+what+' — proved with the stated hypotheses. '+a+' '+credit)
  leads.append(a.rstrip('.')+r' (proved, \ref{'+lab+r'}, p.~\pageref{'+lab+'}).')
for x in places:
 e=x['eid'];z=ic[e];assert z['row_id']==x['row_id'] and not z['status'],e
 lab=x['label'];place='Chapter 8, 8.'+str(labno[lab]);assert e not in lib and not any(t.get('eid')==e for t in si.values())
 cproof=':C.' in e
 check='records/galois29/C_BEFORE_ROOT.md, C_FREEZE.txt' if cproof else 'records/independent_galoisblind29/blind_proofs.md, presentable.md, FREEZE.sha256'
 why=x['comparison']
 audit=who+' See '+src+'COMPARISON.md, PLACEMENT.tsv, '+record+' and '+check+'. '+x['statement_at']+' / '+x['proof_at']+'.'
 comp=lab
 if e=='E:GALOIS:B.4':
  comp+='; thm:coeff28-literal; par:coeff29-homology'
  why+=' Also answers the presentable full faithfulness component in integration 279. No extra large-cardinal hypothesis.'
 if e=='E:GALOIS:C.5':comp+='; thm:coeff29-types'
 st='false as stated' if e=='E:GALOIS:A.5' else 'proved'
 event(lab,e,'targeted proof check',why+' Writer proof before source, then comparison at '+x['statement_at']+' / '+x['proof_at']+'. See '+src+'COMPARISON.md.',BASE+'galois29')
 event(lab,e,'independent re-proof','Same model from the statements. Scope and freeze in '+check+'. '+why,WHO if cproof else BASE+'galoisblind29','2026-12-10T23:20:56Z' if cproof else '2026-12-10T23:13:51Z')
 if e.endswith((':A.5',':A.7',':B.4',':C.4',':C.5',':B.5')):
  event(lab,e,'computation or formal certificate','Two finite control suites. Earlier action output matched exactly. See '+src+'checks.json and records/independent_galoisblind29/finite_outputs.txt. No formal certificate.')
 z.update(statement=idx[e]['text'],place=place,printed_label=lab,status=st,checks=audit,credited_to=why+' Literature, attachments, our papers, web and Hexagon search in '+src+'CREDIT.md and PRIMARY_LOCATORS.tsv.',reason=why,processing_state='mathematical scope recorded; production tracked separately',printed_components=comp)
 admitted[e]=dict(row=z['row_id'],label=lab,status=st)
u=ic['E:GALOIS:B.13']
u['printed_components']+='; thm:coeff29-presentable'
u['reason']+=' In the enhanced case see also thm:coeff29-presentable, resolving the additional presentable case in integration 279.'
event(u['printed_label'],'E:GALOIS:B.13','targeted proof check','The enhanced case is now proved for all five tests in thm:coeff29-presentable. The status for bare derivators is unchanged.')
flags.append(dict(cote='157-4',page_file='157-4_scan354.tex',line=9,transcription_has=r'X_i\subset Y_i\text{ et }X_j\subset Y_j',likely_reading=r'X_i\subseteq X_j\text{ et }Y_i\subseteq Y_j as intended',why='Only componentwise inclusion gives the transition functor on scans 354 and 355. The displayed relation would not even require X_i to lie in X_j. No claim that the ink differs.',how_sure='sure'))
assert len(flags)==58
s=B/'code/build_statement_status.py';v=s.read_text();marker='\n"""\n\ndef read(path)'
assert v.count(marker)==1
updates[s]=v.replace(marker,'\n'+'\n'.join(status)+marker,1)
p=B/'chapters/coefficient_tests.tex'
edit(p,r'\endgroup',r'\input{chapters/coefficient_comparisons}'+'\n\n'+r'\endgroup')
mk='this, giving a single proof of all five failures.\n\\end{proof}'
edit(p,mk,mk+'\n\n'+r'For presentable coefficients Theorem~\ref{thm:coeff29-presentable} gives a positive answer without an additional set-theoretic hypothesis.')
updates[B/'chapters/coefficient_comparisons.tex']=ks
mk='These are the proved deductions and constructions supplied in this text.'
edit(B/'TOME.tex',mk,r'\noindent\textit{Five comparisons on coefficients.}'+'\n'+'\n\n'.join(leads)+'\n\n'+mk)
assert len(tiers)==845 and len(inv)==5574 and len({r['row_id'] for r in inv})==len(inv) and len(admitted)==16
assert all(set(row)==set(lst[0]) for lst in [inv,prov,tiers,events,integr,lit] for row in lst)
print(len(inv),len(tiers),len(events),len(labs),len(places))
import sys
if '--stage' in sys.argv:
 temp=H/'stage30g'
 temp.mkdir(exist_ok=True)
 for d in ['code','chapters']:
  shutil.copytree(B/d,temp/d,dirs_exist_ok=True)
 for suffix in ('*.tex','*.bib','*.sty','*.tsv','*.aux','*.bbl','*.toc','*.out'):
  for file in B.glob(suffix):
   if file.is_file():shutil.copy2(file,temp/file.name)
 (temp/'records').mkdir(exist_ok=True)
else:
 assert '--admit' in sys.argv
 assert (N/'COMPARISON.md').exists() and (F/'REGISTER.json').exists()
 temp=B
save(temp/'LITERATURE.tsv',lit)
save(temp/'HIS_PASSAGES.tsv',pm)
save(temp/'READING_FLAGS.tsv',flags)
for p,a in updates.items():(temp/p.relative_to(B)).write_text(a)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv','INTEGRATION_LINKS.tsv'],[inv,prov,tiers,events,integr]):save(temp/n,a)
if temp!=B:quit()
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## Five comparisons on coefficients — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(N/'statements.json',docs)
save(N/'PLACEMENT.tsv',places)
js(N/'GALOIS_RECEIPT.json',dict(at=NOW,who=WHO,numbered=len(tiers),labels=labs,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256={str(p.relative_to(B)):sha(p) for p in updates}))
