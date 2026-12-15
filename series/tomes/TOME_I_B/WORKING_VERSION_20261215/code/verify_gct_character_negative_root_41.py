#!/usr/bin/env python3
"""Exposed exact root checks of both negative controls first supplied by reader32.

Four-coordinate monomials and finite Burnside coefficients are used here.
No reader mathematical program is imported or executed.
"""
from pathlib import Path
from datetime import datetime,timezone
from hashlib import sha256
from fractions import Fraction as F
from collections import Counter,defaultdict
from itertools import permutations,product
from math import factorial,prod
import json,sys
sys.dont_write_bytecode=True
B=Path(__file__).resolve().parents[1];R=B/'records'
OUT=R/'GCT_CHARACTER_NEGATIVE_ROOT_CONTROLS_41.json';assert not OUT.exists()
started=datetime.now(timezone.utc).isoformat()
helper=B/'code/verify_gct_character_kernel_root_witness_32.py'
text=helper.read_text();prefix=text.split('\nm, n, d = 54, 78, 11',1)[0];assert len(prefix)<len(text)
ns={'__file__':str(helper),'__name__':'root_character_definitions_only'}
exec(compile(prefix,str(helper),'exec'),ns)

def partitions(t,bound=None):
    if not t:yield ();return
    for a in range(min(t,bound or t),0,-1):
        for p in partitions(t-a,a):yield (a,)+p
def compositions(t,k):
    if k==1:yield (t,);return
    for a in range(t+1):
        for p in compositions(t-a,k-1):yield (a,)+p
def parity(p):return (-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))

def majorant(s,d,nu):
    K=sum(nu);branches=[]
    for c in range(2,d+1):
        jmax=K-c*s-1;terms=[];value=0
        for p in permutations(range(3)):
            alpha=tuple(nu[i]-i+p[i] for i in range(3));subtotal=0;conv=[]
            for j in range(jmax+1):
                for outside in compositions(j,3):
                    inside=tuple(alpha[i]-outside[i] for i in range(3))
                    left=ns['invariant_weight'](c,True,inside,max(nu)+2)
                    right=ns['invariant_weight'](d-c,False,outside,max(0,jmax))
                    v=left*right;subtotal+=v
                    conv.append({'outside':outside,'inside':inside,'left':left,'right':right,'product':v})
            sign=parity(p);value+=sign*subtotal
            terms.append({'permutation':p,'weight':alpha,'sign':sign,'coefficient':subtotal,'convolution':conv})
        assert value>=0
        branches.append({'c':c,'maximum_outside_degree':jmax,'multiplicity':value,'all_six_terms':terms})
    return {'s':s,'d':d,'nu':nu,'value':sum(x['multiplicity'] for x in branches),'all_cardinalities':branches}

def finite_ambient(n,d,lam):
    # All weights required by the four-variable Weyl alternant.
    perms=list(permutations(range(4)))
    alphas=[tuple(lam[i]-i+p[i] for i in range(4)) for p in perms]
    caps=tuple(max(a[i] for a in alphas) for i in range(4))
    inner=list(compositions(n,4));classes=[];total=F(0);mass=F(0)
    for cycles in partitions(d):
        z=prod(a**b*factorial(b) for a,b in Counter(cycles).items());mass+=F(1,z)
        poly={(0,0,0,0):1};stages=[]
        for cycle in cycles:
            nxt=defaultdict(int)
            for old,coefficient in poly.items():
                for mon in inner:
                    new=tuple(old[i]+cycle*mon[i] for i in range(4))
                    if all(new[i]<=caps[i] for i in range(4)):nxt[new]+=coefficient
            poly=dict(nxt);stages.append({'cycle_length':cycle,'retained_states':len(poly)})
        terms=[];trace=0
        for p,alpha in zip(perms,alphas):
            weight=poly.get(alpha,0);sign=parity(p);trace+=sign*weight
            terms.append({'permutation':p,'weight':alpha,'weight_coefficient':weight,
                          'sign':sign,'contribution':str(F(sign*weight,z))})
        total+=F(trace,z)
        classes.append({'cycles':cycles,'centralizer':z,'stages':stages,
            'all_retained_final_weight_coefficients':[[a,v] for a,v in sorted(poly.items())],
            'all24_alternant_terms':terms,'class_trace':trace,'class_contribution':str(F(trace,z))})
    assert mass==1 and total.denominator==1 and total>=0
    return {'n':n,'d':d,'lambda':lam,'coordinate_caps':caps,'multiplicity':int(total),
            'all_cycle_classes':classes,'cycle_class_count':len(classes),'alternant_term_count':24*len(classes),
            'method':'Finite cycle formula product h_n(x^ell), retaining the actual inner degree exactly; four-variable Weyl alternant. Truncation is coordinatewise and discards no lower weight because all exponents are nonnegative.'}

