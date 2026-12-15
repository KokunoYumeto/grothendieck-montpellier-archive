"""Optional second pass, only after insert.py --apply."""
from base import *
import sys
d=here.parents[1]
p=d/'chapters'/'weak_localizers.tex'
t=p.read_text()
def amend(anchor,new):
 global t
 if new in t:return
 assert t.count(anchor)==1,anchor
 t=t.replace(anchor,anchor+'\n'+new)
amend(r'Here is the test of XVI, 5.3.1--2 (scans~352--355).',r'''Recall that (8) is closure under filtered colimits of arrows,
\((8\,\mathrm{bis})\) its sequential version, and (9) asks
that the full subcategory of weak arrows be accessible
and accessibly embedded.''')
amend(r'scan~382 would be a separate assertion.',r'''For ordinary equivalences see Thomason
\cite[Definition~4.1, p.~313, Theorem~4.9, p.~321,
Corollary~5.5, p.~323]{Thomason1980}.
The year 1983 on scan~400 dates Grothendieck's acquaintance
with Dwyer maps. The article appeared in 1980. In any proper
closed model structure the two factorizations give enough
intrinsic cofibrations and fibrations by the pullback test
above and its dual. In the relative case forward gluing
already follows from Theorem~\ref{thm:wk27-relative}.''')
amend(r'and settles neither by itself.',r'''Likewise the condition (7F) for the smaller class on
scan~337 is a change from closure under composition on
scan~323. An existential factorization does not by its
wording assert closure of the designated test class.''')
print(len(t)-len(p.read_text()))
if __name__=='__main__' and '--apply' in sys.argv:p.write_text(t)
