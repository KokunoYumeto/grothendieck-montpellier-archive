from pathlib import Path
from datetime import datetime,timezone
import csv,json,re,shutil,hashlib
B=Path(__file__).resolve().parents[1];H=Path('/tmp/SERIES_BOOK_VI');R=B/'records/compact'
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
dest=B/'chapters/compact_tests.tex'
assert not dest.exists()
assert sha(H/'independent_patch_review/PATCHES_BLIND.md')=='6e4b9c40f30f85c204d59ea5b80f274b17b60a5cb193b3d7e58c2943dc9bf604'
inv,prov,tiers,events=[rows(B/name) for name in ['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv']]
assert len(inv)==4901 and len(tiers)==203
idx={x['source_id']:x for x in inv if x['source']=='index'}
lib={x['eid']:x for x in rows(I/'LIBRARY.tsv')}
def link(eid):
 a=lib[eid];return r'\resultslibrary{'+a['library_number']+'}{'+a['url'].replace('#',r'\#')+'}'

from collections import defaultdict
def draft(n):return next(A.glob('%02d_*.tex'%n)).read_text().strip()

W=H/'independent_split_review';V=H/'independent_envelope_review'
assert sha(V/'independent-freeze.tex')=='37985c02e673fd29559b565a4a92c9f9ce6df69a5a9ff18ea1c8f3e0134900e3'
def q(n):return (V/n).read_text().strip()
p17=(A/'17_envelope.tex').read_text().replace('Consequently '+r'\([X,S^3]\)',r'''We can choose \(\dim K\leq d+1\) if \(d\geq2\) and homology
vanishes above \(d\). For arbitrary CW targets the same conclusions
hold with \([X,Y]\) replaced by the set \([X,Y]_0\) of classes
inducing the trivial homomorphism on fundamental groups.
Consequently \([X,S^3]\)''').replace('finite CW model','finite CW model').replace('The\ncountability assertions follow',r'''There is at most one dimension
of extra cells since a torsion generator needs just one relation.

For a connected CW target the classes inducing the trivial
homomorphism are precisely those with lifts to the universal cover.
Two lifts yield the same free class downstairs exactly when
their classes differ by a deck transformation. In fact lift a
homotopy starting at the first lift and compare its endpoint to
the second: one deck transformation suffices by connectedness
and uniqueness of lifts
\cite[Propositions~1.33 and~1.39, pp.~61 and~71]{Hatcher2002}.
The corresponding action on \([K,\widetilde Y]\) commutes
with restriction. Passing to orbit sets preserves both
surjectivity and bijectivity. Take disjoint unions over target
components. This also follows from the universal property of
Quillen's plus construction
\cite[Chapter~IV, Theorem~1.5(2) and Lemma~1.6, p.~5 of the chapter PDF]{WeibelKBook}.

The countability assertions follow''')
assert 'deck transformation' in p17

alt=q('ENVELOPE_ALTERNATIVE.tex').split(r'\begin{proof}',1)[1].split(r'\begin{corollary}')[0]
alt=r'''\begin{proof}[A direct proof by changing fillings]
Choose a bound \(d\geq2\) as in the statement.'''+'\n'+alt
p17v=(A/'17_variant.tex').read_text().replace('pp.~183--185','pp.~183--187').replace(r'\cite[Example~4.46, p.~378]{Hatcher2002} in countably many',r'''of \cite[Example~4.46, p.~378]{Hatcher2002}, extended to countably many''').replace('coordinates has contractible total space.',r'''coordinates, has contractible total space. To see that this
is still a bundle, use the chart where a specified coordinate
is nonzero and multiply on the right by a unit quaternion to
make that coordinate positive real. The formula and its inverse
are continuous on every finite stage and hence in the CW
topology, including after forming the product with \(S^3\).''').replace('Indeed each sphere map','Every sphere map').replace('fibre is equivalent to the loop space of the base.',r'''fibre is weakly equivalent to the loop space of the base
\cite[Propositions~4.66 and~4.22, pp.~408 and~357]{Hatcher2002}.''')
p18=draft(18).replace(r'\dim A\leq n_c+1',r'\dim A\leq n_c').replace('the dimension restriction follows from\n'+r'Proposition~\ref{prop:word-domination}.',r'''for countability alone use injectivity on the \(n_c\)-skeleton.
Indeed, when extending a homotopy relative to its ends over every
cell of dimension \(d>n_c\), the obstruction lies in
\(\pi_d(Y_c)=0\). For \(n_c=0\) every map to the connected
component is freely null. For bijectivity we use one more
dimension as in Proposition~\ref{prop:word-domination}.''')

