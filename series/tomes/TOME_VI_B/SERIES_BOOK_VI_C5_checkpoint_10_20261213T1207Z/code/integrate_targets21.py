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




F=B/'records/independent_exact_match20'
V=B/'records/targets21';V.mkdir(exist_ok=True)
src=(F/'consequences.tex').read_text()+'\n'+(F/'supplements.tex').read_text()
src='\n'.join(l for l in src.splitlines() if not l.startswith('%'))
pars={k:(title,t.strip()) for title,k,t in re.findall(r'\\paragraph\{([^}]+)\}\\label\{par:m20-([^}]+)\}(.*?)(?=\\paragraph\{|\Z)',src,re.S)}
assert len(pars)==38,len(pars)
m=rows(F/'mapping.tsv')
E={r['eid']:r for r in m if r['status']!='hold'}
assert len(E)==66
N={e:a['inventory_id'] for e,a in E.items()}
idx={x['eid']:x for x in rows(I/'ENTRIES_TOME.tsv') if x['eid'] in E}
lib={x['eid']:x for x in rows(I/'LIBRARY.tsv')}
si={i:json.loads(l) for i,l in enumerate((I/'STACKS_INTEGRATION.jsonl').read_text().splitlines(),1)}
om={e:[k.removeprefix('par:m20-') for k in x['proposed_label'].split()] for e,x in E.items()}
msrc={e:json.JSONDecoder().raw_decode(idx[e]['text'])[0] for e in E if e.startswith('E:SA32:')}
assert len(msrc)==34
def change(key,u,v):
 t,s=pars[key]
 assert s.count(u)==1,(key,u)
 pars[key]=(t,s.replace(u,v))
def add(key,v):
 t,s=pars[key];pars[key]=(t,s+'\n\n'+v)
def strip_comment(s):return re.sub(r'^%[^\n]*\n','',s,flags=re.M)


book={1:[],2:[]};docs=[];assigned={};pc={1:37,2:27}
def sec(ch,l,title,desc):
 book[ch].append(r'\section{'+title+r'}\label{sec:'+l+'}\n\n'+desc)
def sub(ch,title,desc=''):
 book[ch].append(r'\subsection{'+title+'}\n'+desc)
def locators(keys):
 by={}
 for e,j in msrc.items():
  if not (set(om[e])&set(keys)):continue
  by.setdefault(j['cote'],set()).update(j['scans'])
 def ranges(t):
  spans=[]
  for i in sorted(t):
   if not spans or i!=spans[-1][-1]+1:spans.append([i])
   else:spans[-1].append(i)
  return ', '.join(str(x[0])+('--'+str(x[-1]) if len(x)>1 else '') for x in spans)
 return 'Montpellier, '+'; '.join('cote~'+k+', '+('scan~' if len(t)==1 else 'scans~')+ranges(t) for k,t in sorted(by.items()))+'.' if by else ''
