from topology_edit import addlines,addpatches,addterms
addterms(r'''
défini|définie	defined|defined
comme, c'est	as, it is
qui est notre cas	which is our case
formée|formé	formed|formed
chaque|chacune	each|each
Recollement	Gluing
sousd. de	subdivision of
sousd	subdivision
tt élément de	every element of
On va prouver que	We are going to prove that
par une	by a
C 4 revu et corrigé -- cf	C 4 revised and corrected -- cf
cor.) donc	corollary) hence
induite par la	induced by the
''')
addlines(r'''
156-4_scan050:26	\margin{\begin{tikzpicture}[x=.5cm,y=.5cm]\draw(0,0)--(0,1.5);\draw(.13,0)--(.13,1.5);\end{tikzpicture}}\uline{C 7} (\deleted{\unsure{D|R}}Gluing \unsure{of|of} subdivisions) Let $F$ be a figure, \deleted{\unsure{each|each} \illegible{2} \unsure{figure}, \unsure{every|and}} \inserted{$F_i$ subfigures} \deleted{$X\unsure{\in|\subset}$} such that $F=\bigcup F_i$. Let, for every $i$, $F'_i$ be a subdivision of $F_i$, and suppose
156-4_scan051:8	\uline{Corollary} For two subdivisions \inserted{$F',F''$ of $F$} to be equal, it is necessary and sufficient that they induce \unsure{the|the} same subdivision on each elementary subfigure $F_X$ .i.e. on each multistratum.
156-4_scan051:17	\deleted{That said,} There is something to prove, for the mere fact that the $X\in G'$ refine $G$ does \unsure{not|not|not} imply that $G'$ refines $G$. But we have a \deleted{refinement} \inserted{subdivision} $\overline{F''}$ of $F$ such that \diagram{\begin{tikzcd}[ampersand replacement=\&,column sep=small,row sep=small] F' \arrow[r,phantom,"\subset" description] \& \overline{F''}\arrow[r,"\sim","s."' ]\arrow[d,phantom,"\cup" description] \& F\arrow[d,phantom,"\cup" description] \\ \& \overline{G''}\arrow[r,"\sim","s"' ] \& G \end{tikzcd}} consider \unsure{the|the} induced subdivision \deleted{on} $G$\inserted{(C,6)}, $\overline{G''}$, \unsure{formed|formed} of the $X\in\overline{F}$ such that $X\deleted{\unsure{\in|\subset}}\ll \deleted{F}G$. \deleted{This \unsure{is}} By definition, we thus have $G'=F'\cap G'$, which is \deleted{indeed} a subfigure of $\overline{\deleted{\unsure{C}}G''}$ thus refines $G$.
156-4_scan053:20	\unsure{$U$ is|It is} a set $\mathcal F$ of objects, called \uline{figures}, and two order relations $\leq$ and $\preccurlyeq$ on $\mathcal F$ : \[ \unsure{\mathcal C|\mathcal E|e}=(\underline{\mathcal F},\leq,\preccurlyeq) \] satisfying axioms\unsure{,|{}} which we are going to enumerate. If $F$ and $G$ are two figures and $F\leq G$, we say that $F$ is a \uuline{sub}-\uline{figure}, and we shall also often write $F\subset G$. If $F\preccurlyeq G$, we say that $F$ is a \uline{subdivision} of $G$, or that $F$ subdivides $G$.
''')
addpatches({
'156-4_scan050:9':[['disjoint|union','disjoint|disjoint'],[r'disjoint\unsure{e} of',r'disjoin\unsure{t} from']],
'156-4_scan051:10':[[r'disons|évidemt|\deleted{moreover}|\deleted{even}',r'say|obviously|\deleted{moreover}|\deleted{even}'],['that}it','that }it']],
'156-4_scan051:13':[[r'\uline{refinement} \uline{induced}',r'\uline{induced} \uline{refinement}']],
'156-4_scan053:12':[['dominant str.','dominant strata']],
})
