"""Independent exact checks for 067; no writer/source-program imports.
Finite checks supplement the separately read unbounded proofs.
"""
from collections import Counter
from itertools import product
from pathlib import Path
import hashlib, json
ROOT=Path(__file__).resolve().parents[2]
CH=ROOT/'book/chapters/067_intervals_and_prime_cycles.tex'
R=[]
def record(name,scope,count,**details):
 R.append(dict(name=name,scope=scope,cases=count,status='PASS',**details))
def conv(a,b):
 n=len(a); out=[0]*n
 for i,x in enumerate(a):
  if x:
   for j,y in enumerate(b): out[(i+j)%n]+=x*y
 return tuple(out)
def iconv(a,b):
 out=Counter()
 for i,x in a.items():
  for j,y in b.items(): out[i+j]+=x*y
 return out
def ind(s,n): return tuple(int(i in s) for i in range(n))
def tops(a,size=None):
 v=sorted(a,reverse=True)
 if size is not None: v += [0]*(size-len(v))
 out=[0]
 for x in v: out.append(out[-1]+x)
 return out
def weak(a,b):
 n=max(len(a),len(b))
 return all(x<=y for x,y in zip(tops(a,n),tops(b,n)))
def major(a,b): return sum(a)==sum(b) and weak(a,b)
def interval(a,k,n=None):
 assert (k-a+1)%2==0
 lo=(k-a+1)//2
 return frozenset(range(lo,lo+a)) if n is None else frozenset(x%n for x in range(lo,lo+a))
