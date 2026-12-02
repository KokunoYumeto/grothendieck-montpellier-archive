from motives_suspectlib import *
add('10_scan089',19,'dans $M$','mathematics: F^(p)(M) is a submodule of F(M) over S; M is an object of the source category, not that module.','dans $F(M)$',cert='high')
add('10_scan098',23,(SRC/'french/10/10_scan098.tex').read_text().splitlines()[22],'mathematics: the previous condition requires X^mu V^alpha to lie in degrees at least alpha, so alpha+mu is at least alpha and mu is nonnegative. The displayed nu/v and reversed inequalities do not match this argument.',r'$\alpha+\mu\geq\alpha$ i.e. $\mu\geq0$',cert='high')
add('10_scan102',11,'de rang $2$','mathematics: the Tate motive is invertible, and the same sentence represents its realization by GL(1); its rank should be one.','de rang $1$',cert='high')
add('10_scan104',7,'de $G$','mathematics: H-prime is defined as a subgroup of Aut(F-prime)=G-prime in the same sentence, but the prose names G.','de $G\prime$',cert='high')
add('10_scan104',17,'torseur à droite','mathematics: this explanatory clause has not been changed to left, unlike the immediately preceding corrected pseudo-torsor and following group-of-operators statement.','torseur à gauche')
add('10_scan121',5,'de $k$','mathematics: the coalgebra of comodules is the topological dual of U, the just-defined profinite algebra; the dual of the scalar field k cannot encode its representations.','de $U$',cert='high')
add('10_scan122',9,(SRC/'french/10/10_scan122.tex').read_text().splitlines()[8],'mathematics: in characteristic two the Koszul sign is one, so the usual forgetful functor is a fiber functor. The preceding characteristic-zero restriction was deleted, while scan124 explicitly recognizes the characteristic-two exception.','Add the condition characteristic k is not 2',cert='high',kind='probable slip of the pen after deletion of a hypothesis')
save_suspects()
import csv
p=OUT/'reports/motives_CHECK_EVENTS.tsv'
with p.open() as f:rows=list(csv.reader(f,delimiter='\t'))
row=['10_scan122:L9','2026-12-02','GPT-6 Astra; session reasoning; ARCHIVE_READERS_2','computation or formal certificate','For k=F_2, (-1)^(ij)=1 for all integer degrees, so the Koszul symmetry is the usual symmetry and the ordinary forgetful functor is a fiber functor. Thus the unrestricted no-fiber-functor assertion has a characteristic-two counterexample; source retained and suspect registered.']
if row not in rows:rows.append(row)
with p.open('w') as f:csv.writer(f,delimiter='\t').writerows(rows)