def make(ch,keys,env,slug,title,stmt,origin,sources,scope,intro='',after='',names=None):
 keys=keys.split();ids=[e for e,ls in om.items() if ls[0] in keys]
 for k in keys:
  assert k not in assigned
  assigned[k]=slug
 label={'theorem':'thm','proposition':'prop','lemma':'lem','corollary':'cor','counterexample':'cex'}[env]+':'+slug
 pc[ch]+=1;num=str(ch)+'.'+str(pc[ch])
 txt=[r'\begin{'+env+'}['+title+']\n'+r'\label{'+label+'}\n'+stmt.strip()+'\n'+r'\end{'+env+'}']
 for e in ids:
  if e not in lib:continue
  r=lib[e]
  if r['survivor']:r=lib[r['survivor']]
  assert r['library_number'] and r['url'].startswith('https://kokunoyumeto.github.io/results-library/')
  txt.append(r'\resultslibrary{'+r['library_number']+'}{'+r['url'].split('results-library/')[1].replace('#',r'\#')+'}')
 for e in ids:
  if not E[e]['integration_line']:continue
  r=si[int(E[e]['integration_line'])]
  assert r['eid']==e or r['id']==e,(e,r['eid'])
  txt.append(r'\integratedlabel{'+r['id']+'}')
 locator=locators(keys)
 body=[]
 if intro:body.append(intro)
 for j,k in enumerate(keys):
  if k=='def':continue
  title_,t=pars[k]
  hdr=(r'\smallskip\noindent\emph{'+title_+'} ' if j and k not in ['adjoint','kar','pushforward','fixed','fork'] else '')
  body.append(hdr+t)
 if after:body.append(after)
 if locator:body.append(r'\smallskip\noindent '+locator)
 txt.append('\n'+r'\begin{proof}'+'\n'+'\n\n'.join(body)+'\n'+r'\end{proof}')
 book[ch].append('\n'.join(txt))
 docs.append(dict(chapter=ch,number=num,environment=env,label=label,title=title,statement=stmt.strip(),sources=sources.split(),origin=origin,scope=scope,parts=keys,ids=ids,locator=locator,place=re.findall(r'\\section\{([^}]+)\}','\n'.join(book[ch]))[-1]))


sec(1,'truncated-totality','Totality for truncated homotopy types',r"""Let \(W_n\) denote the functors inducing a bijection on components
and isomorphisms on all homotopy groups of the nerves through
degree \(n\), at every base point. A \(W_n\)-aspherical category
is thus one with \(n\)-connected classifying space. In particular
it is nonempty. We write \(U/H=\int_U H\) for the elements of
a presheaf and retain \(\operatorname{El}_U K\) for a covariant
set action. The variance matters even for the fork.""")
make(1,'pushforward low','proposition','final-truncations','Components and fundamental groups',r"""
An ordinary final functor is bijective on components and surjective
on fundamental groups. For \(n=0,1\), a presheaf \(H\) on \(U\)
is totally \(W_n\)-aspherical if and only if \(B(U/H)\) is
\(n\)-connected. Similarly a category is totally \(W_n\)-aspherical
if and only if its nerve is \(n\)-connected.""",'r','G Q H','Ordinary finality preserves components and surjects on fundamental groups. Totality up to degree one is detected on the original category of elements.')
make(1,'truncated','theorem','higher-truncations','The action criterion above degree one',r"""
For \(n\ge2\), total \(W_n\)-asphericity of \(A\) is equivalent
to the following two conditions:
\(BA\) is \(n\)-connected and each component of the category of
elements of every covariant set action of \(A\) is
\((n-1)\)-connected.""",'o','H Q','From degree two on, truncated totality requires connectivity in the chosen degree and one lower degree of connectivity on every action component.')
make(1,'groups','proposition','total-subgroups','A single group',r"""
For \(R\) a nonzero commutative ring with identity, a group \(G\)
is totally \(W_R\)-aspherical precisely when every subgroup is
\(R\)-acyclic. For a finite group the test is that its order
be a unit in \(R\).""",'r','H','For groups the action criterion for homological totality is acyclicity of all subgroups. For finite groups it is invertibility of the order.')

make(1,'zeros fork','counterexample','total-right-zeros','The two endpoints of the low-degree test',r"""
A contractible cofiltered category may fail filteredness and
totality for \(W_\infty\) and for every \(W_R\) with \(R\ne0\).
A totally \(W_1\)-aspherical base may carry a connected presheaf
whose category of elements has fundamental group \(\mathbb Z\).""",'r','G G4 GH H','The three-element monoid with two right zeros is cofiltered but fails the homological test for every nonzero ring. A fork also shows why degree one cannot imply filteredness.',intro=r"""The endpoint \(W=W_1\) in the proposed implication to
filteredness is false. The same failure affects the inference
from degree-one totality to simple connectivity for all connected
presheaves.""")
sub(1,'When action homology forces filteredness')
make(1,'signed','lemma','integer-mass-equalizer','From signed measures to an equalizing arrow',r"""
Let \(M\) be a monoid. Suppose that for every \(x,a\in M\)
there is an element \(t\) of augmentation one in
\(\mathbb Z[M]\) such that \(tx=txa\). Then \(M\) is filtered.""",'o','Hua','A signed mass-one equalizer for every pair of the form \\(x,xa\\) forces a monoid to be filtered.',intro=r"""The point is that the coefficients need not be nonnegative.
We give both reductions by periodic orbits.""")