ap=q('TEST_COMPARISON_NOTE.tex');p18+='\n\n'+r'\paragraph{Comparing two truncated targets.}'+'\n'+ap[ap.index('Let '):].replace(r'\end{lemma}','')
p19=draft(19).split('The finiteness of the generating tuple matters.')[0].replace('equivalence.\n'+r'\end{lemma}',r'''equivalence. The same holds if in every corresponding pair of
components at least one of the fundamental groups is finitely
generated.
\end{lemma}''').replace('Take a generating tuple',r'''If \(H\) is finitely generated, Lawson's argument
\cite[item~(2)]{Lawson2011} applies: test at a bouquet with one
circle for each generator of \(H\). The image of \(u\) contains
a conjugate generating tuple, hence is all of \(H\). Here is
the argument when it is \(G\) that is finitely generated.

Take a generating tuple''')
p20=draft(20).replace(r'p.~219','p.~220').replace('obstruction. It is decisive.',r'''obstruction. It is decisive
\cite[Chapter~V, ms.~51--52]{GrothendieckFreeTests}.''').replace('are\nhomomorphisms',r'''are
homomorphisms''').replace('up to conjugacy. To see this,',r'''up to conjugacy
\cite[Proposition~1B.9, p.~90 and Proposition~4A.2, p.~422]{Hatcher2002}.
To see this,''')

p21=draft(21).replace('proves the asserted global isomorphism,',r'''proves the asserted global isomorphism,''')+r'''
\paragraph{A construction of the section by elements.}
Equivalently, the category of elements on the finite full set
of tests in the proof is finite and filtered. An object is
represented at a stage, and two such choices map to a common
one; equality of parallel restrictions is witnessed by a
transition, giving a coequalizing arrow of elements. Take a
cocone over its identity diagram, possible by successively
taking common targets and coequalizing finitely many arrows.
If its vertex is \((T,t)\), its arrows assign to each
\((A,a)\) a map \(A\to T\) pulling \(t\) back to \(a\).
Compatibility is exactly naturality of a section, giving the
same idempotent argument. In particular the two conditions in
Theorem~\ref{thm:compact-flat} apply to any invariant restriction
of this constant presentation.
'''
def split(n):return (W/('SPLIT_'+n+'.tex')).read_text()
pm=split('MAIN');pmo=pm.index(r'\subsection{Detecting')
pa=split('ALTERNATIVES');pao=pa.index(r'\paragraph{A direct presentation')
body='\n\n'.join(x.strip() for x in [p17,alt,p17v,p18,p19,p20,pm[:pmo],pa[:pao],draft(22),p21,pm[pmo:],pa[pao:],split('CREDIT')])+'\n'
ms=list(re.finditer(r'\\begin\{(lemma|proposition|theorem|corollary|counterexample)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',body,re.S));assert len(ms)==12,len(ms)


