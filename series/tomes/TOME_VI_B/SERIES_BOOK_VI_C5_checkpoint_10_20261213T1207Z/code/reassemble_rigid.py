from pathlib import Path
from datetime import datetime,timezone
import csv,json,re,shutil,hashlib
B=Path(__file__).resolve().parents[1];H=Path('/tmp/SERIES_BOOK_VI');R=B/'records/rigid'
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
dest=B/'chapters/strict_retractions.tex'
assert not dest.exists()
inv,prov,tiers,events=[rows(B/name) for name in ['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv']]
assert len(inv)==4921 and len(tiers)==223
idx={x['source_id']:x for x in inv if x['source']=='index'}
lib={x['eid']:x for x in rows(I/'LIBRARY.tsv')}
def link(eid):
 a=lib[eid];return r'\resultslibrary{'+a['library_number']+'}{'+a['url'].replace('#',r'\#')+'}'


W=H/'independent_rigid_review'
freeze=json.loads((R/'ROOT_FREEZE.json').read_text())
assert all(sha(A/k)==v for k,v in freeze['frozen'].items())
assert sha(W/'independent_rigid.tex')=='2ea4e07a56970ad395813dc348ca5de61786c47fbe887cef3150770d87dfc1b4'
assert sha(W/'independent_bounded.tex')=='1b7940a380609233d0f7a1af01e7154328721a3659f12e161d7f6a89d6a0077f'
assert sha(W/'lengths_freeze.json')=='8ed67036da030a0d4911341a45a6ee95c659b67ab71cfa6b802369bcffe3018c'
def draft(n):return next(A.glob('%02d_*.tex'%n)).read_text().split('\n',1)[1].strip()
def piece(n):return (W/('independent_'+n+'.tex')).read_text().strip()
def portion(s,u,v):return s[s.index(u):s.index(v,s.index(u)+len(u))].strip()
def theorem(e,t,l,statement,proof):
 return '\\begin{'+e+'}['+t+']\\label{'+l+'}\n'+statement.strip()+'\n\\end{'+e+'}\n\\begin{proof}\n'+proof.strip()+'\n\\end{proof}'
def title(s,label,title):
 key='\\label{'+label+'}'; assert key in s;return s.replace(key,'['+title+']'+key)
p6,p7,p8,p9,p10,p11,p12=map(draft,range(6,13))
fr,fb,fl=map(piece,['rigid','bounded','lengths'])
start=r"""\section{Realizing a retraction in a given class}
\label{sec:rigid}
The distinction between a class of functors and a map of spaces
already affects a retraction. Thomason fibrancy gives a strict
retraction with the required effect in the homotopy category of
spaces. To keep the original class of functors one needs a
finite zigzag of natural transformations. A single object fixed
through every such zigzag can prevent this.

Write \(\mathcal H(X,A)=\pi_0\operatorname{Fun}(X,A)\).
As before, we use \(\mathcal H\) for the category with these
morphisms. We call \(A\) local if
\(\mathcal H(X,A)\to[BX,BA]\) is bijective for every small \(X\).
A transformation induces a homotopy by the product comparison for
realization \cite[Lemma~3.1.8, p.~77]{Hovey1999}.

"""
start+=p8[:p8.index(r'\begin{lemma}')].split('\n',1)[1]+r"""
We use Thomason's definitions and his description of the
subdivided horns \cite[Definitions~2.1--2.3, Propositions~2.4--2.6,
pp.~309--312, Theorem~4.9, p.~321]{Thomason1980}. The generating
cofibrations are the boundary inclusions \(\partial P_n\to P_n\)
for \(n\geq0\). The generating trivial cofibrations are
\(c\operatorname{Sd}^2\Lambda^n_k\to P_n\) for \(n\geq1\)
\cite[Theorem~2.2, p.~215]{Raptis2010Posets}. Here dimension
zero belongs only to the boundary list: including the empty
horn in dimension zero would declare the map from the empty
category to a point a weak equivalence.
In particular, the model structure in this section is different
from the larger one used for bounded tests.

"""+portion(p8,'Call a finite oriented',r'\begin{theorem}')
un=p12[:p12.index(r'Write \(\mathcal H')]+p12[p12.index(r'\begin{proposition}'):]
un=un.replace('respecting a finite full filtration','respecting a filtration by finite full subcategories').replace('in the limit of the colimits giving the\nind-morphism set.',r'''in the limit of the colimits giving the
ind-morphism set \cite[Tag 05PW]{StacksInd05PW}.''').replace('For fibrancy project','The Kan nerve extends over the subdivided horn since the latter\ninclusion is an acyclic monomorphism. For fibrancy project')