change('weak-terminal',r'the preceding monoid argument',r'Lemma~\ref{lem:integer-mass-equalizer}')
change('weak-terminal',r"""the AI-assisted contribution \cite[\S73, Theorems~73.3, 73.5
and Counterexample~73.4]{Hua2026Montpellier}.""",r"""Hua's account \cite[\S73, Theorems~73.3 and~73.5,
Counterexample~73.4, pp.~363--365]{Hua2026Montpellier}.""")
make(1,'weak-terminal','theorem','weak-terminal-filtered','The weak terminal test',r"""
Suppose \(A\) has a weak terminal object. If every component of the
elements of every covariant set action on \(A\) has zero integral
first homology, \(A\) is filtered. The same conclusion holds for
a nonempty connected \(A\) with finitely many objects.
For categories with a weak terminal object or with finitely many
objects, totality for \(W_\infty\), totality for any fixed \(W_n\)
with \(n\ge2\), and filteredness are equivalent.
Dually, for a nonempty connected category with finitely many
objects the presheaf test by simple connectivity of all nonempty
connected categories of elements is exactly cofilteredness.""",'r','H GH Hua Q','A weak terminal object reduces the integral first-homology test on actions to a monoid test. It also identifies filteredness with totality at every truncation from degree two on.')
sub(1,'Changes of the category that preserve totality')
change('final',r'\cite[Theorem~A]{Quillen1973}',r'\cite[Theorem~A, p.~93]{Quillen1973}')
make(1,'final kar','proposition','total-preserved-completion','Congruences, localization and idempotents',r"""
Let \(W\) be a fundamental localizer. Quotients by congruences
fixing the objects, ordinary localizations and passage to the
idempotent completion are final and preserve total
\(W\)-asphericity. The last operation also reflects it.""",'r','Q G','Total asphericity passes to quotients and ordinary localizations and is invariant under splitting idempotents.')
make(1,'unions','proposition','total-iterated-collages','Iteration of the collage test',r"""
Totality for \(W\) persists under small ordinal chains of final
full inclusions with unions at the limits. In particular every
connected nonempty action test remains necessary after any such
iteration of one-object collages.""",'o','G','Each step of a transfinite sequence of final collages leaves the full set of connected action tests available at the next stage and at limits.')


