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




V=B/'records/finite20';V.mkdir(exist_ok=True);F=B/'records/independent_finite49_review';G=B/'records/independent_next_categorical'
D=B/'chapters/finite_models.tex';assert not D.exists()
L={a['eid']:a for a in rows(I/'LIBRARY.tsv')}
orig={a['source_id']:a for p in [G,F] for a in rows(p/'comparison.tsv')}
assert len(orig)==52
xrefs={e:a.get('printed_labels',a.get('printed_label')).split(',') for e,a in orig.items()}
xrefs['E:FINMON:A:atiyah'].append('lem:finite-cyclic-obstruction')
xrefs['E:FINMON:A:representation'].append('lem:bounded-KU-filtration')
xrefs['E:FINMON:lem:C-torsion-support']=['lem:finite-torsion-support']
xrefs['E:FINMON:thm:C-poset49']+=['lem:finite-torsion-support','subsec:poset-support-test']
xrefs['E:CATHOT:G.17']+=['par:unrestricted-finite-models']
head=r"""\chapter{Finite categories as models of spaces}
\label{chap:finite-models}

A finite category can encode infinitely many cells by repeating
arrows. The restrictions on these repetitions come from its
finite groups. They control both the fundamental group and the
products of cohomology classes. For the real projective plane
the least counts of objects and arrows are $(3,9)$ for categories
and $(13,49)$ for posets. No finite monoid realizes it.

\begin{enumerate}
\item In a finite category the powers of each endomorphism eventually
form a group. If the classifying space has finite dimension up to
homotopy, a line bundle on a finite lens space detects any nontrivial
image of this cyclic group, contradicting nilpotence.
\item Thus collapsing strongly connected components preserves
fundamental groups. The small acyclic presentations that result
force nine arrows for the projective plane. For posets a
two-cycle detecting torsion forces at least three times as many
edges as vertices, less three.
\item In a monoid the minimal ideal factors over a group.
At small orders the two augmentation kernels and the ring
outside this ideal determine the homology needed for the
two- and three-spheres.
\item Bounded integral cohomology gives vanishing on skeleta
of powers of rank-zero classes. A proper action associated to the
image in the fundamental groupoid supplies one bundle detecting all
the vertex groups, even when no faithful linear representation is
available.
\item For cohomology over a field we induce diagrams from the
groups at split idempotents. The kernels in the resulting simple
quotients involve strictly larger principal ideals. This makes a
uniform power of the restriction kernel vanish.
\end{enumerate}
"""
body=head+(F/'joint.tex').read_text().split('ChatGPT Pro mode.\n',1)[-1]
def sub(a,b):
 global body
 assert body.count(a)==1,a[:118]
 body=body.replace(a,b)
sub('We count identity arrows.',r'''We count identity arrows. Write $U(M)$ for the group with generators
$[m]$ and relations $[1]=1$ and $[mn]=[m][n]$. These are the
edge and triangle relations in the nerve, so $U(M)=\pi_1(BM)$.
An acyclic category here has no nonidentity endomorphism and no
isomorphism between distinct objects.''')
sub(r'Theorem~4.7]',r'Theorem~4.7, p.~321]')
sub('projective bundle calculation.',r'''projective bundle calculation
\cite[Proposition~2.24, p.~66]{HatcherVBKT2017}.''')
sub('By the Thom exact sequence and',r'''By the Thom exact sequence and'''+r'''
\cite[pp.~113--114]{HatcherVBKT2017}'''.replace('and\n',''))
sub(r'''By the Thom exact sequence and
\cite[pp.~113--114]{HatcherVBKT2017}''',r'''By the Thom exact sequence
\cite[pp.~113--114]{HatcherVBKT2017} and''')
sub('the prime-power cyclotomic polynomial at one.',r'''the prime-power cyclotomic polynomial at one. Indeed
$\Phi_{p^a}(T)=\sum_{i=0}^{p-1}T^{ip^{a-1}}$.''')
sub('This contradicts the nilpotence just proved.',r'''This contradicts the nilpotence just proved.

Alternatively, by Atiyah's completion theorem the character on
$BC_q$ is the image of the corresponding character in the
completed representation ring
\cite[Proposition~6.11 and Theorem~7.2, pp.~45--46]{AtiyahCharacters}.
The map from the representation ring is injective because $C_q$ is
a $p$-group. A nilpotent difference would therefore be nilpotent
before completion. Evaluation at a generator sends it to the
nonzero complex number $\zeta_q^r-1$. This gives the contradiction
directly.''')
sub('the latter having finite\nfundamental group.',r'''the latter having finite
fundamental group. In particular the proposed sufficiency of a
finite fundamental group \cite[Conjecture~7.1, p.~17]{BenBassatFiniteModel}
fails even in dimension two.''')


