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
assert (len(inv),len(tiers),len(integr))==(5481,752,349)
ic={x['source_id']:x for x in inv if x['source'] in ['index','idea']}
def event(label,eid,t,why,who=WHO,at=NOW):
 events.append(dict(statement_id=label,date=at,who=who,type=t,outcome=why,original_statement_id=eid))
flags=rows(B/'READING_FLAGS.tsv')
updates={};receipts=[];nbib=0;status=[];sections=[];finds=[];parts=[]
def edit(p,a,b):
 t=updates.get(p) or p.read_text()
 assert t.count(a)==1,a
 updates[p]=t.replace(a,b,1)

V=B/'records/endpoint27';G=B/'records/independent_endpointblind27'
record='records/endpoint27/COMPARISON.md';alt='records/independent_endpointblind27/'
ks=(V/'endpoint.tex').read_text()
ps=list(re.finditer(rx,ks,re.S));assert len(ps)==8
assert sha(G/'BEFORE.md') in (G/'BEFORE.sha256').read_text()
assert all(sha(V/n) in (V/'FREEZE.txt').read_text() for n in ['BEFORE.md','C8.md'])
assert (V/'path_groups.json').read_bytes()==(V/'path_fast.json').read_bytes()
corpus=json.loads((V/'fingerprints.json').read_text())['comparisons']
hist=list(csv.DictReader((H/'endpoint27/DF.csv').open()))
path=H/'endpoint27/C.tex'
assert sha(path)==rows(V/'retrieval.tsv')[0]['sha256_or_error']
assert len(corpus)==8 and all(y['statement_normalized'] for y in corpus.values())
names=['outgoing','incoming','retraction','strict-high','low-presheaves','slice-path','classification','derivator-gluing']
eids={n:'E:DER_FOLLOWUP:C:'+k for n,k in enumerate(names,1)}
assert set(corpus)==set(eids.values()) and not set(corpus).intersection(lib)
nums=[1,2,0,3,4,6,7,8]
labs={n:m[3] for n,m in enumerate(ps,217)}
clabs={i:labs[n] for n,i in enumerate(nums,217)};clabs[5]='prop:final-truncations'
roles=['o','o','o','r','o','k','o','k']
aims=r"""An outgoing arrow gives a quotient action whose first integral homology vanishes precisely for an isomorphism.
For an incoming arrow the corresponding homology group vanishes precisely when the arrow has a left inverse.
Each component of the quotient action has the type of a circle or of a wedge of two-spheres, determined by the number of factorizations of an endomorphism.
The walking retraction has contractible ordinary endpoint slices, yet each of the two quotient actions retains a circle.
In degrees at least two, for integral homology and for weak homotopy, strict and total asphericity of the full endpoint are each equivalent to the target being a connected thin groupoid.
The ordinary slice at an object computes the space of paths to it, by appending a coefficient and by a direct comma comparison.
The ordinary endpoint test for degree \(n\) requires \((n+1)\)-connectivity of the base. Strictness agrees with it in degrees zero and one.
For a cover by two full sieves, equivalence on locally constant objects for the intersection into one member implies equivalence for the other member into the union at the same derivator.""".splitlines()
contributors=BASE+'root and endpointblind27'
place='Chapter 4, Section 4.37'
sources={'GrothendieckDerivateursXII':'157-3, XII, manuscript pp. 101–103, Definition 2 p. 109','GrothendieckCote105':'105, scans 043 and 045, archive pp. 42 and 44 (origin of the span)','Quillen1973':'§1, Theorem A p. 93, Theorem B pp. 96–97','Hatcher2002':'Proposition 0.16 p. 15, §4.G pp. 456–458, Theorem 4.32 p. 366','HatcherSerreSS':'Theorem 1.7 p. 14, proof pp. 16–17','Shoikhet2016v4':'§3.2.1, Proposition 3.3 pp. 25–26','Cisinski2009LocallyConstant':'Corollary 3.8 p. 607','ChacholskiScherer2001':'Theorem 26.8 and Corollary 26.9 p. 63'}
lr={r['key']:r for r in lit}
for k,t in sources.items():
 r=lr[k];r['reading_record']+=' '+record;r['scope']+=' Section 4.37. '+t+'.'