sec(1,'weights-totality','Presheaves and the boundary of a sieve',r"""
A functor out of the category of elements of a presheaf need not
come from a functor out of its base. The distinction changes both
the converse to the totality test and the composition problem for
sieves.

"""+pars['def'][1])
change('adjoint',r'\cite[Definition~4.1 and Lemma~5.2]{Thomason1980}',r'\cite[Definition~4.1, p.~313, and Lemma~5.2]{Thomason1980}')
make(1,'def collages local-iso adjoint','proposition','sieve-weights-actions','The crossing presheaves',r"""
A full sieve together with its complement describes the ambient
category as a collage. Its functor categories are given by the
two restrictions and a family on the crossing arrows, natural
on both sides. A monomorphism is a full sieve precisely when
its maps on all slices at source objects are isomorphisms.
For a classical Dwyer sieve, the intervening cosieve is
the generated one; the nonempty boundary presheaves are then
representable.""",'r','G Th','Crossing presheaves describe the functor categories of a sieve decomposition and separate the two generalized tests from classical representability.')
make(1,'subterminal','proposition','subterminal-total','The converse for subterminal presheaves',r"""
For a presheaf \(H\) on \(U\), total \(W\)-asphericity of \(U/H\)
implies that of \(H\). If \(H\) is subterminal the converse holds.""",'r','G','For a subterminal presheaf every test on its category of elements can be realized by changing the base of the presheaf.')
change('branches',r'by \cite[Corollary~4.2.19]{Cisinski2006}',r'by \cite[Corollary~4.2.19, p.~187]{Cisinski2006}')
change('branches','The identity test for\n'+r'\(W_\infty\) therefore requires exactly one fixed point',r'The identity test for \(\smash{W_\infty}\) thus forces a unique fixed point')
make(1,'fixed branches','counterexample','total-idempotent-branches','Three labels over an idempotent',r"""
On \(U=\{1,e\}\), \(e^2=e\ne1\), a finite presheaf is totally
\(W_\infty\)-aspherical exactly when \(e\) has one fixed point.
Among these presheaves the category of elements is totally
\(W_\infty\)-aspherical exactly for one or two labels.
Three labels already disprove the general converse, also for
\(W_R\) for every nonzero commutative unital \(R\).""",'o','G Cis','Three labels over the walking idempotent suffice to separate totality of a presheaf from totality of its elements. With fewer labels this cannot happen on that base.')


change('flat','8.3.3(i),(ii),(iv)]','8.3.3(i),(ii),(iv), pp.~46--47]')
change('flat','8.1.6]','Proposition~8.1.6, pp.~39--41]')
make(1,'flat','proposition','actions-flat-extension','Directed presentations',r"""
The presheaves with filtered category of elements are precisely
the filtered colimits of representables. Such a presentation can
be indexed by a directed poset with finite principal lower sets,
persists under all ordinary left extensions and implies total
\(W_\infty\)-asphericity. The converse to the last implication fails.""",'k','SGA G','Filtered presentations supply a sufficient condition; the counterexample is the preceding one.')
sub(1,'Composition')
make(1,'strict','proposition','actions-restrict-strict','Restriction along strict functors',r"""
For any fundamental localizer \(W\), restriction along a strictly
\(W\)-aspherical functor preserves totally \(W\)-aspherical
presheaves. Both the strictly and the totally \(W\)-aspherical
functors are closed under composition.""",'r','G Q','The restriction formula for crossing arrows proves composition for strict and total functors without a condition on the localizer.')
make(1,'operations','proposition','actions-integrals-stable','Integrals and cosieves',r"""
For any fundamental localizer \(W\), a strict covariant diagram of
total categories over a total category has total Grothendieck
construction. For \(W_\infty\) and \(W_R\), \(R\) a nonzero commutative
ring with identity, components of discrete opfibrations over a total
category and all its nonempty cosieves are total.""",'r','G Hua','Integration preserves totality. In the weak and homological cases it also passes to nonempty cosieves and components of discrete opfibrations.')

change('sieve-compose','Lemma~5.3(1)]','Lemma~5.3(1), p.~322]')
change('sieve-compose',r'This leaves strict sieve composition for \(W_\infty\) separate.',r'The argument for a total sieve uses the whole slice and cannot simply be applied to the strict condition on the boundary presheaf.')
make(1,'sieve-compose','proposition','actions-sieve-compose','Two composition laws for sieves',r"""
Classical Dwyer sieves compose. Totally \(W\)-dwyerienne sieves
compose for \(W_\infty\) and \(W_R\) with \(R\ne 0\) as above.
For each of \(W_0,W_1\) the two generalized sieve conditions
both fail to be closed under composition, even on finite
categories with a classical Dwyer first factor.""",'r','G Th','The total condition on sieves composes for weak and homological equivalences. Neither generalized sieve condition composes in degrees zero and one.')