human={
'P':('Hatcher; Quillen','Hatcher2002; WeibelKBook','Hatcher 4.40 p. 374, 4.73 p. 417 and 4C.1 pp. 429–430; Quillen plus property, Weibel IV Theorem 1.5(2) and Lemma 1.6 p. 5.'),
'K':('Kirby; Melvin; Teichner','KirbyMelvinTeichner2012','Theorem 3 p. 163, proof §3 pp. 183–187.'),
'H':('Hatcher','Hatcher2002','Propositions 1.33 and 1.39 pp. 61, 71; Example 4.46 p. 378; Propositions 4.22 and 4.66 pp. 357, 408.'),
'F':('Hatcher','Hatcher2002','Theorems 2C.1 and 2C.5 pp. 177 and 182; Proposition A.1 p. 520.'),
'L':('Lawson','Lawson2011','MathOverflow answer 55428, item (2), 14 February 2011.'),
'A':('Hatcher','Hatcher2002','Proposition 1B.9 p. 90, Propositions 4A.1–2 pp. 421–422.'),
'G':('Grothendieck','GrothendieckFreeTests','Montpellier 157-2, Chapter V, manuscript pp. 51–52, scans 053–054.'),
'R':('Hatcher','Hatcher2002','Theorem 3.19 p. 220, real projective space.'),
'C':('Arlin; Christensen','ArlinChristensen2019','arXiv:1910.04141v3, Theorem 2.1 and proof, pp. 4–5.'),

'W':('Wofsey; Antolín-Camarena','Wofsey2013MO; AntolinCamarena2013MO','MathOverflow comment 315895 on 122643 and answer 122693; related finiteness and groupoid tests.'),
'T':('The Stacks Project Authors','StacksInd05PW','Remark 4.22.4, Tag 05PW.'),
'S':('Chachólski; Scherer','ChacholskiScherer2001','Theorem 26.8 and Corollary 26.9, pp. 59–63.'),
'V':('Hovey','Hovey1999','Corollary 1.2.6 p. 11 and Theorem 1.2.10(ii) p. 13; Theorem 3.6.7 pp. 98–99 for the geometric argument.'),
'B':('Brown; Henry','Brown1992Rewriting; Henry2026Rewriting','Brown §3 pp. 144–148; Henry Construction 4.2, Proposition 4.4, Lemma 4.6 pp. 11–14.')}
spec=[
('r','PHK',r'One finite simply connected source suffices for all free classes acting trivially on fundamental groups when integral homology is finite in extent and finitely generated.'),
('o','FA',r'Countability on all finite categories is equivalent to a countable model on finite CW tests with separately truncated components.'),
('r','LA',r'Finite generation on either side of each matched pair of components suffices for free tests to detect weak equivalences.'),
('r','FR',r'A two-arrow category already violates compactness, although the fundamental groups of finite-category nerves are finitely presented.'),
('r','AC',r'Finite supports and parity correction identify all finitely generated source tests for two infinite finitary alternating groups.'),
('r','GCA',r'The two set-valued restrictions fail conservativity, faithfulness and fullness.'),
('k','C',r'Arlin and Christensen prove that no small set of unpointed tests jointly reflects isomorphisms.'),
('o','AW',r'Finite representatives correspond precisely to finite unions of classifying spaces of finite groups.'),
('o','ST',r'Products and one lifting condition on parallel pairs characterize invariant restrictions on bounded categories.'),
('o','VST',r'Localization identifies the bounded restrictions above the finite domain and gives the enlarged-universe equivalence.'),
('r','T',r'A common finite bound on all stages forces a constant finite presentation with the same bound.'),
('o','BVT',r'For stage bound \(\mu\), invariance below \(\kappa\) forces global ind-groupoid completion exactly when \(\mu^+<\kappa\).')]

original={
'E:S2COUNT:CD:boundedhomology':(67,r'Kill first homology with finitely many disks, take the plus construction, then a finite model. The suspension and orbit proof is supplied as well.'),
'E:S2COUNT:CD:alltargets':(68,r'The six-arrow test bounds each component. Countably many selected maps and then homotopies generate the countable model. No uniform bound or countability of fundamental groups is assumed.'),
'E:S2COUNT:CD:anchoring':(69,r'The first coordinates of a lifted tuple fix a generating system up to inner conjugation in the source. The spare coordinate proves surjectivity.'),
'E:CATHOT:F.1':(70,r'The face poset models a finite type, finite two-skeleta present fundamental groups, and the projective-space identity is not seen at any finite stage.'),
'E:FINMON:F:noncompact':(70,r'In degree \(r+1\) the identity cannot act through the zero group of the \(r\)-skeleton; the union is the homotopy colimit.'),
'E:S2COUNT:CD:largegroups':(71,r'Each finitely generated image has finite support and a spare transposition corrects parity. The proof treats surjectivity and injectivity of the comparison separately.'),
'E:CATHOT:F.2':(72,r'The shift fixes zero and misses a transposition; one finite cycle conjugates all images of each finitely generated source. Both restrictions act as the identity.'),
'E:CATHOT:F.3':(72,r'The inverse of the comparison from a countable subgroup is natural. An inducing map would inject an uncountable group into a countable one already by the circle test.'),
'E:SA32:A-SA32-100262':(72,r'Montpellier 157-2, scans 053–054: the preliminary conservativity claim is false. The stated basepoint reservation is decisive; fullness also fails by a separate cardinal argument.'),
'E:CATHOT:F.4':(73,r'The construction of Arlin and Christensen uses a regular cardinal above all tested groups. A spare set extends each required partial bijection inside the same small universe.'),
'E:S2COUNT:CD:finiterepresentative':(74,r'Two families of finite posets exclude infinite fundamental groups and all higher homotopy groups by counting cover relations. Yoneda identifies the representative and Euler characteristic settles the finite CW case.'),
'E:S2COUNT:TASK.C2':(74,r'The sequential criterion, the countable model theorem and the finite classification decide both kinds of representing object, including the empty target.'),
'E:FINMON:F:B8':(75,r'At the finite bound the four-vertex integral realizes the chosen zigzag and collapses by a nerve equivalence. This supplies the equalizer lift without any global invariance assumption.'),
'E:INDLOCAL:B.8':(76,r'The two pullback conditions classify all bounds, with the category of simplices and horn filling identifying the localization above the finite case.'),
'E:INDLOCAL:B.5':(76,r'Left Kan extension takes the localized filtered presentation to a filtered colimit of representables and its counit is invertible. The larger index universe is necessary in the global assertion.'),

'E:INDLOCAL:B.9':(77,r'A common stage records all identifications. The resulting idempotent is represented by a strict idempotent power, and the two restriction conditions apply to the finite output.'),
'E:FINMON:F:B9':(77,r'The finite elements category supplies a compatible section; the fixed-arrow subcategory splits the chosen power, including when there are no arrows.'),
'E:S2COUNT:CD:uniformfinite':(77,r'Full faithfulness of the ind-embedding on the finite collection of tables upgrades the restricted retract to the original global presentation. This is the duplicate of E:FINMON:F:B9.'),
'E:INDLOCAL:B.7':(78,r'Both directions including the boundary \(\kappa=\mu^+\) are proved. The inversion construction distinguishes left from right inverses and completes the target for injectivity.'),
'E:S2COUNT:CD:boundedtests':(78,r'A fixed word and its optional cuts organize the simplicial extension. The two-stage factorization comparison supplies a genuine ind-inverse, not merely agreement on bounded tests.')}
components={71:[70],72:[70,71],76:[75],77:[75]}
parts={'E:S2COUNT:TASK.C2':[68],'E:INDLOCAL:B.8':[75]}
for n,m in reversed(list(enumerate(ms,67))):
 links=[link(e) for e,a in original.items() if a[0]==n and e in lib and lib[e]['library_number'] and link(e) not in body]
 if links:body=body[:m.end()]+'\n'+'\n'.join(links)+body[m.end():]
