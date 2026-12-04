"""Independent root reconstruction of finite coset gradings; no writer/source solver imported."""
from pathlib import Path
from itertools import permutations
from math import lcm
import hashlib,json

records=[]
def record(name,**data):records.append(dict(name=name,pass_check=True,**data))
class Group:
 def __init__(self,name,elts,op,e):
  self.name=name;self.elts=list(elts);self.N=len(elts);idx={x:i for i,x in enumerate(self.elts)};self.e=idx[e]
  self.M=[[idx[op(a,b)] for b in self.elts] for a in self.elts]
  self.inv=[next(j for j in range(self.N) if self.M[i][j]==self.e and self.M[j][i]==self.e) for i in range(self.N)]
  self.full=(1<<self.N)-1;self.conv_cache={};self.trans_cache={}
 def power(self,a,n):
  r=self.e
  for _ in range(n):r=self.M[r][a]
  return r
 def elems(self,mask):return [i for i in range(self.N) if mask>>i&1]
 def trans(self,t,mask):
  key=t,mask
  if key not in self.trans_cache:self.trans_cache[key]=sum(1<<self.M[t][i] for i in self.elems(mask))
  return self.trans_cache[key]
 def inverse_set(self,mask):return sum(1<<self.inv[i] for i in self.elems(mask))
 def subgroup(self,gens):
  H={self.e};todo=[self.e]
  while todo:
   x=todo.pop()
   for a in gens:
    y=self.M[x][a]
    if y not in H:H.add(y);todo.append(y)
  return sum(1<<i for i in H)
 def subgroups(self):
  found={1<<self.e};todo=list(found)
  while todo:
   H=todo.pop();old=self.elems(H)
   for g in range(self.N):
    if H>>g&1:continue
    K=self.subgroup(old+[g])
    if K not in found:found.add(K);todo.append(K)
  return sorted(found,key=lambda H:(H.bit_count(),H))
 def normalizes(self,g,H):return sum(1<<self.M[self.M[g][h]][self.inv[g]] for h in self.elems(H))==H
 def conv(self,A,B):
  key=A,B
  if key not in self.conv_cache:
   out=[0]*self.N
   for a in self.elems(A):
    for b in self.elems(B):out[self.M[a][b]]+=1
   self.conv_cache[key]=tuple(out)
  return self.conv_cache[key]
 def multiply_indicator(self,vector,B):
  out=[0]*self.N;bs=self.elems(B)
  for i,val in enumerate(vector):
   if val:
    for j in bs:out[self.M[i][j]]+=val
  return tuple(out)

def chain(sets):
 s=sorted(set(sets),key=int.bit_count)
 return all(a&b==a for a,b in zip(s,s[1:]))
def levels(vector):return {sum(1<<i for i,x in enumerate(vector) if x>=v) for v in set(vector) if v>0}
def in_cone(vector,sets):
 if not levels(vector)<=set(sets):return False
 rebuilt=[0]*len(vector);previous=0
 for val in sorted(set(vector)):
  if val<=0:continue
  for i,x in enumerate(vector):
   if x>=val:rebuilt[i]+=val-previous
  previous=val
 return tuple(rebuilt)==tuple(vector)

groups=[]
for n in range(2,11):groups.append(Group('C'+str(n),range(n),lambda a,b,n=n:(a+b)%n,0))
groups.append(Group('D8',[(a,b) for a in range(4) for b in range(2)],lambda x,y:((x[0]+(-1)**x[1]*y[0])%4,(x[1]+y[1])%2),(0,0)))
for n in [3,4]:
 ps=list(permutations(range(n)));groups.append(Group('S'+str(n),ps,lambda a,b:tuple(a[b[i]] for i in range(len(a))),tuple(range(n))))