sub(r'''We use the two-dimensional case of the model of Carcac\'ia-Campos
\cite[Theorem~6.2]{CarcaciaCamposFiniteModel}.''',r'''We use Tanaka's three-object model, in the general construction
of Carcac\'ia-Campos \cite[Theorem~6.2 and Figure~5,
pp.~24--25, with the attribution on p.~24]{CarcaciaCamposFiniteModel}.''')
sub('the acyclic category just obtained.',r'''the acyclic quotient of
Theorem~\ref{thm:finite-acyclic-collapse}.''')
sub('Example~8.2]',r'Example~8.2, pp.~13--14]')
sub('Corollary~2.15]',r'Corollary~2.15, p.~7]')
sub('Theorem~5.7]',r'Theorem~5.7, p.~17]')
sub('Theorem~5.10]',r'Theorem~5.10, p.~20]')
sub('Theorem~10.1]',r'Theorem~B, p.~40 and Theorem~10.1, pp.~84--85]')
sub(r'\cite{SullivanMiller1985Correction}',r'\cite[pp.~605--609]{SullivanMiller1985Correction}')
sub('and formulas (4.5)--(4.6)]','and formulas (4.5)--(4.6), pp.~14--16]')
sub(r'Theorem~2.7 and Corollary~2.8]',r'Theorem~2.7 and Corollary~2.8, p.~7]')
sub('by Bott periodicity and',r'''by Bott periodicity
\cite[Theorem~2.11 and Corollary~2.12, pp.~54--55]{HatcherVBKT2017}
and''')
sub('This record accompanies the count as '+r'\texttt{seven.tsv}.','The multiplication can thus be recovered without any group labels.')
start=body.index('\\begin{theorem}\n\\label{thm:finite-projective-poset}')
middle=body.index('Suppose $K$ is the order complex',start)
end=body.index('The induced subposet on the support',middle)
endintro=body.index('\\begin{proof}',start)
swap=body[start:endintro]
body=body[:start]+r'''\begin{lemma}[A small support for the integral Bockstein]
\label{lem:finite-torsion-support}
Let $K$ be a finite simplicial complex with nonzero $p$-torsion
in the first integral homology group. Some connected two-dimensional
subcomplex $L$ has $v$ vertices and at least $3v-3$ edges, and
the full subcomplex of $K$ on these vertices still has $p$-torsion
in degree one.
\end{lemma}
\begin{proof}
'''+body[middle:end].replace('Suppose $K$ is the order complex and $p$ divides the order of the\ntorsion subgroup. ','')+r'''The connecting homomorphism is natural and the image in $K$
is nonzero. It therefore remains nonzero at the intermediate
stage of the full subcomplex on these vertices.
\end{proof}

'''+swap+body[endintro:middle]+r'''Apply Lemma~\ref{lem:finite-torsion-support} to the order
complex at any prime divisor of the order of the torsion subgroup.
'''+body[end:]
support=(B/'records/paths/support49_root.tex').read_text()
support=support[support.index(r'\subsection'):support.index('To turn this estimate')]
sub(r'\subsection{Bounded cohomology and images of finite subgroups}',support+r'''
This gives a separate proof of the vertex input in
Theorem~\ref{thm:finite-projective-poset}. The remaining
inequality is the one in Lemma~\ref{lem:finite-torsion-support}.

\section{Vanishing in high degrees and finite subgroups}''')
sub(r'\subsection{Local groups detect nilpotence}',r'''\section{Local groups detect nilpotence}
\label{sec:local-detection}''')


