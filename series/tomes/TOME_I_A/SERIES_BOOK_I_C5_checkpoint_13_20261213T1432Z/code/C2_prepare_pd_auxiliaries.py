"""Integrate checked PD auxiliaries; stage full finite main pending point-free gate."""
from pathlib import Path
import re,json,csv,hashlib,datetime
R=Path(__file__).resolve().parents[1];REC=R/'records/C2_INTEGRATION';src=REC/'PD_CURRENT_TARGET.tex';text=src.read_text();ls=text.splitlines();NOW=datetime.datetime.now(datetime.timezone.utc).isoformat()
assert hashlib.sha256(src.read_bytes()).hexdigest()=='193766ed5452c83ffd6de4ee4d09ffca171e6f2d7822501bb3de68f3d163320a'
labels={'proposition-pd-foundations':'c2pdaux:foundations','theorem-pd-ordinary-known':'c2pdaux:ordinary','lemma-pd-boolean-interpretation':'c2pdaux:boolean','proposition-pd-graded-flatness':'c2pdaux:flat','theorem-pd-finite-detection':'c2pdaux:finite','theorem-pd-sharpness':'c2pdaux:sharp','theorem-pd-absolute-topos':'c2pd:absolute-topos','lemma-pd-inverse-tor':'c2pd:tor','lemma-pd-inverse-envelope':'c2pdaux:inverse-envelope','eq-pd-comparison':'c2pdaux:comparison','eq-pd-exterior-tor':'c2pdaux:exterior-tor','eq-pd-boolean-localization':'c2pdaux:boolean-localization','eq-pd-boolean-equality':'c2pdaux:boolean-equality','eq-pd-quotient-equality':'c2pdaux:quotient-equality'}
keys={'Stacks2026P26':'Stacks','Mao2024':'c2pd:Mao','Quillen1968P26':'c2pd:Quillen1968','Barr1974':'c2pd:Barr','AvilesZapata2018':'c2pdaux:AvilesZapata'}
def adapt(s):
 for k,v in labels.items():s=s.replace('{'+k+'}','{'+v+'}')
 for k,v in keys.items():s=s.replace('{'+k+'}','{'+v+'}')
 for k,v in [(r'\FF',r'\mathbf F'),(r'\ZZ',r'\mathbf Z'),(r'\QQ',r'\mathbf Q'),(r'\BB',r'\mathbb B'),(r'\Sh',r'\operatorname{Sh}'),(r'\val',r'\CtwoTruth')]:s=re.sub(re.escape(k)+r'(?![A-Za-z])',lambda _:v,s)
 s=s.replace(r'\begin{maintheorem}',r'\begin{theorem}').replace(r'\end{maintheorem}',r'\end{theorem}')
 s=s.replace(r'Proposition~\ref{c2pd:absolute-topos}',r'Theorem~\ref{c2pd:absolute-topos}')
 return s
