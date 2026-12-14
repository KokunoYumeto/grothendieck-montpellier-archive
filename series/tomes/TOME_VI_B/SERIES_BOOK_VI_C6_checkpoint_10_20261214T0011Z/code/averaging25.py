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










import runpy
F=B/'records/independent_averaging23'; G=B/'records/independent_averages_blind24';V=B/'records/averaging24';V.mkdir(exist_ok=True)
a=F/'averaging.tex';ks=a.read_text()
assert sha(a)=='d63505a7a850c513331ed1a7c0beb1beaff59c4f673837b9d21884b047c93791'
assert sha(G/'BEFORE.md') in (G/'BEFORE.sha256').read_text()
ins=[x.strip() for x in re.split(r'\n\s*\n(?=% )',(G/'ALTERNATIVES.tex').read_text()) if x.strip()]
assert len(ins)==6
ins=['\n'.join(l for l in x.splitlines() if not l.startswith('%')) for x in ins]
def addafter(lab,block):
 global ks
 a=ks.index(r'\end{proof}',ks.index(r'\label{'+lab+'}'))+len(r'\end{proof}')
 ks=ks[:a]+'\n\n'+block+ks[a:]
addafter('thm:avg23-convex',ins[0])
ks=ks.replace('rational complex. This description','rational complex. '+ins[1]+'\nThis description')
addafter('thm:avg23-finite-cocycles',ins[2])
addafter('thm:avg23-counterexample',ins[3])
addafter('thm:avg23-totality-finite-closure',ins[4])
addafter('prop:avg23-rational-primitive-criterion',ins[5])
ks=ks.replace('MasAvg23','MaszczykCRT').replace('PDF p.~85','linked scan p.~85')
bib='\n'.join(x for x in re.split(r'(?m)(?=^@)',(F/'addition.bib').read_text()) if not re.match(r'@\w+\{MasAvg23,',x)).strip()
sb=(B/'TOME_references.bib').read_text()
keys=set(re.findall(r'@\w+\{([^,]+),',sb))
nkeys=set(re.findall(r'@\w+\{([^,]+),',bib))
assert not (keys&nkeys)

related=rows(F/'receipt_all.tsv')
idx={x['eid']:x for x in rows(I/'ENTRIES_TOME.tsv')}
lib={x['eid']:x for x in rows(I/'LIBRARY.tsv')}
si={i:json.loads(l) for i,l in enumerate((I/'STACKS_INTEGRATION.jsonl').read_text().splitlines(),1)}
matches={x['eid']:x for x in rows(F/'matches.tsv')}
ss={x['label']:x for x in rows(F/'receipt.tsv')}
assert len(ss)==len(matches)==32
ss['prop:avg23-prime-profile']=related[-1]
rx=r'\\begin\{(lemma|theorem|proposition|corollary|counterexample|remark)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}\s*(.*?)\\end\{\1\}'
ps=list(re.finditer(rx,ks,re.S))
print(len(ins),len(ps),len(nkeys),set(ss)-set(m[3] for m in ps),len(ks))
assert len(ps)==33
for j,m in enumerate(ps):
 x=ss[m[3]]
 span=ks[m.end():ps[j+1].start() if j+1<len(ps) else len(ks)]
 libtags=re.findall(r'\\resultslibrary\{([^}]+)\}\{([^}]+)\}',span)
 its=re.findall(r'\\integratedlabel\{([^}]+)\}',span)
 if x['library_number']:
  assert libtags==[(x['library_number'],x['library_url'].split('results-library/')[-1].replace('#',r'\#'))],(libtags,x['library_url'])
 if x['eid'] in matches and matches[x['eid']]['integration_id']:
  i=int(matches[x['eid']]['integration_line']);r=si[i]
  assert its==[r['id']] and r['id']==matches[x['eid']]['integration_id'] and r['eid'] in ('',x['eid']) and r['action']=='keep',(i,its)


SUP=B/'records/independent_average_supplement25';srec='records/independent_average_supplement25/'
assert sha(SUP/'FRESH.md')=='8e40c7795d665de9af1efda8ef39fe6d242870c9f8a3c68078b11c95e1b7d073'
assert sha(SUP/'TRIANGLE_BOUNDS.md')=='030d03da6c37507fc8ed502a1e3c86a0e833cf9d4c893f3ac5ce41100cf6b313'
supset=['arithmetic-pairs','perfect-marginals','primitive-weights','triangle','rational-primitive-criterion','field-profile','prime-profile','moduleinjectivization']
for suf in supset:
 label,=[l for l in ss if l.endswith('avg23-'+suf)]
 v=(SUP/(suf+'.tex')).read_text().strip()
 if suf=='triangle':
  v=v.replace('Sum over vertices and subtract','Sum over internal vertices and subtract').replace('one selected term.','one selected triple \\(T(i,j)\\).')
  v=v+'\n\n'+(SUP/'triangle-bounds.tex').read_text().strip()
 v=v.replace('fiber','fibre')
 addafter(label,v)