sub('Finite quotients are detected by their regular representations.',r'''There is also a completion proof at this step. On each finite
odd lens skeleton of $BC_q$ the reduced complex $K^0$ is a
finite $p$-group for $q$ a power of $p$. Indeed the successive
quotients of the ideal $(t)$ by its powers in the displayed lens
ring are cyclic of order dividing $q$ by the binomial relation.
The ring exhausts $K^0$ because $K^1(\mathbb{CP}^N)=0$ by
the even cell filtration. Thus localization at $p$ detects
vanishing on this ideal. The same power is zero integrally on
every such skeleton, so its image in the inverse limit is zero.
Atiyah's Theorem~7.2, for the skeletal limit, and Proposition~6.11
\cite[pp.~45--46]{AtiyahCharacters} would make the power zero in
$R(C_q)$, again impossible by character evaluation. This uses no
identification of a localized infinite group with a limit of
localized groups.

Finite quotients are detected by their regular representations.''')
sub('Taking its square\nroot contradicts minimality.',r'''Taking its square
root contradicts minimality.

For a second proof of nonrealizability one can dispense with the
explicit growth bound. By Evens's Theorem~8.1
\cite[p.~238]{Evens1961}, with coefficient ring and noetherian
base both $\mathbb F_2$, each $H^*(BG_e;\mathbb F_2)$ is a
finitely generated algebra. The finite product is again finitely
generated, by adjoining the coordinate idempotents. Its reduced
quotient cannot contain a polynomial algebra on arbitrarily many
generators: if $s$ elements generate the quotient, polynomials of
degree at most $d$ in these elements span a space of dimension at
most $\binom{d+s}{s}$. On the other hand Serre's Theorem~2
\cite[p.~203]{Serre1953Spaces} gives all the displayed classes
as polynomial generators. Each nonempty indexing sequence is
admissible of excess one. Their subalgebra survives both
restriction and reduction by nilpotence, a contradiction.''')


sub('These obstructions leave unresolved an intrinsic classification\nof all types admitting finite categorical or finite monoid models.',r'''\section*{An open realization problem}
\label{par:unrestricted-finite-models}
Which homotopy types, with no bound on dimension, have finite
categorical models, and which have finite monoid models?
The size of the nerve in each degree, nilpotence of the kernel
of restriction, and the bounds on local group images give necessary
conditions. In the monoid case with bounded integral homology,
Corollaries~\ref{cor:bounded-monoid} and~\ref{cor:finite-monoid-CW}
give an exact answer: the type must be simply connected and have
a finite CW model. For the unbounded case we have no intrinsic
characterization. Bounded torsion exponents alone do not reduce it
to the bounded homology case, as finite cyclic groups show.''')
sub('This gives the displayed counts.',r'''The theorem's count for the trivial group is the total
minus the sum of the eight displayed counts. As a check,
the sum is $1\,590\,150$.''')
# type the meaning of vanishing and remove a needless reference to the consolidation
sub(r'''since these principal idempotent ideals
correspond exactly to the regular $\mathcal J$-classes represented
by actual arrows in the consolidation monoid.''',r'''where $r$ can equivalently be read off after
adjoining a zero for noncomposable products and a common identity.
Indeed the nonzero elements of the principal ideal of an actual
arrow are unchanged by this operation, and an idempotent
representing a regular class of actual arrows may be taken among
the arrows themselves. If $f=fgf$, use $gf$.''')
sub(r'''This filtration is natural for''',r'''Here $s\ge1$ and $n\ge0$. This filtration is natural for''')
titles=iter(["Finite nerves and finite models","Realization with a countability bound","The cyclic obstruction on lens spaces","Collapsing strongly connected components","The finite CW case for monoids","The projective plane among finite categories","The short bar complexes","The first three spheres among finite categories","Sphere minima for posets","Torsion and the size of a poset","Separate minima for four spaces","The stable part of the skeletal filtration","The obstruction from complex representations","A proper action for the groupoid image","Endomorphisms and vanishing in high degrees","An acyclic quotient preserving the fundamental groupoid","Bounded homology for finite monoids","Two failures of boundedness tests","Reduction to one group corner","The order-seven census","A degree-two class with nonzero powers","Uniqueness at the projective-plane minimum","Nilpotence detected by local groups","Bounded rational cup length","Polynomial growth at two"])
def add(m):return m[0]+'['+next(titles)+']'
body=re.sub(r'\\begin\{(?:lemma|proposition|theorem|corollary)\}(?=\n\\label\{)',add,body)
assert not list(titles)
# library: immediately following every statement, including merged statements.
def fill(m):
 label=m[2]
 ids=[e for e,z in xrefs.items() if z[0]==label and e in L]
 return m[0]+''.join('\n'+r'\resultslibrary{'+L[e]['library_number']+'}{'+L[e]['url']+'}' for e in ids)