header=r'''\section{Foundations, Boolean names and finite compatibility}
\label{sec:c2pdaux}
\emph{Methods: finite PD monomials, square-zero quotients, explicit Boolean names,
finite ordinary filtrations and Koszul syzygies.}

We now make the auxiliary constructions used in the absolute theorem explicit.
The ordinary comparison is the known theorem of Mao and Quillen. The Boolean
argument below also gives a direct construction of the correspondence whose
categorical form was used above; both presentations concern the same map.
Let $A$ be a commutative ring object in a Grothendieck topos and $I\subset A$
an arbitrary ideal. Put $B=A/I$ and $M=I/I^2$, and write $(D,J,\gamma)$ for
its absolute classical PD envelope. No regularity is assumed in the first
subsection. Let $F^nD=J^{[n]}$ as in the preceding section, and write
\begin{equation}\label{c2pdaux:comparison}
 c_{A,I}:\Gamma_B(M)\longrightarrow\gr_FD,
 \qquad\gamma_n(\bar x)\longmapsto\gamma_n(u(x))\bmod F^{n+1}D.
\end{equation}
The conormal identification constructing this map is proved below.
An ideal is called Quillen-quasiregular, or weakly regular in the source, when
$M$ is flat and the canonical graded-algebra map
\begin{equation}\label{c2pdaux:exterior-tor}
 \theta:\bigwedge_B^\bullet M\longrightarrow\operatorname{Tor}^A_\bullet(B,B)
\end{equation}
is an isomorphism with the degree-one sign fixed in the preceding section.

\subsection{Foundations without regularity}
'''
body=header+adapt('\n'.join(ls[221:334]))+'\n'
body+=r'''
\subsection{The full inverse-image comparison}
\begin{lemma}\label{c2pdaux:inverse-envelope}
For a geometric morphism $g:\mathcal F\to\mathcal E$ and an ideal $I$ in a
commutative ring object $A$ of $\mathcal E$, geometric inverse image,
with coefficient ring $g^*A$, preserves the absolute PD pair $(D,J,\gamma)$,
the free graded algebra $\Gamma_{A/I}(I/I^2)$, every divided-power filtration
level, the graded quotients and the canonical comparison $c_{A,I}$.
\end{lemma}
\begin{proof}
Lemma~\ref{c2pd:algebra} gives the canonical envelope and free-algebra
identifications by the lifted adjunction on PD pairs. It preserves the
structural map $A\to D$, the included ideal, and every divided-power
operation. Each filtration level is the sum of the images of the maps
$(d,x_1,\ldots,x_s)\mapsto d\prod_j\gamma_{r_j}(x_j)$ with
$\sum_jr_j\geq n$. Finite products, coproducts and images commute with $g^*$;
therefore the filtration subobjects agree. Exactness gives their successive
quotients, as proved in Lemma~\ref{c2pd:filtration}. On a divided-power generator
both resulting graded maps send $\gamma_n(\bar x)$ to
$\gamma_n(u(x))\bmod F^{n+1}$. Thus the transported map is exactly the canonical
comparison. This proves all the assertions, including the identity of maps.
\end{proof}

\subsection{A direct Boolean-name construction}
\providecommand{\CtwoTruth}[1]{\left\|#1\right\|}
Barr's theorem supplies a conservative geometric inverse image from a Boolean
cover \citep[Theorem~4.1, p.~275]{c2pd:Barr}:
\begin{equation}\label{c2pdaux:boolean-localization}
 b:\operatorname{Sh}(\mathbb B)\longrightarrow\mathcal E.
\end{equation}
It preserves finite limits and all colimits. The Boolean site need not have
points. The following explicit argument retains the set-sized construction
and the flatness quantifier on every Boolean part.
'''
body+=adapt('\n'.join(ls[462:691]))+'\n'
# Complete source statements are retained; no proof paragraph in selected ranges is elided.
(R/'chapters/08_pd_auxiliaries.tex').write_text(body)
# Add the precise flatness clause to the already fully proved Tor lemma.
f=R/'chapters/08_absolute_pd.tex';s=f.read_text();needle='\\begin{lemma}\\label{c2pd:tor}\nThere is a canonical multiplicative identification'
repl='\\begin{lemma}\\label{c2pd:tor}\nFor any geometric morphism \\(g:\\mathcal F\\to\\mathcal E\\), inverse image with its coefficient ring \\(g^*A\\) preserves flat modules. For the commutative ring object \\(A\\) and quotient \\(B=A/I\\), there is a canonical multiplicative identification'
assert needle in s;s=s.replace(needle,repl)
needle='\\begin{proof}\nChoose the functorial simplicial free commutative \\(A\\)-algebra resolution'
repl='\\begin{proof}\nThe flatness assertion is Lemma~\\ref{c2pd:flat}, whose proof applies to arbitrary sheaf modules.\nChoose the functorial simplicial free commutative \\(A\\)-algebra resolution'
assert needle in s;s=s.replace(needle,repl);f.write_text(s)
units=[]
for old,new in [('proposition-pd-foundations','c2pdaux:foundations'),('theorem-pd-ordinary-known','c2pdaux:ordinary'),('lemma-pd-inverse-envelope','c2pdaux:inverse-envelope'),('lemma-pd-boolean-interpretation','c2pdaux:boolean'),('proposition-pd-graded-flatness','c2pdaux:flat'),('lemma-pd-inverse-tor','c2pd:tor')]:
 units.append([new,'08_absolute_pd.tex' if old=='lemma-pd-inverse-tor' else '08_pd_auxiliaries.tex',['divided powers: '+old],['PAPER:193766ed5452:'+old]])
