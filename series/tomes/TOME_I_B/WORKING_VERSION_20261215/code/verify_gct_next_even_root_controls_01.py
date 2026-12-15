#!/usr/bin/env python3
"""Own next-even controls before first GCT20 proof or code is opened. Adapted from the previously written root odd-border control; no author20 code imported."""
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
spec=importlib.util.spec_from_file_location('old_root_next_even_cycles',helper)
h=importlib.util.module_from_spec(spec);spec.loader.exec_module(h)
def chow(q):
    g=h.ceildiv(comb(q+3,3),4)
    return 3*(q-1)*(1+(q-1)*g)-g+1
def beta(q):return 6 if q==5 else chow(q)

m,n,d=150,484,11
lam=(4996,265,53,10);mu=(1322,265,53,10)
first,b,a,c4=lam
npar,nptable=h.Npar(m)
ts={str(j):h.T(m,j,lam[j-1]) for j in (2,3,4)}
t=first-d*(n-m);b2=2+(m-1)//h.ceildiv(d,2)
center=1+(b-1)*h.ceildiv(min(d,(b+a+c4)//2),2)
box=m*d-b;c=max(c4,h.Q(m)+1);u=min(b,box-c-4);tailcap=min(box,u+a+c4)
branchcenter=1+(u-1)*h.ceildiv(min(d,tailcap//2),2)
tail=sum(lam[1:]);rho=min(b,tail//2)
rho_border=min(b,tail//2-int(tail%2==0 and lam[2]>0))
rho_odd=min(b,tail//2-int((tail%2==0 and lam[2]>0) or (tail%2==1 and lam[3]>0)))
rho_next=min(rho_odd,tail//2-2 if tail%2==0 and lam[3]>0 else rho_odd)
oldtable={q:1+h.ceildiv(d,q)*(max(b,beta(q))-1) for q in range(5,d+1)}
tailtable={q:1+h.ceildiv(d,q)*(max(rho,beta(q))-1) for q in range(5,d+1)}
bordertable={q:1+h.ceildiv(d,q)*(max(rho_border,beta(q))-1) for q in range(5,d+1)}
oddtable={q:1+h.ceildiv(d,q)*(max(rho_odd,beta(q))-1) for q in range(5,d+1)}
nexttable={q:1+h.ceildiv(d,q)*(max(rho_next,beta(q))-1) for q in range(5,d+1)}
q=5;r=h.ceildiv(d,q);s=max(rho_next,beta(q));threshold=1+r*(s-1)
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
 'tenth_filter':n<min(oldtable.values()),'tail_filter':n<min(tailtable.values()),'even_border_filter':n<min(bordertable.values()),
 'seed_scope':s>=beta(q),'degree_scope':d<=r*q,'s_at_least_three':s>=3,
 'next_even_border_equality':tail==2*s+4,'fourth_part_positive':lam[3]>0,
 'inner_scope':n>=s,'matrix_scope':n>=threshold,
 'old_odd_border_filter':n<min(oddtable.values()),
 'new_minimum_attained':threshold==min(nexttable.values()),
 'new_boundary_exact':n==threshold,'new_scope_strict':min(nexttable.values())<min(oddtable.values()),
}
assert all(checks.values()),checks
mult,terms=h.multiplicity(d,n,lam)
assert mult==19230457487013713665271
assert (tail,rho,rho_border,rho_odd,rho_next,min(oldtable.values()),min(tailtable.values()),min(bordertable.values()),min(oddtable.values()),min(nexttable.values()))==(328,164,163,163,162,793,490,487,487,484)

old=B/'code/verify_gct_tail_candidate_root_01.py'
tree=ast.parse(old.read_text()); selected=[];active=False
for node in tree.body:
    if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='geom' for t in node.targets):active=True
    if active and isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='cases' for t in node.targets):break
    if active:selected.append(node)
environment=dict(globals())
exec(compile(ast.Module(body=selected,type_ignores=[]),str(old),'exec'),environment)
cases=[(5,4,(7,2,1),3),(5,4,(6,3,1),3),(5,4,(5,3,2),3),
       (6,4,(7,3,2),4),(6,3,(5,3,2),3),(4,4,(5,2,1),2)]
controls=[]
for j,args in enumerate(cases):
    z=environment['control'](*args)
    n0,d0,parts,s0=args;K=sum(parts)
    assert K==2*s0+4 and parts[2]>0
    if j<4:
        assert s0>=3 and z['HW_dimension']==z['restriction_rank'],(args,z['HW_dimension'],z['restriction_rank'])
        z['role']='positive next-even-border control on the entire highest-weight space'
    elif j==4:
        assert d0==3 and z['HW_dimension']==0
        z['role']='small exterior degree has no fourth positive part'
    else:
        assert s0==2 and (z['HW_dimension'],z['restriction_rank'])==(1,0)
        z['role']='negative control: s=2 is excluded from the next-even assertion'
    controls.append(z)

out=B/'records/GCT_NEXT_EVEN_ROOT_CONTROLS_01.json';assert not out.exists()
record={
 'recorded_at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS',
 'credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root','effort':'not exposed; not inferred',
 'exposure':'Own next-even pre-proof was frozen after author20 status supplied the proposed projection route and finite-grid counts, but before opening any author20 INITIAL proof or code. Author20 status then supplied theorem scope, witness and expected multiplicity. The earlier TAIL, first even-BORDER and odd-border proofs and relevant root controls are known. This program adapts the root odd-border program and its older helpers. No author20 code is opened or imported. The candidate threshold below is not a central admission and finite controls do not establish its uniform theorem.',
 'witness':{'m':m,'n':n,'d':d,'lambda':lam,'mu':mu},'checks':checks,
 'values':{'Npar':npar,'Npar_table':nptable,'T_minimizers':ts,'Qm':h.Q(m),'Qn':h.Q(n),
           't':t,'b2':b2,'C_star':center,'box':box,'c':c,'u_star':u,'S_star':tailcap,
           'M_star':branchcenter,'B_d':chow(d),'B_half':chow(h.ceildiv(d,2)),
           'tail':tail,'rho_tail':rho,'rho_border':rho_border,'rho_odd':rho_odd,'rho_next':rho_next,'q':q,'r':r,'s':s,
           'H5_table':oldtable,'H_tail_table':tailtable,'H_border_table':bordertable,'H_odd_table':oddtable,'H_next_table':nexttable},
 'ambient_multiplicity':mult,'alternant_terms':terms,'signed_cycle_terms':24*56,
 'complete_HW_controls':controls,'permanent_multiplicity':'unknown',
 'uniform_lemma_proved_by_finite_controls':False,'central_admission':False,'strict_movement_added':0,
 'helpers':[{'path':str(p),'sha256':sha256(p.read_bytes()).hexdigest()} for p in [helper,old,environment['geom'],environment['elim']]],
 'preproof_sha256':sha256((B/'records/GCT_NEXT_EVEN_ROOT_PRECOMPARISON_01.md').read_bytes()).hexdigest(),
 'code_sha256':sha256(Path(__file__).read_bytes()).hexdigest()}
with out.open('x') as f:json.dump(record,f,ensure_ascii=False,indent=2);f.write('\n')
out.chmod(0o444)
print(json.dumps({'path':str(out),'sha256':sha256(out.read_bytes()).hexdigest(),'status':'PASS','checks':len(checks),
 'controls':[{k:z[k] for k in ['n','d','lambda','s','weight_dimension','HW_dimension','restriction_rank']} for z in controls]},ensure_ascii=False))
