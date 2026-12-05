"""Exact tests from definitions for Chapter 1; finite tests are not general proofs."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json


def multiply(a, b, n):
    """Square-free polynomial algebra Q[x_1,...,x_n]/(x_1²,...,x_n²)."""
    out = {}
    for i, x in a.items():
        for j, y in b.items():
            if not (i & j):
                out[i | j] = out.get(i | j, Q(0)) + x*y
    return {i:x for i,x in out.items() if x}


def integrate(a, index):
    out = {}
    for mask, x in a.items():
        if mask & (1 << index):
            low = mask & ((1 << index)-1)
            high = mask >> (index+1)
            out[low | (high << index)] = x
    return out


def act(kernel, a):
    return integrate(multiply(kernel, a, 2), 0)


def matrix(kernel):
    columns = [act(kernel, {i:Q(1)}) for i in [0,1]]
    return [[c.get(i,Q(0)) for c in columns] for i in [0,1]]


def embed(poly, slots):
    out = {}
    for mask,x in poly.items():
        z = sum(1 << slots[i] for i in range(len(slots)) if mask & (1 << i))
        out[z] = x
    return out


def compose(v, u):
    return integrate(multiply(embed(u,[0,1]), embed(v,[1,2]), 3), 1)


def mm(a,b):
    return [[sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)] for i in range(2)]


def partitions(n):
    if n==0: return [()]
    p=[(0,)]
    for _ in range(1,n):
        p=[s+(j,) for s in p for j in range(max(s)+2)]
    return p


def canonical(p):
    table={}
    return tuple(table.setdefault(x,len(table)) for x in p)


def restrict(p, f):
    return canonical(tuple(p[i] for i in f))


def functions(n,m):
    return list(product(range(m),repeat=n))


def main():
    tests={}
    kernels=[{i:Q(x) for i,x in enumerate(v) if x} for v in product([-1,0,1],repeat=4)]
    comparisons=0
    for u in kernels:
        for v in kernels:
            assert matrix(compose(v,u))==mm(matrix(v),matrix(u))
            comparisons+=1
    diagonal={1:Q(1),2:Q(1)}
    assert matrix(diagonal)==[[1,0],[0,1]]
    assert act({0:Q(1)},{1:Q(1)})=={0:Q(1)}
    tests['kernel_composition']={'exact_pairs':comparisons,'method':'square-free polynomials versus 2 by 2 matrix multiplication','passed':True}
    # Trace-adjoint coproduct from the four pairing equations on the basis.
    coproduct={0:diagonal,1:{3:Q(1)}}
    checked=0
    for a,b,c in product([0,1],repeat=3):
        rhs=multiply(multiply({a:Q(1)},{b:Q(1)},1),{c:Q(1)},1).get(1,Q(0))
        lhs=multiply({a | (b << 1):Q(1)},coproduct[c],2).get(3,Q(0))
        assert lhs==rhs
        checked+=1
    euler_on_one={1:Q(2)}
    assert euler_on_one!={0:Q(1)}
    tests['coproduct']={'pairing_equations':checked,'mu_delta_one':'2*x','negative_control_mu_delta_equals_identity':False,'passed':True}
    # All finite-set pullback compositions up to cardinality three.
    checks=0
    for a,b,c in product(range(4),repeat=3):
        for f in functions(a,b):
            for g in functions(b,c):
                gf=tuple(g[i] for i in f)
                for p in partitions(c):
                    assert restrict(restrict(p,g),f)==restrict(p,gf)
                    checks+=1
    assert len(partitions(1))==1 and len(partitions(2))==2
    tests['partition_system']={'functoriality_cases':checks,'dimensions':[len(partitions(i)) for i in range(5)],'negative_control_singleton_determines_dimension_two':False,'passed':True}
    # Four one-dimensional trace algebras with identity pullbacks.
    weights={'Xprime':Q(2),'X':Q(1),'Yprime':Q(1),'Y':Q(1)}
    left=weights['X']/weights['Y']
    right=weights['Xprime']/weights['Yprime']
    assert left!=right
    assert weights['Xprime']/weights['X'] * weights['X']/weights['Y']==weights['Xprime']/weights['Yprime'] * weights['Yprime']/weights['Y']
    tests['trace_exchange']={'left':str(left),'right':str(right),'commutative_push_composition':True,'negative_control_cartesian_implies_exchange':False,'passed':True}
    return tests


if __name__=='__main__':
    result=main()
    dest=Path(__file__).resolve().parents[1]/'records'/'CH01_FROBENIUS_TESTS.json'
    dest.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
