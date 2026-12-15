#!/usr/bin/env python3
"""Exposed root calculation of the identity branch and authentic replay51.

Newton symmetric functions and determinant evaluations give an alternative
exact calculation. The uniform argument is written in root55. Neither the
same investigation nor its elementary corollary is a new independent unit.
"""
from pathlib import Path
from datetime import datetime,timezone
from fractions import Fraction
from collections import Counter
from itertools import combinations,product
from math import comb,factorial,prod
import hashlib,json,subprocess,shutil,difflib
import sympy as S

B=Path(__file__).resolve().parents[1];R=B/'records'
A=R/'independent/GCT_TRANSFER_RELATIONS_RESEARCH_51'
D=R/'derived/GCT_IDENTITY_ROOT_REPLAY_56'
O=R/'GCT_IDENTITY_ROOT_VERIFICATION_56.json'
assert not D.exists() and not O.exists();D.mkdir()
start=datetime.now(timezone.utc).isoformat()
load=lambda p:json.loads(p.read_text())
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
bindings=[]
def bind(p,h=None,size=None):
 p=Path(p);b=p.read_bytes();v=hashlib.sha256(b).hexdigest()
 if h is not None:assert h==v,p
 if size is not None:assert len(b)==size,p
 row={'path':str(p),'bytes':len(b),'sha256':v,'mode':oct(p.stat().st_mode&0o777)};bindings.append(row);return row
bind(A/'PRE_MANIFEST_51.json','acf405810bf1b725b125527512974533431ba894a72f88e65d969e7d71a124f5')
bind(A/'PRE_FREEZE_51.json','9251f11a800bc8edae5ec3dd1da594ea949898f4446b512ffb00a9ea8c8268ed')
bind(A/'PRE_GEL_RECEIPT_51.json')
for row in load(A/'PRE_MANIFEST_51.json')['files']:
 p=A/row['path'];bind(p,row['sha256'],row['bytes']);assert not p.stat().st_mode&0o222
data=load(A/'PRE_CANDIDATE_OUTPUT_51.json')

# A genuinely new execution of unchanged source in a fresh directory.
source=A/'compute_candidate51.py';copy=D/source.name;shutil.copyfile(source,copy);copy.chmod(0o444)
assert sha(source)==sha(copy)==data['program_sha256']
run_start=datetime.now(timezone.utc).isoformat()
proc=subprocess.run(['python',str(copy)],cwd=D,capture_output=True)
(D/'stdout.log').write_bytes(proc.stdout);(D/'stderr.log').write_bytes(proc.stderr)
assert proc.returncode==0 and proc.stderr==b''
freshpath=D/'PRE_CANDIDATE_OUTPUT_51.json';fresh=load(freshpath)
def changes(a,b,p=''):
 assert type(a)==type(b),p
 if isinstance(a,dict):
  assert a.keys()==b.keys();return sum((changes(a[k],b[k],p+'.'+k if p else k) for k in a),[])
 if isinstance(a,list):
  assert len(a)==len(b);return sum((changes(x,y,p+f'[{i}]') for i,(x,y) in enumerate(zip(a,b))),[])
 return [] if a==b else [{'path':p,'before':a,'after':b}]
delta=changes(data,fresh);assert {r['path'] for r in delta}=={'started_at_utc','finished_at_utc'}
diff=D/'ORIGINAL_TO_ROOT_REPLAY.diff'
diff.write_text(''.join(difflib.unified_diff((A/'PRE_CANDIDATE_OUTPUT_51.json').read_text().splitlines(True),freshpath.read_text().splitlines(True),fromfile=str(A/'PRE_CANDIDATE_OUTPUT_51.json'),tofile=str(freshpath))))
replay={'started_at_utc':run_start,'finished_at_utc':datetime.now(timezone.utc).isoformat(),'returncode':proc.returncode,'stderr_empty':True,'program_unchanged':True,'only_differences':delta,'real_diff_sha256':sha(diff),'all_other_fields_equal':True}

