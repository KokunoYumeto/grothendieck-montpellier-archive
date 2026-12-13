"""Arbitrary-prefix-length S2 pencil search on quaternionic support of rank three.

Only this worker's own exterior helpers are imported. The five-block formula
is validated against a direct 1001-dimensional exterior pencil before search.
All possible failures remain numerical candidates pending exact certification.
"""
import os
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
os.environ.setdefault('OMP_NUM_THREADS','1')
import argparse,importlib.util,json,time
from pathlib import Path
from itertools import combinations
from math import comb,ceil
from fractions import Fraction
import numpy as np
import scipy.linalg as la

def load_own(name,filename):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(filename))
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);return module
helper=load_own('s2_support_helper','ch04_s2_second_quaternionic_pencil_2026-12-06.py')
general=load_own('s2_support_general','ch04_s2_second_general_prefix_pencil_2026-12-06.py')

def add_forms(a,b,scale=1.):
    out=a.copy()
    for m,c in b.items():out[m]=out.get(m,0)+scale*c
    return {m:c for m,c in out.items() if abs(c)>1e-14}

class SupportModel:
    r=3
    full=63
    def __init__(self):
        self.former=helper.ExteriorPencil(3,False)
        self.I=np.eye(3,dtype=complex);self.Z=np.zeros((3,3),complex)
        self.h=self.former.form(self.I,self.Z)
        self.hpower=[{0:1.}]
        for q in range(1,4):self.hpower.append(general.product_forms([self.hpower[-1],self.h]))
        self.bases=[];self.instructions=[]
        for b in range(5):
            basis=[]
            for j in range((4-b)//2+1):
                degree=4-b-2*j
                for subset in combinations(range(6),degree):basis.append((j,sum(1<<i for i in subset)))
            self.bases.append(basis)
            instructions=[]
            for row,(j,x) in enumerate(basis):
                for col,(jp,y) in enumerate(basis):
                    q=b+j+jp-1
                    if not 0<=q<=3:continue
                    pu=(y&7).bit_count();pv=(y>>3).bit_count()
                    jy=((y&7)<<3)|(y>>3)
                    if x&jy:continue
                    omega=self.full^(x|jy)
                    sign=(-1)**(b*(b+1)//2+pv+pu*pv+3)
                    sign*=helper.wedge_sign(omega,x)*helper.wedge_sign(omega|x,jy)
                    instructions.append((row,col,q,omega,sign))
            self.instructions.append(instructions)

    def update(self,theta,beta):
        return [add_forms(theta[q],general.product_forms([beta,theta[q-1]]) if q else {}) for q in range(4)]

    def omega(self,theta,alpha,c):
        return [add_forms({m:c*v for m,v in theta[q].items()},
                          general.product_forms([alpha,theta[q-1]]) if q else {}) for q in range(4)]

    def matrices(self,omega):
        blocks=[]
        for basis,instructions in zip(self.bases,self.instructions):
            B=np.zeros((len(basis),len(basis)),complex)
            for i,j,q,m,sign in instructions:B[i,j]=sign*omega[q].get(m,0)
            if np.max(abs(B-B.conj().T))>1e-8*max(1,np.max(abs(B))):
                raise ArithmeticError('Small-block Hermitian sign failed')
            blocks.append(B)
        return blocks

    def scalar(self,theta,alpha,N):
        powers=[{0:1.}]
        for q in range(1,4):powers.append(general.product_forms([powers[-1],alpha]))
        coeff=np.zeros(N+1)
        for q in range(4):
            p=3-q
            for ell in range(p+1):
                product=general.product_forms([theta[q],powers[p-ell],self.hpower[ell]])
                top=-product.get(self.full,0)
                if abs(complex(top).imag)>1e-7*max(1,abs(complex(top).real)):
                    raise ArithmeticError('Scalar reality failed')
                coeff[N-3+q+ell]+=comb(N,p)*comb(p,ell)*complex(top).real
        cubic=coeff[N-3:]
        roots=np.polynomial.polynomial.polyroots(cubic)
        if max(abs(roots.imag))>1e-6*max(1,max(abs(roots.real))):
            raise ArithmeticError('Scalar hyperbolicity failed numerically')
        rmax=max(0.,float(max(roots.real))) if N>3 else float(max(roots.real))
        return coeff,roots,rmax

    def roots(self,theta,alpha):
        bh=self.matrices(self.omega(theta,self.h,1))
        bx=self.matrices(self.omega(theta,alpha,0))
        roots=[];inertias=[];minimum=[]
        for H,X in zip(bh,bx):
            ev=la.eigvalsh(H,check_finite=False)
            tol=1e-10*max(1,max(abs(ev)))
            inertias.append([int(sum(ev>tol)),int(sum(ev < -tol)),int(sum(abs(ev)<=tol))])
            minimum.append(float(min(abs(ev))))
            if min(abs(ev))<=tol:return None,inertias,minimum
            roots.append(la.eigvals(-X,H,check_finite=False))
        return roots,inertias,minimum

def initial_theta():return [{0:1.},{},{},{}]

def full_embed(A,B,d,c=0.):
    AA=c*np.eye(d,dtype=complex);BB=np.zeros((d,d),complex)
    AA[:3,:3]=A;BB[:3,:3]=B
    return AA,BB

def validate(model,rng):
    s=2;d=7;m=4
    theta=initial_theta()
    for _ in range(s):theta=model.update(theta,model.h)
    blocks=model.matrices(model.omega(theta,model.h,1))
    multiplicities=[comb(2*m,b)-(comb(2*m,b-2) if b>=2 else 0) for b in range(5)]
    inertias=[]
    for B in blocks:
        ev=la.eigvalsh(B);inertias.append([int(sum(ev>1e-8)),int(sum(ev < -1e-8)),int(sum(abs(ev)<=1e-8))])
    weighted=np.sum(np.array(inertias)*np.array(multiplicities)[:,None],axis=0).tolist()
    assert weighted==[911,90,0],weighted
    failedA=model.I.copy();failedA[0,0]=-s
    failed_blocks=model.matrices(model.omega(theta,model.former.form(failedA,model.Z),1))
    failed=[]
    for B in failed_blocks:
        ev=la.eigvalsh(B);failed.append([int(sum(ev>1e-8)),int(sum(ev < -1e-8)),int(sum(abs(ev)<=1e-8))])
    failed_weighted=np.sum(np.array(failed)*np.array(multiplicities)[:,None],axis=0).tolist()
    assert failed_weighted==[482,90,429],failed_weighted
    A,B=general.random_form(rng,3,False)
    # beta_2 is strictly positive here; the verification concerns the reduction.
    H=helper.hermitian_matrix(A,B);shift=max(1.,-float(min(la.eigvalsh(H)))+1.)
    A=A+shift*model.I
    beta=model.former.form(A,B)
    theta=model.update(model.update(initial_theta(),model.h),beta)
    X,Y=general.random_form(rng,3,False)
    alpha=model.former.form(X,Y)
    small_roots,_,_=model.roots(theta,alpha)
    ext=general.GeneralExterior(d,False)
    Ip=np.eye(d,dtype=complex);Zp=np.zeros((d,d),complex)
    prefix=[(Ip,Zp),full_embed(A,B,d,1.)]
    bigtheta=ext.theta(prefix)
    bigH=ext.matrix_from_theta(bigtheta,Ip,Zp)
    XX,YY=full_embed(X,Y,d,0.)
    bigX=ext.matrix_from_theta(bigtheta,XX,YY)
    bigroots=la.eigvals(-bigX,bigH,check_finite=False)
    union=np.concatenate(small_roots)
    maxdistance=float(max(min(abs(z-union)) for z in bigroots))
    assert maxdistance<1e-6,maxdistance
    smallcoeff=model.scalar(theta,alpha,5)[0]
    # Independent full exterior coefficient calculation. The earlier helper's
    # eigenframe constructor deliberately rejects the repeated zero eigenvalue
    # on K, so it is inapplicable to this support experiment. Preserve that
    # failed validation in the v1 source and the validation retry record.
    bigalpha=ext.form(XX,YY)
    bigh=ext.form(Ip,Zp)
    apowers=[{0:1.}];hpowers=[{0:1.}]
    for q in range(1,6):
        apowers.append(general.product_forms([apowers[-1],bigalpha]))
        hpowers.append(general.product_forms([hpowers[-1],bigh]))
    largecoeff=np.zeros(6)
    for q in range(6):
        product=general.product_forms([bigtheta,apowers[q],hpowers[5-q]])
        top=(-1)**(d*(d-1)//2)*product.get((1<<(2*d))-1,0)
        assert abs(complex(top).imag)<1e-7*max(1,abs(complex(top).real))
        largecoeff[5-q]=comb(5,q)*complex(top).real
    relative=float(max(abs(smallcoeff/smallcoeff[-1]-largecoeff/largecoeff[-1])))
    assert relative<1e-6,relative
    return {'event':'validation','block_dimensions':[len(x) for x in model.bases],
            'multiplicities_d7':multiplicities,'positive_full_inertia':weighted,
            'failed_control_full_inertia':failed_weighted,
            'max_direct_full_spectrum_distance':maxdistance,
            'scalar_normalized_coefficient_error':relative}

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--trials',type=int,default=200)
    ap.add_argument('--lengths',default='2,3,4,5,6,8,12,20');ap.add_argument('--seed',type=int,default=2026120605)
    args=ap.parse_args();rng=np.random.default_rng(args.seed);model=SupportModel()
    print(json.dumps(validate(model,rng)),flush=True)
    for s in [int(x) for x in args.lengths.split(',')]:
        start=time.monotonic();d=s+5;best=None;unresolved=0;tested=0
        positive=initial_theta()
        for _ in range(s):positive=model.update(positive,model.h)
        expected=[]
        for H in model.matrices(model.omega(positive,model.h,1)):
            ev=la.eigvalsh(H);expected.append([int(sum(ev>1e-8)),int(sum(ev < -1e-8)),0])
        for trial in range(args.trials):
            theta=model.update(initial_theta(),model.h)
            prefix=[]
            for a in range(1,s):
                A,B=general.random_form(rng,3,False)
                raw=model.former.form(A,B)
                coeff,roots,rmax=model.scalar(theta,raw,d-a)
                margin=[Fraction(1,1000000),Fraction(1,1000),Fraction(1,10),Fraction(1)][trial%4]
                shift=Fraction(ceil(rmax*1000000),1000000)+margin
                beta=add_forms(model.h,raw,1/float(shift))
                prefix.append({'A':helper.encode(A),'B':helper.encode(B),'tau':str(shift),
                               'previous_scalar_cubic':coeff[-4:].tolist(),
                               'previous_largest_root':rmax,'margin':str(margin)})
                theta=model.update(theta,beta)
            A,B=general.random_form(rng,3,False)
            A=A-np.trace(A).real/3*model.I
            alpha=model.former.form(A,B)
            coeff,sroots,rP=model.scalar(theta,alpha,5)
            higher,inertias,minima=model.roots(theta,alpha)
            if higher is None:
                unresolved+=1;continue
            real=[]
            for roots in higher:
                real.extend(roots.real[abs(roots.imag)<1e-7*np.maximum(1,abs(roots.real))])
            rB=float(max(real));gap=rB-rP;tested+=1
            candidate=gap>1e-6*max(1,abs(rP)) or inertias!=expected
            if best is None or gap>best['root_gap'] or candidate:
                best={'trial':trial,'root_gap':gap,'rB':rB,'rP':rP,'prefix':prefix,
                      'A':helper.encode(A),'B':helper.encode(B),'h_block_inertias':inertias,
                      'expected_h_block_inertias':expected,'scalar_cubic':coeff[-4:].tolist(),
                      'min_abs_h_eigenvalues':minima,'candidate_failure':candidate}
            if candidate:
                print(json.dumps({'event':'candidate','s':s,'d':d,**best}),flush=True);return
        print(json.dumps({'event':'length_summary','s':s,'d':d,'tested':tested,'unresolved_rank':unresolved,
                          'best':best,'elapsed_seconds':time.monotonic()-start}),flush=True)

if __name__=='__main__':main()