un+=r"""
\begin{proposition}[Strict representatives of ind-morphisms]\label{prop:rigid-ind-strict}
For two sequences of literal full inclusions, the ind-morphisms
in categories are exactly the functors of unions taking each
stage into some stage. Equality after passage to ind-objects of
\(\mathcal H\) need not give homotopic maps of unions.
For any filtered ind-object of \(\mathcal H\), its presheaf
is representable on \(\mathcal H\) precisely if the ind-object
is isomorphic to a constant one.
\end{proposition}
\begin{proof}
For given source and target stages take the set of functors.
The colimit over target stages identifies it with the set of
functors on the fixed source stage with bounded image. The
limit in the source now imposes literal agreement on overlaps.
Apply the ind-morphism formula \cite[Tag 05PW]{StacksInd05PW}.
Theorem~\ref{thm:rigid-ind} proves the second assertion.
For the last use the fully faithful presheaf realization of
ind-objects: the image of a constant object is its representable
presheaf. This applies also when the presheaf inverts all nerve
weak equivalences.
\end{proof}

\subsection{The marginal question}

On manuscript p.~48 of Chapter~V, Montpellier 157-2, scan 050,
Grothendieck asks whether a retraction class can be realized
strictly. His use there of Thomason's name requires us to
distinguish locality, fibrancy and their conjunction
\cite[Chapter~V, ms.~47--48]{GrothendieckFreeTests}.

\hispassage{strict-retraction}

\begin{proposition}[The class after realization]\label{prop:rigid-space}
Let \(A\) be Thomason-fibrant and \(i:A\to B\) a Thomason
cofibration. Suppose \(p:B\to A\) satisfies \(pi=1_A\) in
\(\mathcal H\). There exists \(r:B\to A\) with \(ri=1_A\)
strictly and \(Br\) homotopic to \(Bp\). If \(A\) is also
local, we obtain equality of \(r,p\) in \(\mathcal H\).
For an actual groupoid \(A\) and any full inclusion injective on
objects we may take \(r\) naturally isomorphic to \(p\).
\end{proposition}
\begin{proof}
"""+p7.split('\n',1)[1].replace('For a local target',r'''One may equivalently use the whole fence in place of the
arrow category in the factorization. Successive endpoint
deletions contract the fence, so the constant diagrams are
still a common homotopy inverse to both evaluations. One lift
then gives the two required endpoints. For a local target''')+r"""
\end{proof}
"""
un+=theorem('proposition','Locality alone','prop:rigid-finite-local',r"""Even for a finite categorically contractible poset, thus a
local category, a categorical homotopy retraction along a
Thomason cofibration need not give any strict retraction.
The cofibration can even be trivial.""",
portion(p6,'For a finite example',r'\paragraph{A rigid')+'\n\n'+portion(fr,'Take the two-dimensional',r'\end{proof}').replace('D(',r'c\operatorname{Sd}^2(').replace('P_4','P_1'))

relt=p8.split('\n',1)[0]+r"""
The restriction \(K^{\Delta^n}\to K^{\partial\Delta^n}\)
is a Kan fibration by the function complex axiom
\cite[Lemma~4.2.2, p.~108, and Proposition~4.2.8, pp.~109--110]{Hovey1999}.
"""+portion(p8,r'\begin{lemma}','Call a finite oriented')
second=portion(fb,r'Choose the surjection',r'\end{proof}').replace('fiber','fibre').replace(r'\(X\)',r'\(K\)').replace('X^{','K^{')
relt=relt.replace(r'\begin{corollary}',r'''\paragraph{A second construction.}
We may instead repeat just one vertex, writing
\(D=c\operatorname{Sd}^2\).
'''+second+'\n\n'+r'\begin{corollary}',1)
relt=relt.replace('we can','we can').replace('Their\ncomponents give the fundamental path classes of '+r'\(K\).',r'''Their
components give the fundamental path classes of \(K\).
Indeed \(K\to\operatorname{Sing}|K|\) is a weak equivalence
of Kan complexes \cite[Theorem~3.6.7, pp.~98--99]{Hovey1999}.
For simplicial sets under the two endpoints the path fibre
functor preserves trivial fibrations by the same function
complex axiom and pullback. It preserves weak equivalences
between fibrant objects by Ken Brown's lemma
\cite[Lemma~1.1.12, p.~6]{Hovey1999}. For a singular complex
the assertion is the realization adjunction.''')
relt+='\n\n'+p8[p8.index(r'\begin{theorem}'):]
relt=relt.replace('endpoint identifications has bound '+r'\(9L\).',r'''endpoint identifications has bound \(9L\).
This includes an attachment to any fibrant poset model of a
circle or a two-sphere.''')

