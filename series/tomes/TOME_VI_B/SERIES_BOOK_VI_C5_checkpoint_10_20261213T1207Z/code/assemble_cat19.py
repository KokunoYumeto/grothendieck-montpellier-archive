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



V=B/'records/categorical19';V.mkdir(exist_ok=True)
W=H/'cat_colimit';N=H/'cat_colimit_blind'
s=(W/'classification.tex').read_text()
t=(N/'strong.tex').read_text()
a=s[s.index(r'For \(D\colon'):s.index(r'\begin{theorem}')]
b=s[s.index(r'\resultslibrary{617.5}'):s.index(r'\begin{proof}',s.index(r'\resultslibrary{617.5}'))]
c=s[s.index(r'\paragraph{Forcing'):s.index(r'\end{proof}',s.index(r'\paragraph{Forcing'))]
c=c.replace(r'    &= L_k',r'    &= L_k').replace(r'\quad\text{in }R',r'\quad\text{in }\mathbb Z')
c=c.replace(r'By the lemma their points',r'By the separation just proved, their points').replace('since a common successor\nwould be in both subfunctors','since either subfunctor contains the forward images of its elements')
c=c.replace(r'This contradicts'+'\n'+r'\textup{(iii)}','This contradicts injectivity')
c=c.replace(r'z(n,p)-z(nm,p)+z(m,pn)-z(m,n)'+'\n'+r'    &= L_k',r'z(n,p)-z(nm,p)+z(m,pn)-z(m,n)&\\[-2pt]'+'\n'+r' \qquad {}= L_k').replace(')-L_e(v_*r_m,s_n)'+r'\\',')-L_e(v_*r_m,s_n)'+r'&\\')
e=s[s.index(r'\begin{corollary}'):].replace(r'\begin{corollary}',r'\begin{corollary}[The extra condition of siftedness]')
intro=r'''\section{When do all categorical colimits compute homotopy colimits?}
\label{sec:cat-colimit-class}
'''
head=r'''For \(Z:A\to\mathbf{Set}\) let \(M(Z)\) have one object in
each fibre and endomorphism monoid the free commutative monoid
on the corresponding set. Every transition sends each generator
to the generator indexed by its image.

\begin{theorem}[Free commutative monoids detect filteredness]
\label{thm:cat-colimit-class}
Let \(d\geq2\) and let \(L\) be any nonzero abelian group.
The following are equivalent.
\begin{enumerate}
\item Every connected component of \(A\) is filtered.
\item For every \(D\), the comparison \(q_D\) is a nerve weak
equivalence.
\item For every \(Z\), the comparison \(q_{M(Z)}\) is injective
on \(H_d(-;L)\).
\end{enumerate}
If the first condition fails there is a test of the third kind
whose kernel contains a direct summand isomorphic to \(L\).
\end{theorem}
'''
start=r'''\begin{proof}
Proposition~\ref{prop:paths-exact-colimits} proves the first
implication, and the second is immediate. We prove the third
implies the first, constructing the asserted direct summand.
All constructions separate over components. On unused components
extend \(Z\) by the empty set: the comparison is a coproduct,
so a kernel class on any one component remains a kernel class.
If the whole index is empty the assertion holds. Assume now
that \(A\) is nonempty and connected.

We first work with integral chains in degree two. Our witnesses
are integral cycles killed by the comparison and pairing to one
with an integral cocycle. Sending an element of \(L\) to the
same cycle with that coefficient, and evaluating by the integral
cocycle, gives a section and retraction on homology with
coefficients in \(L\).


\paragraph{Raising the obstruction by one degree.}
If set colimits do not preserve monomorphisms, use the doubled
diagram \(W\) of Lemma~\ref{lem:cc-set-monos}, with its cycle
\(c\) and one-cocycle \(\eta\) taken over the integers. Use
\(Z=W\) in the free commutative monoid test.
Write \(h_u([s])=\eta(u,s)\) for an arrow \(u:a\to b\)
and \(s\in Z(a)\), extending linearly to vectors at \(a\).
Thus \(h_{vu}=h_u+h_v u_*\). In the opfibred total category an
arrow is \((u,m)\), with \(m\) a vector at the target, and the
label of its composite with \((v,n)\) is \(v_*m+n\). The formula
\[
 \omega\big((u,m),(v,n)\big)=h_v(m)
\]
defines a normalized two-cocycle. Indeed its coboundary on a
triple is
\(h_w(n)-h_w(v_*m+n)+h_{wv}(m)-h_v(m)=0\).
Here a bracket lists arrows in order of traversal. Replace an
edge \((u,s)\) of the cycle by the integral two-chain
\[
 [(1,[s])\mid(u,0)]-[(u,0)\mid(1,[us])].
\]
The two composites agree. Its boundary is the loop of \([s]\)
minus that of \([us]\); its pairing with \(\omega\) is
\(\eta(u,s)\). Summing with the signs of the cycle gives a
two-cycle of pairing one. The image of every bracket in the
categorical colimit is degenerate, since the comparison sends
\((u,0)\) to an identity. Hence set colimits preserve monomorphisms under this test.
By part (iii) of the lemma, applied to the constant singleton,
any two objects of the connected base have a common successor.
'''

