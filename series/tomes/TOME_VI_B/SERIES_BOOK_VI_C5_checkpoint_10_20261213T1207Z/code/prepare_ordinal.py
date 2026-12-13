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

W=B/'records/stage_tests';T=B/'records/ordinal_extension';T.mkdir(exist_ok=True)
def get(d,n):
 p=H/d/n;u=R.parent/('independent_'+d);u.mkdir(exist_ok=True)
 if not (u/n).exists():shutil.copy2(p,u/n)
 elif sha(p)!=sha(u/n):
  (u/n).unlink();shutil.copy2(p,u/n)
 return p.read_text()
for d in ('b1_next','b1_chain_verify','b1_hom_verify','b1_terminal_verify','constant_ind','hammock_sources','b1_nullity','b1_wvp'):
 if (H/d).is_dir():
  for p in (H/d).iterdir():
   if p.is_file() and p.suffix in {'.tex','.md','.tsv','.sha256','.bib','.jsonl','.json','.py'} and 'wrapper' not in p.name and 'smoke' not in p.name and 'testbook' not in p.name:
    get(d,p.name)
  for n in ('scope.txt','frozen-utc.txt','SHA256SUMS'):
   if (H/d/n).is_file():get(d,n)
def middle(s,a,b):return s[s.index(a):s.index(b,s.index(a)+len(a))]
ex=get('b1_next','external.tex')
defi=get('b1_next','definability.tex')
ord1=(W/'ordinal_root.tex').read_text()
ord2=(W/'solution_root.tex').read_text()
chain=get('b1_chain_verify','chain.tex')

body=ex.replace(r'\section{One external replacement and a test on its endomorphisms}',r'''\section{Replacing one map at the size of the universe}
\label{sec:external-universe}
An obstruction to a small construction can be measured without
asking that the construction be small. Build one replacement in
the ambient universe, but always test it with maps from the
original one. The issue then becomes a bound on the image of
a single endomorphism.
''').replace('with $H$ the interval horns','with $H$ the interval horns')
body=body.replace(r'\paragraph{A replacement at the size of the universe.}',r'''\begin{proposition}[The external replacement]
\label{prop:external-replacement}
Each small \(f:X\to Y\) has an external replacement
\(X\stackrel{j}{\longrightarrow}E\stackrel{p}{\longrightarrow}Y\)
using small \(D\)-cells, with \(|E|\leq\kappa\) and \(p\) right
orthogonal in the lifting sense to every small member of \(D\).
The map \(f\) is in \(D\) exactly when \(p\) has a section under
\(X\).
\end{proposition}
\begin{proof}''')
body=body.replace(r'\paragraph{The endomorphism criterion.}',r'''\end{proof}

\begin{theorem}[The image of one endomorphism]
\label{thm:small-image-external}''')
body=body.replace(r'\paragraph{Proof.}',r'''\end{theorem}
\begin{proof}''')
body=body.replace(r'\paragraph{What a refutation would require.}',r'''\end{proof}

\paragraph{What a refutation would require.}''')
body=body.replace('For any small monomorphism $f$ it follows that','A section under $X$ forces $f$ to be monic since $j$ is monic. For any small monomorphism $f$ it follows that')
body=body.replace('Here are the\nsize and closure details.',r'''Here are the
size and closure details. We use the generators and endpoint
calculation of Theorem~\ref{thm:interval-factorization}.''')

body+='\n\n'+ord1
body+=r'''
\paragraph{All dimensions of the last comparison.}
Write \(P_0=X\) and \(P_\alpha=\bigcup_{\xi<\alpha}E_\xi\)
at positive stages. Put \(D_S=C\cap V_S\), and write
\(b:1\amalg1\to J\) for the two ends.
'''+chain[chain.index(r'Calculate $E_\kappa'):].replace('Calculate','Form')
body+='\n\n'+ord2

