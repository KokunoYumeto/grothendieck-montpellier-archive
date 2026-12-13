"""General noncommuting-prefix extension of the independent S2 pencil test.

Imports only this worker's own exterior helper and standard scientific libraries.
Candidate failures require a subsequent exact certificate.
"""
import os
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
os.environ.setdefault('OMP_NUM_THREADS','1')
import argparse
from fractions import Fraction
from itertools import combinations
from math import comb,ceil
import json,time
import numpy as np
import scipy.linalg as la
import importlib.util
from pathlib import Path
helper_path=Path(__file__).with_name('ch04_s2_second_quaternionic_pencil_2026-12-06.py')
spec=importlib.util.spec_from_file_location('s2_own_exterior_helper',helper_path)
helper=importlib.util.module_from_spec(spec)
spec.loader.exec_module(helper)

def product_forms(forms):
    out={0:1.0}
    for form in forms:
        new={}
        for a,x in out.items():
            for b,y in form.items():
                if a&b:continue
                m=a|b
                new[m]=new.get(m,0)+helper.wedge_sign(a,b)*x*y
        out={m:c for m,c in new.items() if abs(c)>1e-14}
    return out

class GeneralExterior(helper.ExteriorPencil):
    def theta(self,prefix):
        return product_forms([self.form(A,B) for A,B in prefix])

    def matrix_from_theta(self,theta,A,B):
        omega=product_forms([theta,self.form(A,B)])
        out=np.zeros((len(self.masks),len(self.masks)),dtype=complex)
        for m,c in omega.items():
            for i,j,sign in self.complement_entries(m):out[i,j]+=sign*c
        err=float(np.max(abs(out-out.conj().T)))
        if err>1e-8*max(1.0,float(np.max(abs(out)))):
            raise ArithmeticError(f'Hermitian sign control failed: {err}')
        return self.real_form(out)

def pfaffian(A,ids=None):
    if ids is None:ids=tuple(range(len(A)))
    if not ids:return 1.0+0j
    first=ids[0]
    total=0j
    for pos in range(1,len(ids)):
        rest=ids[1:pos]+ids[pos+1:]
        total+=(-1)**(pos+1)*A[first,ids[pos]]*pfaffian(A,rest)
    return total

def qframe(H):
    d=len(H)//2
    vals,vecs=la.eigh(H,check_finite=False)
    scale=max(1,max(abs(vals)))
    if max(abs(vals[::2]-vals[1::2]))>1e-7*scale:
        raise ArithmeticError('Quaternionic double-eigenvalue control failed')
    u=vecs[:,::2]
    ju=np.vstack([-u[d:,:].conjugate(),u[:d,:].conjugate()])
    U=np.hstack([u,ju])
    if np.max(abs(U.conj().T@U-np.eye(2*d)))>1e-7:
        raise ArithmeticError('Repeated spectral cluster requires a separate qframe')
    return (vals[::2]+vals[1::2])/2,U

