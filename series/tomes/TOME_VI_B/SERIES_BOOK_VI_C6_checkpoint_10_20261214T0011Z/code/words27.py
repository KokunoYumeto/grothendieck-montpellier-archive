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
aims=r"""The free-monoid comparison passes to components of action categories and to targets of final functors. Its homological versions pass to the components without a totality assumption.
On a componentwise total index, uniformly bounded vector-space diagrams have no positive derived colimits. Bounded free abelian diagrams also have torsion-free colimit.
For free monoids of bounded rank the colimit has a pointed cone of counts, and the rank bound applies on each component.
Over a connected nonempty total index, injectivity into the colimit suffices for comparison, as does free rank at most one even with erasures.
Every finite subset of a locally free monoid has a least free hull of rank at most the size of the subset, functorial even under erasing maps.
Passing to the fixed monoids of the smooth limit preserves the comparison. A free limit suffices, including for neutral words.
One can reduce the universal comparison to injective substitutions of finite rank by taking free hulls of the images of the bases.
For a total strong presentation it suffices to compare the orbit nerve with the nerve of the monoid of coinvariants for every smooth locally free monoid.
If no word in the smooth limit properly prefixes a translate of itself, comparison holds and the positive derived colimits of counts vanish.
Under the same prefix condition the monoid of coinvariants is locally free.
A proper prefix in one orbit forces a nonidentity idempotent absorbing the residual word on the left.
Finite rational dimension of each orbit span suffices for comparison and acyclicity of counts.
On the ordered sparse category a diagram of free groups with free-factor inclusions fails the comparison in degree two.
Totality alone does not suffice for the free-group comparison, even with injective structure maps.
Two positive versions of the incidence equation force equality of the indicated factors, and a nonzero count difference has both signs.
A nonconstant solution of the group incidence equation would force incomparability of the point words at distinct points at both ends.
At a single edge one can realize the incidence group diagram by injective substitutions with bifix point words.
Over the whole ordered sparse category the group incidence equation forces both positive point families to be constant.
For the twisted factorization the two signed flags of cuts must coincide, leaving only \(24\) out of \(576\) pairs.
Six simultaneous rectangles give a finite diagram of injective word substitutions with precisely the six integral incidence relations on counts.
For a graded category with finite incoming sets, one constant rational summand permits a strictly positive integral realization.
Two constant integral summands suffice for strictly positive matrices by unimodular basis changes, preserving primitive injections.
Identical counts and group isomorphisms do not ensure an injective amalgam of bifix codes in a locally free monoid.
A primitive lattice of rank \(r\geq2\) admits a saturated bifix substitution onto \(r\) count coordinates. Rational injectivity alone can be obtained with lengths at most \(2\lceil\log_r n\rceil+1\) for \(n\) input letters.
The six rectangles admit target rank sixteen and common point length seven. Both bounds are sharp.
The same bounds permit saturated substitutions inducing group free factors. Letting one point length vary realizes every positive lattice index.
Even saturated bifix charts inducing group free factors with identical counts can force two distinct letters to commute in every locally free amalgam.""".splitlines()
assert len(aims)==27
inv,prov,tiers,events,integr,lit=[rows(B/name) for name in ['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv','INTEGRATION_LINKS.tsv','LITERATURE.tsv']]
assert (len(inv),len(tiers),len(integr))==(5449,720,330)
ic={x['source_id']:x for x in inv if x['source'] in ['index','idea']}
def event(label,eid,t,why,who=WHO,at=NOW):
 events.append(dict(statement_id=label,date=at,who=who,type=t,outcome=why,original_statement_id=eid))
flags=rows(B/'READING_FLAGS.tsv')
updates={};receipts=[];nbib=0;status=[];sections=[];finds=[];parts=[]
def edit(p,a,b):
 t=updates.get(p) or p.read_text()
 assert t.count(a)==1,a
 updates[p]=t.replace(a,b,1)