small=get('b1_terminal_verify','terminal.tex')
h=middle(small,r'\paragraph{Only one failed square',r'\section{Why a test')
body+=r'''
\begin{proposition}[One square at each replacement]
\label{prop:one-square-stage}
At cofinally many stages \(S\) choose a replacement \(E_S\)
of \(f\). At each such stage at which \(p_S\) fails to lift
against \(D\), choose just one failed square. Attach its cell
to \(E_S\) over \(Y\), obtaining \(P_S\). Then
\(\mathcal D_f\) has a small weakly terminal family if and
only if there is a small family of its objects receiving maps
from all these \(P_S\), each to some family member.
For \(f\in l(r(H))\) one may test instead one failed original
horn, whenever present, using just the generating monomorphisms.
\end{proposition}
\begin{proof}
''' + h[h.index('For each chosen'):].replace('$K_f$',r'$\mathcal D_f$').replace('a small set of receivers','a small family as above',1).replace('common stage\nfor the receivers','common stage\nfor the first maps of the receiving objects, which therefore\nmap into every later replacement by lifting,').replace('the criterion holds','Theorem~\\ref{thm:one-arrow-upper-bound} applies with its equivalent conditions satisfied').replace('a small\nset of receivers','a small family of receiving objects') + r'''\end{proof}

\subsection{Why the first attachment does not simplify the question}

A one-step factorization starts with a square from one of the
specified horns to the map in question. Attach the horn's
codomain along the given top arrow and keep the prescribed
map out to the target. In discussing this construction below,
all monomorphisms are allowed as the second argument of a horn.
A receiver is a factorization to which a given one maps under
the source and over the target.

\begin{proposition}[Delaying the interval family]
\label{prop:delayed-intervals}
If the inclusion fails for any small base with any specified
family, it fails on another small base for a left map whose
one-step factorizations have a weakly terminal object among
themselves.
\end{proposition}
\begin{proof}
''' + small[small.index(r'For an individual section'):small.index(r'If the two Lawvere endpoints')]+r'''
\end{proof}
If the two Lawvere endpoints of the new base are added too,
use one receiver for each. The example is still negative if
the original one was: their projections are weak and adjoining
horns enlarges the left class. This reduction concerns a test
at the original source only. It gives no example without the
initial assumption of failure.

'''
body=body.replace('a single original horn', 'a single original horn')
body=body.replace(r'\section{One external',r'\section{One external')

defi=defi.replace(r'\paragraph{A single bounded test.}',r'''\begin{proposition}[One parameter for every size bound]
\label{prop:single-parameter-reflection}
If the inclusion fails, there is a single \(T\in\mathcal B\)
such that no small \(S\subseteq W\) accounts for all the given
projections on \(T\) in \(V(S)\). For this same \(T\) there
are members of \(\mathcal G_T\) of arbitrarily large size which
are not small filtered colimits of strictly smaller members.
They need not be intervals of the original family.
\end{proposition}
\begin{proof}''')
defi=defi.replace(r'\subsection{A definability criterion',r'''\end{proof}

\subsection{A definability criterion''')

defi=defi.replace('Suppose that for every $T',r'\begin{theorem}[Definable intermediate classes]'+'\n'+r'\label{thm:definable-intermediate-classes}'+'\n'+'Suppose that for every $T')
defi=defi.replace('It is enough that each', 'The lifting inclusion holds if each')
defi=defi.replace(r'\paragraph{Proof by collapse.}',r'''It also holds when each of the classes has a \(\Sigma_2\) definition
and for each definition there is in \(U\) a supercompact cardinal
above the ranks of the parameters and the signature coding \(A\).
\end{theorem}
\begin{proof}''')
defi=defi.replace('JEMS 17 (2015), Theorems 5.1 and 7.5.',r'\cite[Theorems~5.1, pp.~561--562, and 7.5, pp.~572--573]{BCMR2015}.')
defi=defi.replace('Theorem 5.2(a)\nof the same paper',r'Theorem~5.2(a) of the same paper \cite[p.~563]{BCMR2015}')
defi=defi.replace(r'The $\Sigma_1$ proof uses',r'''\end{proof}

The $\Sigma_1$ proof uses''')
body+='\n'+defi
body=body.replace(r'\mathcal P_A$ of the chapter.',r'\mathcal P_A$ of Lemma~\ref{lem:filtered-minimum-test-set}.')
body=body.replace('A small solution set','A small solution set')
body=body.replace('a small family as above\nif','a small family as above\nif')
body=body.replace(r'$\mathcal G_T$ of size',r'$\mathcal G_T$ of size')

