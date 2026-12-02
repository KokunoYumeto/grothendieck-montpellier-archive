from topology_edit import addlines,addpatches,addterms
addterms(r'''
On sait	We know
il suffit de prouver que	it suffices to prove that
implique que	implies that
est un plus petit élément de	is a least element of
et tous les	and all the
''')
addlines(r'''
156-5_scan003:17	$\gamma)$ We know $\displaystyle\bigcup_{A\in\Phi'}A^\circ=\bigcup_{A\in\Phi}A^\circ=|\Phi|$ by $\beta)$, let us prove that $A,B\in\Phi,\ A^\circ\cap B^\circ\ne\phi\Rightarrow A=B$. Let $x\in A^\circ\cap B^\circ$. Let us prove $A=B$ it suffices to prove that $x\in A^\circ$ \deleted{$\Rightarrow A$ \unsure{least|least|least}} i.e. $A$ minimal in $\Phi_x$, implies that $A$ is a least element of $\Phi_x$. Let $B\in\deleted{\unsure{B_x|B}}\Phi_x$, hence $x\in\deleted{\unsure{A^\circ}}B\deleted{\unsure{{}_x|{}_\alpha}}$ \deleted{and} $\Rightarrow$ $x\in A^\circ\cap B\subsetA'\cap B\underset{\alpha}{=}\displaystyle\bigcup_{\substack{C\in\Phi\\C\subset A,B}} C$,
156-5_scan004:46	\margin{Stupid example -- but see correct counter\unsure{example|example} (with I \uline{infinite}) GF \uline{$\overline{\mathrm{VIII}}$}, p\unsure{ages|ages} 44,45.}
156-5_scan005:3	\unsure{\deleted{for}|for} \deleted{\unsure{the}}\unsure{\ensuremath{\forall}|every|\ensuremath{A}} $A\in\Phi$, one has $A^\circ\ne\phi$. (Thus the index set of the partition of $3^\circ)\,\unsure{\gamma|\sigma}$ is $\Phi$ itself)
156-5_scan005:5	\deleted{\uline{Proposition 2} Let $\Phi,\Psi$ be two preadmissible families. Equivalent conditions :}
156-5_scan005:7	\margin{Often it is more convenient to say that it is a \uline{preorder} on $S$ -- $I$ is the associated ordered set, $\mathcal{R}_{\Phi}$ the \unsure{equivalence relation|equivalence relation of equivalence|equivalence relation} \unsure{associated}, \unsure{for|by} the \unsure{preorder|preordered}. The $A\in\Phi$ are the \uline{irreducible} closed subsets}
156-5_scan005:8	\margin{\uline{NB} \unsure{To give oneself} a \uline{pre}admissible family is to give oneself a system as above (\deleted{\unsure{which corres|arbitrary}} \inserted{where} $I=\Phi'=\{A\in\Phi\mid A^\circ\ne\phi\unsure{)|\}}$ moreover, a \unsure{finite|finite} set \deleted{of \unsure{subse|subsets}} $\Psi$ of closed subsets of $I$ (\unsure{corresponding} to the elements of $\Phi\setminus\Phi'$)}
156-5_scan005:10	To give oneself in $L$ an admissible family \inserted{$\Phi$} of subsets, amounts to the same as giving oneself
156-5_scan005:18	Taking on $I$ the topology associated with the order (where the closed sets are the arbi\uline{trary} unions of sets $I_{\leq i}$, the open sets the arbitrary unions of sets $I_{\geq i}$) -- hence $\uline{\ensuremath{J\subset I}}$ is closed iff $\deleted{\unsure{\forall|A}}\inserted{i}\in J,\ j\leq i\Rightarrow j\in J$) and on $S$ the inverse image topology (which is also the one defined by the preorder induced from the order of $I$ via $\varphi$), \deleted{the} one recovers $\deleted{\unsure{A|P}}\inserted{\Phi}$ as
156-5_scan005:23	(faithful indexing). The closed subsets of $S$ are the arbitrary unions \deleted{of} ``\unsure{closed|closed} \unsure{strata|beings \deleted{the}}'' i.e of elements of $A$, they correspond \deleted{\unsure{1 to one|d to one|all one*}}\inserted{bijectively} to the closed subsets \inserted{$J$} of $I$ ($\unsure{\cong|\simeq}$ of $\Phi$), \inserted{by inverse image under $\varphi$} \deleted{the open subsets are those \unsure{corresponding|corresponding|complementary} to the}
''')
addpatches({
'156-5_scan002:8':[['Let $L$ a,','Let $L$ be a,']],
'156-5_scan002:20':[['on the set','in the set']],
'156-5_scan002:32':[[r'a \uline{minimal} of',r'a \uline{minimal} element of']],
'156-5_scan003:20':[['$B$ est i','$B$ is i']],
})