def fam(n,k): return [interval(a,k,n) for a in range(1,n) if (k-a+1)%2==0]+[frozenset(range(n))]
def order(p): return [0]+[z%p for i in range(1,(p+1)//2) for z in (i,-i)]
def arr(v,sign=1):
 out=[0]*len(v)
 for i,x in zip(order(len(v)),sorted(v,reverse=True)): out[sign*i%len(v)]=x
 return tuple(out)
def split(v):
 ii=sorted(range(len(v)),key=lambda i:(-v[i],i)); a=[v[i] for i in ii]+[0]
 odd,even=[0]*len(v),[0]*len(v)
 for r in range(1,len(v)+1):
  t=odd if r%2 else even
  for i in ii[:r]: t[i]+=a[r-1]-a[r]
 return tuple(odd),tuple(even)
def target2(f,g):
 t,s=split(g)
 return tuple(x+y for x,y in zip(conv(arr(f),arr(t)),conv(arr(f,-1),arr(s))))
def mono(v,sign=1):
 seq=[v[sign*i%len(v)] for i in order(len(v))]
 return all(a>=b for a,b in zip(seq,seq[1:]))

count=0
for a,b,u,v in product(range(1,13),range(1,13),range(-4,5),range(-4,5)):
 raw=Counter(x+y for x in range(u,u+a) for y in range(v,v+b)); levels=Counter()
 for r in range(1,min(a,b)+1):
  S=range(u+v+r-1,u+v+a+b-r)
  assert len(S)==a+b-2*r+1 and S.start+S.stop-1==(2*u+a-1)+(2*v+b-1)
  levels.update(S)
 assert raw==levels and sum(raw.values())==a*b
 for z in range(u+v-1,u+v+a+b):
  t=z-u-v
  assert raw[z]==max(0,min(t+1,a,b,a+b-1-t))
 count+=1
record('integer level decomposition','all lengths 1..12 and starts -4..4; direct ordered-pair counts',count)

branches=Counter(); alignment=translations=representatives=0
for n in range(2,15):
 fs={k:fam(n,k) for k in range(2*n)}
 for k in range(2*n):
  for S in fs[k]:
   assert frozenset((k-x)%n for x in S)==S
   if len(S)<n: assert interval(len(S),k+2*n,n)==S
   representatives+=1
   for t in range(n):
    assert frozenset((x+t)%n for x in S) in fs[(k+2*t)%(2*n)]
    translations+=1
  for l in range(2*n):
   t=((k+(l-k)%2-l)//2)%n
   shifted=[frozenset((x+t)%n for x in S) for S in fs[l]]
   assert all(A<=B or B<=A for A in fs[k] for B in shifted)
   alignment+=1
   for A,B in product(fs[k],fs[l]):
    a,b=len(A),len(B); w=conv(ind(A,n),ind(B,n))
    if a==n or b==n:
     assert len(set(w))==1
     branch='full factor'
    elif a+b-1<=n: branch='short or full-boundary'
    else:
     branch='wrapped proper factors'; Ac=set(range(n))-A; Bc=set(range(n))-B
     assert frozenset(Ac)==interval(n-a,k+n,n) and frozenset(Bc)==interval(n-b,l+n,n)
     wc=conv(ind(Ac,n),ind(Bc,n))
     assert all(x==a+b-n+y for x,y in zip(w,wc))
    for h in range(1,max(w)+1):
     assert frozenset(i for i,x in enumerate(w) if x>=h) in fs[(k+l)%(2*n)]
    branches[branch]+=1
record('cyclic products and all wrap branches','every labelled generator pair in C_N, 2<=N<=14',sum(branches.values()),branches=dict(branches))
record('alignment and translations','all pairs of labels, all translations and generators, C2..C14',alignment,translations=translations,representative_checks=representatives)
for n in range(2,31):
 kernel=[k for k in range(2*n) if k%n==0]; image=[2*t%(2*n) for t in range(n) if 2*t%n==0]
 assert kernel==[0,n] and (set(kernel)==set(image))==(n%2==0)
 if n%2: assert sorted((2*s+n*e)%(2*n) for s in range(n) for e in range(2))==list(range(2*n))
assert interval(1,0,6)=={0} and interval(1,6,6)=={3}
assert [len(S)%2 for S in fam(7,0)[:-1]]==[1,1,1]
assert [len(S)%2 for S in fam(7,7)[:-1]]==[0,0,0]
record('kernel exactness and odd-cycle label isomorphism','C2..C30 and the displayed C6/C7 distinctions',29)
count=0
for n in range(3,18,2):
 E,F=fam(n,0),fam(n,n)
 for X,Y,Z in [(E,E,E),(F,F,E),(E,F,F)]:
  for A,B in product(X,Y):
   w=conv(ind(A,n),ind(B,n))
   assert all(frozenset(i for i,x in enumerate(w) if x>=h) in Z for h in range(1,max(w)+1))
   count+=1
record('three odd-cycle parity products','all E/F generators including full group, odd N=3..17',count)

pairs=clips=0
for p in [2,3,5,7]:
 sets=[frozenset(i for i in range(p) if mask>>i&1) for mask in range(1,1<<p)]
 for A,B in product(sets,sets):
  raw=conv(ind(A,p),ind(B,p)); target=conv(ind(range(len(A)),p),ind(range(len(B)),p))
  assert major(raw,target)
  for r in range(min(len(A),len(B))+1):
   assert sum(min(r,x) for x in raw)>=r*min(len(A)+len(B)-r,p)
   clips+=1
  pairs+=1
record('prime indicator and Pollard comparisons','all nonempty subset pairs in C2,C3,C5,C7',pairs,clipping_thresholds=clips)
triples=0
for p in [3,5]:
 vs=[tuple((mask>>i)&1 for i in range(p)) for mask in range(1,1<<p)]
 for a,b,c in product(vs,repeat=3):
  raw=conv(conv(a,b),c)
  tar=conv(conv(ind(range(sum(a)),p),ind(range(sum(b)),p)),ind(range(sum(c)),p))
  assert major(raw,tar); triples+=1
record('prime three-factor indicator theorem','all nonempty triples on C3 and C5',triples)
signed=0
for p in [3,5,7]:
 for q in range(1,5 if p<7 else 4):
  for lengths in product(range(1,p+1),repeat=q):
   choices=[[0] if a%2 else [-1,1] for a in lengths]
   for signs in product(*choices):
    if abs(sum(signs))>1: continue
    w=(1,)+(0,)*(p-1)
    for a,d in zip(lengths,signs): w=conv(w,ind(interval(a,d,p),p))
    if sum(signs)>=0: assert mono(w)
    if sum(signs)<=0: assert mono(w,-1)
    signed+=1
record('Lev alternating output orders','all cardinality/sign choices through four factors on C3,C5 and three on C7',signed)
duals=0
for length in range(1,6):
 for v in product(range(4),repeat=length):
  M,S=tops(v),sum(v)
  for k in range(length+1):
   assert min(k*t+2*S-sum(min(2*x,t) for x in v) for t in range(7))==2*M[k]
  for t in range(7):
   assert 2*S-sum(min(2*x,t) for x in v)==max(2*M[k]-k*t for k in range(length+1))
  duals+=1
record('clipped-sum dual identities','all vectors of lengths 1..5 over 0..3, including half-integer caps and k=0',duals)

decompositions=0
for p in [3,5]:
 for f in product(range(4),repeat=p):
  t,s=split(f); tv,sv=sorted(t,reverse=True),sorted(s,reverse=True)
  assert tuple(a+b for a,b in zip(t,s))==f
  assert all(tv[i]==tv[i+1] for i in range(1,p-1,2))
  assert all(sv[i]==sv[i+1] for i in range(0,p-1,2)) and sv[-1]==0
  ii=sorted(range(p),key=lambda i:(-f[i],i))
  assert [t[i] for i in ii]==tv and [s[i] for i in ii]==sv
  tr,sr=[0]*p,[0]*p
  for j in range(p-1,-1,-1):
   if j%2==0:
    sr[j]=sr[j+1] if j+1<p else 0; tr[j]=f[ii[j]]-sr[j]
   else: tr[j]=tr[j+1]; sr[j]=f[ii[j]]-tr[j]
  assert tr==tv and sr==sv
  decompositions+=1
record('parity decomposition and fixed-order uniqueness','all value lists over 0..3 on C3,C5; independent backward recovery',decompositions)
pairs=0
for p in [3,5]:
 functions=list(product(range(3),repeat=p))
 for f,g in product(functions,repeat=2):
  tar=target2(f,g)
  assert mono(tar) and major(conv(f,g),tar)
  pairs+=1
record('MWW two-input weighted target','all functions with values 0,1,2 on C3,C5',pairs)
triples=0; functions=list(product(range(3),repeat=3)); pieces={f:split(f) for f in functions}
for fs in product(functions,repeat=3):
 tar=[0]*3
 for parity in product(range(2),repeat=3):
  positives=(sum(parity)+1)//2; seen=0; w=(1,0,0)
  for f,e in zip(fs,parity):
   sign=1
   if e: sign=1 if seen<positives else -1; seen+=1
   w=conv(w,arr(pieces[f][e],sign))
  assert mono(w)
  tar=[a+b for a,b in zip(tar,w)]
 assert major(conv(conv(fs[0],fs[1]),fs[2]),tar)
 triples+=1
record('MWW simultaneous parity choice','all triples of 0,1,2-valued functions on C3, all eight summands',triples)
weak_pairs=0; competitors=list(product(range(5),repeat=3))
for a,b,c,d in product(range(3),repeat=4):
 f=(a+b,b,b); g=(c+d,c+d,d); tar=conv(f,g)
 left=[v for v in competitors if weak(v,f)]; right=[v for v in competitors if weak(v,g)]
 for u,v in product(left,right):
  assert weak(conv(u,v),tar); weak_pairs+=1
record('weak competitors in labelled interval cones','C3: odd/even-chain coefficients 0..2; competitors with entries 0..4',weak_pairs)
integer_pairs=0
sets=[frozenset(i-3 for i in range(7) if mask>>i&1) for mask in range(1,128)]
for A,B in product(sets,repeat=2):
 raw=Counter(x+y for x in A for y in B); tar=Counter(x+y for x in range(len(A)) for y in range(len(B)))
 assert major(tuple(raw.values()),tuple(tar.values()))
 am,bm=min(A),min(B); embedded=conv(ind({x-am for x in A},17),ind({x-bm for x in B},17))
 assert sorted(embedded,reverse=True)==sorted(list(raw.values())+[0]*(17-len(raw)),reverse=True)
 integer_pairs+=1
record('integer embedding without wrap','all nonempty subsets of [-3,3] in both factors, prime 17',integer_pairs)
weights=[v for v in product(range(1,4),repeat=3) if v[1]**2>=v[0]*v[2]]
supports=[(-4,0,3),(-2,1,8),(0,3,7),(0,1,2)]; gap_pairs=0
for a,b,A,B in product(weights,weights,supports,supports):
 raw=iconv(dict(zip(A,a)),dict(zip(B,b))); tar=iconv(dict(enumerate(a)),dict(enumerate(b)))
 assert major(tuple(raw.values()),tuple(tar.values())); gap_pairs+=1
record('ordered log-concave gap removal','all length-three positive log-concave weights in 1..3 on four distinct supports',gap_pairs)
posets=0; points=list(product(range(3),range(2)))
for a,b in product(weights,product(range(1,4),repeat=2)):
 rank=[0]*4
 for i,j in points: rank[i+j]+=a[i]*b[j]
 for mask in range(64):
  S=[v for k,v in enumerate(points) if mask>>k&1]; longest={}
  for v in sorted(S,key=sum):
   longest[v]=1+max([longest[u] for u in longest if u[0]<=v[0] and u[1]<=v[1]] or [0])
  h=max(longest.values(),default=0); weight=sum(a[i]*b[j] for i,j in S)
  assert weight<=tops(rank)[min(h,4)]; posets+=1
record('weighted strong-Sperner grid','all 64 subfamilies of each 3x2 grid; longest chains determine required antichains',posets)
composites=0
for n in range(4,201):
 ds=[d for d in range(2,n) if n%d==0]
 if not ds: continue
 d=ds[0]; assert n>=d*d and 3*d-3<n
 I=ind(range(d),n); H=ind({j*(n//d) for j in range(d)},n); ii,hh=conv(I,I),conv(H,H)
 assert tops(hh)[2]-tops(ii)[2]==1
 assert max(conv(ii,I))<d*d==max(conv(hh,H)); composites+=1
record('least-prime composite obstruction','every composite order 4..200; M2 gap and cube peak',composites)
examples={}
raw=Counter(x+y for x in range(4) for y in range(-1,2))
assert [raw[i] for i in range(-1,5)]==[1,2,3,3,2,1]
examples['integer_4_by_3']=[raw[i] for i in range(-1,5)]
wrap=conv(ind(range(5),7),ind(range(4),7)); assert wrap==(2,2,3,4,4,3,2)
examples['C7_wrapped']=wrap
E=[ind(interval(2*i+1,0,7),7) for i in range(4)]; F=[ind(interval(2*i+2,7,7),7) for i in range(3)]
assert conv(E[1],E[1])==tuple(sum(t) for t in zip(E[2],E[1],E[0]))
assert conv(F[0],F[0])==tuple(a+b for a,b in zip(E[1],E[0]))
assert conv(E[1],F[0])==tuple(a+b for a,b in zip(F[1],F[0]))
lev=conv(ind({0,2},7),ind({1,2,6},7)); lt=conv(ind({0,1},7),ind({6,0,1},7))
assert sorted(lev,reverse=True)==[2,1,1,1,1,0,0] and sorted(lt,reverse=True)==[2,2,1,1,0,0,0]
f=(6,1,4,0,3)
assert conv(f,f)==(42,36,49,17,52) and target2(f,f)==(62,52,25,17,40)
assert tops(conv(f,f))[1:]==[52,101,143,179,196] and tops(target2(f,f))[1:]==[62,114,154,179,196]
assert sorted(conv(f,f),reverse=True)[2]>sorted(target2(f,f),reverse=True)[2]
examples['MWW_C5']={'input':f,'original':conv(f,f),'target':target2(f,f)}
sp=iconv({0:1,3:2,7:1},{0:1,5:1}); sq=iconv({0:1,1:2,2:1},{0:1,1:1})
assert sorted(sp.values(),reverse=True)==[2,2,1,1,1,1] and sorted(sq.values(),reverse=True)==[3,3,1,1]
I=ind(range(3),9); H=ind({0,3,6},9)
assert sorted(conv(I,I),reverse=True)[:5]==[3,2,2,1,1]
assert conv(conv(I,I),I)==(1,3,6,7,6,3,1,0,0)
assert sorted(conv(conv(H,H),H),reverse=True)[:3]==[9,9,9]
record('all displayed numerical applications','integer, wrapped C7, three parity identities, Lev, weighted C5, Sperner and C9',10,examples=examples)
out={'auditor':'root; separate instance from quadratic_writer','chapter_sha256':hashlib.sha256(CH.read_bytes()).hexdigest(),'status':'PASS','records':R,'record_count':len(R),'independence':'Written directly from the chapter statements and original mathematics; no writer certificate imported or executed.','limits':'Finite exact checks supplement manual unbounded proofs. Pollard and the normal weighted-poset product theorem remain explicitly cited classical inputs.'}
dest=ROOT/'book/checks/067_root_computations.json'; dest.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'status':'PASS','records':len(R),'cases':{r['name']:r['cases'] for r in R}},indent=2))
