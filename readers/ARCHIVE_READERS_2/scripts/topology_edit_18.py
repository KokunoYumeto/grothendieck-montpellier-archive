from topology_edit import addlines,addpatches,addterms
addterms(r'''
Cond|Cont|C 1|C 4|C	Condition|Cont|C 1|C 4|C
trouvons	we find
Cont|Cond|Cor	Cont|Condition|Corollary
i.e.|comme	i.e.|as
Condition|Cons	Condition|Consequence
''')
addlines(r'''
156-4_scan045:2	\uline{Corollary} If $\deleted{\unsure{X|a}}Y\ll X$, then \deleted{\unsure{the relation}} every open shadow of a \deleted{\unsure{figure|stratum of}} \inserted{effective stratum} $Y$ is contained in the open shadow of a stratum of $X$. More generally and consequently, for every figure $F$ and \deleted{\unsure{t|a}} \deleted{\unsure{subfigure|a figure}} \inserted{refinement} $F'$ of $F$, every \deleted{stratum} \deleted{\unsure{of open shadow of a}} open stratum of $F'$ is contained in a (unique) open stratum of $F$.
156-4_scan045:6	I have just noticed that in the case \unsure{of the|of the} pseudo \unsure{disk|disks}, \deleted{\unsure{a|a}} two disjoint loci \deleted{\unsure{arbitrary|such that}} \inserted{$x,y$} of the interior (which therefore define two ``refine-\newline ments'' of the said pseudo-disk), that there exists a ``Subdivision'' of the disk of which they are \unsure{nodes|nodes}. [\uline{NB}. The \uline{nodes} of a figure \inserted{$\deleted{\unsure{F}}F$} are the multistrata \inserted{of $\deleted{\unsure{F|X}}F$} reduced to a locus, i.e. the \unsure{elements|elements} of $F\cap\mathcal L$] Thus \deleted{\unsure{the word|the no}} there is no reason to consider $\{x,y\}$ as a ``refinement'', since it does not extend to a subdivision. Thus it is inappropriate
156-4_scan046:23	\margin{$^{*}$ We want this to be an order relation \unsure{require} \unsure{in|of the} axiom \uline{C$'$1} \unsure{for that|so that} if \deleted{\unsure{pr|f}} $X\ne Y$, $\exists$ $F\in\mathcal F$ which \unsure{contains} \unsure{one of the two} \unsure{multistrata} $X,Y$, \unsure{and not the other}, \unsure{i.e.} $F_X\ne F_Y$.}
156-4_scan046:25	\margin{-- i.e. $\mathcal F$ separated the elements of $ M$}
156-4_scan047:10	\uline{C \deleted{\unsure{2|3}}\unsure{3|2}} For $F$ and $G$ to be compatible, it is necessary and sufficient that $\forall\,\unsure{x|X}\in F,\ Y\in G$, $X$ and $Y$ \deleted{\unsure{be}} \unsure{are} so.
156-4_scan047:15	\uline{Corollary} \deleted{In particular if $X$} For $X,Y\in M$ to be compatible, it is necessary and sufficient that they be\uuline{lo}ng to a figure
156-4_scan047:21	\uline{C \deleted{\unsure{3|2}}\unsure{2|3}} Let $F$ be a figure, then every subset of $F$ closed under $\leq$ is \unsure{also|thus} a figure (i.e. for a subset $F'$ of $F$ to be a figure, it is necessary and it \uline{suffices} that it be closed under $\leq$).
156-4_scan048:40	\deleted{\deleted{\unsure{We}} Suppose indeed that $X$ and $F$ compatible \deleted{it \unsure{is necessary|for} $X\unsure{\text{and}|\phi|,|\in}Y\in F$}, $F$ a figure, and that $F_X$ refines the subfigure $F_Y= \deleted{\unsure{G.}}$. Thus $\exists$ subdivision $G'$ of}
156-4_scan049:49	\margin{\uline{NB} $F$ and $G$ disjoint iff $X\in F,\ Y\in G\Rightarrow X$ and $Y$ disjoint (\unsure{or} again, $X$ and $Y$ compatible and \uuline{distinct})}
''')
addpatches({
'156-4_scan046:2':[[r'\unsure{definition}',r'\unsure{def}'],[r'of an \deleted{\unsure{mul|sets}}',r'of a \deleted{\unsure{mul|set}}']],
'156-4_scan047:3':[[r'and of $\unsure{\Sigma}$',r'and with $\unsure{\Sigma}$']],
'156-4_scan049:2':[['union|disjoint','disjoint|disjoint']],
'156-4_scan049:14':[['i.e.|ici','i.e.|here'],[r'\uline{compatible} to',r'\uline{compatible} with']],
'156-4_scan049:19':[['subdivision.','subdivision']],
})
