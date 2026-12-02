from topology_edit import addlines,addpatches,addterms
addterms(r'''
inc.	inclusion
incl.	inclusion
''')
addlines(r'''
156-5_scan046:2	returning \deleted{\unsure{to|to}} to the initial situation
156-5_scan046:4	\uline{Corollary} \deleted{In the case of ultratopologies, \unsure{a}} \inserted{(Valid without restricting ourselves to ultratopologies) Let} \deleted{\unsure{clo}} $A$ be a subset of $T$ \deleted{[saturated for $\unsure{\mathcal{T}|\tau}$.]} For it to be closed \uline{for $\mathcal{T}$}, it is necessary and sufficient that it \deleted{\unsure{so}} be a) closed \uline{for $\mathcal{T}'$} and b) its trace on $T$ be closed \uline{for $\mathcal{T}$}.
156-5_scan046:6	\margin{saturation unnecessary,}
156-5_scan046:7	\margin{i.e. the topology $\mathcal{T}$ on $S$ is final for \diagram{\begin{tikzcd}[ampersand replacement=\&,row sep=tiny,column sep=small]
156-5_scan046:10	\end{tikzcd}} \unsure{for} \deleted{\unsure{the}} the topologies \[\begin{aligned}&\mathcal{T}'\text{ on } S,\\&\mathcal{T}\mid T\text{ on }T\end{aligned}\]}
156-5_scan046:12	\deleted{This is obviously necessary. \unsure{Let us prove|Let us see} that it is sufficient, \deleted{\unsure{a. Since}} Since $X$ is closed for $\mathcal{T}'$, \deleted{\unsure{thus}} we have (by \textcircled{b}) that $X\cap\unsure{U|u|n}$ \inserted{$=X_{\unsure{u|n|U}}$} is closed for $\mathcal{T}\mid U$, \inserted{whence $\overline{X_u}^{(\mathcal{T})}\unsure{\subset|=}X_u$.} and that $\overline{\deleted{\unsure{A|B}}X_u}^{(\mathcal{T})}\deleted{\unsure{\in}}\cap T\subset X_B$, Since $X_B$ is closed in $T$ \unsure{for} $\mathcal{T}$ by hypothesis, \inserted{and $X=\overline{X_u}^{\mathcal{T}}\cup X_B$} it follows that $X$\unsure{-}}
156-5_scan046:14	This is seen immediately from the formula
156-5_scan046:18	(page 44, margin), if $X$ is closed for $\mathcal{T}'$ we have
156-5_scan046:21	X&=\text{right-hand side}\ \deleted{\unsure{{}=X}},\quad\text{thus}\\
156-5_scan046:27	\deleted{\unsure{clo}} closed as a union of two closed sets.
156-5_scan047:3	\uline{Corollary} \inserted{(Ultratopological case)} Suppose that the topology of $J'$ is a quotient of that of $J$, \deleted{Then} i.e. $\varphi^{\unsure{*|\star}}:J'\longrightarrow \deleted{\unsure{I}}J$ submersive. Then $\varphi$ too.
156-5_scan047:5	\uline{Corollary} \inserted{(\unsure{Ultratopologies})} Suppose $\varphi^*$ submersive \unsure{with|;} $0$-connected fibers -- then $\varphi$ \unsure{likewise|likewise|likewise}. Suppose $\varphi^*$ \deleted{\unsure{also}} homotopically proper i.e. the $\varphi^{{*\unsure{)|\prime}}^{-1}}(J_{\deleted{\unsure{<|\leq}}\unsure{\leq|<}x})$ ``weakly contractile''. \deleted{\unsure{(quasi-hom}} Then ditto for $\varphi\deleted{^{\unsure{*|\leq}}}$.
156-5_scan047:7	We are reduced to proving that if $I$ admits a greatest element \inserted{$x$} (thus is weakly contractile)\inserted{$x\notin J$}, then $I'$ is weakly \unsure{kontractile|contractile}. But consider the unique element \inserted{$x'$} of $I'$ above $x$, let us prove that it is a greatest element. Indeed, as $x'\in I'\setminus{\unsure{U|u|n}}'$, its closure \unsure{for} $\overline{{\unsure{\mathcal{T}|\tau}}'}$, and for $\unsure{\overline{\mathcal{T}}|\widetilde{\mathcal{T}}}$, is the \unsure{same}, thus it is everything. OK !
156-5_scan047:9	\uline{Corollary} \inserted{(Ultratopologies)} If $\varphi^*$ is homotopically proper with weakly contractible \deleted{\unsure{fib}} fibers (thus a universal weak homotopy equivalence), \unsure{likewise|likewise} for $\varphi$.
156-5_scan048:2	But I have not \unsure{finished} \unsure{entirely} : to prove e), we must show that ${\unsure{\mathcal{T}|\tau}}'$ \inserted{(or $\overline{\mathcal{T}'}$)} is \uline{characterized} by the stated conditions.
156-5_scan048:4	\margin{\unsure{but|But} this is false !!}
156-5_scan048:6	Thus we must see that if $\mathcal{T}''$ on $\deleted{\unsure{I}}S$ satisfies the conditions
156-5_scan048:12	&\text{(iv)}\quad\text{Every subset \deleted{of} }X\text{ of }S\ \text{\deleted{\unsure{such}} which is}\\
156-5_scan048:18	\margin{i.e. the topology $\mathcal{T}$ is final for
156-5_scan048:23	then $\mathcal{T}''=\mathcal{T}'$. We already know, \unsure{by virtue of} (i) (ii), that $\mathcal{T}''\leq\mathcal{T}'$, it remains to see the converse, i.e. that every closed set for $\mathcal{T}''$ is closed for $\mathcal{T}'$, thus satisfies conditions $1^\circ$ $2^\circ$ $3^\circ$ of \deleted{\unsure{Now if} $X$ closed for $\mathcal{T}''$,} \textcircled{b}.
156-5_scan048:28	&\qquad\text{OK since }\mathcal{T}''\mid U=\mathcal{T}\mid U\quad\text{(iii)}
156-5_scan048:42	It is doubtless here that we must use (iv). We would need to prove that we have
156-5_scan048:48	and \unsure{this|its} would give what we \unsure{want}.
156-5_scan048:50	Thus we would need to prove that for $A\subset U$,
156-5_scan049:3	and by condition (iv), it remains to check that
156-5_scan049:8	\margin{Is this perhaps false ?}
156-5_scan049:10	It is utterly false \unsure{we see|here is|we shall see}
156-5_scan049:31	$I'$ has three elements, $I$ \unsure{has} two, $J$ a single one, $J'$ two. We take $A=\{b\}$, its closure for $\mathcal{T}$ is the \unsure{whole|\deleted{whole}} of $I'$, for $\mathcal{T}'$ it is $\{a,b\}$.
156-5_scan049:42	Finally, the \unsure{irreducible} condition to impose on $\mathcal{T}'$ to characterize it in $\underline{\underline{\mathcal{T}}}$ is the obvious condition : for $A\subset \unsure{U|u|n}=S\setminus T$, its closure for $\mathcal{T}$, and for $\mathcal{T}'$, is the same (which already implies $\mathcal{T}\mid U=\mathcal{T}'\mid U$)
156-5_scan049:44	This gives the closure of an arbitrary subset $A$, as
''')
