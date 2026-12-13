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
assert (len(inv),len(tiers),len(integr))==(5548,819,351)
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
G=B/'records/independent_hierarchy29';V=B/'records/hierarchy29';V.mkdir(exist_ok=True)
units={z['id']:z for z in map(json.loads,(I/'LIBRARY_UNITS.jsonl').open())}
oldE='E:GALOIS:B.13';cur=ic[oldE];lab=cur['printed_label'];assert cur['row_id']=='B-01381'
rc=units[oldE];q=si[279]
hrecords=[]
for a in [*rc['checks'],*q['check_history']]:
 arg=(a['date'],a['who'],a['type'],a.get('scope',a.get('outcome','')))
 if arg in hrecords:continue
 hrecords.append(arg);event(lab,oldE,'historical: '+arg[2],arg[-1],arg[1],arg[0])
event(lab,oldE,'historical: integration and source-proof inventory','Integration row 279 preserves a positive enhanced assertion at B.4 and the open bare scope with the two conditional positive set-generation cases. Literal full-faithfulness accessibility kept distinct.',q['check_by'],q['check_date'])
event(lab,oldE,'targeted proof check','Cleanup fault RESLIB_CLEAN_03_HOMOTOPY. The full, faithful and constant tests are recovered at Chapter 8 and condition (9) from 157-4, scans 351–355, with the exact two universes. The independent restricted coefficient result, including the Part C list absent from the short unit, remains a separate B.4 placement. The bare hypotheses do not themselves stipulate presentability.')
cur['checks']+=' Cleanup and integration comparisons for 615.2 at CHECK_EVENTS.tsv, including the earlier checks and the 7 December audit.'
cur['reason']+=' The restriction to the enhanced setting in the short unit is a separate positive clause of 279. It is assigned to B.4. We use the original bare question, expanded definitions in A.1 and the cardinal convention of XVI §5.3.'
for r in rows(G/'READING_FLAGS.tsv'):
 assert not any((x['cote'],x['page_file'],str(x['line']))==(r['cote'],r['page_file'],r['line']) for x in flags)
 flags.append(r)
assert len(flags)==57
for x in json.loads((G/'insertions.json').read_text()):
 p=B/'chapters'/x['chapter'];a=x['insert_after'];t=x['tex']
 if x['chapter']=='compact_patterns.tex':
  t=t.replace('Nor can we detect filteredness by the comparison for free monoids.', 'The test by free monoids also fails to detect filteredness.')
 edit(p,a,a+'\n'+t)
links={r['key']:r for r in lit}
for r in rows(G/'literature.tsv'):
 u=links[r['key']];u['reading_record']+=' records/independent_hierarchy29/literature.tsv and history.tsv.'
 u['scope']+=' '+r['locator']+' '+r['comparison']
subs=rows(G/'components.tsv')
ll=set()
for x in subs:
 for f,l in zip(x['chapter_files'].split('; '),x['labels'].split('; '),strict=True):
  assert '\\label{'+l+'}' in (B/'chapters'/f).read_text(),(f,l)
  ll.add(l)
assert len(ll)==59
ad={}
for r in rows(G/'INVENTORY.tsv'):
 e=r['source_id'];u=ic[e];assert not u['status'] and r['row_id']==u['row_id'] and set(u)==set(r)
 assert e not in lib and not any(z['id']==e for z in si.values())
 u.update(r)
 u['printed_components']='; '.join(dict.fromkeys([a for x in subs if x['eid']==e for a in x['labels'].split('; ')]))
 u['checks']+=' See records/independent_hierarchy29/components.tsv, receipt.tsv, COMPARISON.md and the historical ledger.'
 ad[e]=dict(row=r['row_id'],label=r['printed_label'],status=r['status'])
 event(r['printed_label'],e,'targeted proof check',r['reason']+' Checked the assignments and added the manuscript comparisons and finite controls to their existing proofs.')
events.extend(rows(G/'CHECK_EVENTS.tsv'))
for x in rows(G/'original_events.tsv'):
 event(x['statement_id'],x['eid'],'historical: '+x['type'],x['outcome']+' '+x['report_id']+' ('+x['original_check_line']+').',x['who'],x['date'])
