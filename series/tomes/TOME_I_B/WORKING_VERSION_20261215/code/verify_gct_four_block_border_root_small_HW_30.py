#!/usr/bin/env python3
"""Exact complete small HW control on the minimal four-block border."""
from pathlib import Path
from datetime import datetime,timezone
from fractions import Fraction
from collections import Counter,defaultdict
from math import factorial
from hashlib import sha256
import ast,json,sys
sys.dont_write_bytecode=True
B=Path(__file__).resolve().parents[1];R=B/'records'
geometry=B/'code/verify_gct_padded_geometry_root_01.py'
nodes=[]
for node in ast.parse(geometry.read_text()).body:
    if isinstance(node,ast.Assign) and any(isinstance(z,ast.Name) and z.id=='support' for z in node.targets):break
    nodes.append(node)
gn={'__file__':str(geometry),'__name__':'old_root_definitions'}
exec(compile(ast.Module(body=nodes,type_ignores=[]),str(geometry),'exec'),gn)
elimination=B/'code/verify_gct15_initial_root_controls_01.py'
nodes=[n for n in ast.parse(elimination.read_text()).body if isinstance(n,ast.FunctionDef) and n.name=='rref_kernel']
en={'Fraction':Fraction};exec(compile(ast.Module(body=nodes,type_ignores=[]),str(elimination),'exec'),en)
out=R/'GCT_FOUR_BLOCK_BORDER_ROOT_SMALL_HW_30.json';assert not out.exists()
started=datetime.now(timezone.utc).isoformat();controls=[]
for n,d,tail,s in [(5,5,(5,4,4),3)]:
    weight=(n*d-sum(tail),*tail)
    basis=gn['symmetric_basis'](n,d,weight);rows=defaultdict(dict)
    for col,mon in enumerate(basis):
        for f,count in Counter(mon).items():
            for i in range(3):
                if f[i+1]:
                    z=list(f);z[i]+=1;z[i+1]-=1
                    nxt=list(mon);nxt.remove(f);nxt.append(tuple(z));key=(i,tuple(sorted(nxt)))
                    rows[key][col]=rows[key].get(col,0)+count*f[i+1]
    rowkeys=sorted(rows);matrix=[[rows[k].get(j,0) for j in range(len(basis))] for k in rowkeys]
    rank,kernel=en['rref_kernel'](matrix,len(basis))
    factors=[]
    for mon in basis:
        v=Fraction(1)
        for f in mon:
            if f[0]<n-s:v=Fraction(0);break
            v*=Fraction(factorial(s)*factorial(f[0]),factorial(n)*factorial(f[0]-n+s))
        factors.append(v)
    images=[[x*y for x,y in zip(v,factors)] for v in kernel]
    image_rank,_=en['rref_kernel'](images,len(basis))
    assert len(kernel)==len(basis)-rank and image_rank==len(kernel)>0
    assert all(sum(Fraction(c)*v[j] for j,c in row.items())==0 for v in kernel for row in rows.values())
    assert tail[2]>0 and tail[0]<=2*s+1 and tail[0]+tail[1]<=3*s and sum(tail)==4*s+1
    assert sum(tail)>3*s+1
    entry={'n':n,'d':d,'lambda':weight,'s':s,'tail':tail,
           'weight_basis':basis,'raising_row_basis':rowkeys,
           'raising_matrix_entries':[[i,j,c] for i,k in enumerate(rowkeys) for j,c in sorted(rows[k].items())],
           'weight_dimension':len(basis),'raising_rank':rank,'HW_dimension':len(kernel),
           'full_rational_HW_basis':[[str(x) for x in v] for v in kernel],
           'restriction_diagonal':[str(x) for x in factors],
           'all_restriction_images':[[str(x) for x in v] for v in images],
           'restriction_rank':image_rank,'all_raising_equations_rechecked':True,
           'minimal_four_block_border':True,'b4_vanishes_by_det4_tensor_standard_S4':True,'outside_three_row_total_range':True}
    controls.append(entry)
    print(json.dumps({k:entry[k] for k in ['n','d','lambda','s','weight_dimension','HW_dimension','restriction_rank']}),flush=True)
record={'started_at_utc':started,'finished_at_utc':datetime.now(timezone.utc).isoformat(),
        'status':'PASS','central_admission':False,'strict_movement_added':0,'controls':controls,
        'exposure':'Root knows its own four-block and minimal-border proofs, its own character witness, FINAL23 and primary sources. Reader28 announced multiplicity2 and rank2 at this specific point before this code was written; no reader28 matrix, basis, proof file or program has been opened. This is a targeted separate implementation using only older root definitions, not an unexposed calculation.',
        'helpers':[{'path':str(p),'bytes':p.stat().st_size,'sha256':sha256(p.read_bytes()).hexdigest()} for p in [geometry,elimination]],
        'code_sha256':sha256(Path(__file__).read_bytes()).hexdigest(),
        'finite_controls_prove_uniform_theorem':False}
out.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n');out.chmod(0o444)
print(json.dumps({'path':str(out),'sha256':sha256(out.read_bytes()).hexdigest(),'controls':len(controls)}),flush=True)
