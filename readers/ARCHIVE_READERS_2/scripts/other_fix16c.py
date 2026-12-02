from other_manual import *
s=P['16_scan029:16']['old_en'];pairs=[(r'\unsure{\otimes}',r'\unsure{\varphi|\otimes}'),(r'\subset V\otimes',r'\subset\unsure{V|N}\otimes'),(r'\subset\bigwedge^*V',r'\subset\bigwedge^{\unsure{*|\vee}}V'),(r'(when $\in\bigwedge^2V$)',r'(which is $\in\bigwedge^4V$)'),('of the elements',r"of the \deleted{\unsure{the|of}} elements"),(r'and $\check\varphi$',r'and \deleted{\unsure{of}} $\check\varphi$'),('($W$ being of even dimension)',r'($\unsure{W|V}$ is of even dimension)'),(r'and \deleted{\unsure{of}} \inserted{\unsure{linearly generated and full}} of unbounded dimension',r'\unsure{and|has} \inserted{the symmetric \unsure{invariants|images} and \unsure{pleasant|powerful}} \deleted{\unsure{of}} unbounded dimension'),('increasing\ldots',r'\unsure{increasing|increasing}\ldots')]
for a,b in pairs:
 assert a in s,a
 s=s.replace(a,b)
f('16_scan029:16',s)
f('16_scan033:69',r"\unsure{(condition|Condition} ``in critical dimension'' $H^{(2n)-2}\longrightarrow H^{(2n)+2}$}")
n('16_scan034:31')
p('16_scan040:40',('p_X^{i,j}','p_X^{ij}'),(r'\unsure{still pending}',r'\unsure{nonalgebraic ind.|left pending}'))
p('16_scan043:5',(r'\uline{p}\neq',r'\uline{p}\inserted{\neq}'),('(18.11.3.3)',r'(18.11.\inserted{3}.\inserted{\unsure{3|2}})'))
p('16_scan043:7',(r'\unsure{therefore}',r'\unsure{then|therefore}'),(r'\inserted{consequently}',r'\inserted{consequently,}'),(r"\unsure{{}^a u'|\operatorname{Spec}(u')}",r"\unsure{\operatorname{Spec}(u')|{}^a u'}"),('is the canonical homomorphism','is the canpnical homomorphism'))
p('16_scan045:21',('For every',r'F\inserted{o}r every'),(r'\unsure{n|O|0}',r'\unsure{n|O|0|0n}'),(r'$i\leq',r'$i\inserted{\leq}'),(r'$\Lambda_X',r'$\inserted{\Lambda}_X'))
n('16_scan046:23')
f('16_scan051:3-3',r'\uline{Lemma}\quad Let $A$ be a ring of endomorphisms of the abelian \unsure{group|group} $H^*(X)$, stable under homogeneous components (\uuline{total} degree), under transposition. \deleted{\unsure{and and|and te|and}} \inserted{Suppose $\xi\in A$, and} that for every $0\leq i<n$, there exists $u_i\in A$, \inserted{of degree $\deleted{\unsure{2n}}-2(n-i)$,} such that')
f('16_scan051:8-9',r'''\margin{(and \unsure{conversely})}
Then $A$ contains $L$!, \deleted{the $\unsure{\pi|T^i|F^i}$} and the projections onto the elementary factors $\xi^jP^i$ ($i\leq n$, and \deleted{and $i+2j\leq n$ \unsure{or} $i+2j\leq 2n-i$ \unsure{etc.|or}} $j\leq n-i$)''')
p('16_scan051:19',(r'$\xi^j',r'$\unsure{\xi|\zeta}^j'),('$k=i+2j$.','$k=i+2j$,'),('proceed by',r'\unsure{let us proceed|to proceed} by'))
s=P['16_scan052:13-13']['old_en'];s=re.sub(r'\\figure\{\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}\}',lambda m:r'- \unsure{!}',s,flags=re.S);f('16_scan052:13-13',s)
n('16_scan053:10');n('16_scan053:16')
p('16_scan053:18',('which is zero',r'\inserted{\unsure{projection|which} is zero}'),(r'\deleted{on,}',r'\deleted{\unsure{on},}'),('with kernel $N$',r'\unsure{with kernel|the sum|of the same} $N$'),('coincides with',r'coincides \unsure{with|is}'))
print(len(D),'overrides saved')
