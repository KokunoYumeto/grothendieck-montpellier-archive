"""Independent exact Lefschetz/Frobenius normalization controls for IDX-00702.
No code from the tome is imported. Formal modules test signs and normalization,
not the existence of geometric correspondences or the Hodge standard conjecture.
"""
from pathlib import Path
import json
import sympy as s
q=s.Integer(5); tr=s.Integer(1);J=s.Matrix([[0,1],[-1,0]])
results=[]
for n in range(6):
    pos=[]
    for primitive_degree in range(n+1):
        width=1 if primitive_degree%2==0 else 2
        for a in range(n-primitive_degree+1):
            for w in range(width):pos.append((primitive_degree,a,w))
    ix={p:i for i,p in enumerate(pos)};N=len(pos)
    L=s.zeros(N);F=s.zeros(N);B=s.zeros(N);star=s.zeros(N)
    for (pd,a,w),i in ix.items():
        r=n-pd;width=1 if pd%2==0 else 2
        F0=s.Matrix([[q**(pd//2)]]) if width==1 else q**((pd-1)//2)*s.Matrix([[0,-q],[1,tr]])
        B0=s.ones(1) if width==1 else J
        if a<r:L[ix[(pd,a+1,w)],i]=1
        for v in range(width):
            F[ix[(pd,a,v)],i]=q**a*F0[v,w]
            B[i,ix[(pd,r-a,v)]]=B0[w,v]
        star[ix[(pd,r-a,w)],i]=(-1)**(pd*(pd+1)//2)
    assert B.det()!=0 and star**2==s.eye(N)
    assert F*L==q*L*F
    pt=B.inv()*F.T*B
    assert pt==q**n*F.inv()
    adj=star*pt*star
    qdegree=s.diag(*[q**(pd+2*a) for pd,a,w in pos])
    assert adj==qdegree*F.inv()
    assert adj*F==qdegree
    assert star*F==F*star*s.diag(*[q**(pd+2*a-n) for pd,a,w in pos])
    results.append({'dimension_n':n,'module_rank':N,'degrees_checked':sorted(set(pd+2*a for pd,a,w in pos)),'all_degree_adjoint_identity':True,'odd_primitive_degrees':list(range(1,n+1,2))})

# P^2: wrong exponent q^n agrees only at middle degree.
FP=s.diag(1,q,q**2)
wrong=q**2*FP.inv()
assert FP[0,0]!=wrong[0,0] and FP[2,2]!=wrong[2,2] and FP[1,1]==wrong[1,1]
# Degree-one elliptic-type formal factor: ordinary trace produces a positive Gram.
R=s.Matrix([[0,-q],[1,tr]])
adjR=q*R.inv()
G=s.Matrix([[s.trace(s.eye(2)),s.trace(R)],[s.trace(adjR),s.trace(adjR*R)]])
assert G==s.Matrix([[2,tr],[tr,2*q]]) and G.det()>0 and G[0,0]>0
assert R.T*G*R==q*G
assert (-s.trace(s.eye(2)))<0  # supertrace would fail positivity on odd degree.
# Indefinite isometry can have eigenvalues off the unit circle.
K=s.Matrix([[0,1],[1,0]]);U=s.diag(2,s.Rational(1,2))
assert U.T*K*U==K and U[0,0]>1 and U[1,1]<1
# The zeta factor and ordinary characteristic polynomial are reciprocal.
T,t=s.symbols('T t')
chi=T-q;P=1-q*t
assert s.simplify(T*P.subs(t,1/T)-chi)==0
assert s.solve(P,t)==[1/q] and s.solve(chi,T)==[q]

out={'q':int(q),'formal_modules':results,'wrong_q_to_dimension_control_failed':True,
 'degree_one_trace_gram':[[int(x) for x in G.row(i)] for i in range(2)],
 'degree_one_trace_gram_det':int(G.det()),'odd_supertrace_control_failed':True,
 'indefinite_isometry_off_circle':['2','1/2'],
 'P1_degree_two_char_root':str(q),'P1_degree_two_zeta_factor_zero':str(1/q)}
Path('work/math_ch4_review/weil_adjoint_controls.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'dimensions':list(range(6)),'all_degree_and_sign_checks':'passed','adverse_controls':'all failed as intended','root_vs_zero':[str(q),str(1/q)]},indent=2))
