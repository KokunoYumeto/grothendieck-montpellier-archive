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

archive=[]
for e,x in idx.items():
 if not e.startswith('E:DER_FOLLOWUP:'):continue
 name,rg=x['statement_at'].split('/')[-1].split(':')
 f=K/('DER_FOLLOWUP_'+name)
 z=f.read_text().splitlines()
 def read(q):
  i,j=map(int,q.split('-'))
  return '\n'.join(z[i-1:j])+'\n'
 r=x['proof_at'].split(':')[-1]
 assert ''.join(read(rg).split())==''.join(x['text'].split())
 archive.append(dict(eid=e,row=E[e]['inventory_id'],source=name,statement=rg,proof=r,matched='whitespace-folded exact',statement_sha256_lf=hashlib.sha256(read(rg).encode()).hexdigest(),proof_sha256_lf=hashlib.sha256(read(r).encode()).hexdigest()))
assert len(archive)==14
save(V/'matched.tsv',archive)


def replace(x,y):
 global a
 assert a.count(x)==1,x[:80]
 a=a.replace(x,y)
def before(mark,txt):
 replace(mark,txt+'\n'+mark)
replace(r'\cite[\S1, Theorem~A]{Quillen1973}',r'\cite[\S1, Theorem~A, p.~93]{Quillen1973}')
replace('Theorem~3.3.1]{Hovey1999}', 'Theorem~3.3.1, p.~81]{Hovey1999}')
replace('Theorems~3.6.5 and 3.6.7]{Hovey1999}','Theorems~3.6.5 and 3.6.7, p.~98]{Hovey1999}')
replace('Theorem~1.38]{Hatcher2002}','Theorem~1.38, p.~67]{Hatcher2002}')
replace('Definition~3.4.4, Lemma~3.4.5,\nProposition~3.6.3]{Hovey1999}','Definition~3.4.4 and Lemma~3.4.5, p.~85,\nProposition~3.6.3, p.~97]{Hovey1999}')
replace('Lemma~3.1.8]{Hovey1999}','Lemma~3.1.8, p.~77]{Hovey1999}')
replace('Theorem~4.32]{Hatcher2002}','Theorem~4.32, p.~366]{Hatcher2002}')
replace(r'\paragraph{An integral class of order two.}\label{par:tn21-cycle}',r"""\begin{proposition}[An integral class of order two]\label{par:tn21-cycle}
For $r\geq2$ the difference of the two signed flag chains of the
$r$-simplices of $K_r(\F_2)$ generates the integral homology
of $B\A(K_r(\F_2))$ in degree $r$. Its order is two.
\end{proposition}
\begin{proof}""")
before(r'\subsection{Totality and the suspension criterion}',r'\end{proof}')
replace('given by the displayed arrows.','given by the displayed arrows.')
before(r'\begin{proposition}[Adjacent levels of the action test]',(C/'comma.tex').read_text().strip()+'\n')
replace(r"""\paragraph{The quasi-filtered formulation.}\label{par:tn21-quasi}
Here is a direct check of the equivalence with the usual
common-successor and signed-cycle formulation in degree two.""",r"""\begin{proposition}[The signed cycle condition]\label{par:tn21-quasi}
Membership in $\Q_2$ is equivalent to quasi-filteredness.
In particular equality at every pair of adjacent $\Q$ levels
would be equivalent to totality of every quasi-filtered category.
\end{proposition}
\begin{proof}""")
before(r'\subsection{Additional consequences for localizers}',r'\end{proof}')
before('For example $W=W_n',r"""\begin{corollary}[Intermediate tests from rational homology]\label{cor:tn22-rational}
There is a fundamental localizer giving a proper intermediate
suspension test at every prescribed adjacent pair of levels
$n,n+1$ with $n\geq2$. It tests membership in $\Q_n$ and
torsion of $H_n$ for every action component.
\end{corollary}
\begin{proof}""")
replace(r'For example $W=W_n',r'Take $W=W_n')
before('For completeness the same suspension proof gives',r'\end{proof}')
replace('For completeness the same suspension proof gives','The same suspension proof gives')


