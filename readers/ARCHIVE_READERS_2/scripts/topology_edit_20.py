from topology_edit import addlines,addpatches,addterms
addterms(r'''
strates|Strates	strata|Strata
cela signifie que|cela équivaut à|alors équivaut à	this means that|this is equivalent to|then is equivalent to
Prop.|Rép.|Rq	Proposition|Reply|Remark
''')
addlines(r'''
156-4_scan054:16	\deleted{\unsure{Union|Family|Union} \unsure{of the|of} compatible figures
156-4_scan054:18	\uline{Definition} \uline{irreducible} \uline{figure $F$ : such}
156-4_scan054:22	\uline{Compatible} figures, set of \deleted{\unsure{compatible}} compatible figures : \deleted{\unsure{one which|which}} \inserted{\unsure{in|of} their entirety} (\unsure{or|in} \uline{configuration}) : which is bounded above for $\leq$. \margin{P} Generated figure, or \uline{union} ($F\vee G$, $\bigvee_i f_i$, $\mathrm{Sup}\,F_i$, sometimes denoted $F\cup G$ \unsure{or|--} $\deleted{F}\bigcup_iF_i$ cf below).
156-4_scan054:26	\deleted{\uline{C 2}} Irreducible figures are \unsure{called} \uline{multistrata}. \inserted{The set of \unsure{multistrata is|multistrata} denoted $ M$} Irreducible figures
156-4_scan056:11	\margin{\unsure{The|These} conditions imply that $\mathcal F$ is stable \unsure{under|under} $A\cap B$ (but in general \unsure{we do not have|\ldots} $\not\Rightarrow$ $ M\in\mathcal F$ !)}
156-4_scan056:15	1°) $\Phi$ ordered by inclusion \deleted{\unsure{ad|sa}}\unsure{satis}fies the conditions C1, C2. \deleted{The irreducible objects} \deleted{\unsure{are}}
156-4_scan056:17	2°) The irreducible objects are the $A_X$, and $X\mapsto\deleted{X}A_X$ is a bijection from $ M$ \deleted{with} the set of \unsure{irreducible|irreducible} objects of $\deleted{\Phi}\mathcal F$.
156-4_scan056:19	3°) If $X\in M$, $A\in\deleted{\Phi}\mathcal F$, then $X\in A\Longleftrightarrow A_X\subset A$ \deleted{, hence} (tautological) hence \deleted{$A\unsure{\in|\subset}\unsure{\phi|\Phi}$} if we identify $ M$ \inserted{(by $X\unsure{\vdash|\mapsto} A_X$)} with the set of irreducible objects of $\deleted{\Phi}\mathcal F$, then for $A\in\mathcal F$, $\overline A=\{A_X\mid A_X\subset A\inserted{\text{i.e.}\,X\in A}\}$ is identified with $A$ itself.
156-4_scan056:23	We \unsure{shall consider|consider} $ M$ as ordered by $\leq$ (never by $\prec$ !) : multistrata and \uline{sub-multistrata}. The figures \inserted{$F$} can be identified with the \deleted{subsets} corresponding sets of multistrata $\overline F$ (\unsure{closed under|each|each} figure \unsure{:|;|with} the set of its strata).
156-4_scan057:6	b) If $F$ and $G$ are two figures, $F\wedge G$ exists (infimum for $\leq$) \inserted{\uuline{intersection figure}} and \deleted{\unsure{of the|the|one|in}} $\overline{F\cap G}=\overline F\cap\overline G$. Same for an arbitrary family $(F_i)_{i\in I}$. \inserted{with \uline{\uuline{$I\neq\phi$}}}.
156-4_scan057:14	\margin{\uline{But beware} it is better not to denote \unsure{it|them} by $F\cap G$, for when there is a notion of support, that does not correspond to the intersection of the supports, \unsure{unless} $F,G$ compatible.}
156-4_scan057:16	[ \uline{Loci} of $\mathcal F$ : these are the \deleted{\unsure{by|not|smal}} figures which are \uline{minimal} in $\mathcal F\setminus\{\phi_{\mathcal F}\}$. \deleted{\unsure{A|A},} \deleted{A locus is of \unsure{this name|name}}  Every locus is irreducible. Thus the loci are also the minimal elements of $ M$ : these are the multistrata which have no strata other than \unsure{itself|themselves}. ] \deleted{If $F$ is a \unsure{figure|figures}, the}
156-4_scan057:19	\margin{Definition \unsure{for a locus|currently used} is \unsure{reasonable|reasonable} only in certain cases \deleted{\unsure{(when the|(when the}} (for example the \unsure{countries|centered} in balls'', or \unsure{piecewise|first} countries $\ldots$) For in the typical cases of arbitrary order, a \unsure{model|modeled} $\overline E$ \unsure{of structure|of structure} \unsure{semi-}\illegible{1} \inserted{\unsure{empty universes|empty universe|nonempty}\unsure{,|)}} \unsure{forms|formed|closed} \deleted{\unsure{can be a|can be a}} \inserted{a} \unsure{minimal|very small} multistratum, \unsure{but one calls it|but one calls|is} a ``locus'' only if it is \unsure{real void|real void|empty} !}
156-4_scan057:26	\margin{\unsure{Block|blocks} \unsure{with|my} ``\unsure{complements|components}''}
''')
addpatches({
'156-4_scan055:14':[[r'\unsure{some|of}',r'\unsure{of the|of}']],
'156-4_scan057:21':[[r'\uline{Figures} \uline{disjoint}',r'\uline{Disjoint} \uline{figures}']],
})
