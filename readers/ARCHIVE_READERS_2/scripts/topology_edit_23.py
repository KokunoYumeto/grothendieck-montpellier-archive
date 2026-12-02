from topology_edit import addlines,addpatches,addterms
addterms(r'''
Transitivité	Transitivity
de l'induction	of induction
et subdivision	and subdivision
Corollaire|Comparabilité	Corollary|Comparability
Conditions	Conditions
est une sous-figure d'une subd. de	is a subfigure of a subdivision of
est une subdivision d'une sous-figure de	is a subdivision of a subfigure of
b) résulte de C6	b) follows from C6
a) résulte de	a) follows from
''')
addlines(r'''
156-4_scan073:9	(but the symmetric statement, where one would interchange the \unsure{role|roles} of \deleted{\unsure{l|F}} $\leq$ and $\unsure{\preceq|\leqslant}$, is false \unsure{\deleted{)}|?|\}|!} : it is not true, for \unsure{given|given} $F'\preceq F$, that every \unsure{subfigure|subfigure} $G'$ of $F'$ \unsure{be|are|is} induced by a subfigure $G$ of $\deleted{\unsure{G}}F$).
156-4_scan073:11	We \deleted{can} \unsure{shall strengthen|strengthen} $C7_0$ later to \deleted{\unsure{s}}$C7$, by making a canonical choice of $F'$.
156-4_scan073:26	\deleted{We then have b) $\Rightarrow$ a) (But not \unsure{true|vice}\unsure{,} a $\Rightarrow$ b !!!)\unsure{.}}
''')
addpatches({
'156-4_scan066:16':[['Country|Contrie','Country|Country']],
'156-4_scan066:28':[['country|Contrie','country|country']],
'156-4_scan070:13':[['two subdivision','two subdivisions']],
'156-4_scan070:30':[['two subdivision','two subdivisions']],
'156-4_scan071:34':[['country|contrie','country|country']],
'156-4_scan071:59':[['sub-country','subcountry']],
'156-4_scan072:18':[["s'en corresponds",'thereby corresponds']],
'156-4_scan073:3':[['} subdivision','} the subdivision']],
'156-4_scan073:7':[['induces|induced','induces|induces']],

})