# Independent arithmetic from the declared definitions, after full exposure.
m,n,d=70,100,11;nu=(202,11,4);K=sum(nu);lam=(n*d-K,)+nu;mu=(m*d-K,)+nu
assert data['parameters']=={'m':m,'n':n,'d':d,'lambda':list(lam),'mu':list(mu),'nu':list(nu),'K':K}
ceil=lambda x,y:(x+y-1)//y
np=[]
for v in range(1,m+1):
 r=ceil(v,2);q=(m-1)//v;e=int(v%2==0 and m%v==0)
 summands=[r*m,-r*(r-1),r-1,(q+1)*m,-v*q*(q+1)//2,(v-1)*q,e,-1]
 np.append({'v':v,'r':r,'q':q,'epsilon':e,'all_summands':summands,'value':sum(summands)})
assert np==data['all_Npar_options'] and min(x['value'] for x in np)==data['Npar']==668
tables={}
for j in (2,3,4):
 opts=[]
 for p in range(j-1):
  q=j-2-p
  for u in range(lam[j-1]):
   v=lam[j-1]-1-u;a=int(S.binomial(m+p,p)*S.binomial(5-j+u,u));b=int(S.binomial(m+q,q)*S.binomial(5-j+v,v))
   opts.append({'p':p,'q':q,'u':u,'v':v,'all_summands':[a,b,-1],'value':a+b-1})
 tables[str(j)]={'minimum':min(x['value'] for x in opts),'all_options':opts}
assert tables==data['all_T_options']
L,b,a,c4=lam;t=L-d*(n-m);b2=2+(m-1)//ceil(d,2)
C=1+(b-1)*ceil(min(d,K//2),2);box=m*d-b;c=max(c4,11);u=min(b,box-c-4);tailcap=min(box,u+a+c4);M=1+(u-1)*ceil(min(d,tailcap//2),2)
def brion(q):
 g=ceil(comb(q+3,3),4);return 3*(q-1)*(1+(q-1)*g)-g+1
sig3=max(2,ceil(K-1,3),ceil(b-1,2));sig4=max(2,ceil(b-1,2),ceil(b+a,3),ceil(K,4))
sig4p=max(2,ceil(b-1,2),ceil(b+a,3),ceil(K,4)-1)
assert sig4p==sig4 # independent of the optional fourth-block correction here.
values={'n_squared':n*n,'dimension_threshold':2*m*m-m+1,'Qm':10,'Qn':10,'t':t,'b2':b2,'C_star':C,'box':box,'c':c,'u_star':u,'S_star':tailcap,'M_star':M,'B_d':brion(d),'B_half':brion(ceil(d,2)),'sigma3':sig3,'sigma4':sig4,'sigma4plus':sig4p}
assert values==data['values']
rho={'support':202,'tail':108,'border':108,'odd':107,'next_even':107,'three_row':101,'four_block':101,'first_border':101,'full_character32':101}
thresholds={}
for name,r in rho.items():
 xs=[]
 for q in range(5,12):
  seed=6 if q==5 else min(brion(q),(q-1)**2);s=max(seed,r);mult=ceil(d,q)
  xs.append({'q':q,'r':mult,'rho':r,'seed':seed,'s':s,'threshold':1+mult*(s-1)})
 thresholds[name]=xs
assert thresholds==data['all_threshold_options']
minima={k:min(x['threshold'] for x in v) for k,v in thresholds.items()};assert minima==data['threshold_minima']
assert n<m*C and n<C and m<M and n<data['Npar'] and all(n<q['minimum'] for q in tables.values())
assert m>=17 and n>=m and n*n>2*m*m-m+1 and d>=11
assert sum(lam)==n*d and sum(mu)==m*d and all(lam[i]>=lam[i+1] and mu[i]>=mu[i+1] for i in range(3))
assert c4>=4 and a>=11 and t>=4 and t+c4>=15 and t>=4+max(b2-a,0)+max(11-c4,0)
assert c<=a<=u and all(lam[i]>=mu[i]>=lam[i+1] for i in range(3)) and lam[3]>=mu[3]
assert a<=mu[1]<=b and c<=mu[2]<=a and 4<=mu[3]<=c4 and m*d-L<=sum(mu[1:])<=box
assert mu[3]>=4 and mu[2]>=11 and n<brion(d) and n<brion(ceil(d,2))
assert all(n<x for x in minima.values()) and n==(d-1)**2
assert all(data['all_necessary_filter_and_strictness_checks'].values())

# Newton recurrence, rather than the cycle-product recurrence used by51.
charrows=[];total=Fraction(0)
for row in data['full_character32']['all_30_cycle_class_contributions']:
 cycle=tuple(row['cycle']);assert sum(cycle)==9
 z=prod(j**count*factorial(count) for j,count in Counter(cycle).items());assert z==row['centralizer']
 powers=[0]+[sum(j for j in cycle if k%j==0) for k in range(1,13)]
 hs=[Fraction(1)]
 for k in range(1,13):hs.append(sum(Fraction(powers[j])*hs[k-j] for j in range(1,k+1))/k)
 assert all(x.denominator==1 for x in hs);h=[int(x) for x in hs]
 assert h==row['complete_series_through12']
 mat=S.Matrix([[h[11],h[12]],[h[3],h[4]]]);trace=int(mat.det())
 assert mat.tolist()==row['Jacobi_Trudi_matrix'] and trace==row['trace'] and [h[11]*h[4],-h[12]*h[3]]==row['signed_terms']
 val=Fraction(trace,z);assert val==Fraction(row['weighted_contribution']);total+=val
 charrows.append({'cycle':cycle,'centralizer':z,'power_sums':powers,'complete_by_Newton':h,'trace':trace,'contribution':str(val)})
assert len(charrows)==30 and len({tuple(x['cycle']) for x in charrows})==30
assert sum(Fraction(1,x['centralizer']) for x in charrows)==1
assert total==data['full_character32']['exact_u100']==912
strip=[(i,j) for i in range(3) for j in range((11,4,0)[i]+1,nu[i]+1)]
assert [list(x) for x in strip]==data['full_character32']['all_horizontal_strip_cells']
assert len(strip)==len({j for i,j in strip})==202 and 301>K and 204>nu[0]
assert data['full_character32']['u101']==0 and data['full_character32']['tau11']==101

# Exact factored HW evaluation; independent matrix determinant route.
certificate=data['ambient_positive_certificate'];points=[(i,i*i,i*i*i) for i in range(11)]
Z=S.Matrix(3,11,lambda j,i:11*points[i][j]-sum(x[j] for x in points));Q=Z*Z.T
assert Q.tolist()==certificate['Q']
T=[[[sum(int(Z[i,r]*Z[j,r]*Z[k,r]) for r in range(11)) for k in range(3)] for j in range(3)] for i in range(3)]
assert T==certificate['T']
theta=int(Q[0,0]*T[0][0][1]-Q[0,1]*T[0][0][0]);assert theta==15199993380
rv={};vandermonde=[]
for size in (11,9,3):
 rows=[]
 for I in combinations(range(11),size):
  determinant=int(S.Matrix([[points[i][0]**j for i in I] for j in range(size)]).det())
  rows.append({'subset':list(I),'Vandermonde':determinant,'square':determinant**2})
 assert rows==certificate['all_R_subset_terms'][str(size)]
 rv[size]=sum(x['square'] for x in rows);vandermonde.append({'size':size,'count':len(rows),'sum':rv[size]})
minorchecks=[]
for old in certificate['all_covariance_minor_identity_terms']:
 k=old['k'];rows=[]
 for I in combinations(range(11),k+1):
  matrix=S.Matrix([[1]*(k+1)]+[[points[i][j] for i in I] for j in range(k)])
  v=int(matrix.det());rows.append({'subset':list(I),'affine_minor':v,'square':v*v})
 assert rows==old['all_affine_minor_terms']
 lhs=int(Q[:k,:k].det());rhs=11**(2*k-1)*sum(x['square'] for x in rows)
 assert lhs==rhs==old['left']==old['right'] and old['factor']==11**(2*k-1)
 minorchecks.append({'k':k,'count':len(rows),'left':lhs,'right':rhs})
factorvalues=[rv[11],rv[9],rv[3],int(Q[:2,:2].det())**3,int(Q.det())**2,theta]
factors=certificate['all_factor_weights_caps_evaluations']
assert factorvalues==[x['evaluation'] for x in factors]
assert tuple(sum(x['weight'][j] for x in factors) for j in range(3))==nu
assert sum(x['block_cap'] for x in factors)==certificate['per_block_cap']==55<=min(m,n)
value=prod(factorvalues);assert value==certificate['exact_nonzero_evaluation'] and value!=0
assert certificate['exact_ambient_multiplicity_computed'] is False

bind(R/'GCT_GATE_DECISION_RECEIPT_14.json','1a1c10ad664f4877976cda268e638d52c9045485d57d823428499ff64174ef72')
bind(R/'drafts/GCT_IDENTITY_BRANCH_ROOT_COMPARISON_55.md')
for p in D.iterdir():p.chmod(0o444);bind(p)
D.chmod(0o555);bind(Path(__file__))
out={'phase':'Root exposed comparison56 of PRE51 and identity corollary','started_at_utc':start,'finished_at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS','bindings':bindings,'binding_count':len(bindings),'authentic_unchanged_replay':replay,
 'all_parameter_options':np,'all_T_options':tables,'all_values':values,'all_threshold_options':thresholds,'threshold_minima':minima,
 'all_thirty_character_classes_by_Newton':charrows,'exact_u100':int(total),'u101':0,'tau11':101,'all_shared_character_entries_equal':True,
 'ambient_exact_evaluation':{'Q':[[int(x) for x in row] for row in Q.tolist()],'T':T,'vandermonde_sum_checks':vandermonde,'all_affine_minor_comparisons':minorchecks,'factor_values':factorvalues,'total_weight':nu,'block_cap':55,'nonzero_value':value,'ambient_lower_bound':1,'exact_multiplicity_not_claimed':True},
 'counts':{'parametric_options':len(np),'T_options':sum(len(x['all_options']) for x in tables.values()),'threshold_options':sum(map(len,thresholds.values())),'character_classes':30,'Vandermonde_subsets':sum(x['count'] for x in vandermonde),'affine_minors':sum(x['count'] for x in minorchecks)},
 'proof_location':'records/drafts/GCT_IDENTITY_BRANCH_ROOT_COMPARISON_55.md','uniform_scope':'For d>=11, H_dagger=min(H_star32,(d-1)^2); identity branch is the admitted canonical square bound14 plus the diagonal determinant, with full canonical transposition.',
 'witness_scope':'The witness survives all fourteen admitted filters, and even candidate32, but it belongs to the same not-yet-admitted investigation15. No gate16 is created.',
 'exposure':'PRE51 report and complete code read before this root calculation. Separate implementation is exposed; no independent proof claim. FINAL51 not yet read at start.',
 'no_large_matrix':True,'central_admission':False,'strict_movement':0,'new_independent_credit':False,'permanent_multiplicity':'unknown','sympy_version':S.__version__}
O.write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n');O.chmod(0o444)
print(json.dumps({'status':'PASS','sha256':sha(O),'counts':out['counts'],'u100':int(total),'tau11':101,'complete32_threshold':minima['full_character32'],'identity_threshold':100,'ambient_block_cap':55,'finished_at_utc':out['finished_at_utc']},indent=2))