uniform=p9.replace('A Thomason cofibration is a full sieve inclusion up to isomorphism.',r'''A Thomason cofibration is a full sieve inclusion up to isomorphism
\cite[Proposition~2, p.~231]{Cisinski1999Dwyer}.''')
uniform=uniform[:uniform.index('Indeed this holds')]+uniform[uniform.index('In the second assertion'):]
uniform=uniform.replace('Call a full sieve inclusion',r"""We use Cisinski's correction to Thomason's Lemma~5.3(3) and
Proposition~5.4 \cite[p.~322]{Thomason1980}. A retract of a
Dwyer map need not be a Dwyer map. In the example on
pp.~228--229 of \cite{Cisinski1999Dwyer} both objects belong to
the generated cosieve. The possible counit would have to
represent a one-element hom-set by a two-element one.
The statement for pseudo-Dwyer maps holds by
\cite[Lemma~4 and Proposition~2, p.~231]{Cisinski1999Dwyer}.

Call a full sieve inclusion""")
corner=portion(uniform,'Even the corner',r'\begin{theorem}')
uniform=uniform.replace(corner,theorem('proposition','A corner test','prop:rigid-corner',r"""The corner inclusion of the two outgoing edges at the origin
of the square is not a Thomason cofibration. For a three-point
fibrant target it can require a padding step.""",corner))
finite=portion(fr,r'\begin{proposition}',r'\begin{lemma}')
finite=title(finite,'prop:rigid-finite','Finite fibrant posets')
finite=title(finite,'prop:rigid-tree','A countable order test')
finite=finite.replace(r'Stong, \emph{Finite topological'+ '\n'+r'spaces}, Theorem~3, p.~330',r'Stong \cite[Theorem~3, p.~330]{Stong1966}').replace('Stong, Theorem~2,\npp.~329--330',r'\cite[Theorem~2, pp.~329--330]{Stong1966}').replace('A component is fibrant, since a filler in the entire poset lies in\nthat component by connectedness of the simplex.',r'''Components are fibrant
\cite[Lemma~7.1, pp.~17--18]{MayStephanZakharevich}.''')
rigid=r"""\subsection{Isolation in finite and countable orders}
A beat point of an order has either a least strict successor
or a greatest strict predecessor. Deleting such points to
exhaustion in a finite order gives a core
\cite[Theorems~2--4, pp.~329--330]{Stong1966}.
Write \(D(K)=c\operatorname{Sd}^2K\). For an ordered simplicial
complex its elements are the nonempty chains of nonempty faces,
ordered by inclusion of chains.

"""+finite+'\n\n'+portion(fr,r'\begin{lemma}',r'\begin{proposition}\label{prop:rigid-finite-local}')
for l,name in [('lem:rigid-horn','Old ideals in horn attachments'),('thm:rigid-countable','An isolated identity'),('cor:rigid-cylinder','Failure of the product cylinder')]:
 rigid=title(rigid,l,name)
rigid=rigid.replace(r"\mathcal B",r"B").replace('P_4','P_1').replace("Thomason's Dwyer construction (Proposition~4.2,\npp.~313--314)",r"Thomason's Dwyer construction \cite[Proposition~4.2, pp.~313--314]{Thomason1980}")
rigid=rigid.replace(r"Hatcher, \emph{Algebraic Topology},"+'\n'+r"Theorem~4.5, p.~346",r"\cite[Theorem~4.5, p.~346]{Hatcher2002}").replace("Thomason's factorization for the map to a point (pp.~318--319)","Thomason's factorization for the map to a point "+r"\cite[pp.~318--319]{Thomason1980}").replace(r'\begin{corollary}[Failure',r'\begin{corollary}[Failure')

rigid=rigid.replace('The comparison from',r'''Even for the trivial cofibration \(\{a\}\to F\), a prescribed
step need not admit any extension after finite padding. The comparison from''').replace('Contractibility and isolation give the first assertion.',r'''Prescribe the initial functor \(1_F\) and one arrow \(a\to b\)
with \(a<b\) on the point, using the first new fence. Every
finite zigzag from the identity is constant, so no extension
exists even at the prescribed endpoint. Contractibility and
isolation give the assertion about the comparison.''')
rigid+='\n\n'+title(fr[fr.index(r'\begin{theorem}\label{thm:rigid-retract}'):],'thm:rigid-retract','The retraction class').replace('P_4','P_1').replace(r"\mathcal B",r"B")
rigid+=r"""
Thus the endpoint assertion of Proposition~\ref{prop:rigid-collage}
fails too. Combining the last theorem with
Proposition~\ref{prop:rigid-space} answers the marginal question:
neither hypothesis separately secures the prescribed categorical
class, whereas their conjunction does.

"""+p10+r"""

\subsection{How long can the homotopies be?}
On manuscript p.~49, scan 051 of Montpellier 157-2, Grothendieck
asks whether lengths can grow without bound, and whether fibrancy
can even reduce them to a single arrow. The two objects \(u,v\)
of Proposition~\ref{prop:rigid-corner}, viewed as diagrams of
shape a point, already require two arrows. Theorem~\ref{thm:rigid-ind}
shows that a bound alone need not give a compatible homotopy.
We now keep the fibrant target fixed.
""" +p11+'\n\n'+ title(fl[fl.index(r'\begin{theorem}'):],'thm:rigid-lengths','Exact distances inside the target')

