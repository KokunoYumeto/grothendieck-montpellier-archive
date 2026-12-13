"""Adversarial root-gap optimization for the independent S2 pencil route.

No external or inherited project implementation is imported. Numerical output
cannot by itself certify a counterexample.
"""
import os
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
os.environ.setdefault('OMP_NUM_THREADS','1')
import argparse,json,time,importlib.util
from pathlib import Path
from fractions import Fraction
from itertools import combinations
from math import sqrt
import numpy as np
import scipy.linalg as la

def load_own(name,filename):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(filename))
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    return module
helper=load_own('s2_opt_own_helper','ch04_s2_second_quaternionic_pencil_2026-12-06.py')
general=load_own('s2_opt_own_product','ch04_s2_second_general_prefix_pencil_2026-12-06.py')

class Objective:
    def __init__(self,t):
        self.t=np.array([float(x) for x in t]);self.d=len(t)
        d=self.d
        self.ext=helper.ExteriorPencil(d,False)
        self.I=np.eye(d,dtype=complex);self.Z=np.zeros((d,d),complex)
        self.theta=general.product_forms([self.ext.form(self.I,self.Z),self.ext.form(np.diag(self.t),self.Z)])
        self.Bh=self.ext.real_form(self.ext.matrix(self.t,self.I,self.Z))
        vals=la.eigvalsh(self.Bh,check_finite=False)
        assert [int(sum(vals>1e-8)),int(sum(vals < -1e-8))]==[911,90]
        self.coords=[]
        for i in range(d):self.coords.append(('diag',i,i))
        for i,j in combinations(range(d),2):
            self.coords.extend([('ar',i,j),('ai',i,j),('br',i,j),('bi',i,j)])
        self.forms=[]
        for a in range(len(self.coords)):
            e=np.zeros(len(self.coords));e[a]=1
            A,B=self.matrices(e);self.forms.append(self.ext.form(A,B))

    def matrices(self,p):
        A=np.zeros((self.d,self.d),complex);B=A.copy()
        for x,(kind,i,j) in zip(p,self.coords):
            if kind=='diag':A[i,i]=x
            elif kind=='ar':A[i,j]+=x/sqrt(2);A[j,i]+=x/sqrt(2)
            elif kind=='ai':A[i,j]+=1j*x/sqrt(2);A[j,i]-=1j*x/sqrt(2)
            elif kind=='br':B[i,j]+=x/sqrt(2);B[j,i]-=x/sqrt(2)
            elif kind=='bi':B[i,j]+=1j*x/sqrt(2);B[j,i]-=1j*x/sqrt(2)
        return A,B

    def normalize(self,p):
        p=p.copy();p[:self.d]-=np.mean(p[:self.d]);return p/la.norm(p)

    def evaluate(self,p,vector=False):
        A,B=self.matrices(p)
        bx=self.ext.real_form(self.ext.matrix(self.t,A,B))
        if vector:roots,vecs=la.eig(-bx,self.Bh,check_finite=False)
        else:roots=la.eigvals(-bx,self.Bh,check_finite=False)
        real=np.flatnonzero(abs(roots.imag)<1e-8*np.maximum(1,abs(roots.real)))
        if not len(real):raise ArithmeticError('No real higher root')
        selected=real[np.argmax(roots[real].real)];rB=float(roots[selected].real)
        coeff,scalar=helper.scalar_pencil(self.t,A,B)
        if max(abs(scalar.imag))>1e-7:raise ArithmeticError('Scalar root reality failed')
        rP=float(max(scalar.real));ordered=sorted(roots[real].real,reverse=True)
        result={'f':rB-rP,'rB':rB,'rP':rP,
                'higher_root_separation':float(ordered[0]-ordered[1]) if len(ordered)>1 else None}
        if vector:
            v=vecs[:,selected];v=v*np.exp(-1j*np.angle(v[np.argmax(abs(v))]))
            if max(abs(v.imag))>1e-6:raise ArithmeticError('Real generalized eigenvector failed')
            result['v']=v.real/la.norm(v.real)
        return result

    def exterior_vector(self,v):
        coeff=np.zeros(len(self.ext.masks),complex);k=0
        for i,j in self.ext.orbits:
            if i==j:coeff[i]=v[k];k+=1
            else:
                coeff[i]=(v[k]+1j*v[k+1])/sqrt(2)
                coeff[j]=(v[k]-1j*v[k+1])/sqrt(2);k+=2
        return {m:c for m,c in zip(self.ext.masks,coeff) if abs(c)>1e-14}

    def functional(self,psi):
        out=[]
        for form in self.forms:
            value=0j
            for b,c in form.items():
                a=self.ext.full^b
                value+=psi.get(a,0)*c*helper.wedge_sign(a,b)*self.ext.top_sign
            if abs(value.imag)>1e-7*max(1,abs(value.real)):
                raise ArithmeticError('Real functional check failed')
            out.append(value.real)
        return np.array(out)

    def gradient(self,p,result):
        x=self.exterior_vector(result['v'])
        q=self.functional(general.product_forms([self.theta,x,x]))
        qh=sum(q[:self.d])
        explicit=float(result['v']@self.Bh@result['v'])
        if abs(qh-explicit)>1e-7*max(1,abs(explicit)):
            raise ArithmeticError(f'Exterior eigenvector norm check failed: {qh}, {explicit}')
        if abs(qh)<1e-9:raise ArithmeticError('Small Krein denominator')
        A,B=self.matrices(p);A=A+result['rP']*self.I
        L=self.ext.form(A,B)
        scalar=self.functional(general.product_forms([self.theta,L,L,L,L]))
        sh=sum(scalar[:self.d])
        if abs(sh)<1e-10:raise ArithmeticError('Small scalar root derivative')
        return -q/qh+scalar/sh

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--steps',type=int,default=18)
    parser.add_argument('--seed',type=int,default=2026120603);args=parser.parse_args()
    r=[Fraction(i) for i in range(1,7)]
    gamma=Fraction(9999,10000);t=[-gamma/sum(1/x for x in r)]+r
    objective=Objective(t);rng=np.random.default_rng(args.seed)
    p=objective.normalize(rng.normal(size=len(objective.coords)))
    first=objective.evaluate(p,True);gradient=objective.gradient(p,first)
    direction=rng.normal(size=len(p));direction[:7]-=np.mean(direction[:7]);direction/=la.norm(direction)
    eps=1e-5
    finite=(objective.evaluate(p+eps*direction)['f']-objective.evaluate(p-eps*direction)['f'])/(2*eps)
    analytic=float(gradient@direction)
    check={'event':'gradient_control','T':[str(x) for x in t],'analytic':analytic,'finite_difference':finite,
           'absolute_error':abs(analytic-finite),'initial_root_separation':first['higher_root_separation']}
    print(json.dumps(check),flush=True)
    if first['higher_root_separation']>1e-6 and abs(analytic-finite)>1e-4:
        raise ArithmeticError('Independent directional-gradient control failed')
    step=0.15
    for iteration in range(args.steps):
        started=time.monotonic();result=objective.evaluate(p,True);g=objective.gradient(p,result)
        g[:7]-=np.mean(g[:7]);g-=float(g@p)*p
        norm=float(la.norm(g))
        record={k:v for k,v in result.items() if k!='v'}
        record.update({'event':'optimization','iteration':iteration,'gradient_norm':norm,'step':step,
                       'parameters':p.tolist(),'candidate_failure':result['f']>1e-6})
        if record['candidate_failure'] or norm<1e-7:
            record['elapsed_seconds']=time.monotonic()-started;print(json.dumps(record),flush=True);break
        improved=False
        for attempt in range(4):
            candidate=objective.normalize(p+step*g/norm)
            new=objective.evaluate(candidate)
            if new['f']>result['f']+1e-10:
                p=candidate;step=min(0.3,step*1.1);improved=True;break
            step*=0.5
        record['accepted_step']=improved;record['elapsed_seconds']=time.monotonic()-started
        print(json.dumps(record),flush=True)
        if not improved or step<1e-7:break

if __name__=='__main__':main()