u_identity=majorant(2,8,(6,2,2));u_even=majorant(4,4,(6,6,6))
assert u_identity['value']==13 and u_even['value']==1
ambient_identity=finite_ambient(2,8,(6,6,2,2));ambient_even=finite_ambient(6,4,(6,6,6,6))
assert ambient_identity['multiplicity']==ambient_even['multiplicity']==1

# The identity control: all factors are homogeneous exponent quadruplets.
q={}
for i in range(4):
    for j in range(i,4):
        a=[0]*4;a[i]+=1;a[j]+=1;q[i,j]=tuple(a)
def multiply(p,qpoly):
    out=defaultdict(int)
    for mon,a in p.items():
        for other,b in qpoly.items():out[tuple(sorted(mon+other))]+=a*b
    return {m:c for m,c in out.items() if c}
def minor(k):
    ans=defaultdict(int)
    for p in permutations(range(k)):
        mon=tuple(sorted(q[tuple(sorted((i,p[i])))] for i in range(k)))
        ans[mon]+=parity(p)
    return {m:c for m,c in ans.items() if c}
def raise_four(poly,i,j):
    image=defaultdict(int)
    for mon,a in poly.items():
        for f,multiplicity in Counter(mon).items():
            if f[j]:
                g=list(f);g[i]+=1;g[j]-=1
                changed=list(mon);changed.remove(f);changed.append(tuple(g))
                image[tuple(sorted(changed))]+=a*multiplicity*f[j]
    return {m:c for m,c in image.items() if c}
G=multiply(multiply(minor(2),minor(2)),minor(4));assert len(G)==47
assert {tuple(sum(f[i] for f in mon) for i in range(4)) for mon in G}=={(6,6,2,2)}
images=[]
for i in range(4):
    for j in range(i+1,4):
        im=raise_four(G,i,j);assert not im
        images.append({'i':i,'j':j,'all_nonzero_entries':[]})
evaluation=sum(c for mon,c in G.items() if all(max(f)==2 for f in mon));assert evaluation==1
reader_path=R/'independent/GCT_CHARACTER_KERNEL_SECOND_REVIEW_32/INITIAL_POLYNOMIAL_OUTPUT.json'
reader=json.loads(reader_path.read_text());translated={}
for row in reader['all_F_coefficients']:
    mon=tuple(sorted(q[tuple(pair)] for pair in row['variables']));translated[mon]=row['coefficient']
assert translated==G and reader['diagonal_identity_evaluation']==evaluation

# Affine determinant D in twelve commuting transverse coordinates.
D=defaultdict(int)
for p in permutations(range(4)):
    mon=[0]*12
    for row in range(1,4):mon[3*p[row]+row-1]+=1
    D[tuple(mon)]+=parity(p)
D={m:c for m,c in D.items() if c};assert len(D)==24
def apply_transverse(poly,source_coordinate,target_coordinate=None):
    out=defaultdict(int)
    for mon,c in poly.items():
        for block in range(4):
            idx=3*block+source_coordinate
            if mon[idx]:
                new=list(mon);new[idx]-=1
                if target_coordinate is not None:new[3*block+target_coordinate]+=1
                out[tuple(new)]+=c*mon[idx]
    return {m:c for m,c in out.items() if c}
for j in range(3):assert not apply_transverse(D,j)
for i in range(3):
    for j in range(i+1,3):assert not apply_transverse(D,j,i)