rigid+=r"""
A different question on manuscript pp.~49--50 concerns a path type
intrinsic to a relative category \((M,W)\). One may take the
mapping simplicial set of the simplicial localization of Dwyer
and Kan, with Kan replacement if needed. Its components are
\(M[W^{-1}](a,b)\) by their construction
\cite[4.1--4.2, p.~273]{DwyerKan1980Simplicial}. This uses no
right adjoint from spaces up to homotopy to \(\mathcal H\).
"""
body='\n\n'.join(k.strip() for k in (start,un,relt,uniform,rigid))+'\n'
body=body.replace(' on the right.\n',' on the right.\n')
body=body.replace(r'\(D=c\operatorname{Sd}^2\).',r'\(D=c\operatorname{Sd}^2\) and denoting the given simplices by \(p,q\).')
body=body.replace('The source stages here are countable. Neither their finiteness\nnor their fibrancy is asserted.',r'''These countable sources need not be finite. Taking a suitable
alternating subtree gives the exact length.''')
body=body.replace('a walk of length at most four between vertices of distance five.',r'''a walk of length at most four between vertices of distance five.
The target is not fibrant: map the eight-edge subdivided horn of a
triangle along the five edges and then constantly for three steps.
Filling would again connect these ends in four steps.''')
body=body.replace('since\nthe target is simply connected.',r'''since
the target is simply connected. Alternatively, the graph maps
into the sphere missing a point in an open triangle, hence
through a contractible subspace.''')
body=body.replace(r'{Stong1966}, to','{Stong1966} to').replace(r'\(\mathcal H\). A category','\\(\\mathcal H\\). A category').replace('The formula of the lemma','The formula of Lemma~\\ref{lem:rigid-horn}')
body=body.replace('The same argument witnesses equality','The same argument witnesses equality').replace('For the last assertion take the infinite fence','For the last assertion take the infinite fence')
ms=list(re.finditer(r'\\begin\{(lemma|proposition|theorem|corollary|counterexample)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',body,re.S));assert len(ms)==25,len(ms)


human={
'T':('Thomason; Raptis','Thomason1980; Raptis2010Posets','Definitions 2.1–3, Propositions 2.4–6 pp. 309–312, 4.2–3 pp. 313–314, 4.6–10 pp. 317–321; Raptis 2.2 p. 215 with horns in positive dimensions.'),
'C':('Cisinski','Cisinski1999Dwyer','Counterexample pp. 228–229; definition p. 230; Lemma 4, Proposition 2 p. 231.'),
'H':('Hovey','Hovey1999','Lemma 1.1.12 p. 6, Lemma 3.1.8 p. 77, Proposition 3.2.2 p. 79, Theorems 3.6.5 and 3.6.7 pp. 98–99; Lemma 4.2.2 p. 108 and Proposition 4.2.8 pp. 109–110.'),
'G':('Grothendieck','GrothendieckFreeTests','Montpellier 157-2 Chapter V ms. 44–50, scans 046–052, esp. ms. 47–49.'),
'I':('The Stacks Project Authors','StacksInd05PW','Categories, Remark 4.22.4, Tag 05PW.'),
'L':('Lurie','Lurie2009HigherTopos','Proof of Proposition 5.3.3.3, pp. 323–324.'),
'S':('Stong','Stong1966','§4, Theorems 2–4, pp. 329–330.'),
'M':('May; Stephan; Zakharevich','MayStephanZakharevich','Lemma 7.1 pp. 17–18; compare Proposition 7.9 pp. 20–21 with the extra partial model hypothesis.'),
'W':('Hatcher','Hatcher2002','Theorem 4.5 p. 346.'),
'D':('Dwyer; Kan','DwyerKan1980Simplicial','Definition 4.1 and 4.2 p. 273.')}

