"""Independent audit: differentiate areas before testing the relation claims.

No writer program or generated data is imported. Finite checks supplement,
and do not replace, the field proofs recorded in the audit.
"""
from itertools import product, combinations
from collections import Counter
from pathlib import Path
import json
import sympy as s

def rank(rows, p):
    if not rows:
        return 0
    a=[[v%p for v in row] for row in rows]
    r=0
    for c in range(len(a[0])):
        k=next((k for k in range(r,len(a)) if a[k][c]),None)
        if k is None:
            continue
        a[r],a[k]=a[k],a[r]
        t=pow(a[r][c],-1,p)
        a[r]=[v*t%p for v in a[r]]
        for k in range(r+1,len(a)):
            t=a[k][c]
            if t:
                a[k]=[(u-t*v)%p for u,v in zip(a[k],a[r])]
        r+=1
        if r==len(a):
            break
    return r

def det(v,w):
    return v[0]*w[1]-v[1]*w[0]

def jacobian(edges):
    """Last edge is minus the sum of the free edges; differentiate directly."""
    n=len(edges)
    rows=[]
    for r in range(n):
        before=(r-1)%n
        row=[]
        for j in range(n-1):
            cb=int(before==j)-int(before==n-1)
            cc=int(r==j)-int(r==n-1)
            row.extend([cb*edges[r][1]-cc*edges[before][1],
                        -cb*edges[r][0]+cc*edges[before][0]])
        rows.append(row)
    return rows

def symmetric(v,w,p):
    return (v[0]*w[0]%p,(v[0]*w[1]+v[1]*w[0])%p,v[1]*w[1]%p)

def scalar_multiple(target, vector, p):
    j=next(j for j in range(3) if vector[j])
    t=target[j]*pow(vector[j],-1,p)%p
    return t if all((a-t*b)%p==0 for a,b in zip(target,vector)) else None

reports=[]
for p,lengths in [(2,range(3,9)),(3,range(3,6))]:
    nonzero=[v for v in product(range(p),repeat=2) if v!=(0,0)]
    for n in lengths:
        count=0; dims=Counter(); normalized=0
        for initial in product(nonzero,repeat=n-1):
            last=tuple(-sum(v[j] for v in initial)%p for j in range(2))
            if last==(0,0):
                continue
            edges=initial+(last,)
            if not any(det(edges[0],v)%p for v in edges[1:]):
                continue
            count+=1
            J=jacobian(edges)
            dim=n-rank(J,p)
            assert dim<=2
            triangle=(n%3==0 and det(edges[0],edges[1])%p!=0
                      and all(sum(edges[j][k] for j in range(3))%p==0 for k in range(2))
                      and all(edges[r]==edges[r%3] for r in range(n)))
            assert (dim==2)==triangle
            dims[dim]+=1
            A=[list(col) for col in zip(*J)]
            A += [[int(i==0) for i in range(n)], [int(i==1) for i in range(n)]]
            rhs=[0]*(len(A)-1)+[1]
            exists=rank(A,p)==rank([row+[b] for row,b in zip(A,rhs)],p)
            lambdas=[0,1]; pos=tuple((edges[0][j]+edges[1][j])%p for j in range(2))
            criterion=True
            for r in range(2,n):
                t=scalar_multiple(symmetric(edges[1],pos,p),symmetric(edges[r-1],edges[r],p),p)
                if t is None:
                    criterion=False
                    break
                lambdas.append(t)
                pos=tuple((pos[j]+edges[r][j])%p for j in range(2))
            assert criterion==exists
            if exists:
                normalized+=1
                assert all(sum(lambdas[r]*J[r][j] for r in range(n))%p==0 for j in range(2*(n-1)))
                pos=(0,0)
                for r in range(n):
                    assert (lambdas[r]==0)==(pos==(0,0))
                    pos=tuple((pos[j]+edges[r][j])%p for j in range(2))
        reports.append({'field':p,'n':n,'closed_spanning_nonzero_edge_lists':count,
                        'cotangent_dimensions':dict(sorted(dims.items())),
                        'normalized_zero_relations':normalized})

# Integral projective frame, checked independently by all maximal minors.
frame=[s.Matrix(v) for v in [(0,0,1),(0,1,0),(1,0,0),(1,-1,1)]]
frame_dets=[s.Matrix.hstack(*t).det() for t in combinations(frame,3)]
assert set(frame_dets)<={-1,1}

# Recover the pentagon equation from raw edge determinants.
f=s.symbols('f0:5'); x,y,xx,yy=s.symbols('x y xx yy')
points=[s.Matrix(v) for v in [(0,0),(1,0),(x,y),(xx,yy),(0,f[0])]]
edges=[points[(i+1)%5]-points[i] for i in range(5)]
areas=[s.expand(det(edges[i-1],edges[i])) for i in range(5)]
eq2=s.expand((areas[2]-f[2]).subs({y:f[1],xx:f[4]/f[0]}))
eq3=s.expand((areas[3]-f[3]).subs({y:f[1],xx:f[4]/f[0]}))
yt=s.solve(eq3-eq2,yy)[0]
poly=s.factor(eq2.subs(yy,yt))
gamma=f[0]-f[1]+f[2]-f[3]+f[4]
assert s.expand(poly-(f[0]*x*x-gamma*x+f[4]-f[3]-f[1]*f[4]/f[0]))==0
disc=s.discriminant(poly,x)
cyclic=sum(t*t for t in f)-2*sum(f[i]*f[(i+1)%5] for i in range(5))+2*sum(f[i]*f[(i+2)%5] for i in range(5))
assert s.expand(disc-cyclic)==0

nine=[(0,0),(1,0),(1,1),(2,2),(2,3),(4,6),(4,7),(8,14),(8,15)]
edges=[tuple(nine[(i+1)%9][j]-nine[i][j] for j in range(2)) for i in range(9)]
J=s.Matrix(jacobian(edges)); lam=s.Matrix([[0,1,1,2,1,2,1,2,-1]])
assert lam*J==s.zeros(1,16) and 9-J.rank()==1

out={'finite_checks':reports,'total_lists':sum(r['closed_spanning_nonzero_edge_lists'] for r in reports),
     'projective_frame_determinants':list(map(int,frame_dets)),
     'pentagon_quadratic_and_cyclic_discriminant':'derived from raw determinants',
     'nine_vertex_relation_dimension':1,
     'scope':'independent finite and symbolic checks; complete conceptual proofs separately audited'}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