groups.append(Group('C7_semidirect_C3',[(a,b) for a in range(7) for b in range(3)],lambda x,y:((x[0]+pow(2,x[1],7)*y[0])%7,(x[1]+y[1])%3),(0,0)))
totals=dict(cosets=0,label_models=0,power_vectors=0,accepted_gradings=0,generator_products=0,alignment_pairs=0,lift_tests=0,generator_reflections=0,index_two=0,trivial_label=0,no_lift=0)
cache={}
for G in groups:
 local={k:0 for k in totals};subgroups=G.subgroups()
 for H in subgroups:
  if H==G.full:continue
  s=H.bit_count();normal=[v for v in range(G.N) if G.normalizes(v,H)]
  coset_reps={}
  for v in normal:coset_reps.setdefault(G.trans(v,H),v)
  for U,v in coset_reps.items():
   local['cosets']+=1;F=G.full^U
   d=next(k for k in range(1,G.N+1) if G.trans(G.power(v,k),H)==H)
   periods={r:lcm(2,d,r) for r in range(1,13)};maxn=max(periods.values())
   top={};vec=tuple(1 if F>>i&1 else 0 for i in range(G.N))
   for n in range(1,maxn+1):
    if n>1:vec=G.multiply_indicator(vec,F)
    Un=G.trans(G.power(v,n),H);num=(G.N-s)**n-(-s)**n
    assert num%G.N==0;an=num//G.N
    expected=tuple(an+((-1)**n*s**(n-1) if Un>>i&1 else 0) for i in range(G.N))
    assert vec==expected and sum(vec)==(G.N-s)**n
    high=sum(1<<i for i,x in enumerate(vec) if x==max(vec))
    assert high==(Un if n%2==0 else G.full^Un) and high not in [0,G.full]
    top[n]=high;local['power_vectors']+=1
   for r,period in periods.items():
    local['label_models']+=1
    parity=(G.trans(G.power(v,r),H)==H) if r%2==0 else (G.trans(G.power(v,2*r),H)==H and G.trans(G.power(v,r),H)!=H)
    forced=[[] for _ in range(r)]
    for n in range(1,period+1):forced[n%r].append(top[n])
    assert all(chain(sets) for sets in forced)==parity
    actual_lifts=[h for h in range(G.N) if G.power(h,r)==G.e and G.trans(h,G.inverse_set(F))==F]
    q2=G.trans(G.power(v,2),H)
    expected_lifts=[h for h in G.elems(q2) if G.power(h,r)==G.e]
    assert actual_lifts==expected_lifts
    local['lift_tests']+=G.N
    if not parity:continue
    local['accepted_gradings']+=1;local['index_two']+=G.N==2*s;local['trivial_label']+=r==1;local['no_lift']+=not actual_lifts
    fam=[]
    for j in range(r):
     if r%2==0:
      C=G.trans(G.power(v,j),H);fam.append(tuple(sorted({C if j%2==0 else G.full^C,G.full})))
     else:
      E=G.trans(G.power(v,(r+1)*j),H);O=G.trans(G.power(v,(r+1)*j+r),H)
      fam.append(tuple(sorted({E,G.full^O,G.full})))
     assert chain(fam[-1])
    assert in_cone(tuple(1 if F>>i&1 else 0 for i in range(G.N)),fam[1%r])
    outside=next(x for x in range(G.N) if not H>>x&1)
    for i in range(r):
     for j in range(r):
      for A in fam[i]:
       for B in fam[j]:
        assert in_cone(G.conv(A,B),fam[(i+j)%r]);local['generator_products']+=1
      if r%2:
       tr=G.power(v,((r+1)*(i-j))%(2*d))
      elif (i-j)%2==0:tr=G.power(v,(i-j)%d)
      else:tr=G.M[G.M[G.power(v,i)][outside]][G.inv[G.power(v,j)]]
      assert chain(list(fam[i])+[G.trans(tr,A) for A in fam[j]]);local['alignment_pairs']+=1
    for h in actual_lifts:
     for j in range(r):
      for A in fam[j]:
       assert G.trans(G.power(h,j),G.inverse_set(A))==A;local['generator_reflections']+=1
    cache[(G.name,H,U,r)]=(fam,actual_lifts)
 for k in totals:totals[k]+=local[k]
 record(G.name,order=G.N,subgroups=len(subgroups),**local)
 print(G.name,local['label_models'],local['accepted_gradings'],flush=True)
# Source's lift obstruction, rebuilt from the group table, not copied vectors.
G=next(g for g in groups if g.name=='C9');H=sum(1<<i for i in [0,3,6]);U=G.trans(1,H);fam,lifts=cache[('C9',H,U,6)]
assert lifts==[] and [G.power(h,6) for h in [2,5,8]]==[3,3,3]
record('C9_C6 quotient without a lift',families=[[G.elts[i] for i in G.elems(min(f,key=int.bit_count))] for f in fam],candidate_sixth_powers=[3,3,3])
G=next(g for g in groups if g.name=='C3');H=1;U=G.trans(1,H);fam,lifts=cache[('C3',H,U,6)]
assert lifts==[2] and {A.bit_count() for sets in fam for A in sets}=={1,2,3}
assert [j for j in range(6) if G.power(2,j)==0]==[0,3]
for v in range(3):
 F=G.full^(1<<v);x=tuple(1 if F>>i&1 else 0 for i in range(3))
 for n in range(2,7):
  x=G.multiply_indicator(x,F)
  if n==3:assert x==(2,3,3)
  if n==6:assert x==(22,21,21)
record('C3 all missing points and complete kernel-two construction',missing_points=3,cube=[2,3,3],sixth=[22,21,21],kernel=[0,3])
G=next(g for g in groups if g.name=='S4');idx={x:i for i,x in enumerate(G.elts)};k=idx[(1,0,2,3)];v=idx[(0,1,3,2)];H=G.subgroup([k]);fam,lifts=cache[('S4',H,G.trans(v,H),1)]
assert len(fam[0])==3 and {A.bit_count() for A in fam[0]}=={2,22,24} and lifts==[G.e]
assert any(not G.normalizes(g,H) for g in range(G.N))
record('S4 nonnormal subgroup one-label core',cardinalities=[2,22,24],lift='identity')
G=next(g for g in groups if g.name=='S3');idx={x:i for i,x in enumerate(G.elts)};k=idx[(1,0,2)];v=idx[(1,2,0)];H=G.subgroup([k]);U=G.trans(v,H);U2=G.trans(G.power(v,2),H)
assert not G.normalizes(v,H)
wrong=tuple(H.bit_count() if U2>>i&1 else 0 for i in range(G.N))
assert G.conv(U,U)!=wrong
record('normalizer hypothesis is used by the product formula',actual=list(G.conv(U,U)),inapplicable_formula=list(wrong))
out={'status':'PASS','reviewer':'root, independent of writer','source_sha256':hashlib.sha256(Path('book/chapters/064_coset_gradings_and_torsion_lifts.tex').read_bytes()).hexdigest(),'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'scope':'All subgroups and normalizer cosets in13explicit groups; label orders1--12; direct convolution powers through a complete parity/coset/label period; every positive generator product, explicit alignment and every actual reflection lift. Finite reconstruction supplements the written proof.','totals':totals,'records':records}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'status':'PASS','records':len(records),'totals':totals}),flush=True)
