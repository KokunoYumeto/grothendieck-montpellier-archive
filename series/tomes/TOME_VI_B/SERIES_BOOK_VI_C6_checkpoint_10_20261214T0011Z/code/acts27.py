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
assert (len(inv),len(tiers),len(integr))==(5489,760,349)
ic={x['source_id']:x for x in inv if x['source'] in ['index','idea']}
def event(label,eid,t,why,who=WHO,at=NOW):
 events.append(dict(statement_id=label,date=at,who=who,type=t,outcome=why,original_statement_id=eid))
flags=rows(B/'READING_FLAGS.tsv')
updates={};receipts=[];nbib=0;status=[];sections=[];finds=[];parts=[]
def edit(p,a,b):
 t=updates.get(p) or p.read_text()
 assert t.count(a)==1,a
 updates[p]=t.replace(a,b,1)

V=B/'records/acts27';V.mkdir(exist_ok=True);G=B/'records/independent_actsblind27';F=B/'records/independent_acts27'
record='records/acts27/COMPARISON.md';alt='records/independent_actsblind27/';src='records/independent_acts27/'
ks=(F/'acts.tex').read_text()
ps=list(re.finditer(rx,ks,re.S));assert len(ps)==9
assert sha(G/'BEFORE.md') in (G/'BEFORE.sha256').read_text()
assert all(sha(F/(n+'.md')) in (F/('FREEZE'+('_'+n if n!='BEFORE' else '')+'.txt')).read_text() for n in ['BEFORE','EXTRA','READINGS'])
places=rows(F/'PLACEMENT.tsv')
assert len(places)==18 and all(t['statement_at']==idx[t['eid']]['statement_at'] and not t['library_number'] and not t['integration_id'] and t['eid'] not in lib for t in places)
labs={n:m[3] for n,m in enumerate(ps,380)}
by_source={t['source_label']:t for t in places}
bym={t['row_id']:t for t in places}
assert set(labs.values())=={t['label'] for t in places}
roles=['r','r','o','o','o','k','r','o','r']
aims=r"""A simplicial set of dimension at most \(n\) is recovered from the action of all monotone endomorphisms on its set of \(n\)-simplices.
The elements of this action recover the realization by a natural comparison allowing degenerate faces and arbitrary cardinalities.
Discarding degenerate faces can turn a two-sphere into a graph with first homology of rank two. The reduction works when nondegenerate faces stay nondegenerate.
Over a nonzero commutative ring, homological totality of the weight amounts to acyclicity of the realization, or to connectedness with nonemptiness and projectivity of the linearized action.
The fundamental groups under integral totality are trivial in degree one, have the exponent-map criterion in degree two and are exactly the superperfect groups from degree three on, with separate finiteness criteria.
The changed base in the one-point extension is the target of the left Kan extension. The component category of a functor projects to its target.
For a two-point torsor the change of target imposes the normal closure of the square of the switch image. Even a final functor can destroy the required discrete lifting property.
A weight with five labels on a three-element monoid is totally aspherical although its category of elements fails the totality test in all degrees at least two.
For a nonempty index, totality and homotopy siftedness together characterize filteredness with common successors. Using common predecessors changes the conclusion.""".splitlines()
contributors=BASE+'acts27, actsblind27, root'
place='Chapter 1, Section 1.36';locrows=rows(F/'literature.tsv');lr={r['key']:r for r in lit}
assert all(x['state'].startswith('verified') for x in locrows)
bib=(F/'addition.bib').read_text()
newkeys=re.findall(r'@\w+\{([^,]+),',bib);assert len(newkeys)==6
sources={}
for x in locrows:
 k=x['key'];sources.setdefault(k,[]).append(x['locator'])
for k in newkeys:
 assert k not in lr and k in sources
 r=dict.fromkeys(lit[0],'');r.update(key=k,access_tier='a',source='TOME_references.bib',authors=next(x['work'] for x in locrows if x['key']==k).split(', ')[0]);lr[k]=r;lit.append(r)
for k,t in sources.items():
 r=lr[k];r['reading_record']=(r['reading_record']+' '+src+'literature.tsv').strip();r['scope']=(r['scope']+' Section 1.36. '+' / '.join(t)).strip()
p=B/'TOME_references.bib';updates[p]=p.read_text().rstrip()+'\n\n'+bib+'\n'
pm=rows(B/'HIS_PASSAGES.tsv');flags2=rows(F/'READING_FLAGS.tsv');pas=rows(F/'HIS_PASSAGES.tsv')
assert len(pm)==29 and len(pas)==1 and len(flags)==50 and len(flags2)==3
assert pas[0]['page_file']=='157-3_scan147.tex' and pas[0]['first_line']==pas[0]['last_line']=='4'
assert all(t['id']!=pas[0]['id'] for t in pm)
assert len(set((t['page_file'],t['line']) for t in flags2))==3
for z in flags2:
 pos=H/'source_b/his_french'/z['cote']/z['page_file']
 assert z['transcription_has'] in pos.read_text().splitlines()[int(z['line'])-1],z
