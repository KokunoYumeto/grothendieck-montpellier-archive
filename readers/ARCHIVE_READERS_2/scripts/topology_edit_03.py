from topology_edit import addterms,addlines
addterms(r'''
la suite, on l'	the sequel, one
exclut	excludes it
le complémentaire	the complement
parties mod	tame subsets
disjointes telles que	disjoint such that
connait	knows
connaît	knows
ligne	line
tronçon	segment piece
tronçons	segment pieces
rel	relative
relat	relative
l'ens	the set
ps-tronçons	pseudo-segment pieces
ps. tronçons	pseudo-segment pieces
''')
addlines(r'''
156-3_scan002:30	in a \unsure{same|same} line, that $\{a,b\}=\unsure{\partial|\delta} I$,
156-3_scan002:33	\deleted{\textcircled{\scriptsize\unsure{b}}} A \uline{finite} subset \inserted{$T$} is called \deleted{admissible} \inserted{``\uline{tame}''}
156-3_scan003:11	tame\unsure{,|;}, one \deleted{\unsure{denotes|will denote} by} \inserted{sets}
156-3_scan003:18	\margin{\uline{the tame} \uline{complement} of $T$
156-3_scan003:21	Thus, if \inserted{$t\in T'$} $t\notin T$, \deleted{\unsure{$t$ is general} \unsure{such} ($T\cup\{t\}$ tame) \unsure{since} \unsure{one always has} \unsure{$s\notin T$,}} then $t\in C(T)$ \inserted{and $t\notin C(T')$}}
156-3_scan003:23	Or \unsure{better|again}, the set of $t\in\mathcal L\setminus T$ in
156-3_scan003:35	\margin{\uline{NB} \deleted{$\unsure{C(T)}$}\inserted{$T$} is known when one \unsure{knows|knows} $C(T)$}
156-3_scan003:37	\textcircled{\scriptsize b}\quad $\forall\,T\in\underbrace{\mathrm{Modf}}_{\substack{\text{tame subsets}\\\text{\unsure{finite|finite}}}}(\mathcal L)$, a relation
156-3_scan003:38	of equivalence \inserted{$R_T$} in $C_{\unsure{\mathcal L|\checkmark}}(T\unsure{)|\}}$ (whose
156-3_scan005:7	\deleted{such} disjoint such that \deleted{\unsure{every|whose}} \inserted{a)} $S\cup T$
156-3_scan006:4	We are going to make hypotheses of
156-3_scan006:17	cofinite, with $U\subset V$ i.e. $T\subset S$.
156-3_scan007:18	\textquotedbl\quad \unsure{subset|subsets} \deleted{which} of cardinality 2 \deleted{\unsure{a}} which \unsure{are|let} \uline{totally} ordered
156-3_scan010:9	\margin{In \unsure{my|a} current terminology, segment piece \unsure{is|to be|was|to be} \unsure{``set|set|a|equivalence} \uline{biorder}}
156-3_scan011:23	&\text{case }n\geq2:\quad\text{see \unsure{the|the|this} \unsure{continuation|follows} further \unsure{above|below}}\quad\bigr]
156-3_scan016:26	hence $b$ is distinguished, in $J=\{a,b,c\}$, by the property that for the two \deleted{\unsure{subsets}} ${\unsure{\varepsilon|\mathcal E|E}}',\unsure{\varepsilon|\mathcal E|E}'$ \deleted{of} $\in\unsure{P|\mathscr P|\mathfrak P}_2(J)$ which \unsure{contains|contain|contain} it, one has
156-3_scan018:18	\margin{\uline{NB} There is no need to introduce the $L_{>a}$ and if $L$ \unsure{has} no greatest element, and likewise for $L_{<a}$ if \unsure{$a$|$L$} has no \unsure{smallest} element. \unsure{In this case|In} \illegible{2} $]a,b[$.}
156-3_scan020:19	\uline{Corollary} Let $(X_i)_{i\in I}$ a finite family of closed tame subsets mutually in tame \deleted{\unsure{relative|such}} position. Then $\bigcap_i X_i$ is a tame subset, and the $X_i$ have a supremum in the set of closed tame subsets. One has
156-3_scan021:17	Then $\exists$ smallest closed tame set $Z$ \deleted{\unsure{every|such}} \unsure{\inserted{con}\deleted{every}|\inserted{containing}} $C_{\mathrm{mod}}(Y,X)$, \deleted{\unsure{a}}\inserted{This} $Z$ \inserted{$\subset X$, and} contains \deleted{\unsure{every}} closed tame subset $T$ in $\deleted{\mathcal L}X$ such that $T\subset X$, $T\cap Y=\emptyset$, $T$ in tame relative position with respect \inserted{\unsure{relative}} to $Y$, \inserted{Moreover} $\deleted{\unsure{\mathcal L}}Z$ is in tame position with $Y$.
156-3_scan030:5	Let $\operatorname{Tr}(L)$ the\unsure{'} \deleted{\unsure{ordered}} set of pseudo-segment pieces of $L$, ordered by $\ll$.
156-3_scan035:3	Let $\deleted{X}A\in \mathcal M$. We are going to ``relativize'' \unsure{\deleted{everything}|everything} with respect to $\deleted{X}A$. Let \deleted{$\mathcal M_X=\mathcal M_{\leq X}$\unsure{,|)}}
156-3_scan038:28	if : $i\ne j$, it therefore suffices to prove that a) Each $T_i$ is open and closed in $A$, and b) Each $T_i$ is connected, i.e. cannot be decomposed into two subsets which \deleted{\unsure{let|are}} disjoint and \inserted{relatively} closed $\ne\phi$.
''')