keys=[(0,),(0,),(0,3),(0,3),(0,),(0,2,5),(0,3,4),(1,2,6,7)]
docs=[];admitted={};notes=[];leads=[];prior=[]
def old(n,who,what,outcome,date='2026-11-17'):
 e=eids[n];lab=clabs[n]
 prior.append(dict(eid=e,printed_label=lab,who=who,date=date,type=what,outcome=outcome))
 event(lab,e,'historical: '+what,outcome,who+' (historical source record mapped to TOME_VI_B)',date)
original='GPT-6 Astra (OpenAI), ChatGPT Pro mode, DER_FOLLOWUP, report line 38'
lead='Claude Fable 5.2 (Anthropic), effort unspecified there. Lead 2 in DER_FOLLOWUP, report line 265.'
for n,e in eids.items():
 z=hist[24+n]
 assert z['id']=='C.'+str(n) and names[n-1] in z['where_proved']
 old(n,original,'source result and dependency record','DF.csv line '+str(26+n)+', status '+z['status']+'. '+z['depends_on']+'. '+z['notes'])
 if n<5:old(n,lead,'lead and preliminary checks','Original derivation of the endpoint obstruction and its walking-retraction application, subsequently checked in C.1–C.4.','2026 (report dated 2026-11-17)')
old(3,original,'integral computation','C.tex lines 153–172, report line 62. Paths to length two and the exact restricted integer homology. Drafter computation also inspected by the authors of that return.')
old(8,original+' /root/tower','independent audit','notes/C8_independent_audit.md. Der1–4 and locally constant coefficients. The comparison preserves the given coefficient class throughout.')
for z in rows(G/'CHECK_EVENTS.tsv'):
 i=int(z['label'][2:]);event(clabs[i],eids[i],z['event'],z['scope']+'. '+z['result']+'. '+alt+z['evidence'],BASE+'endpointblind27',z['utc'])