for r in rows(G/'PROVENANCE.tsv'):
 t=next(v for v in prov if '['+r['statement']+']' in v['statement'])
 t['read']+=' records/independent_hierarchy29/PROVENANCE.tsv and components.tsv.'
 t['locators']+=' '+r['locators']
assert len(ad)==2
print('hierarchy29',len(events),len(hrecords),len(ll),len(ad))

N=B/'records/paths29';F=B/'records/independent_chains29';blind=B/'records/independent_chainsblind29'
src='records/independent_chains29/'
record='records/paths29/COMPARISON.md'
ks=(F/'path_localization.tex').read_text().split('\n',1)[1]
for fname in ['derivation','supplement','third']:
 assert sha(F/(fname+'.md')) in (F/'freeze.txt').read_text()
for fname in ['poset','representable']:
 assert sha(F/(fname+'.md')) in (F/(fname+'_freeze.txt')).read_text()
for key in ['core','extra','companion']:
 assert sha(blind/key/'derivation.md') in (blind/key/'FROZEN.sha256').read_text()
assert sha(N/'BEFORE_POSET.md') in (N/'FREEZE_POSET.txt').read_text()
ps=list(re.finditer(rx,ks,re.S));assert len(ps)==13,len(ps)
labs={j+225:m[3] for j,m in enumerate(ps)}
scope={s.split('|')[0]:s.split('|')[1:] for s in (N/'scope.txt').read_text().splitlines() if s}
assert list(scope)==[lab.split('-',1)[1] for lab in labs.values()]
labno={v:i for i,v in labs.items()}
pm=rows(B/'HIS_PASSAGES.tsv')
bib=(F/'additions.bib').read_text().rstrip()
newkeys=re.findall(r'@\w+\{([^,]+),',bib)
lr={x['key']:x for x in lit}
assert len(newkeys)==11 and not set(newkeys)&set(lr),set(newkeys)&set(lr)
for k in newkeys:
 x=dict.fromkeys(lit[0],'')
 x.update(key=k,access_tier='a',source='TOME_references.bib',authors=re.search(r'author\s*=\s*\{(.*?)\},\s*(?:title|\n)',bib.split('{'+k+',',1)[1],re.S)[1].strip('{}'))
 lit.append(x);lr[k]=x