spec=[
('r','TC',r'A transformation pointing back to the initial restriction extends along a sieve by keeping the complement fixed.'),
('r','GI',r'Finite object sets suffice for full unions, but the restricted functor of components does not determine even whether its value comes from a point up to categorical homotopy.'),
('r','TL',r'Taking filtered colimits preserves Thomason fibrancy and objectwise weak equivalences, and sequences admit strict fibrant replacements.'),
('o','GTIL',r'A shift on a union of finite full local fibrant categories acts as the ind-identity but fails to induce a weak equivalence on the fibrant union.'),
('r','GI',r'Bounded functors on unions describe strict ind-morphisms, and representability detects constant ind-objects.'),
('r','GTH',r'For a fibrant target a retraction can be made strict in its ordinary homotopy class, and also in its categorical class if the target is local.'),
('o','GTS',r'A finite local poset can fail to retract even along a trivial Thomason cofibration.'),
('o','TH',r'An \(n\)-simplex comparison relative to its boundary takes \(4(n+1)\) alternating transformations.'),
('o','TH',r'Four-edge paths with fixed endpoints represent fundamental paths, with eight comparisons for equal classes.'),
('o','TH',r'For one stage of attachments up to dimension \(N\), prescribed fences extend by a factor at most \(4N+5\); the bounds multiply over finitely many stages.'),
('r','TH',r'Every cofibration finitely presented under its source admits prescribed extension into every fibrant category.'),
('o','GTC',r'Universal strict retraction in the given categorical class is equivalent to forward endpoint extension.'),
('o','TC',r'One extra edge suffices with a terminal object along a sieve or an initial object along a pseudo-Dwyer inclusion.'),
('o','T',r'A square corner already distinguishes extension with and without padding in a fibrant three-point order.'),
('o','TC',r'Along all Thomason cofibrations, filtered targets and pushout targets need no padding; pullback targets require at most twice the length.'),
('o','TSM',r'A connected finite fibrant poset without an up beat point has a least element, and every finite fibrant component has a one-point core.'),
('r','S',r'In countable orders with finite principal ideals, one family of well-foundedness tests and the absence of down beat points characterize isolation of the identity.'),
('r','TS',r'Simultaneous horn attachments preserve old ideals, old upper-bound tests, finite principal ideals and absence of down beat points.'),
('o','TSW',r'A countable bifibrant poset can have contractible realization and isolated identity.'),
('o','TH',r'Prescribed arrows can fail to extend along a trivial cofibration of fibrant posets, and a product with a cofibrant poset can destroy the endpoint cofibration.'),
('o','GTCW',r'For a trivial cofibration of contractible fibrant posets, strict retractions can all lie outside the prescribed categorical homotopy class.'),
('o','T',r'A single forward step on the ends of a four-edge path can require more than two steps in a contractible fibrant target.'),
('o','TW',r'A six-object category with twenty-two arrows detects failure of injectivity into ordinary homotopy classes with a fibrant poset target.'),
('o','GTS',r'Trees of comparable labels force unbounded homotopy lengths into one fixed countable fibrant target.'),
('o','GTD',r'Full suborders of this target realize every finite length as the exact minimum for the restrictions of two fixed endofunctors.')]
assert len(spec)==len(ms)
original={}
parts={}
def add(e,n,why,*others):
 original[e]=(n,why)
 if others:parts[e]=list(others)
def d(k,n,why,*others):add('E:INDLOCAL:D.'+str(k),n,why,*others)
d(1,92,'The path-object argument controls the ordinary class; it does not assume the source cofibrant.')
d(2,92,'The two upgrades use injectivity for a local target and objectwise conjugation in a groupoid, respectively.')
d(3,99,'At the extra initial step send all complement values to the terminal object.')
d(4,99,'Use the backward transformation on the chosen cosieve, with no outside condition if it is the whole target of the inclusion.')
d(5,100,'The unfillable corner is a weak equivalence but cannot be a cofibration by the indicated fibrant lifting problem.')
d(6,109,'The old positive injectivity alternative is false. Parallel length-two paths permit independent collapses which fail on passing to the reachability order.')
d(7,87,'The orientation towards the current functor makes the definition on mixed arrows functorial.')
d(8,98,'Use a separate copy of C in the collage to obtain equality before taking the pushout. Both universal assertions are false by the later countable example.',107)
d(9,95,'Realization is compared to the adjoint edge by the contractible interval itself. Apply the preceding bound with n=1.',94)
d(10,96,'Dimension one gives nine slots per edge irrespective of the number of cells, including the specified sphere targets.',97)
d(11,94,'All comparisons on the boundary are identities. The prism and the repeated-vertex proofs each give four moves per rank.')
d(12,96,'Synchronize padding before gluing and multiply the bounds before taking an arrow retract.')
d(13,97,'Finiteness is relative presentation, not finiteness of the source. The retraction is over that source.')
d(14,101,'To pass to arbitrary cell complexes in the pullback case one must lift arbitrary spans and not just spans with an identity leg.')
d(15,108,'Incompatibility persists after the whole fibrant completion; the two-edge lower test is for prescribed extensions.')

