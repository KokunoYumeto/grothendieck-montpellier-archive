"""Independent exact exterior/primitive/coordinate-contraction geometric controls."""
from __future__ import annotations
from collections import defaultdict
from datetime import datetime, timezone
from functools import lru_cache
from itertools import combinations
from pathlib import Path
import argparse, hashlib, json, math, resource
import sympy as sp

CHECKS=0
def check(condition,message):
    global CHECKS
    CHECKS+=1
    if not bool(condition):raise AssertionError(message)

def sign(a,b):
    return -1 if sum((a>>(j+1)).bit_count() for j in range(b.bit_length()) if b&(1<<j))%2 else 1

def wedge(a,b):
    out=defaultdict(lambda:sp.S.Zero)
    for m,c in a.items():
        for n,d in b.items():
            if not m&n:out[m|n]+=sign(m,n)*c*d
    return {m:sp.expand(c) for m,c in out.items() if c!=0}

def add(*args):
    out=defaultdict(lambda:sp.S.Zero)
    for a in args:
        for m,c in a.items():out[m]+=c
    return {m:sp.expand(c) for m,c in out.items() if c!=0}

def scale(a,c):return {m:sp.expand(c*v) for m,v in a.items() if c*v!=0}
def power(a,n):
    out={0:sp.S.One}
    for _ in range(n):out=wedge(out,a)
    return out

@lru_cache(None)
def basis(n,k):
    if k<0 or k>n:return ()
    return tuple(sum(1<<j for j in c) for c in combinations(range(n),k))

def multiplication(n,form,source_masks,target_degree):
    target=basis(n,target_degree);lookup={m:i for i,m in enumerate(target)}
    out=sp.zeros(len(target),len(source_masks))
    for j,m in enumerate(source_masks):
        for z,c in wedge(form,{m:1}).items():out[lookup[z],j]=c
    return out

def vector(form,n,k):
    return sp.Matrix([form.get(m,0) for m in basis(n,k)])