body=re.sub(r'\\begin\{(lemma|proposition|theorem|corollary)\}\[[^\]]+\]\s*\\label\{([^}]+)\}.*?\\end\{\1\}',fill,body,flags=re.S)
assert body.count(r'\resultslibrary{')==26
ms=list(re.finditer(r'\\begin\{(lemma|proposition|theorem|corollary)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',body,re.S))
assert len(ms)==26,len(ms)
labels={n:m[3] for n,m in enumerate(ms,1)}
print(len(body),labels)
inv,prov,tiers,events=[rows(B/name) for name in ['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv']]
assert len(inv)==5044 and len(tiers)==346
idx={x['source_id']:x for x in inv if x['source']=='index'}
def event(label,eid,t,why,who=WHO,at=NOW):
 events.append(dict(statement_id=label,date=at,who=who,type=t,outcome=why,original_statement_id=eid))



human={
'H':('Hatcher','Hatcher2002','§1.2, Theorem 2.35 pp.139–140, §2B, §3B and §4.1.'),
'F':('Fiedorowicz','Fiedorowicz1984','Theorem 4.7, p.321.'),
'W':('Fiedorowicz','Fiedorowicz2002','Lemma and construction, pp.33–34.'),
'S':('Sweeney','Sweeney2025vOne','Example 8.2, pp.13–14.'),
'N':('Sweeney','Sweeney2026vTwo','Theorem 2.7 and Corollary 2.8, p.7.'),
'K':('Hatcher','HatcherVBKT2017','Theorem 2.11 and Corollary 2.12, pp.54–55, Proposition 2.24 p.66, Thom map pp.113–114.'),
'A':('Atiyah','AtiyahCharacters','Proposition (6.11) and Theorem (7.2), pp.45–46.'),
'M':('Miller','SullivanMiller1984','Theorem B p.40 and Theorem 10.1 pp.84–85.'),
'X':('Miller','SullivanMiller1985Correction','Correction, pp.605–609: not the §10 argument.'),
'B':('Ben-Bassat','BenBassatFiniteModel','Theorem C, p.3, proof p.14 and Conjecture 7.1 p.17, arXiv v1.'),
'T':('Tanaka as credited by Carcacía-Campos','CarcaciaCamposFiniteModel','Carcacía-Campos v1, Theorem 6.2 p.24 and Figure 5 p.25. Model from Tanaka, Example 3.8, credited there; only the former text is used.'),
'C':('Cianci and Ottina','CianciOttinaFiniteModel','Theorems 5.7, 5.10, Corollary 5.8, pp.17–20 of arXiv v1.'),
'P':('Barmak and Minian','BarmakMinianFiniteModel','Corollary 2.15, p.7 of arXiv v1.'),
'L':('Lück and Oliver','LuckOliverProper2001','Corollary 2.7, p.595, not the subsequent prime-specific assertion.'),
'D':('Baumslag, Dyer and Heller','BaumslagDyerHellerDiscrete1980','Proposition 4.1 and formulas (4.5)–(4.6), pp.14–16.'),
'E':('Evens','Evens1961','Theorem 8.1 p.238, trivial action on F₂.'),
'R':('Serre','Serre1953Spaces','Theorem 2, p.203; excess strictly below degree.'),
'Q':('Quillen','Quillen1973','Theorem A, p.93.')}
spec=[
('r','H','Finiteness in each simplicial degree does not suffice for finite categorical realization. A simply connected wedge has Betti numbers growing faster than any exponential.'),
('r','FH','A connected countable CW type admits a countable monoid model by adjoining witnesses to kill countably many kernels.'),
('k','MKAX','Miller gives the cyclic obstruction. We include the finite lens test needed for the stronger bounded case.'),
('r','MQB','Collapsing strongly connected components preserves the fundamental group of a finite category of finite-dimensional type without increasing size.'),
('r','BMQ','Among finite connected CW types exactly the simply connected types admit finite monoid models. The projective plane disproves sufficiency of a finite fundamental group.'),
('r','TH','The projective plane needs three objects and nine arrows even when arbitrary finite categories are allowed.'),
('o','H','Two coefficient fields exclude the small categories below the sphere bounds.'),
('r','WSN','The first three spheres need respectively four, five and seven arrows in finite categories. The minimal ideal supplies the remaining one-object obstruction.'),
('r','P','The sharp poset counts for the sphere of dimension $n$ are $2n+2$ objects and $2(n+1)^2$ arrows, including identities.'),
('o','H','A nonzero integral Bockstein can be supported on a connected complex with at least $3v-3$ edges on $v$ vertices.'),
('r','CH','Any finite poset with torsion in first homology needs 49 arrows. The antipodal cube attains equality.'),
('o','FTCWS','The four size comparisons distinguish finite categories, posets and monoids and give the unrestricted counts.'),
('o','K','Eventual vanishing of ordinary cohomology stabilizes the skeletal filtration of complex $K$-theory at its intersection, also locally at a prime.'),
('r','KAMX','For a target with bounded integral cohomology all complex representations kill the image of a finite group. The local form excludes the corresponding prime from the image for finite fundamental groups.'),
('o','Q','The arrow image in the fundamental groupoid has a classifying space given by a proper action with finitely many cell orbits.'),
('o','LAK','When a finite category has bounded integral homology every endomorphism dies in its fundamental groupoid. Modulo a prime, bounded homology excludes that prime from each endomorphism image.'),
('o','H','An acyclic quotient preserves the whole fundamental groupoid under the integral bound. There is no restriction to a subclass of finitely presented groups.'),
('o','HMA','For a finite monoid, bounded integral homology, finite dimension up to homotopy and finite CW type are equivalent.'),
('r','D','Bounded torsion exponents allow every finite universal group. Every group also embeds in the fundamental group of an integrally acyclic space.'),
('r','N','A monoid with at most eight elements and nontrivial universal group has the classifying space of that group.'),
('o','N','The seven-element monoids with nontrivial universal group form 1,846 classes up to isomorphism and reversal. We determine the first nonzero positive homology degree at each relevant prime.'),
('o','H','A regular monoid of order six with trivial universal group has a mod-two class of degree two with every power nonzero. Only one of the six test tables has nonzero square.'),
('r','T','There is only one three-object nine-arrow category of real projective plane type, up to isomorphism.'),
('o','QH','The ideal killed by restriction to all local groups of a finite category is nilpotent over every field, with an exponent bounded by the size and the number of principal idempotent ideals.'),
('o','H','Rational cup length is bounded for a finite category. This excludes both complex projective space of infinite dimension and the loop space of the three-sphere.'),
('r','ER',r'The number of independent homogeneous polynomial generators modulo two is at most the largest two-adic valuation of a local group order. This excludes the space $K(\mathbb Z/2,2)$.')]

