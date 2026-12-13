"""Update on first production after 39b."""
from c2_38_i import *
def replace(old,new):
 global c
 assert c.count(old)==1
 c=c.replace(old,new)
replace(r'To see the repair directly, take',r'''The following repair is also the pushout argument of Lurie
\cite[Proposition~A.2.6.15, proof pp.~826--827]{Lurie2009HigherTopos}.
It applies here without presentability. Take''')
replace(r'''For a bound on the accessibility rank Raptis''',r'''Lurie \cite[Corollary~A.2.6.11, Definition~A.2.6.12,
Proposition~A.2.6.15 and Remark~A.2.6.16,
pp.~825--827]{Lurie2009HigherTopos} gives the presentable
case in terms of perfect classes. Perfection adds exactly
condition~(3) below to the assumptions on \(W\).
The two successive pushouts in his hypothesis~(2)
express \(I\subseteq P\).
For a bound on the accessibility rank Raptis''')
key='Lurie2009HigherTopos — Jacob Lurie, Higher Topos Theory, 2009, online version of 9 April 2017'
credit(12,key,'Lurie','Proposition A.2.6.15, pp.825–827, proof pp.826–827','Factor the map of change of base first, then test the two successive pushouts by cancellation. The same proof uses only the stated colimits.','idea')
credit(13,key,'Lurie','Corollary A.2.6.11 and Definition A.2.6.12, p.825, Proposition A.2.6.15, pp.825–827, Remark A.2.6.16, p.827','Perfect weak arrows and the two-pushout condition give the presentable case. The printed result removes presentability in favor of the stated presentation and colimit conditions.')
for x in pr[-2:]:
 x['read']='Supplied primary appendix lines 1481–1553 and online printed pages 825–827, compared directly. See C2_XV/SOURCE_RECEIPTS.tsv.'
 x['checked_by']+=' / independent antecedent comparison by blind37 in C2_XV/GATES_R.md for 38.13, Proposition A.2.6.15.'
f=A/'C2_XV/SOURCE_RECEIPTS.tsv';rows=read(f)
row=next(x for x in read(A/'C2_COHERENT_BLIND/SOURCE_RECEIPTS.tsv')if x['key']=='Lurie2009HigherTopos')
row={k:v for k,v in row.items()if k in rows[0]}
row['pages_or_locus']='Appendix A.2.6, Corollary 11, Definition 12, Proposition 15 with proof and Remark 16, printed pp.825–827. Perfect classes, successive pushouts and the combinatorial case.'
if '--apply'in sys.argv:
 assert set(row)==set(rows[0]),row
 write(f,rows+[row])
 (B/'chapters/38_cells.tex').write_text(c)
 update(*zip(names,items))
print(row)
