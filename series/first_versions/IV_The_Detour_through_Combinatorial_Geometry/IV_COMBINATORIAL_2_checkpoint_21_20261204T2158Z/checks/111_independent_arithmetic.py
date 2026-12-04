"""Root's independent enumeration of the numerical examples in unit111."""
from fractions import Fraction as Q
from pathlib import Path
import math,json

indices = {n:sum(math.gcd(math.gcd(a,b),n)==1
                 for a in range(n) for b in range(n))//2
           for n in (25,50,75,37,74,1110)}
assert indices == {25:300,50:900,75:2400,37:684,74:2052,1110:393984}
assert [Q(indices[n],60) for n in (25,50,75)] == [5,15,40]
assert Q(6*indices[1110],indices[37]) == 3456
assert Q(6*indices[1110],12*64) == 3078
assert Q(indices[74],96) == Q(171,8)
classes = {min(d,(-d)%25) for d in range(25)
           if math.gcd(d,25)==1 and d%5 in (1,4)}
assert len(classes) == 5
report = {'method':'primitive-vector enumeration, independent of prime product',
          'indices':indices,'diamond_quotient_order':len(classes),'status':'PASS',
          'scope':'displayed arithmetic, not a geometric theorem certificate'}
Path(__file__).with_suffix('.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report))