original={e:next(i for i,l in labels.items() if l==a[0]) for e,a in xrefs.items() if e not in ['E:CATHOT:G.9','E:CATHOT:G.10']}
assert len(original)==50,len(original)
units={u['id']:u for l in open(I/'LIBRARY_UNITS.jsonl') for u in [json.loads(l)] if u['id'] in original}
old={e:{k:u.get(k) for k in ['id','run','model','date','checks','title','line','same_as']} for e,u in units.items()}
S={u['eid']:u for u in rows(I/'ENTRIES_TOME.tsv') if u['eid'] in original}
assert len(S)==len(original)
labels={i:m[3] for i,m in enumerate(ms,1)};notes=[];leads=[];status=[];admitted={}
rec='records/finite20/COMPARISON.md'
for n,m in enumerate(ms,1):
 env,title,label,stmt=m.groups();labels[n]=label
 o,h,scope=spec[n-1];names,sources,loci=['; '.join(v) for v in zip(*(human[k] for k in h))]
 ids=[e for e,a in original.items() if a==n]
 st='known, cited' if o=='k' else 'proved'
 what=env.capitalize()+' 6.'+str(n)+' ['+label+']'
 section=re.findall(r'\\section\{([^}]+)\}',body[:m.start()])[-1]
 check=WHO+' '+NOW+' targeted proof check. '+scope+' See '+rec+' and records/finite20/INHERITED.json for prior checks and comparisons.'
 data=dict(statement=stmt.strip(),place='Chapter 6, '+section,printed_label=label,status=st,checks=check,credited_to=names if o=='k' else 'ours; inputs: '+names+'; comparison: '+rec,reason=scope,processing_state='mathematics admitted; production tracked separately',source_title=title,printed_components=label)
 inv.append(dict(row_id='B-PRINTED-CH6-'+str(n),source='printed statement',source_id=label,kind=env,**data))

 credit=scope+' '+WHO+' checked the indicated proofs and source distinctions. '
 credit+=BASE+'separation, statement-first derivation or targeted comparison according to the per-row chronology. '
 if n in [4,5,14,18]:credit+='Parallel AI result on Hexagon 2611.01042v1. Finite-dimensional obstruction: GPT-6 Astra (OpenAI), ChatGPT Pro mode, 10 November 2026; bounded monoid statements: Claude Fable 5.2 (Anthropic), effort max, 12 November 2026. '
 credit+='Earlier index entries: '+(', '.join(e+' '+str(old[e].get('model'))+' '+str(old[e].get('run'))+' '+str(old[e].get('date')) if e in old else e+' '+S[e]['source'] for e in ids) or 'supporting construction for this section')+'. No priority claim.'
 prov.append(dict(statement=what,role='uses',names=names,sources=sources,locators=loci,new_and_whose=credit,read='Statement-level access, versions and limits: '+rec+'.',checked_by=WHO,checked_at=NOW))
 tiers.append(dict(printed_label=label,tier='a' if o=='k' else 'd',scope=title,human_inputs_access='a: '+rec,basis=scope,search_record=rec))
 event(label,';'.join(ids) or label,'targeted proof check',scope+' '+rec)
 status.append(label+'|'+o+'|'+scope)
 notes.append('- '+what+' — '+st+'. '+scope+' '+loci)
 if o!='k':leads.append(scope.rstrip('.')+r' (proved, \ref{'+label+r'}, p.~\pageref{'+label+'}).')












