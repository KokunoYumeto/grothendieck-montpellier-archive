#!/usr/bin/env python3
"""Complete new witness for the minimal four-block border; root definitions reused."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime,timezone
from math import comb
import json
B=Path(__file__).resolve().parents[1];R=B/'records'
previous=B/'code/verify_gct_four_block_root_witness_26.py'
text=previous.read_text();prefix=text.split('\nm,n,d=56,80,11;',1)[0]
assert len(prefix)<len(text)
ns={'__file__':str(previous),'__name__':'root_character_definitions_only'}
exec(compile(prefix,str(previous),'exec'),ns)
h=ns['h'];character=ns['standard_character'];brion=ns['brion'];beta=ns['beta_square']
m,n,d=53,76,11;lam=(683,51,51,51);mu=(430,51,51,51);K=sum(lam[1:])
b,a,c4=lam[1:];t=lam[0]-d*(n-m)
npar,nptable=h.Npar(m);T={}
for j in (2,3,4):
    opts=[]
    for p in range(j-1):
        q=j-2-p
        for u in range(lam[j-1]):
            v=lam[j-1]-1-u
            opts.append({'p':p,'q':q,'u':u,'v':v,'value':comb(m+p,p)*comb(5-j+u,u)+comb(m+q,q)*comb(5-j+v,v)-1})
    T[str(j)]={'minimum':min(x['value'] for x in opts),'all_options':opts}
b2=2+(m-1)//h.ceildiv(d,2)
C=1+(b-1)*h.ceildiv(min(d,K//2),2)
box=m*d-b;c=max(c4,h.Q(m)+1);u=min(b,box-c-4);S=min(box,u+a+c4)
M=1+(u-1)*h.ceildiv(min(d,S//2),2)
sigma3=max(2,h.ceildiv(K-1,3),h.ceildiv(b-1,2))
sigma4=max(2,h.ceildiv(b-1,2),h.ceildiv(b+a,3),h.ceildiv(K,4))
b4,b4classes,b4dim=character(4,lam[1:]);s=(K-1)//4
border_conditions={'K_mod4_is1':K%4==1,'s_at_least2':s>=2,'first_part':b<=2*s+1,'two_parts':b+a<=3*s,'b4_vanishes':b4==0}
assert all(border_conditions.values())
sigma4star=min(sigma4,s)
odd_shift=int((K%2==0 and a>0) or (K%2==1 and c4>0))
even_shift=2 if K%2==0 and c4>0 else odd_shift
rhos={'support':b,'tail':min(b,K//2),'border':min(b,K//2-int(K%2==0 and a>0)),
 'odd':min(b,K//2-odd_shift),'next_even':min(b,K//2-even_shift)}
rhos['three_row']=min(rhos['next_even'],sigma3)
rhos['four_block']=min(rhos['three_row'],sigma4)
rhos['four_block_border']=min(rhos['four_block'],sigma4star)
tables={name:[{'q':q,'r':h.ceildiv(d,q),'rho':rho,'seed':beta(q),'s':max(rho,beta(q)),
 'threshold':1+h.ceildiv(d,q)*(max(rho,beta(q))-1)} for q in range(5,d+1)] for name,rho in rhos.items()}
minima={name:min(x['threshold'] for x in table) for name,table in tables.items()}
checks={
 'm_at_least17':m>=17,'n_at_least_m':n>=m,'dimension':n*n>2*m*m-m+1,'d_at_least11':d>=11,
 'lambda_partition':sum(lam)==n*d and all(lam[i]>=lam[i+1] for i in range(3)),
 'mu_partition':sum(mu)==m*d and all(mu[i]>=mu[i+1] for i in range(3)),
 'Npar':n<npar,'T_all':all(n<row['minimum'] for row in T.values()),
 'T_helper_agrees':all(h.T(m,j,lam[j-1])[0]==T[str(j)]['minimum'] for j in (2,3,4)),
 'fourth_row':c4>=4,'third_row':a>=h.Q(n)+1,'t':t>=4,
 'padding_t_fourth':t+c4>=h.Q(m)+5,
 'padding_combined':t>=4+max(b2-a,0)+max(h.Q(m)+1-c4,0),
 'center':n<C,'branch_c':c<=a,'branch_u':u>=a,'branch_center':m<M,
 'horizontal_strip':all(lam[i]>=mu[i]>=lam[i+1] for i in range(3)) and lam[3]>=mu[3],
 'branch_box':a<=mu[1]<=b and c<=mu[2]<=a and 4<=mu[3]<=c4 and m*d-lam[0]<=sum(mu[1:])<=box,
 'branch_lower_rows':mu[3]>=4 and mu[2]>=h.Q(m)+1,
 'full_degree_B':n<brion(d),'half_degree_B':n<brion(h.ceildiv(d,2)),
 'cap_lemma_applies':n>=b,'old_sufficient_cap_not_used':n<K,
 **{'survives_square_'+name:n<value for name,value in minima.items() if name!='four_block_border'},
 **{'border_'+key:value for key,value in border_conditions.items()},
 'new_inner':n>=s,'new_total_equality':K==4*s+1,'new_fourth':c4>0,
 'old_four_block_threshold':minima['four_block']==77,'new_border_threshold':minima['four_block_border']==75,
 'new_exclusion':n>=minima['four_block_border'],'new_s_genuine_drop':sigma4star==38 and sigma4==39,
}
assert all(checks.values()),{k:v for k,v in checks.items() if not v}
ambient,classes,dimension=character(d,lam[1:]);assert ambient>0
checks['ambient_positive']=ambient>0
small=[]
for aa in [3,7,11,15]:
    for dd in [4,5,6,7,8]:
        value,terms,dim=character(dd,(aa,aa,aa))
        small.append({'d':dd,'nu':[aa]*3,'multiplicity':value,'all_classes':terms,'identity_dimension':dim})
for aa in [2,3,4,7,11,51]:
    value,terms,dim=character(4,(aa,aa,aa));assert value==int(aa%2==0)
negative,negative_terms,_=character(4,(9,6,6));assert negative==1
record={'recorded_at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS exact candidate; no admission',
 'exposure':'Root minimal-border proof frozen before sending only its statement and the point to reader28. No file or result of that new border calculation has been received. Earlier28 status and original-point answers known. Own old character definitions reused; no independent-program claim.',
 'witness':{'m':m,'n':n,'d':d,'lambda':lam,'mu':mu},'checks':checks,
 'values':{'n_squared':n*n,'dimension_threshold':2*m*m-m+1,'K':K,'Npar':npar,'all_Npar_options':nptable,'T':T,
 'Qm':h.Q(m),'Qn':h.Q(n),'t':t,'b2':b2,'C_star':C,'box':box,'c':c,'u_star':u,'S_star':S,'M_star':M,
 'B_d':brion(d),'B_half':brion(h.ceildiv(d,2)),'sigma3':sigma3,'sigma4':sigma4,'sigma4star':sigma4star,
 'rhos':rhos,'all_threshold_options':tables,'threshold_minima':minima},
 'b4':b4,'all_five_S4_class_contributions':b4classes,'S4_identity_dimension':b4dim,
 'ambient_multiplicity':ambient,'all_56_S11_class_contributions':classes,'S11_identity_dimension':dimension,
 'small_rectangular_character_controls':small,'negative_boundary_b4':negative,'negative_boundary_classes':negative_terms,
 'program_sha256':sha256(Path(__file__).read_bytes()).hexdigest(),
 'reused_character_program':{'path':str(previous),'bytes':previous.stat().st_size,'sha256':sha256(previous.read_bytes()).hexdigest(),'prefix_sha256':sha256(prefix.encode()).hexdigest(),'only_definitions_prefix_executed':True},
 'helper':{'path':str(ns['helper']),'bytes':ns['helper'].stat().st_size,'sha256':sha256(ns['helper'].read_bytes()).hexdigest()},
 'central_admission':False,'strict_movement_added':0,'permanent_multiplicity':'unknown',
 'same_four_block_investigation_to_be_bundled_before_any_admission':True}
out=R/'GCT_FOUR_BLOCK_MINIMAL_BORDER_ROOT_WITNESS_30.json';assert not out.exists()
out.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n');out.chmod(0o444)
print(json.dumps({'path':str(out),'sha256':sha256(out.read_bytes()).hexdigest(),'ambient':ambient,'b4':b4,
 'checks':len(checks),'thresholds':minima,'small':[{k:x[k] for k in ['d','nu','multiplicity']} for x in small]},indent=2))