sec(1,'weights-excision','Change of base and excision for sieves',r"""
Write \(\overline U\) for the cosieve generated by a full sieve
\(i:U\hookrightarrow X\). Given \(p:U\to C\), write
\(X'=X\amalg_U C\), with maps \(i':C\to X'\), \(q:X\to X'\).
For homotopy pushouts use the nerve interpretation of \(W\)
from Lemma~\ref{lem:localizer-hocolimits-and-spans}.""")
for k in ['pushout','intrinsic']:change(k,'Proposition~4.3]','Proposition~4.3, p.~314]')
change('closure','Theorem~4.9]','Theorem~4.9, p.~321]')
make(1,'pushout double','proposition','weight-cobase-excision','Two generated cosieves',r"""
Both generalized Dwyer conditions persist under cobase change.
If the inclusions of \(U,C\) into their generated cosieves
are in \(W\), the homotopy pushout comparison belongs to \(W\);
\(p\in W\) implies \(q\in W\), and \(i\in W\) implies \(i'\in W\).
Under reverse excision these implications are equivalences,
and \(i\in W\) exactly when
\(\overline U\smallsetminus U\to X\smallsetminus U\)
is in \(W\). Neither reverse implication is automatic for
\(W_\infty\), even in the classical case. Without the two
hypotheses on generated cosieves even both forward implications
can fail simultaneously.""",'r','G Th Q','Two comparisons with generated cosieves suffice for the pushout comparison. There are simultaneous failures of the two reverse implications, and of the two forward ones without the hypotheses.')
make(1,'intrinsic closure','proposition','weight-intrinsic-couniversal','Testing all pushouts',r"""
For a functor between small categories, couniversality for \(W\)
is equivalent to being intrinsic and in \(W\). Every
\(W\)-dwyerienne sieve is intrinsic. Both the intrinsic
and the couniversal class are closed under cobase change and
composition, under retracts when \(W\) is, and under filtered
colimits and transfinite composition when \(W\) is closed
under filtered colimits.""",'k','G Th C99 BB','The cylinder proof uses a Dwyer endpoint. Model factorization needs only a retract of a Dwyer map.')
make(1,'evaluation endpoint','lemma','weight-cylinder-input','Pointwise comparisons and the free end',r"""
In a diagram category with pointwise weak maps, pointwise
intrinsic cofibrations and fibrations are intrinsic whenever
the relevant colimits and limits exist pointwise. Evaluation
preserves right orthogonality to a pointwise class if the class
in the target admits the indicated copowers and is closed under
them. For the incoming cylinder map, closure under cobase change
and composition suffices if both the boundary map and the second
coproduct injection belong to the class.""",'r','G','In the mapping cylinder the free endpoint uses the second coproduct injection; cofibrancy of the target suffices for this input.')
sub(1,'The pasting and cube arguments')
make(1,'diamond forward paste','proposition','weight-pasted-span','Coherent comparisons',r"""
The two comparisons from the centre of a span to its fibred integral
agree after localization. Objectwise \(W\)-maps of spans induce
\(W\)-maps on homotopy pushouts. A square is \(W\)-cocartesian
precisely when its punctured integral includes by a \(W\)-map
into the full integral. If the left square of a rectangle is
\(W\)-cocartesian, the outer rectangle is so exactly when the
right square is.""",'k','G Q','The two comparison transformations, the inclusion of the punctured integral and forward invariance give the pasting implication.')
make(1,'cube','proposition','weight-cofibre-cube','Taking cofibres in a cube',r"""
A coherent map between \(W\)-cocartesian squares has
\(W\)-cocartesian square of homotopy cofibres. To infer that an
edge is in \(W\) from asphericity of its cofibre in general
is precisely to assume reverse excision. Under this hypothesis
the two opposite aspherical vertices of the cofibre square at
the source and the target force the other two to be aspherical.""",'r','G','The cube proof isolates the detection axiom. It uses only the retract property of aspherical objects for the wedge argument.')