prior={x['source_id']:x for x in inv if x['source']=='printed statement'}
stack={a['id']:{k:a.get(k) for k in ['id','action','title','origin','check','literature','human_review','row_file']} for l in open(I/'STACKS_INTEGRATION.jsonl') for a in [json.loads(l)] if a['id'] in orig}
assert set(stack)=={'E:CATHOT:G.17','E:FINMON:A:filtration'}
dec=[]
for eid,n in original.items():
 src=idx[eid];assert not src['status'],eid
 lab=labels[n];p=prior[lab];parts=xrefs[eid];a=orig[eid]
 statement='\n'.join(prior[h]['statement'] for h in parts if h in prior)
 assert statement
 st='proved'
 reason=(a.get('argument','')+' '+a.get('hypotheses_and_limits','')+' '+a.get('comparison','')).strip()
 who=a.get('attribution','Earlier contribution in '+S[eid]['statement_at'])
 if eid in ['E:CATHOT:G.2','E:CATHOT:G.6','E:FINMON:A3(i)-nilpotence','E:FINMON:A3(ii)','E:FINMON:A3(iii)']:
  st='refuted';reason+=' Refutation applies to the original positive assertion, not to its proved counterexample. '+spec[n-1][2]
 if eid=='E:CATHOT:G.11':st='known, cited';who='Tanaka as credited by Carcacía-Campos, Theorem 6.2, p.24 and Figure 5, p.25. Minimality among arbitrary categories is separate.'
 if eid=='E:CATHOT:G.17':
  st='open for the unrestricted classification; 49 and nonexistence for K(Z,2) proved'
  reason+=' Both definite questions already have their later answers in the B integration. The general intrinsic classification with unbounded dimension is not settled.'
  statement+='\n'+body.split(r'\label{par:unrestricted-finite-models}')[1]

 if eid=='E:FINMON:A:atiyah':reason+=' Both the direct lens calculation and the representation completion proof are printed; Miller gives the known torsion-group conclusion.'
 if eid=='E:FINMON:A:K22':reason+=' The Evens and Serre route and the direct growth and determinant calculation are included.'
 if eid=='E:CATHOT:G.7':reason+=' For the version examined, Barmak–Minian, p.7, the relevant statement is Corollary 2.15.'
 checks=p['checks']+' '+reason
 if eid in old:checks+=' Inherited: '+json.dumps(old[eid].get('checks'),ensure_ascii=False)
 if eid in stack:checks+=' Subsequent comparison: '+json.dumps(stack[eid]['check'],ensure_ascii=False)
 if eid.startswith('E:CATHOT'):
  kind='Independent proof before comparison' if eid not in ['E:CATHOT:G.17','E:CATHOT:G.8','E:CATHOT:G.11','E:CATHOT:G.3','E:CATHOT:G.5'] else 'Targeted comparison, independent finite computations where specified'
 else:kind=a['kind_of_check']
 jud='independent re-proof' if kind.startswith('Independent proof') else ('computation or formal certificate' if kind.startswith('Independent computation') else 'targeted proof check')
 note=kind+'; '+reason+' See records/independent_'+('next_categorical' if 'CATHOT' in eid else 'finite49_review')+'/comparison.tsv, before/after scope in '+rec+'.'
 event(lab,eid,jud,note,BASE+'separation')
 event(lab,eid,'targeted proof check',reason)
 if st=='refuted':event(lab,eid,'refuted',lab+'. '+reason)
 if eid=='E:CATHOT:G.17':event(parts[-1],eid,'targeted proof check','General question remains; finite bound and polynomial obstruction both already recorded in B integration.')
 src.update(dict(printed_label=lab,statement=statement,place=p['place'],status=st,printed_components='; '.join(parts),checks=checks+' '+note,credited_to=p['credited_to']+'; '+who,reason=reason,processing_state=('open at stated gate' if st.startswith('open') else 'mathematics admitted; production tracked separately')))
 admitted[eid]=dict(row=src['row_id'],label=lab,status=st)
 dec.append(dict(eid=eid,inventory_id=src['row_id'],label=lab,components=src['printed_components'],statement_at=a['statement_at'],proof_at=a['proof_at'],status=st,comparison=reason,kind=kind,credits=src['credited_to']))