(REC/'UNIT_MANIFEST_PD_AUXILIARIES.json').write_text(json.dumps(units,indent=2)+'\n')
bib={'c2pdaux:AvilesZapata':r'\bibitem{c2pdaux:AvilesZapata} Antonio Avil\'es and Jos\'e M. Zapata, \emph{Boolean-valued models as a foundation for locally $L^0$-convex analysis and conditional set theory}, arXiv:1709.07185v5 (26 January 2018), Section~1, Theorems~1.1--1.4. \url{https://arxiv.org/abs/1709.07185v5}.'}
(REC/'PD_AUXILIARIES_BIBITEMS.json').write_text(json.dumps(bib,indent=2)+'\n')
# Stage the two finite main units separately until the explicit point-free check is complete.
finite=r'''\section{Finite detection of prescribed base powers}
\label{sec:c2pdaux:finite}
\emph{Methods: truncated monomial spanning, finite filtration induction,
Koszul boundaries and a Frobenius-semilinear square-zero model.}

A sequence $x_1,\ldots,x_r$ is Koszul-regular if its Koszul complex has zero
positive homology. Fix a PD pair $(\Lambda,H,\delta)$ and a ring map
$\lambda:\Lambda\to A$ with $\lambda(H)\subset I$. The relative classical
envelope has the extra requirement that the composite from the base preserve
all prescribed operations. Let $q:D\to D_{\rm rel}$ be the canonical map.
The coefficient ring $\Lambda$ need not have characteristic $p$.
'''
for name in ['theorem-pd-finite-detection','theorem-pd-sharpness']:
 m=re.search(r'\\begin\{maintheorem\}(?:\[[^\]]*\])?\s*\\label\{'+name+r'\}[\s\S]*?\\end\{maintheorem\}',text);assert m;finite+=adapt(m[0])+'\n\n'
