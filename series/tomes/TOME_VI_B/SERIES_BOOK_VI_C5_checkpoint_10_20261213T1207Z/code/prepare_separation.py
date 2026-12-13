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



V=B/'records/separation';V.mkdir(exist_ok=True)
U=B/'records/independent_separation'
w=(U/'separation.tex').read_text();q=(U/'comparison.tex').read_text()
def bt(s,a,b):return s[s.index(a):s.index(b,s.index(a)+1)]
body=r'''\section{How much of a padding map can be inverted?}
\label{sec:padding-limits}
The integer fence distinguishes two assertions about a functor.
On every finite interval we may have a homotopy whose length
depends on the interval. In the quotient by natural transformations
an equation requires a single finite zigzag of functors on the whole
domain. We first compare the two assertions for the block $+-$.

\begin{counterexample}[Constant extension from a half interval]
\label{counter:half-interval}
For fixed endpoints and the block $+-$, extension by a constant
right tail $q_L:L\to P$ is a weak equivalence. Even on a poset
with four objects and with every arrow marked, it need not have
a right inverse modulo natural transformations.
\end{counterexample}
\begin{proof}
'''
body+=bt(w,'Write $D=(+,-)$',r'\subsection{What a single').replace('Write $D=(+,-)$ and place its even vertices at the sources of the\ninteger fence.',r'Write $J$ for the integer fence with even vertices as sources.').replace('using compactness in a CW realization.',r'by compactness in a CW realization \cite[Proposition~A.1, p.~520]{Hatcher2002}.').replace('the obstruction in C.P5','the obstruction for the actual functor')
body+=r'''
\paragraph{A pointwise bound from the covering.}
For comparison we give a second proof, which gives the sharper
bound $4n\le m$. Every path on the crown lifts uniquely to $J$
starting at zero on its left tail. At a given vertex both incoming
and outgoing arrows lift uniquely, by reduction modulo four.
A ladder lifts from the left too. Indeed each square of its grid
gives a closed walk of increment zero, by the cocycle calculation,
so the component lifts propagated from one side agree on the
other. In particular the integral value on the right tail is
unchanged, and each coordinate moves by at most one in either
direction in one step. Take the integral path with value
\[
                \max(0,\min(j,8n-j))
\]
at $j$ and reduce modulo four. Its two ends lift to zero.
If $q_Lr$ were joined to the identity by $m$ steps, its value
on this object would therefore lift to zero at every $j\ge 0$.
At $4n$ the initial lifted value is $4n$, proving the bound.
This again excludes a single zigzag.
\end{proof}

\subsection{One sign at a time}
In 157-2, VII, pp.~125--127 the three ways of extending the
interval distinguish left, right and symmetric supports.
For a single sign the stronger quotient does suffice.

\begin{proposition}[Two changes of index suffice]
\label{prop:single-sign-uniform}
For $d\ge1$ and block $+^d$, each of the three colimits is
isomorphic modulo natural transformations to the discrete
category on $M(a,b)$. For $-^d$ use $\Sigma(b,a)$ instead.
Both padding maps are isomorphisms in this quotient. Gluing
is associative and unital, independent of $d$ within either
sign, and gives composition in $M$ or $\Sigma^{\mathrm{op}}$,
respectively.
The comparison by effect with the mapping spaces of
$L(M,\Sigma)$ at all pairs is an equivalence precisely when
$\Sigma\subseteq\operatorname{Iso}(M)$ in the positive case,
and when $M=\Sigma$ is a groupoid in the negative case.
\end{proposition}
\begin{proof}
'''
body+=bt(w,'For every positive length','For the four-object').split('Write $L=L(M,')[0].replace('The same terminal-object proof',r'The first-arrow normal form is for the order of traversal. The same terminal-object proof').replace('survive filtered colimits.',r'survive filtered colimits by Proposition~\ref{prop:rigid-filtered}.')
body+=r'''At finite length there is also an initial object, with the
whole arrow at the last step in the order of traversal and
prefix composites as its comparison. We now give the uniform
zigzag needed for the colimits themselves.

'''
body+=bt(q,'For the left, right','This also verifies the qualification')
body+=r'''
One can equally keep the original left part up to the selected
junction and replace the whole right part by $b$, using the
remaining composite at the junction. For positive orientation
the original path and the single-arrow path both map to this
one, by suffix and prefix composites respectively. In negative
orientation both arrows reverse. The commuting squares of any
transformation give the naturality of these composites.

'''
body+=bt(w,'Write $L=L(M,','For the four-object')
body+=r'''\end{proof}

\begin{counterexample}[The missing windings]
\label{counter:single-sign-crown}
On the fully marked four-object crown, at $a=b=0$ any one-sign
fibre is terminal, but the all-type mapping space has component
set $\mathbb Z$. Thus the one-sign operations exist without
recovering the mixed-sign comparison.
\end{counterexample}
\begin{proof}
'''
body+=bt(w,'For the four-object',r'\subsection{The all-type').replace('The all-type interpretation follows from the next argument.',r'''Alternatively, lift the loop to the integer fence as before.
Its last vertex is $4k$ for a unique $k$, and traversing the
fence to any $4k$ realizes it. The four-cycle has no relations
apart from inversion and identity cancellation. Thus the
component calculation follows also from
Corollary~\ref{cor:all-type-components}.''')
body+=r'''\end{proof}

\begin{proposition}[Finite checks of the substitutions]
\label{prop:signed-finite-check}
For all $961$ pairs of words of length at most four the
letter and vertex descriptions agree. Composition agrees on
the $2731$ pairs of maps of lengths at most three. The run
contractions hold on all $1213$ nonempty mapping posets for
the bounds below. Both padding squares for $+-+$ commute
for every $1\le n,p\le4$. The same formulas give $224$
one-sign tests and $7937$ tests of the affine obstruction.
\end{proposition}
\begin{proof}
'''
body+=w[w.index('The independent program uses'):].replace('The $16$ padding squares use $+-+$, both sides,\n$1\\le n\\le4$ and stage increments $1,2$.',r'''For padding, substitute the vertex functions for inserting
the constant blocks into both composites for $n$ and $n+p$.
This gives $16$ pairs of indices and $32$ individual squares,
two per pair. The same equalities hold on the letter functions.
The first-run contraction check uses $5503$ maps in all.''')
body+=r'''\end{proof}
'''
(V/'assembly.tex').write_text(body)
print(len(body))