tri='prop:s25-triangle-bounds'
ss[tri]=dict(eid='E:FREX:C.14',origin='Quantitative extension of the triangle construction. No priority determination.',source='This volume, following the three-edge computation',statement_at='Proposition 1.259',reason='An incidence minor gives the necessary lower bound and an addition chain realizes the upper estimate.',comparison='The original construction has linear support. See records/averaging24/ROOT_TRIANGLE_BEFORE.md and COMPARISON.md for the sources compared.',AI_source=BASE+'root, supplement25, 10 December 2026, independently derived support estimates. The initial tree construction and the asymptotic upper bound are due to supplement25.',human_bibliography='Direct argument from the incidence matrix, using prop:avg23-triangle for context.')

ks=ks.replace(r'''stays a positive distance from zero in the sum of the
\(\ell^1(\Omega_P)\) spaces, separation gives bounded functions
\(f_i\) for which''',r'''stays at distance at least \(\delta>0\) from zero in the sum of the
\(\ell^1(\Omega_P)\) spaces, apply finite-dimensional separation
as above to any finite list of these vectors on their joint
support. The separating functions, bounded by one, give a lower
bound of \(\delta/2\) on that list. Compactness of the product
of all the intervals \([-1,1]\) gives a single family of functions
\(f_i\) for which''')
assert 'a single family of functions' in ks
ks=ks.replace('Coboundaries in the compact dual complex','For the finite field, coboundaries in the compact dual complex')
assert 'For the finite field, coboundaries' in ks
ks=ks.replace('On an ordered triangle of cocycle value',r'For every prime \(p\), on an ordered triangle of cocycle value')
ps=list(re.finditer(rx,ks,re.S))
docs={n:dict(n=n,label=m[3],env=m[1],title=m[2],statement=m[4].strip(),eid=ss[m[3]]['eid']) for n,m in enumerate(ps,244)}
assert len(docs)==34 and all(d['label'] in ss for d in docs.values())
P=B/'chapters/open_supports.tex'
fixed=runpy.run_path(str(F/'adjust.py'))['edit'](P.read_text())
assert fixed!=P.read_text()
aims=r"""The colimit over embeddings is the quotient of the directed colimit over inclusions by the smooth action, over any unital coefficient ring.
Dense subgroups give the same coinvariants. Dense directed unions of compact subgroups give exact coinvariants when the orders of their finite continuous quotients are units.
Exactness over every prime field precludes a proper finite-index inclusion between open subgroups. Integral exactness or quasi-filteredness forces rigidity of all finite strong stages.
For a discrete group and a nonzero unital ring the criterion is local finiteness with invertible finite subgroup orders, also for noncommutative coefficients.
For strong embeddings, amenability is equivalent both to simultaneous approximation of finitely many marginals by probabilities and to existence of compatible points in compact convex diagrams.
The compact Hausdorff test for rigid ages combines the known Ramsey correspondence with the compact pattern criterion.
A normalized invariant weight on clopen sets gives a natural section on smooth coinvariants for a co-precompact subgroup. Over a field exactness for the ambient group supplies the weight.
For an amenable group in the presentation, metrizability of the universal minimal flow suffices for rational exactness.
If amenability holds and rational exactness fails, the image of one difference map has a sequence of quotient norm one tending to zero in the ambient norm.
Character duality identifies the derived limits of the dual diagram with the duals of derived colimits.
Vanishing of the first derived limit on profinite abelian diagrams is equivalent to exactness over every prime field and to vanishing in all positive degrees on the same inverse diagrams.
With common successors a modular mass-one equalizer of two arrows lifts rationally at that target. Solutions at all primes together imply an integral solution.
Given finitely many quotients of an abelian group, if multiplication by \(p\) is bijective on the group and each quotient, pairwise compatible residues in their \(\mathbb F_p\)-algebras lift simultaneously.
Unique divisibility by \(p\) in the group of labels gives compatible primitive weights over \(\mathbb F_p\).
On a rational triangle of value one, \(2p-1\) primitives suffice for integral weights whose three marginals reduce to the unit mass at zero modulo \(p\).
For labels in \(\mathbb Q\), a mass-one equalizer for a fixed family exists over the integers precisely when it exists over the rationals, or equivalently when one target primitive restricts equally.
For a finite nonzero group of cocycle labels, exactness is equivalent to invertibility of its order, although the limit group has no proper finite indices between open subgroups.
For ordered cocycles with countable abelian labels, exactness over \(\mathbb F_p\) is equivalent to unique divisibility by \(p\). Over \(\mathbb Q\) the criterion is torsion and over \(\mathbb Z\) it is triviality of the label group.
Exactness over a commutative ring is detected at the prime fields in the image of its spectrum. Every subset of \(\operatorname{Spec}\mathbb Z\) occurs as the exactness locus of a countable connected category with finite hom-sets.
Nonzero countable rational vector labels give quasi-filtered categories satisfying every profinite test of Theorem~\ref{thm:avg23-profinite} while failing rational exactness and totality.
All countable abelian groups of cocycle labels give amenable limit groups. For nonzero rational vector labels these groups have no extremely amenable co-precompact subgroup.
The integer translation example is amenable and fails exactness over every nonzero ring as well as quasi-filteredness and both stabilizer conditions.
Replacing each integer by an ordered dense fibre restores functorial disjoint amalgamation over nonempty bases while preserving the translation obstruction.
A rotation of \(m\) distinct classes in an ordered equivalence relation obstructs exactness whenever \(m\) is a nonunit.
Equivalence relations with an independent linear order give rational exactness and amenability and fail quasi-filteredness and totality.
Finite graphs with induced embeddings give rational exactness and intersection generation. Exactness fails integrally and in every positive prime characteristic.
Ten strong presentations distinguish the tests by stabilizers, averaging, exactness and totality. None is filtered.
On a total category, quotienting a module diagram by the elements eventually killed makes all transitions injective and preserves all derived colimits.
In a nonempty connected category with span completion, totality passes in both directions between the category and any full subcategory receiving a map from each object.
A continuous dense homomorphism transfers totality when the target presentation has least finite strong closures.
Totality is an invariant of the topological group, even without closure of the finite strong stages under intersections.
Totality passes to continuous dense images admitting a presentation and excludes nonzero cocycle labels.
Totality and exactness over any fixed ring pass to open subgroups and their continuous dense images with a presentation.""".splitlines()
aims.insert(15,r'The least support of a signed integral witness on a triangle grows logarithmically with the prime \(p\). It lies between \(1+\lceil3\log_3 p\rceil\) and \(5\lfloor\log_2 p\rfloor\).')
assert len(aims)==34

