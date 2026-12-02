from other_manual import *
R=Path('/workspace/scratch/11746215f628/archive_work/french/104')
def whole(pg,trans):
 a=(R/(pg+'.tex')).read_text().splitlines()
 for n,s in trans.items():a[n-1]=s
 f(pg+':ALL','\n'.join(a)+'\n')
whole('104_scan009',{
3:r"i.e. one has, for \(\deleted{\unsure{x}}\xi\in J_n(n')\) i.e. \(x\in J_n,\ \tau_n(x)=n'\)",
7:r"\deleted{Of} Moreover, \unsure{strong|must|was} still, one has : \inserted{\(u_\xi\) induces an isomorphism} \(J_{n'}\xrightarrow{\overset{u_\xi}{\sim}}(J_n)_{\leq\xi}\)",
9:r"When \(n'=n\), one has \(J_{n,n}=\{d_n\}\), and",
14:r"Knowing \(\mathbb N,\ (J_n)_{n\in\mathbb N},\ (\tau_n)_{n\in\mathbb N},"+chr(92),
15:r"(\rho_{n,n'})_{\substack{(n',\deleted{\unsure{n'|m}}n)\in\mathbb N\times\mathbb N\\ n'\leq n}}\) allows one to reconstruct \deleted{up to a few \unsure{thing|things}} \deleted{essentially \unsure{the|the} full subcategory}\inserted{the category} \(M\), up to \deleted{it} \unsure{equivalence|equivalence}, a \deleted{\unsure{description|descriptor}} \inserted{condition} is still missing for composing the ``standart homomorphisms between the \(J_n\), i.e those coming from the \(J_{n',n'}\). \deleted{\unsure{Thus|Don}} One considers \unsure{their|a} situation",
22:r"one must have",
25:r" \qquad\text{where}\quad \zeta=u_\xi^n(\eta)\overset{\unsure{\cdot|-}}{=}",
28:r"which expresses the \deleted{\unsure{composition|stability|compatibility|stabilis}} \unsure{stability} of the notion of an admissible homomorphism \unsure{for the|between} \(J_n\) under composition,",
30:r"\deleted{It is obvious that the \unsure{category|category}} \inserted{Let \(M_0\) be the category defined by}",
34:r" &\varnothing\ \text{if }n'\nleq n\\",
35:r" &\text{set of admissible homomorphisms}\\",
36:r" &\qquad J_{n'}\to J_n\quad\text{If }n'\leq n"})
whole('104_scan010',{
2:r"the composition of the $\operatorname{Hom}$ being that of the \inserted{admissible} $\mathrm{hom}$ between the $ {\unsure{J|I}}_n$ (which are closed immersions). One has a canonical functor \deleted{\unsure{(defined|(define}} \inserted{(independent \unsure{of of|of} every choice, \deleted{\unsure{to|s}} if one insists on it)}",
6:r"which is an equivalence of categories -- in fact, \deleted{\unsure{that|cel|and}} it is an isomorphism of categories, \unsure{iff|NB} \deleted{\unsure{only}} $M$ is a reduced category (two isomorphic objects are identical)",
8:r"\deleted{\unsure{I|The}} I am going to assume for what follows $M$ \unsure{reduced|reduced}. one can therefore identify it : the category $M_0$, defined by the data",
14:r"\text{ordered set} & \text{family of sets} &",
15:r"\text{family of maps}\\",
16:r"&\text{ordered, each }J_n\text{ \unsure{has} a}&\text{strictly}\\",
17:r"&\text{greatest element}&\text{increasing}\\",
21:r"\multicolumn{2}{@{}l}{\text{family of maps}}&\text{(greatest element of ?}\\[1ex]",
26:r"\multicolumn{3}{@{}l}{\text{satisfying }\left\{\begin{aligned}",
28:r"\text{(whence }u^n_\xi(d_{n'})=\xi\text{)}\\",
30:r"\text{\unsure{with|where} }\zeta=u^n_\xi(\eta)",
32:r"\multicolumn{3}{r}{\text{for }\xi\in J_n,\ \eta\in J_{n'},"+chr(92)})
whole('104_scan011',{
3:r"Conversely, such data define a category $M_0$, satisfying $(i)(ii)$.",
5:r"\uline{NB} In the cases I have in mind, $\mathbb N=\mathbb N$",
7:r"\uline{Example 1} Category of finite totally ordered sets (or : of standard \uline{simplices} $\Delta_n=\inserted{[0,n]}$) and strictly increasing maps",
12:r"\uline{Example 2} Category of \deleted{cubes} \inserted{``\uline{cubes}} pinned'', \deleted{i.e.} whose objects \unsure{are|are} the \deleted{\unsure{systems|maps} \unsure{arrowed|arrowed}} combinatorial cubes,",
18:r"\deleted{$A,\widetilde A$ finite nonempty sets} \deleted{$\widetilde A\unsure{-|=}A$} pinned by a total order on the set of pairs of hyperfaces, \deleted{or} and the choice of a hyper\unsure{face|face}, or face denoted $+$ in each pair.",
20:r"\margin{$J_n={}$set of \unsure{partial|partial} sections of $\unsure{\{|(}\,\Delta_{n-1}\times\{\pm1\}\to\Delta_{n-1}\unsure{\}|)}$ with order \unsure{relation|relation} \uline{opposite} to that of extension\\",
23:r"Every pinning of the cube induces a pinning of every facet, hence ... \deleted{\unsure{I|J|l}}",
25:r"\uline{Example 3} Category \deleted{of the} \inserted{of the} \uline{hemispher\unsure{es}}\deleted{\unsure{ical}} $D_n$, where $J_n=(\Delta_n\times\{\pm1\})\amalg\{d_n\}$, with $\{\pm1\}$ equipped with the chaotic order, $\deleted{\{}d_n\deleted{\}}$ the greatest element of $J_n$.",
29:r"In \deleted{all} these \inserted{three} examples, one has",
31:r"\textcircled{a} \inserted{If $n\geq1$} The topological realization $|\deleted{\unsure{the}} J_n^*|$ of $J_n^*\inserted{=J_n\setminus\{d_n\}}$ is a \deleted{\unsure{category|category}}",
33:r"\deleted{\textcircled{b} \unsure{Its|The|the} \unsure{realization|realizations}} $(n-1)$-sphere, (hence $|J_n|$ is an $n$-disk)"})
whole('104_scan012',{
2:r"\textcircled{b} The \inserted{ordered} sets $J_n^*$, (regarded as an $(n-1)$-polyhedron, are \uline{regular}, i.e. the group of automorphisms is transitive on the set of frames of $J_n^*$, i.e. the set of maximal \unsure{chains|chains}",
4:r"\margin{is b) a consequence of a) ??}",
9:r"\uline{Question} Are there other examples of a sequence \deleted{$(P_n\unsure{\in|(\!-|=}J_{n+1}^{*})$} $ \deleted{(}\underset{\substack{\llcorner\mkern-5mu\underline{\phantom{J_n^*}}\mkern-5mu\lrcorner\\\inserted{P_{n-1}}}}{\deleted{J_n^*}}\deleted{)_{n\in\mathbb N,n\geq1}}$ \inserted{$(P_n)_{n\geq1}$} of ordered sets \unsure{presenting|possessing} the properties",
13:r"a) $P_n$ is a spherical \uline{\unsure{regular|regular}} \inserted{$n$-}polyhedron",
15:r"b) If $\xi\in P_n$, \deleted{\unsure{is of dimension, if|is of dimension $n'$}} \inserted{then} $(P_n)_{\leq\xi}$ \deleted{is a combinatorial polyhedron of dimension $n'$, \unsure{one} has} $(P_n)_{\leq\xi}\simeq P_{n'}$, for suitable $n'$ $\leq n$.",
17:r"(\unsure{That|Its} must be in Coxeter's books !)",
19:r"One would moreover, above all, like to be able to find $\deleted{\unsure{\rho_{\xi,n}|u^n_\xi}}\,\rho_{n,n'}$ satisfying the transitivity condition"})
whole('104_scan013',{
3:r"I now consider the subcategory ${\unsure{\mathscr B|\mathcal B|B}}_0$ of $\widehat M\supset M$, consisting of the objects $X$ of the following form :",
6:r"&X\text{ is }\deleted{\unsure{\varinjlim|\underset{\longrightarrow}{\text{limit}}}}\inserted{\text{sup}}\text{ of its subobjects isomorphic to}\\",
7:r"&\deleted{\text{\unsure{the|its|some}}}\qquad\text{objects of }M\text{ (models)}",
11:r"\margin{This \unsure{implies|means} that \unsure{every|$\forall$} homomorphism\unsure{,} \deleted{of} $S\unsure{-|\to}X$, where $S\in\operatorname{Ob}M$, is a monomorphism}",
13:r"If $K,L\subset X$ are model subobjects, then $K\cap L$ is the supremum \unsure{of the|of} subobjects of $K\cap L$ which are models",
15:r"Let Then $\widetilde X$ be the set of \deleted{\unsure{objects}} subobjects of $X$ which are models. Then $\widetilde X$. is an ordered set \inserted{$K$}, equipped with the following structure \inserted{(``$M$-pinning'' of $K$)} : \deleted{\unsure{to|the} \unsure{a|namely}}",
17:r"a) \deleted{\unsure{a|a} \unsure{of} \unsure{For}} A strictly increasing map",
20:r"\qquad\text{(``\uline{type}'' map)}",
23:r"b) For every $\xi\in K$, \inserted{putting $n=\tau_K(x)$,} a \deleted{\unsure{map|map|map}} \unsure{isomorphism|isomorphism}",
26:r"\qquad\text{(pinning map of }K_{\leq\unsure{\mid|\xi|\eta}}\text{)}",
29:r"\margin{the maps $J_n\unsure{-|\to}K$ defined by the $\xi\in K(n)=\unsure{(}\unsure{\mathrm{d.}}\tau^{-1}(n)$ are called \uline{admissible}}",
31:r"u_\xi^K(d_n)=\xi\quad\text{(= greatest \unsure{element|element|element|element} of }K_{\leq\xi}\text{)}",
33:r"with \deleted{condition} the properties \deleted{of \unsure{transitivity|transit|transit}} :"})
whole('104_scan014',{
6:r"and the transitivity property for admissible maps",
9:r"&\forall\,\xi\in K,\ \eta\in J_n\quad(n=\tau_K(\xi))\ \text{one has, if }n'=\tau_n(\eta)\\",
10:r"&\qquad\deleted{\unsure{\tau|u}}\,u_\xi^K\circ u_\eta^n=u_\zeta^K,\quad\text{where }\zeta=u_\xi^K(\eta),",
14:r"finally",
16:r"\deleted{(3) If $\xi\in K,\ \eta\in K$, then}",
18:r"The category whose objects are the admissible objects of $\widehat M$, whose arrows are the \unsure{Isomorphisms|isomorphisms|monomorphisms|homomorphisms} between them, is equivalent : that of $M$-pinned ordered sets.",
20:r"On the other hand, arbitrary homomorphisms \inserted{in $\widehat C$ between such objects} are also reconstructed, they are the \uline{strictly} \uline{increasing} maps",
24:r"such that $\left\{\begin{aligned}",
26:r"&\text{b) for every }\xi\in K,\ \inserted{\text{putting }\eta=f(\xi)\in L,}\ \text{one has}",
27:r"\end{aligned}\right.$ commutativity \unsure{of the|of}",
30:r"\& J_n\arrow[ul,\"\sim\"']\arrow[ur,\"\sim\"] \& \& \text{where }n=\tau_K(\xi)=\tau_{\deleted{\unsure{K|\eta}}L}(\eta),".replace('\\"','"')})
whole('104_scan015',{
2:r"which implies in particular that $f\mid K_{\leq\unsure{\xi}}$ induces an isomorphism",
7:r"We are chiefly interested in the case where $f$ is injective, which corresponds to the \deleted{fact \unsure{that}} case \unsure{of a|of a} \uline{monomorphism} in $\widehat C$.",
9:r"Then $\unsure{f|f'}$ induces an \uline{isomorphism}. from $K$ onto \unsure{\deleted{a}|a} \deleted{subset} its image $L'=f(K)$, equipped with the order induced by $L$. Note that $L'$ is a \uline{closed} subset of $L$ $(x\in L',y\leq x\Rightarrow y\unsure{\in}L,$ and that every closed subset admits a unique \deleted{induced} $M$-pinning, such that the inclusion is admissible (induced pinning) -- and returning : $f$, of course $K\overset{f}{\xrightarrow{\sim}}L'$, is compatible with the $M$-pinnings."})
whole('104_scan016',{
2:r"An interesting case is that where $\deleted{\unsure{K|X}}\unsure{X|K}$ \deleted{\unsure{admits}} \inserted{is \unsure{the|the} supremum of a finite number of sub-}\deleted{a finite number} of \deleted{\unsure{points} maximal, and} model objects, which means that the set of maximal elements of $K\inserted{=\unsure{\widetilde X|X}}$ is finite, and that every element of $K$ is bounded above by a maximal element. For an ordered set having \deleted{\unsure{these}} \inserted{the \unsure{second|second|second}} \unsure{property|properties}, an $M$-pinning is known when one knows the $u^K_{\deleted{\xi}\alpha}$ for maximal $\deleted{\xi}\alpha\inserted{\in K}$\unsure{(|,}.",
4:r"The condition for data",
10:r"to define a pinning, is that for \deleted{\unsure{every|$\xi$|$\forall$}} $\alpha,\beta\in\operatorname{Max}K$ and $\xi\in K$, $\xi\leq\alpha,\beta$, \deleted{putting} $n=\tau_K(\xi)$, \unsure{the|some} two isomorphisms",
14:r"defined by the pinning \deleted{\unsure{of|of the}} ${\deleted{\unsure{\tau}}u}^K_\alpha$ of $K_{\leq\alpha}$, and by the pinning $u^{\unsure{K|k|n}}_\beta$ of $K_{\leq\beta}$, \deleted{\unsure{are}} the \unsure{same}."})
whole('104_scan017',{
2:r"The category of admissible objects of $\widehat C$ is stable under \deleted{\unsure{the} operation} arbitrary sums, and under amalgamated sums $X\amalg_Z Y$, \unsure{gift|whose} $Z\unsure{\mathord{-}|\to}X$ and $Z\mathord{-}Y$ are monomorphisms, and the functor $X\to\widetilde X$ commutes : these operations, in an obvious sense. Moreover, objects of finite type give objects of finite type, provided, \unsure{(}in the case of sums\unsure{)|,}, that one restricts \unsure{:|to} \uline{finite} sums.",
4:r"\uline{NB} When the $\unsure{J_n|I_n|J}$ are finite, then the \inserted{admissible} objects of finite type of $\widehat C$ \deleted{\unsure{also|are} \unsure{of finite type|of} \unsure{the} $X$ \unsure{t.|,}} \inserted{correspond to} $M$-pinned ordered sets $K$ which \deleted{are} \uline{finite}."})
