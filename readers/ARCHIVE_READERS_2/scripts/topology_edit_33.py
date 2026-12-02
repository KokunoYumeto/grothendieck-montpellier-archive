from topology_edit import addlines,addpatches,addterms
addterms(r'''
partie f.	closed subset
croiss.	increasing
sur-jectif	sur-jective
croiss. surj.	increasing surjective
factorise	factor
inférieur	lower
inférieure	lower
idel	identity
ident.	identity
''')
addlines(r'''
156-5_scan034:13	\margin{Beware, $\varphi^{*}$ bijective does not necessarily imply $\varphi^{*}$ an isomorphism !!! But even \unsure{assuming|we assume} $\varphi^{*}$ an isomorphism, this implies \unsure{not|for} a), cf. below.}
156-5_scan034:21	On the other hand, what does d) say ? Let us note \inserted{(\unsure{we proved it between|In the hypothesis made} \unsure{for|that} $F'\ll F$)\deleted{$\unsure{A\in F|G\subset F}$})} that for $A\in F$\deleted{$\unsure{\setminus G}$}, one has $A\in F'$ iff $A^{\circ(F)}$ is an open stratum of $F'$ (cf. lemma already proved, \deleted{below}\inserted{above}). Thus d) says that for $\forall\,A_i\in F\setminus G=I^{*}$, \deleted{\unsure{j|f}} \unsure{the|the} \inserted{$F$-}stratum $p^{-1}(\{\deleted{\unsure{A|A^\circ|\varphi(A)}}\unsure{i}\})$\inserted{$\subset U$} is a \inserted{$F'$-}stratum \deleted{of $p$} of $U$. Thus this is visibly equivalent to ! $p$ bijective.
156-5_scan034:28	\deleted{$F''$ \unsure{as|forms a} \unsure{in|some} a), whence $I''$, and on} \deleted{\unsure{$S=|F$}}
156-5_scan035:2	Let us interpret the datum of \unsure{an|an} $F'\preccurlyeq F$ inducing $G'\preccurlyeq G$, in terms of the initial data, expressed by a diagram of maps (where $S=|F|$, $T=|G|$, $I$ and $J$ the \inserted{ordered} index sets for $F,G$, $J'$ the one for $G'$)
156-5_scan035:11	The datum of $G'$ is equivalent to that of a factorization of $\varphi'=\varphi\mid T$ as $T\xrightarrow{\deleted{\unsure{\psi'}}\unsure{g_J|g_J^{*}}}J'\xrightarrow{\deleted{\unsure{\chi'}}\unsure{h_J^{*}|h_J}}J$, where $\chi'$ is a \deleted{\unsure{a}} surjective increasing map of ordered sets, and $\psi'$ a surjective set-theoretic map. The datum of \unsure{an|an} $F'$ is equivalent to an analogous factorization for $\varphi$ as
156-5_scan035:16	To say that this induces \deleted{\unsure{a diagram}} the given \deleted{\unsure{situation|definition}} \inserted{given \unsure{subdivision|subdivision|subdivision} $G'$ of $G$} means that \deleted{\unsure{it}} \deleted{\unsure{has some maps}} \inserted{there exists $i'\colon J'\hookrightarrow I'$} such that the two squares commute
156-5_scan036:2	\deleted{If one \deleted{\unsure{of them|one}} has two \unsure{like this|sets sc.} $F'$ and $F''$, corresponding to index sets $I',I''$, to say that $F''\preccurlyeq F'$ means that}
156-5_scan036:8	 K=J'\mathbin{\amalg} I\setminus J\qquad\text{as \deleted{\unsure{such}} a set.}
156-5_scan036:35	We have done what was needed so that on $J'$, $K$ induces the relation of $J'$, that $h_K$ induces an isomorphism of ordered sets $K\setminus J'\xrightarrow{\sim}I\setminus J$, \deleted{and that moreover,} \inserted{this implies that the} \deleted{\unsure{for all the} \unsure{G whatsoever}} \inserted{square is Cartesian} ($J'=h_K^{-1}(J)$ with induced order) On the other hand, we see
156-5_scan037:2	immediately that $K$ is a final object, in the category of all commutative squares
156-5_scan037:7	\deleted{\unsure{which in|which con}} \inserted{of ordered (or preordered) sets} which satisfy the preceding condition. That should imply $(b,c,d)\Longleftrightarrow a)$.
156-5_scan037:9	\uline{18 June}\quad In all these questions, the point of view of ultratopologies \inserted{(i.e. \uuline{pre}ordered topologies)} is perhaps the most practical, without always taking the trouble to spell things out laboriously in terms of ordered index sets. A ``figure'' \inserted{of $L$} is made explicit as a pair $(\deleted{A}S,T)$ of a subset $S$ of $L$, and an ultratopology $T$ on $S$ (a topology where \uline{every} union of closed sets is closed, i.e. \uline{every} intersection of open sets is open, i.e. the intersection of the neighborhoods \inserted{[open if one wishes]} of any point is a neighborhood, or again that every point has a least neighborhood (necessarily open). If $(S,T),(S',T')$ are like this, to say that they are compatible means that $T,T'$ induce the same topology on $S\cap S'$, \inserted{which is closed in $S'$ (for $T$) and in $S'$ (for $T'$)} and then there is a unique
''')
addpatches({'156-5_scan035:9':[['factor $f_J$ at','factor $f_J$ as']]})