def before(marker,s):
 global body
 assert body.count(marker)==1,marker
 body=body.replace(marker,s+'\n\n'+marker)
before('% GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; root.\n'+r'\subsection{A strictly ordered', (T/'small_hom_root.tex').read_text()+'\n'+(T/'internal_root.tex').read_text())
body=body.replace('The adjusted backward obstruction would apply.',r'''Restrict to $E_{\alpha+1}$, where $E_\alpha$ contains all those
images. At each step lift the endpoint horn on
$X\hookrightarrow E_{\alpha+1}$ against $p_\alpha$, starting
with the map just obtained. The last map is strictly under $X$,
contradicting the backward obstruction.''')
body=body.replace('at a stage.\n\n'+r'\end{proof}'+'\n\n'+r'\subsection{Why', 'at a stage.\n\n'+r'\end{proof}'+'\n\n'+r'\subsection{Why')
a=body.index('Consequently the selected $P_S$ alone')
b=body.index('Necessity follows',a)
body=body[:a]+r'''Suppose a small family receives all the selected $P_S$.
Choose a common stage for the first maps of its members. Each
member then maps to every later replacement by lifting.
A selected failure there would give a forbidden map $P_S\to E_S$.
Thus a chosen later replacement is already right to $D$.
'''+body[b:]
fib=get('b1_terminal_verify','fibre.tex')
before(r'\subsection{Why the first attachment',fib[fib.index('For the failed-square'):].replace('For the failed-square',r'\paragraph{One value in the target.}'+'\n'+'For the failed-square'))
depth=get('b1_terminal_verify','depth.tex')
depth=depth.replace(r'\section{The same reduction at any prescribed finite depth}',r'\subsection{Any prescribed finite number of rounds}')
depth=depth.replace(r'Fix an integer',r'''\begin{proposition}[A bound on the number of rounds]
\label{prop:delayed-finite}
Fix an integer''').replace(r'\paragraph{The additional diagram',r'''\end{proposition}
\begin{proof}
\paragraph{The additional diagram''')
depth=depth.replace('This proves weak terminality for the claimed\nfinite-depth category. It follows','This proves weak terminality for the claimed\nfinite-depth category.\n'+r'\end{proof}'+'\nIt follows')
before(r'\section{Reflection of the interval projections',depth)
body=body.replace(r'$\mathcal D_T$ be ',r'$\mathcal D_T$ is ')
body=body.replace('Choose a rank $V_','Choose a limit rank $V_')
body=body.replace('and the accessible-localizer model theorem.',r'''and the model structure for accessible localizers
\cite[Theorem~1.4.3, pp.~53--54]{Cisinski2006}.''')
body=body.replace(r'\paragraph{The additional diagram direction.}', 'We first introduce a diagram direction in which maps to a discrete graph can be controlled.')
body=body.replace('at positive stages. Put','at positive stages. Here we are considering the sequence in the negative case. Put')
body=body.replace('The initial five hypotheses', 'The five hypotheses of Theorem~'+r'\ref{thm:interval-factorization}')
body=body.replace(r'\(F_{\mathcal I}\)',r'\(F_{\mathcal I}\)')
body=body.replace('in the small universe.', 'in the small universe.')
body=body.replace('\n\n\n','\n\n')

before(r'\subsection{A strictly ordered family',(T/'abs_root.tex').read_text())
(T/'assembly.tex').write_text(body)
print(len(body),re.findall(r'\\label\{([^}]+)\}',body))