sec(2,'component-reflections','Reflections and the detection of components',r"""
We distinguish the total category from the commas used to
present a presheaf. The same distinction controls what a
change of coefficients detects.""")
make(2,'cart','lemma','cartesian-two-section','Two directions of adjunction',r"""
For a Grothendieck fibration \(p:X\to S\), the section of its
comma replacement by identity arrows has a left adjoint.
For \(s\in S\), the inclusion of \(X_s\) in \(s\downarrow p\)
has a right adjoint.""",'k','G','Total and fibre inclusions have adjoints in opposite directions.')
make(2,'reflect components','proposition','reflect-component-diagrams','Component localization',r"""
A functor admitting an adjoint on either side is a localization
precisely when that adjoint is fully faithful. Set presheaves
on \(I\) are obtained by localizing category presheaves at
objectwise component bijections, or categories over \(I\) at
bijections on the components of every under-comma.""",'k','G','The localization over a category tests components on every comma, not only in the total category.')
make(2,'descend lc','proposition','reflect-local-adjunctions','Descent of an adjunction',r"""
A left adjoint preserving local equivalences whose right adjoint
preserves local objects induces a left adjoint on the reflective
localizations. For locally constant homotopy types the coherent
inclusions in either variance have both adjoints, and restriction
admits the reflected left extension as left adjoint.""",'r','G','The reflected adjunction treats the locally constant inclusion with arbitrary coherent parameters.')
change('detect','and all five coefficient tests are\nautomatic.',r"""and every functor passes all five tests:
equivalence or full faithfulness on locally constant objects,
bijections between the morphism sets of constants, and
invertibility of each of
\[
 q_*F\longrightarrow p_* f^*F,\qquad
 p_! f^*F\longrightarrow q_!F
\]
for locally constant \(F\) on the target. Here \(q\) is
projection of the target to the point, \(p=qf\), and the
arrows come from the unit and counit, respectively.""")
make(2,'detect','proposition','components-thin-detection','What constant coefficients distinguish',r"""
Equivalence on locally constant objects implies a component
bijection for all functors exactly when the ground category
of the derivator is not equivalent to the point. Bijections
on morphisms between all pairs of constants suffice exactly
when that category is not thin. In the nontrivial thin case
this second test detects just agreement on emptiness.""",'o','G','Local systems detect components for every nontrivial derivator. Constants do so precisely in the presence of unequal parallel morphisms at the point.')


assert set(assigned)==set(pars) and sum(len(d['ids']) for d in docs)==66
assert pc=={1:57,2:31}
labels={d['number']:d['label'] for d in docs}
doc={k:d for d in docs for k in d['parts']}
hum={x['id']:(x['attribution'].split(', ')[0],x['file_or_url'].split('/')[3] if x['file_or_url'].startswith('../source_b/') else x['file_or_url'],x['locator']) for x in rows(F/'human.tsv')}
hum.update(G=('A. Grothendieck','Les Dérivateurs','Montpellier 157, individual pages cited; concordance in records/independent_exact_match20/manuscripts.tsv'),G4=('A. Grothendieck','Les Dérivateurs','Montpellier 157-4, individual manuscript coordinates'),GH=('A. Grothendieck','Montpellier 158','scans 53–54, 71; see records/independent_exact_match20/human.tsv'),H=('A. Hatcher','Hatcher2002','§1.1, pp. 26–33; §1.3, pp. 56–70; §2.1, pp. 102–126; Theorem 4.32, pp. 366–367, as used for paths, covers, homology and first nonzero homotopy.'))
hum['Hua']=('Michel Hua (AI-assisted prior work)','Hexagon 2611.00125v3','§73, pp. 363–365, Theorems 73.3 and 73.5 and Counterexample 73.4.')
inv,prov,tiers,events,integr=[rows(B/name) for name in ['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv','INTEGRATION_LINKS.tsv']]
assert (len(inv),len(tiers),len(integr))==(5080,382,96)
ic={x['source_id']:x for x in inv if x['source']=='index'}
def event(label,eid,t,why,who=WHO,at=NOW):
 events.append(dict(statement_id=label,date=at,who=who,type=t,outcome=why,original_statement_id=eid))
