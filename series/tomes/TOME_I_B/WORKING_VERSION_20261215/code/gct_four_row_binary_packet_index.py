#!/usr/bin/env python3
"""Check the exact finite bridge coverage and the two strict ambient sectors."""
import datetime,hashlib,json,sys
from pathlib import Path
from gct_four_row_postfinal_compare import mixed_size
BASE=Path(__file__).resolve().parents[1]/'records'/'independent'
PREFIX='GCT_FOUR_ROW_ISOLATED_'
bridge_files=['BINARY_JETS_SHARP_BASES.json','BINARY_JETS_BRIDGE_BASES.json','BINARY_JETS_Q10_BRIDGE.json']
thresholds={4:(5,6),5:(7,9),6:(10,13),7:(13,17),8:(17,21),9:(21,26),10:(26,32)}
records={}
for filename in bridge_files:
    obj=json.loads((BASE/(PREFIX+filename)).read_text())
    for w in obj['witnesses']:
        n,q=w['n'],w['q'];c=w['certificate'];assert c['rank']==c['rows'] and c['selected_columns_minor_det_mod_p']
        assert c['rows']==sum((j+1)*(n-j+1) for j in range(q+1))
        records[n,q]={'n':n,'q':q,'rank':c['rank'],'rows':c['rows'],'minor_mod_p':c['selected_columns_minor_det_mod_p'],'jacobian_sha256':w['jacobian_sha256'],'artifact':PREFIX+filename,'seed':w['seed']}
expected={(n,q) for q,(a,b) in thresholds.items() for n in range(a,b+1)}
assert set(records)==expected,(set(records)-expected,expected-set(records))
ctrl=json.loads((BASE/(PREFIX+'BINARY_PROPAGATION_SUCCESS.json')).read_text())
assert {(w['n'],w['q']) for w in ctrl['witnesses']}=={(b,q) for q,(a,b) in thresholds.items()}
for w in ctrl['witnesses']:assert w['certificate']['rank']==(w['q']+1)*(w['q']+2)//2 and w['certificate']['selected_columns_minor_det_mod_p']

def bracket_control(n,lam,brackets,powers):
    cols=[0]*6;weight=[0]*4
    for indices,e in brackets:
        for i in indices:cols[i-1]+=e
        for i in range(len(indices)):weight[i]+=e
        assert e%2==0
    for col,e in powers:
        cols[col-1]+=e;weight[0]+=e;assert e%2==0
    assert cols==[n]*6 and weight==lam
    return {'column_degrees':cols,'row_weight':weight,'all_factors_even':True,'nonzero_symmetrization_reason':'sum of squares of column-permuted real bracket monomials'}

cases=[]
for n,lam,brackets,powers in [
 (24,[88,40,8,8],[([1,2,3,4],8),([1,2],16),([3,4],16)],[(5,24),(6,24)]),
 (26,[58,50,44,4],[([1,2,3,4],4),([1,2,3],20),([4,5,6],20),([1,5],2),([2,6],2),([3,4],2)],[(5,4),(6,4)])]:
    m=17;d=6;t=lam[0]-d*(n-m);tk={str(k):mixed_size(m,k,lam[k-1]) for k in [2,3,4]}
    assert n*n>2*m*m-m+1 and n<89 and sum(lam)==n*d and lam[3]>=4 and t>=4
    assert all(n<z['S'] for z in tk.values())
    qq=9 if n<=25 else 10
    cases.append({'m':m,'n':n,'d':d,'lambda':lam,'t':t,'N_par':89,'T_k':tk,'Q_m':8,'Q_n':qq,'new_direct_third_row_applies':lam[2]<=qq,'new_branching_applies':t+lam[3]<=12,'ambient_certificate':bracket_control(n,lam,brackets,powers)})
assert cases[0]['new_direct_third_row_applies'] and not cases[0]['new_branching_applies']
assert cases[1]['new_branching_applies'] and not cases[1]['new_direct_third_row_applies']
out={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'bridge_count':len(records),'thresholds':{str(q):{'a_q':a,'b_q':b} for q,(a,b) in thresholds.items()},'bridge_certificates':[records[k] for k in sorted(records,key=lambda k:(k[1],k[0]))],'propagation_certificates':[{k:w[k] for k in ['n','q','p','seed','matrix_sha256','certificate']} for w in ctrl['witnesses']],'strict_ambient_sectors':cases}
p=BASE/(PREFIX+'BINARY_JETS_CERTIFICATE_INDEX.json');p.write_text(json.dumps(out,indent=2));print(json.dumps({'path':str(p),'bridges':len(records),'all_passed':True,'cases':cases},indent=2))