finite+=r'''\begin{lemma}[The relative quotient]\label{c2pdaux:relative-quotient}
The relative envelope is the quotient of the absolute envelope by the
smallest PD-stable ideal $K\subset J$ containing all discrepancies
$\gamma_n(u(\lambda(h)))-u(\lambda(\delta_n(h)))$, for local $h\in H$ and $n>0$.
Its filtration is $(F^nD+K)/K$.
\end{lemma}
\begin{proof}
A morphism from the absolute envelope to any target PD pair under $(A,I)$
preserves the base powers exactly when it kills all the displayed differences.
Its kernel intersected with $J$ is PD-stable, so this is equivalent to killing
$K$. The quotient PD structure therefore has exactly the relative universal
property. Every section of its PD ideal locally lifts to $J$, and each finite
PD monomial lifts with it. The divided-power filtration is consequently the
quotient filtration. This proves the assertions for rings and for sheaves.
\end{proof}
'''
finite+=adapt('\n'.join(ls[812:831]))+'\n'
# Make the surjection-plus-injection step fully explicit.
needle='They are unit multiples of distinct basis monomials in the free divided-power algebra.'
finite=finite.replace(needle,needle+' Let $V_n$ be the free $B$-module on these truncated monomials. The spanning map $V_n\\twoheadrightarrow I_C^n/I_C^{n+1}$ is surjective, and its composite into $F^nD/F^{n+1}D$ is injective by the displayed basis. Hence the spanning map is also injective, and the second map is injective as well: lift any element of its kernel to $V_n$ and use injectivity of the composite.')
finite+=r'''
\subsection{An alternative filtered calculation}
The independently reconstructed ordinary proof used a second way to identify
the truncated graded ring. We retain that method explicitly. Koszul regularity
gives $\gr_I A=B[X_1,\ldots,X_r]$ on the conormal basis
\citep[Tag~062I]{Stacks}. If a filtered ring $R$ has $x\in G^dR$ with
non-zero-divisor initial form, then for every $n\ge d$,
\[
 (x)\cap G^nR=xG^{n-d}R.
\]
Indeed, if $xa\in G^nR$ but $a\notin G^{n-d}R$, there is a largest
$j<n-d$ with $a\in G^jR$. Its nonzero initial class remains nonzero after
multiplication by the initial form of $x$. This places a nonzero initial class
of $xa$ in degree $j+d<n$, a contradiction. Elements lying in every filtration
level already belong to $G^{n-d}R$, so separatedness is not needed.
It follows that the associated graded of $R/(x)$ is the quotient of the
associated graded by the initial form. Applying this successively to the
regular initial forms $X_1^p,\ldots,X_r^p$ gives
\[
 \gr_{I_C}C=B[X_1,\ldots,X_r]/(X_1^p,\ldots,X_r^p).
\]
The factorial basis comparison then proves the same finite embedding into
$D$. The direct spanning proof above avoids this extra filtered-ring input;
both arguments use a finite filtration on $C$, not separation of the full
PD envelope.

\subsection{Every part of the sharp example}
'''
finite+=adapt('\n'.join(ls[852:868]))+'\n'
(R/'chapters/08_pd_finite.tex').write_text(finite)
(REC/'PD_FINITE_STAGED_UNIT_MAP.json').write_text(json.dumps([[labels[k],'08_pd_finite.tex',[c]] for k,c in [('theorem-pd-finite-detection','PD finite compatibility'),('theorem-pd-sharpness','PD sharpness')]],indent=2)+'\n')
# This map is deliberately not named UNIT_MANIFEST until the whole claimed gate is ready.
(REC/'PD_AUXILIARIES_INTEGRATION_RECEIPT.json').write_text(json.dumps({'at':NOW,'current_source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'selected_source_lines':[[222,334],[463,691]],'auxiliary_units':6,'approved_occurrences':6,'full_selected_proofs_retained':True,'literal_transformations':{'labels':labels,'citation_keys':keys,'macros':'Expanded font macros; Boolean truth values use double bars; standard theorem environment.'},'source_aware_current_review':'Full foundations, inverse-image, Boolean construction and flatness checked against the preserved independent main proof and actual current target. No fresh blind credit for this extraction.','finite_and_sharp_text_staged':True,'finite_gate':'Ordinary independent proof and review pass. Point-free extension is separately assigned; finite text is not yet wired or registered as printed.','files':{n:hashlib.sha256((R/'chapters'/n).read_bytes()).hexdigest() for n in ['08_absolute_pd.tex','08_pd_auxiliaries.tex','08_pd_finite.tex']}},ensure_ascii=False,indent=2)+'\n')
with (REC/'PD_AUXILIARIES_CHECK_EVENTS.tsv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=['statement_id','date','who','type','outcome','evidence','independence'],delimiter='\t',lineterminator='\n');w.writeheader()
 for u in units:w.writerow({'statement_id':u[0],'date':NOW,'who':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; integrate_tome_a','type':'source-aware complete proof and exact-scope integration','outcome':'PASS exact auxiliary scope; no new independent reconstruction claim','evidence':'records/C2_INTEGRATION/PD_AUXILIARIES_INTEGRATION_RECEIPT.json; records/C2_INTEGRATION/PD_EXACT_BINDING_AND_INTEGRATION.json; '+u[1],'independence':'Target already exposed; auxiliary proof checked against complete target and sealed main proof.'})
print(json.dumps({'auxiliary_characters':len(body),'staged_finite_characters':len(finite),'new_auxiliary_units':6,'staged_finite_occurrences':4}))
