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

R=B/'records';C=R/'companion26';U=R/'hulls26';T=R/'orders26';T.mkdir(exist_ok=True)
W=R/'independent_order25';Z=R/'independent_orderblind25';Y=R/'independent_recheck26'
t=(U/'hulls.tex').read_text().replace('Theorems on countable total subcategories and on total\nreplacements with finite slices',r'Theorems~1.5--1.6, pp.~3--4, and \S\S7--8, pp.~15--20')
def after(t,l,ins):
 a=t.index(r'\end{proof}',t.index(r'\label{'+l+'}'))+len(r'\end{proof}')
 return t[:a]+'\n\n'+ins.strip()+'\n'+t[a:]
for k,l in [('centre','prop:hu26-centre'),('hull','thm:hu26-hull'),('slices','thm:hu26-slices')]:
 t=after(t,l,(Y/(k+'_alternative.tex')).read_text()+('\n'+(U/'half.tex').read_text()+'\n\n'+r"""\begin{proof}[A second ring of the same order]
On the additive group
\[
 (\mathbb Z/4)1\oplus(\mathbb Z/4)x\oplus(\mathbb Z/2)y
\]
take \(1\) as unit and impose \(x^2=y^2=yx=0\) and \(xy=2x\).
These products respect the orders of the generators. Every triple
product in \(x,y\) is zero in either bracketing. Commutation with
\(x\) excludes the \(y\)-term and commutation with \(y\) makes
the coefficient of \(x\) even. Thus \(2x\) is central and no
double of a central element can equal it.
\end{proof}""" if k=='centre' else ''))
t=t.replace(r'In a ring of order \(32\) a central element can belong',r'In a ring \(R\) of order \(32\) a central element can belong')
t=t.replace('We can ask for one countable',r'Here componentwise total means that each connected component is a nonempty total category. We can ask for one countable')
t=t.replace('is exact and its counit','is exact and its counit')
orders=(W/'orders.tex').read_text()
assert sha(W/'orders.tex')=='0170833bc4caca403a18507e3f3791894b2c0dfc886d3e4d60d12e215a52a40f'
orders=after(orders,'thm:ord25-chain',(Y/'transfer_alternative.tex').read_text())
orders=after(orders,'thm:ord25-raw',r"""When the presentation has only the distinguished point orbit,
the three surviving letters \(l,e,r\) have precisely the relations
of \(x,y,z\) in Proposition~\ref{prop:cf26-interval}.""")
cft=(C/'cf26.tex').read_text()
parts=[('companion',C,324,3,'interval_comparison',cft,'Intervals and the strict inclusions'),('hulls',U,327,7,'countable_witnesses',t,'Countable witnesses and coefficients'),('orders',T,334,14,'ordered_gaps',orders,'Subdivision and invariant orders')]
bib=(C/'addition.bib').read_text()+'\n'+(W/'addition.bib').read_text()
sb=(B/'TOME_references.bib').read_text()
keys=set(re.findall(r'@\w+\{([^,]+),',sb))
newk=set(re.findall(r'@\w+\{([^,]+),',bib))
assert len(newk)==4 and not (keys&newk)
for nm,d,n,size,c,tex,head in parts:
 ps=list(re.finditer(rx,tex,re.S));assert len(ps)==size
 print(nm,[x[3] for x in ps])
 print('missing keys',set(k for x in re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',tex) for k in x.split(','))-keys-newk)
 print('links',tex.count(r'\resultslibrary'),tex.count(r'\integratedlabel'))
 print('missing labels',set(re.findall(r'\\(?:page|eq)?ref\{([^}]+)\}',tex))-set(re.findall(r'\\label\{([^}]+)\}',cft+t+orders))-set(re.findall(r'\\newlabel\{([^}]+)\}',(B/'TOME.aux').read_text())))
aims=r"""The interval monoid on increasing injections has three generators, a free universal group of rank two and an aspherical nerve. Its low-dimensional homology can also be read off from four overlapping reductions.
Filteredness, integral exactness, totality and quasi-filteredness form a strictly descending list of conditions on a connected nonempty index.
The morphism Ramsey property and the pair test distinguish the examples in the exactness and amenability tables.
A finite quiver without a mass-one linear cocone witnesses failure of exactness over a specified unital ring.
For any associative unital coefficient ring, exactness on either side is equivalent to exactness over its centre. A cocone can even retain its targets and allowed supports.
In a ring of order 32 a central element can have a half in the ring without having one in the centre.
A finite filling over a presented action needs only finitely many additional arrows and identifications.
Every countable subcategory has a countable enlargement retaining the complete coefficient profile and the test of totality on selected components.
A faithful replacement with finite incoming slices preserves and reflects all coefficient tests and gives weak equivalences on element categories by left extension.
Any total example separating the prime characteristics from the rationals can be taken countable, with finite incoming slices and degrees raised by nonidentity arrows.
For an arbitrary change of object set the map from the simplicial pushout to the new nerve is built by explicitly counted inner horns.
Over a total category a natural change of the object sets preserves and reflects the homotopy colimit comparison for category diagrams.
Coherent initial or terminal objects yield the universal monoid comparison, including subdivisions which erase gaps.
For intervals between raw vertices, one more than the number of point orbits gives the rank of the free fundamental group.
Lexicographically ordered embeddings give a gap comparison with free fundamental group of rank two.
There are just three invariant partial orders on strong singletons.
On each component of an invariant tree order, a flag of strong closures and a list of signs give the order.
Invariant cuts with finite support are unions of cells of a finite convex partition.
Monotone families of cuts respect the signed coordinate flags.
Comparisons between the orbits of a tree order use only the order and equalities of coordinates.
On each order pattern a rooted meet comes from one input, giving finite unions of orbits closed under meets.
The simultaneous hulls exist over finite categories, including categories with cycles.
A smooth rooted tree with finitely many orbits extends to ordered sets by coordinate comparisons and restrictions, even on patterns absent among the original embeddings.
For a fixed open subgroup these extensions transport equivariant median embeddings, including those moving the root.""".splitlines()
assert len(aims)==24
inv,prov,tiers,events,integr,lit=[rows(B/name) for name in ['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv','INTEGRATION_LINKS.tsv','LITERATURE.tsv']]
assert (len(inv),len(tiers),len(integr))==(5425,696,320)
ic={x['source_id']:x for x in inv if x['source'] in ['index','idea']}
def event(label,eid,t,why,who=WHO,at=NOW):
 events.append(dict(statement_id=label,date=at,who=who,type=t,outcome=why,original_statement_id=eid))
def push(row):
 assert set(row)==set(events[0])
 events.append(row)
lr={x['key']:x for x in lit}
def addlit(k,record,locator):
 if k not in lr:
  assert k in newk
  lr[k]={x:'' for x in lit[0]};lr[k].update(key=k,access_tier='a',source='TOME_references.bib');lit.append(lr[k])
 q=lr[k]
 for z,t in [('reading_record',record),('scope',locator)]:
  if t not in q[z]:q[z]=(q[z]+'; '+t).strip('; ')
addlit('OberstCf26','records/companion26/retrieval.tsv','GDZ scan pp. 87, 108, 111 and 115. Definition II.1.2, Theorem II.4.1, Corollary II.4.3 and Remark II.4.4. Statement and hypothesis check only.')
addlit('PolygraphsCf26','records/companion26/retrieval.tsv','Author PDF, Theorem 7.3.5 p. 178, Propositions 9.2.3 p. 215 and 9.3.2 p. 217. Coherent confluences and low-dimensional partial resolutions.')
addlit('DyadicFx22','records/hulls26/COMPARISON.md','AI-produced project source. Theorems 1.5 and 1.6 pp. 3–4, proofs §§7–8 pp. 15–20. Proposition 8.1 p. 18, Corollary 8.2 p. 20.')
for r in rows(W/'literature.tsv'):
 if r['key'] in newk|keys:addlit(r['key'],'records/independent_order25/literature.tsv',r['locator']+' '+r['comparison'])
assert len(lit)==216
oldw=rows(W/'receipt.tsv')
ordid={x['eid']:x for x in oldw};ordmatch={x['eid']:x for x in rows(W/'matches.tsv')}
catalogue={k:[] for k in range(324,348)}
catalogue.update({324:['E:DER_FOLLOWUP:D:interval'],325:['E:FREX:F:companion-chain'],326:['E:FREX:F:companion-table'],331:['VI-col-hulls']})
cases={324:['PolygraphsCf26','Quillen1973'],325:['OberstCf26','AKR1981Action','Mitchell1973Oberwolfach'],326:['KPTFb23','MooreAvg23','DyadicFx22'],327:['DyadicFx22'],328:['DyadicFx22','Stacks00BN','Stacks00E3'],329:[],330:['DyadicFx22','Hatcher2002'],331:['DyadicFx22','Hatcher2002'],332:['DyadicFx22','Quillen1973','Stacks00DB'],333:['DyadicFx22']}
cases[334]=['CarcaciaOrd25'];cases[335]=['CarcaciaOrd25','Hatcher2002','ChacholskiScherer2001'];cases[336]=cases[335]
for i in range(337,348):cases[i]=(['LenzCut24','WehrungCut24'] if i<339 else ['ReiherOrd25','KPTFb23'])
scopes={324:'DER_FOLLOWUP D.3 lines 129–196. Polygraphs Theorem 7.3.5, p. 178 and Proposition 9.3.2, p. 217. Theorems 1.310 and thm:total-ordered-injections.',
325:'FREX F.tex lines 9–63. Oberst Definition II.1.2 p. 108, Theorem II.4.1 p. 111 and Remark II.4.4 p. 115. Theorems thm:total-ordered-injections, thm:ks22-survival, and corollaries cor:fx22-table, cor:tn21-actions.',
326:'FREX F.tex lines 65–116 and integrated row 224. Comparison with cor:avg23-example-table, cor:fx22-table, cor:cf23-quasi, thm:avg23-compact-ramsey and 1.285.',
327:'DyadicFx22 §7.1 pp. 15–16. The converse uses additive maps on the left modules.',
328:'DyadicFx22 commutative coefficient criterion and Proposition 1.263. The scalar extension test uses the nonzero algebra R ⊗ k. The integral diagonalization proof keeps allowed supports.',
329:'records/hulls26/SHARPNESS.md and records/independent_recheck26/SHARP_BEFORE.md. Two rings of order 32, calculated here from the definitions.',
330:'DyadicFx22 §7 pp. 15–18, including equality chains for labels and triangle moves.',
331:'DyadicFx22 Theorem 1.5 pp. 3–4, §7 and Corollary 8.2 p. 20. Hatcher A.1 p. 520. The negative component test and arbitrary associative coefficients are made explicit.',
332:'DyadicFx22 Proposition 8.1 pp. 18–20. Quillen §1 Theorem A p. 93, Stacks 00DB. The cost construction is a second model.',
333:'DyadicFx22 Theorem 1.6 p. 4 and its proof on p. 20. The arithmetic assertion uses 1.288.'}
for i in range(334,348):scopes[i]='records/independent_order25/literature.tsv, comparisons.tsv and COMPARISON.md. '+('Carcacía-Campos, Definition 2.1 p. 8 and Lemma 4.10 pp. 22–23, universal monoid case. ' if i<337 else '')
for i in range(334,348):
 if i in [339,340,341,342,343,344,345,346,347]:
  scopes[i]+='The order comparisons use the signed flag theorem and the strong-closure hypotheses of the section. See the exact distinctions from published edge canonisation in the comparison record.'
DRAFT=next((H/'source_b/draft').rglob('IDEAS.tsv')).parent
metadata=next(x for x in rows(DRAFT/'IDEAS.tsv') if x['id']=='VI-col-hulls')
updates={};sections=[];inp=[];heads=[];finds=[];status=[];receipts=[];numbers={};labs={}
for nm,d,n,size,c,tex,head in parts:
 ps=list(re.finditer(rx,tex,re.S));docs={};labels={};admitted={};leads=[];notes=[]
 contributors=WHO if nm=='companion' else BASE+('root, recheck26' if nm=='hulls' else 'order25, orderblind25, recheck26, root')
 record='records/'+nm+'26/COMPARISON.md'
 for j,m in enumerate(ps,n):
  lab=m[3];labels[j]=labs[j]=lab;numbers[lab]=j
  origin='k' if j==325 else 'r' if j in [324,327,328,330,331,332,333,334,335,336] else 'o'
  if j>=334:catalogue[j]=[x['eid'] for x in oldw if x['label']==lab]
  ids=catalogue[j]
  place='Chapter 1, Section 1.'+str(30 if j<327 else 31 if j<334 else 32 if j<339 else 33)
  aim=aims[j-324];title=m[2];what=m[1].capitalize()+' 1.'+str(j)+' ['+lab+']'
  docs[j]=dict(n=j,label=lab,env=m[1],title=title,statement=m[4].strip(),original_ids=ids)
  cred=('GPT-6 Astra (OpenAI), ChatGPT Pro mode. DER_FOLLOWUP, 17 November 2026, and the current targeted calculation.' if j==324 else 'FREX, 18 November 2026, GPT-6 Astra (OpenAI), ChatGPT Pro mode, with exact earlier attributions in retained_checks.json.' if j<327 else 'Hexagon 2611.01430v1 by GPT-6 Astra (OpenAI), ChatGPT Pro mode, and the present proofs. See the individual comparisons.' if j in (327,330,331,332,333) else 'The present run. '+contributors+'.')
  if ids and j>=334:
   cred=' '.join(ordid[x]['origin']+' '+ordid[x]['AI_source'] for x in ids)
   scopes[j]+=' '+' '.join(ordid[x]['human_bibliography']+' '+ordid[x]['statement_at'] for x in ids)
  audit=contributors+' '+NOW+'. '+record+' and the dated statement-level check events. No human check.'
  st='known, cited' if origin=='k' else 'proved'
  inv.append(dict(row_id='B-PRINTED-CF26-'+str(j),source='printed statement',source_id=lab,kind=m[1],statement=m[4].strip(),place=place,printed_label=lab,status=st,checks=audit,credited_to=cred+' '+scopes[j],reason=aim,processing_state='mathematics admitted; production tracked separately',source_title=title,printed_components=lab))
  prov.append(dict(statement=what,role='rests_on' if origin=='k' else 'extends' if origin=='r' else 'uses',names=cred,sources='; '.join(cases[j]) or record,locators=scopes[j],new_and_whose=aim+' '+cred,read=record,checked_by=contributors,checked_at=NOW))
  tiers.append(dict(printed_label=lab,tier='a' if origin=='k' else 'd',scope=title,human_inputs_access='a: '+scopes[j] if cases[j] else 'No external mathematical premise. Explicit calculation.',basis=cred+' '+aim,search_record=record))
  status.append(lab+'|'+origin+'|'+aim)
  event(lab,', '.join(ids) or lab,'used and rechecked in this run' if origin=='k' else 'targeted proof check',scopes[j]+' '+aim+' '+record,contributors)
  if j in (328,329,331,332,334,335,345):
   event(lab,', '.join(ids) or lab,'independent re-proof','Separate same-model statement-first derivation. See records/independent_recheck26/'+('SHARP_BEFORE.md' if j==329 else 'BEFORE.md')+' and corresponding comparison.',BASE+'recheck26')
  if origin!='k':
   notes.append('- '+what+' — proved. '+aim+' '+scopes[j])
   leads.append(aim.rstrip('.')+r' (proved, \ref{'+lab+r'}, p.~\pageref{'+lab+'}).')
  for e in ids:
   u=ic[e];assert not u['status'],e
   if e in idx:
    more=idx[e]['statement_at']+' '+idx[e].get('proof_at','')
   else:more='POST.tex lines 2744–2761. '+metadata['cotes_scans']
   reason=aim+' '+(ordid[e]['reason']+' '+ordid[e]['comparison'] if e in ordid else scopes[j])
   u.update(statement=m[4].strip(),place=place,printed_label=lab,status=st,checks=audit,credited_to=cred+' '+more,reason=reason,processing_state='mathematics admitted; production tracked separately',printed_components=lab)
   admitted[e]=dict(row=u['row_id'],label=lab,status=st)
   if e in lib:
    g=lib[e];i=int(ordmatch[e]['integration_line']) if e in ordmatch else 224;r=si[i]
    assert r['eid'] in ('',e) and r['action']=='keep' and r['id'] in tex,(e,i,r['eid'],r['action'])
    assert g['library_number'] in tex and g['url'].split('results-library/')[-1].replace('#',r'\#') in tex
    integr.append(dict(row=i,source_id=e,integration_id=r['id'],result_number=g['library_number'],short_tag_in_library=g['as_tag'],printed_label=lab))
 receipts.append((nm,d,docs,labels,admitted,head))
 updates[B/('chapters/'+c+'.tex')]=tex;inp.append(r'\input{chapters/'+c+'}')
 sections.append(r'\noindent\textit{'+head+'.}\n'+'\n\n'.join(leads))
 finds.append('\n## '+head+' — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')

for r in rows(W/'CHECK_EVENTS.tsv'):push(r)
for r in rows(Z/'CHECK_EVENTS.tsv'):
 e=r['label'];lab=ordid[e]['label'] if e in ordid else e
 if lab not in numbers:continue
 event(lab,e,r['event'],r['result']+' '+r['scope']+' '+r['evidence'],BASE+'orderblind25',r['utc'])
for u in rows(W/'original_events.tsv'):
 e=u['eid'];lab=ordid[e]['label']
 event(lab,u['statement_id'],'historical: '+u['type'],u['outcome']+' [records/independent_order25/original_events.tsv, '+e+', original line '+u['original_check_line']+']',u['who']+' (historical source mapped to TOME_VI_B)',u['date'])
for e,x in ordid.items():
 assert x['row_id']==ic[e]['row_id'] and x['label']==ic[e]['printed_label']
c0='E:FREX:F.1';k=ic[c0];assert not k['status']
k.update(statement='The audit of the companion literature recorded two unavailable full texts after the recovery of Oberst, and reported the boundaries of its comparisons with the project results.',place='Chapter 1, Section 1.30 and records/companion26/COMPARISON.md',printed_label=labs[325],status='source audit placed with access limits, no separate mathematical assertion',checks=WHO+' '+NOW+'. Audit identified by file and lines. See records/companion26/COMPARISON.md and retained_checks.json.',credited_to='FREX 18 November 2026, GPT-6 Astra (OpenAI), ChatGPT Pro mode. '+idx[c0]['statement_at'],reason='This index text stops after 4000 characters. Its source is the historical literature log, distinct from result F.1 of the CSV. We retain the whole scope by locator and reading history. The two unavailable original bodies are not used for any inference. The third historical gap was removed by the recovered 1968 scan. See records/companion26/COMPARISON.md.',processing_state='source audit placed and corrected; reading limits retained',printed_components='; '.join([labs[325],labs[326],'thm:avg23-coinvariants','thm:ka24-torsors','thm:cuts24-comma']))
receipts[0][4][c0]=dict(row=k['row_id'],label=labs[325],status=k['status'])
history=[]
for i,r in enumerate(rows(H/'companion26/F_CHECK.tsv'),2):
 if r['statement_id'].startswith('F.'):
  e=c0 if 'source-proof inventory' not in r['type'] else catalogue[326 if r['statement_id']=='F.2' else 325][0]
  history.append(dict(eid=e,**r,original_line=i))
  event(ic[e]['printed_label'],e,'historical: '+r['type'],r['outcome']+' [FREX/CHECK_EVENTS.tsv line '+str(i)+']',r['who']+' (historical FREX record mapped to TOME_VI_B)',r['date'])
r=next(x for x in csv.DictReader((H/'companion26/DF.csv').open()) if x['id']=='D.3')
event(labs[324],catalogue[324][0],'historical: source check',r['notes']+' DER_FOLLOWUP_results.csv D.3, 37.',BASE+'DER_FOLLOWUP (historical 17 November record mapped to TOME_VI_B)','2026-11-17')
event(labs[324],catalogue[324][0],'computation or formal certificate','All critical coalescences, 434 old cells, 441 complete through [5], 5110 through [8], 112154 composition cells. Boundary coefficients derived independently. See interval_checks.py.')
event(labs[325],c0,'targeted source check','Oberst pp. 108, 111 and 115 rendered, statement and extra condition checked. Isbell 1974 and McDuff 1979 not relied on. See retrieval.tsv.')
event(labs[326],catalogue[326][0],'historical: integrated check',str(si[224]['check'])+' Catalogued separately from current verification. See row 224 of the integration.','Historical integration as distributed for TOME_VI_B, model and effort as supplied in the source record','prior to 2026-12-10')
event(labs[329],labs[329],'computation or formal certificate','Triangular cases at 2, 3, 5 with centre enumeration. See half.py and half.json.')
event(labs[328],labs[328],'computation or formal certificate','Matrix tests with a missing correction term in the adverse control. Separate same-model run, records/independent_recheck26/smith_checks.out.',BASE+'recheck26')
h=ic['VI-col-hulls'];h['printed_components']='; '.join([labs[j] for j in [327,328,329,330,331,332,333]]+['prop:ka24-rational-gate'])
pi={x['printed_label']:x for x in inv if x['source']=='printed statement'}
h['statement']='\n'.join(pi[k]['statement'] for k in h['printed_components'].split('; '));h['reason']='The countable witness and finite slice assertions are proved with every unital coefficient ring, including preservation of failure of totality, and the compact arithmetic alternative is proved in 1.288.'
h['place']='Chapter 1, Sections 1.27 and 1.31'
s=B/'code/build_statement_status.py';v=s.read_text();marker='\n"""\n\ndef read(path):';assert marker in v
updates[s]=v.replace(marker,'\n'+'\n'.join(status)+marker,1)
updates[B/'TOME_references.bib']=sb.rstrip()+'\n'+bib+'\n'
def edit(p,a,b):
 t=updates.get(p) or p.read_text()
 assert t.count(a)==1,a
 updates[p]=t.replace(a,b,1)
mk=r'\input{chapters/monoid_cuts}'
edit(B/'TOME.tex',mk,mk+'\n'+'\n'.join(inp))
mk=r'\noindent\textit{Ordinary base change.}'
edit(B/'TOME.tex',mk,'\n\n'.join(sections)+'\n\n'+mk)
edit(B/'code/relations_links.py','len(res)==349','len(res)==359')
assert all(set(row)==set(lst[0]) for lst in [inv,prov,tiers,events,integr] for row in lst)
assert len(set(x['row_id'] for x in inv))==len(inv)==5449
assert len(integr)==330 and len(tiers)==720
print(len(status),[len(x[4]) for x in receipts],len(lit),len(events),len(history))

js(C/'retained_checks.json',dict(check_events=history,der_followup_d3=r,source_log='The report identifier F.1 for the strict chain is different from the truncated index excerpt E:FREX:F.1. Identify them by statement locator, including the historical integrated record at 224.',integrated_event=si[224]['check']))
js(U/'retained_checks.json',dict(idea=metadata,prior=[{k:v for k,v in x.items() if k not in ('text','statement','proof')} for x in rows(DRAFT/'CHECK_EVENTS.tsv') if any(q in str(x).lower() for q in ('col-hull','col-finite-slice','col-countable','col-arith'))]))
js(T/'retained_checks.json',{e:{k:x[k] for k in ('AI_source','source','statement_at','proof_at','earlier_checks','integration_check','inherited_literature','github_blob','origin','checker')} for e,x in ordid.items()})
save(B/'LITERATURE.tsv',lit)
save(B/'INTEGRATION_LINKS.tsv',sorted(integr,key=lambda x:int(x['row'])))
for p,a in updates.items():p.write_text(a)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv'],[inv,prov,tiers,events]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n'.join(finds))
for nm,d,docs,labels,admitted,head in receipts:
 js(d/'statements.json',list(docs.values()))
 js(d/(nm.upper()+'_RECEIPT.json'),dict(at=NOW,who=WHO,numbered=696+max(labels)-323,labels=labels,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256={str(p.relative_to(B)):sha(p) for p in updates}))
print(NOW,len(inv),len(tiers))
