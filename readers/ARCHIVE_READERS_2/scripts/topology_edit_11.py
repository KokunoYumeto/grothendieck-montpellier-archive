from topology_edit import addpatches,addlines
from pathlib import Path
p=Path(__file__).with_name('topology_merge.py');s=p.read_text();s=s.replace("if (cmd=='operatorname' or inner in", "if (cmd=='operatorname' or (cmd in {'text','mathrm','textrm','mbox'} and inner in")
s=s.replace("r'dim\\,comb'}):", "r'dim\\,comb'})):")
s=s.replace('def translate_line(s,mem,custom):','def translate_line(s,mem,custom,math=False):').replace(' ss=spans(s); out=[];unknown=[];k=0',' ss=spans(s,math); out=[];unknown=[];k=0')
s=s.replace("page=p['page'];rel=Path(p['cote'])/(page+'.tex'); f=(SRC/'french'/rel).read_text(); fn=f.splitlines()", "page=p['page'];rel=Path(p['cote'])/(page+'.tex'); f=(SRC/'french'/rel).read_text(); fn=f.splitlines()\n  mathflags=[];depth=0\n  for line in fn:\n   mathflags.append(depth>0)\n   depth+=line.count(r'\\[')-line.count(r'\\]')\n   for env in MATHENV:\n    depth+=line.count('\\\\begin{'+env+'}')-line.count('\\\\end{'+env+'}')")
s=s.replace('translate_line(line,mem,custom)','translate_line(line,mem,custom,mathflags[i])');p.write_text(s)
addlines(r'''
156-4_scan018:16	\margin{\uline{NB} It amounts to the same to give 4°), or to give the notion of \uline{figure} [a \deleted{\unsure{subset|configuration}} \unsure{configuration} is a figure if, at the \unsure{same} \unsure{time} as \unsure{each|every} elementary figure it \unsure{contains}, it \unsure{contains} \unsure{also} \unsure{every} \unsure{figure} $\leq$ one it \unsure{generates|encompasses|contains}] and the property for a figure of being \unsure{finite}.}
''')
addpatches({
'156-4_scan015:8':[[r'be two figures. \deleted{elementary}.',r'be two \deleted{elementary} figures.'],[r'\unsure{stratum|stratum} \uline{open}',r'\uline{open} \unsure{stratum|stratum}']],
'156-4_scan015:10':[['|here.}','|here}']],
'156-4_scan015:12':[[r'\deleted{cell}\inserted{\unsure{stratum|stratum}} of',r'open \deleted{cell}\inserted{\unsure{stratum|stratum}} of'],[r'a \deleted{\unsure{cell|cell}}',r'an open \deleted{\unsure{cell|cell}}'],[r'formally$^t$','formally']],
'156-4_scan016:4':[[r'it has $=$ support','it has the same support'],['be a refinement|maximal','a refinement|maximal']],
'156-4_scan017:11':[[r'\unsure{$\underline{\mathrm{m}}$|$\overline{\mathrm{m}}$|$\subseteq$|$=$}',r'\unsure{even|even|$\subseteq$|even}']],
'156-4_scan017:19':[[' is a}',' is an}']],
'156-4_scan017:32':[['(top.','(topological']],
'156-4_scan018:12':[[r'\unsure{symmetric|symmetric} $',r'\unsure{symmetric|symmetric} relation $']],
'156-4_scan019:32':[['``disj.''','``disjoint''']],
'156-4_scan020:11':[[r'itself-\={m}','itself'],[r'\c{c}a','that'],[r'points\textsuperscript{s}','points']],
'156-4_scan020:14':[[r'themselves-\={m}','themselves']],
})