docs=[];admitted={};notes=[];leads=[]
for j,m in enumerate(ps):
 n=j+380;lab=m[3];a=aims[j];head=m[2]
 zlist=[t for t in places if t['label']==lab];e=zlist[0]['eid']
 part=ks[m.start():(ps[j+1].start() if j<8 else len(ks))]
 ss=set(re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',part))
 for q in (F/'scope.txt').read_text().splitlines():
  if q.split('|')[2]==lab:ss.update(q.split('|')[-1].split(', '))
 ss=sorted(ss)
 assert all(k in lr and k in sources for k in ss),ss
 loc=' / '.join(k+' '+', '.join(sources[k]) for k in ss)
 role=roles[j];what=m[1].capitalize()+' 1.'+str(n)+' ['+lab+']'
 docs.append(dict(n=n,label=lab,env=m[1],title=head,statement=m[4].strip()))
 attribution=('Known. Grothendieck, Montpellier 157-3, Chapter XII and the edition. ' if role=='k' else ('Ours. ' if role=='o' else 'Refinement and verification. '))+' / '.join(t['source_label']+' '+t['comparison'] for t in zlist)
 credit=attribution+' See '+src+'literature.tsv and '+record+'.'
 audit=contributors+' '+NOW+' targeted proof check. Historical statuses, same-model verification boundaries and computations in '+record+', '+src+'PLACEMENT.tsv and '+alt+'COMPARISON.md. See CHECK_EVENTS.tsv at '+lab+'.'
 st='known, cited' if role=='k' else 'proved'
 fields=dict(statement=m[4].strip(),place=place,printed_label=lab,status=st,checks=audit,credited_to=credit,reason=a,processing_state='mathematics admitted; production tracked separately',printed_components=lab)
 inv.append(dict(row_id='B-PRINTED-ACTS27-'+str(n),source='printed statement',source_id=lab,kind=m[1],source_title=head,**fields))
 for z in zlist:
  e=z['eid'];u=ic[e];assert not u['status'] and u['row_id']==z['row_id']
  u.update(fields)
  u.update(status=z['status'],reason=z['reason']+' '+z['comparison'],credited_to=z['source_label']+'. '+z['comparison']+' See '+src+'PLACEMENT.tsv and literature.tsv, and '+record,checks=audit+' '+z['statement_at']+' / '+z['proof_at']+'.')
  if lab=='lem:act27-bases':u['statement']=z['reason']+' '+u['statement']
  if lab=='cex:act27-path':u['printed_components']+='; thm:act27-total; prop:act27-comparison'
  admitted[e]=dict(row=u['row_id'],label=lab,status=u['status'])
  event(lab,e,'targeted proof check',z['reason']+' '+record,BASE+'acts27 and root')
  if z['source_label'] in ['E.1','E.2','E.3','E.4','E.5','F.2','XIIb.2','200226']:
   event(lab,e,'independent re-proof','Same-model statement-only reconstruction from the stated definitions and granted earlier results. Precise scope, including later variants, in '+alt+'BEFORE.md and COMPARISON.md.',BASE+'actsblind27','2026-12-10T21:37:24Z')
 prov.append(dict(statement=what,role='uses' if role=='k' else 'extends',names='; '.join(lr[k]['authors'] for k in ss),sources='; '.join(ss),locators=loc,new_and_whose=attribution+' '+a,read=src+'literature.tsv, '+record,checked_by=contributors,checked_at=NOW))
 tiers.append(dict(printed_label=lab,tier='a' if role=='k' else 'd',scope=head,human_inputs_access='a: '+loc,basis=attribution+' '+a,search_record=record))
 status.append(lab+'|'+role+'|'+a)
 if role!='k':
  notes.append('- '+what+' — proved. '+a+' '+credit)
  leads.append(a.rstrip('.')+r' (proved, \ref{'+lab+r'}, p.~\pageref{'+lab+'}).')
for z in rows(G/'CHECK_EVENTS.tsv'):
 if z['label']=='assigned':continue
 for y in (['E.1','E.2','E.3','E.4','E.5'] if z['label']=='B-00384--00388' else z['label'].split(',')):
  y=y.strip().replace('SA32 B-item-','')
  qq=bym[y] if y.startswith('B-') else by_source[y]
  event(qq['label'],qq['eid'],z['event'],z['scope']+'. '+z['result']+'. '+alt+z['evidence'],BASE+'actsblind27',z['utc'])
s=B/'code/build_statement_status.py';v=s.read_text();marker='\n"""\n\ndef read(path)'
assert v.count(marker)==1
updates[s]=v.replace(marker,'\n'+'\n'.join(status)+marker,1)
updates[B/'chapters/ordinal_acts.tex']=ks
# Keep the concluding paragraph of the second proof together in both editions.
strep=B/'chapters/strict_endpoints.tex'
edit(strep,'Nerve weak equivalences induce equivalences on locally constant',r'\begin{samepage}'+'\nNerve weak equivalences induce equivalences on locally constant')
edit(strep,'the required inclusion.\n'+r'\end{proof}'+'\n'+r'\endgroup','the required inclusion.'+r'\qedhere'+'\n'+r'\end{samepage}'+'\n'+r'\end{proof}'+'\n'+r'\endgroup')
mk=r'\input{chapters/weight_support}'
edit(B/'TOME.tex',mk,mk+'\n'+r'\input{chapters/ordinal_acts}')
mk=r'\noindent\textit{Ordinary base change.}'
edit(B/'TOME.tex',mk,r'\noindent\textit{Actions of monotone maps.}'+'\n'+'\n\n'.join(leads)+'\n\n'+mk)
assert len(tiers)==769 and len(inv)==5498 and len({r['row_id'] for r in inv})==len(inv) and len(admitted)==18
assert all(set(row)==set(lst[0]) for lst in [inv,prov,tiers,events,integr] for row in lst)
print(len(inv),len(tiers),len(events),labs)
save(B/'LITERATURE.tsv',lit)
save(B/'HIS_PASSAGES.tsv',pm+pas)
save(B/'READING_FLAGS.tsv',flags+flags2)
for p,a in updates.items():p.write_text(a)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv'],[inv,prov,tiers,events]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## Actions of monotone maps — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(V/'statements.json',docs)
js(V/'ACTS_RECEIPT.json',dict(at=NOW,who=WHO,numbered=len(tiers),labels=labs,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256={str(p.relative_to(B)):sha(p) for p in updates}))

