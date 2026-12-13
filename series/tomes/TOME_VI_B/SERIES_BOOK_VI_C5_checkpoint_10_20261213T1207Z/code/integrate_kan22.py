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






V=B/'records/kan22';F=B/'records/independent_total_n21';C=B/'records/independent_cocycle22';K=H/'exact_match18/tmp'
E={x['eid']:x for x in rows(F/'mapping.tsv')}
idx={x['eid']:x for x in rows(I/'ENTRIES_TOME.tsv') if x['eid'] in E}
lib={x['eid']:x for x in rows(I/'LIBRARY.tsv')}
a=(F/'book_fragment.tex').read_text();t=(C/'supplement.tex').read_text()

inv,prov,tiers,events,integr=[rows(B/name) for name in ['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv','INTEGRATION_LINKS.tsv']]
assert (len(inv),len(tiers),len(integr))==(5134,436,143)
ic={x['source_id']:x for x in inv if x['source']=='index'}
def event(label,eid,t,why,who=WHO,at=NOW):
 events.append(dict(statement_id=label,date=at,who=who,type=t,outcome=why,original_statement_id=eid))
old={x['id']:x for x in map(json.loads,(I/'LIBRARY_UNITS.jsonl').open()) if x['id'] in E}

rec='records/kan22/COMPARISON.md';anchor='records/independent_total_n21/'
notes=[];leads={1:[]};status=[];admitted={};hist={}
def source(e):
 k=old.get(e,idx[e])
 return e+' '+(' '.join(str(k.get(x,'')) for x in ['date','model','run']) if e in old else k['source'])
docs=json.loads((V/'statements.json').read_text())
body=(V/'action_tower.tex').read_text()
assert (V/'COMPARISON.md').is_file()
rl='records/independent_cocycle22/'
labels={d['n']:d['label'] for d in docs};assert len(labels)==20
byn={d['n']:d for d in docs}
num={v:k for k,v in labels.items()}
place='Chapter 1, Section 1.13, Totally aspherical sieves need not compose at finite levels'
scope={int(n):(credit,text) for n,credit,text in [x.split('|') for x in r"""88|Q|The barycentre comparison identifies the nerve of all labelled injections, including degenerate simplices, with the given homotopy type.
89|H|Compatible extensions on faces through a nonempty base give a natural amalgam and contract each nonempty cosieve under a labelled simplex.
90|QX|Two under-comma comparisons allow us to identify labels that become equal after extension without changing the weak homotopy type.
91|H|Equality of transported labels forces equality of their ordered supports. Simple connectivity covers the case of a one-vertex input.
92|H|Two intermediate copies suffice to vary all positions outside a support, including the case of empty support.
93|QH|For an injective action on labelled simplices of a simply connected Kan complex, a component is a cosieve under its support or a cosieve of the base.
94|HQCY|Every connected homotopy type has a category of labelled simplices whose action components are weakly contractible or connected covers, and every connected cover occurs.
95|HJ|An extension of a primitive extends the given cocycle. The resulting simplicial model has just the prescribed positive homotopy group.
96|HJX|Signed flags give an integral generator of order two. A last-vertex cocycle detects it and a specified chain bounds its double.
97|S|A suspension test on action components characterizes totality for any fundamental localizer, without an accessibility assumption.
98|HQX|For ordered cocycles in degree at least two, a component of any action is weakly contractible or projects by a weak equivalence to the base.
99|A|Inheritance under passage to action components and an initial cone relate totality through degree n to the action test one degree lower.
100|S|For a fixed fundamental localizer, composition of total sieves is equivalent to stability of totality under nonempty full cosieves.
101|A|At a fixed finite degree at least two, the composition question is equivalent to equality of adjacent action tests.
102|AH|Two total sieves can fail to compose at every prescribed finite level above one, on countable categories with finite hom-sets.
103|AH|The alternating inclusions between totality and connectivity of action components are all strict, and their intersection is weak totality.
104|QX|Simple connectivity of all action components is equivalent to the quasi-filtered condition. The signed length of a circulation controls each loop.
105|AH|Connected covers and suspension determine the exact intermediate tests, without a cardinality restriction on the witnessing abelian groups.
106|AS|Intersecting a truncated homotopy test with truncated rational homology gives a strict intermediate suspension test at each adjacent pair.
107|EXG|In the countable ordered cocycle limit, finite pointwise stabilizers generate the stabilizer of the intersection and exhaust all open subgroups.""".splitlines()]}


