from topology_edit import addlines,addpatches
addpatches({
'149_scan076:2':[[r'subschem\unsure{a|.}',r'subschem\unsure{e|.}'],[r'\deleted{union}',r'\deleted{disjoint}'],[r'distinct} of the',r'distinct} from the'],[r'and $\overline m$',r'and even']],
'149_scan103:6':[[r'outer actions \inserted{Individual}',r'\inserted{Individual} outer actions'],[r'\unsure{ext.|\deleted{ext.}}',r'\unsure{extension|\deleted{extension}}'],[r'over some $\pi$ to',r'on some $\pi$ with']],
'149_scan106:2':[['not necessarily.','not necessarily'],['$k(x)$ algebra','$k(x)$-algebra']],
'149_scan106:6':[[r'the closure \unsure{d|s} algebraic of',r'the \unsure{d|s} algebraic closure of']],
'149_scan107:8':[['more generally.','more generally']],
'149_scan107:16':[['the category of $0$-connected $X$','the category of $0$-connected schemes $X$'],[r'a $p^t$ geometric',r'a geometric point']],
'149_scan109:8':[[r'a $p^t$ geometric of',r'a geometric point of']],
'149_scan109:10':[[r'simpl\textsuperscript{t}.','simply.']],
'149_scan110:6':[['or equivalently $=$','or equivalently'],['from a section','of a section']],
'149_scan111:4':[['not necessarily.','not necessarily'],[r'\unsure{connected|connected.}',r'\unsure{connected|connected}']],
'149_scan111:6':[['$X\\longrightarrow Y$ at','$X\\longrightarrow Y$ into']],
'149_scan112:24':[[r'a $p^t$ geometric',r'a geometric point'],[r'\unsure{a|a} $p^t$ geometric.',r'a geometric \unsure{point|point}'],['a geometric fiber.','a geometric fiber'],[r'a $p^t$ geometric of',r'a geometric point of']],
'149_scan113:4':[[r'\unsure{pt|$p^t$} geometric',r'geometric \unsure{point|point}']],
'149_scan114:3':[[r'a \unsure{element|element.}',r'an \unsure{element|element}']],
'149_scan114:5':[[r'a $p^t$ of view','a point of view']],
'149_scan115:6':[[r'does not \deleted{\unsure{p}} depends on none of the',r'does \deleted{\unsure{p}} not depend on the']],
'149_scan116:3':[[r'\unsure{schemes|sch.}',r'\unsure{schemes|schemes}'],['(finite) étale','(finite) étale'],[r'model \deleted{\unsure{étale}} regular',r'\deleted{\unsure{étale}} regular model']],
'149_scan116:17':[['--- are $D_i$ be','--- let $D_i$ be']],
'149_scan117:17':[[r'\inserted{d-vr $V$}',r'\inserted{DVR $V$}'],[r'of \unsure{essentially|en.} of type \unsure{finite} on',r'of \unsure{essentially|in} of \unsure{finite} type over']],
'149_scan117:19':[['decomposition groups.','decomposition groups']],
'149_scan118:6':[['transcendence degree.','transcendence degree']],
'149_scan118:10':[[r'\unsure{Thus|else}',r'\unsure{Thus|well}']],
'149_scan118:21':[['an homomorphism','a homomorphism'],[r'\inserted{ext}',r'\inserted{outer}']],
'149_scan118:23':[['characteristic of.','characteristic of']],
'149_scan119:3':[['or equivalently $=$','or equivalently'],['-homomorphisms from','-homomorphism from'],['$\\widetilde L_x$ in','$\\widetilde L_x$ into'],[r'\unsure{(precise.}',r'\unsure{(precise}']],
'149_scan119:7':[[r'Kernel of the homomorphism \unsure{canonical|canonical}',r'Kernel of the \unsure{canonical|canonical} homomorphism']],
'149_scan119:11':[[r'the closure \inserted{algebraic}',r'the \inserted{algebraic} closure']],
'149_scan120:6':[[r'\unsure{can}',r'\unsure{canonical}']],
'149_scan120:7':[[r'a \unsure{ring} local of',r'a local \unsure{ring} of']],
'149_scan120:11':[[r'a model \uline{projective} whose',r'a \uline{projective} model of which']],
'149_scan122:2':[['the $V$ preceding','the preceding $V$']],
})
addlines(r'''
149_scan108:7	if one has a homomorphism of ``geometrically pointed'' schemes $(X,\unsure{\xi|\zeta})\longrightarrow(Y,\eta)$. One will note that every geometric pointing of $X$ at an $x\in X$ --- i.e. a separably closed extension $\Omega$ of $k(x)$ --- defines \inserted{canonically} a \inserted{geometric} pointing also of $Y$ at $y=f(x)$, \deleted{by} by composition --- $\Omega$ ``is'' an extension of $k(y)$ since $k(\underset{\inserted{x}}{x})\hookleftarrow k(y)$ --- and the homomorphism (8) is also identified with
149_scan117:20	\margin{NB one uses \unsure{the|in} ``absolute'' terms only for \uuline{regular} \uline{thick} (quasi-projective ?) schemes}
149_scan122:4	Unless I am mistaken, these two types of points of $\mathfrak X$ (which exhaust \deleted{everything} if $n=1$, \unsure{)} \inserted{which is the only case, with $n=0$, where $\mathfrak X$ is a \unsure{scheme|scheme} !)} are the only ones for which $\underline{O}_{\mathfrak X,x}$ is noetherian. However, one has
149_scan122:10	\uline{Proof} a) Let $f\in L\setminus\underline{O}_{\mathfrak X,x}$, one must prove $1/f\in\underline{O}_{\mathfrak X,x}$. Now $f=g/h$, \inserted{$g,h$}$\unsure{\in}\underline{O}_{X,a}$, where $X$ a \inserted{\unsure{regular|regular}} model (proper), $a$ a point, $f,g$ \deleted{\unsure{coprime} to each other} --- using resolution, \deleted{\unsure{one} \uline{separates} \unsure{must|two} the \unsure{divisors}} \inserted{we may assume $\exists$ a regular system} of parameters, with $f,g$ monomials
''')
