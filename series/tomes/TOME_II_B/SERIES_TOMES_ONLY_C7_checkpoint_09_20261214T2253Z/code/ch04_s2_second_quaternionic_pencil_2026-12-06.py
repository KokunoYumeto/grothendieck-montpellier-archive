"""Independent S2 higher-Lefschetz pencil diagnostic; no project imports.

The critical test is d=7, Theta=h*T, k=4.  Full quaternionic directions
are allowed.  Numerical root separation is only a candidate, not an exact
counterexample.  Exact input matrices are retained for certification.
"""
import os
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
os.environ.setdefault('OMP_NUM_THREADS', '1')
import argparse
from fractions import Fraction
from itertools import combinations
from math import sqrt
import json
import time
import numpy as np
import scipy.linalg as la

def wedge_sign(a,b):
    parity=0
    while a:
        bit=a & -a
        parity ^= (b & (bit-1)).bit_count() & 1
        a ^= bit
    return -1 if parity else 1

class ExteriorPencil:
    def __init__(self,d=7,block=False):
        self.d=d
        self.low=(1<<d)-1
        self.full=(1<<(2*d))-1
        self.block=block
        if block:
            pair=[sum(1<<i for i in c) for c in combinations(range(d),2)]
            self.masks=[a | (b<<d) for a in pair for b in pair]
        else:
            self.masks=[sum(1<<i for i in c) for c in combinations(range(2*d),4)]
        self.lookup={m:i for i,m in enumerate(self.masks)}
        self.jperm=[self.lookup[self.jmask(m)] for m in self.masks]
        self.orbits=[]
        seen=set()
        for i,j in enumerate(self.jperm):
            if i in seen:continue
            self.orbits.append((i,j))
            seen.update([i,j])
        self.top_sign=(-1)**(d*(d-1)//2)
        self.expansion_cache={}

    def jmask(self,m):
        return ((m & self.low)<<self.d) | (m>>self.d)

    def complement_entries(self,m):
        if m in self.expansion_cache:return self.expansion_cache[m]
        rem=self.full ^ m
        bits=[i for i in range(2*self.d) if rem>>i&1]
        ans=[]
        for subset in combinations(bits,4):
            x=sum(1<<i for i in subset)
            if self.block and (x & self.low).bit_count()!=2:continue
            z=rem^x
            y=self.jmask(z)
            # j has sign +1 on every canonical exterior-degree-four monomial.
            sign=wedge_sign(m,x)*wedge_sign(m|x,z)*self.top_sign
            ans.append((self.lookup[x],self.lookup[y],sign))
        self.expansion_cache[m]=ans
        return ans

    def form(self,A,B):
        d=self.d
        out={}
        for i in range(d):
            for j in range(d):
                if A[i,j]!=0:out[(1<<i)|(1<<(d+j))]=A[i,j]
        for i,j in combinations(range(d),2):
            if B[i,j]!=0:
                out[(1<<i)|(1<<j)]=B[i,j]
                out[(1<<(d+i))|(1<<(d+j))]=B[i,j].conjugate()
        return out

    def matrix(self,t,A,B):
        d=self.d
        theta={}
        for i,j in combinations(range(d),2):
            m=(1<<i)|(1<<j)|(1<<(d+i))|(1<<(d+j))
            theta[m]=-(t[i]+t[j])
        two=self.form(A,B)
        omega={}
        for a,x in theta.items():
            for b,y in two.items():
                if a&b:continue
                mask=a|b
                omega[mask]=omega.get(mask,0)+wedge_sign(a,b)*x*y
        result=np.zeros((len(self.masks),len(self.masks)),dtype=complex)
        for mask,c in omega.items():
            if c==0:continue
            for i,j,sign in self.complement_entries(mask):result[i,j]+=sign*c
        err=float(np.max(abs(result-result.conj().T)))
        if err>1e-8*max(1.0,float(np.max(abs(result)))):
            raise ArithmeticError(f'Hermitian sign control failed: {err}')
        return result

    def real_form(self,B):
        # Gram transform U^T B conjugate(U); columns of U form a j-real basis.
        n=len(B)
        left=np.empty_like(B)
        k=0
        for i,j in self.orbits:
            if i==j:
                left[k,:]=B[i,:]
                k+=1
            else:
                left[k,:]=(B[i,:]+B[j,:])/sqrt(2)
                left[k+1,:]=1j*(B[i,:]-B[j,:])/sqrt(2)
                k+=2
        out=np.empty_like(B)
        k=0
        for i,j in self.orbits:
            if i==j:
                out[:,k]=left[:,i]
                k+=1
            else:
                out[:,k]=(left[:,i]+left[:,j])/sqrt(2)
                out[:,k+1]=-1j*(left[:,i]-left[:,j])/sqrt(2)
                k+=2
        err=float(np.max(abs(out.imag)))
        if err>1e-8*max(1.0,float(np.max(abs(out.real)))):
            raise ArithmeticError(f'Quaternionic real-structure control failed: {err}')
        return (out.real+out.real.T)/2

def hermitian_matrix(A,B):
    return np.block([[A,-B],[B.conjugate(),A.T]])

def scalar_pencil(t,A,B):
    d=len(t)
    H=hermitian_matrix(A,B)
    vals,vecs=la.eigh(H,check_finite=False)
    if max(abs(vals[0::2]-vals[1::2]))>1e-7*max(1,max(abs(vals))):
        raise ArithmeticError('Quaternionic double-eigenvalue control failed')
    eig=(vals[0::2]+vals[1::2])/2
    weights=np.sum(abs(vecs)**2*np.r_[t,t][:,None],axis=0)
    tau=(weights[0::2]+weights[1::2])/2
    coeff=np.zeros(d-1)
    for i,j in combinations(range(d),2):
        p=np.array([tau[i]+tau[j]])
        for a in range(d):
            if a!=i and a!=j:p=np.polynomial.polynomial.polymul(p,[eig[a],1.0])
        coeff+=p
    roots=np.polynomial.polynomial.polyroots(coeff)
    return coeff,roots

def encode(A):
    return [[[float(x.real),float(x.imag)] for x in row] for row in A]

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--trials',type=int,default=12)
    ap.add_argument('--seed',type=int,default=2026120601)
    ap.add_argument('--block',action='store_true')
    ap.add_argument('--start',type=int,default=0)
    args=ap.parse_args()
    rng=np.random.default_rng(args.seed)
    d=7
    exterior=ExteriorPencil(d,args.block)
    I=np.eye(d,dtype=complex)
    Z=np.zeros((d,d),dtype=complex)
    base=exterior.real_form(exterior.matrix(np.ones(d),I,Z))
    ev=la.eigvalsh(base,check_finite=False)
    base_inertia=[int(sum(ev>1e-8)),int(sum(ev < -1e-8)),int(sum(abs(ev)<=1e-8))]
    expected=([393,48,0] if args.block else [911,90,0])
    assert base_inertia==expected,(base_inertia,expected)
    # Explicit FAILED CONTROL: the same earlier inadmissible singular family,
    # now in dimension 7 with Theta=h^2 and k=4.
    control_A=np.diag([-2.,1,1,1,1,1,1]).astype(complex)
    control=exterior.real_form(exterior.matrix(np.ones(d),control_A,Z))
    cev=la.eigvalsh(control,check_finite=False)
    control_inertia=[int(sum(cev>1e-7)),int(sum(cev < -1e-7)),int(sum(abs(cev)<=1e-7))]
    # In this family h^2*lambda has diagonal triple coefficient
    # 2*(sum of the three lambda entries), so z=-2 gives exact zero blocks.
    assert control_inertia[2]>0,control_inertia
    print(json.dumps({'event':'controls','mode':'complex_22_block' if args.block else 'full_quaternionic',
                      'dimension':len(base),'positive_inertia':base_inertia,
                      'failed_inadmissible_control_inertia':control_inertia}),flush=True)
    for trial in range(args.trials):
        start=time.monotonic()
        label=trial+args.start
        positive=[Fraction(int(x)) for x in rng.integers(1,9,size=d-1)]
        if label%5==1:positive=[Fraction(2**i) for i in range(d-1)]
        if label%5==2:positive=[Fraction(1,2**i) for i in range(d-1)]
        gamma=[Fraction(1,2),Fraction(99,100),Fraction(1),Fraction(0),Fraction(9999,10000)][label%5]
        a=gamma/sum(1/x for x in positive)
        trational=[-a]+positive
        t=np.array([float(x) for x in trational])
        real=rng.integers(-4,5,size=(d,d))
        imag=rng.integers(-4,5,size=(d,d))
        A=((real+real.T)/2+1j*(imag-imag.T)/2).astype(complex)
        realB=rng.integers(-4,5,size=(d,d))
        imagB=rng.integers(-4,5,size=(d,d))
        B=((realB-realB.T)/2+1j*(imagB-imagB.T)/2).astype(complex)
        if args.block:B[:]=0
        Bh=exterior.real_form(exterior.matrix(t,I,Z))
        bx=exterior.real_form(exterior.matrix(t,A,B))
        hvals=la.eigvalsh(Bh,check_finite=False)
        htol=1e-10*max(1,max(abs(hvals)))
        if min(abs(hvals))<htol:
            print(json.dumps({'event':'unresolved_h_rank','trial':label,'T':[str(x) for x in trational],
                              'min_abs_h_eigenvalue':float(min(abs(hvals)))}),flush=True)
            continue
        hinertia=[int(sum(hvals>0)),int(sum(hvals<0)),0]
        scalar_coeff,scalar_roots=scalar_pencil(t,A,B)
        if max(abs(scalar_roots.imag))>1e-7:
            raise ArithmeticError('Scalar hyperbolicity diagnostic failed')
        rP=float(max(scalar_roots.real))
        higher=la.eigvals(-bx,Bh,check_finite=False)
        real_higher=higher.real[abs(higher.imag)<1e-7*np.maximum(1,abs(higher.real))]
        rB=float(max(real_higher)) if len(real_higher) else None
        gap=None if rB is None else rB-rP
        event={'event':'pencil','trial':label,'T':[str(x) for x in trational],
               'gamma':str(gamma),'scalar_roots':scalar_roots.real.tolist(),
               'scalar_coefficients':scalar_coeff.tolist(),'higher_largest_real_root':rB,
               'root_gap':gap,'real_higher_count':len(real_higher),
               'h_inertia':hinertia,'min_abs_h_eigenvalue':float(min(abs(hvals))),
               'A':encode(A),'B':encode(B),'elapsed_seconds':time.monotonic()-start}
        event['candidate_failure']=bool(hinertia!=expected or (gap is not None and gap>1e-6*max(1,abs(rP))))
        print(json.dumps(event),flush=True)
        if event['candidate_failure']:break

if __name__=='__main__':main()
