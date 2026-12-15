"""Direct reruns of D03 events 300, 367, 371, 392 and 398. Run in the restored workspace."""
from c2_31 import *
from itertools import product, combinations
import sympy as sp
out=B/'records/C2_LATE'
sys.path.insert(0,str(B/'records/C2_BLIND33'))
from witness import objects, ends,build, chain, then
def affine(q,k,wrong=0):
 u=min(q[1:k+1]);r=list(q);r[0]+=(k-wrong)*u
 for i in range(1,k+1):r[i]-=u
 return tuple(r)
record={}
for k in 2,3:
 n=fixed=fail=0
 for a in range(15):
  for b in range(15-a):
   for c in range(15-a-b):
    q=(a,b,c,14-a-b-c);d=affine(q,k)
    assert sum(d)==14 and min(d)>=0 and min(d[1:k+1])==0
    if min(q[1:k+1])==0:
     assert q==d
     fixed+=1
    n+=1;fail+=sum(affine(q,k,1))!=14
 record['faces'+str(k)]=dict(n=n,fixed=fixed,wrong_control=fail)
assert n==680 and sum(v['wrong_control']for v in record.values())==819
spaces=build()
triples=sum(chain(f,g) and chain(g,h) for f,g,h in product(ends,repeat=3));assert triples==71
nonids=sorted(set(ends)-set(objects))
count=[0,0,0,0];exceptions=[]
for bits in product((0,1),repeat=len(nonids)):
 M=set(objects)|{x for x,q in zip(nonids,bits) if q};count[0]+=1
 if any(chain(x,y)and sum(k in M for k in (x,y,then(x,y)))==2 for x,y in product(ends,repeat=2)):continue
 count[1]+=1
 b=True;conv=True;bad=[]
 for z,(P,rel,meet)in spaces.items():
  W={(x,y)for (x,y),f in rel.items()if f in M}
  I={a for a in P if all((meet[a,x],meet[a,y]) in W for x,y in W)}
  if any((meet[a,x],meet[a,y])not in W for x,y in W if x in I and y in I for a in P):
   b=False;break
  bad.extend(x for x in P if not any((x,y)in W for y in I))
  R=sorted(set(P)-I)
  for j in range(1,len(R)+1):
   for X in combinations(R,j):
    if any((x in X)!=(y in X)for x,y in W):continue
    if all(t in X for x,y in product(X,repeat=2)for t in P if (x,t)in rel and (t,y)in rel):
     conv=False
 if b:
  count[2]+=1
  if conv:
   count[3]+=1
   if bad:exceptions.append((''.join(sorted(M-set(objects))),bad))
record['markings']=dict(count=count,triples=triples,cospans=sum(len(m)for p,r,m in spaces.values()),failures=exceptions)
print(record)
assert count==[2048,89,19,14]and exceptions==[('fgp',['k'])]
dets=[]
for d in range(1,19):
 mat=sp.zeros(d)
 for i in range(d):mat[(i+1)%d,i]=1
 m=2*mat-sp.eye(d)
 assert m.rank()==d and abs(m.det())==2**d-1
 assert abs(m[:-1,:-1].det())==1
 dets.append(int(m.det()))
record['cycle_signed_determinants']=dets
p=B/'records/C2_33/components'
r0=subprocess.run(['node','verify.js'],cwd=p,text=True,capture_output=True,check=True)
(out/'D03_verify.out').write_text(r0.stdout)
assert r0.stdout.strip()==(p/'verify.out').read_text().strip()
record['matrix_flags']=re.findall(r'^\w+ (\d{6})$',r0.stdout,re.M)
record['modtwo']=re.findall(r'^F2 (K|H|double) H1 (\d+) d2 rank (\d+)',r0.stdout,re.M)
print(record['matrix_flags'],record['modtwo'])
assert record['matrix_flags']=='111111 001100 001100 111100 001110 001100 111100 001100'.split()
assert record['modtwo']==[('K','0','23'),('H','0','73'),('double','1','172')]
(out/'D03_replay.json').write_text(json.dumps(dict(who=who,checked=now,result=record),indent=2))