for b in range(3):
    swapped={}
    for mon,c in D.items():
        new=list(mon);new[3*b:3*b+3],new[3*b+3:3*b+6]=new[3*b+3:3*b+6],new[3*b:3*b+3]
        swapped[tuple(new)]=c
    assert swapped=={m:-c for m,c in D.items()}
point=[1,0,0,0,1,0,0,0,1,0,0,0]
D_eval=sum(c*prod(point[i]**m[i] for i in range(12)) for m,c in D.items());assert D_eval==-1
assert all(sum(m[3*b:3*b+3])<=1 for m in D for b in range(4))
assert 6<=2*4+1 and 2*6<=3*4 and 3*6<=4*4+3 and 18>4*4

record={'started_at_utc':started,'finished_at_utc':datetime.now(timezone.utc).isoformat(),
 'status':'PASS','central_admission':False,'new_progress_units':0,
 'exposure':'Root read INITIAL32, its true FINAL diff, and compute_polynomial32.py before this script. The parameters and answers13/1/1/47 are exposed. This is a targeted distinct implementation, not an independent discovery. No reader code was imported or executed.',
 'majorant_identity':u_identity,'majorant_even_rectangle':u_even,
 'finite_ambient_identity':ambient_identity,'finite_ambient_even_rectangle':ambient_even,
 'all_majorant_character_series':ns['class_data'],'all_majorant_invariant_weight_calculations':ns['weight_data'],
 'identity_polynomial':{'factored_expression':'(q00*q11-q01^2)^2 det(qij), qij=e_i e_j',
     'all47_coefficients_in_quadruplet_convention':[[mon,c] for mon,c in sorted(G.items())],
     'all_six_raising_images':images,'identity_matrix_evaluation':evaluation,'every_reader_coefficient_agrees':True,
     'HW_dimension':1,'restriction_rank':1,'restriction_kernel_dimension':0,
     'reason':'n=s=2, so the restriction on every polynomial is literally identity. The nonzero highest-weight vector spans the complete HW since the finite ambient character equals1.'},
 'even_rectangle_polynomial':{'D_all24_coefficients':[[m,c] for m,c in sorted(D.items())],
     'F_exact_factorization':'D^6','D_at_e1_e2_e3_zero':D_eval,'F_at_same_point':D_eval**6,
     'all_three_translation_derivatives_zero':True,'all_three_transverse_raising_derivatives_zero':True,
     'all_three_adjacent_block_transpositions_negate_D':True,'each_block_degree_D_at_most1':True,
     'each_block_degree_F_at_most6':True,'transverse_degree_F':18,'maximum_surviving_total_degree':16,
     'HW_dimension':1,'restriction_rank':0,'restriction_kernel_dimension':1,
     'reason':'D^6 is symmetric, highest-weight and has the required finite block cap. Total degree18 exceeds the surviving degree16, so its entire image is zero. Its nonzero evaluation and the finite ambient character certify the whole one-dimensional HW.'},
 'inputs':[{'path':str(helper),'bytes':helper.stat().st_size,'sha256':sha256(helper.read_bytes()).hexdigest()},
           {'path':str(reader_path),'bytes':reader_path.stat().st_size,'sha256':sha256(reader_path.read_bytes()).hexdigest()}],
 'program_sha256':sha256(Path(__file__).read_bytes()).hexdigest(),
 'credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; root; effort not exposed'}
OUT.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n');OUT.chmod(0o444)
print(json.dumps({'path':str(OUT),'sha256':sha256(OUT.read_bytes()).hexdigest(),'bytes':OUT.stat().st_size,
 'majorants':[u_identity['value'],u_even['value']],'ambient_multiplicities':[ambient_identity['multiplicity'],ambient_even['multiplicity']],
 'identity_polynomial_terms':len(G),'cycle_classes':[ambient_identity['cycle_class_count'],ambient_even['cycle_class_count']],
 'alternant_terms':[ambient_identity['alternant_term_count'],ambient_even['alternant_term_count']],'status':'PASS'}),flush=True)
