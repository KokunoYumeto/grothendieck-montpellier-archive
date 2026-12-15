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
assert (len(inv),len(tiers),len(integr))==(5476,747,349)
ic={x['source_id']:x for x in inv if x['source'] in ['index','idea']}
def event(label,eid,t,why,who=WHO,at=NOW):
 events.append(dict(statement_id=label,date=at,who=who,type=t,outcome=why,original_statement_id=eid))
flags=rows(B/'READING_FLAGS.tsv')
updates={};receipts=[];nbib=0;status=[];sections=[];finds=[];parts=[]
def edit(p,a,b):
 t=updates.get(p) or p.read_text()
 assert t.count(a)==1,a
 updates[p]=t.replace(a,b,1)
F=B/'records/independent_weights26';G=B/'records/independent_weightblind27';V=B/'records/weights26'
anchor='records/independent_weights26/';alt='records/independent_weightblind27/';record='records/weights26/COMPARISON.md'
x=rows(F/'extra.tsv')[0];e=x['eid'];assert e=='VI-col-weights' and not ic[e]['status']
assert sha(G/'BEFORE.md') in (G/'BEFORE.sha256').read_text()
ks=(V/'working_weights.tex').read_text()
aims=r"""For total \(W_n\)-asphericity, the restricted actions test homology in positive degrees strictly below \(n\), in addition to the connectivity of the elements.
Connectedness of the elements and the first homology test on actions with at most two labels force a nonempty inverse image of a cosieve to be connected with vanishing first homology.
On a poset the two-label test characterizes subterminal weights with nonempty directed lower support.
If the support has no infinite chain of composable nonidentity arrows, the two-label test characterizes representable weights.
Over the simplex category, homological totality is equivalent to connectedness of the simplicial set and projectivity of its free simplicial module.""".splitlines()
ps=list(re.finditer(rx,ks,re.S));assert len(ps)==len(aims)==5
places=rows(F/'PLACEMENT.tsv')
prior=rows(F/'PRIOR_EVENTS.tsv')
labs={n:m[3] for n,m in enumerate(ps,375)}
blank='Chapter 1, Section 1.35'
contributors=BASE+'weights26, weightblind27, root'
sources=['WeibelKBook','Hatcher2002','Stacks019C','Stacks019G','GrothendieckPredimension23']
lr={x['key']:x for x in lit}
for k in sources:
 r=lr[k]
 r['reading_record']+=' '+anchor+'COMPARISON.md'
 r['scope']+=' Section 1.35. '+('IV.3.6.1, chapter p. 29. Degreewise homotopy equivalences on bisimplicial sets.' if k=='WeibelKBook' else x['human_bibliography'])
docs=[];notes=[];leads=[]
for n,m in enumerate(ps,375):
 lab=m[3];aim=aims[n-375];head=m[2]
 what=m[1].capitalize()+' 1.'+str(n)+' ['+lab+']'
 docs.append(dict(n=n,label=lab,env=m[1],title=head,statement=m[4].strip()))
 scope=x['human_bibliography']+' WeibelKBook IV.3.6.1, chapter p. 29. '+anchor+'PLACEMENT.tsv, '+x['comparison']
 credit=x['origin']+' '+x['AI_source']+' '+scope
 audit=contributors+' '+NOW+' targeted checks. See '+record+' and '+alt+'COMPARISON.md, '+anchor+'PRIOR_EVENTS.tsv.'
 inv.append(dict(row_id='B-PRINTED-WEIGHTS26-'+str(n),source='printed statement',source_id=lab,kind=m[1],statement=m[4].strip(),place=blank,printed_label=lab,status='proved',checks=audit,credited_to=credit,reason=aim,processing_state='mathematics admitted; production tracked separately',source_title=head,printed_components=lab))
 prov.append(dict(statement=what,role='extends',names='; '.join(sources),sources='; '.join(sources),locators=scope,new_and_whose=aim+' '+x['origin']+' '+x['AI_source'],read=record,checked_by=contributors,checked_at=NOW))
 tiers.append(dict(printed_label=lab,tier='d',scope=head,human_inputs_access='a: '+x['human_bibliography'],basis=aim+' '+x['origin'],search_record=record+' and '+anchor+'COMPARISON.md'))
 event(lab,e,'targeted proof check',aim+' '+anchor+'COMPARISON.md. Prior recorded proofs preserved. '+record,BASE+'weights26 and root')
 event(lab,e,'independent re-proof','Separate same-model derivation from the statement and supplied definitions. '+alt+'BEFORE.md, COMPARISON.md and DECISIVE_STEPS.md.',BASE+'weightblind27',(G/'FROZEN.utc').read_text().strip())
 status.append(lab+'|r|'+aim)
 notes.append('- '+what+' — proved. '+aim+' '+scope)
 leads.append(aim.rstrip('.')+r' (proved, \ref{'+lab+r'}, p.~\pageref{'+lab+'}).')