ms=list(re.finditer(r'\\begin\{(lemma|proposition|theorem|corollary|counterexample)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',body,re.S));assert len(ms)==12,len(ms)
def event(label,eid,t,why,who=WHO,at=NOW):
 events.append(dict(statement_id=label,date=at,who=who,type=t,outcome=why,original_statement_id=eid))
units={u['id']:u for l in open(I/'LIBRARY_UNITS.jsonl') for u in [json.loads(l)] if u['id'] in original}
old={e:{k:u.get(k) for k in ['id','run','model','date','checks','title','line','same_as']} for e,u in units.items()}
S={u['eid']:u for u in rows(I/'ENTRIES_TOME.tsv') if u['eid'] in original}
assert len(S)==len(original)
labels={i:m[3] for i,m in enumerate(ms,67)};notes=[];leads=[];status=[];admitted={}
rec='records/compact/COMPARISON.md'
for n,m in enumerate(ms,67):
 env,title,label,stmt=m.groups();labels[n]=label
 o,h,scope=spec[n-67];names,sources,loci=['; '.join(v) for v in zip(*(human[k] for k in h))]
 ids=[e for e,a in original.items() if a[0]==n]
 st='known, cited' if o=='k' else 'proved'
 what=env.capitalize()+' 4.'+str(n)+' ['+label+']'
 section=re.findall(r'\\section\{([^}]+)\}',body[:m.start()])[-1]
 check=WHO+' '+NOW+' targeted proof check. '+scope+' See '+rec+' and records/compact/INHERITED.json for prior checks and comparisons.'
 data=dict(statement=stmt.strip(),place='Chapter 4, '+section,printed_label=label,status=st,checks=check,credited_to=names if o=='k' else 'ours; inputs: '+names+'; comparison: '+rec,reason=scope,processing_state='mathematics admitted; production tracked separately',source_title=title,printed_components=label)
 inv.append(dict(row_id='B-PRINTED-CH4-'+str(n),source='printed statement',source_id=label,kind=env,**data))
 for eid in ids:
  assert not idx[eid]['status']
  _,reason=original[eid];details=dict(data,reason=reason)

  if eid in ('E:SA32:A-SA32-100262',):
   details.update(status='false as stated, with the counterexample and the corrected statement')
   event(label,eid,'refuted, with the refined statement’s id','The proposed conservativity fails; corrected by thm:free-permutation-failure. Full faithfulness was a question.')
  ks=parts.get(eid,components.get(n,[]))
  details['printed_components']='; '.join([label]+[labels[k] for k in ks])
  if ks:details['statement']+='\n'+'\n'.join(ms[k-67][4].strip() for k in ks)
  details['checks']+=' '+reason
  idx[eid].update(details);admitted[eid]=dict(row=idx[eid]['row_id'],label=label,status=details['status'])
  event(label,eid,'targeted proof check',reason+' Printed at '+label+'.')

 credit=scope+' '+WHO+' checked the indicated proofs and source distinctions. '
 if n in (67,68,69):credit+=BASE+'finite_homology contributed the direct proof with disk fillings, dimension refinements and comparison. '
 if n in (74,78):credit+=BASE+'boundedsplit supplied a separate derivation, finite controls and alternatives. '
 if n in (71,72):credit+='The countable stabilizer check also occurs in E:DER_EDITORS_ANSWERS:V.10, Claude Fable 5.2, max. '
 credit+='Earlier AI material: '+(', '.join(e+' '+str(old[e].get('model'))+' '+str(old[e].get('run'))+' '+str(old[e].get('date')) if e in old else e+' '+S[e]['source'] for e in ids) or 'supporting construction for this section')+'. No priority claim.'
 prov.append(dict(statement=what,role='uses',names=names,sources=sources,locators=loci,new_and_whose=credit,read='Statement-level access, versions and limits: '+rec+'.',checked_by=WHO,checked_at=NOW))
 tiers.append(dict(printed_label=label,tier='a' if o=='k' else 'd',scope=title,human_inputs_access='a: '+rec,basis=scope,search_record=rec))
 event(label,';'.join(ids) or label,'targeted proof check',scope+' '+rec)
 status.append(label+'|'+o+'|'+scope)
 notes.append('- '+what+' — '+st+'. '+scope+' '+loci)
 if o!='k':leads.append(scope.rstrip('.')+r' (proved, \ref{'+label+r'}, p.~\pageref{'+label+'}).')


