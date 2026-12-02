from topology_edit import addlines,addpatches,addterms
addterms(r'''
appelle	call
''')
addlines(r'''
156-4_scan062:2	\deleted{\unsure{Let|let}} Thus, the \unsure{systems|system} $(\mathcal F,\leq)$ satisfying $C1,C2,C3$ and \unsure{such|such} that every $F\in\mathcal F$ is ``finite'' (i.e. the set $\mathcal F_{\leq F}$ of subfigures is finite, or again, the set $M_{\leq F}\inserted{=\unsure{\overline F|F}}$ \deleted{of the} of \deleted{\unsure{sub}} its strata is finite) \unsure{is equivalent|is equivalent} to :
156-4_scan062:4	$(M,\leq,R)$ \deleted{\unsure{structure}} where $\leq$ order relation, $R$ reflexive and symmetric relation, satisfying \unsure{the following|has}
156-4_scan062:11	where the figures are \unsure{interpreted|interprets|interpret} as the \uline{closed}, \uline{finite} subsets \inserted{$A$} of $M$, such that $\forall x,y\in A$, one has $(x,y)\in R$.
156-4_scan062:14	\margin{\unsure{Thus} the \uline{\unsure{combinatorial|constructive|construction}} notion of \unsure{connectedness|compactness}. It \illegible{1} \unsure{to light|coincides} \deleted{\unsure{which|that}} \unsure{with|also} the notion \illegible{1} \unsure{which underlies it}, \unsure{for|that} the \unsure{topological strata|strata} are 0-connected + \ldots\ In fact, if \inserted{one \unsure{has just|wants|wanted}} \deleted{``\unsure{to express|to require|required}''} \unsure{even|--} that the \unsure{conditions} for $A$ \unsure{of the|closed} \deleted{\unsure{and|of}} of $x$ \unsure{be|be} \unsure{co}}
156-4_scan062:16	\uline{Connected components} A figure is said to be \uline{connected} if \deleted{\unsure{one has}}
156-4_scan062:22	\margin{\uline{NB} $F$ connected iff $\overline F$ is so as an ordered \unsure{\deleted{filtered}|filtered} set}
156-4_scan062:25	\margin{\unsure{We write|For here} $F=F'\amalg F''$ (\unsure{symbol for|Each of} \unsure{the|these two figures} \unsure{disjoint|disjoint} sum\unsure{.|)} (\uline{NB} If \deleted{\unsure{two|divides}} \unsure{among the|the} \deleted{\unsure{figures}} $F',F''\unsure{,|\leq}F$ are connected, the \unsure{third} also.}
156-4_scan062:29	b) \deleted{$F_0$ is a \unsure{compon|component}} \inserted{$F=F_0\amalg \deleted{\unsure{F}}G$, $G$ compatible} \deleted{with \unsure{$F$,|$F_1$} disjoint from $F_0$.}
156-4_scan063:10	\deleted{\uline{Corollary 2} Let $(F_i)_{\unsure{\nu|j|i}\in I}$ be a family of connected components disjoint two \unsure{;|by} two. Then \deleted{$F\unsure{=}\coprod F_{\unsure{i}}$} the figure \unsure{generated|generated} by the $F_i$ is their disjoint sum $\coprod F_i$ \deleted{\unsure{and}} $\subset F$, and if \unsure{the|the} family is finite (for example $F$ \deleted{finite} finite figure) then $F=(\coprod F_i)\amalg H$\unsure{.|,}
156-4_scan063:12	\unsure{It|I} is not \unsure{obvious|obvious} that every nonempty figure has a connected component, \deleted{\unsure{the|the} \unsure{difficulty|fact} \unsure{being} in \unsure{the existence|the figures} \unsure{or}} \deleted{\unsure{to|has} \unsure{``disjointly complementary''|``complementary''|``contained''|``complete''} subfigures} \inserted{But this is \unsure{true} for figures of \unsure{finite type|subfigure|Subfigure}, and a fortiori for finite figures. The}}
156-4_scan063:14	\uline{Proposition} Let $F$ be a figure, $A=\overline F\inserted{\subset M}$ the set of its \unsure{strata.|local strata.|linear strata.} \deleted{Then the map\unsure{,}} For a subfigure \deleted{$F$} $F_0$ of $F$ to be a connected component of $F$, it is necessary and sufficient that $\overline{F_0}$ be a connected component of the ordered set $A$ (for the order induced by $\leq$). We thus find a one-to-one correspondence between the set \unsure{of|of the} connected components
156-4_scan064:5	\margin{\uline{NB} In all this, \unsure{one does|I do} not need $C_3$}
156-4_scan064:18	Then $F$ is the direct sum of the $F_i$, \deleted{and \unsure{?|,}} If $F$ is of finite type \inserted{(\unsure{or|for} $I=\pi_0(M)$ finite!)} then all the $F_i$ except a finite number \unsure{\deleted{are}|are|\deleted{whose}} $\phi$.
156-4_scan064:21	\deleted{\unsure{Let us write down|Conversely}} Let $\mathcal F_i$ be the set of $F\in\mathcal F$ such that $\overline F\subset M_i$. Then \deleted{\unsure{and|if|is}} $\mathcal F_i$ satisfies the conditions $C1,C2$\deleted{\unsure{$,C3$|and $C_3$}} (and $C3$ too, if $\mathcal F$ satisfies it), and $M_i$ is the set of its \unsure{irreducible|irreducible} objects
156-4_scan064:30	If $F\in\mathcal F$, if $F_i$ are its components along \unsure{\deleted{and}|and} \unsure{the|the} $M_i$, then $\overline{F_i}=\overline F\cap M_i$, $\overline F=\deleted{\coprod}\mathop{\bigcup}\limits_i\overline{F_i}$ (disjoint union)
156-4_scan064:32	For fixed $i$, the map $F\longrightarrow F_i$ commutes with \inserted{\unsure{arbitrary,|arbitrary} Sup and with Inf \unsure{over nonempty families|of empty families}}
''')
addpatches({
'156-4_scan062:31':[['est contenue','is contained']],
})
