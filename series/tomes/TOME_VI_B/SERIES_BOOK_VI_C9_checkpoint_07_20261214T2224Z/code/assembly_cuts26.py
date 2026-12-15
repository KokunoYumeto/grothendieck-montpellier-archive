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
aims=r"""Exactness of abelian colimits is equivalent to existence of compatible origins in every compact abelian torsor diagram. Character duality gives the corresponding field tests.
Finite vector torsors detect exactness over the prime field when all hom-sets are finite.
With infinite hom-sets even all the nonempty finite-set tests and completion of spans can miss a failure of the integral pair condition.
Under exactness at every prime, the augmentation ideal of attainable masses is zero or the whole of \(\mathbb Z\). Failure of rational exactness produces a torsion colimit \(\mathbb Q/\mathbb Z\).
A bound on the exponent of the saturation quotient permits rational lifting at primes not dividing that bound.
Three objects suffice for a triple with a mod-two affine equalizer and no rational one.
A diagram of finitely generated groups can give a full circle of obstructions to compact lifting when every profinite test passes.
On the sparse hypergraphs two potentials give a torsor of any prescribed class in any abelian coefficient group.
Two diagrams with identical objectwise dimensions can have first derived limits of different dimensions.
In a single strong target on 24 vertices a triple admits a mod-two witness and no rational one. A larger strong target has an integral witness.
Finite compositions of permutation covers preserve a fixed obstruction, giving total filtered colimits without exactness over any nonzero ring.
The ordinary exit category of a sphere with three specified point strata has three peripheral coset actions and classifying space of the homotopy type of the sphere.
The integer displacement of a peripheral section gives the second derived limit of a constant diagram by an explicit cocycle.
A coinduced coefficient at the open stratum, extended by zero, gives a circle in the first derived limit.
A weakly contractible nonempty Kan complex gives the morphism Ramsey property and exactness over every unital ring.
Nullhomotopy of a finite family of labels gives an integral affine equalizer, with a transfer criterion for arbitrary functors.
For filtered colimits of the categories attached to connected Kan complexes, weak contractibility, totality and integral exactness are equivalent.
Over an exact base the construction with Kan labels is exact precisely when all positive fibre homology classes and all based loops die after transport.
For cocycles of degree at least two, local vanishing of the coefficient diagram detects totality. Unique divisibility by \(p\) gives exactness over \(\mathbb F_p\).
For rational labels a degree change gives a finite vanishing range. In equal degrees the induced linear map transports the obstruction.
For filtered systems of rational vector labels in degrees at least two, rational acyclicity suffices for integral exactness.
In every degree at least two, three arrows can carry a nonzero rational obstruction.
The minimum support for two successive windows of length \(n\) is \(2n+1\) over every nonzero unital ring. The resulting ultraproducts fail exactness and totality.
For free monoids or groups over a total index, higher homology of the Grothendieck construction is the shifted derived colimit of abelianizations.
Over an integrally exact index the universal group detects the homotopy type of the construction.
The translation comma for arbitrary substitutions in free monoids is weakly contractible over a connected nonempty exact index.
The categories of ordered words give nonfiltered examples passing all free-monoid and free-group comparisons.
Bounded cut stabilizers inject into the abelianization and are locally cyclic. Their smooth permutation diagrams have zero positive derived colimits.
The finite meet and join construction gives a median pretree with weakly contractible nonempty fixed-point posets.
A nontrivial translation stabilizer is root-closed and equals both its normalizer and the centralizer of each of its nonidentity elements.
Bounded powers have a nonprincipal supremum given by one binary meet. Single meets or joins detect all nontrivial stabilizers up to translation.
Smooth simplicial orbits under a group with a total strong presentation preserve connected acyclicity and weak contractibility.
Central extensions of open subgroups by discrete kernels split uniquely and continuously. This identifies the full cut stabilizer.
A double complex for positive increments and cuts gives a two-row spectral sequence.
The kernel of the transgression to the sum of cut stabilizers computes the first derived colimit of abelianizations.
Passing to all smooth bounded cuts preserves the orbit homotopy type and the transgression.
Group completion and taking fixed points can fail to commute in both directions even with acyclic abelianizations.
A continuous affine action can fix a binary join without fixing any group vertex.
A periodic example with injective transitions gives a nonzero injective transgression.""".splitlines()
assert len(aims)==39
inv,prov,tiers,events,integr,lit=[rows(B/name) for name in ['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv','INTEGRATION_LINKS.tsv','LITERATURE.tsv']]
assert (len(inv),len(tiers),len(integr))==(5386,657,292)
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
spec=[('assembly','assembly24','kan_blind25',285,'kan_assembly','Compact torsors and Kan labels'),('cuts','cutgroups24','cut_blind25',308,'monoid_cuts','Words and cut stabilizers')]
for nm,w,b,first,chapter,head in spec:
 F=B/'records'/('independent_'+w);G=B/'records'/('independent_'+b);V=B/'records'/(nm+'25')
 anchor='records/independent_'+w+'/';alt='records/independent_'+b+'/';rec='records/'+nm+'25/COMPARISON.md'
 ks=(V/('working_'+nm+'.tex')).read_text()
 assert sha(G/'BEFORE.md') in (G/('BEFORE.sha256' if nm=='assembly' else 'FROZEN.sha256')).read_text()
 keys=set(re.findall(r'@\w+\{([^,]+),',sb))
 bib=(F/'addition.bib').read_text()
 if nm=='assembly':bib=bib[bib.index('@misc{ShiftKa24,'):]
 nkeys=set(re.findall(r'@\w+\{([^,]+),',bib))
 assert not (keys&nkeys),keys&nkeys
 nbib+=len(nkeys);sb=sb.rstrip()+'\n\n'+bib+'\n'
 related=rows(F/'receipt_all.tsv')
 matches={x['eid']:x for x in rows(F/'matches.tsv')}
 ss={x['label']:x for x in reversed(rows(F/'receipt.tsv'))}
 assert len(ss)==(22 if nm=='assembly' else 16)
 if nm=='assembly':
  tmp=dict(ss['thm:ka24-filtered-kan'])
  tmp.update(label='lem:ka24-transfer',eid='VI-col-assembly',library_url='',library_number='',origin='Auxiliary transfer argument extracted for the filtered Kan construction. The duplicate-vertex argument is an independent proof in this run.',human_bibliography='GoerssJardine22, Theorem I.11.4 p. 63. See the source lines of the filtered Kan proof and the transfer argument in independent_kan_blind25.',reason=aims[15],comparison='An auxiliary step in the source proof has been isolated and given a separate argument via duplicated degeneracy sections.')
  ss[tmp['label']]=tmp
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
  if x['library_number']:
   assert libtags==[(x['library_number'],x['library_url'].split('results-library/')[-1].replace('#',r'\#'))],(libtags,x['eid'])
  else:assert not libtags
  if x['eid'] in matches and matches[x['eid']]['integration_line']:
   i=int(matches[x['eid']]['integration_line']);r=si[i]
   assert r['id']==x['integration_id'] and its==[r['id']] and r['eid'] in ('',x['eid']) and r['action']=='keep',(r['id'],x['integration_id'],its)
  else:assert not its,(its,x['eid'])
 for t in rows(F/'READING_FLAGS.tsv'):
  if not any((u['page_file'],u['line'])==(t['page_file'],t['line']) for u in flags):flags.append(t)
 lr={x['key']:x for x in lit}
 L={}
 for x in rows(F/'literature.tsv'):
  k=x['key']
  if k.startswith('hexagon:'):continue
  assert k in keys|nkeys and x['state'].startswith('verified'),k
  L[k]=x
  if k not in lr:
   lr[k]={z:'' for z in lit[0]};lr[k].update(key=k,access_tier='a',source='TOME_references.bib');lit.append(lr[k])
  y=lr[k]
  if anchor+'literature.tsv' not in y['reading_record']:y['reading_record']=(y['reading_record']+'; '+anchor+'literature.tsv').strip('; ')
  if x['locator'] not in y['scope']:y['scope']=(y['scope']+' '+x['locator']+' '+x['comparison']).strip()
 notes=[];leads=[];admitted={};hist={}
 contributors=BASE+('kanassembly24' if nm=='assembly' else 'cutgroups24')+', root'
 blind=rows(G/'CHECK_EVENTS.tsv')
 for n,d in docs.items():
  lab=labels[n];x=ss[lab];aim=aims[n-285];e=x['eid'];title=d['title']
  place='Chapter 1, Section 1.'+('27' if n<299 else '28' if n<308 else '29')
  origin='r' if n in (288,289,292,306,307) else 'o'
  st='proved'
  what=d['env'].capitalize()+' 1.'+str(n)+' ['+lab+']'
  sourceset=[k for k in L if k in x['human_bibliography']]
  if n in (303,305):sourceset=list(dict.fromkeys(sourceset+['Hatcher2002']))
  loci=x['human_bibliography']+' '+x['comparison']
  if n in (303,305):loci+=' Hatcher2002 Corollary 3B.7 printed p. 276. See records/assembly25/KUNNETH.json.'
  credit=x['origin']+' '+x['AI_source']+' '+x['source']+' '+x['statement_at']+' '+loci
  audit=contributors+' '+NOW+' targeted proof check. '+anchor+'receipt_all.tsv, '+e+'. '+x['AI_source']+' '+rec
  eb=[u for u in blind if u['label']==lab]
  if d['env']=='theorem':assert eb,lab
  if eb:audit+=' Separate same-model worker, scope and exposure in '+alt+'CHECK_EVENTS.tsv and '+alt+'COMPARISON.md.'
  if n==300:audit+=' Secondary proof by vertex duplication in '+alt+'duplicate.tex, checked with the transfer in the filtered Kan proof.'
  for u in eb:
   kind=u.get('event',u.get('kind',''));details=' '.join(u[k] for k in ['steps','scope','status','result','experiment','adverse_control','evidence'] if u.get(k))
   event(lab,e,kind,details+' See '+alt+'CHECK_EVENTS.tsv.',BASE+b,u['utc'])
  inv.append(dict(row_id='B-PRINTED-'+nm.upper()+'26-'+str(n),source='printed statement',source_id=lab,kind=d['env'],statement=d['statement'],place=place,printed_label=lab,status=st,checks=audit,credited_to=credit,reason=aim,processing_state='mathematics admitted; production tracked separately',source_title=title,printed_components=lab))
  prov.append(dict(statement=what,role='extends' if origin=='r' else 'uses',names='; '.join(L[k]['work'] for k in sourceset) or x['AI_source'],sources='; '.join(sourceset) or x['source'],locators=loci,new_and_whose=aim+' '+x['origin']+' '+x['AI_source'],read=anchor+'literature.tsv, '+anchor+'receipt_all.tsv by '+e+', '+rec,checked_by=contributors,checked_at=NOW))
  tiers.append(dict(printed_label=lab,tier='d',scope=title,human_inputs_access='a: '+x['human_bibliography']+' See '+anchor+'literature.tsv',basis=x['origin']+' '+aim,search_record=rec+' and '+anchor+'receipt_all.tsv by '+e))
  event(lab,e,'targeted proof check',x['reason']+' '+x['comparison']+' '+anchor+'receipt_all.tsv. '+x['AI_source'],contributors)
  status.append(lab+'|'+origin+'|'+x['origin']+' '+aim)
  notes.append('- '+what+' — proved. '+aim+' '+loci)
  leads.append(aim.rstrip('.')+r' (proved, \ref{'+lab+r'}, p.~\pageref{'+lab+'}).')
 printed={x['source_id']:x for x in inv if x['source']=='printed statement'}
 related_e={x['eid']:x for x in related}
 org=rows(F/'original_events.tsv')
 for x in related:
  e=x['eid'];u=x['row_id'];o=ic[e];lab=x['label'];assert o['row_id']==u and not o['status'],(e,u,o['row_id'])
  if e=='VI-col-assembly':lab=labels[301]
  pr=printed[lab];n=num[lab];st=('proved for the cut sequence under a total strong presentation and a smooth locally free monoid, with the unrestricted word and cosieve questions recorded separately' if e=='VI-col-cuts' else x['status']);place=pr['place']
  reason=x['reason']+' '+x['comparison']
  if e in matches and matches[e]['integration_id']:
   i=int(matches[e]['integration_line']);r=si[i];g=lib[e]
   assert g['library_number']==x['library_number'] and g['url']==x['library_url']
   integr.append(dict(row=i,source_id=e,integration_id=r['id'],result_number=g['library_number'],short_tag_in_library=g['as_tag'],printed_label=lab))
   assert r['id']==x['integration_id']
  if e in matches:assert (e in lib)==bool(x['library_number']),(e,x['library_number'])
  hist[e]={k:x[k] for k in ('earlier_checks','integration_check','source','statement_at','proof_at','github_blob','inherited_literature','AI_source','checker')}
  hist[e]['source_events']=[y for y in org if y['eid']==e]
  aa={'VI-col-assembly':list(range(299,308)),'VI-col-cuts':list(range(312,324))}.get(e,[n])
  components=[labels[a] for a in aa]
  if e=='VI-col-assembly':components=['thm:tn21-realization','prop:fb23-projection']+components
  if e not in matches:event(lab,e,'targeted proof check',reason+' '+anchor+'extra.tsv',contributors)
  checks=pr['checks']+' See also '+anchor+'original_events.tsv by eid, records/'+nm+'25/retained_checks.json by '+e+'. '+x['checker']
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
assert len(integr)==320 and len(tiers)==696 and len(inv)==5425 and len(lit)==212 and nbib==7
assert len(set(x['row_id'] for x in inv))==len(inv)
print(len(tiers),len(integr),len(lit),len(events))
s=B/'code/build_statement_status.py';v=s.read_text();marker='\n"""\n\ndef read(path):';assert marker in v
updates[s]=v.replace(marker,'\n'+'\n'.join(status)+marker,1)
updates[B/'TOME_references.bib']=sb
t=B/'TOME.tex'
mk=r'\input{chapters/towers}'
edit(t,mk,mk+'\n'+'\n'.join(parts))
mk=r'\noindent\textit{Ordinary base change.}'
edit(t,mk,'\n\n'.join(sections)+'\n\n'+mk)
edit(B/'code/relations_links.py','len(res)==318','len(res)==349')
assert all(set(row)==set(lst[0]) for lst in [inv,prov,tiers,events,integr,flags] for row in lst)
save(B/'LITERATURE.tsv',lit)
save(B/'INTEGRATION_LINKS.tsv',sorted(integr,key=lambda x:int(x['row'])))
for p,a in updates.items():p.write_text(a)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv','READING_FLAGS.tsv'],[inv,prov,tiers,events,flags]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n'.join(finds))
for nm,V,docs,labels,admitted,hist,nt in receipts:
 js(V/'statements.json',docs)
 js(V/'retained_checks.json',hist)
 js(V/(nm.upper()+'_RECEIPT.json'),dict(at=NOW,who=WHO,numbered=nt,labels=labels,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256={str(p.relative_to(B)):sha(p) for p in updates}))
print(NOW,len(inv),len(tiers))