d(16,104,'The maximal old subchain is computed before applying the attaching map. No injectivity is assumed.')
d(17,105,'Each attempted upward motion meets an incompatible branch attached after the proposed value appears.',104)
d(18,106,'Isolation prohibits any finite extension of the arrow from the original point; repetitions are immaterial.',105)
d(19,107,'The extension over a second fibrant completion keeps the obstruction on the original subposet and makes both ends fibrant.',105)
d(20,106,'The cylinder here is a categorical product, distinguished from the subdivided simplicial cylinder. The source is bifibrant.',105)
d('U1',107,'This archived unresolved identifier now refers to the negative categorical assertion; strict retraction in the weaker sense remains possible.',92)
d('U2',106,'The former unbounded extension problem fails at one fixed initial object, while finite relative presentations retain the positive result.',97)
add('E:REVLOC:I.9a',102,'The finite core assertion uses the two cones carrying upper ideals. The empty order contributes no components.')
add('E:REVLOC:I.9b',103,'Repeated final entries in a finite enumeration avoid vacuous well-foundedness for a truncated tree.')
add('E:REVLOC:I.9c',105,'The fresh branch rules out the prescribed upward motion at a finite node length; the example is infinite.',104,103,102)
add('E:CATHOT:E.2',88,'Fullness removes the need to bound arrows, whereas arbitrary filtered systems use finitely many relations.')
add('E:CATHOT:E.3',89,'Functorial horn replacement uses all horn diagrams at each stage. For failure of locality of a union use the next shift example.',90)
add('E:CATHOT:E.4',90,'The positive inference in V ms. 47 is false. The displayed counterexample retains fibrancy throughout and has finite full stages.')
add('E:CATHOT:E.5',93,'No retraction exists for the finite horn, even without a constraint on its class; the target is local and nonfibrant.')
add('E:CATHOT:E.6',107,'Supersedes the unresolved audit for fibrancy alone by a strict retraction outside the given class. With both hypotheses the answer is positive.',92,93)
add('E:CATHOT:E.7',111,'V ms. 49–50: one arrow fails at the three-element fork; fixed-length comparisons need not glue. The end of the subsection gives the Dwyer–Kan correction, and the two trees give the unbounded version even with a fixed fibrant target.',90,88,100,110)
add('E:FINMON:F:C28-union-counterexample',90,'Matches the finite symmetric group model of integration record 15, including locality failure of the union, which is itself fibrant.')
add('E:FINMON:F:C28-retractions',91,'Integration record 20: the representability criterion works even without the invariance premise. The subsequent path argument and both upgrades answer the other clauses.',90,92)
add('E:DER_EDITORS_ANSWERS:V.10',107,'The old answer deferred the retraction issue. It is now decided. The prior parts use the support example, the degree-two telescope, density and the countable calculation in 4.71–72 and 4.80–84.',92,93)

for j,(n,why,aux) in enumerate([
 (88,'Full stages use only the object support. A point and the infinite fence refute the proposed uniqueness unless both competitors are in the finite test category.',[]),
 (90,'The shift respects bounds and the induced ind-identity, while omitting a transposition on the union. Existence of a bounded representative remains a distinct question.',[91]),
 (107,'Fibrancy alone does not suffice; locality alone does not suffice; together they do. This central counterexample settles the previously unresolved one-hypothesis reading of ms. 48.',[92,93]),
 (111,'The global zigzag fails even if all stagewise lengths are at most three. Separately the alternating tree realizes precisely the unbounded length mechanism with one fibrant target.',[90,88,110]),
 (111,'The incomparable tips of the three-point fork already require two arrows. The fixed target example forces arbitrarily many on growing countable sources.',[100,110])
]):
 for prefix,k,s in [('A-SA32-', [254,255,256,257,259][j],'Manuscript record, '),('A-C-SA32-',130+j,'Companion adjudication, ')]:
  add('E:SA32:'+prefix+str(100000+k),n,s+'157-2, V ms. '+['44–46','47','48','48–49','49'][j]+'. '+why,*aux)
components={}
for n,m in reversed(list(enumerate(ms,87))):
 links=[link(e) for e,a in original.items() if a[0]==n and e in lib and lib[e]['library_number'] and link(e) not in body]
 if links:body=body[:m.end()]+'\n'+'\n'.join(links)+body[m.end():]
ms=list(re.finditer(r'\\begin\{(lemma|proposition|theorem|corollary|counterexample)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',body,re.S));assert len(ms)==25,len(ms)
def event(label,eid,t,why,who=WHO,at=NOW):
 events.append(dict(statement_id=label,date=at,who=who,type=t,outcome=why,original_statement_id=eid))
