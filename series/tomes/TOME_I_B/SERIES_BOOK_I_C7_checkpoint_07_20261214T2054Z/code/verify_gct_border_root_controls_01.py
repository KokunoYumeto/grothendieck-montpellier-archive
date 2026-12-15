#!/usr/bin/env python3
"""Own border controls before first BORDER proof or code is opened."""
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
spec=importlib.util.spec_from_file_location('old_root_border_cycles',helper)
h=importlib.util.module_from_spec(spec);spec.loader.exec_module(h)
def chow(q):
    g=h.ceildiv(comb(q+3,3),4)
    return 3*(q-1)*(1+(q-1)*g)-g+1
def beta(q):return 6 if q==5 else chow(q)

m,n,d=150,484,11
lam=(4998,263,53,10);mu=(1324,263,53,10)
first,b,a,c4=lam
npar,nptable=h.Npar(m)
ts={str(j):h.T(m,j,lam[j-1]) for j in (2,3,4)}
t=first-d*(n-m);b2=2+(m-1)//h.ceildiv(d,2)
center=1+(b-1)*h.ceildiv(min(d,(b+a+c4)//2),2)
box=m*d-b;c=max(c4,h.Q(m)+1);u=min(b,box-c-4);tailcap=min(box,u+a+c4)
branchcenter=1+(u-1)*h.ceildiv(min(d,tailcap//2),2)
tail=sum(lam[1:]);rho=min(b,tail//2)
rho_border=min(b,tail//2-int(tail%2==0 and lam[2]>0))
oldtable={q:1+h.ceildiv(d,q)*(max(b,beta(q))-1) for q in range(5,d+1)}
tailtable={q:1+h.ceildiv(d,q)*(max(rho,beta(q))-1) for q in range(5,d+1)}
bordertable={q:1+h.ceildiv(d,q)*(max(rho_border,beta(q))-1) for q in range(5,d+1)}
q=5;r=h.ceildiv(d,q);s=max(rho_border,beta(q));threshold=1+r*(s-1)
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
 'tenth_filter':n<min(oldtable.values()),'tail_filter':n<min(tailtable.values()),
 'seed_scope':s>=beta(q),'degree_scope':d<=r*q,'s_at_least_two':s>=2,
 'border_equality':tail==2*s+2,'third_part_positive':lam[2]>0,
 'inner_scope':n>=s,'matrix_scope':n>=threshold,
 'new_minimum_attained':threshold==min(bordertable.values()),
 'new_boundary_exact':n==threshold,'new_scope_strict':min(bordertable.values())<min(tailtable.values()),
}
assert all(checks.values()),checks
mult,terms=h.multiplicity(d,n,lam)
assert mult==17948594672198410475317
assert (tail,rho,rho_border,min(oldtable.values()),min(tailtable.values()),min(bordertable.values()))==(326,163,162,787,487,484)

old=B/'code/verify_gct_tail_candidate_root_01.py'
tree=ast.parse(old.read_text()); selected=[];active=False
for node in tree.body:
    if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='geom' for t in node.targets):active=True
    if active and isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='cases' for t in node.targets):break
    if active:selected.append(node)
environment=dict(globals())
exec(compile(ast.Module(body=selected,type_ignores=[]),str(old),'exec'),environment)
cases=[(4,4,(4,2,0),2),(6,4,(4,2,0),2),(3,4,(3,3,0),2),
       (4,5,(5,2,1),3),(8,4,(6,2,0),3),
       (6,4,(6,0,0),2),(6,2,(6,0,0),2),(5,3,(6,0,0),2),
       (4,2,(4,0,0),1),(2,3,(2,2,0),1)]
controls=[]
for args in cases:
    z=environment['control'](*args)
    n0,d0,parts,s0=args;K=sum(parts)
    assert K==2*s0+2
    if s0>=2:
        expected_kernel=int(n0>=K and parts[1]==0 and d0>=2)
        assert z['HW_dimension']-z['restriction_rank']==expected_kernel,(args,z['HW_dimension'],z['restriction_rank'],expected_kernel)
        z['predicted_HW_kernel_dimension']=expected_kernel
    else:
        assert z['HW_dimension']==1 and z['restriction_rank']==0
        z['negative_control']='excluded s=1; quadratic or cubic kernel'
    controls.append(z)

out=B/'records/GCT_BORDER_ROOT_CONTROLS_01.json';assert not out.exists()
record={
 'recorded_at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS',
 'credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root','effort':'not exposed; not inferred',
 'exposure':'Own BORDER pre-proof was frozen before opening author INITIAL/FINAL/code. Author status supplied the proposed classification, s=1 exception, witness and expected multiplicity. First BORDER seal and manifest hashes were verified, but no first mathematical proof or code opened before this program. Prior TAIL proofs and root controls are known. No independent discovery claim.',
 'witness':{'m':m,'n':n,'d':d,'lambda':lam,'mu':mu},'checks':checks,
 'values':{'Npar':npar,'Npar_table':nptable,'T_minimizers':ts,'Qm':h.Q(m),'Qn':h.Q(n),
           't':t,'b2':b2,'C_star':center,'box':box,'c':c,'u_star':u,'S_star':tailcap,
           'M_star':branchcenter,'B_d':chow(d),'B_half':chow(h.ceildiv(d,2)),
           'tail':tail,'rho_tail':rho,'rho_border':rho_border,'q':q,'r':r,'s':s,
           'H5_table':oldtable,'H_tail_table':tailtable,'H_border_table':bordertable},
 'ambient_multiplicity':mult,'alternant_terms':terms,'signed_cycle_terms':24*56,
 'complete_HW_controls':controls,'permanent_multiplicity':'unknown',
 'uniform_lemma_proved_by_finite_controls':False,'central_admission':False,'strict_movement_added':0,
 'helpers':[{'path':str(p),'sha256':sha256(p.read_bytes()).hexdigest()} for p in [helper,old,environment['geom'],environment['elim']]],
 'preproof_sha256':sha256((B/'records/GCT_BORDER_ROOT_PRECOMPARISON_01.md').read_bytes()).hexdigest(),
 'code_sha256':sha256(Path(__file__).read_bytes()).hexdigest()}
with out.open('x') as f:json.dump(record,f,ensure_ascii=False,indent=2);f.write('\n')
out.chmod(0o444)
print(json.dumps({'path':str(out),'sha256':sha256(out.read_bytes()).hexdigest(),'status':'PASS','checks':len(checks),
 'controls':[{k:z[k] for k in ['n','d','lambda','s','weight_dimension','HW_dimension','restriction_rank']} for z in controls]},ensure_ascii=False))