for i in [9,10]:
 eid='E:CATHOT:G.'+str(i)
 event(idx[eid]['printed_label'],eid,'targeted proof check','Additional product comparison during the finite-category review. Already admitted. See records/independent_next_categorical/comparison.tsv.',BASE+'separation')
for n,s in [(7,'next_categorical/small_categories.py + table_comparison.tsv: normalized bar homology over F2,F3, separately rational final test.'),(11,'finite49_review/support_doublecheck.py + support_doublecheck.log: exact Smith check of 4703 support pairs with one positive and two negative controls.'),(21,'finite49_review/seven.cpp, seven.tsv, seven_verify.py and compare_tables.py. All 1846 nontrivial cases matched to the original certificates.'),(22,'finite49_review/six.py + six.log, all six normalized bar and cup-square tests.')]:
 event(labels[n],';'.join(eid for eid,a in original.items() if a==n),'computation or formal certificate','records/independent_'+s,BASE+'separation')
event(labels[11],'E:FINMON:thm:C-poset49;E:CATHOT:G.17','computation or formal certificate','code/support49.py and records/paths/support49.json, integer kernel test using support antichains.')
print(len(admitted),len(inv),len(tiers),len(notes))
s=B/'code/build_statement_status.py';v=s.read_text();marker='\n"""\n\ndef read(path):';assert marker in v
updates={s:v.replace(marker,'\n'+'\n'.join(status)+marker,1),D:body}
def edit(p,a,b):
 t=updates.get(p) or p.read_text()
 assert t.count(a)==1,a
 updates[p]=t.replace(a,b,1)