units={u['id']:u for l in open(I/'LIBRARY_UNITS.jsonl') for u in [json.loads(l)] if u['id'] in original}
old={e:{k:u.get(k) for k in ['id','run','model','date','checks','title','line','same_as']} for e,u in units.items()}
S={u['eid']:u for u in rows(I/'ENTRIES_TOME.tsv') if u['eid'] in original}
assert len(S)==len(original)
labels={i:m[3] for i,m in enumerate(ms,87)};notes=[];leads=[];status=[];admitted={}
rec='records/rigid/COMPARISON.md'
for n,m in enumerate(ms,87):
 env,title,label,stmt=m.groups();labels[n]=label
 o,h,scope=spec[n-87];names,sources,loci=['; '.join(v) for v in zip(*(human[k] for k in h))]
 ids=[e for e,a in original.items() if a[0]==n]
 st='known, cited' if o=='k' else 'proved'
 what=env.capitalize()+' 4.'+str(n)+' ['+label+']'
 section=re.findall(r'\\section\{([^}]+)\}',body[:m.start()])[-1]
 check=WHO+' '+NOW+' targeted proof check. '+scope+' See '+rec+' and records/rigid/INHERITED.json for prior checks and comparisons.'
 data=dict(statement=stmt.strip(),place='Chapter 4, '+section,printed_label=label,status=st,checks=check,credited_to=names if o=='k' else 'ours; inputs: '+names+'; comparison: '+rec,reason=scope,processing_state='mathematics admitted; production tracked separately',source_title=title,printed_components=label)
 inv.append(dict(row_id='B-PRINTED-CH4-'+str(n),source='printed statement',source_id=label,kind=env,**data))
 for eid in ids:
  assert not idx[eid]['status']
  _,reason=original[eid];details=dict(data,reason=reason)

  ks=parts.get(eid,components.get(n,[]))
  details['printed_components']='; '.join([label]+[labels[k] for k in ks])
  if ks:details['statement']+='\n'+'\n'.join(ms[k-87][4].strip() for k in ks)
  if eid=='E:DER_EDITORS_ANSWERS:V.10':
   for cn in [71,72,80,81,84]:
    prior=next(r for r in inv if r['row_id']=='B-PRINTED-CH4-'+str(cn))
    details['printed_components']+='; '+prior['printed_label']
    details['statement']+='\n'+prior['statement']
  if eid in ['E:SA32:A-SA32-100255','E:SA32:A-C-SA32-100131','E:SA32:A-SA32-100256','E:SA32:A-C-SA32-100132','E:CATHOT:E.6','E:INDLOCAL:D.U1','E:INDLOCAL:D.U2']:
   details['status']='false as stated, with the counterexample and the corrected statement'
   details['reason']+=' This verdict concerns the universal affirmative reading, not the negative theorem printed here or the fact of past uncertainty.'
   event(label,eid,'refuted, with the refined statement’s id','Universal affirmative reading excluded at '+label+'. '+reason)
  if eid in old:details['checks']+=' Inherited record: '+json.dumps(old[eid].get("checks"),ensure_ascii=False)
  details['checks']+=' '+reason
  idx[eid].update(details);admitted[eid]=dict(row=idx[eid]['row_id'],label=label,status=details['status'])
  event(label,eid,'targeted proof check',reason+' Printed at '+label+'.')

 credit=scope+' '+WHO+' checked the indicated proofs and source distinctions. '
 if n in [90,93,94,95,96,97,101,102,103,104,105,106,107,108,109,110,111]:credit+=BASE+'rigid_blind supplied a separate derivation of the stated or overlapping scope; the scope and timing are recorded with the proof comparison. '
 credit+='Earlier AI material: '+(', '.join(e+' '+str(old[e].get('model'))+' '+str(old[e].get('run'))+' '+str(old[e].get('date')) if e in old else e+' '+S[e]['source'] for e in ids) or 'supporting construction for this section')+'. No priority claim.'
 prov.append(dict(statement=what,role='uses',names=names,sources=sources,locators=loci,new_and_whose=credit,read='Statement-level access, versions and limits: '+rec+'.',checked_by=WHO,checked_at=NOW))
 tiers.append(dict(printed_label=label,tier='a' if o=='k' else 'd',scope=title,human_inputs_access='a: '+rec,basis=scope,search_record=rec))
 event(label,';'.join(ids) or label,'targeted proof check',scope+' '+rec)
 status.append(label+'|'+o+'|'+scope)
 notes.append('- '+what+' — '+st+'. '+scope+' '+loci)
 if o!='k':leads.append(scope.rstrip('.')+r' (proved, \ref{'+label+r'}, p.~\pageref{'+label+'}).')




for key,nums in {'independent':[93,102,103,104,105,106,107],'bounded':[94,95,96,97],'uniform':[101,108,109],'lengths':[111],'union':[90]}.items():
 receipt=json.loads((W/(key+'_freeze.json')).read_text()) if (W/(key+'_freeze.json')).is_file() else {'utc':NOW}
 for j in nums:
  related=';'.join(e for e,a in original.items() if a[0]==j)
  scope=spec[j-87][2]
  if j==93:scope='Independent eight-edge horn proof for local nonfibrant source.'
  if j==111:scope='Independent solution of the fixed-target unboundedness question with exact distances in a selected subtree. Distinct from the other construction.'
  event(labels[j],related or labels[j],'independent re-proof',scope+' Scope and prior inputs in records/independent_rigid_review/RECOVERED_FROM_AGENTS.md, batch '+key+'. Same model as the writer.',BASE+'rigid_blind',receipt.get('utc',NOW))
  if j in [90,93,94,101,102,103,104,105,106,107,108,109,111] and j!=101:
   event(labels[j],related or labels[j],'computation or formal certificate','Finite controls only: records/independent_rigid_review/'+('rigid' if key=='independent' else key)+'_controls.json; no inference to all sizes by enumeration.',BASE+'rigid_blind',receipt.get('utc',NOW))