def scalar_general(prefix,A,B):
    d=len(A)
    s=len(prefix)
    eig,U=qframe(helper.hermitian_matrix(A,B))
    transformed=[U.conj().T@helper.hermitian_matrix(P,Q)@U for P,Q in prefix]
    J=np.block([[np.zeros((s,s)),np.eye(s)],[-np.eye(s),np.zeros((s,s))]])
    coeff=np.zeros(d-s+1)
    sign=(-1)**(s*(s-1)//2)
    for subset in combinations(range(d),s):
        ids=list(subset)+[d+i for i in subset]
        small=[H[np.ix_(ids,ids)] for H in transformed]
        mixed=0j
        for mask in range(1,1<<s):
            Hsum=sum((small[a] for a in range(s) if mask>>a&1),np.zeros((2*s,2*s),complex))
            mixed+=(-1)**(s-mask.bit_count())*sign*pfaffian(Hsum@J)
        if abs(mixed.imag)>1e-6*max(1,abs(mixed.real)):
            raise ArithmeticError('Moore mixed-minor reality control failed')
        p=np.array([mixed.real])
        for i in range(d):
            if i not in subset:p=np.polynomial.polynomial.polymul(p,[eig[i],1.0])
        coeff+=p
    return coeff,np.polynomial.polynomial.polyroots(coeff)

def random_form(rng,d,block=False):
    re=rng.integers(-4,5,size=(d,d))
    im=rng.integers(-4,5,size=(d,d))
    A=(re+re.T)/2+1j*(im-im.T)/2
    re=rng.integers(-4,5,size=(d,d))
    im=rng.integers(-4,5,size=(d,d))
    B=(re-re.T)/2+1j*(im-im.T)/2
    if block:B[:]=0
    return A,B

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--dimension',type=int,default=8)
    parser.add_argument('--trials',type=int,default=4)
    parser.add_argument('--seed',type=int,default=2026120602)
    parser.add_argument('--block',action='store_true')
    args=parser.parse_args()
    d=args.dimension
    s=d-5
    if s<2:raise ValueError('This program expects d>=7 and effective dimension five')
    rng=np.random.default_rng(args.seed)
    ext=GeneralExterior(d,args.block)
    I=np.eye(d,dtype=complex)
    Z=np.zeros((d,d),dtype=complex)
    base_theta=ext.theta([(I,Z)]*s)
    base=ext.matrix_from_theta(base_theta,I,Z)
    ev=la.eigvalsh(base,check_finite=False)
    N=len(base)
    neg=d*d-1 if args.block else comb(2*d,2)-1
    expected=[N-neg,neg,0]
    inertia=[int(sum(ev>1e-7)),int(sum(ev < -1e-7)),int(sum(abs(ev)<=1e-7))]
    assert inertia==expected,(inertia,expected)
    failedA=I.copy();failedA[0,0]=-s
    fev=la.eigvalsh(ext.matrix_from_theta(base_theta,failedA,Z),check_finite=False)
    failed=[int(sum(fev>1e-7)),int(sum(fev < -1e-7)),int(sum(abs(fev)<=1e-7))]
    assert failed[2]>0,failed
    # Independent cross-check against the earlier h*T scalar formula.
    testT=np.arange(1,d+1,dtype=float);testT[0]=-0.1
    testA,testB=random_form(rng,d,args.block)
    c1,r1=helper.scalar_pencil(testT,testA,testB)
    c2,r2=scalar_general([(I,Z),(np.diag(testT).astype(complex),Z)],testA,testB)
    assert np.max(abs(c1-c2))/max(abs(c1))<1e-7
    print(json.dumps({'event':'controls','d':d,'s':s,'mode':'complex_22_block' if args.block else 'full_quaternionic',
                      'dimension':N,'positive_inertia':inertia,'failed_control_inertia':failed,
                      'scalar_formula_crosscheck_relative_error':float(np.max(abs(c1-c2))/max(abs(c1)))}),flush=True)
    for trial in range(args.trials):
        started=time.monotonic()
        positive=[Fraction(int(x)) for x in rng.integers(1,9,size=d-1)]
        gamma=[Fraction(99,100),Fraction(1),Fraction(1,2),Fraction(0)][trial%4]
        negentry=-gamma/sum(1/x for x in positive)
        tfractions=[negentry]+positive
        T=np.diag([float(x) for x in tfractions]).astype(complex)
        prefix=[(I,Z),(T,Z)]
        prefixes=[{'A':helper.encode(I),'B':helper.encode(Z),'description':'h'},
                  {'diagonal_rational':[str(x) for x in tfractions],'gamma':str(gamma)}]
        for a in range(2,s):
            A,B=random_form(rng,d,args.block)
            coeff,roots=scalar_general(prefix,A,B)
            if max(abs(roots.imag))>1e-6:
                raise ArithmeticError('Prefix scalar-root reality control failed')
            margin=[Fraction(1,10000),Fraction(1,100),Fraction(1,10),Fraction(1)][trial%4]
            shift=Fraction(ceil(float(max(roots.real))*10000),10000)+margin
            A=A+float(shift)*I
            check_coeff,check_roots=scalar_general(prefix,A,B)
            if min(check_coeff)<=0 or max(check_roots.real)>=-float(margin)/2:
                raise ArithmeticError('Numerical prefix-admissibility control failed')
            prefix.append((A,B))
            prefixes.append({'A':helper.encode(A),'B':helper.encode(B),'rational_h_shift':str(shift),
                             'interior_margin':str(margin),'check_coefficients':check_coeff.tolist(),
                             'check_roots':check_roots.real.tolist()})
        theta=ext.theta(prefix)
        Bh=ext.matrix_from_theta(theta,I,Z)
        hvals=la.eigvalsh(Bh,check_finite=False)
        htol=1e-10*max(1,max(abs(hvals)))
        hinertia=[int(sum(hvals>htol)),int(sum(hvals < -htol)),int(sum(abs(hvals)<=htol))]
        if hinertia[2]:
            print(json.dumps({'event':'unresolved_h_rank','trial':trial,'h_inertia':hinertia,'prefix':prefixes}),flush=True)
            continue
        A,B=random_form(rng,d,args.block)
        coeff,roots=scalar_general(prefix,A,B)
        if max(abs(roots.imag))>1e-6:
            raise ArithmeticError('Final scalar-root reality control failed')
        bx=ext.matrix_from_theta(theta,A,B)
        larger=la.eigvals(-bx,Bh,check_finite=False)
        real=larger.real[abs(larger.imag)<1e-7*np.maximum(1,abs(larger.real))]
        rP=float(max(roots.real));rB=float(max(real)) if len(real) else None
        gap=None if rB is None else rB-rP
        result={'event':'pencil','d':d,'s':s,'trial':trial,'prefix':prefixes,'A':helper.encode(A),'B':helper.encode(B),
                'h_inertia':hinertia,'min_abs_h_eigenvalue':float(min(abs(hvals))),
                'scalar_coefficients':coeff.tolist(),'scalar_roots':roots.real.tolist(),
                'higher_largest_real_root':rB,'root_gap':gap,'real_higher_count':len(real),
                'elapsed_seconds':time.monotonic()-started}
        result['candidate_failure']=bool(hinertia!=expected or (gap is not None and gap>1e-6*max(1,abs(rP))))
        print(json.dumps(result),flush=True)
        if result['candidate_failure']:break

if __name__=='__main__':main()
