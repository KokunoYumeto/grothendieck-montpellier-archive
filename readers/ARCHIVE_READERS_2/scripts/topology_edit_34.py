from topology_edit import addlines,addpatches,addterms
addterms(r'''
ultr.topologie	ultratopology
ultr-topologie	ultratopology
ultr. topologies	ultratopologies
ultr.topologies	ultratopologies
ultr.	ultra
préordres	preorders
préordre	preorder
soit fermé	be closed
''')
addlines(r'''
156-5_scan038:16	If we have $S\inserted{'}\deleted{\unsure{\supset}}\subset S\deleted{\unsure{'|\varphi}}$, $(S,T)$ and $(S',T')$ are compatible i.e. $(S',T')$ is a subfigure of $(S,\unsure{T|\Pi})$, iff $S'$ is closed in $S$ for $T$, and $T'$ is the topology induced by $T$. The subfigures of $(S,T)$ are therefore identified with the closed subsets of $S$, with the induced topology.
156-5_scan038:22	means that $S'\subset S$, and that $S'\mathbin{\unsure{-|\to}}S$ is continuous ($\Longleftrightarrow$ increasing for the \unsure{preorders|preorder} associated \unsure{:|with} $T',T$) The relation
156-5_scan039:15	\margin{from $S$ to $S_i$ equipped with $T_i$ always \unsure{exists}, \unsure{as|one} the \uline{ultra}\uline{topology} \uline{generated} by the \inserted{closed sets} $f_i^{-1}(F_i)$ ($F_i$ closed in $T_i$) : we take arbitrary \deleted{\unsure{unions}} \inserted{intersections} of arbitrary unions of sets of the form $f_i^{-1}(F_i)\ldots$}
156-5_scan039:38	Thus we want (i) that the $A\in\unsure{P|\mathcal P|\mathscr P}(S)$ closed for $\tau$, \unsure{i.e.} $A\in P_\tau(S)$, be closed for $\tau'$, \deleted{i.e.} and (ii) that for \uline{$\forall$} $A'$ closed for $\tau'$, $i^{-1}(A')=A'\cap T$ be closed for $\tau'_0$. \inserted{If we want \unsure{$=$'|$\Leftarrow$} $\tau'_0=\tau'\mid T$,} $T$ being closed \deleted{\unsure{fo}} for $\tau$ thus for $\tau'$, the \inserted{\unsure{closed|closed}} subsets \unsure{of|\deleted{of}} $T$ \inserted{for $\tau'_0$} are \unsure{closed|closed}
156-5_scan040:9	hence the unions $A\cup B$. I say that these are \inserted{already} the closed sets of an ultratopology (which \unsure{visibly|visibly} refines $\tau$, and which induces the topology $\tau'_0$, since
156-5_scan040:13	and $A\cap T$ is closed for $\tau'_0$, so we find exact\unsure{ly|ly} the closed sets of $(T,\tau'_0)$).
156-5_scan040:15	\margin{a \uline{canonical} way to write such a closed set $X$ \unsure{of|in} $S$ in terms of $\deleted{\unsure{A}}B=X\cap T$ and $U=X\cap(S\setminus T)$, $U$ a \uline{closed subset of $S\setminus T$} (for $\tau\mid\unsure{(S\setminus T|S\setminus T}$) condition $\boxed{B\supset\overline U\inserted{\text{closure for }\tau\text{, of course}}\cap T}$ and we have $X=B\cup\overline U$. This time a bijective correspondence between pairs $(B,U)$ satisfying the stated conditions, and the $X$. (In the preceding representation, we take $A=\overline U$, thus we assume $1^\circ)\ B\supset A\cap T\quad 2^\circ)\ A\cap(S\setminus T)$ dense in $A$.}
156-5_scan040:29	\deleted{Conversely, if $\tau'\leq\tau$, $\tau'\mid T=\tau'_0$, and $\tau'\mid S\setminus T=\tau\mid S\setminus\deleted{\unsure{J}}T$, I say that $\tau'$ is the preceding topology. \unsure{It remains to|I want to|I would like to} see that its closed sets are of the form $A\cup B$ ! But let $C$ be such a closed set, then \deleted{\unsure{$C=C$}}}
156-5_scan041:13	\deleted{OK. I would like to summarize what has been seen in a more general topological lemma :}
156-5_scan041:24	$1^\circ)$ \unsure{finer|finer} than $\tau$, and
''')
addpatches({
'156-5_scan038:2':[[r'\unsure{indui|induis|induit}',r'\unsure{induc|induce|induces}']],
'156-5_scan038:10':[['a ultra-topology','an ultratopology']],
'156-5_scan041:22':[[r"\unsure{d'}",r'\unsure{of}']],
})