for n,s in [(67,'Finite source and simply connected target, prior to strengthening.'),(68,'Equivalence and the countable model, prior to refining the dimension bound.')]:
 event(labels[n],labels[n],'independent re-proof',s+' See independent_envelope_review/freeze.txt.',BASE+'finite_homology','2026-12-10T11:14:57Z')
for n,s in [(74,'Linear cover count versus quadratic sphere rank, finite representative classification.'),(78,'Spare reverse letters, normal words and a compatible extension, sharp cardinal threshold.')]:
 event(labels[n],labels[n],'independent re-proof',s+' See independent_split_review/FREEZE.txt.',BASE+'boundedsplit','2026-12-10T10:44:19Z')
 event(labels[n],labels[n],'computation or formal certificate',('Poset orders and homology counts.' if n==74 else 'Reduction and faces with optional cuts.')+' See independent_split_review/controls.json.',BASE+'boundedsplit',datetime.fromtimestamp((W/'controls.json').stat().st_mtime,timezone.utc).isoformat())
s=B/'code/build_statement_status.py';v=s.read_text();marker='\n"""\n\ndef read(path):';assert marker in v
updates={s:v.replace(marker,'\n'+'\n'.join(status)+marker,1),dest:body}
def edit(p,a,b):
 t=updates.get(p) or p.read_text()
 assert t.count(a)==1,a
 updates[p]=t.replace(a,b,1)
t=B/'TOME.tex'