old={x['id']:x for x in map(json.loads,(I/'LIBRARY_UNITS.jsonl').open()) if x['id'] in E}
rec='records/targets21/COMPARISON.md';anchor='records/independent_exact_match20/'
notes=[];leads={1:[],2:[]};status=[];admitted={};hist={}
def source(e):
 a=old.get(e,idx[e])
 return e+' '+(' '.join(str(a.get(k,'')) for k in ['date','model','run']) if e in old else a['source'])


for n,d in enumerate(docs,1):
 env,title,label,stmt,o,scope,ids,ch=[d[k] for k in ['environment','title','label','statement','origin','scope','ids','chapter']]
 names,sources,loci=['; '.join(v) for v in zip(*(hum[k] for k in d['sources']))]
 if d['locator']:loci+=' '+d['locator']
 st='known, cited' if o=='k' else 'proved'
 what=env.capitalize()+' '+d['number']+' ['+label+']'
 check=WHO+' '+NOW+' targeted proof check. '+scope+' See '+rec+' and '+anchor+'mapping.tsv for comparison, pre-comparison arguments and records of prior checks.'
 data=dict(statement=stmt,place='Chapter '+str(ch)+', '+d['place'],printed_label=label,status=st,checks=check,credited_to=names if o=='k' else 'ours; inputs: '+names+'; comparison: '+rec,reason=scope,processing_state='mathematics admitted; production tracked separately',source_title=title,printed_components=label)
 inv.append(dict(row_id='B-PRINTED-TARGETS-'+str(n),source='printed statement',source_id=label,kind=env,**data))
 credit=scope+' '+WHO+' checked the indicated proofs and source distinctions. '+BASE+'paths_match, same-model derivation from assigned statements before paired proof comparison, with earlier related material known. '
 credit+='Earlier index entries: '+', '.join(map(source,ids))+'.'
 prov.append(dict(statement=what,role='uses',names=names,sources=sources,locators=loci,new_and_whose=credit,read='Individual locators and status in '+anchor+'human.tsv, manuscripts.tsv, mapping.tsv and '+rec+'.',checked_by=WHO,checked_at=NOW))
 tiers.append(dict(printed_label=label,tier='a' if o=='k' else 'd',scope=title,human_inputs_access='a: '+rec,basis=scope,search_record=rec))
 event(label,';'.join(ids),'targeted proof check',scope+' '+rec)
 status.append(label+'|'+o+'|'+scope)
 notes.append('- '+what+' — '+st+'. '+scope+' '+loci)
 if o!='k':leads[ch].append(scope.rstrip('.')+r' (proved, \ref{'+label+r'}, p.~\pageref{'+label+'}).')


