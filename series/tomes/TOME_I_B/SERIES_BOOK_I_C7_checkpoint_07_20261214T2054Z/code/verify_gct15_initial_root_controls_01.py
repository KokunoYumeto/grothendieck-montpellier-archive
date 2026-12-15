#!/usr/bin/env python3
"""Root rational elimination of the fresh INITIAL controls, before its code."""
from pathlib import Path
from datetime import datetime,timezone
from fractions import Fraction
from collections import Counter,defaultdict
from math import factorial
from hashlib import sha256
import ast,json

B=Path(__file__).resolve().parents[1]
helper=B/'code/verify_gct_padded_geometry_root_01.py'
tree=ast.parse(helper.read_text());prefix=[]
for node in tree.body:
    if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='support' for t in node.targets):break
    prefix.append(node)
ns={'__file__':str(helper),'__name__':'root_old_geometry_definitions'}
exec(compile(ast.Module(body=prefix,type_ignores=[]),str(helper),'exec'),ns)

def rref_kernel(rows,width):
    a=[[Fraction(x) for x in row] for row in rows]
    pivots=[];rank=0
    for col in range(width):
        pivot=next((j for j in range(rank,len(a)) if a[j][col]),None)
        if pivot is None:continue
        a[rank],a[pivot]=a[pivot],a[rank]
        v=a[rank][col]
        a[rank]=[x/v for x in a[rank]]
        row=a[rank]
        nz=[j for j,x in enumerate(row) if x]
        for j in range(len(a)):
            if j==rank or not a[j][col]:continue
            scale=a[j][col]
            for k in nz:a[j][k]-=scale*row[k]
        pivots.append(col);rank+=1
        if rank==len(a):break
    free=[j for j in range(width) if j not in pivots]
    kernel=[]
    for col in free:
        v=[Fraction(0)]*width;v[col]=1
        for i,p in enumerate(pivots):v[p]=-a[i][col]
        kernel.append(v)
    for v in kernel:assert all(sum(Fraction(x)*y for x,y in zip(row,v))==0 for row in rows)
    return rank,kernel

def control(n,d,weight,s,expected):
    basis=ns['symmetric_basis'](n,d,weight)
    rowmap=defaultdict(dict)
    for col,monomial in enumerate(basis):
        for factor,count in Counter(monomial).items():
            for i in range(len(weight)-1):
                if factor[i+1]==0:continue
                changed=list(factor);changed[i]+=1;changed[i+1]-=1
                output=list(monomial);output.remove(factor);output.append(tuple(changed))
                key=(i,tuple(sorted(output)))
                rowmap[key][col]=rowmap[key].get(col,0)+count*factor[i+1]
    keys=sorted(rowmap)
    rows=[[rowmap[k].get(j,0) for j in range(len(basis))] for k in keys]
    rank,kernel=rref_kernel(rows,len(basis))
    forbidden=[j for j,monomial in enumerate(basis) if any(f[0]<n-s for f in monomial)]
    coefficients=[]
    for monomial in basis:
        coefficient=Fraction(1)
        for factor in monomial:
            if factor[0]<n-s:coefficient=Fraction(0);break
            coefficient*=Fraction(factorial(s)*factorial(factor[0]),factorial(n)*factorial(factor[0]-n+s))
        coefficients.append(coefficient)
    images=[[c*x for c,x in zip(coefficients,v)] for v in kernel]
    image_rank,_=rref_kernel(images,len(basis))
    assert (len(basis),rank,len(kernel),image_rank,len(forbidden))==expected
    return dict(n=n,d=d,lambda_partition=weight,s=s,weight_dimension=len(basis),raising_rank=rank,
                highest_weight_dimension=len(kernel),restriction_rank=image_rank,
                forbidden_indices=forbidden,basis=basis,
                kernels=[[str(x) for x in v] for v in kernel],
                restriction_coefficients=[str(x) for x in coefficients],
                all_forbidden_coordinates_zero=all(v[j]==0 for v in kernel for j in forbidden),
                method='Root monomial enumeration and sparse root derivations; newly written exact Fraction row elimination, no author code or output read')

controls=[
 control(6,4,(20,4,0,0),4,(5,3,2,2,0)),
 control(6,4,(18,4,2,0),4,(25,23,2,2,3)),
 control(6,4,(17,4,2,1),4,(76,75,1,1,13)),
 control(5,5,(19,3,2,1),3,(50,50,0,0,13)),
 control(8,5,(32,4,2,2),4,(239,237,2,2,48)),
]
assert all(c['all_forbidden_coordinates_zero'] for c in controls)
negative_basis=ns['symmetric_basis'](2,3,(2,2,2,0))
# Its complete values are derived rather than read from the reader's output.
rows=defaultdict(dict)
for col,monomial in enumerate(negative_basis):
    for factor,count in Counter(monomial).items():
        for i in range(3):
            if factor[i+1]:
                f=list(factor);f[i]+=1;f[i+1]-=1
                target=list(monomial);target.remove(factor);target.append(tuple(f))
                k=(i,tuple(sorted(target)));rows[k][col]=rows[k].get(col,0)+count*factor[i+1]
matrix=[[rows[k].get(j,0) for j in range(len(negative_basis))] for k in sorted(rows)]
rank,kernel=rref_kernel(matrix,len(negative_basis))
assert len(kernel)==1
allowed=[j for j,m in enumerate(negative_basis) if all(f[0]>=1 for f in m)]
assert all(v[j]==0 for v in kernel for j in allowed)
negative={'n':2,'d':3,'lambda_partition':(2,2,2,0),'s':1,
          'weight_dimension':len(negative_basis),'raising_rank':rank,'highest_weight_dimension':1,
          'restriction_rank':0,'basis':negative_basis,'kernels':[[str(x) for x in v] for v in kernel]}
initial=B/'records/independent/GCT_PADDED_MULTI_SECANT_SECOND_REVIEW_15/INITIAL.md'
record={'verified_at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS',
        'credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root; effort not exposed',
        'exposure':'Fresh INITIAL read in full, including expected values. Its code and output JSON were not read before this program. Root had already supplied the candidate and read the first proof and first author code; no independent discovery claimed.',
        'initial_sha256':sha256(initial.read_bytes()).hexdigest(),
        'code_sha256':sha256(Path(__file__).read_bytes()).hexdigest(),
        'old_root_helper_sha256':sha256(helper.read_bytes()).hexdigest(),
        'support_controls':controls,'negative_control':negative,
        'uniform_proof_from_finite_tests':False,'central_admission':False,'strict_movement_added':0}
target=B/'records/GCT15_INITIAL_ROOT_CONTROLS_01.json'
with target.open('x') as f:json.dump(record,f,ensure_ascii=False,indent=2);f.write('\n')
target.chmod(0o444)
print(json.dumps({'status':'PASS','path':str(target),'sha256':sha256(target.read_bytes()).hexdigest(),
                 'positive_controls':5,'negative_controls':1}))