for z in rows(G/'CHECK_EVENTS.tsv'):
 if z['label'] in labs.values():
  event(z['label'],e,z['event'],z['scope']+'. '+z['result']+'. '+alt+z['evidence'],BASE+'weightblind27',z['utc'])
pp={v['source_id']:v for v in inv if v['source']=='printed statement'}
for z in prior:
 if z['line']=='559':continue
 if z['line'] in ('408','409'):lab={'408':'thm:weight21-five','409':'prop:weight21-actions'}[z['line']]
 else:
  p=next(q for q in places if q['id']==z['statement_id'])
  lab=p['new_label'] if p['id']!='COL-finite-weight' else 'prop:triangle-regular-rank'
 assert lab in pp
 event(lab,z['statement_id'],'historical: '+z['type'],z['outcome']+' '+anchor+'PRIOR_EVENTS.tsv line '+z['line'],z['who']+' (historical source record mapped to TOME_VI_B)',z['date'])
event('prop:triangle-regular-rank',e,'computation or formal certificate','Integral equivariant splittings through 15 and 18 regular copies checked on the polygon weight. All 5200 action laws. See '+anchor+'verify.py and verification.json.',BASE+'weights26')
event(labs[378],e,'computation or formal certificate','Tests on two-label actions and weights including competing composites. '+anchor+'verification.json, '+alt+'finite.out and simplices.out.',contributors)
components=['prop:weight21-actions','prop:final-truncations','thm:weight21-ordinals','thm:tiny-sieve','prop:triangle-regular-rank']+list(labs.values())
u=ic[e];assert u['row_id']==x['row_id'] and x['label']==labs[378]
st='proved under the hypotheses in each test. Representability uses termination on the support. The directed-support characterization uses a poset. The ring is nonzero, commutative and unital.'
u.update(printed_label=labs[378],printed_components='; '.join(components),statement='\n'.join(pp[l]['statement'] for l in components),status=st,place='Chapter 1, truncated totality, acyclic weights and Section 1.35',checks=audit,credited_to=credit,reason=x['reason']+' '+x['comparison'],processing_state='mathematics admitted; production tracked separately')
admitted={e:dict(row=u['row_id'],label=labs[378],status=st)}
s=B/'code/build_statement_status.py';v=s.read_text();marker='\n"""\n\ndef read(path)'
assert v.count(marker)==1
updates[s]=v.replace(marker,'\n'+'\n'.join(status)+marker,1)
updates[B/'chapters/weight_support.tex']=ks
mk=r'\input{chapters/positive_words}'
edit(B/'TOME.tex',mk,mk+'\n'+r'\input{chapters/weight_support}')
mk=r'\noindent\textit{Ordinary base change.}'
edit(B/'TOME.tex',mk,r'\noindent\textit{Two labels and representability.}'+'\n'+'\n\n'.join(leads)+'\n\n'+mk)
assert len(tiers)==752 and len(inv)==5481 and len({r['row_id'] for r in inv})==len(inv)
assert all(set(row)==set(lst[0]) for lst in [inv,prov,tiers,events,integr] for row in lst)
print(len(inv),len(tiers),len(events),labs)
save(B/'LITERATURE.tsv',lit)
for p,a in updates.items():p.write_text(a)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv'],[inv,prov,tiers,events]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## Two labels and representability — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(V/'statements.json',docs)
js(V/'retained_checks.json',dict(placement=places,prior=prior,source=x))
js(V/'WEIGHTS_RECEIPT.json',dict(at=NOW,who=WHO,numbered=len(tiers),labels=labs,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256={str(p.relative_to(B)):sha(p) for p in updates}))

