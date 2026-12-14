#!/usr/bin/env python3
"""Exact all-degree module certificates for the independently enumerated tables.

No input from a project proof or a source checker is used.  A table defines
the contracted rational algebra, and its displayed row words define U.
We construct Ae -> U and test its kernel by splitting the canonical free
cover A tensor_Q N -> N.  A saved section is an exact projectivity witness.
All arithmetic is Python's fractions.Fraction; no numerical rank is used.
"""
from fractions import Fraction as Q
from collections import Counter
from pathlib import Path
import json
from row_targets import aug, kind

HERE = Path(__file__).resolve().parent

def zero(m, n):
    return [[Q(0) for _ in range(n)] for _ in range(m)]

def identity(n):
    return [[Q(i == j) for j in range(n)] for i in range(n)]

def transpose(a):
    return [list(x) for x in zip(*a)]

def multiply(a, b):
    if not b:
        return [[] for _ in a]
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)]
            for row in a]

def rref(a, columns=None):
    a = [[Q(x) for x in row] for row in a]
    cols = len(a[0]) if a else 0
    if columns is None:
        columns = cols
    pivots = []
    for j in range(columns):
        p = next((i for i in range(len(pivots),len(a)) if a[i][j]),None)
        if p is None:
            continue
        k = len(pivots)
        a[k],a[p] = a[p],a[k]
        v = a[k][j]
        a[k] = [x/v for x in a[k]]
        for i in range(len(a)):
            if i != k and a[i][j]:
                v = a[i][j]
                a[i] = [x-v*y for x,y in zip(a[i],a[k])]
        pivots.append(j)
    return a,pivots

def column_basis(a):
    _,pivots = rref(a)
    return [[row[j] for j in pivots] for row in a]

def nullspace(a):
    rr,pivots = rref(a)
    n = len(a[0]) if a else 0
    free = [j for j in range(n) if j not in pivots]
    answer = zero(n,len(free))
    for k,j in enumerate(free):
        answer[j][k] = Q(1)
        for i,p in enumerate(pivots):
            answer[p][k] = -rr[i][j]
    return answer

def coordinates(basis, vectors):
    """The unique coordinates in a full-column-rank basis."""
    d = len(basis[0])
    q = len(vectors[0])
    rr,pivots = rref([x+y for x,y in zip(basis,vectors)],d)
    assert pivots == list(range(d))
    assert all(not x for row in rr[d:] for x in row[d:])
    result = [row[d:d+q] for row in rr[:d]]
    assert multiply(basis,result) == vectors
    return result

def solve_sparse(equations,n):
    """Solve sparse rational equations, setting free variables to zero."""
    pivots = {}
    for source,rhs in equations:
        row = {j:Q(x) for j,x in source.items() if x}
        rhs = Q(rhs)
        while row:
            j = min(row)
            if j not in pivots:
                c = row[j]
                pivots[j] = ({k:v/c for k,v in row.items()},rhs/c)
                break
            previous,value = pivots[j]
            c = row[j]
            for k,v in previous.items():
                row[k] = row.get(k,Q(0))-c*v
                if not row[k]:
                    del row[k]
            rhs -= c*value
        else:
            if rhs:
                return None
    answer = [Q(0)]*n
    for j in sorted(pivots,reverse=True):
        row,rhs = pivots[j]
        answer[j] = rhs-sum(v*answer[k] for k,v in row.items() if k != j)
    for row,rhs in equations:
        assert sum(Q(v)*answer[j] for j,v in row.items()) == rhs
    return answer

def serialize(x):
    if isinstance(x,Q):
        return str(x)
    if isinstance(x,list):
        return [serialize(v) for v in x]
    if isinstance(x,dict):
        return {k:serialize(v) for k,v in x.items()}
    return x