lp={r['key']:r for r in rows(F/'literature.tsv')}
assert set(re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',ks))<=set(lp)
for k,h in lp.items():
 assert k in lr and h['state'].startswith('verified'),k
 entry=lr[k]
 entry['access_tier']='a'
 if not entry['identifier']:entry['identifier']='url: '+h['url']
 entry['reading_record']=(entry['reading_record']+' '+src+'literature.tsv, '+record+'.').strip()
 entry['scope']=(entry['scope']+' Chapter 4. '+h['locator']+' '+h['comparison']).strip()
p=B/'TOME_references.bib';updates[p]=p.read_text().rstrip()+'\n\n'+bib+'\n'
docs=[];admitted={};notes=[];leads=[];places=rows(F/'PLACEMENT.tsv')
assert len(places)==18
tag={z['eid']:z for z in rows(F/'integration.tsv')}
who=BASE+'chains29 with chainsblind29 and root'
for j,m in enumerate(ps):
 num=j+225;lab=m[3];key=lab.split('-',1)[1];role,a,extra=scope[key];head=m[2];place='Chapter 4, 4.'+str(num)
 part=ks[m.start():(ps[j+1].start() if j+1<len(ps) else len(ks))]
 ss=sorted(set(re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',part))|set(extra.split()))
 for k in ss:assert k in lr,k
 loc=' / '.join(' '.join(y.split())+' '+k for y,k in re.findall(r'\\cite\[([^\]]*)\]\{([^}]+)\}',part))+' '+' / '.join(k+' '+lp[k]['locator'] for k in extra.split())
 what=m[1].capitalize()+' 4.'+str(num)+' ['+lab+']'
 stxt=m[4].strip()
 docs.append(dict(n=num,label=lab,env=m[1],title=head,statement=stxt))
 zlist=[x for x in places if x['label']==lab or (key=='poset' and x['eid']=='E:PATHS:B.8')]
 attribution=('Known. ' if role=='k' else ('Ours. ' if role=='o' else 'Refinement and verification. '))+' '.join(dict.fromkeys(z['comparison'] for z in zlist))
 if key=='poset':attribution+=' Single marked strict arrow calculation. Integration row 281. The library is the special case of the three-object chain.'
 credit=attribution+' See '+src+'literature.tsv, PLACEMENT.tsv and '+record+'.'
 audit=who+' '+NOW+' targeted proof check. See '+record+', '+src+'source_check.tsv and CHECK_EVENTS.tsv at '+lab+'.'
 st='known, cited' if role=='k' else 'proved'
 fields=dict(statement=stxt,place=place,printed_label=lab,status=st,checks=audit,credited_to=credit,reason=a,processing_state='mathematical scope recorded; production tracked separately',printed_components=lab)
 inv.append(dict(row_id='B-PRINTED-PATHS29-'+str(num),source='printed statement',source_id=lab,kind=m[1],source_title=head,**fields))
 event(lab,lab,'targeted proof check',a+' '+record,WHO)
 prov.append(dict(statement=what,role='uses' if role=='k' else 'extends',names='; '.join(lr[k]['authors'] for k in ss),sources='; '.join(ss),locators=loc,new_and_whose=attribution+' '+a,read=src+'literature.tsv, '+record,checked_by=who,checked_at=NOW))
 tiers.append(dict(printed_label=lab,tier='a' if role=='k' else 'd',scope=head,human_inputs_access='a: '+loc,basis=attribution+' '+a,search_record=record))
 status.append(lab+'|'+role+'|'+a)
 if role!='k':
  notes.append('- '+what+' — proved with the stated hypotheses. '+a+' '+credit)
  leads.append(a.rstrip('.')+r' (proved, \ref{'+lab+r'}, p.~\pageref{'+lab+'}).')
events.extend(rows(F/'CHECK_EVENTS.tsv'))
for x in places:
 e=x['eid'];z=ic[e];assert z['row_id']==x['row_id'] and not z['status'],e
 original=x['label'];lab=tag[e]['integrated_label'] if e in tag else original
 number=labno.get(lab)
 if not number:
  assert original in ['prop:diagram-hammocks','par:chains29-scope']
  place='Chapter 4, resolution formulas and the component calculation' if original.endswith('-scope') else next(r['place'] for r in inv if r['printed_label']==lab and r['place'])
 else:place='Chapter 4, 4.'+str(number)
 why=x['reason']+' '+x['comparison']
 audit=x['checker']+' See '+src+'source_check.tsv, CHECK_EVENTS.tsv and '+record+'. '+x['statement_at']+' / '+x['proof_at']+'.'
 comp=lab
 if e=='E:PATHS:B.8':
  comp='thm:chains29-inclusion; thm:chains29-poset; prop:chains29-fixed; cor:chains29-chain'
  why+=' The general question is answered by thm:chains29-inclusion. The printed link goes to the strengthened theorem on posets because the live entry 617.1 and its integration have narrower scope. The walking retraction is spelled out in cor:chains29-chain.'
 if e=='E:INDLOCAL:C.8':comp+='; prop:chains29-local; thm:chains29-inclusion'
 if e=='E:INDLOCAL:C.12':comp+='; cor:chains29-fractions; thm:chains29-inclusion'
 if e=='E:FINMON:F:unmarked-path-comparison':comp+='; subsec:chains29-carrier'
 if e in ['E:RESIDUE:E.1','E:RESIDUE:E.2','E:PATHS:B.8']:
  event(lab,e,'independent re-proof','Statement-only rederivation by root of the one-arrow calculation and [2] contractions. The unrestricted comparison itself used as an input. records/paths29/BEFORE_POSET.md',WHO,'2026-12-10T23:16:39Z')
  event(lab,e,'computation or formal certificate','Finite-state quotient and fixed endpoint contractions in records/paths29/poset.py and poset.json. Additional lengths in the separate one_arrow.py computation.',WHO)
 if e in tag:
  t=tag[e];l=lib[e];i=int(t['line']);h=si[i];assert h['id']==t['id'] and h['eid']==e and h['action']=='keep'
  assert l['library_number']==x['library_number'] and '\\resultslibrary{'+l['library_number']+'}' in ks and '\\integratedlabel{'+h['id']+'}' in ks
  integr.append(dict(row=i,source_id=e,integration_id=h['id'],result_number=l['library_number'],short_tag_in_library=l['as_tag'],printed_label=lab))
  hist=[]
  for g in [*units.get(e,{}).get('checks',[]),*h.get('check_history',[])]:
   args=(g.get('date','2026-12'),g.get('who','Earlier register, no additional name supplied'),g.get('type','recorded check'),g.get('scope',g.get('outcome','See integration row '+str(i))))
   if args in hist:continue
   hist.append(args);event(lab,e,'historical: '+args[2],args[-1],args[1],args[0])
  event(lab,e,'historical: integration and source-proof inventory','Integration row '+str(i)+'. '+str(h.get('check',''))[:1440],h.get('check_by','AI-integrated Stacks, audit as recorded in original source'),h.get('check_date','2026-12-07'))
  why+=' '+t['comparison']
 else:assert e not in lib,e
 z.update(statement=idx[e]['text'],place=place,printed_label=lab,status=x['status'],checks=audit,credited_to=x['credited_to']+'. '+x['comparison'],reason=why,processing_state='mathematical scope recorded; production tracked separately',printed_components=comp)
 admitted[e]=dict(row=z['row_id'],label=lab,status=z['status'])
assert len(integr)==355
integr.sort(key=lambda r:int(r['row']))

for h in rows(F/'original_events.tsv'):
 e=h['eid'];l=next(x['label'] for x in places if x['eid']==e)
 event(l,e,'historical: '+h['type'],h['outcome']+' Register '+h['report_id']+' line '+h['original_check_line']+'.',h['who'],h['date'])
assert all(r['exact_normalized_statement']=='True' for r in rows(F/'source_check.tsv'))
assert set(admitted)==set(r['eid'] for r in rows(F/'source_check.tsv'))
assert len(set(admitted)&set(ad))==0

s=B/'code/build_statement_status.py';v=s.read_text();marker='\n"""\n\ndef read(path)'
assert v.count(marker)==1
updates[s]=v.replace(marker,'\n'+'\n'.join(status)+marker,1)
updates[B/'chapters/path_localization.tex']=ks
mk=r'\input{chapters/strict_endpoints}'
edit(B/'TOME.tex',mk,mk+'\n'+r'\input{chapters/path_localization}')
mk='These are the proved deductions and constructions supplied in this text.'
edit(B/'TOME.tex',mk,r'\noindent\textit{Mapping spaces from arbitrary vertical arrows.}'+'\n'+'\n\n'.join(leads)+'\n\n'+mk)
assert len(tiers)==832 and len(inv)==5561 and len({r['row_id'] for r in inv})==len(inv) and len(admitted)==18
assert all(set(row)==set(lst[0]) for lst in [inv,prov,tiers,events,integr,lit] for row in lst)
print(len(inv),len(tiers),len(events),len(labs),len(places))
import sys
if '--stage' in sys.argv:
 temp=H/'stage29path'
 temp.mkdir(exist_ok=True)
 for d in ['code','chapters']:
  shutil.copytree(B/d,temp/d,dirs_exist_ok=True)
 for suffix in ('*.tex','*.bib','*.sty','*.tsv','*.aux','*.bbl','*.toc','*.out'):
  for file in B.glob(suffix):
   if file.is_file():shutil.copy2(file,temp/file.name)
 (temp/'records').mkdir(exist_ok=True)
else:
 assert '--admit' in sys.argv
 assert (N/'COMPARISON.md').exists() and (G/'REGISTER.json').exists()
 temp=B
save(temp/'LITERATURE.tsv',lit)
save(temp/'HIS_PASSAGES.tsv',pm)
save(temp/'READING_FLAGS.tsv',flags)
for p,a in updates.items():(temp/p.relative_to(B)).write_text(a)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv','INTEGRATION_LINKS.tsv'],[inv,prov,tiers,events,integr]):save(temp/n,a)
if temp!=B:quit()
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## Mapping spaces from arbitrary vertical arrows — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(N/'statements.json',docs)
js(V/'HIERARCHY_RECEIPT.json',dict(at=NOW,who=WHO,numbered=len(tiers),labels={},original_changes=ad,components=sorted(ll),whole_chapter=False,whole_tome=False))
save(N/'PLACEMENT.tsv',places)
js(N/'PATHS_RECEIPT.json',dict(at=NOW,who=WHO,numbered=len(tiers),labels=labs,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256={str(p.relative_to(B)):sha(p) for p in updates}))
