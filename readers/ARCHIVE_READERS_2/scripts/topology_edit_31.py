from topology_edit import addlines,addpatches,addterms
addterms(r'''
est plus fine que celle induite par	is finer than the one induced by
sous figure	subfigure
sur figure	superfigure
communes	common
raffinements	refinements
d'avance	in advance
par avance	beforehand
''')
addlines(r'''
156-5_scan022:8	the equivalence relation $\mathcal R_F$ on $|F|$ is finer than the one induced by $\mathcal R_G$ on $|G|$. This implies that $A\cap B$ is \unsure{saturated|saturated} under the equivalence relation $\unsure{\deleted{\Phi}\mathcal R_F|\deleted{\mathcal R}\mathcal R_F}$ (since $B$ is so under $\mathcal R_G$). Thus
156-5_scan022:12	\unsure{Since|For we have} $C^\circ\subset A$, one has $C\deleted{\unsure{{}^\circ}}\subset A$. Remains : to prove $\unsure{C\subset B|C^\circ\subset B}$. We are going to give an \unsure{immediate|unpublished} supplement to the statement of the proposition.
156-5_scan022:14	\margin{Or again : ($\mathrm{b}''$) \unsure{We|Or|We have} : $|F|\subset|G|$ the preorder relation on $|F|$ defined by $F$ is finer than the one induced by the relation \unsure{of inclusion|of equivalence} of $|G|$}
156-5_scan022:16	\uline{Corollary} Condition b) is equivalent to :
156-5_scan023:2	\unsure{We|I|I} rather needed $\mathrm b\Rightarrow\mathrm b'$ to complete the proof of the proposition, \deleted{\unsure{Here then is what is already done|See the case of implication done|See the case of implication finished}} \inserted{and in fact we already have it} \deleted{\unsure{thus} to see \unsure{(for}} \deleted{(for $\mathrm b\Rightarrow\mathrm b'$) that}
156-5_scan023:5	\deleted{We} proved \deleted{\unsure{thi|is|this}} \unsure{proof str.|proof} of $\mathrm b)\Rightarrow\mathrm a)$ (Cf. marginal lemma p. 20) Remains : to prove $\mathrm b'\Rightarrow\mathrm b$ thus assuming $\mathrm{b}'$, the fact that $\varphi$ is increasing
156-5_scan023:12	\margin{\uline{NB} $F$ refines $G$ \unsure{iff|iff} $\forall A\in F$, $F_A$ \unsure{refines|refines} $G$ i.e. every multistratum of $F$ refines $G$.}
156-5_scan023:14	\uline{Example} Every subfigure of $G$ is a refinement of $G$
156-5_scan023:18	a) \inserted{$F\ll G$,} There is no refinement of $G$ other than $F$, among those of which $F$ is a subfigure -- i.e. $F$ is a \unsure{minimal element|minimum} in the set of \unsure{refinements|refinement} of $G$, ordered \unsure{by|with respect to} $\leq$ (subfigure relation)
156-5_scan023:19	b) \inserted{$F\ll G$ and} $|F|=|G|$ \deleted{c) \unsure{The map|The map is}}
156-5_scan024:4	\margin{\uline{\unsure{Let us also give}} equ\unsure{ivalent|ivalent} condition c) \inserted{$F\ll G$ and} Every stratum of $G$ is a union of strata of $F$. And when \unsure{we no longer assume|we do not assume} \unsure{in advance|beforehand} that $F\ll G$, condition d) \[\left\{\begin{aligned}&1^\circ)\ \text{Every stratum of }G\text{ is a union of strata of }F\\&2^\circ)\ \forall \deleted{\unsure{B}}A\in F,\quad G^A=\{B\in G\mid B\supset A\}\text{ has a}\\&\text{\unsure{small|least} element.}\end{aligned}\right.\]}
156-5_scan024:6	a) $\Rightarrow$ b) Suppose that $|F|\ne|G|$, \deleted{let $x\in|G|\setminus|F|$, consider the} \unsure{There} thus exists a figure $\deleted{F}H$ \deleted{which \unsure{is|will be}} \inserted{such that} \deleted{\unsure{empty} which is a refinement of $\unsure{G}$,}
156-5_scan024:11	\margin{\figure{\begin{tikzpicture}\draw (0,0)--(0,1.4) (.06,0)--(.06,1.4);\end{tikzpicture}} to note \unsure{as|this|this} \unsure{formal|very} interesting property. \unsure{In a context|In certain|On the contrary} $\pm$ \unsure{general} \unsure{For see|For at least|(at least} the \unsure{conditions|construction|opposites} \unsure{above|tame|tame}) of unions (non-\unsure{tame|ordered} case) if $F$ and $G$ disjoint\ldots}
156-5_scan024:12	\inserted{\uline{More generally}, this works for arbitrary suprema (in the sense of $\leq$)}
156-5_scan025:9	where $S\subset T$ are subsets of $L$, $\varphi:I\longrightarrow J$ an \uline{increasing} map of ordered sets, and \deleted{$\unsure{p|\varphi}$}
156-5_scan025:13	Then the inclusion $i$ is continuous for the \unsure{comp|corresponding} topologies on $S,T$ defined by their respective preorders (inverse images of the topologies on $I,J$) The inverse image of a \inserted{$G$-}tame subset of $T$ is an $F$-tame subset of $S$, this notion \unsure{reduces|reduces} to the notion
156-5_scan025:15	at the level of subsets of $J,I$. The \unsure{\deleted{inverse}direct|direct} image of a closed subset
''')
