from math import gcd
import json
from pathlib import Path
out=[]
for m in [8,16,24,32,40,56]:
 def mul(a,b):return ((a[0]*b[0])%m,(a[1]+a[0]*b[1])%m)
 def inv(a):
  u=pow(a[0],-1,m);return(u,(-u*a[1])%m)
 def comm(a,b):return mul(mul(mul(a,b),inv(a)),inv(b))
 c=(m-1,0)
 for u in range(m):
  if gcd(u,m)!=1:continue
  assert comm((u,1),c)==(1,2)
  for t in range(m):assert comm((u,1),(1,2*t%m))==(1,(2*(u-1)*t)%m)
 assert comm(c,(1,2))==(1,(-4)%m)
 # Adverse control: replacing the derived translation 2 by 1 fails.
 assert comm((3 if gcd(3,m)==1 else 7,1),c)!=(1,1)
 out.append({'modulus':m,'status':'PASS','wrong_translation_rejected':True})
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
