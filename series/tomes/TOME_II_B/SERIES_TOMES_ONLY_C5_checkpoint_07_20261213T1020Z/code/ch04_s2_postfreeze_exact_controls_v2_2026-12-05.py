"""Post-freeze exact controls v2; only computational positivity checker changed.
The original SymPy positive-definiteness test stalled on the negative control and was interrupted.
This version extracts exact inertia from the already factored characteristic polynomial.
"""
from pathlib import Path
from itertools import combinations
import json
from sympy import Matrix, Rational, roots

def wedge(A,B):
    out={}
    for I,a in A.items():
        for J,b in B.items():
            if set(I)&set(J):continue
            inv=sum(i>j for i in I for j in J)
            K=tuple(sorted(I+J));out[K]=out.get(K,0)+(-1)**inv*a*b
    return {I:a for I,a in out.items() if a}

def add(*As):
    out={}
    for A in As:
        for I,a in A.items():out[I]=out.get(I,0)+a
    return {I:a for I,a in out.items() if a}

def scale(a,A):return {I:a*b for I,b in A.items() if a*b}
def mul(*As):
    R={():1}
    for A in As:R=wedge(R,A)
    return R

def j(A):
    out={}
    for I,a in A.items():
        R={():a.conjugate() if hasattr(a,'conjugate') else a}
        for i in I:R=wedge(R,{(i+1,):1} if i%2==0 else {(i-1,):-1})
        out=add(out,R)
    return out

d=4;top=tuple(range(2*d));p=[{(2*i,2*i+1):1}for i in range(d)];h=add(*p)
records=[]
for label,vals,coeff in [('admissible_positive',[-1,4,4,4],[-3,4,4]),('outside_cone_negative_control',[-3,4,4,4],[-1,4,4])]:
    lam=add(*(scale(a,b)for a,b in zip(vals,p)))
    alpha=add(*(scale(a,p[i])for a,i in zip(coeff,[0,2,3])))
    x=wedge({(2,):1},alpha)
    prim=mul(h,lam,x)
    Q=-mul(h,x,j(x)).get(top,0)
    nonann=bool(mul(h,x))
    record={'label':label,'lambda_diagonal':vals,'x_coefficients_on_pairs_0_2_3':coeff,'primitive_image_is_zero':not bool(prim),'x_nonzero_in_quotient':nonann,'Q3_exact':int(Q),'P1_lambda_exact':int(mul(h,lam,lam,lam).get(top,0))}
    records.append(record)
# Full exact primitive Gram matrices in every exterior degree for the two controls.
bases={k:list(combinations(range(8),k))for k in range(9)}
for rec in records:
    vals=rec['lambda_diagonal'];lam=add(*(scale(a,b)for a,b in zip(vals,p)))
    k=3;bs=bases[k];rows=bases[7];ri={I:i for i,I in enumerate(rows)}
    Q=Matrix([[-mul(h,{I:1},j({J:1})).get(top,0)for J in bs]for I in bs])
    F=Matrix.zeros(len(rows),len(bs))
    for col,I in enumerate(bs):
        for K,a in mul(h,lam,{I:1}).items():F[ri[K],col]=a
    N=Matrix.hstack(*F.nullspace());H=N.T*Q*N
    # LDL decomposition is exact; since SymPy's LDL requires positivity, use
    # exact characteristic factorization and rational sample signs instead.
    fact=H.charpoly().as_expr().factor()
    rec['ambient_degree3_dimension']=len(bs)
    rec['primitive_dimension']=N.cols
    rec['primitive_characteristic_polynomial']=str(fact)
    spectral=roots(fact)
    rec['primitive_exact_inertia']=[sum(mult for val,mult in spectral.items() if val>0),sum(mult for val,mult in spectral.items() if val<0),sum(mult for val,mult in spectral.items() if val==0)]
    rec['full_primitive_positive_definite_exact']=(rec['primitive_exact_inertia']==[N.cols,0,0])
    print(json.dumps(rec),flush=True)
Path('/workspace/scratch/5bf771930fc0/TOME_II_B/records/ch04_s2_postfreeze_exact_controls_v2_2026-12-05.json').write_text(json.dumps(records,indent=2)+'\n')