inv,prov,tiers,events,integr,lit=[rows(B/name) for name in ['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv','INTEGRATION_LINKS.tsv','LITERATURE.tsv']]
assert (len(inv),len(tiers),len(integr))==(5321,592,259)
ic={x['source_id']:x for x in inv if x['source'] in ['index','idea']}
def event(label,eid,t,why,who=WHO,at=NOW):
 events.append(dict(statement_id=label,date=at,who=who,type=t,outcome=why,original_statement_id=eid))
rec='records/averaging24/COMPARISON.md';anchor='records/independent_averaging23/';alt='records/independent_averages_blind24/'
notes=[];leads=[];status=[];admitted={};hist={}
labels={n:d['label'] for n,d in docs.items()}
num={v:k for k,v in labels.items()};assert len(num)==34
place='Chapter 1, Section 1.25'
L={x['key']:x for x in rows(F/'literature.tsv')}
lr={x['key']:x for x in lit}
for x in rows(F/'literature.tsv'):
 k=x['key'];assert k in nkeys|keys and x['state'].startswith('verified')
 if k not in lr:
  lr[k]={z:'' for z in lit[0]};lr[k].update(key=k,access_tier='a',source='TOME_references.bib');lit.append(lr[k])
 y=lr[k]
 if anchor+'literature.tsv' not in y['reading_record']:y['reading_record']=(y['reading_record']+'; '+anchor+'literature.tsv').strip('; ')
 if x['locator'] not in y['scope']:y['scope']=(y['scope']+' '+x['locator']+' '+x['comparison']).strip()
assert len(lit)==194
blind={l.split('|')[1].strip():l.split('|')[3].strip() for l in (G/'COMPARISON.md').read_text().splitlines() if l.startswith('| ') and 'Label suffix' not in l}
assert len(blind)==11