replace("Thomason's theorem and the natural reversal of nerves.",r"""Thomason's comparison \cite[Theorem~26.8 and Corollary~26.9,
pp.~59--63]{ChacholskiScherer2001} and natural reversal of nerves.""")
before('For $n\\ge2$ let $\\Q_n$ consist',r"""
There is also a categorical construction of the fold.
In the construction on the commas replace each comma by the
union of its two terminal cones. The result is the union of
the constructions on the two cones along that on the commas.
No string can leave one terminal side for the other.
Each side retracts to the base via its terminal section, with
a natural map from the identity to this retraction. Thus
projection to the base represents the fold above, and
fibrewise invariance puts it in $W$.

For an alternative final step choose $a_0\in A$ and take
$b_0=f(a_0)$. The section $*\to BA$ belongs to $W$, so the
induced map
\[
 BB\vee_{b_0}BB \longrightarrow BB\amalg^h_{BA}BB
\]
does also. The wedge fold is therefore in $W$ and so are
both its sections. Collapsing one wedge summand to $b_0$
and fixing the other defines a map to $BB$ in $W$, since it
splits the second section. Its composite with the first
section is constant. In the arrow category $BB\to *$ is
a retract of this constant endomorphism, using the basepoint
and projection on targets, so it belongs to $W$.
""")
replace(r'\endgroup',t.split('\n',1)[1].strip()+'\n'+r"""
\subsection{The covering action by semilinear embeddings}
\label{subsec:kan22-semi}

We give another proof of Theorem~\ref{thm:tn21-realization}.
Here a countable limit will also keep track of the monodromy.
First, in the amalgamation over a nonempty labelled simplex
one can make the choices by horns alone. Fix a filler for each
map of a horn into $K$ and choose the first common vertex $p$.
On the ordered amalgam the two initial labels prescribe every
face on just one side. In increasing order of cardinality take
the subsets $T$ avoiding $p$ which meet both sets of new
vertices. All the faces of $\{p\}\cup T$ containing $p$ have
already been prescribed. Fill the horn missing $T$, and use
the resulting simplex and its remaining face. The inductive
prescriptions agree since each face of $T$ is a face of a
prescribed facet. An embedding on one side fixing the common
base preserves the distinction between mixed and one-sided
faces. It encounters the same labelled horns, so this construction
is functorial over the common base.

Suppose first that $K$ is countable and simply connected. In
the construction of Proposition~\ref{prop:tn21-stabilizers},
replace finite cocycle structures by finite ordered
$K$-labelled simplices, also allowing the empty one. Restriction
gives all subobjects. Disjoint joint embedding uses connectedness,
and amalgamation over nonempty faces uses the preceding horn
construction. There are countably many extension requests up to
isomorphism. Realizing these as in that proposition gives a
countable homogeneous structure $M$, with a compatible simplex
on every finite nonempty subset. Doubling over a finite set
moves every outside point. Write $G$ for its automorphism group.
The tuple interpolation just used for cocycles still gives
$\langle G_B,G_C\rangle=G_{B\cap C}$. Indeed for the two
neighboring copies and the auxiliary copy of $C$, the three
prescribed simplices have contractible union if the common
intersection is nonempty and union of the homotopy type of a
circle otherwise. In the latter case, adjoining the third
simplex to the union of the other two attaches it along two
disjoint faces. Thus simple connectivity supplies the extension
in place of a primitive. The same proof by a least finite
subset gives $G_F$ for every open subgroup. The two comparisons
of Proposition~\ref{prop:tc22-orbit} now apply with all finite
subsets as objects, using Lemma~\ref{lem:tn21-slice} for the
cosieves. For $F\ne\varnothing$ the orbit gives a representable;
for $F=\varnothing$ it gives the constant singleton, whose
projection is the identity on the base. We have not assumed
this last base contractible.

For countable connected $K$ perform the construction for its
universal cover $\widetilde K$. The deck group $\Gamma$ is
countable, since loops in a countable complex have countably
many finite edge representatives, and each simplex lift is
determined by the lift of one vertex. Let $M$ now carry labels
in $\widetilde K$. An increasing permutation of $M$ has degree
$\gamma$ if on each finite subset it carries its label to the
translate by $\gamma$. Such permutations form a group
$\widehat G$. Degrees are unique by freeness at vertices. Every
degree occurs: twisting all labels by a deck transformation
preserves the extension property, so the twisted and untwisted
limits are isomorphic by the same back-and-forth construction.
Thus the degree map is onto $\Gamma$, with kernel $G$.
Every finite embedding of a specified degree extends to such a
permutation, by removing the degree and using homogeneity.
The kernel is open since any vertex stabilizer is contained in it.

The category of nonempty finite subsets and these embeddings of
arbitrary degree is equivalent to $\A(K)$. Every simplex lifts,
and every lift occurs in $M$. An injection respecting the
projected labels identifies the lifted labels up to exactly one
deck transformation, by lifting a vertex and then the simplex.
For an open subgroup $U$ of $\widehat G$ we have
$U\cap G=G_F$ for some finite $F$. Since $G$ is normal, every
$u\in U$ normalizes $G_F$, so $uF=F$ by the fixed-point
identity. If $F$ is nonempty, its order forces pointwise
fixation and a fixed vertex forces degree one. Hence $U=G_F$.
Otherwise $U$ is the inverse image of a subgroup $H\leq\Gamma$.

The two comparisons still use only the directed poset of finite
subsets, extension of the embeddings and cosieve contraction
under nonempty objects. For nonempty $F$ fixed cosets again
give the representable, since its stabilizer is unchanged.
For the second type they give the set $\Gamma/H$ with arrows
acting by their degrees. To identify the regular action, send
$(B,\gamma)$ to the simplex $\gamma^{-1}\sigma_B$ of
$\widetilde K$, where $\sigma_B$ is the label on $B$.
A map of degree $\delta$ carries $\gamma$ to
$\gamma'=\delta\gamma$, so that
$(\gamma')^{-1}\delta\sigma_B=\gamma^{-1}\sigma_B$.
The uniqueness of the degree proves full faithfulness and all
labels occur. Thus the regular action gives the universal
cover by Lemma~\ref{lem:tn21-nerve}. Quotient by the right
$H$-action gives the corresponding connected cover.

For a general small connected Kan complex take the directed
union of its countable connected Kan subcomplexes. To include
any countable list, close it under faces and degeneracies, connect
the vertices by finite edge paths to one chosen vertex, and add
fillers of all horns, iterating countably often. This also puts
two stages in a common one. Fix an object in a component $D$
of an action, and use stages containing its underlying simplex.
Let $D_i$ be the component through that object in the restricted
action. Then $ND=\bigcup_i ND_i$, since each witnessing zigzag
uses finitely many simplices. The corresponding equality holds
for the bases. Homotopy groups commute with these directed
unions: each compact image of a sphere, a path or a nullhomotopy
lies in a finite subcomplex of the realization
\cite[Proposition~A.1, p.~520]{Hatcher2002}.

At each stage the projection is injective on fundamental
groups, hence also in the union. If the union is not weakly
contractible, choose a nonzero homotopy class in it and a stage
representing that class. Its image stays nonzero at all later
stages. From this stage on, the projection is therefore of the
covering type and induces isomorphisms in all degrees at least
two. Lift the limiting map to the connected cover corresponding
to its fundamental group image
\cite[Proposition~1.33, p.~61]{Hatcher2002}. The lift induces
isomorphisms on all homotopy groups, proving the assertion over
the base. Conversely a simplicial covering induces a discrete
opfibration on the categories of labelled simplices, since
prescribing a lift of a nonempty face determines the lift of
the whole simplex. Its associated action realizes that cover,
as required.
"""+'\n'+r'\endgroup')


rx=r'\\begin\{(lemma|theorem|proposition|corollary)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}\s*(.*?)\\end\{\1\}'
docs=[]
for n,m in enumerate(re.finditer(rx,a,re.S),88):
 env,title,label,st=m.groups()
 docs.append(dict(n=n,label=label,title=title,env=env,statement=st.strip()))
 print(n,label)
print(len(a),len(docs))
js(V/'statements.json',docs)
(V/'action_tower.tex').write_text(a)

