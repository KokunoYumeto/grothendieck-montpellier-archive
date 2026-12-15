#!/usr/bin/env python3
"""Necessary affine translation constraints on the same bounded tables.

A balanced form turns each column actor into x |-> x A_a+t_a.
Only products nonzero in the contracted quotient impose equalities here.
If two equal-row actors have translations forced equal for every solution,
they could not act distinctly on separated column points.
"""
from pathlib import Path
import json
from projective_certificates import Q,zero,rref,nullspace,multiply
from row_targets import aug

HERE=Path(__file__).resolve().parent

def constraints(rec):
    n=rec['nonzero_elements']
    matrices=[aug(tuple(map(int,s))) for s in rec['row_words'][1:]]
    equations=[]
    # Identity actor has zero translation.
    for j in range(2):
        row=[Q(0)]*(2*n);row[j]=Q(1);equations.append(row)
    for a in range(n):
        for b in range(n):
            c=rec['table'][a+1][b+1]
            if not c:continue
            for j in range(2):
                row=[Q(0)]*(2*n)
                for k in range(2):row[2*a+k]+=matrices[b][k][j]
                row[2*b+j]+=1
                row[2*(c-1)+j]-=1
                equations.append(row)
    basis=nullspace(equations)
    forced=[]
    for a in range(n):
        for b in range(a+1,n):
            if rec['row_words'][a+1]!=rec['row_words'][b+1]:continue
            if all(basis[2*a+j]==basis[2*b+j] for j in range(2)):
                forced.append([a+1,b+1])
    return {'index':rec['index'],'translation_space_dimension':len(basis[0]),
            'translation_basis':[[str(x) for x in row] for row in basis],
            'forced_equal_actor_pairs':forced,
            'compatible_with_distinct_actors':not forced}

if __name__=='__main__':
    tables=json.loads((HERE/'quotient_tables.json').read_text())['tables']
    projective=json.loads((HERE/'projective_certificates.json').read_text())['certificates']
    results=[constraints(r) for r in tables]
    kept=[r['index'] for r in results if r['compatible_with_distinct_actors']]
    remaining=[j for j in kept if not projective[j]['kernel_projective']]
    summary={'tables_checked':len(results),'affine_compatible_tables':len(kept),
             'forced_collision_tables':len(results)-len(kept),
             'nonprojective_affine_compatible_indices':remaining}
    (HERE/'affine_constraints.json').write_text(json.dumps({'summary':summary,
                                                            'records':results},indent=2)+'\n')
    print(json.dumps(summary,indent=2))
