from topology_edit import addterms,addlines,addpatches
from pathlib import Path
p=Path(__file__).with_name('topology_merge.py');s=p.read_text();needle="     # In math, marks can contain either math or prose. Detect ordinary words only, keep short notation."
if 'Short names inside mathematical notation' not in s:
 s=s.replace(needle,"     # Short names inside mathematical notation stay in the author's form.\n     if math and (cmd=='operatorname' or inner in {'él','él.','el','ens','conn','conn.','geom','géom','comp','comb','min','max','déc','ouv','ouv.','ferm','ferm.','dim',r'dim\\,comb'}):\n      i=k;continue\n"+needle)
p.write_text(s)
addlines(r'''
156-4_scan002:9	1. As a ``set-theoretic topological model of the axiomatics of a ``model of \inserted{topological} form'' \unsure{(}Case of a ``\uline{country}''),
156-4_scan002:10	consider the \unsure{following|described} notions \unsure{Model} : a $\pm$ ordinary ``space'' $\deleted{X}E$.
156-4_scan002:24	a) The $X_i$ closed \inserted{nonempty and locally compact (locally \unsure{compact|compact} is automatic if $\deleted{X}E$ is, for example tame space)} (not necessarily compact \unsure{\}} \deleted{\unsure{but}} \unsure{they are} if $X$ is\unsure{)}
156-4_scan003:3	is closed nowhere dense in $X_i$, by a) b) c)) \deleted{\unsure{is}} $\operatorname{int}(X_i)=X_i\setminus\partial X_i$\deleted{\unsure{,|;}} which is therefore a dense \inserted{relatively} open subset of $X_i$, and nonempty since $X_i$ is) is \deleted{\unsure{a}} 1\textsuperscript{o}) \uuline{manifold} 2\textsuperscript{o}) \uline{connected}. (NB in the case of tame $E$, we take ``manifold'' in the tame sense, of course.)
156-4_scan012:7	The \uline{combinatorial} \uline{dimension} of an $X\in\mathcal{F}_{el}$ is the Sup of the cardinalities of the preceding finite subsets $\Phi$, diminished by 1. Thus the combinatorial dimension is $\geq 0$, and it is zero iff $X$ is a \uline{minimal} \uline{element} of $\mathcal{F}_{\text{él}}$.
156-4_scan012:9	In the \unsure{typical|typical} examples, \deleted{\unsure{$\mathcal{F}$|F|the}} the minimal elementary figures correspond to the closed subsets of $X$ which are \uline{connected} \uline{manifolds}.
''')
addpatches({
'156-4_scan002:11':[['datum.','theory.']],
'156-4_scan002:18':[['at \\deleted','into \\deleted']],
'156-4_scan002:27':[['union|union.','union|union']],
'156-4_scan003:49':[['\\unsure{a|to}','\\unsure{have|to}']],
'156-4_scan011:10':[['|Ens}','|sets}']],
'156-4_scan011:18':[[r'$\overline{\mathrm{m}}$','even']],
'156-4_scan012:5':[['\\unsure{are|let}','\\unsure{are|be}']],
'156-4_scan014:3':[['the set|the set.','the set|the set']],
'156-4_scan014:15':[[r'is $=$ equivalent','is even equivalent']],
})