def trace(form,n):return sp.expand(form.get((1<<n)-1,0))
def epsilon(k):return (-1)**(k*(k-1)//2)
def area(i):return {(1<<(2*i))|(1<<(2*i+1)):sp.S.One}
def standard(n):return add(*(area(i) for i in range(n)))

def positive_pivots(G):
    check(G==G.conjugate().T,'Hermitian Gram')
    if G.rows==0:return []
    L,D=G.LDLdecomposition(hermitian=True)
    check(L*D*L.conjugate().T==G,'exact LDL reconstruction')
    pivots=[sp.simplify(D[i,i]) for i in range(G.rows)]
    for p in pivots:check(p.is_positive is True,'strict positive rational pivot')
    return [str(p) for p in pivots]

def surface_controls():
    h=standard(4);omega=power(h,2);eta=area(4)
    expanded=wedge(omega,add(h,eta));z=add(eta,scale(h,-1))
    kernels=[]
    for q in range(9):
        old=multiplication(8,omega,basis(8,q),q+4)
        new=multiplication(10,expanded,basis(8,q),q+6)
        ro=old.rank();rn=new.rank();combined=old.col_join(new).rank()
        check(ro==rn==combined,'complete old annihilator kernel equality')
        kernels.append({'degree':q,'old_rank':ro,'new_restricted_rank':rn,'stacked_rank':combined})
    for m in range(1,1<<8):check(not wedge(expanded,wedge(z,{m:1})),'new negative direction annihilates all positive old monomials')
    check(not wedge(expanded,add(power(z,2),power(h,2))),'negative square actual annihilator relation')
    check(wedge(expanded,add(power(z,2),scale(power(h,2),-1)))!={},'wrong square sign rejected')
    tr0=trace(wedge(omega,power(h,2)),8);tr1=trace(wedge(expanded,power(h,2)),10)
    check(tr0==tr1==24,'old trace exactly retained')
    eta2=area(5);omega2=wedge(expanded,add(h,eta2));z2=add(eta2,scale(h,-1))
    for m in range(1,1<<10):check(not wedge(omega2,wedge(z2,{m:1})),'second direction annihilates complete positive old exterior space')
    gram=sp.Matrix([[trace(wedge(omega2,wedge(a,b)),12) for b in [h,z,z2]] for a in [h,z,z2]])
    check(gram==sp.diag(24,-24,-24),'two mutually orthogonal negative directions with exact trace')
    cubic=power(add(h,eta),3);zc=add(scale(eta,3),scale(h,-1))
    check(not wedge(cubic,add(power(zc,2),power(h,2))),'cubic negative square')
    for m in range(1,1<<8):check(not wedge(cubic,wedge(zc,{m:1})),'cubic direction kills old positive monomials')
    check(trace(wedge(cubic,power(h,2)),10)==72,'cubic trace normalization factor3')
    check(trace(wedge(cubic,power(zc,2)),10)==-72,'cubic negative trace')
    invariant=[]
    for q in range(5):
        fixed=tuple(m for m in basis(10,q) if ((m>>8)&3).bit_count()%2==0)
        invariant.append(multiplication(10,cubic,fixed,q+6).rank())
    check(invariant==[1,8,29,8,1],'exact elliptic-sign invariant quotient dimensions')
    involuted={m:(-1)**(((m>>8)&3).bit_count())*v for m,v in zc.items()}
    check(involuted==zc and involuted!=scale(zc,-1),'source involution fixes z; z-negation is different')
    return {'old_kernel_comparisons':kernels,'iterated_gram':[[str(x) for x in row] for row in gram.tolist()],
            'cubic_invariant_hilbert':invariant,'old_trace':str(tr0),'cubic_unnormalized_trace':'72'}

class ExteriorModel:
    def __init__(self,A):
        self.A=sp.Matrix(A);self.N=self.A.rows;self.n=2*self.N
        check(self.A==self.A.T and self.A.det()!=0,'symmetric nonsingular marking matrix')
        self.D={}
        for i in range(self.N):
            for j in range(self.N):
                self.D=add(self.D,scale(wedge({1<<(2*i):1},{1<<(2*j+1):1}),self.A[i,j]))
        self.primitives={};self.stars={};self.grams={}
        for q in range(self.N+1):
            hard=multiplication(self.n,power(self.D,self.N-q+1),basis(self.n,q),2*self.N-q+2)
            self.primitives[q]=hard.nullspace()
        self.weyl=self.coordinate_weyl()
        for k in range(2*self.N+1):
            X=[];Y=[]
            for q in range(self.N+1):
                if k<q or (k-q)%2:continue
                a=(k-q)//2;s=self.N-q
                if a>s:continue
                for p in self.primitives[q]:
                    x=multiplication(self.n,power(self.D,a),basis(self.n,q),k)*p
                    y=sp.Rational(epsilon(q)*math.factorial(a),math.factorial(s-a))*multiplication(self.n,power(self.D,s-a),basis(self.n,q),2*self.N-k)*p
                    X.append(x);Y.append(y)
            X=sp.Matrix.hstack(*X);Y=sp.Matrix.hstack(*Y)
            check(X.rows==X.cols and X.det()!=0,'complete primitive string basis')
            S=Y*X.inv();self.stars[k]=S
            indices={m:i for i,m in enumerate(self.all_masks)}
            W=self.weyl.extract([indices[m] for m in basis(self.n,2*self.N-k)],[indices[m] for m in basis(self.n,k)])
            check(S==epsilon(k)*W,'primitive-star equals separately assembled coordinate Weyl expression')
            self.grams[k]=self.pairing(k)*S*self.j_matrix(k)
        for k in self.stars:check(self.stars[2*self.N-k]*self.stars[k]==sp.eye(len(basis(self.n,k))),'all-degree star inverse identity')

    def coordinate_weyl(self):
        self.all_masks=tuple(m for k in range(self.n+1) for m in basis(self.n,k))
        lookup={m:i for i,m in enumerate(self.all_masks)};s=len(self.all_masks)
        L=sp.zeros(s);F=sp.zeros(s);Ainv=self.A.inv()
        for col,m in enumerate(self.all_masks):
            for z,c in wedge(self.D,{m:1}).items():L[lookup[z],col]=c
            for i in range(self.N):
                a=2*i
                if not m&(1<<a):continue
                m1=m^(1<<a);sgn1=(-1)**((m&((1<<a)-1)).bit_count())
                for j in range(self.N):
                    b=2*j+1
                    if not m1&(1<<b):continue
                    sgn2=(-1)**((m1&((1<<b)-1)).bit_count())
                    F[lookup[m1^(1<<b)],col]+=Ainv[j,i]*sgn1*sgn2
        def exponential(M):
            total=sp.eye(s);term=sp.eye(s)
            for r in range(1,self.N+1):term=term*M/r;total+=term
            check(term*M==sp.zeros(s),'nilpotent exponential terminates')
            return total
        return exponential(L)*exponential(-F)*exponential(L)

    def pairing(self,k):
        return sp.Matrix([[trace(wedge({m:1},{n:1}),self.n) for n in basis(self.n,2*self.N-k)] for m in basis(self.n,k)])

    def j_matrix(self,k):
        B=basis(self.n,k);idx={m:i for i,m in enumerate(B)};J=sp.zeros(len(B))
        for col,m in enumerate(B):
            value={0:1}
            for i in range(self.n):
                if m&(1<<i):value=wedge(value,{1<<(i^1):(-1 if i%2 else 1)})
            for z,c in value.items():J[idx[z],col]=c
        check(J*J==(-1)**k*sp.eye(len(B)),'quaternionic parity')
        return J

    def positive_gram_records(self):
        return {str(k):positive_pivots(G) for k,G in self.grams.items()}

def star_and_ratio_controls():
    models=[ExteriorModel(sp.zeros(0)),ExteriorModel([[2]]),ExteriorModel([[2,1],[1,3]]),ExteriorModel(sp.diag(1,2,4))]
    positive=[{'N':m.N,'A':[[str(x) for x in row] for row in m.A.tolist()],
               'gram_pivots_by_degree':m.positive_gram_records()} for m in models]
    base=ExteriorModel(sp.eye(2));mark=ExteriorModel(sp.diag(2,3));k=2
    S0=base.stars[k];SD=mark.stars[k];T=S0.inv()*SD
    p=vector(wedge({1:1},{4:1}),4,2);q=vector(wedge({2:1},{8:1}),4,2)
    a=vector(area(0),4,2);u=2*sp.I*p-sp.I*q/2
    A=sp.Matrix.hstack(a,u);B0=sp.simplify(A.T*base.pairing(2)*S0*A);BD=sp.simplify(A.T*base.pairing(2)*SD*A)
    check(B0==sp.diag(1,2),'positive bilinear reference on non-j-fixed real subspace')
    check(T*A==A*sp.diag(sp.Rational(3,2),1),'positive star ratio preserves actual chosen real subspace')
    check(A.row_join(base.j_matrix(2)*sp.conjugate(A)).rank()>A.cols,'chosen positive real subspace not j-stable even after complex span')
    check(BD==sp.diag(sp.Rational(3,2),2),'transferred bilinear positivity without j-fixedness')
    Aneg=sp.Matrix.hstack(a,p-q)
    check(T*Aneg==Aneg*sp.diag(sp.Rational(3,2),1),'positive ratio also preserves negative-reference control')
    Bneg=Aneg.T*base.pairing(2)*SD*Aneg
    check(Bneg.det()<0,'omitting reference positivity fails despite positive spectrum')
    bad=ExteriorModel(-sp.eye(2))
    check(trace(power(bad.D,2),4)==trace(power(base.D,2),4)==2,'positive top volume in different component')
    check(bad.grams[1]==-base.grams[1],'outside-component odd Hermitian form negative')
    check((sp.I*base.grams[1]).conjugate().T!=sp.I*base.grams[1],'old odd i^k convention fails Hermitian normalization')
    k=1;target=3
    U=multiplication(4,mark.D,basis(4,k),target)
    V=base.stars[k].inv()*U*base.stars[target]
    matrix_adjoint=base.grams[k].inv()*U.T*base.grams[target]
    check(V==matrix_adjoint,'correct full-cohomological adjoint in odd degree')
    P=V*U;positive_pivots(base.grams[k]*P)
    cp=P.charpoly();coeffs=cp.all_coeffs();check(all(c.is_Rational for c in coeffs),'rational characteristic polynomial')
    d=P.rows;inverse_poly=sp.zeros(d)
    for i,c in enumerate(coeffs[:-1]):inverse_poly+=c*(P**(d-1-i))
    inverse_poly=-inverse_poly/coeffs[-1]
    inverse=inverse_poly*V
    check(inverse*U==sp.eye(d) and U*inverse==sp.eye(d),'Cayley-Hamilton inverse on all odd cohomology')
    return {'positive_models':positive,'non_j_fixed_reference_gram':[[str(x) for x in row] for row in B0.tolist()],
            'non_j_fixed_new_gram':[[str(x) for x in row] for row in BD.tolist()],
            'reference_omission_negative_gram':[[str(x) for x in row] for row in Bneg.tolist()],
            'odd_inverse_characteristic_polynomial':str(cp.as_expr()),'odd_inverse_dimension':d,
            'outside_component_positive_volume':'2','outside_component_degree_one_negative':True,
            'old_odd_i_power_normalization_rejected':True}

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,required=True);args=parser.parse_args()
    assert not args.output.exists()
    started=datetime.now(timezone.utc).isoformat();surface=surface_controls();stars=star_and_ratio_controls()
    result={'started_utc':started,'completed_utc':datetime.now(timezone.utc).isoformat(),
      'model':'GPT-6 Astra (OpenAI), ChatGPT Pro; reasoning effort not separately exposed; TOME_II_B; no human verification',
      'method':'Independent SymPy exterior multiplication, complete kernel rowspace comparisons, primitive nullspaces, coordinate-contraction finite exponentials, exact LDL and rational characteristic polynomial.',
      'scope':'Finite decisive controls only; no theorem or chapter admission inferred.',
      'program_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'sympy_version':sp.__version__,
      'exact_assertions':CHECKS,'surface':surface,'stars_and_ratio':stars,
      'maximum_rss_kib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,'status':'PASS'}
    with args.output.open('x') as f:json.dump(result,f,indent=2);f.write('\n')
    print(json.dumps({'status':result['status'],'assertions':CHECKS,'output':str(args.output),
                     'bytes':args.output.stat().st_size,'sha256':hashlib.sha256(args.output.read_bytes()).hexdigest(),
                     'maximum_rss_kib':result['maximum_rss_kib']},indent=2))

if __name__=='__main__':main()