end=r'''\paragraph{Changing the degree.}
The two-colour monoid is exactly \(M(Z)\) for \(Z=X\amalg X\).
The two constructions prove the claim in degree two: if either
filteredness axiom fails, doubling or the two-colour square
gives the required pair of cycle and cocycle.

For \(d>2\), adjoin \(d-2\) constant generators, that is, use
\(Z\amalg\underline{\{1,\ldots,d-2\}}\). Both sides of the
comparison are multiplied by the same one-object category
\(\mathbf B\mathbb N^{d-2}\), and the map is multiplied by its
identity. This follows for the total category on arrows, and for
the target because product with a fixed category is a left
adjoint. On classifying spaces this takes the product with
a torus. Cross the two-cycle with its fundamental class.
On product cellular chains the circle has one zero-cell
and one one-cell with zero boundary, so the original chain
complex shifted by \(d-2\) is a direct summand, naturally for
maps on the first factor. The cross product is its inclusion.
This proves the assertion for every \(d\) and \(L\).
\end{proof}
'''
aux=r'''\paragraph{A one-colour calculation.}
Here is a cellular version of the obstruction from two arrows
\(f,g:a\to b\) with no equalizing postcomposition. Write
\(X=A(a,-)\), and suppose as above that the component of
\((f,g)\) in \(\int (X\times X)\) misses the diagonal. Use just
\(Z=X\). The categorical colimit is \(\mathbf B\mathbb N\):
a cocone to a category selects a single object by connectedness
and a single endomorphism, the image of the generator at
\(1_a\). Conversely the powers of that endomorphism supply all
values, since every coordinate is the image of \(1_a\).

For a set \(S\) use the weak product of circles with coordinates
in \(S\), the union of the finite subproducts with the final CW
topology. A function acts by multiplying together the coordinates
over each element, the empty product being the basepoint.
This is a strict diagram in compactly generated spaces. It
models \(B\mathbf B\mathbb N^{(S)}\) naturally: on the nerve
of the one-generator monoid the simplex of increments
\((m_1,\ldots,m_d)\) with barycentric coordinates \(t_i\)
maps to
\[
 \exp\left(2\pi i\sum_{j=0}^d t_j
                              \sum_{k=1}^{j}m_k\right).
\]
Deleting the first vertex changes the lifted affine function
by an integer, while the other faces and degeneracies are
immediate. Addition maps to multiplication, and the generator
has degree one. The one-dimensional equivalence follows from
the integer comma calculation of Proposition~\ref{prop:paths-exact-colimits}.
Finite products give the assertion in each finite set of
coordinates. Both sides for general \(S\) are filtered unions
of subcomplexes of this form, proving the assertion by compactness.

In product cells, structure maps preserve skeleta. A cell on
\(q\) coordinates maps to the cell on the image if the function
is injective on those coordinates; otherwise it maps to the
\((q-1)\)-skeleton. Use mod-two chains to suppress permutation
signs. In the simplicial replacement a base simplex of dimension
\(p\) contributes its product with a cell of dimension \(q\)
in the initial fibre. Faces in that fibre cancel, and a base
face lowering the fibre dimension contributes nothing to
the cellular boundary, since then the total dimension drops by
at least two. The complex therefore splits by \(q\), exactly
as for increasing injections in Proposition~\ref{prop:paths-exact-colimits}.
In degree two the summand \(q=2,p=0\) has homology the colimit
on unordered pairs of distinct coordinates with collided pairs
sent to zero. Its class on \(\{f,g\}\) is nonzero. Indeed,
the indicator of the union of the component of \((f,g)\)
with its transpose is symmetric, vanishes on the diagonal
and is preserved by every transition. It gives a compatible
linear functional taking value one there. The circle has zero
second homology.

This is a calculation of a mod-two obstruction for a
one-colour diagram. The integral two-colour cycle gives the
stronger claim about the integral injectivity test without
any change of coefficients.
'''
unbounded=r'''\paragraph{Unbounded sets of ordinals.}
The failure of the comparison in
Proposition~\ref{prop:paths-exact-colimits} persists if one
uses only the ordinals \([n]\) with \(n\) in any unbounded
subset \(S\subseteq\mathbb N\), with all increasing injections
between them. Denote this full category by \(A_S\).
The affine cone of Lemma~\ref{lem:total-ordinal-affine-cones}
can be postcomposed with an injection into an ordinal of
the allowed size. It therefore equalizes affine parallel
arrows within \(A_S\), just as in
Theorem~\ref{thm:total-ordered-injections}. Two objects still
have a common target. Consequently abelian colimits over
\(A_S\) are exact, and the category is totally aspherical
for the nerve localizer. It is not filtered, since distinct
parallel injections into a larger allowed ordinal cannot be
equalized.

Even if \([k-1]\) does not belong to \(A_S\), the restricted
set of ordered \(k\)-subsets has connected category of elements:
given any two marked ordinals, identify the marks in order,
interleave the remaining elements separately in each gap and
embed the result into an allowed ordinal. Thus the free
abelian diagram has colimit \(\mathbb Z\). All its positive
derived colimits vanish by exactness. For \(k=1\) this argument
also identifies every coordinate generator in the categorical
colimit, giving \(\mathbf B\mathbb N\). For \(k=0\) use
connectedness. The same product-cell or replacement calculation
as in Proposition~\ref{prop:paths-exact-colimits} gives integral
homology \(\mathbb Z\) in every nonnegative degree for the
source of the comparison.
'''
other=s[s.index(r'\paragraph{Detecting'):s.index(r'\paragraph{Forcing')]
other=other.replace('The first family of tests enforces the conclusion of',r'''Instead of the first one-object test one can use discrete
diagrams multiplied by the fixed category \(\mathbf B\mathbb N\).
Assume injectivity in degree two over \(R\) for these comparisons.
This enforces the conclusion of''').replace(r'This contradicts \textup{(iii)}.',r'This contradicts injectivity.')
spec=(W/'independent.tex').read_text().split(r'In the bar spectral sequence')[1]
other+=r'''
\paragraph{The spectral sequence with one colour.}
In the universal weak equivalence problem the comparison of
the constant terminal diagram implies that \(BA\) contracts
weakly for a nonempty connected component. Assume the first
test for actions and take \(k=\mathbb F_2\) and
\(D(c)=\mathbf B M_c\) in the one-colour construction above.
Write \(C\) for the component of \((f,g)\).
In the bar spectral sequence''' +spec
three=r'''\subsection{Three objects and short strings}
\begin{theorem}[A vanishing test with three fixed objects]
\label{thm:cc-three}
'''+t[t.index('For a small category'):t.index('The assertions reduce')]+r'''\end{theorem}
\begin{proof}
'''+t[t.index('The assertions reduce'):t.index(r'\paragraph{Sufficiency.}')]+r'''
By Proposition~\ref{prop:diagram-actual}, filteredness suffices for
the full comparison. We prove necessity even for the vanishing test.
'''+t[t.index(r'\paragraph{Fixed graphs'):]+r'''
\end{proof}
'''+(N/'controls.tex').read_text()
three=three.replace('the strongest','the strongest').replace('By the Eilenberg--Zilber','By the Eilenberg--Zilber')


def strip(t):
 return re.sub(r'^%[^\n]*\n','',t,flags=re.M).replace('thm:cc-comparison','thm:cat-colimit-class')
one=strip((W/'single_colour.tex').read_text());ordinal=strip((W/'ordinal_subsets.tex').read_text())
other=other.split(r'\paragraph{The spectral sequence')[0]
body='\n\n'.join([intro,a,head,b,start,c,end,e,other,one,aux,ordinal,unbounded,three])
body=body.replace('Thus under injectivity','Thus under degree-two injectivity').replace('Summing with the signs of the path','Summing with the signs of the cycle')
body=body.replace(r'\paragraph{Unbounded sets of ordinals.}',r'\paragraph{Proof by affine cones.}').replace(r'By the'+'\nEilenberg--Zilber comparison',r'By the product-cell description of Section~\ref{subsec:cc-one-colour}')
body=body.replace('We use homology of nerves','We use homology of nerves').replace(r'The two-colour monoid is exactly',r'The two-colour monoid is exactly')
body=body.replace(r'with a finite',r'with a finite')
body=re.sub(r'\n{3,}','\n\n',body)
(V/'assembly.tex').write_text(body)
print('body',len(body))