event(labels[110],labels[110],'targeted proof check','Verified the all-comparabilities child construction after the separate embedded-tree solution; neither proof needs a finite target.',BASE+'rigid_blind')
s=B/'code/build_statement_status.py';v=s.read_text();marker='\n"""\n\ndef read(path):';assert marker in v
updates={s:v.replace(marker,'\n'+'\n'.join(status)+marker,1),dest:body}
def edit(p,a,b):
 t=updates.get(p) or p.read_text()
 assert t.count(a)==1,a
 updates[p]=t.replace(a,b,1)
t=B/'TOME.tex'



edit(t,r'\input{chapters/coherent_tests}',r'''\input{chapters/coherent_tests}
\input{chapters/strict_retractions}''')
marker=r'\noindent\textit{Coherent tests.}'
edit(t,marker,r'\noindent\textit{Retractions and paths.}'+'\n'+'\n\n'.join(leads)+'\n\n'+marker)
edit(B/'chapters/strict_paths.tex','the range of comparison.',r'''the range of comparison. For strict retractions, lift a path
object to obtain the ordinary class. To obstruct the categorical
class, force the identity to be isolated by successive horn
attachments.''')
bib=B/'TOME_references.bib'
updates[bib]=bib.read_text().replace('157-2, manuscript pp. 51--52, scans 053--054','157-2, manuscript pp. 44--52, scans 046--054')+r"""
@article{Stong1966,author={Stong, R. E.},title={Finite topological spaces},
 journal={Transactions of the American Mathematical Society},volume={123},year={1966},pages={325--340},
 doi={10.1090/S0002-9947-1966-0195042-2},keywords={verified}}
@misc{MayStephanZakharevich,author={May, Peter and Stephan, Marc and Zakharevich, Inna},
 title={The homotopy theory of equivariant posets},howpublished={Author's version, \S 7, pp. 17--21},
 url={https://math.uchicago.edu/~may/PAPERS/MSZ.pdf},keywords={verified}}
@article{Cisinski1999Dwyer,author={Cisinski, Denis-Charles},
 title={La classe des morphismes de {Dwyer} n'est pas stable par r\'etractes},
 journal={Cahiers de topologie et g\'eom\'etrie diff\'erentielle cat\'egoriques},
 volume={40},number={3},pages={227--231},year={1999},
 url={https://www.numdam.org/item/CTGDC_1999__40_3_227_0.pdf},keywords={verified}}
@article{DwyerKan1980Simplicial,author={Dwyer, W. G. and Kan, D. M.},
 title={Simplicial localizations of categories},journal={Journal of Pure and Applied Algebra},
 volume={17},year={1980},pages={267--284},keywords={verified}}
"""
passages=rows(B/'HIS_PASSAGES.tsv')
assert not any(x['id']=='strict-retraction' for x in passages)
passages.append(dict(id='strict-retraction',cote='157-2',page_file='157-2_scan050.tex',first_line='4',last_line='12',why='The diagram and marginal question mark fix the exact strict retraction problem. Compared both versions with the image of manuscript page 48.',commentary=r"""The dashed arrow is already a retraction class. Keeping that class is the constraint. Proposition~\ref{prop:rigid-space} keeps the ordinary homotopy class. Theorem~\ref{thm:rigid-retract} separates the two requirements even for a trivial cofibration of fibrant posets."""))
for n in range(87,112):print(n,labels[n])
assert len(admitted)==44,len(admitted)
save(B/'HIS_PASSAGES.tsv',passages)
for d in [W]:
 for f in d.iterdir():
  if f.is_file() and f.suffix not in ('.pdf','.aux','.log','.out','.bbl','.blg'):
   out=B/'records'/d.name/f.name;out.parent.mkdir(exist_ok=True)
   if not out.exists() or sha(out)!=sha(f):shutil.copy2(f,out)
for p,a in updates.items():p.write_text(a)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv'],[inv,prov,tiers,events]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## Strict retractions and homotopies — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(R/'INHERITED.json',dict(available=old,entry_evidence={e:{k:v for k,v in u.items() if k!='text'} for e,u in S.items()}))
js(R/'RIGID_RECEIPT.json',dict(at=NOW,who=WHO,numbered=len(tiers),labels=labels,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256=sha(dest)))
print(NOW,len(inv),len(tiers))