sb=(B/'TOME_references.bib').read_text()
spec=[('words','words25','wordproof26',348,'positive_words','Free monoids on a total index')]
for nm,w,b,first,chapter,head in spec:
 F=B/'records'/('independent_'+w);G=B/'records'/('independent_'+b);V=B/'records'/(nm+'26')
 anchor='records/independent_'+w+'/';alt='records/independent_'+b+'/';rec='records/'+nm+'26/COMPARISON.md'
 ks=(F/'words.tex').read_text()
 assert sha(F/'words.tex')=='65cc83eda4a2982b410f7dff872c1a0f19997e0fa88f47f4655118281ae34f9f'
 assert sha(G/'BEFORE.md') in (G/'FROZEN.sha256').read_text()
 keys=set(re.findall(r'@\w+\{([^,]+),',sb))
 bib=(F/'addition.bib').read_text()
 nkeys=set(re.findall(r'@\w+\{([^,]+),',bib))
 assert not (keys&nkeys),keys&nkeys
 nbib+=len(nkeys);sb=sb.rstrip()+'\n\n'+bib+'\n'
 related=rows(F/'receipt_all.tsv')
 matches={x['eid']:x for x in rows(F/'matches.tsv')}
 ss={r['label']:r for r in related+rows(F/'extra.tsv')}
 assert len(ss)==27
 ps=list(re.finditer(rx,ks,re.S))
 assert {m[3] for m in ps}==set(ss)
 docs={n:dict(n=n,label=m[3],env=m[1],title=m[2],statement=m[4].strip(),eid=ss[m[3]]['eid']) for n,m in enumerate(ps,first)}
 labels={n:d['label'] for n,d in docs.items()};num={v:k for k,v in labels.items()}
 print(nm,len(related),len(ss),len(ps),len(nkeys))
 for j,m in enumerate(ps):
  x=ss[m[3]]
  span=ks[m.end():ps[j+1].start() if j+1<len(ps) else len(ks)]
  libtags=re.findall(r'\\resultslibrary\{([^}]+)\}\{([^}]+)\}',span)
  its=re.findall(r'\\integratedlabel\{([^}]+)\}',span)
  ls=[r for r in related if r['label']==m[3] and r['library_number']]
  assert sorted(libtags)==sorted((a['library_number'],a['library_url'].split('results-library/')[-1].replace('#',r'\#')) for a in ls),(libtags,m[3],ls)
  ns=[s for s in rows(F/'integration_context.tsv') if s['label']==m[3]]
  assert sorted(its)==sorted(r['integration_id'] for r in ns),(its,m[3])
  for r in ns:
   e=r['eid'];lab=m[3];i=int(r['integration_line']);g=lib[e];v=si[i]
   assert v['id']==r['integration_id'] and v['action']=='keep' and v['eid'] in ('',e)
   integr.append(dict(row=i,source_id=e,integration_id=v['id'],result_number=g['library_number'],short_tag_in_library=g['as_tag'],printed_label=lab))
 lr={x['key']:x for x in lit}
 L={}
 for x in rows(F/'literature.tsv'):
  k=x['key']
  if k.startswith(('hexagon:','ComparisonOnly-')):continue
  assert k in keys|nkeys and x['state'].startswith('verified'),k
  L[k]=x
  if k not in lr:
   lr[k]={z:'' for z in lit[0]};lr[k].update(key=k,access_tier='a',source='TOME_references.bib');lit.append(lr[k])
  y=lr[k]
  if anchor+'literature.tsv' not in y['reading_record']:y['reading_record']=(y['reading_record']+'; '+anchor+'literature.tsv').strip('; ')
  if x['locator'] not in y['scope']:y['scope']=(y['scope']+' '+x['locator']+' '+x['comparison']).strip()
 notes=[];leads=[];admitted={};hist={}
 contributors=BASE+'words25, wordproof26, root'
 blind=rows(G/'CHECK_EVENTS.tsv')
 for x in rows(F/'CHECK_EVENTS.tsv'):
  assert x['statement_id'] in num,x['statement_id']
  events.append(x)
 for u in blind:
  l=u['label'];assert l in num,l
  event(l,ss[l]['eid'],u['event'],u['result']+'. '+u['step']+' '+u['scope']+' '+u['evidence']+'. '+alt+'CHECK_EVENTS.tsv',BASE+b,u['utc'])
 for n,d in docs.items():
  lab=labels[n];x=ss[lab];aim=aims[n-348];e=x['eid'];title=d['title']
  place='Chapter 1, Section 1.34'
  origin='r' if n in (352,356,369,371,372,373) else 'o'
  st='proved'
  what=d['env'].capitalize()+' 1.'+str(n)+' ['+lab+']'
  sourceset=[k for k in L if k in x['human_bibliography']]
  loci=x['human_bibliography']+' '+x['comparison']
  receiptpath=anchor+('receipt_all.tsv' if x['row_id'] else 'extra.tsv')
  credit=x['origin']+' '+x['AI_source']+' '+x['source']+' '+x['statement_at']+' '+loci
  audit=contributors+' '+NOW+' targeted proof check. '+receiptpath+', '+e+'. See also '+rec
  eb=[u for u in blind if u['label']==lab]
  if d['env']=='theorem':assert any(u['event']=='same-model main theorem reproof' for u in eb),lab
  if eb:audit+=' Separate same-model check. See the exact scope and prior exposure in '+alt+'CHECK_EVENTS.tsv and COMPARISON.md.'
  inv.append(dict(row_id='B-PRINTED-'+nm.upper()+'26-'+str(n),source='printed statement',source_id=lab,kind=d['env'],statement=d['statement'],place=place,printed_label=lab,status=st,checks=audit,credited_to=credit,reason=aim,processing_state='mathematics admitted; production tracked separately',source_title=title,printed_components=lab))
  prov.append(dict(statement=what,role='extends' if origin=='r' else 'uses',names='; '.join(L[k]['work'] for k in sourceset) or x['AI_source'],sources='; '.join(sourceset) or x['source'],locators=loci,new_and_whose=aim+' '+x['origin']+' '+x['AI_source'],read=anchor+'literature.tsv, '+receiptpath+' by '+e+', '+rec,checked_by=contributors,checked_at=NOW))
  tiers.append(dict(printed_label=lab,tier='d',scope=title,human_inputs_access='a: '+x['human_bibliography']+' See '+anchor+'literature.tsv',basis=x['origin']+' '+aim,search_record=rec+' and '+receiptpath+' by '+e))
  event(lab,e,'targeted proof check',x['reason']+' '+x['comparison']+' '+receiptpath+'. '+x['AI_source'],contributors)
  status.append(lab+'|'+origin+'|'+x['origin']+' '+aim)
  notes.append('- '+what+' — proved. '+aim+' '+loci)
  leads.append(aim.rstrip('.')+r' (proved, \ref{'+lab+r'}, p.~\pageref{'+lab+'}).')
 printed={x['source_id']:x for x in inv if x['source']=='printed statement'}
 related_e={x['eid']:x for x in related}
 org=rows(F/'original_events.tsv')
 for x in related:
  e=x['eid'];u=x['row_id'];o=ic[e];assert o['row_id']==u and not o['status'],(e,u,o['status'])
  lab=x['label'];pr=printed[lab];n=num[lab];st=x['status']
  reason=x['reason']+' '+x['comparison']
  assert (e in lib)==bool(x['library_number']),(e,x['library_number'])
  if e in lib:
   g=lib[e];assert g['library_number']==x['library_number'] and g['url']==x['library_url']
  hist[e]={k:x[k] for k in ('earlier_checks','integration_check','source','statement_at','proof_at','github_blob')}
  hist[e]['source_events']=[y for y in org if y['eid']==e]
  hist[e]['integration_versions']=[y for y in rows(F/'integration_context.tsv') if y['eid']==e]
  components=[lab]
  if lab=='cor:wd25-replace':components.insert(0,'lem:wd25-hull')
  if lab=='prop:wd25-finite':components.extend(['prop:wd26-short','prop:wd25-sharp'])
  if lab=='ex:wd25-bifix':components.append('ex:wd25-saturated')
  checks=pr['checks']+' See also '+anchor+'original_events.tsv by eid, records/'+nm+'26/retained_checks.json by '+e+'. '+x['checker']
  cred=x['origin']+' '+x['source']+' '+x['statement_at']+' '+x['AI_source']+' '+x['human_bibliography']+' '+rec
  o.update(printed_label=lab,printed_components='; '.join(components),statement='\n'.join(printed[z]['statement'] for z in components),status=st,place=place,checks=checks,credited_to=cred,reason=reason,processing_state='mathematics admitted; production tracked separately')
  admitted[e]=dict(row=u,label=lab,status=st)
 for y in org:
  e=y['eid'];lab=related_e[e]['label']
  event(lab,y['statement_id'],'historical: '+y['type'],y['outcome']+' ['+anchor+'original_events.tsv, '+e+', original check line '+y['original_check_line']+']',y['who']+' (historical source record mapped to TOME_VI_B)',y['date'])
 receipts.append((nm,V,list(docs.values()),labels,admitted,hist,len(tiers)))
 D=B/('chapters/'+chapter+'.tex');updates[D]=ks;parts.append(r'\input{chapters/'+chapter+'}')
 sections.append(r'\noindent\textit{'+head+'.}\n'+'\n\n'.join(leads))
 finds.append('\n## '+head+' — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
assert len(integr)==349 and len(tiers)==747 and len(inv)==5476 and len(lit)==223 and nbib==7
assert len({int(r['row']) for r in integr})==349
event('prop:wd25-sharp','WD25-sharp','computation or formal certificate','Independent Smith forms for the count map and relations, actual compatibility, cancellation and change of basis for 22 indices and all 20 maps. Two adverse controls. See records/compress26/forest_recheck.py and forest_recheck.json.')
event('prop:wd25-compress','WD25-compress','independent re-proof','Same-model argument on the rational and primitive planes, before reading the proposed proof. The subsequent sharper length bound was checked after comparison. See records/compress26/BEFORE.md and LATTICE.md.')
event('ex:wd25-saturated','WD25-saturated','independent re-proof','The submitted pair at m=1 and all m at least zero, including m=0. Computations include erasures and diagonal controls. See records/saturated26/BEFORE.md and results.json.')
assert len(set(x['row_id'] for x in inv))==len(inv)
print(len(tiers),len(integr),len(lit),len(events))
s=B/'code/build_statement_status.py';v=s.read_text();marker='\n"""\n\ndef read(path):';assert marker in v
updates[s]=v.replace(marker,'\n'+'\n'.join(status)+marker,1)
updates[B/'TOME_references.bib']=sb
t=B/'TOME.tex'
mk=r'\input{chapters/ordered_gaps}'
edit(t,mk,mk+'\n'+'\n'.join(parts))
mk=r'\noindent\textit{Ordinary base change.}'
edit(t,mk,'\n\n'.join(sections)+'\n\n'+mk)
edit(B/'code/relations_links.py','len(res)==359','len(res)==376')
assert all(set(row)==set(lst[0]) for lst in [inv,prov,tiers,events,integr,flags] for row in lst)
V.mkdir(exist_ok=True)
save(B/'LITERATURE.tsv',lit)
save(B/'INTEGRATION_LINKS.tsv',sorted(integr,key=lambda x:int(x['row'])))
for p,a in updates.items():p.write_text(a)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv','READING_FLAGS.tsv'],[inv,prov,tiers,events,flags]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n'.join(finds))
for nm,V,docs,labels,admitted,hist,nt in receipts:
 js(V/'statements.json',docs)
 js(V/'retained_checks.json',hist)
 js(V/(nm.upper()+'_RECEIPT.json'),dict(at=NOW,who=WHO,numbered=nt,labels=labels,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256={str(p.relative_to(B)):sha(p) for p in updates}))