t=B/'TOME.tex'







edit(t,r'\input{chapters/moore_all_primes}',r'''\input{chapters/moore_all_primes}
\input{chapters/finite_models}''')
marker=r'\noindent\textit{Strict diagrams.}'
edit(t,marker,r'\noindent\textit{Finite models and local groups.}'+'\n'+'\n\n'.join(leads)+r'''

The classification beyond the known finiteness conditions remains
open (p.~\pageref{par:unrestricted-finite-models}).

'''+marker)
edit(t,r'\(NC\), \(BC\) &',r'''\(U(M)\), \(G_e\) & Universal group of a monoid; unit group at an idempotent \(e\), with unit \(e\).\\
\(\Pi C\), \(\mathcal J\) & Groupoid completion of \(C\); equality of principal two-sided ideals.\\
\(NC\), \(BC\) &''')
edit(s,'    p = B / \'STATEMENT_STATUS.tsv\'',"""    rows.append(dict(printed_label='par:unrestricted-finite-models',
        printed_name='Intrinsic classification of unbounded types admitting finite categorical or monoid models',
        origin='ours',origin_scope='G.17: inherited AI question; both numerical and Eilenberg–Mac Lane subquestions answered in subsequent supplied work.',
        statement_faithfulness='Open classification beyond proved criteria. Unbounded homology, not countability, is the unresolved monoid case.',
        formal_or_ai_check='GPT-6 Astra (OpenAI), ChatGPT Pro mode: root and separation, checked the exact remaining scope. No formal proof certificate.',
        human_expert_review='none recorded',review_records='records/finite20/COMPARISON.md; INVENTORY.tsv original E:CATHOT:G.17'))
    p = B / 'STATEMENT_STATUS.tsv'""")
edit(s,"'open_paragraphs': 1","'open_paragraphs': 2")
edit(s,'proper-class open question.','proper-class and realization questions.')
edit(B/'code/relations_links.py','assert len(res)==84','assert len(res)==110')
bib=(F/'joint.bib').read_text().strip()+'\n'+r"""@book{HatcherVBKT2017,
 author={Hatcher, Allen},
 title={Vector Bundles and {K}-Theory},
 note={Version 2.2, November 2017},year={2017},
 publisher={Cornell University},url={https://pi.math.cornell.edu/~hatcher/VBKT/VB.pdf},
 keywords={verified}}
@article{AtiyahCharacters,
 author={Atiyah, Michael F.},title={Characters and cohomology of finite groups},
 journal={Publications Math\'ematiques de l'IH\'ES},volume={9},year={1961},pages={23--64},
 url={https://www.numdam.org/item/PMIHES_1961__9__23_0.pdf},keywords={verified}}
@article{Evens1961,
 author={Evens, Leonard},title={The cohomology ring of a finite group},
 journal={Transactions of the American Mathematical Society},year={1961},volume={101},pages={224--239},
 doi={10.1090/S0002-9947-1961-0137742-1},keywords={verified}}
@article{Serre1953Spaces,
 author={Serre, Jean-Pierre},title={Cohomologie modulo 2 des complexes d'{E}ilenberg--{M}ac{L}ane},
 journal={Commentarii Mathematici Helvetici},volume={27},year={1953},pages={198--232},
 doi={10.1007/BF02564562},keywords={verified}}
"""
q=B/'TOME_references.bib';before=q.read_text()
assert not set(re.findall('@\\w+\\{(\\w+),',bib))&set(re.findall('@\\w+\\{(\\w+),',before))
updates[q]=before.rstrip()+'\n\n'+bib
for p,a in updates.items():p.write_text(a)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv'],[inv,prov,tiers,events]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## Finite categories and local groups — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(V/'INHERITED.json',dict(available=old,stack=stack,entry_evidence={e:{k:v for k,v in u.items() if k!='text'} for e,u in S.items()}))
save(V/'DECISIONS.tsv',dec)
js(V/'FINITE_RECEIPT.json',dict(at=NOW,who=WHO,numbered=len(tiers),labels=labels,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256=sha(D)))
print(NOW,len(inv),len(tiers))

