"""Integral matrices for the bounded tensor examples, Smith forms and basis changes."""
from itertools import product
from collections import defaultdict
from sympy import Matrix,zeros,ZZ
from sympy.matrices.normalforms import smith_normal_form
from pathlib import Path
import subprocess,sys
D=Path(__file__).resolve().parents[1]/'records/independent_dimension31'
raw=subprocess.check_output([sys.executable,str(D/'checks.py')])
assert raw==(D/'checks.out').read_bytes()
print('worker checks.out exact match',len(raw))
def complex_of(d,de,limit,sign=-1):
    levels=defaultdict(list)
    todo=[('',0)]
    while todo:
        w,n=todo.pop()
        levels[n].append(w)
        todo.extend((w+i,n+j) for i,j in d.items() if n+j<=limit)
    diff={}
    for n in range(limit+1):
        T=levels[n+sign]
        M=zeros(len(T),len(levels[n]))
        for j,w in enumerate(levels[n]):
            for i,c in enumerate(w):
                for word,m in de.get(c,{}).items():
                    r=w[:i]+word+w[i+1:]
                    if n+sign<=limit:
                        M[T.index(r),j]+=(-1)**sum(d[a] for a in w[:i])*m
        diff[n]=M
    for n in range(limit+1):
        if n+sign in diff:
            assert (diff[n+sign]*diff[n]).is_zero_matrix
    return levels,diff
def unitrank(M):
    S=smith_normal_form(M,domain=ZZ)
    vals=[abs(S[i,i]) for i in range(min(S.shape)) if S[i,i]]
    assert all(x==1 for x in vals),vals
    return len(vals)
def vector(basis,coeffs):
    return Matrix(len(basis),1,lambda i,j: coeffs.get(basis[i],0))
for p in range(1,13):
    top=3*p+2
    out=[]
    for side in 'AB':
        d=dict(x=p,z=2*p+1)
        de={'z':{'xx':1}}
        c={'zx':1,'xz':-(-1)**p}
        if side=='A':
            d.update(s=top-1,t=top);de['t']=c
        elif p==1:d['u']=5
        V,T=complex_of(d,de,top+1)
        ranks=[unitrank(T[k]) for k in range(top+2)]
        betti=[len(V[i])-ranks[i]-ranks[i+1] for i in range(top+1)]
        expected={0:1,p:1,top-1:1}
        if p==1:expected[5]=2
        assert {n:a for n,a in enumerate(betti) if a}==expected
        for i in [2*p,top-1,top]:
            if i==2*p:reps=[{'xx':1}]
            if i==top-1:reps=[c]
            if i==top:
                reps=[] if p>1 else ([{'xs':1},{'sx':1}] if side=='A' else [{'u':1},{'xzx':1,'xxz':1}])
            M=T[i+1]
            for a in reps:
                v=vector(V[i],a);assert (T[i]*v).is_zero_matrix
                M=M.row_join(v)
            increment=unitrank(M)-ranks[i+1]
            assert increment==(0 if i==2*p else int(side=='B') if i==top-1 else len(reps))
        ext=sum(1 for deg in d.values() if deg+1==top)
        out.append((expected,ext))
    assert out[0][0]==out[1][0] and [x[1] for x in out]==[1,0]
    print(p,out[0][0],'different scalar Ext',top)
V,T=complex_of(dict(x=1,y=2,z=3,w=4),{'z':{'xx':1},'w':{'xy':1,'yx':1,'xxx':1}},9)
for i in range(1,4):
    assert unitrank(T[i])==sum('z'in w or 'w'in w for w in V[i])
v=vector(V[4],{'xz':1,'zx':1})
assert (T[4]*v).is_zero_matrix and unitrank(T[5].row_join(v))==unitrank(T[5])+1
letters='ab';pairs=['aa','ab','ba','bb'];aux='CDEF'
D=dict(zip(aux,pairs))
V,T=complex_of(dict(a=2,b=2,u=3,C=3,D=3,E=3,F=3),{i:{j:1} for i,j in D.items()},6,1)
X=zeros(len(V[5]),0)
for a,b,c in product(letters,repeat=3):
    i=pairs.index(a+b);j=pairs.index(b+c)
    v=vector(V[5],{aux[i]+c:1,a+aux[j]:-1})
    X=X.row_join(v)
    for q in product(range(3),repeat=4):
        vp=vector(V[5],{aux[i]+c:1,a+aux[j]:-1,'u'+c:q[i],a+'u':-q[j]})
        assert vp-v==q[i]*vector(V[5],{'u'+c:1})-q[j]*vector(V[5],{a+'u':1})
assert unitrank(X)==8 and (T[5]*X).is_zero_matrix and T[4].is_zero_matrix
for w in ['ua','ub','au','bu']:
    X=X.row_join(vector(V[5],{w:1}))
assert unitrank(X)==12 and (T[5]*X).is_zero_matrix
assert unitrank(Matrix([[1,1],[-1,0]]))==2
print('mixed word, 8 cycles, 4 directions and all 648 substitutions passed integrally')