prior={x['source_id']:x for x in inv if x['source']=='printed statement'}
false='false as stated, with the counterexample and the corrected statement'
corrections={
'B-03921':'At equality with W1 the proposed implication to filteredness fails on the outward fork. Require at least the next degree in the stated finite connected case.',
'B-03961':'The parenthetical presheaf inference does not follow from W1-totality. Test the indicated variance on the fork; use the stated connected-presheaf hypothesis instead.',
'B-02837':'The forward implication is valid. Its unrestricted converse fails on the three-label idempotent example; subterminal weights satisfy it.',
'B-01709':'It is unconditional reverse cancellation for weak homotopy equivalences that fails. The published record of its failure is correct. Use reverse excision for the conditional converse.',
}
for e,x in E.items():
 original=ic[e];assert not original['status'] and original['row_id']==N[e]
 how=om[e].copy()
 if N[e] in ('B-02511','B-02869'):how+=['strict','operations']
 parts=list(dict.fromkeys(doc[k]['label'] for k in how))
 lab=parts[0];p=prior[lab]
 st=false if N[e] in corrections else p['status']
 if N[e] in ('B-02395','B-02873','B-03181','B-03440','B-03337','B-03154'):st='proved under hypotheses: '+p['statement']
 reason=(corrections.get(N[e],'')+' '+x['comparison']+' '+x['individual_argument']).strip()
 if N[e] in ('B-02511','B-02869'):reason+=' The general assertion is false already at W0 and W1. The strict W-infinity distinction is recorded separately under B-04515.'
 if e in old:
  hist[e]=dict(source=source(e),checks=old[e]['checks'],clean=old[e]['clean'],assigned_check=si[int(x['integration_line'])]['check'])
  r=si[int(x['integration_line'])]
  assert r['eid']==e and lib[e]['library_number']==x['library_number']
  integr.append(dict(row=x['integration_line'],source_id=e,integration_id=r['id'],result_number=x['library_number'],short_tag_in_library=x['as_tag'],printed_label=lab))
 if st==false:event(lab,e,'refuted',corrections[N[e]])
 method='Statement comparison and derivation fixed 2026-12-10 16:05:05 UTC before the paired proof. Related material known. '+x['ai_check']+' '+reason
 event(lab,e,'targeted proof check',method,x['credit'])

 statement='\n'.join(prior[l]['statement'] for l in parts)
 note=p['checks']+' '+x['credit']+'. '+method+' Source: '+x['statement_at']+' / '+x['proof_at']+'. '+source(e)+'.'
 if e in hist:note+=' Prior events and limits: records/targets21/retained_checks.json, key '+e+'.'
 original.update(dict(printed_label=lab,statement=statement,place=p['place'],status=st,printed_components='; '.join(parts),checks=note,credited_to=p['credited_to']+'; '+source(e)+'; '+x['human_method'],reason=reason,processing_state='mathematics admitted; production tracked separately'))
 admitted[e]=dict(row=original['row_id'],label=lab,status=st)
assert len(integr)==118
assert len(set(x['source_id'] for x in integr))==118


s=B/'code/build_statement_status.py';v=s.read_text();marker='\n"""\n\ndef read(path):';assert marker in v
updates={s:v.replace(marker,'\n'+'\n'.join(status)+marker,1)}
def edit(p,a,b):
 t=updates.get(p) or p.read_text()
 assert t.count(a)==1,a
 updates[p]=t.replace(a,b,1)
t=B/'TOME.tex'
for ch,title,prior_input,new_input,first in [(1,'Truncation, totality and sieves','total_action_criterion','weights_excision','Ordinary base change.'),(2,'Coefficients and components','kan_coverings','coefficient_components','Testing interval classes.')]:
 mk=r'\input{chapters/'+prior_input+'}'
 edit(t,mk,mk+'\n'+r'\input{chapters/'+new_input+'}')
 mk=r'\noindent\textit{'+first+'}'
 edit(t,mk,r'\noindent\textit{'+title+'.}\n'+'\n\n'.join(leads[ch])+'\n\n'+mk)
 updates[B/'chapters'/(new_input+'.tex')]='\n\n'.join(book[ch]).strip()+'\n'
edit(B/'code/relations_links.py','len(res)==110','len(res)==132')
assert all(set(row)==set(lst[0]) for lst in [inv,prov,tiers,events,integr] for row in lst)
js(V/'statements.json',docs)
js(V/'retained_checks.json',hist)
save(B/'INTEGRATION_LINKS.tsv',sorted(integr,key=lambda x:int(x['row'])))
for p,a in updates.items():p.write_text(a)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv'],[inv,prov,tiers,events]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## Weights, excision and coefficients — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(V/'TARGETS_RECEIPT.json',dict(at=NOW,who=WHO,numbered=len(tiers),labels=labels,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256={str(p.relative_to(B)):sha(p) for p in updates}))
print(NOW,len(inv),len(tiers))

