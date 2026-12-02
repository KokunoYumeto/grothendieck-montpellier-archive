from topology_edit import addlines,addpatches,addterms
addterms(r'''
Quand ces conditions sont satisfaites,	When these conditions are satisfied,
saturée	saturated
saturé	saturated
équiva-lence	equiva-lence
équi-lence	equi-lence
équiv. pg	equivalent p.
p.ge	p.
p.g	p.
ss-famille adm.	admissible subfamily
On ordonne	We order
expliciter	make explicit
explicitons	let us make explicit
admissibles	admissible
''')
addlines(r'''
156-5_scan010:12	\uline{\unsure{Definition|Definition}} We then say that $\Phi$ and $\Psi$ are \uline{compatible}
156-5_scan010:14	\uline{Corollary \unsure{1|!}} When these conditions are satisfied, $\lvert\deleted{A}\Phi\rvert\cap\lvert\Psi\rvert$ is a subset of $\lvert\Phi\rvert$ which is $\Phi$-\unsure{saturated|saturated}, and a subset of $\Psi$ which is $\Psi$-saturated, and the two relations of \unsure{equiva-lence|equi-lence} induced by $\lvert\deleted{\unsure{B}}\Phi\rvert$ and by $\lvert\Psi\rvert$ are the same.
156-5_scan010:16	But beware, this last condition is by no means enough to imply that $\Phi$ and $\Psi$ are compatible. Example : $\Phi$ and the family \inserted{$\Phi^{\circ}$} of the $A^{\circ}$ have the same support, and define the same equivalence relation on $\lvert\Phi\rvert$, but they are compatible only if they are \uline{equal} \deleted{(\unsure{for}} i.e. $\Phi$ consists of pairwise disjoint sets. Indeed \deleted{(for the order relation on $\Phi$ and on $\Phi^{\circ}$ \unsure{is not|it is} the same only if}
156-5_scan011:4	\margin{\uline{Corollary 3} If $\Phi,\Psi$ compatible, then for $\Phi',\deleted{\unsure{\Psi}}\leq\Phi,\ \Psi'\leq\Psi$ (closed subsets) $\Phi'$ and $\Psi'$, are admissible, and $\Phi'\cup\Psi'$ is closed (admissible subfamily) \unsure{of|in} $\Phi\cup\Psi$.}
156-5_scan011:8	Let $\mathcal F$ be the set \unsure{of the|of} \deleted{all} the \uline{admissible} subsets $\Phi$ of $\unsure{\mathfrak P|\mathcal P|\mathscr P}(L)$. We order $\mathcal F$ by
156-5_scan011:19	\uline{C 1} $\mathcal F$ admits bounded suprema, for if $\Phi_i\in\mathcal F,\ \Phi_i\leq\deleted{\Phi}\Psi$ are closed subsets of the same $\deleted{\Phi}\Psi$, then $\bigcup_i\Phi_i$ is a closed subset of $\Psi$, which is the the supremum. \unsure{This is immediate \inserted{since the \unsure{admissible|equivalent|equal} families (\unsure{hence|of its} closed subsets) of a $\Psi$} are so.}
156-5_scan011:21	\margin{The supremum for the relation $\leq$ (which here is $\subset$) is $\bigcup_i$}
156-5_scan011:23	\deleted{This is a little \unsure{hasty|cf.}, one must \unsure{think|pass|specify} \unsure{for|through} finite suprema, \unsure{noting|we note} that $\phi\subset\unsure{\mathfrak P|\mathcal P|\mathcal F}(L)$ is admissible (! for a supremum \inserted{of the} empty \inserted{family} !) -- the only admissible family \inserted{$\Phi$} such that $\lvert\Phi\rvert=\phi$ and that if $\Phi,\Psi,\Sigma$ \inserted{\unsure{$\in\mathcal F$}} are such that}
156-5_scan011:28	\deleted{$\Phi$ and $\Psi$) \unsure{is|are} \unsure{admissible|admissible}, then $\Sigma$ \unsure{have|is|c}}
156-5_scan011:30	\deleted{($\Phi,\Psi$) compatible, then $\Sigma$ is compatible with $\Phi\cup\Psi$ \unsure{iff|iff} it is so with $\Phi$ and with $\Psi$}
156-5_scan012:11	\uline{C 3} Let $\deleted{\Phi}F,\deleted{\Psi}G\in\mathcal F$. For $F$ and $G$ to be compatible (i.e. $F,G$ bounded above) it is necessary and sufficient that $\deleted{X\in F,\unsure{\Rightarrow|\to}}$ $\forall\,\unsure{\deleted{\Phi'}X|\deleted{\Phi}X'}\leq F$ and $\deleted{\Psi}Y\leq G$, $\deleted{\Phi}X$ and $\deleted{\Psi}Y$ \deleted{\unsure{ele|el.}} \unsure{multistrata|multistrata}, one has $\deleted{\Phi}\deleted{\Phi}X$ and $\deleted{\Psi}Y$ compatible.
156-5_scan012:15	\uline{Afterthought on the proposition on \unsure{page|page|p.} \deleted{\unsure{9|8}}7} : Condition equivalent to a) b) c)
156-5_scan013:4	Connected components of $M=$ set of multistrata. The minimal elements of $M$ are those which reduce to a single set $A$, \deleted{(which may be} $A\ne\phi$ (NB $\Phi=\{\phi\}$ is not an admissible family !\deleted{)} If $\Phi$ is admissible, $\phi\notin\unsure{\Phi|\deleted{F}\Phi|\deleted{\Phi}\Phi}$, \deleted{)} since $A\in\Phi\Rightarrow A^{\circ}\ne\phi$ a fortiori $A\ne\phi$)
156-5_scan013:11	If $X\deleted{\unsure{\Phi|F}}\in M$, \deleted{and $A\in\unsure{\deleted{\Phi}F|\deleted{F}\Phi}$, hence \unsure{for|by}} \inserted{$\deleted{F}X\subset\unsure{\mathfrak P|\mathcal P|P}(L)$}, \uline{and} if $\deleted{F}X$ admits a \deleted{least} minimal element $A$ (e.g. $\deleted{F}X$ finite, \inserted{we assume $X\ne\phi$}) then,
156-5_scan013:15	\deleted{on the other hand,} \unsure{hence|of} $\deleted{F_A}$ \deleted{and} $\deleted{F}X$ and $\{A\}$ are in the same connected component. On the other hand, \deleted{\unsure{$\{A\}$ is}} if $A\ne L$, and if $x\in L\setminus A$, $\{A\}$ and $\{\{x\}\}$ are in the same connected component, for they are bounded above by the \unsure{multistratum|multistratum}
156-5_scan013:19	\deleted{hence} And for the same reason, \deleted{if} \deleted{Card} \unsure{we} \unsure{see|want} that \inserted{$\{\{x\}\}$ for all the} \deleted{all the} points of $L$ \unsure{are|be} in the same connected component of $L$. In summary the $X\in M$ which have a least element \inserted{$A$} are in the same connected component, provided that $A\ne L$ i.e. provided that $X$ does not \unsure{reduce|reduce} to $\{A\}=\{L\}$. But this one too, if \deleted{Card} $L\deleted{\geq}\ne\deleted{\unsure{2|0}}\phi$, is in the
''')
addpatches({
'156-5_scan011:2':[[r'cf Scholie',r'cf. Scholium']],
'156-5_scan012:17':[[r'\unsure{Compos|Comparons|comp.}',r'\unsure{Compos|Let us compare|comp.}']],
'156-5_scan013:2':[[r'\unsure{Ce que|Ce qui}',r'\unsure{What|What}']],
})