refs={'X':('GPT-6 Astra (OpenAI), ChatGPT Pro mode; Claude Fable 5.2 (Anthropic), effort max','ExactTotal2026','Hexagon 2611.01026v1, Proposition 3.2 p. 7 and Theorem 4.10 p. 13, §§3–4, credit §7.'),
'Q':('Daniel Quillen','Quillen1973','Theorem A, Section 1, pp. 93 and 95–96, under-comma.'),
'E':('David M. Evans, Jan Hubička, Jaroslav Nešetřil','EvansHubickaNesetrilSparseGraphs2019','Theorem 2.6, preprint p. 8: existence and homogeneity for strong classes.'),
'D':('Jiří Adámek, Václav Koubek, Jan Reiterman','AKR1981Action','B.5 equations (5)–(7), pp. 377–378; B.6 equations (9)–(11), pp. 379–380.'),
'Y':('The Stacks Project Authors','StacksYoneda','Categories, Lemma 4.3.5, Tag 001P; representability by evaluation.')}

refs.update({
 'A':('Allen Hatcher','Hatcher2002','Van Kampen, Theorem 1.20 p. 43; Hurewicz, Theorem 4.32 pp. 366–367; coverings, Theorem 1.38 p. 67.'),
 'H':('Mark Hovey; Allen Hatcher','Hovey1999; Hatcher2002','Hovey, Theorem 3.3.1 p. 81, Definition 3.4.4 and Lemma 3.4.5 p. 85, Proposition 3.6.3 p. 97, Theorems 3.6.5 and 3.6.7 p. 98. Hatcher, Proposition 1.33 p. 61 and Theorem 1.38 p. 67, Proposition A.1 p. 520.'),
 'S':('Wojciech Chachólski and Jérôme Scherer','ChacholskiScherer2001','Theorem 26.8 and Corollary 26.9, pp. 59–63. Homotopy colimit and Grothendieck construction.'),
 'J':('Paul G. Goerss and John F. Jardine','GoerssJardine22','Corollary III.2.7, p. 153; homotopy via the normalized complex.'),
 'C':('Tim Campion and Jinhe Ye','CampionYeAEC22; CampionYeCyclic22','Theorem 3.6 and Corollary 3.7, pp. 6–7; cyclic orders Corollaries 1.13, 1.14, 2.8, pp. 4–5. Comparison, not a source of all-action control.'),
 'G':('David M. Evans, Jan Hubička, Matěj Konečný and Jaroslav Nešetřil','EvansTwoGraphs22','Corollary 7.2, p. 11. Comparison with the Ramsey obstruction only.')})
