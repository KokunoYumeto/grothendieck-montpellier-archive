from topology_edit import addlines,addpatches,addterms
addterms(r'''
Forevery	For every
ombre	shadow
s'appellera|s'appelle	will be called|is called
l'ombre	the shadow
s'appelle le	is called the
alors conditions equiv	then equivalent conditions
strictmt|strictt	strictly|strictly
Si on	If one
équiv. à	is equivalent to
raffinée|raffinement|raffin	refined|refinement|refin
hors|bien	outside|indeed
démenti|démontré	contradicted|proved
''')
addlines(r'''
156-4_scan036:28	For every $X$, its \uuline{shadow} \inserted{(closed)} on $\mathcal L$ is the set $\mathcal L_{X}$ of loci $x$ \deleted{$\unsure{\ll X}$} ``of $X$'' i.e. such that $x\ll X$. We set
156-4_scan037:31	\deleted{b) The map\unsure{ping|ping} $X$} \inserted{We call} $\widetilde X^\circ$ the \uline{open} \uline{shadow} of $\widetilde X$ on $\mathcal L$, $\partial\widetilde X$ \unsure{the|the}\deleted{\uuline{\unsure{boundary|boundary} \unsure{shadow}}} \inserted{shadow boundary}
156-4_scan038:9	is a bijection of the set of subfigures of $F$, \unsure{with|onto} the set of subsets of $\widetilde F$ (shadow of $F$) that are ``closed'' for the admissible covering of $\widetilde F$ by \inserted{the set} of the $\widetilde X$ ($X\in F$).
156-4_scan038:18	satisfies the conditions \uline{Cont} 1 : \uline{Cont} 4, and if $X\in M'$, its combinatorial and \unsure{geometric|geometric} dimensions are the \unsure{same|$\Rightarrow$} in $M$ and in $M'$, If $\mathcal L'=M'\wedge \mathcal L$, then for \deleted{\unsure{every|all}} $\mathbb F\in\mathcal F_{M'}$, its \inserted{\uline{(\unsure{closed|closed})}} shadow for $M$ or $M'$ is the same, if if $X\in M'$, \deleted{$\unsure{F|X}$} its open shadow is the same \inserted{for $M$ and for $M'$}, \uline{Like}wise for the boundary $\partial X$. The conditions Fig 1 : Fig 4 are valid in $M'$. The condition \uline{Cont} $3'$ \deleted{\unsure{is valid}} \inserted{\unsure{is|for|by}}
156-4_scan039:9	\margin{\uline{caution} For two figures (even elementary ones) to be disjoint, it \unsure{is} \uline{necessary}, but not \inserted{necessarily} \unsure{sufficient|sufficient} \deleted{\illegible{3}} that their shadows be disjoint (\unsure{i.e.} : \unsure{cp pairs|cp for} \unsure{simplify} for two loci !)}
156-4_scan039:17	\margin{or equivalently, if they are compatible and \deleted{\unsure{the intersection}} \deleted{of their} shadows are disjoint (\unsure{set-theoretically|set-theoretically})}
156-4_scan039:21	\margin{For $F,G$ to be disjoint, it is \unsure{necessary and sufficient|sufficient and necessary} that $\forall X\in F$, $Y\in G$, $X$ and $Y$ be disjoint.}
156-4_scan040:13	\deleted{But $X',Y'$ are even disjoint, for if one \unsure{had|would have} \inserted{$Z\in M$ with} $Z\leq X'$, $Z\leq Y'$, then one \unsure{would have|had} $Z\ll X$,}
156-4_scan040:34	\uline{Remark} Let $M'$ be a subcountry. For two figures $F,G$ of $M'$, \deleted{\unsure{their|when}} \inserted{or two \unsure{multiforms|multistrata} $X.Y$} saying that they are disjoint in the sense of $M'$ or of $M$ is the same, and likewise for the notion that $F$ refines $G$ If $M$ satisfies \uline{Cont} 5, $M'$ does also. \inserted{dit\deleted{\unsure{to|or}} for \uline{Cont} 6 which follows}
''')
addpatches({
'156-4_scan036:9':[[r'\uuline{dimension} \uuline{combinatorics}',r'\uuline{combinatorial} \uuline{dimension}']],
'156-4_scan036:19':[[r'element\textsuperscript{t}',r'element']],
'156-4_scan038:12':[['and of the set','and with the set']],
'156-4_scan039:25':[['be two figures','two figures']],
'156-4_scan039:32':[['}plique','}plies']],
'156-4_scan040:19':[['les condition de Cont 5','the condition of Cont 5']],
'156-4_scan040:25':[['ie si','i.e. if']],
'156-4_scan040:40':[['avec|avc.|donc','with|with|therefore']],
})