contributors=BASE+'averaging23, averaging_recover24, root'
for n,d in docs.items():
 lab=labels[n];x=ss[lab];aim=aims[n-244];e=x['eid'];title=d['title'];short=lab.split('avg23-')[-1]
 origin={247:'r',248:'r',249:'k',253:'k'}.get(n,'o');st='known, cited' if origin=='k' else 'proved'
 what=d['env'].capitalize()+' 1.'+str(n)+' ['+lab+']'
 sourceset=[k for k in L if k in x['human_bibliography']]
 if n in (244,248,250,251,252,261,265,268,269,270,271,277) and 'ExactAmenFx22' not in sourceset:sourceset.append('ExactAmenFx22')
 if n in (256,257):sourceset=list(dict.fromkeys(sourceset+['BKAvg23','MaszczykCRT']))
 if n in (261,262):sourceset=list(dict.fromkeys(sourceset+['Hatcher2002','Stacks019G','Stacks019C','Stacks08P1','Hovey1999']))
 if n in (273,274):sourceset=list(dict.fromkeys(sourceset+['Quillen1973','Hatcher2002']))
 if n==263:sourceset=list(dict.fromkeys(sourceset+['Stacks00BN','Stacks00E3','Stacks00DB','GrothendieckPredimension23']))
 loci=x['human_bibliography']+' '+x['comparison']
 credit=x['origin']+' '+x['AI_source']+' '+x['source']+' '+x['statement_at']+' '+loci
 audit=contributors+' '+NOW+' targeted proof check. '+anchor+'receipt_all.tsv, '+e+'. '+x['AI_source']+' '+rec
 if short in supset:
  event(lab,e,'independent re-proof','Same-model separate derivation, '+srec+'FRESH.md, before comparison. The post-comparison alternatives have separate dates in the same directory.',BASE+'supplement25','2026-12-10')
  audit+=' '+srec+'FRESH.md and '+srec+'COMPARISON.md.'
 if lab==tri:
  event(lab,e,'independent re-proof','Independent derivations of the logarithmic order and explicit bounds by root and supplement25, both aware of the initial tree construction. The asymptotic estimate uses the latter derivation alone. See ROOT_TRIANGLE_BEFORE.md and TRIANGLE_BOUNDS.md.',BASE+'supplement25 and root','2026-12-10')
  event(lab,e,'computation or formal certificate','Exact three-marginal controls on 303 primes, 46 independent subdeterminants, and the 171 tests of the other program. Both sets include failing controls. See triangle_support.py and '+srec+'code/check_bounds.py.',BASE+'supplement25 and root')
 if short in blind:
  event(lab,e,'independent re-proof',blind[short]+' Limits and corrections at '+alt+'COMPARISON.md. Same-model reconstruction, no human review.',BASE+'averages_blind24','2026-12-10')
  audit+=' Same-model independent re-proof, '+alt+'BEFORE.md and COMPARISON.md.'
 inv.append(dict(row_id='B-PRINTED-AVG23-'+str(n),source='printed statement',source_id=lab,kind=d['env'],statement=d['statement'],place=place,printed_label=lab,status=st,checks=audit,credited_to=credit,reason=aim,processing_state='mathematics admitted; production tracked separately',source_title=title,printed_components=lab))
 prov.append(dict(statement=what,role='rests_on' if origin=='k' else 'extends' if origin=='r' else 'uses',names='; '.join(L[k]['work'] for k in sourceset) or x['AI_source'],sources='; '.join(sourceset) or x['source'],locators=loci,new_and_whose=aim+' '+x['origin']+' '+x['AI_source'],read=anchor+'literature.tsv, '+anchor+'receipt_all.tsv by '+e+', '+rec,checked_by=contributors,checked_at=NOW))
 tiers.append(dict(printed_label=lab,tier='a' if origin=='k' else 'd',scope=title,human_inputs_access='a: '+x['human_bibliography']+' See '+anchor+'literature.tsv',basis=x['origin']+' '+aim,search_record=rec+' and '+anchor+'receipt_all.tsv by '+e))
 event(lab,e,'used and rechecked in this run' if origin=='k' else 'targeted proof check',x['reason']+' '+x['comparison']+' '+anchor+'receipt_all.tsv. '+x['AI_source'],contributors)
 if n in (244,245,246,247,248,250,252,253,254,255,256,257,258,261,262,263,264,265,266,267,268,272,273,274):
  event(lab,e,'computation or formal certificate','Finite controls on '+title+'. Tests and limitations at '+anchor+'DECISIVE_STEPS.md and '+alt+'COMPARISON.md. See checks.json, recovery_controls.json, CONTROLS.txt with their programs. No general formalization.',BASE+'averaging23, averaging_recover24, averages_blind24')
 status.append(lab+'|'+origin+'|'+x['origin']+' '+aim)
 if origin!='k':
  notes.append('- '+what+' — proved. '+aim+' '+loci)
  leads.append(aim.rstrip('.')+r' (proved, \ref{'+lab+r'}, p.~\pageref{'+lab+'}).')