for j,m in enumerate(ps):
 n=j+217;lab=labs[n];a=aims[j];i=nums[j];e=eids.get(i,'supplement to C.1 and C.2')
 ss=[list(sources)[k] for k in keys[j]]
 loc=' / '.join(k+' '+sources[k] for k in ss)
 role=roles[j];head=m[2];what=m[1].capitalize()+' 4.'+str(n)+' ['+lab+']'
 docs.append(dict(n=n,label=lab,env=m[1],title=head,statement=m[4].strip()))
 attribution={0:'The component formula is the contribution of endpointblind27 in this run, based on both original actions.',6:'Known project comparison, INDLOCAL C.7 specialized to all arrows and DER_FOLLOWUP C.6, with the direct endpoint proof by endpointblind27.',8:'Known application in DER_FOLLOWUP C.8. The three-object span is in Grothendieck, Montpellier 105. Coherent invariance uses Cisinski.'}.get(i,'Ours, DER_FOLLOWUP C.'+str(i)+'. '+original+'. '+(lead if i<=4 else ''))
 credit=attribution+' '+loc+'. Comparison, sources and scope of the search in '+record+' and records/endpoint27/fingerprints.json.'
 note=(('Original '+corpus[e]['statement']+' and '+corpus[e]['proof']+'. ') if i else '')+a+' '+record
 audit=contributors+' '+NOW+' targeted proof check and separate same-model re-proof. '+record+', '+alt+'COMPARISON.md, records/endpoint27/prior.tsv and CHECK_EVENTS.tsv.'
 st='known, cited' if role=='k' else 'proved'
 fields=dict(statement=m[4].strip(),place=place,printed_label=lab,status=st,checks=audit,credited_to=credit,reason=note,processing_state='mathematics admitted; production tracked separately',printed_components=lab)
 inv.append(dict(row_id='B-PRINTED-ENDPOINT27-'+str(n),source='printed statement',source_id=lab,kind=m[1],source_title=head,**fields))
 if i:
  u=ic[e];assert not u['status']
  u.update(fields)
  if i in (1,2,3):u['printed_components']+='; '+labs[219]
  if i==7:u['printed_components']+='; '+clabs[4]+'; '+clabs[5]+'; '+clabs[6]
  admitted[e]=dict(row=u['row_id'],label=lab,status=st)
  event(lab,e,'independent re-proof','From statements and supplied definitions. For C.6 prior all-marked theorem granted, direct alternative given. For C.8 fixed-coefficient relative A granted. '+alt+'BEFORE.md and COMPARISON.md.',BASE+'endpointblind27','2026-12-10T21:27:47Z')
 else:
  event(lab,e,'derivation','Two-sheet homotopy pushout from the two test statements in '+alt+'BEFORE.md. This stronger assertion was derived in that proof.',BASE+'endpointblind27','2026-12-10T21:27:47Z')
  event(lab,e,'computation or formal certificate','Integral Smith tests for empty, unique and repeated witnesses. '+alt+'CONTROL_OUTPUT.txt.',BASE+'endpointblind27')
 prov.append(dict(statement=what,role='uses' if role=='k' else 'extends',names='; '.join(lr[k]['authors'] for k in ss),sources='; '.join(ss),locators=loc,new_and_whose=attribution+' '+a,read=record,checked_by=contributors,checked_at=NOW))
 tiers.append(dict(printed_label=lab,tier='a' if role=='k' else 'd',scope=head,human_inputs_access='a: '+loc,basis=attribution+' '+a,search_record=record))
 event(lab,e,'targeted proof check',note+' See records/endpoint27/BEFORE.md, C8.md and post-comparison review.')
 if i in (1,2,3,4,0):event(lab,e,'computation or formal certificate','Both path programs, algebra of multiplicative marks, maximal forest, nonabelian eliminations. Control omitting quotient identifications, see records/endpoint27/path_fast.json.')
 status.append(lab+'|'+role+'|'+a)
 if role!='k':
  notes.append('- '+what+' — proved. '+a+' '+credit)
  leads.append(a.rstrip('.')+r' (proved, \ref{'+lab+r'}, p.~\pageref{'+lab+'}).')
event(clabs[5],eids[5],'targeted proof check','Post-comparison proof by extension of transformations and monodromy. '+record)
ic[eids[5]]['checks']+=' Additional proof in Section 4.37. '+audit
s=B/'code/build_statement_status.py';v=s.read_text();marker='\n"""\n\ndef read(path)'
assert v.count(marker)==1
updates[s]=v.replace(marker,'\n'+'\n'.join(status)+marker,1)
updates[B/'chapters/strict_endpoints.tex']=ks
mk=r'\input{chapters/reachability}'
edit(B/'TOME.tex',mk,mk+'\n'+r'\input{chapters/strict_endpoints}')
mk=r'\noindent\textit{Finite models and local groups.}'
edit(B/'TOME.tex',mk,r'\noindent\textit{Full endpoint functors.}'+'\n'+'\n\n'.join(leads)+'\n\n'+mk)
assert len(tiers)==760 and len(inv)==5489 and len({r['row_id'] for r in inv})==len(inv) and len(admitted)==7
assert all(set(row)==set(lst[0]) for lst in [inv,prov,tiers,events,integr] for row in lst)
print(len(inv),len(tiers),len(events),labs)
save(B/'LITERATURE.tsv',lit)
for p,a in updates.items():p.write_text(a)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv'],[inv,prov,tiers,events]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## Full endpoint functors — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(V/'statements.json',docs)
save(V/'prior.tsv',prior)
js(V/'ENDPOINT_RECEIPT.json',dict(at=NOW,who=WHO,numbered=len(tiers),labels=labs,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256={str(p.relative_to(B)):sha(p) for p in updates}))