def certificate(rec):
    table = rec['table']
    n = rec['nonzero_elements']
    words = [tuple(map(int,s)) for s in rec['row_words'][1:]]
    matrices = [[[Q(x) for x in row] for row in aug(s)] for s in words]
    regular = []
    for a in range(1,n+1):
        matrix = zero(n,n)
        for b in range(1,n+1):
            if table[a][b]:
                matrix[table[a][b]-1][b-1] = Q(1)
        regular.append(matrix)
    e = [Q(0)]*n
    chosen = next((j for j,s in enumerate(words) if kind(s)=='idempotent'),None)
    if chosen is not None:
        if matrices[chosen][1][1] == 1:
            e[chosen] = Q(1)
        else:
            e[0] = Q(1)
            e[chosen] = Q(-1)
    else:
        chosen = next(j for j,s in enumerate(words) if kind(s)=='involution')
        e[0] = e[chosen] = Q(1,2)
    rho_e = [[sum(e[a]*matrices[a][i][j] for a in range(n))
              for j in range(2)] for i in range(2)]
    e_column = [[x] for x in e]
    square = [[sum(e[a]*multiply(regular[a],e_column)[i][0]
                   for a in range(n))] for i in range(n)]
    assert square == e_column
    assert multiply(rho_e,rho_e) == rho_e
    assert rho_e[1][1] == 1
    u = [[rho_e[i][1]] for i in range(2)]
    right_e = transpose([transpose(multiply(a,e_column))[0] for a in regular])
    projective = column_basis(right_e)
    p = len(projective[0])
    action_to_u = [[multiply(a,u)[i][0] for a in matrices] for i in range(2)]
    quotient = multiply(action_to_u,projective)
    assert len(rref(quotient)[1]) == 2
    kernel = multiply(projective,nullspace(quotient))
    d = len(kernel[0])
    result = {'index':rec['index'],'nonzero_elements':n,
              'projective_module_dimension':p,'kernel_dimension':d,
              'idempotent':e,'cyclic_vector':u,
              'projective_basis':projective,'map_to_row_module':quotient,
              'kernel_basis':kernel}
    if d == 0:
        result['kernel_projective'] = True
        result['kernel_actions'] = []
        result['free_cover_section'] = []
        return serialize(result)
    actions = [coordinates(kernel,multiply(a,kernel)) for a in regular]
    cover = [[actions[a][i][j] for a in range(n) for j in range(d)]
             for i in range(d)]
    # Free basis (a,j), first actor then kernel-basis coordinate.
    free_actions = []
    for a in range(n):
        matrix = zero(n*d,n*d)
        for b in range(n):
            c = table[a+1][b+1]
            if c:
                for j in range(d):
                    matrix[(c-1)*d+j][b*d+j] = Q(1)
        free_actions.append(matrix)
    equations = []
    for i in range(d):
        for j in range(d):
            equations.append(({r*d+j:cover[i][r] for r in range(n*d)
                               if cover[i][r]},Q(i==j)))
    for a in range(n):
        for r in range(n*d):
            for j in range(d):
                row = {}
                for t in range(n*d):
                    if free_actions[a][r][t]:
                        row[t*d+j] = row.get(t*d+j,Q(0))+free_actions[a][r][t]
                for k in range(d):
                    if actions[a][k][j]:
                        row[r*d+k] = row.get(r*d+k,Q(0))-actions[a][k][j]
                equations.append((row,Q(0)))
    answer = solve_sparse(equations,n*d*d)
    result['kernel_actions'] = actions
    result['free_cover'] = cover
    result['kernel_projective'] = answer is not None
    if answer is not None:
        section = [answer[r*d:(r+1)*d] for r in range(n*d)]
        assert multiply(cover,section) == identity(d)
        for a in range(n):
            assert multiply(free_actions[a],section) == multiply(section,actions[a])
        result['free_cover_section'] = section
    return serialize(result)

def main():
    data = json.loads((HERE/'quotient_tables.json').read_text())
    results = [certificate(rec) for rec in data['tables']]
    failures = [r['index'] for r in results if not r['kernel_projective']]
    summary = {'tables_checked':len(results),
               'projective_kernel_count':len(results)-len(failures),
               'nonprojective_kernel_indices':failures,
               'kernel_dimension_counts':dict(Counter(r['kernel_dimension'] for r in results)),
               'projective_dimension_bound_one_verified':not failures}
    output = {'summary':summary,'certificates':results}
    (HERE/'projective_certificates.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps(summary,indent=2))

if __name__ == '__main__':
    main()
