"""Constrained version of this worker's root-gap optimizer.

Keeps the scalar-boundary form genuinely indefinite, avoiding the rank-four
positive-semidefinite boundary reached by the unconstrained control run.
"""
import os
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
os.environ.setdefault('OMP_NUM_THREADS','1')
import argparse,json,time,importlib.util
from pathlib import Path
from fractions import Fraction
from math import sqrt
import numpy as np
import scipy.linalg as la
spec=importlib.util.spec_from_file_location('s2_own_optimizer',Path(__file__).with_name('ch04_s2_second_pencil_optimize_2026-12-06.py'))
own=importlib.util.module_from_spec(spec);spec.loader.exec_module(own)

class ConstrainedObjective(own.Objective):
    def coordinates_of(self,A,B):
        out=[]
        for kind,i,j in self.coords:
            if kind=='diag':out.append(A[i,i].real)
            elif kind=='ar':out.append(sqrt(2)*A[i,j].real)
            elif kind=='ai':out.append(sqrt(2)*A[i,j].imag)
            elif kind=='br':out.append(sqrt(2)*B[i,j].real)
            elif kind=='bi':out.append(sqrt(2)*B[i,j].imag)
        return np.array(out)

    def boundary_minimum(self,p):
        A,B=self.matrices(p)
        roots=own.helper.scalar_pencil(self.t,A,B)[1]
        rP=float(max(roots.real))
        vals,vecs=la.eigh(own.helper.hermitian_matrix(A,B),check_finite=False)
        v=vecs[:,0];jv=np.r_[-v[self.d:].conjugate(),v[:self.d].conjugate()]
        H=np.outer(v,v.conjugate())+np.outer(jv,jv.conjugate())
        q=self.coordinates_of(H[:self.d,:self.d],-H[:self.d,self.d:])
        return float(vals[0]+rP),q

    def project_indefinite(self,p,delta):
        p=self.normalize(p)
        value,q=self.boundary_minimum(p)
        if value<=-delta:return p
        low=0.;high=.01
        for _ in range(20):
            candidate=self.normalize(p-high*q)
            if self.boundary_minimum(candidate)[0]<=-delta:break
            high*=2
        else:raise ArithmeticError('Could not project to the indefinite constraint')
        for _ in range(28):
            mid=(low+high)/2
            if self.boundary_minimum(self.normalize(p-mid*q))[0]<=-delta:high=mid
            else:low=mid
        return self.normalize(p-high*q)

    def scalar_root_gradient(self,p,rP):
        A,B=self.matrices(p);A=A+rP*self.I
        L=self.ext.form(A,B)
        scalar=self.functional(own.general.product_forms([self.theta,L,L,L,L]))
        return -scalar/sum(scalar[:self.d])

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--steps',type=int,default=18)
    ap.add_argument('--seed',type=int,default=2026120604);ap.add_argument('--negative-margin',type=float,default=.05)
    args=ap.parse_args()
    positive=[Fraction(i) for i in range(1,7)]
    t=[-Fraction(9999,10000)/sum(1/x for x in positive)]+positive
    o=ConstrainedObjective(t);rng=np.random.default_rng(args.seed)
    p=o.project_indefinite(rng.normal(size=len(o.coords)),args.negative_margin)
    print(json.dumps({'event':'constraint','T':[str(x) for x in t],
                      'negative_margin':args.negative_margin,
                      'initial_boundary_minimum':o.boundary_minimum(p)[0],
                      'gradient_control':'same exterior gradient as independently checked unconstrained program'}),flush=True)
    step=.12
    for iteration in range(args.steps):
        started=time.monotonic();result=o.evaluate(p,True);g=o.gradient(p,result)
        g[:o.d]-=np.mean(g[:o.d]);g-=float(g@p)*p
        minimum,q=o.boundary_minimum(p)
        if minimum>-args.negative_margin-1e-4:
            gm=q+o.scalar_root_gradient(p,result['rP'])
            gm[:o.d]-=np.mean(gm[:o.d]);gm-=float(gm@p)*p
            if float(g@gm)>0:g-=float(g@gm)/float(gm@gm)*gm
        norm=float(la.norm(g))
        record={k:v for k,v in result.items() if k!='v'}
        record.update({'event':'constrained_optimization','iteration':iteration,'gradient_norm':norm,
                       'boundary_minimum':minimum,'step':step,'parameters':p.tolist(),
                       'candidate_failure':result['f']>1e-6})
        if minimum>-args.negative_margin+1e-8:raise ArithmeticError('Indefinite constraint not retained')
        if record['candidate_failure'] or norm<1e-7:
            record['elapsed_seconds']=time.monotonic()-started;print(json.dumps(record),flush=True);break
        improved=False
        for attempt in range(4):
            candidate=o.project_indefinite(p+step*g/norm,args.negative_margin)
            new=o.evaluate(candidate)
            if new['f']>result['f']+1e-10:
                p=candidate;step=min(.3,step*1.1);improved=True;break
            step*=.5
        record['accepted_step']=improved;record['elapsed_seconds']=time.monotonic()-started
        print(json.dumps(record),flush=True)
        if not improved or step<1e-7:break

if __name__=='__main__':main()
