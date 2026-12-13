from c2_ch36 import *
inv,=tables('INVENTORY')
ix={x['row_id']:x for x in inv}
s=(B/'chapters/41_intrinsic.tex').read_text()
x=ix['B-03391']
x['statement']=x['statement'].replace(r'in \ref{par:xv-absolute-envelope}',r'on p.~\pageref{par:xv-absolute-envelope}')
assert x['statement'] in s
z=ix['B-03387']
z['reason']=z['reason'].replace('Both readings have affirmative answers','Both readings of the accessibility question have affirmative answers').replace('the assertions are equivalent','the universal accessibility assertions are equivalent')
write(A/'C2_XV41/DECISIONS.tsv',[z,x])
update(('INVENTORY',inv))