edit(t,r'\input{chapters/word_tests}',r'''\input{chapters/word_tests}
\input{chapters/compact_tests}''')
marker=r'\noindent\textit{Words, spheres and countability.}'
edit(t,marker,r'\noindent\textit{Free classes and bounded tests.}'+'\n'+'\n\n'.join(leads)+'\n\n'+marker)
edit(t,'on finite tests for the two-sphere.',r'''on finite tests for the two-sphere. The absence of basepoints
in Grothendieck's Chapter~V obstructs conservativity, faithfulness
and fullness. We use the permutation method of Arlin and Christensen
and the plus construction of Quillen to compare unbased tests.''')
edit(t,"does. Levy's connective theorem",r'''does. The permutation argument of Arlin and Christensen explains
the failure of unbased tests in Grothendieck's Chapter~V.
Levy's connective theorem''')
edit(B/'chapters/strict_paths.tex','test with uncountably many maps to the two-sphere.',r'''test with uncountably many maps to the two-sphere. Resolve
the question about free classes in Chapter~V.''')
bib=B/'TOME_references.bib'
updates[bib]=bib.read_text()+'\n'+(W/'SPLIT_NEIGHBORS.bib').read_text()+r'''
@misc{Lawson2011,author={Lawson, Tyler},title={Answer to {Counterexamples in algebraic topology?}},
 year={2011},url={https://mathoverflow.net/a/55428},note={MathOverflow, answer 55428, item (2), 14 February 2011},keywords={verified}}
@article{KirbyMelvinTeichner2012,author={Kirby, Robion and Melvin, Paul and Teichner, Peter},
 title={Cohomotopy sets of 4-manifolds},journal={Geometry and Topology Monographs},volume={18},
 year={2012},pages={161--190},doi={10.2140/gtm.2012.18.161},url={https://msp.org/gtm/2012/18/gtm-2012-18-009s.pdf},keywords={verified}}

@misc{ArlinChristensen2019,author={Arlin, Kevin and Christensen, J. Daniel},
 title={Detecting isomorphisms in the homotopy category},year={2023},
 howpublished={arXiv:1910.04141v3},url={https://arxiv.org/pdf/1910.04141v3},note={Version of 8 August 2023; Theorem 2.1, pp. 4--5},keywords={verified}}
@misc{GrothendieckFreeTests,author={Grothendieck, Alexander},title={Les D\'erivateurs, chapitre V},
 howpublished={Montpellier 157-2, manuscript pp. 51--52, scans 053--054},url={https://grothendieck.umontpellier.fr/157-2.pdf},keywords={verified}}
'''
ps=B/'chapters/bounded_patches.tex'
updates[ps]=ps.read_text().replace(r'1.2.10(ii), pp.~12--13',r'1.2.10(ii), pp.~11 and 13')
for x in prov:x['locators']=x['locators'].replace('Corollary 1.2.6 and Theorem 1.2.10(ii), pp. 12–13','Corollary 1.2.6 and Theorem 1.2.10(ii), pp. 11 and 13')

hi,ha,rf=[rows(B/p) for p in ('HIS_PASSAGES.tsv','HIS_ALIGNMENTS.tsv','READING_FLAGS.tsv')]
cm=dict(id='free-tests',cote='157-2',page_file='157-2_scan054.tex')
hi.append(dict(cm,first_line='4',last_line='20',why='The restricted Yoneda formula, proposed conservativity, reservation about basepoints and question of full faithfulness occur together. Both manuscript pages were inspected.',commentary=r'''The basepoint path permits one simultaneous conjugation on a given connected test. Different finite tests need not admit a common conjugator. Theorem~\ref{thm:free-permutation-failure} exhibits that failure and treats fullness separately.'''))
ha.append(dict(cm,french_first_line='4',french_last_line='20',english_first_line='4',english_last_line='20',why='Same display, reservation and question; both selections checked against the supplied pages.'))
for x in ('12','18'):rf.append(dict(cote='157-2',page_file='157-2_scan054.tex',line=x,transcription_has=r'\(=\)',likely_reading='même (abbreviated)',why='The paired short strokes are consistent with a repeated intensifier, not an equality in the prose. The supplied English also uses an intensifier. Original kept.',how_sure='possible'))
for n in range(67,79):print(n,labels[n])
print(len(admitted),len([e for e in admitted if e in lib]))
assert len(admitted)==20
R.mkdir(exist_ok=True)
for d in [W,V]:
 for f in d.iterdir():
  if f.is_file() and f.suffix not in ('.pdf','.aux','.log','.out','.bbl','.blg'):
   out=B/'records'/d.name/f.name;out.parent.mkdir(exist_ok=True)
   if not out.exists() or sha(out)!=sha(f):shutil.copy2(f,out)
for name,a in [('HIS_PASSAGES.tsv',hi),('HIS_ALIGNMENTS.tsv',ha),('READING_FLAGS.tsv',rf)]:save(B/name,a)
for p,a in updates.items():p.write_text(a)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv'],[inv,prov,tiers,events]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## Free classes and bounded restrictions — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(R/'INHERITED.json',dict(available=old,entry_evidence={e:{k:v for k,v in u.items() if k!='text'} for e,u in S.items()}))
js(R/'COMPACT_RECEIPT.json',dict(at=NOW,who=WHO,numbered=len(tiers),labels=labels,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256=sha(dest)))
print(NOW,len(inv),len(tiers))


