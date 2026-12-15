#!/usr/bin/env python3
"""Own exact controls before opening any candidate22 proof or mathematical code."""
from pathlib import Path
from datetime import datetime,timezone
from fractions import Fraction
from collections import Counter,defaultdict
from math import comb,factorial
from hashlib import sha256
import ast,importlib.util,json,sys
sys.dont_write_bytecode=True
B=Path(__file__).resolve().parents[1];R=B/'records'
helper=B/'code/verify_gct_degree_ten_root_candidate_01.py'
spec=importlib.util.spec_from_file_location('old_root_three_row_cycles',helper)
h=importlib.util.module_from_spec(spec);spec.loader.exec_module(h)
def chow(q):
    g=h.ceildiv(comb(q+3,3),4)
    return 3*(q-1)*(1+(q-1)*g)-g+1
def beta(q):return 6 if q==5 else chow(q)
m,n,d=150,212,11
lam=(2182,90,30,30);mu=(1500,90,30,30)
first,b,a,c4=lam;tail=sum(lam[1:])
npar,nptable=h.Npar(m)
ts={str(j):h.T(m,j,lam[j-1]) for j in (2,3,4)}
t=first-d*(n-m);b2=2+(m-1)//h.ceildiv(d,2)
center=1+(b-1)*h.ceildiv(min(d,tail//2),2)
box=m*d-b;c=max(c4,h.Q(m)+1);u=min(b,box-c-4);tailcap=min(box,u+a+c4)
branchcenter=1+(u-1)*h.ceildiv(min(d,tailcap//2),2)
rhos={'support':b,'tail':min(b,tail//2),
      'border':min(b,tail//2-int(tail%2==0 and lam[2]>0)),
      'odd':min(b,tail//2-int((tail%2==0 and lam[2]>0) or (tail%2==1 and lam[3]>0)))}
eta=2 if tail%2==0 and c4>0 else 1 if (tail%2==0 and a>0) or (tail%2==1 and c4>0) else 0
rhos['next_even']=min(b,tail//2-eta)
shape=max(h.ceildiv(tail-1,3),h.ceildiv(b-1,2))
rhos['constrained']=min(rhos['next_even'],shape) if c4>0 else rhos['next_even']
tables={name:{q:1+h.ceildiv(d,q)*(max(rho,beta(q))-1) for q in range(5,d+1)} for name,rho in rhos.items()}
minima={name:min(tab.values()) for name,tab in tables.items()}
q=5;r=h.ceildiv(d,q);s=max(rhos['constrained'],beta(q));threshold=1+r*(s-1)
checks={
 'm_at_least_17':m>=17,'n_at_least_m':n>=m,'dimension':n*n>2*m*m-m+1,'d_at_least_11':d>=11,
 'lambda_partition':sum(lam)==n*d and all(lam[i]>=lam[i+1] for i in range(3)),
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
 **{'old_'+name:n<minima[name] for name in ['support','tail','border','odd','next_even']},
 'seed_scope':s>=beta(q),'degree_scope':d<=r*q,'s_at_least_two':s>=2,
 'second_part_scope':b<=2*s+1,'tail_scope':tail<=3*s+1,'fourth_part_positive':c4>0,
 'inner_scope':n>=s,'matrix_scope':n>=threshold,'new_minimum_attained':threshold==minima['constrained'],
 'new_scope_strict':minima['constrained']<minima['next_even'],'witness_excluded':n>=minima['constrained']}
assert all(checks.values()),checks
mult,terms=h.multiplicity(d,n,lam)
assert mult==327988710310554543
assert [minima[k] for k in ['support','tail','border','odd','next_even','constrained']]==[268,223,220,220,217,148]
old=B/'code/verify_gct_tail_candidate_root_01.py';tree=ast.parse(old.read_text());selected=[];active=False
for node in tree.body:
    if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='geom' for t in node.targets):active=True
    if active and isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='cases' for t in node.targets):break
    if active:selected.append(node)
env=dict(globals());exec(compile(ast.Module(body=selected,type_ignores=[]),str(old),'exec'),env)
cases=[(9,5,(6,2,1),3),(8,5,(9,3,1),4),(8,5,(9,2,2),4),
       (8,5,(7,4,2),4),(8,5,(11,1,1),4),(10,5,(13,1,1),5),(4,4,(5,2,1),2)]
controls=[]
for j,args in enumerate(cases):
    z=env['control'](*args);nn,dd,parts,ss=args
    condition=parts[2]>0 and parts[0]<=2*ss+1 and sum(parts)<=3*ss+1
    z['constrained_range_condition']=condition
    if j<4:
        assert condition and z['HW_dimension']>0 and z['restriction_rank']==z['HW_dimension']
        z['role']='nonempty positive control, including the new constrained region'
    else:
        assert not condition and z['restriction_rank']<z['HW_dimension']
        z['role']='negative control outside one necessary hypothesis'
    controls.append(z)
    print(json.dumps({k:z[k] for k in ['n','d','lambda','s','weight_dimension','HW_dimension','restriction_rank']}),flush=True)
record={'recorded_at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS',
 'credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_I / TOME_I_B; /root; effort not exposed',
 'exposure':'Root targeted precomparison sealed before22 proof/code/output. Only theorem/route, witness value and status messages, plus second23 announced finite dimensions, were received. Old root helpers are reused; no22 or23 mathematical code/data imported. New control with tail(7,4,2) selected by root. No independent discovery claim.',
 'witness':{'m':m,'n':n,'d':d,'lambda':lam,'mu':mu},'checks':checks,
 'values':{'Npar':npar,'Npar_table':nptable,'T_minimizers':ts,'Qm':h.Q(m),'Qn':h.Q(n),'t':t,'b2':b2,
           'C_star':center,'box':box,'c':c,'u_star':u,'S_star':tailcap,'M_star':branchcenter,
           'B_d':chow(d),'B_half':chow(h.ceildiv(d,2)),'tail':tail,'rhos':rhos,'shape':shape,'q':q,'r':r,'s':s,
           'all_threshold_tables':tables,'all_threshold_minima':minima},
 'ambient_multiplicity':mult,'alternant_terms':terms,'signed_cycle_terms':1344,'complete_HW_controls':controls,
 'permanent_multiplicity':'unknown','uniform_lemma_proved_by_finite_controls':False,'central_admission':False,
 'strict_movement_added':0,'helpers':[{'path':str(p),'bytes':p.stat().st_size,'sha256':sha256(p.read_bytes()).hexdigest()} for p in [helper,old,env['geom'],env['elim']]],
 'preproof_sha256':sha256((R/'GCT_THREE_ROW_RANGE_ROOT_PRECOMPARISON_01.md').read_bytes()).hexdigest(),
 'code_sha256':sha256(Path(__file__).read_bytes()).hexdigest()}
out=R/'GCT_THREE_ROW_RANGE_ROOT_CONTROLS_01.json';assert not out.exists();out.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n');out.chmod(0o444)
print(json.dumps({'path':str(out),'sha256':sha256(out.read_bytes()).hexdigest(),'checks':len(checks),'controls':len(controls),'ambient_multiplicity':mult},indent=2))
