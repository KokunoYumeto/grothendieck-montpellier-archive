from pathlib import Path
from topology_edit import addlines,addpatches
addlines(r'''
156-4_scan088:7	\deleted{That said, since $\ll$ \inserted{is} implied \inserted{by} $\leq$, it \unsure{follows|follows} that (if $F\neq\phi$) $F$ is \deleted{minimal in $\unsure{\mathcal F|\mathrm{Supp}}\unsure{\setminus\{\phi\}|\{\phi\}|\{x\}|\psi\{\phi\}}$ for $\leq$ : If $X'<$}}
156-4_scan088:11	Thus, we see that a locus is necessarily $\in \unsure{\mathcal M|M}$, and it is also an element of $M$ minimal for $\leq$ (but it is not true, in the present state of things, -- i.e. \unsure{with|in a|in a} the axioms we \unsure{have} introduced so far) the converse is true. (This will be true however for the ``\unsure{countries|cartesies|Cartesians|continuous|continuum} in balls''\ldots)
''')
s=(Path('/workspace/scratch/11746215f628/archive_work/french/156-4/156-4_scan074.tex').read_text().splitlines()[33])
addlines('156-4_scan074:34\t'+s)
addpatches({
'156-4_scan076:10':[['down|pas','down|not'],['if and only if|ss','iff|iff']],
'156-4_scan079:34':[['C with|conj|with|for','C with|conjecture|with|for']],
'156-4_scan080:4':[['statement|environ-t','statement|approxima-t']],
'156-4_scan081:33':[['q e.d.|q f.d.','Q.E.D.|Q.E.D.']],
'156-4_scan082:11':[[r'\unsure{sons|ons| then}',r'\unsure{se|se|therefore}'],['i.e.|Id e.|ie.|of.','i.e.|i.e.|i.e.|of.'],['resp.|respectively','respectively|respectively']],
'156-4_scan082:28':[['Com|Comm.|Like','As|As|As']],
'156-4_scan084:38':[['essentially|corollary|ex.|un.|m.','essentially|corollary|example|a|same']],
'156-4_scan084:42':[['disjunction arguments','disjointness arguments']],
'156-4_scan085:3':[[r'\unsure{en|n}',r'\unsure{t|t}']],
'156-4_scan086:17':[['cartésies|Cartesians|cardmakers|criteria','cartesies|Cartesians|cardmakers|criteria']],
'156-4_scan086:22':[['essentially|essentially!|ord.|now!','essentially|essentially!|order|now!']],
'156-4_scan087:5':[[r'\unsure{A|U|Il|M}',r'\unsure{A|U|It|M}']],
'156-4_scan089:23':[['multi-shadow','multishadow']],
'156-4_scan089:27':[['i.e|ie|ie.','i.e.|i.e.|i.e.']],
})
