from c2_ch36 import *
p=B/'chapters/36_lifting.tex'
f=p.read_text()
def before(mark,t):
 global f
 assert f.count(mark)==1,mark
 f=f.replace(mark,t.strip()+'\n\n'+mark)
before(r'\paragraph{A filtration of modules.}',r'''Likewise in XV, p.~27 (Montpellier 157-4, scan~153),
the initial ordinal of an arbitrary \(r'>r^{\pi_0}\)
need not be large over \(r^{\pi_0}\). This requires
cofinality greater than \(r^{\pi_0}\), as for the proposed
successor. For any infinite bound the supremum of its
first countably many successive cardinals has cofinality
\(\aleph_0\).''')
before('Here is the precise issue with the intermediate',r'''The cancellation on XIII, p.~92 (scan~099) concerns
the lower attempt with bounded subcategories. We retain
the caution of the margin about hypotheses on the terms.
The preceding argument via triples uses precisely the
stated accessibility bound.''')
before(r'For sequences compare Marra',r'''The comparison on p.~97, scan~104, has a prime on
the new rank in the conclusion, lost on p.~52 of
the edition. The counterexample at the original rank
explains the importance of that mark.''')
before(r'The two classes of cofibrations differ',r'''The tower test requires injective fibrancy. A diagram
of fibrant values alone need not suffice, as the group
action in Corollary~\ref{cor:xiii-tower} shows.'''.replace('The tower test requires injective fibrancy. A diagram','For limits over general shapes a diagram'))
f=f.replace(r'For limits over general shapes a diagram'+'\n'+r'of fibrant values alone need not suffice, as the group'+'\n'+r'action in Corollary~\ref{cor:xiii-tower} shows.'+'\n\n','')
f=f.replace('the two polars proves','the two polars proves').replace('In condition (b) of that example','In condition (b) of that example').replace('with all maps weak','with all maps weak')
f=f.replace('the hand counts the arrows','we read the hand as counting arrows')
f=f.replace('one of the groups.','one of the groups.')
f=f.replace('The two maximal formulas','The two maximal formulas')
f=f.replace('of Montpellier 157-4. Replacing generators','of Montpellier 157-4. Replacing generators')
before('Both '+r'\(P\) and \(L\) are stable',r'''In XIII the stability result quoted on p.~6 is
Proposition~2 on the first p.~4 (scan~006). The return
on p.~9 concerns Proposition~3, begun on p.~8.
The reference on p.~13 for the universal test fits
Corollary~1 and the inserted Proposition~4 on pp.~10--11.
On p.~15 the list of axioms starts on pp.~7--8, rather
than on the page of the small object theorem.''')
p.write_text(f)
