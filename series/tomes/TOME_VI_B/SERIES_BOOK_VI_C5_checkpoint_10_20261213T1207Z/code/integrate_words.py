from pathlib import Path
from datetime import datetime,timezone
import csv,json,re,shutil,hashlib
B=Path(__file__).resolve().parents[1];H=Path('/tmp/SERIES_BOOK_VI');R=B/'records/words'
NOW=datetime.now(timezone.utc).isoformat()
BASE='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; ';WHO=BASE+'root'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def save(p,a):
 with p.open('w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=list(a[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(a)
def js(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
A=B/'records/residue';I=H/'source_b/index'
dest=B/'chapters/word_tests.tex'
assert not dest.exists()
assert sha(H/'independent_patch_review/PATCHES_BLIND.md')=='6e4b9c40f30f85c204d59ea5b80f274b17b60a5cb193b3d7e58c2943dc9bf604'
inv,prov,tiers,events=[rows(B/name) for name in ['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv']]
assert len(inv)==4884 and len(tiers)==186
idx={x['source_id']:x for x in inv if x['source']=='index'}
lib={x['eid']:x for x in rows(I/'LIBRARY.tsv')}
def link(eid):
 a=lib[eid];return r'\resultslibrary{'+a['library_number']+'}{'+a['url'].replace('#',r'\#')+'}'

from collections import defaultdict
def draft(n):return next(A.glob('%02d_*.tex'%n)).read_text().strip()
W=H/'independent_s2_review';V=H/'independent_word_standalone'
assert sha(V/'word_standalone.tex')=='cc6508c4c8bf6625eeda3aa33de5ccceb817cb3dc7783f0176ad3689661f619f'
assert sha(next(A.glob('06_*.tex')))=='490dbca088f53fa30d2610c28fb20db54a5feb4d11331fb86b7c9c203956a4b2'
p=draft(6).replace('Let '+r'\(M_r\)',r'''We use Sweeney's multiplication tables for six and seven elements
\cite[Examples~5.2--5.3, pp.~16--17]{Sweeney2026vTwo}.
His resolutions give the homology in these examples. We calculate
a common family of cycles and realize each of them by a sphere.
With no additional letter the construction returns the band of
Fiedorowicz \cite[Lemma, pp.~33--34]{Fiedorowicz2002}.

Let \(M_r\)''').replace(r'In any nonempty string',r'''
\begin{lemma}[A common multiplication table]
\label{lem:word-table}
This gives a monoid of order \(5+r\) with trivial universal
group. For one letter \(y\) the extra products are
\[
 yx_{ij}=x_{0j},\qquad x_{ij}y=x_{i0},\qquad y^2=e.
\]
With two letters the same rules hold for each, with both mixed
products equal to \(e\).
\end{lemma}

\begin{proof}
In any nonempty string''').replace('kills each remaining generator.',r'''kills each remaining generator. The additional products follow
by substituting the assigned row and column.
\end{proof}''').replace(r'\begin{lemma}[Word cycles',draft(7)+'\n\n'+draft(12)+'\n\n'+r'''\subsection{The word pairing}

\begin{lemma}[Word cycles''').replace(r'\begin{theorem}[An explicit',draft(11)+'\n\n'+r'''\subsection{Sphere representatives}

\begin{theorem}[An explicit''').replace('4.33, p.~368','4.33, pp.~367--368').replace(r'In particular \(BM_1',r'''The sphere classes form a primitive integral basis in every
positive degree. With no letters only the empty word occurs.
In particular \(BM_1''')
p8=draft(8).replace('a third construction','another construction')
alt=(W/'ORDERED_ALTERNATIVE.tex').read_text().replace('A second proof by ordered letters','A proof by ordered letters')
p9=draft(9).replace('by compactness.',r'by compactness \cite[Proposition~A.1, p.~520]{Hatcher2002}.')

p10=draft(10).replace('Every Steenrod square',r'''The vanishing of products of two positive classes holds
over every coefficient ring. Every Steenrod square''').replace('The same holds on the wedge.',r'''The same holds on the wedge by naturality
\cite[\S4.L, p.~489, property~(1) for each family, and
p.~490]{Hatcher2002}. The sphere restriction argument for cup
products works with arbitrary coefficient rings, since the
underlying integral homology is free.''').replace('Their indeterminacy is zero, since its two terms involve\nonly products of classes of positive degrees.',r'''Here are the sign and indeterminacy details. For
cocycles \(x,y,z\) of positive degrees \(p,q,l\), take
\(\delta D=xy,\ \delta E=yz\). Then
\[
                       Dz+(-1)^{p+1}xE
\]
is a cocycle by the Leibniz rule. Changing \(D,E\) by closed
cochains alters its class by products of positive classes, hence
by zero. Replacing \(x\) by \(x+\delta a\) and \(D\) by
\(D+ay\) adds \((-1)^{p+1}\delta(aE)\). Replacing \(y\) by
\(y+\delta b\) and adding \((-1)^p xb,bz\) to \(D,E\)
respectively leaves the cocycle unchanged. Replacing \(z\) by
\(z+\delta c\) and adding \((-1)^q yc\) to \(E\) adds
\((-1)^{p+q-1}\delta(Dc)\). Thus the product has a single
value and restriction carries it to the corresponding value.''')
p14=draft(14).replace('in a finite\nsubcomplex.',r'''in a finite
subcomplex \cite[Proposition~A.1, p.~520]{Hatcher2002}.''')
p15=draft(15).replace('pp.~377--378, and Theorem~4.57,','pp.~377--378, Proposition~4.48, p.~379, and Theorem~4.57,')+r'''

In particular one may take unbased homotopy retracts in infinitely
many dimensions with nonzero \(\pi_n(S^3)\). Moving each map to
a based one by homotopy extension preserves the return degree
one. No compatibility among the retractions is required.
'''

pmap=(W/'WORD_MAPS.tex').read_text().replace(r'\paragraph{Maps and changes of basepoint.}',r'''\begin{proposition}[Support and changes of basepoint]
\label{prop:words-orbits}''').replace('Indeed, based maps and',r'''
For \(r\geq1\) infinitely many nonzero higher homotopy groups
in one component give at least continuum many free classes,
regardless of its fundamental group.
\end{proposition}

\begin{proof}
By Theorem~\ref{thm:word-monoid-wedge}, based maps and''').replace('[BM_r,(Y,y)]_*','[(BM_r,*),(Y,y)]_*')
pmap+=r'\end{proof}'
p16=draft(16);n16=p16.index(r'\begin{theorem}[The least counterexample')
body='\n\n'.join(t.strip() for t in [p,p8,alt,p9,p10,p14,p15,pmap,p16[:n16],draft(13),p16[n16:]])+'\n'
ms=list(re.finditer(r'\\begin\{(lemma|proposition|theorem|corollary|counterexample)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',body,re.S));assert len(ms)==17,len(ms)

human={
 'Q':('Quillen','Quillen1973','Theorem A, p. 93, applied to the inclusion of the original object.'),
 'V':('Sweeney','Sweeney2026vTwo','Examples 5.2 and 5.3, pp. 16–17, multiplication and the integral resolutions.'),
 'F':('Fiedorowicz','Fiedorowicz2002','Lemma pp. 33–34, the four-element band with identity adjoined.'),
 'C':('Hatcher','Hatcher2002','Theorem 3.2 p. 195; Theorem 4.32 and Corollary 4.33 pp. 366–368.'),
 'I':('Hilton','Hilton1955Union','Height p. 154 and Theorem A p. 155; proof §4 pp. 157–162.'),
 'N':('The Stacks Project Authors','StacksWordNormalization','Simplicial Methods §14.23, Tags 019A, 0FKI and 019C.'),
 'A':('Hatcher','Hatcher2002','Proposition 4A.2 p. 422 and Proposition A.1 p. 520.'),
 'O':('Hatcher','Hatcher2002','§4.L pp. 489–490, the two naturality rules and Bockstein.'),
 'D':('Hatcher','Hatcher2002','Proposition 0.16 p. 15; Theorem 4.8 p. 349; Examples 4.44–4.45 pp. 377–378; Proposition 4.48 p. 379; Theorem 4.57 p. 393.'),
 'B':('Hatcher','Hatcher2002','Theorems 2C.1, 2C.5 pp. 177, 182; §4.1 Exercises 20, 22 p. 359.'),
 'T':('Hatcher','HatcherSerreSS','Example 1.18 pp. 29–30 and Theorem 1.28 p. 40.'),
 'M':('Miller','SullivanMiller1984; SullivanMiller1985Correction','Theorem A p. 39, read with correction pp. 605–609.'),
 'S':('Sweeney','Sweeney2026vTwo','Theorem 2.7 and Corollary 2.8 p. 7, §4 p. 15.')}

spec=[
('r','VF',r'Assigning the extra letters row and column zero gives a common multiplication law with trivial universal group.'),
('o','V',r'Two complementary idempotents separate the integral monoid ring into a split quotient and a cube-zero ideal.'),
('r','V',r'A word-indexed resolution gives free integral homology of rank \(r^{n-2}\) in degree \(n\geq2\).'),
('r','V',r'The integral kernels in Sweeney’s six-element resolution persist over arbitrary commutative coefficient rings.'),
('r','V',r'Before cancellation each parent receives \(r\) successor blocks and the tensor differential has exactly \(r\) unit invariant factors per parent.'),
('o','CN',r'Chronological bar cycles and their dual indicator functions give primitive integral bases.'),
('r','VFCIN',r'Every word gives an explicit sphere, and the wedge of the maps is an equivalence.'),
('o','FA',r'The band retract splits, phantom maps vanish, and the first rational syzygy for one letter is the other simple module.'),
('o','Q',r'Splitting the band idempotent gives a two-object category with the same homotopy type.'),
('o','OC',r'The word classes have zero positive products and zero triple Massey products, with integral primitives.'),
('r','BA',r'Finite domination controls mapping classes, and an \(n\)-type sees only the \((n+1)\)-skeleton.'),
('o','D',r'Nonvanishing return degrees in infinitely many dimensions detect continuum many free classes into the three-sphere.'),
('r','AT',r'The support of a family of higher homotopy classes survives every free change of basepoint.'),
('o','BA',r'For targets with countable fundamental groups, a single test detects countability on every finite category.'),
('o','TDB',r'Spheres above dimension one and the complex projective plane give continuum many values on the same test.'),
('o','MFS',r'Through five arrows only the rectangular band with adjoined unit has more than one class into the two-sphere.'),
('o','TMF',r'Six arrows are necessary and sufficient for uncountably many maps to the two-sphere, precluding sequential presentation.')]

original={
'E:S2COUNT:A.M0':(50,r'An arbitrary triple has the first row and final column on either bracketing. The tables with \(r=1,2\) and order \(5+r\) are explicit.'),
'E:S2COUNT:lem:Mr-ring':(51,r'Invert the integral change of basis and compute both orders of the product of \(a,b\). Only \(ab=c\) survives.'),
'E:S2COUNT:prop:Mr-homology':(52,r'Each \(u\)-summand renews its kernel with \(r\) children. The empty word persists when \(r=0\); no division or field argument intervenes.'),
'E:S2COUNT:prop:Mr-Sweeney-resolution':(53,r'The images of \(A,B\) are exactly the two kernel lattices, in the indicated coordinate; an abelian splitting proves scalar extension.'),
'E:S2COUNT:lem:Mr-duality':(55,r'The chronological composite is \(ba\), and the two endpoint cancellations force cocycle closedness. The identity pairing splits off the full rank.'),
'E:S2COUNT:lem:Mr-spheres':(56,r'The first two bits contribute \(x_{10}-e\); every skip has composite \(e\). This gives exactly the named fundamental class.'),
'E:S2COUNT:thm:Mr-wedge':(56,r'Cross-polytope maps assemble into a based equivalence by simple connectivity and the integral pairing. The ordered-letter lift provides an independent method.'),

'E:FINMON:E2-wedge':(56,r'There is precisely one word of each length on one letter, including length zero, giving one sphere starting in dimension two.'),
'E:FINMON:thm:E-wedge':(56,r'The six-element presentation is the case \(r=1\). The split Hurewicz maps, the degreewise generators and their products are printed separately.'),
'E:S2COUNT:prop:Mr-auxiliary':(57,r'The retraction fixes the band. Finite sphere representatives test phantoms. Multiplication by \(e\) checks the projective cover, and quotienting out the band leaves the dual numbers.'),
'E:S2COUNT:prop:Mr-Karoubi':(58,r'Compute every set \(qM_rp\), then contract both comma categories. The inclusion used is the one at the original object.'),
'E:S2COUNT:TASK.A3':(58,r'The two-object model uses explicitly split idempotents and includes the actual comparison functor and its comma contractions.'),
'E:S2COUNT:prop:Mr-cohomology':(59,r'Joint sphere restrictions kill the positive operations. Changing each of the three input cocycles and both primitives leaves the same triple product class.'),
'E:FINMON:E3':(59,r'The wedge supplies a Hurewicz section in each degree and zero products over every coefficient ring by restriction, without a field assumption.'),
'E:S2COUNT:TASK.A2':(59,r'The single-letter space has one integral generator in every degree from two on. Steenrod operations and first Massey products are checked by restrictions and explicit primitives.'),
'E:S2COUNT:TASK.A4':(59,r'The two-letter multiplication and Sweeney’s eight variables are identified explicitly. All word calculations and sphere constructions apply with \(r=2\).'),
'E:S2COUNT:B:finitedomination':(60,r'Homotoping the attaching map to a point via a chosen filling identifies relative extension choices. Domination gives the required injection.'),
'E:S2COUNT:B:spherecriterion':(61,r'Each skeleton sees a finite ordered product. Left cancellation in the first differing degree and the principal circle action give both lower bounds.'),
'E:S2COUNT:TASK.B1':(61,r'Unbased retractions give degree one after pointed replacement. A return degree coprime to finite order suffices, and finite domination is treated independently.'),
'E:S2COUNT:CD:wedgecriterion':(62,r'Choose one nonzero coordinate per degree and vary its support. A single basepoint path acts at all coordinates but can never change a zero into a nonzero.'),
'E:S2COUNT:CD:countabletargets':(63,r'Countable fundamental groups make individual orbits countable. Restricting to the appropriate finite skeleton proves the converse component by component.'),
'E:S2COUNT:CD:targetlist':(64,r'The finite groups require the finite version of cell extension. The circle bundle of the projective plane uses Hatcher Example 4.44, not just its one-dimensional specialization in Example 4.45.'),
'E:S2COUNT:TASK.C1':(64,r'All listed targets and arbitrary finite CW complexes are covered; the two representability assertions use the sequential criterion, not compactness of arbitrary finite nerves.'),
'E:S2COUNT:B:smallcategories':(65,r'Counting identity arrows bounds the object count. Joins and the three possible actions on two arrows exhaust the nontrivial two-object case.'),
'E:S2COUNT:B:main':(66,r'The lower bound uses all categories, including disconnected ones. Support gives the continuum and the finite stages of a sequence can only supply countably many classes.'),
'E:S2COUNT:TASK.B3':(66,r'The universal countability assertion fails: \(M_1\) has six arrows and no category with fewer arrows fails.'),
'E:CATHOT:D.6':(66,r'The question was explicitly left open. The positive alternative is false: the corrected minimum is six and general filtered presentation still holds.'),
'E:FINMON:cor:E-uncountable':(66,r'The upper bound comes from a countable product of countable groups; infinitely many nonzero degrees give the matching lower bound.')}

components={52:[51],53:[50],55:[52],56:[50,52,55],57:[56,51],58:[50],59:[50,51,52,53,54,55,56,57,58],61:[60],62:[56],63:[60,62],64:[60,62,63],65:[56],66:[56,61,62,63,64,65]}
parts={'E:FINMON:thm:E-wedge':[50,52,55,59],'E:S2COUNT:lem:Mr-spheres':[55],'E:FINMON:E3':[55,56],'E:S2COUNT:prop:Mr-cohomology':[55,56],'E:S2COUNT:TASK.A2':[50,52,55,56],'E:S2COUNT:CD:wedgecriterion':[56]}
for n,m in reversed(list(enumerate(ms,50))):
 links=[link(e) for e,a in original.items() if a[0]==n and e in lib]
 if links:body=body[:m.end()]+'\n'+'\n'.join(links)+body[m.end():]
ms=list(re.finditer(r'\\begin\{(lemma|proposition|theorem|corollary|counterexample)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',body,re.S));assert len(ms)==17,len(ms)
def event(label,eid,t,why,who=WHO,at=NOW):
 events.append(dict(statement_id=label,date=at,who=who,type=t,outcome=why,original_statement_id=eid))
units={u['id']:u for l in open(I/'LIBRARY_UNITS.jsonl') for u in [json.loads(l)] if u['id'] in original}
old={e:{k:u.get(k) for k in ['id','run','model','date','checks','title','line','same_as']} for e,u in units.items()}
S={u['eid']:u for u in rows(I/'ENTRIES_TOME.tsv') if u['eid'] in original}
assert len(S)==len(original)
labels={i:m[3] for i,m in enumerate(ms,50)};notes=[];leads=[];status=[];admitted={}
rec='records/words/COMPARISON.md'
for n,m in enumerate(ms,50):
 env,title,label,stmt=m.groups();labels[n]=label
 o,h,scope=spec[n-50];names,sources,loci=['; '.join(v) for v in zip(*(human[k] for k in h))]
 ids=[e for e,a in original.items() if a[0]==n]
 st='known, cited' if o=='k' else 'proved'
 what=env.capitalize()+' 4.'+str(n)+' ['+label+']'
 section=re.findall(r'\\section\{([^}]+)\}',body[:m.start()])[-1]
 check=WHO+' '+NOW+' targeted proof check. '+scope+' See '+rec+' and records/words/INHERITED.json for prior checks and comparisons.'
 data=dict(statement=stmt.strip(),place='Chapter 4, '+section,printed_label=label,status=st,checks=check,credited_to=names if o=='k' else 'ours; inputs: '+names+'; comparison: '+rec,reason=scope,processing_state='mathematics admitted; production tracked separately',source_title=title,printed_components=label)
 inv.append(dict(row_id='B-PRINTED-CH4-'+str(n),source='printed statement',source_id=label,kind=env,**data))
 for eid in ids:
  assert not idx[eid]['status']
  _,reason=original[eid];details=dict(data,reason=reason)

  if eid in ('E:CATHOT:D.6','E:S2COUNT:TASK.B3'):
   details.update(status='false as stated, with the counterexample and the corrected statement')
   event(label,eid,'refuted, with the refined statement’s id','The positive universal alternative fails. Correction: thm:word-least-counterexample. The historical question did not assert the alternative.')
  ks=parts.get(eid,components.get(n,[]))
  details['printed_components']='; '.join([label]+[labels[k] for k in ks])
  if ks:details['statement']+='\n'+'\n'.join(ms[k-50][4].strip() for k in ks)
  details['checks']+=' '+reason
  idx[eid].update(details);admitted[eid]=dict(row=idx[eid]['row_id'],label=label,status=details['status'])
  event(label,eid,'targeted proof check',reason+' Printed at '+label+'.')
 credit=scope+' '+WHO+' reconstructed the arguments; distinct methods and source checks in '+rec+'. '
 if n in [50,51,52,55,56,62,66]:credit+=BASE+'word_standalone independently derived the comparison, sphere and continuum obstruction. '
 if 50<=n<=56 or n==62:credit+=BASE+'blind_words contributed the ordered-letter proof and support test with prior method awareness disclosed. '
 if n in [50,52,55,56,59,66]:credit+='Earlier AI work: Hexagon 2611.01042v1, Proposition labelled prop:M6 and the paragraph on the five-element monoid. '
 credit+='Earlier AI material: '+(', '.join(e+' '+str(old[e].get('model'))+' '+str(old[e].get('run'))+' '+str(old[e].get('date')) if e in old else e+' '+S[e]['source'] for e in ids) or 'supporting construction for this section')+'. No priority claim.'
 prov.append(dict(statement=what,role='uses',names=names,sources=sources,locators=loci,new_and_whose=credit,read='Statement-level access, versions and limits: '+rec+'.',checked_by=WHO,checked_at=NOW))
 tiers.append(dict(printed_label=label,tier='a' if o=='k' else 'd',scope=title,human_inputs_access='a: '+rec,basis=scope,search_record=rec))
 event(label,';'.join(ids) or label,'targeted proof check',scope+' '+rec)
 status.append(label+'|'+o+'|'+scope)
 notes.append('- '+what+' — '+st+'. '+scope+' '+loci)
 if o!='k':leads.append(scope.rstrip('.')+r' (proved, \ref{'+label+r'}, p.~\pageref{'+label+'}).')

for n,test in {50:'Table and triviality of the group.',51:'Transposed nilpotent ideal calculation.',52:'Independent right resolution; transpose to obtain the left one.',55:'Signed comparison of the bar cycles. The dual cochains were separately checked by root.',56:'Circle and joins, interpreted in chronological order.',62:'Product and continuum for the simply connected sphere target only.',66:'Six-arrow counterexample and failure of sequential presentation. The minimum is proved separately.'}.items():
 event(labels[n],labels[n],'independent re-proof',test+' See records/independent_word_standalone/word_standalone.tex.',BASE+'word_standalone','2026-12-10T10:38:07Z')
for n,test in {51:'Ring table.',52:'Normalized ranks and ordered-word contraction.',55:'Chain and cocycle identities.',56:'Ordered-letter alternative proof.'}.items():
 event(labels[n],labels[n],'used and rechecked in this run',test+' Prior hints disclosed. See records/independent_s2_review/COMPARISON.md.',BASE+'blind_words','2026-12-10T10:36:24.014213Z')
for n,file,test in [(50,'BRANCHING','Full associativity tables through four extra letters.'),(54,'BRANCHING','Block kernels, invariant factors and negative controls.'),(59,'MASSEY','Integral triple-product supports and wrong sign controls.')]:
 event(labels[n],labels[n],'computation or formal certificate',test+' records/residue/'+file+'.json',WHO,json.loads((A/(file+'.json')).read_text())['at'])
s=B/'code/build_statement_status.py';v=s.read_text();marker='\n"""\n\ndef read(path):';assert marker in v
updates={s:v.replace(marker,'\n'+'\n'.join(status)+marker,1),dest:body}
def edit(p,a,b):
 t=updates.get(p) or p.read_text()
 assert t.count(a)==1,a
 updates[p]=t.replace(a,b,1)
t=B/'TOME.tex'

edit(t,r'\input{chapters/bounded_patches}',r'''\input{chapters/bounded_patches}
\input{chapters/word_tests}''')
anchor=r'\noindent\textit{Representatives and finite tests.}'
edit(t,anchor,r'\noindent\textit{Words, spheres and countability.}'+'\n'+'\n\n'.join(leads)+'\n\n'+anchor)
edit(t,"the smallest monoid bases with Distler's census.",r'''the smallest monoid bases with Distler's census.
We construct sphere representatives for the resolutions of Sweeney
and their extensions. Miller's theorem excludes smaller group
examples. Six arrows suffice to prevent sequential presentation
on finite tests for the two-sphere.''')
edit(t,"bases against Distler's census. Levy's",r'''bases against Distler's census. A six-arrow monoid detects failure
of sequential presentation for the two-sphere, and none smaller
does. Levy's''')
edit(B/'chapters/strict_paths.tex','category by restricting to tori.',r'''category by restricting to tori. Determine the smallest finite
test with uncountably many maps to the two-sphere.''')
bib=B/'TOME_references.bib'
updates[bib]=bib.read_text().replace('Theorem C, printed page 40,','Theorem A, p. 39, and Theorem C, printed page 40,')+'\n'+(W/'WORD_REFERENCES.bib').read_text()
for n in range(50,67):print(n,labels[n],len(ms[n-50][4]))
print(len(admitted),len([e for e in admitted if e in lib]))
assert len(admitted)==28
R.mkdir(exist_ok=True)
for d in [W,V]:shutil.copytree(d,B/'records'/d.name,dirs_exist_ok=True)
for p,a in updates.items():p.write_text(a)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv'],[inv,prov,tiers,events]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## Word cycles and countability — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(R/'INHERITED.json',dict(available=old,entry_evidence={e:{k:v for k,v in u.items() if k!='text'} for e,u in S.items()}))
js(R/'WORDS_RECEIPT.json',dict(at=NOW,who=WHO,numbered=len(tiers),labels=labels,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256=sha(dest)))
print(NOW,len(inv),len(tiers))