refs['X']=(refs['X'][0],refs['X'][1],'Hexagon 2611.01026v1, Proposition 3.2, pp. 7–8 and §5, pp. 14–17, in particular Lemmas 5.5–5.6, Proposition 5.7 and Lemmas 5.8–5.9; authorship and checks §7.')
for n,d in byn.items():
 lab=labels[n];sourceset,aim=scope[n];ids=[e for e,x in E.items() if lab in x['root_labels'].split()];title=d['title'];statuskey='o'
 names,sources,loci=['; '.join(v) for v in zip(*(refs[k] for k in sourceset))]
 who=BASE+'total_n21: frozen derivation 17:28:51 UTC. Overlap of the two homogeneous proofs and independently frozen methods: '+rl+'README.md and '+rec+'. '
 what=d['env'].capitalize()+' 1.'+str(n)+' ['+lab+']'
 inv.append(dict(row_id='B-PRINTED-KAN22-'+str(n),source='printed statement',source_id=lab,kind=d['env'],statement=d['statement'],place=place,printed_label=lab,status='proved',checks=WHO+' '+NOW+' targeted proof check. '+aim+' '+who+rec,credited_to='ours; inherited work and exact dependencies: '+names+'; comparison: '+rec,reason=aim,processing_state='mathematics admitted; production tracked separately',source_title=title,printed_components=lab))
 prov.append(dict(statement=what,role='uses',names=names,sources=sources,locators=loci,new_and_whose=aim+' '+who+' '+', '.join(map(source,ids))+'. See the source distinctions in '+rec,read=rec+'; '+rl+'audit_sources.tsv; records/kan22/matched.tsv. Only the stated human inputs are used.',checked_by=WHO,checked_at=NOW))
 tiers.append(dict(printed_label=lab,tier='d',scope=title,human_inputs_access='a: '+rec,basis=aim,search_record=rec))
 event(lab,';'.join(ids) or lab,'targeted proof check',aim+' '+rec)
 status.append(lab+'|'+statuskey+'|'+aim)
 notes.append('- '+what+' — proved. '+aim+' '+loci)
 leads[1].append(aim.rstrip('.')+r' (proved, \ref{'+lab+r'}, p.~\pageref{'+lab+'}).')


ag={i:json.loads(l) for i,l in enumerate((I/'STACKS_INTEGRATION.jsonl').read_text().splitlines(),1)}
events.extend(rows(C/'events.tsv'))
recon={x['eid']:x for x in rows(C/'comparison.tsv')}
for e,x in E.items():
 original=ic[e];u=x['inventory_id'];assert original['row_id']==u
 if x['status']=='control':
  assert original['status']=='proved';continue
 ns=[num[l] for l in x['root_labels'].split()]
 if u=='B-00352':ns.append(106)
 if u=='B-00354':ns.append(103)
 lab=labels[ns[0]]
 if u=='B-04513':
  original['printed_components']+='; '+ '; '.join(labels[n] for n in ns)
  original['statement']+='\n'+byn[102]['statement']
  original['reason']+=' The total truncated composition part is now refuted by Theorem 1.102, preserving the finite result of Proposition 1.100. The separate C048 comparison is in progress.'
  original['checks']+=' '+NOW+' '+WHO+' checked 1.102, 1.100. See '+rec+'.'
  original['processing_state']='partial; fixed truncations now solved; C048 and cross-references under review'
  continue
 assert not original['status']
 st='proved'
 statement='\n'.join(byn[n]['statement'] for n in ns)
 reason=x['individual_argument']+' '+x['comparison']
 if e in recon:reason+=' '+recon[e]['decision']
 if e in old:hist[e]=dict(source=source(e),checks=old[e]['checks'],clean=old[e]['clean'])
 if x['integration_line']:
  b=ag[int(x['integration_line'])]
  assert e==b['eid'] and b['id']==x['integration_id'] and lib[e]['library_number']==x['library_number']
  integr.append(dict(row=x['integration_line'],source_id=e,integration_id=b['id'],result_number=x['library_number'],short_tag_in_library=x['as_tag'],printed_label=lab))
  hist.setdefault(e,{})['assigned_check']=b['check']


 method=x['ai_check']+' '+reason
 note=WHO+' '+NOW+' targeted original proof comparison. '+rec+' and records/kan22/matched.tsv (A.1 to A.14), '+anchor+'mapping.tsv (original exposure limits; archive comparison now extends this), '+rl+'comparison.tsv (A.1 to A.9). '+method+' Source: '+x['statement_at']+' / '+x['proof_at']+'. '+source(e)+'.'
 if e in hist:note+=' Prior events and limits: records/kan22/retained_checks.json, key '+e+'.'
 if u=='B-00343':
  reason+=' The theorem is the proved counterexample; the class-closure assertion it negates is false as stated. The earlier label Refuted refers to that positive assertion.'
  event(lab,e,'refuted','The counterexample in 1.102 disproves universal composition at finite n at least two. Proposition 1.100 is the finite-category version.')
 event(lab,e,'targeted proof check',method,BASE+'total_n21')
 original.update(dict(printed_label=lab,statement=statement,place=place,status=st,printed_components='; '.join(labels[k] for k in ns),checks=note,credited_to=source(e)+'; '+x['human_method']+'; comparison '+rec,reason=reason,processing_state='mathematics admitted; production tracked separately'))
 admitted[e]=dict(row=u,label=lab,status=st)
