"""Post-freeze full quaternionic numerical tests, no project proof input.
Exposure: initial freeze clean; later search snippets logged separately.
Generated exterior matrices are evaluated directly, without assumed HR.
"""
from itertools import combinations
from pathlib import Path
from functools import lru_cache
import math,json
import numpy as np
from scipy.linalg import null_space
rng=np.random.default_rng(202612052)

class Exterior:
 def __init__(self,d):
  self.d=d;self.N=2*d;self.full=(1<<self.N)-1
  self.masks={r:np.array([sum(1<<i for i in I)for I in combinations(range(self.N),r)],dtype=np.int64)for r in range(self.N+1)}
  self.ix={r:{int(m):i for i,m in enumerate(ms)}for r,ms in self.masks.items()}
  self.h=np.zeros(len(self.masks[2]),dtype=complex)
  for i in range(d):self.h[self.ix[2][3<<(2*i)]]=1
  self.pair={r:np.array([all(((int(m)>>(2*i))&3)in(0,3)for i in range(d))for m in ms])for r,ms in self.masks.items()}
  self.jdata={}
  for r in range(self.N+1):
   dest=[];sign=[]
   for m in self.masks[r]:
    inds=[i for i in range(self.N)if int(m)&(1<<i)];js=[i^1 for i in inds]
    inv=sum(js[a]>js[b]for a in range(r)for b in range(a+1,r))
    sg=(-1)**(inv+sum(i%2 for i in inds));jm=sum(1<<i for i in js)
    dest.append(self.ix[r][jm]);sign.append(sg)
   self.jdata[r]=(np.array(dest),np.array(sign))
 @staticmethod
 def sign(a,b):
  return (-1)**sum((b&((1<<i)-1)).bit_count()for i in range(a.bit_length())if a&(1<<i))
 @lru_cache(None)
 def muldata(self,r):
  aa=[];bb=[];tt=[];ss=[]
  for a,A in enumerate(self.masks[2]):
   A=int(A)
   for b,B in enumerate(self.masks[r]):
    B=int(B)
    if A&B:continue
    aa.append(a);bb.append(b);tt.append(self.ix[r+2][A|B]);ss.append(self.sign(A,B))
  return tuple(np.array(z)for z in (aa,bb,tt,ss))
 def mul2(self,A,B,r):
  aa,bb,tt,ss=self.muldata(r);out=np.zeros(len(self.masks[r+2]),dtype=complex)
  np.add.at(out,tt,A[aa]*B[bb]*ss);return out
 def random_real2(self):
  B=rng.normal(size=len(self.h))+1j*rng.normal(size=len(self.h))
  dest,sign=self.jdata[2];JB=np.zeros_like(B);JB[dest]=sign*B.conj()
  return (B+JB)/2
 def polyshift(self,Theta,s,v):
  n=self.d-s;T=Theta.copy();pol=[]
  for z in range(n+1):
   val=math.factorial(n)/math.factorial(z)*T[self.pair[2*(s+z)]].sum()
   if abs(val.imag)>1e-7*max(1,abs(val.real)):raise ValueError(('nonreal',val))
   pol.append(val.real)
   if z<n:T=self.mul2(v,T,2*(s+z))
  return np.array(pol)
 def sample(self,Theta,s,boundary=False):
  for _ in range(10):
   v=self.random_real2();pol=self.polyshift(Theta,s,v);roots=np.roots(pol)
   if max(abs(roots.imag),default=0)>1e-4:continue
   eps=0 if boundary else 10**rng.uniform(-3,.5)
   v=v+(max(roots.real,default=0)+eps)*self.h
   v/=np.linalg.norm(v)/np.sqrt(self.d)
   return v
  raise ValueError('root sample failed')
 @lru_cache(None)
 def qdata(self,k):
  n=len(self.masks[k]);ci=np.zeros((n,n),dtype=int);sg=np.zeros((n,n),dtype=int)
  dest,js=self.jdata[k];deg=self.N-2*k
  for a,A in enumerate(self.masks[k]):
   A=int(A)
   for b in range(n):
    B=int(self.masks[k][dest[b]])
    if A&B:continue
    U=A|B;K=self.full^U
    ci[a,b]=self.ix[deg][K]
    sg[a,b]=(-1)**(k*(k-1)//2)*js[b]*self.sign(A,B)*self.sign(K,U)
  return ci,sg
 def gram(self,Theta,k):
  ci,sg=self.qdata(k);Q=Theta[ci]*sg
  if np.linalg.norm(Q-Q.conj().T)>1e-7*max(1,np.linalg.norm(Q)):raise ValueError('not Hermitian')
  return Q.T
 def multmat(self,v,k):
  aa,bb,tt,ss=self.muldata(k-2)
  L=np.zeros((len(self.masks[k]),len(self.masks[k-2])),dtype=complex)
  np.add.at(L,(tt,bb),v[aa]*ss)
  return L
 def test(self,Theta,lam,k):
  H=self.gram(Theta,k);L=self.multmat(lam,k)
  Z=null_space(L.conj().T@H,rcond=1e-10)
  vals=np.linalg.eigvalsh(Z.conj().T@H@Z);he=np.linalg.eigvalsh(H)
  return vals,he,Z,L,H

results=[]
for d,s,count,bound in [(5,2,100,False),(6,3,200,False),(6,2,40,False),(5,2,50,True),(6,3,50,True)]:
 E=Exterior(d);n=d-s;worst=1e100;winner=None
 for it in range(count):
  theta=E.h.copy();factors=[theta.copy()]
  for a in range(1,s):
   v=E.sample(theta,a,boundary=bound and a==s-1);factors.append(v.copy());theta=E.mul2(v,theta,2*a)
  lam=E.sample(theta,s)
  eig,he,Z,L,H=E.test(theta,lam,n)
  scale=max(abs(he));tol=1e-8*scale
  # In boundary cases, quotient by the radical: retain zero primitive eigenvalues as radical.
  nonzero=eig[abs(eig)>tol]
  val=float(nonzero[0]/scale) if len(nonzero)else 0
  if val<worst:worst=val;winner={'factors':[[[float(c.real),float(c.imag)]for c in f]for f in factors],'lambda':[[float(c.real),float(c.imag)]for c in lam],'ambient_inertia':[int(sum(he>tol)),int(sum(he<-tol)),int(sum(abs(he)<=tol))],'primitive_inertia':[int(sum(eig>tol)),int(sum(eig<-tol)),int(sum(abs(eig)<=tol))]}
  if val < -1e-7:
   print('COUNTEREXAMPLE_CANDIDATE',d,s,bound,it,val,flush=True);break
 item={'d':d,'s':s,'n':n,'last_prefix_on_numerical_boundary':bound,'samples':it+1,'minimum_normalized_nonzero':worst,'worst_data':winner}
 results.append(item);print(json.dumps({k:v for k,v in item.items()if k!='worst_data'}),flush=True)
 Path('/workspace/scratch/5bf771930fc0/TOME_II_B/records/ch04_s2_postfreeze_full_quaternionic_search_2026-12-05.json').write_text(json.dumps(results,indent=2)+'\n')