assert len(leads)==32

printed={x['source_id']:x for x in inv if x['source']=='printed statement'}
related_e={x['eid']:x for x in related}
org=rows(F/'original_events.tsv')
for x in related:
 e=x['eid'];u=x['row_id'];o=ic[e];lab=x['label'];assert o['row_id']==u and not o['status']
 pr=printed[lab];n=num[lab];st=pr['status']
 reason=x['reason']+' '+x['comparison']
 if e in matches and matches[e]['integration_id']:
  i=int(matches[e]['integration_line']);r=si[i];g=lib[e]
  assert g['library_number']==x['library_number'] and g['url']==x['library_url']
  integr.append(dict(row=i,source_id=e,integration_id=r['id'],result_number=g['library_number'],short_tag_in_library=g['as_tag'],printed_label=lab))
  assert r['id']==x['integration_id']
 if e in matches:
  assert (e in lib)==bool(x['library_number']),(e,x['library_number'])
 hist[e]={k:x[k] for k in ('earlier_checks','integration_check','source','statement_at','proof_at','github_blob','inherited_literature','AI_source','checker')}
 hist[e]['frex']=[y for y in org if y['eid']==e]
 aa={'E:FREX:C.14':[258,259],'VI-col-smooth':[244,273,274,275,276,277],'VI-col-cocycles':[256,257,258,260,261,262,263,264,265],'VI-col-profile':[263]}.get(e,[n])
 components=[labels[a] for a in aa]
 if e not in matches:event(lab,e,'targeted proof check',reason+' '+anchor+'extra.tsv',contributors)
 checks=pr['checks']+' See also '+anchor+'original_events.tsv by eid, records/averaging24/retained_checks.json by '+e+'. '+x['checker']
 cred=x['origin']+' '+x['source']+' '+x['statement_at']+' '+x['AI_source']+' '+x['human_bibliography']+' '+rec
 o.update(printed_label=lab,printed_components='; '.join(components),statement='\n'.join(printed[z]['statement'] for z in components),status=st,place=place,checks=checks,credited_to=cred,reason=reason,processing_state='mathematics admitted; production tracked separately')
 admitted[e]=dict(row=u,label=lab,status=st)
assert len(integr)==287 and len(admitted)==35
for y in org:
 e=y['eid'];lab=related_e[e]['label']
 event(lab,y['statement_id'],'historical: '+y['type'],y['outcome']+' ['+anchor+'original_events.tsv, '+e+', original check line '+y['original_check_line']+']',y['who']+' (historical FREX record mapped to TOME_VI_B)',y['date'])
s=B/'code/build_statement_status.py';v=s.read_text();marker='\n"""\n\ndef read(path):';assert marker in v
updates={s:v.replace(marker,'\n'+'\n'.join(status)+marker,1)}
def edit(p,a,b):
 t=updates.get(p) or p.read_text()
 assert t.count(a)==1,a
 updates[p]=t.replace(a,b,1)
t=B/'TOME.tex'



D=B/'chapters/smooth_averaging.tex';updates[D]=ks;updates[P]=fixed;updates[B/'TOME_references.bib']=sb.rstrip()+'\n\n'+bib+'\n'
mk=r'\input{chapters/uniform_embedding}'
edit(t,mk,mk+'\n'+r'\input{chapters/smooth_averaging}')
mk=r'\noindent\textit{Ordinary base change.}'
edit(t,mk,r'\noindent\textit{Smooth coinvariants and ordered cocycles.}'+'\n'+'\n\n'.join(leads)+'\n\n'+mk)
edit(B/'code/relations_links.py','len(res)==284','len(res)==312')
assert all(set(row)==set(lst[0]) for lst in [inv,prov,tiers,events,integr] for row in lst)
save(B/'LITERATURE.tsv',lit)
js(V/'statements.json',list(docs.values()))
js(V/'retained_checks.json',hist)
save(B/'INTEGRATION_LINKS.tsv',sorted(integr,key=lambda x:int(x['row'])))
for p,a in updates.items():p.write_text(a)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv'],[inv,prov,tiers,events]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## Smooth coinvariants and ordered cocycles — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(V/'AVERAGING_RECEIPT.json',dict(at=NOW,who=WHO,numbered=len(tiers),labels=labels,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256={str(p.relative_to(B)):sha(p) for p in updates}))
print(NOW,len(inv),len(tiers))


