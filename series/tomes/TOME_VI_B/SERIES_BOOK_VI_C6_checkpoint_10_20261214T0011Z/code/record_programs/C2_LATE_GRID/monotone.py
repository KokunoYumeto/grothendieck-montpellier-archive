"""C2, worker blind31. Supplement the supplied pointwise inequalities by all comparable pairs."""
from itertools import product
from pathlib import Path
import datetime,json
def check(bounds):
    def bd(x): return any(v in [0,2*n] for v,n in zip(x,bounds))
    def le(x,y): return all(a==b or (a%2==0 and abs(a-b)==1) for a,b in zip(x,y))
    def down(t): return product(*[(k,) if k%2==0 else (k-1,k,k+1) for k in t])
    slices=pts=arrows=0
    for t in product(*(range(1,2*n) for n in bounds)):
        def r(x):return tuple(a if a in [0,2*n] else b for a,b,n in zip(x,t,bounds))
        lo=[u for u in down(t) if bd(u)]
        if not lo: continue
        slices+=1
        pts+=len(lo)
        e=tuple(0 if k==1 else (2*n if k==2*n-1 else k) for k,n in zip(t,bounds))
        assert e in lo and r(e)==e
        for y in lo:
            ry=r(y)
            assert bd(ry) and le(e,ry) and le(y,ry) and le(ry,t) and r(ry)==ry
            for x in down(y):
                if bd(x):
                    assert le(r(x),ry)
                    arrows+=1
    return slices,pts,arrows
print(datetime.datetime.now(datetime.timezone.utc))
for row in json.loads((Path(__file__).resolve().parent/'sa48.json').read_text()):
    checkrow=check(row['a'])
    assert checkrow[1]==row['pairs']
    print(row['a'],'nonempty interior slices, objects, arrows incl identities',checkrow)
