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



U=B/'records/independent_kan_nonpointwise';V=B/'records/kan19'
U.mkdir(exist_ok=True);V.mkdir(exist_ok=True)
for p in (H/'kan_nonpointwise').iterdir():
 if p.is_file() and (p.name in ('SHA256SUMS','completed-utc.txt','finite_test.log') or p.suffix in ('.md','.py','.tex')):
  if not (U/p.name).exists():shutil.copy2(p,U/p.name)
  assert sha(p)==sha(U/p.name)
def g(name):return re.sub(r'^%[^\n]*\n','',(U/name).read_text(),flags=re.M)
p=g('global_adjoints.tex').replace(r'BG',r'\mathbf B G').replace(r'BK',r'\mathbf B K')
v=g('one_object_variant.tex').replace(r'BG',r'\mathbf B G').replace(r'BK',r'\mathbf B K').replace(r'\begin{remark}',r'\paragraph{A one-object variant.}').replace(r'\end{remark}','')
body=r'''\section{Which Kan extensions suffice for base change?}
\label{sec:kan-global-coverings}
Grothendieck extends the two ordinary base-change formulas from
sets to more general coefficients in Chapter~II, manuscript
pp.~39--40
(\href{https://grothendieck.umontpellier.fr/157-1.pdf\#page=183}{Montpellier
157-1, scans 183--184}, edition p.~26, between (3.9) and (3.10)
\cite{GrothendieckDerivateursIIEdition}). Which existence
hypothesis is needed? We separate the existence of the relevant
pointwise extensions from the existence of the adjoints for the
four maps of the square.

\hispassage{ii-transfer}
\hispassage{ii-transfer-hypothesis}

\begin{proposition}[The ordinary coefficient formula]
\label{prop:kan-pointwise-ordinary}
Use the strict pullback and presheaf convention of
Theorem~\ref{thm:smooth-proper-universal-base-change}.
At the \(W_0\) level call a map smooth when all incoming
lift categories are nonempty and connected, and proper when
all outgoing lift categories are nonempty and connected.
Let the coefficients form any locally small category. Assume
the indicated pointwise extensions exist. Then
\[
\begin{aligned}
 f'_!g'^*&\longrightarrow g^*f_!
       &&\text{is invertible if $f$ is smooth or $g$ proper},\\
 g^*f_*&\longrightarrow f'_*g'^*
       &&\text{is invertible if $f$ is proper or $g$ smooth}.
\end{aligned}
\]
\end{proposition}
\begin{proof}
The left comparison at \(y'\) is induced on colimits by
\[
 ((y'\downarrow f'))^{\rm op}\longrightarrow
 ((gy'\downarrow f))^{\rm op}.
\]
Indeed the maps of its cocone are the structural maps of the
original colimit at the images of the objects of the first index,
as is seen by restricting the unit. For an object \((x,\gamma)\)
the comma category for finality is opposite to
\(K(x,y',\gamma)\) in the proof of the cited theorem.
For smooth \(f\) the subcategory \(S\) there is nonempty and
connected, and each \(S/d\) is nonempty. Thus every object is
connected to \(S\) by an edge. For proper \(g\) use \(T\)
and the categories \(d/T\). In both cases \(K\) is nonempty
and connected. To extend a cocone choose an object in each of
these comma categories and compose the corresponding arrows.
Connectedness gives independence, and using precomposition
to make the choices along an arrow proves naturality.
This proves the left assertion. Oppose both the indexing
categories and the coefficient category to obtain the right
one. No assumptions on unrelated limits or colimits enter.
\end{proof}

Even for an individual diagram the two ordinary universal
properties can give a different answer. Here is a finite
calculation, in covariant notation. Let \(Y=(y\leftarrow x\to z)\)
and take \(X\to Y\) to be two copies of the identity and
two extra isolated points over \(y,z\), respectively. This
is a discrete opfibration. Change base along \(\{y\}\to Y\).
In presheaf notation all indexing categories are replaced by
their opposites, so the vertical map passes the incoming test.
Use the coefficient poset
\[
  a,b<u,v,\qquad u,v<t,\qquad u,e<s
\]
on the seven listed elements, with no other strict inequalities
except by transitivity. Take the two diagrams on the copies of
\(Y\) constant at \(a,b\) and give the isolated points the
values \(v,e\).

A diagram on \(Y\) receiving the given diagram by restriction
must take \(z\) to \(s\), the only upper bound of \(a,b,e\).
Hence \(x\) must go to \(u\), the only common upper bound
of \(a,b\) below \(s\). The value at \(y\) must dominate
both \(u,v\), so is \(t\). These values work, giving the
left extension. Over the point \(y\) the left extension is
the join of \(a,b,v\), namely \(v\). The comparison is
\(v<t\). Changing both isolated values to \(t\) would
allow either \(u\) or \(v\) at \(x\), with no least choice.
Thus this first example does not give a left adjoint defined
everywhere. The next one does.

'''+p+r'''
Passing from covariant functors to presheaves here does not
change a single comparison. Inversion identifies each groupoid
with its opposite and commutes with all four functors. Even
the existence of the adjoints with an extra diagram parameter
does not suffice. For every small \(I\), application of
\(\operatorname{Fun}(I,-)\) to a unit and counit preserves their
triangle identities. By currying this gives the adjoints after
taking products with \(I\). In contrast, the pointwise formulas
require the colimits or limits at the individual comma categories.

For any nonempty \(I\) the constant families still witness the
failures, by evaluation at one object.
'''+v
(V/'assembly.tex').write_text(body)
print(len(body))

