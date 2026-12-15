#!/usr/bin/env python3
"""Root controls for the tail-bound candidate before opening its proof or code."""
from pathlib import Path
from datetime import datetime,timezone
from fractions import Fraction
from collections import Counter,defaultdict
from math import comb,factorial
from hashlib import sha256
import ast,importlib.util,json,sys
sys.dont_write_bytecode=True
B=Path(__file__).resolve().parents[1]
helper=B/'code/verify_gct_degree_ten_root_candidate_01.py'
spec=importlib.util.spec_from_file_location('old_root_cycles',helper)
h=importlib.util.module_from_spec(spec);spec.loader.exec_module(h)

def chow(q):
    g=h.ceildiv(comb(q+3,3),4)
    return 3*(q-1)*(1+(q-1)*g)-g+1
def beta(q):return 6 if q==5 else chow(q)

m,n,d=150,487,11
lam=(5031,263,53,10);mu=(1324,263,53,10)
first,b,a,c4=lam
npar,nptable=h.Npar(m)
ts={str(j):h.T(m,j,lam[j-1]) for j in (2,3,4)}
t=first-d*(n-m);b2=2+(m-1)//h.ceildiv(d,2)
center=1+(b-1)*h.ceildiv(min(d,(b+a+c4)//2),2)
box=m*d-b;c=max(c4,h.Q(m)+1);u=min(b,box-c-4);tailcap=min(box,u+a+c4)
branchcenter=1+(u-1)*h.ceildiv(min(d,tailcap//2),2)
tail=sum(lam[1:]);rho=min(lam[1],tail//2)
oldtable={q:1+h.ceildiv(d,q)*(max(lam[1],beta(q))-1) for q in range(5,d+1)}
newtable={q:1+h.ceildiv(d,q)*(max(rho,beta(q))-1) for q in range(5,d+1)}
q=5;r=h.ceildiv(d,q);s=max(rho,beta(q));threshold=1+r*(s-1)
checks={
 'm_at_least_17':m>=17,'n_at_least_m':n>=m,'dimension':n*n>2*m*m-m+1,
 'd_at_least_11':d>=11,'lambda_partition':sum(lam)==n*d and all(lam[i]>=lam[i+1] for i in range(3)),
 'mu_partition':sum(mu)==m*d and all(mu[i]>=mu[i+1] for i in range(3)),
 'below_Npar':n<npar,'fourth_row':c4>=4,'third_row':a>=h.Q(n)+1,
 'below_all_T':all(n<x[0] for x in ts.values()),'padding_t':t>=4,
 'padding_t_plus_fourth':t+c4>=h.Q(m)+5,
 'padding_combined':t>=4+max(b2-a,0)+max(h.Q(m)+1-c4,0),
 'below_centered':n<center,'below_full_degree_chow':n<chow(d),
 'branch_c_at_most_a':c<=a,'branch_u_at_least_a':u>=a,'branch_centered':m<branchcenter,
 'horizontal_strip':all(lam[i]>=mu[i]>=lam[i+1] for i in range(3)) and lam[3]>=mu[3],
 'branch_lower_rows':mu[3]>=4 and mu[2]>=h.Q(m)+1,
 'branch_exact_box':a<=mu[1]<=b and c<=mu[2]<=a and 4<=mu[3]<=c4 and m*d-first<=sum(mu[1:])<=box,
 'ninth_filter':n<chow(h.ceildiv(d,2)),
 'tenth_filter':n<min(oldtable.values()),
 'seed_scope':s>=beta(q),'degree_scope':d<=r*q,
 'tail_detection_scope':tail<=2*s+1,'matrix_scope':n>=threshold,
 'new_minimum_attained':threshold==min(newtable.values()),
 'new_boundary_exact':n==threshold,'new_scope_strict':min(newtable.values())<min(oldtable.values()),
}
assert all(checks.values()),checks
mult,terms=h.multiplicity(d,n,lam)
assert mult==17948594672198410475317
assert (tail,rho,min(oldtable.values()),min(newtable.values()))==(326,163,787,487)

# Load only the older root definitions; neither candidate author file is read.
geom=B/'code/verify_gct_padded_geometry_root_01.py'
tree=ast.parse(geom.read_text());prefix=[]
for node in tree.body:
    if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='support' for t in node.targets):break
    prefix.append(node)
gn={'__file__':str(geom),'__name__':'old_root_geometry_only'}
exec(compile(ast.Module(body=prefix,type_ignores=[]),str(geom),'exec'),gn)
elim=B/'code/verify_gct15_initial_root_controls_01.py'
tree=ast.parse(elim.read_text())
nodes=[x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name=='rref_kernel']
en={'Fraction':Fraction};exec(compile(ast.Module(body=nodes,type_ignores=[]),str(elim),'exec'),en)

def control(inner,outer,parts,support):
    weight=(inner*outer-sum(parts),*parts)
    basis=gn['symmetric_basis'](inner,outer,weight)
    rows=defaultdict(dict)
    for col,mon in enumerate(basis):
        for f,count in Counter(mon).items():
            for i in range(3):
                if f[i+1]:
                    out=list(f);out[i]+=1;out[i+1]-=1
                    nxt=list(mon);nxt.remove(f);nxt.append(tuple(out))
                    key=(i,tuple(sorted(nxt)))
                    rows[key][col]=rows[key].get(col,0)+count*f[i+1]
    matrix=[[rows[k].get(j,0) for j in range(len(basis))] for k in sorted(rows)]
    rank,kernel=en['rref_kernel'](matrix,len(basis))
    diagonal=[]
    for mon in basis:
        v=Fraction(1)
        for f in mon:
            if f[0]<inner-support:v=Fraction(0);break
            v*=Fraction(factorial(support)*factorial(f[0]),factorial(inner)*factorial(f[0]-inner+support))
        diagonal.append(v)
    images=[[a*b for a,b in zip(v,diagonal)] for v in kernel]
    image_rank,_=en['rref_kernel'](images,len(basis))
    condition=sum(parts)<=2*support+1
    if condition:assert image_rank==len(kernel),(inner,outer,weight,support)
    return {'n':inner,'d':outer,'lambda':weight,'s':support,'tail':sum(parts),
            'tail_condition':condition,'weight_dimension':len(basis),'raising_rank':rank,
            'HW_dimension':len(kernel),'restriction_rank':image_rank,
            'basis':basis,'kernels':[[str(x) for x in v] for v in kernel],
            'restriction_factors':[str(x) for x in diagonal],
            'all_forbidden_HW_coordinates_zero':all(v[j]==0 for v in kernel for j,c in enumerate(diagonal) if c==0)}

cases=[(6,4,(4,1,0),2),(6,4,(4,2,1),3),(6,5,(5,2,0),3),
       (8,5,(5,1,1),3),(7,4,(4,2,0),3),(8,5,(5,2,2),4)]
controls=[control(*args) for args in cases]
negative=control(2,3,(2,2,0),1)
assert not negative['tail_condition'] and negative['HW_dimension']==1 and negative['restriction_rank']==0
record={
 'verified_at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS',
 'credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root','effort':'non exposé ; aucune inférence',
 'exposure':'Only the author status message was read: proposed tail inequality, stated odd-block injection route, supplied witness and expected multiplicity. No TAIL_DETECTION proof, code, output or new literature was opened before this program. Root already knew the earlier padded-secant proofs and wrote the reused exact arithmetic and elimination. No independent discovery claim.',
 'witness':{'m':m,'n':n,'d':d,'lambda':lam,'mu':mu},'checks':checks,
 'values':{'Npar':npar,'Npar_table':nptable,'T_minimizers':ts,'Qm':h.Q(m),'Qn':h.Q(n),
           't':t,'b2':b2,'C_star':center,'box':box,'c':c,'u_star':u,'S_star':tailcap,
           'M_star':branchcenter,'B_d':chow(d),'B_half':chow(h.ceildiv(d,2)),
           'tail':tail,'rho':rho,'q':q,'r':r,'s':s,'H5_table':oldtable,'H_tail_table':newtable},
 'ambient_multiplicity':mult,'alternant_terms':terms,'signed_cycle_terms':24*56,
 'support_controls':controls,'negative_control':negative,
 'permanent_multiplicity':'unknown','uniform_tail_lemma_proved_by_finite_controls':False,
 'central_admission':False,'strict_movement_added':0,
 'code_sha256':sha256(Path(__file__).read_bytes()).hexdigest(),
 'helpers':[{'path':str(p),'sha256':sha256(p.read_bytes()).hexdigest()} for p in [helper,geom,elim]],
}
target=B/'records/GCT_TAIL_CANDIDATE_ROOT_CONTROLS_01.json'
assert not target.exists()
target.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n');target.chmod(0o444)
print(json.dumps({'status':'PASS','sha256':sha256(target.read_bytes()).hexdigest(),'path':str(target),
                  'checks':len(checks),'controls':[{k:c[k] for k in ['n','d','lambda','s','weight_dimension','HW_dimension','restriction_rank']} for c in controls]},ensure_ascii=False,indent=2))