assert len(integr)==144 and len(admitted)==14
for n,reason in [(94,'For a simply connected Kan complex use two intermediate copies and support reflection. Descent across a universal cover deals with all other connected complexes. The archived proof instead uses semilinear permutations and a countable exhaustion; now printed as well.'),(102,'Ordered injection category of cocycles and the initial-cone construction; nonzero nth class proves failure. Independent action proof for arbitrary Kan complexes, not a claim of independent discovery of the supplied example.')]:
 event(labels[n],';'.join(e for e,x in E.items() if labels[n] in x['root_labels']),'independent re-proof','Separate same-model derivation, frozen 17:28:51 UTC before comparison. '+reason+' '+anchor+'BEFORE_COMPARISON.sha256. See '+rec,BASE+'total_n21','2026-12-10T17:28:51+00:00')
for n,reason in [(91,'320 duplication tests'),(92,'3099 interpolation tests'),(96,'Signed flag equations in degrees 2 through 5')]:
 event(labels[n],labels[n],'computation or formal certificate',reason+'. '+anchor+'finite_controls.txt',BASE+'total_n21')

s=B/'code/build_statement_status.py';v=s.read_text();marker='\n"""\n\ndef read(path):';assert marker in v
updates={s:v.replace(marker,'\n'+'\n'.join(status)+marker,1)}
def edit(p,a,b):
 t=updates.get(p) or p.read_text()
 assert t.count(a)==1,a
 updates[p]=t.replace(a,b,1)
t=B/'TOME.tex'



D=B/'chapters/action_tower.tex';updates[D]=body
mk=r'\input{chapters/strong_order}'
edit(t,mk,mk+'\n'+r'\input{chapters/action_tower}')
mk=r'\noindent\textit{Ordinary base change.}'
edit(t,mk,r'\noindent\textit{Labelled simplices and total sieves.}'+'\n'+'\n\n'.join(leads[1])+'\n\n'+mk)
q=B/'TOME_references.bib';assert 'CampionYeAEC22' not in q.read_text()
updates[q]=q.read_text().rstrip()+'\n\n'+(C/'references.bib').read_text().strip()+'\n'
edit(B/'code/relations_links.py','len(res)==160','len(res)==161')
mk='whose inclusion becomes zero on colimits.'
edit(B/'chapters/excision.tex',mk,mk+r"""
At a finite truncation above degree one, total sieves compose
between finite categories but may fail to compose on countable
categories. Ordered cocycles realize the nonzero homology class
that obstructs composition.""")
mk=' simultaneous affine equalizer required by exactness.'
edit(B/'chapters/excision.tex',mk,mk+r"""
 For labelled simplices, the support permits one further case:
 a component can be a cover of the base. An initial cone on the
 cocycle category then separates two adjacent connectivity tests.""")
assert all(set(row)==set(lst[0]) for lst in [inv,prov,tiers,events,integr] for row in lst)
js(V/'statements.json',docs)
js(V/'retained_checks.json',hist)
save(B/'INTEGRATION_LINKS.tsv',sorted(integr,key=lambda x:int(x['row'])))
for p,a in updates.items():p.write_text(a)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv'],[inv,prov,tiers,events]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## Labelled simplices and total sieves — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(V/'TOWER_RECEIPT.json',dict(at=NOW,who=WHO,numbered=len(tiers),labels=labels,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256={str(p.relative_to(B)):sha(p) for p in updates}))
print(NOW,len(inv),len(tiers))

