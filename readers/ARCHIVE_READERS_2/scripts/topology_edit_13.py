from topology_edit import addlines,addpatches
from pathlib import Path
p=Path(__file__).with_name('topology_terms.py');s=p.read_text();s=s.replace("EXACT={'if and only if'", "EXACT={'Scholium':'Scholie','scholium':'scholie','scholia':'scholies','if and only if'");p.write_text(s)
addlines(r'''
156-4_scan025:8	\margin{Careful These converses hold in the \unsure{usual|unistratum|uni-stratum} typical examples (topological \unsure{theory|theories}, \unsure{set-theoretic|or tame}), but not for networks for example.}
''')
addpatches({
'156-4_scan021:8':[['and comp.','and compatibility']],
'156-4_scan021:32':[['$X,Y$ two','$X,Y$ be two']],
'156-4_scan022:3':[[r'$X$ \unsure{a|a}',r'$X$ be \unsure{a|a}']],
'156-4_scan022:35':[['$X$ and $Y$ two','$X$ and $Y$ be two'],[r'\unsure{the} compatible',r'\unsure{them} compatible']],
'156-4_scan023:13':[['let \\uline{unique}','to be \\uline{unique}'],[r'\unsure{pr|for}',r'\unsure{for|for}']],
'156-4_scan023:17':[[r'\deleted{\unsure{d|D}}\inserted{D}hus',r'\deleted{\unsure{t|T}}\inserted{T}hus'],[r'be a union \uline{union}',r'be a \uline{disjoint} union'],[r'\={e}minimal element','minimal element']],
'156-4_scan023:20':[[r'are two multistrata \uline{compatible}',r'are two \uline{compatible} multistrata']],
'156-4_scan023:26':[[r'But one \inserted',r'But one wants \inserted']],
'156-4_scan024:20':[[r'a \unsure{even} given figure',r'the \unsure{same} given figure']],
'156-4_scan024:47':[['qcd','q.e.d.']],
'156-4_scan025:11':[[r'\mathcal{L}$ .',r'\mathcal{L}$.'],[r'\unsure{strata|strata} ``open\'\'',r'``open\'\' \unsure{strata|strata}']],
'156-4_scan025:14':[['sufficient that.','sufficient that']],
})
