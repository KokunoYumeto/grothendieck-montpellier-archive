#!/usr/bin/env python3
"""Targeted controls from monomials and SymPy kernels, before author code.

Root has read GCT14 INITIAL and knows its displayed answers; root suggested the
geometric construction. This is a distinct implementation, not blind discovery.
"""
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter, defaultdict
from itertools import product
from hashlib import sha256
import json
import sympy as sp

B = Path(__file__).resolve().parents[1]
begun = datetime.now(timezone.utc).isoformat()

def exponent_vectors(n, weight):
    ans = []
    for tail in product(*(range(min(n,a)+1) for a in weight[1:])):
        first = n-sum(tail)
        if 0 <= first <= weight[0]:
            ans.append((first,)+tail)
    return sorted(ans)

def symmetric_basis(n, d, weight):
    factors = exponent_vectors(n, weight)
    ans = []
    def visit(start, left, residual, chosen):
        if not left:
            if not any(residual): ans.append(tuple(chosen))
            return
        for j in range(start,len(factors)):
            f = factors[j]
            if all(f[i]<=residual[i] for i in range(len(weight))):
                after = tuple(residual[i]-f[i] for i in range(len(weight)))
                visit(j,left-1,after,chosen+[f])
    visit(0,d,tuple(weight),[])
    return ans

def support_control(n,d,weight,expected):
    basis=symmetric_basis(n,d,weight)
    rows=defaultdict(dict)
    for col,monomial in enumerate(basis):
        for factor,count in Counter(monomial).items():
            for i in range(len(weight)-1):
                if not factor[i+1]: continue
                changed=list(factor)
                changed[i]+=1;changed[i+1]-=1
                target=list(monomial);target.remove(factor);target.append(tuple(changed))
                row=(i,tuple(sorted(target)))
                rows[row][col]=rows[row].get(col,0)+count*factor[i+1]
    row_keys=sorted(rows)
    matrix=sp.MutableSparseMatrix(len(rows),len(basis),{})
    for i,key in enumerate(row_keys):
        for col,a in rows[key].items():matrix[i,col]=a
    kernels=matrix.nullspace()
    forbidden=[j for j,m in enumerate(basis) if any(sum(f[1:])>weight[1] for f in m)]
    allowed=[j for j in range(len(basis)) if j not in forbidden]
    assert all(v[j]==0 for v in kernels for j in forbidden)
    restricted=sp.Matrix([[v[j] for v in kernels] for j in allowed])
    rank=restricted.rank()
    assert (len(basis),len(forbidden),len(kernels),rank)==expected
    bad=forbidden[0]
    derivative=[(i,str(matrix[i,bad])) for i in range(matrix.rows) if matrix[i,bad]]
    assert derivative
    return {'n':n,'d':d,'lambda':weight,'weight_dimension':len(basis),
            'raising_matrix_rows':len(rows),'forbidden_monomials':len(forbidden),
            'highest_weight_dimension':len(kernels),'restriction_rank':rank,
            'basis':basis,'kernels':[[str(a) for a in v] for v in kernels],
            'negative_control':{'monomial':basis[bad],'nonzero_raising_entries':derivative},
            'method':'Direct symmetric monomials; simple root derivations; SymPy rational nullspace and rank'}

support=[support_control(3,3,(5,2,2),(7,2,1,1)),
         support_control(3,4,(6,2,2,2),(43,26,1,1)),
         support_control(8,5,(32,4,2,2),(239,48,2,2))]

geometry=[]
for r,s in [(1,2),(2,2),(3,2),(2,3),(3,3),(2,4)]:
    N=1+r*(s-1)
    x,t=sp.symbols('x t')
    edges=sp.symbols('a0:'+str(r*s))
    M=sp.zeros(N)
    for j in range(N):M[j,j]=x
    M[0,0]=t*x
    products=[]
    for i in range(r):
        vertices=[0]+[1+i*(s-1)+j for j in range(s-1)]
        prod=sp.Integer(1)
        for j in range(s):
            value=edges[i*s+j]
            prod*=value
            M[vertices[j],vertices[(j+1)%s]]=value*((-1)**(s-1) if j==s-1 else 1)
        products.append(prod)
    determinant=sp.expand(M.det(method='berkowitz'))
    expected=sp.expand(x**(N-s)*(t*x**s+sum(products)))
    assert determinant==expected
    assert sp.expand(determinant.subs(t,0))==sp.expand(x**(N-s)*sum(products))
    assert sp.expand(determinant.subs(t,1))==sp.expand(x**(N-s)*(x**s+sum(products)))
    wrong=expected+sp.prod(edges)
    assert sp.expand(determinant-wrong)!=0
    geometry.append({'r':r,'s':s,'N':N,'determinant':str(determinant),
                     'identity_for_variable_root_diagonal':True,
                     'tau_zero_and_one':True,'false_extra_product_rejected':True,
                     'method':'Symbolic Berkowitz determinant over distinct edge variables'})

out={'started_at_utc':begun,'verified_at_utc':datetime.now(timezone.utc).isoformat(),
     'credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_I / TOME_I_B; /root',
     'reasoning_effort':'not exposed; not inferred','status':'PASS',
     'exposure':'Author INITIAL read fully and expected answers known. Author geometry/witness code and output JSON not opened before this implementation. Root suggested the geometric candidate.',
     'initial_sha256':sha256((B/'records/independent/GCT_PADDED_MULTI_SECANT_REVIEW_14/INITIAL.md').read_bytes()).hexdigest(),
     'code_sha256':sha256(Path(__file__).read_bytes()).hexdigest(),
     'sympy_version':sp.__version__,'support_controls':support,'determinant_controls':geometry,
     'uniform_theorem_proved_by_these_tests':False,'central_admission':False}
p=B/'records/GCT_PADDED_GEOMETRY_ROOT_CONTROLS_01.json'
with p.open('x') as f:json.dump(out,f,ensure_ascii=False,indent=2);f.write('\n')
p.chmod(0o444)
print(json.dumps({'status':'PASS','path':str(p),'sha256':sha256(p.read_bytes()).hexdigest(),
                  'support_cases':len(support),'symbolic_determinants':len(geometry)}))
