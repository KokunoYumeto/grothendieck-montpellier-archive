#!/usr/bin/env python3
"""Verify the two hand arguments for the nine remaining bounded tables.

Eight tables have one displayed algebra and an exact periodic syzygy.
The ninth has a forced six-column configuration if its form points are
separated and not all forms have rank one; that configuration has b2=3.
The proof of this forcing is mathematical and recorded in the note.
"""
from pathlib import Path
from collections import Counter
import json
from projective_certificates import Q,zero,identity,multiply,rref,serialize
from row_targets import aug,kind

HERE=Path(__file__).resolve().parent
PERIODIC=[53,62,75,93,108,129,147,186]

def periodic_certificate(rec):
    n=rec['nonzero_elements'];t=rec['table']
    assert n==5
    words=[None]+[tuple(map(int,s)) for s in rec['row_words'][1:]]
    p=next(j for j in range(2,6) if kind(words[j])=='idempotent')
    nil=[j for j in range(2,6) if j!=p]
    b=next(j for j in nil if t[j][p]!=j)
    a=t[b][p]
    c=next(j for j in nil if j not in (a,b))
    order=[0,1,a,b,c,p]
    canonical=[[order.index(t[i][j]) for j in order] for i in order]
    expected=[[0,0,0,0,0,0],
              [0,1,2,3,4,5],
              [0,2,0,0,0,2],
              [0,3,0,0,0,2],
              [0,4,0,0,0,4],
              [0,5,0,0,0,5]]
    assert canonical==expected
    rho=[None]+[[[Q(x) for x in row] for row in aug(words[j])]
                for j in range(1,6)]
    epsilon=rho[a][0][1];delta=rho[c][0][1]
    assert epsilon in (-1,1) and delta in (-1,1)
    assert rho[a]==rho[b]
    u=[[rho[p][0][1]],[Q(1)]]
    regular=[]
    for i in range(1,6):
        mat=zero(5,5)
        for j in range(1,6):
            if t[i][j]:mat[t[i][j]-1][j-1]=Q(1)
        regular.append(mat)
    unit_columns=identity(5)
    # Ap has basis (p,a,c), with kernel delta*a-epsilon*c.
    ap=[[row[j-1] for j in (p,a,c)] for row in unit_columns]
    omega_u=[[delta*row[a-1]-epsilon*row[c-1]] for row in unit_columns]
    quotient=[[multiply(rho[j],u)[i][0] for j in (p,a,c)] for i in range(2)]
    assert len(rref(quotient)[1])==2
    assert multiply(quotient,[[Q(0)],[delta],[-epsilon]])==[[Q(0)],[Q(0)]]
    # A(1-p) has basis (1-p,b-a), with kernel b-a and quotient S.
    af=[[row[0]-row[p-1],row[b-1]-row[a-1]] for row in unit_columns]
    omega_s=[[row[b-1]-row[a-1]] for row in unit_columns]
    assert len(rref(ap)[1])==3 and len(rref(af)[1])==2
    for i,reg in enumerate(regular,1):
        expected_u=omega_u if i==1 else zero(5,1)
        expected_s=omega_s if i==1 else zero(5,1)
        assert multiply(reg,omega_u)==expected_u
        assert multiply(reg,omega_s)==expected_s
    return serialize({'index':rec['index'],'canonical_order':order,
                      'epsilon':epsilon,'delta':delta,
                      'projective_Ap_basis':ap,'row_quotient':quotient,
                      'kernel_U_generator':omega_u,
                      'projective_A1_minus_p_basis':af,
                      'kernel_S_generator':omega_s})

def four_actor_case(rec):
    assert rec['row_words']==['0','012','001','102','110']
    assert rec['table']==[[0,0,0,0,0],[0,1,2,3,4],
                           [0,2,0,2,0],[0,3,4,1,2],[0,4,0,4,0]]
    # Two-cycle (0,1), common zero image z=2, endpoint images 3,4,
    # and the remaining fixed column 5.
    r=[1,0,2,3,4,5]
    a=[3,4,2,2,2,2]
    b=[a[r[j]] for j in range(6)]
    actors=[(r,aug((1,0,2))),(a,aug((0,0,1))),(b,aug((1,1,0)))]
    equations=[]
    for j in range(2):
        row=[Q(0)]*12;row[4+j]=1;equations.append(row)
    for tau,matrix in actors:
        for j in range(6):
            for k in range(2):
                row=[Q(0)]*12
                row[2*tau[j]+k]+=1
                for l in range(2):row[2*j+l]-=matrix[l][k]
                equations.append(row)
    dimension=12-len(rref(equations)[1])
    assert dimension==3
    # Columns of parameter_matrix correspond to x,y,w in the note.
    parameter_matrix=[[1,0,0],[0,1,0],[-1,0,0],[-1,1,0],
                      [0,0,0],[0,0,0],[0,0,0],[1,0,0],
                      [0,0,0],[-1,0,0],[0,0,0],[0,0,1]]
    assert multiply(equations,parameter_matrix)==zero(len(equations),3)
    assert len(rref(parameter_matrix)[1])==3
    return {'index':29,'forced_column_actors':{'r':r,'a':a,'b':b},
            'balanced_form_dimension':dimension,
            'parameter_matrix':parameter_matrix}

def main():
    tables=json.loads((HERE/'quotient_tables.json').read_text())['tables']
    affine=json.loads((HERE/'affine_constraints.json').read_text())['records']
    projective=json.loads((HERE/'projective_certificates.json').read_text())['certificates']
    remaining=[j for j in range(len(tables))
               if affine[j]['compatible_with_distinct_actors'] and not projective[j]['kernel_projective']]
    assert remaining==[29]+PERIODIC
    records=[periodic_certificate(tables[j]) for j in PERIODIC]
    four=four_actor_case(tables[29])
    dispositions=[]
    for j in range(len(tables)):
        if not affine[j]['compatible_with_distinct_actors']:
            tag='forced_equal_affine_actors'
        elif projective[j]['kernel_projective']:
            tag='row_module_projective_dimension_at_most_one'
        elif j==29:
            tag='four_actor_rank_one_or_b2_equals_three'
        else:
            assert j in PERIODIC
            tag='five_actor_H4_isomorphic_H5'
        dispositions.append({'index':j,'nonzero_elements':tables[j]['nonzero_elements'],
                             'disposition':tag})
    summary={'all_classes_accounted_for':len(dispositions),
             'disposition_counts':dict(Counter(x['disposition'] for x in dispositions)),
             'counts_by_nonzero_elements':{
                 str(n):dict(Counter(x['disposition'] for x in dispositions
                                     if x['nonzero_elements']==n))
                 for n in (3,4,5)}}
    output={'summary':summary,'periodic_certificates':records,
            'four_actor_certificate':four,'dispositions':dispositions}
    (HERE/'exceptional_cases.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps(summary,indent=2))

if __name__=='__main__':main()
