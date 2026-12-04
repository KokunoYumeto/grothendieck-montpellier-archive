"""Second-reader exact witnesses for two local Bishop (1990) formulae."""
from fractions import Fraction as F
import json
from pathlib import Path
# Complex pairs are rational tuples; this is independent of the unit writer's code.
def add(x,y):return(x[0]+y[0],x[1]+y[1])
def mul(x,y):return(x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def bar(x):return(x[0],-x[1])
a=(F(0),F(1));b=(F(0),F(1,2));bad=(F(-1,2),F(0));good=(F(1,2),F(0))
assert add(a,mul(bad,bar(b)))==(0,F(5,4))
assert add(b,mul(bad,bar(a)))==(0,1)
assert add(a,mul(good,bar(b)))==(0,F(3,4))
assert add(b,mul(good,bar(a)))==(0,0)
rows=[]
for n in range(2,11):
 x=F(1,2**n);eps=F(1,4**(2*n));beta=eps*(1-x)/4
 assert 0<beta<eps and beta<=(1-x)*eps
 assert beta/eps<(1-x)**4
 rows.append(dict(n=n,epsilon=str(eps),beta=str(beta),ratio=str(beta/eps),claimed_lower=str((1-x)**4)))
p=Path(__file__).with_suffix('.json');p.write_text(json.dumps(dict(affine_identities=4,ratio_witnesses=rows,source_sha256='e8f2450c85f9dda04251543dba147258ebe139adfb405c019381a4c4d3685dbf',limits='Local formula witnesses; not a replay of the full construction.'),indent=2)+'\n')
print('PASS: 4 affine identities and 9 exact ratio witnesses')
