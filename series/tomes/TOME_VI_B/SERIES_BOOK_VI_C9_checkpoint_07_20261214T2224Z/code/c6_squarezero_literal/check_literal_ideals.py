"""Literal arrow-ideal test from the completed B618 tables and modules.

Initial derivation and this test precede reading the old B619 proof/code.
No monoid, homology or row-module census is rerun. Expected source counts
and eight named indices are exposed by the task, but never used as gates.
"""
from collections import Counter
from pathlib import Path
import gzip
import json
import sys

HERE = Path(__file__).parent
PREVIOUS = HERE.parent/'c6_six_row_census'
sys.path.insert(0,str(PREVIOUS))
from algebra_census import flint, multiply, span, ELEMENTS


def action(coefficients, matrices):
    result = flint.fmpq_mat(2,2)
    for c,m in zip(coefficients,matrices):
        if c:
            result += flint.fmpq(c)*flint.fmpq_mat(2,2,m)
    return result


def main():
    with gzip.open(PREVIOUS/'contracted_algebras.jsonl.gz','rt') as f:
        algebras = {a['index']:a for a in map(json.loads,f)}
    with gzip.open(PREVIOUS/'row_modules.jsonl.gz','rt') as f:
        modules = {m['type_index']:m for m in map(json.loads,f)}
    survivors = json.loads((PREVIOUS/'four_family_survivors.json').read_text())
    records,counts = [],Counter()
    for s in survivors:
        family = s['status']
        if family not in ('square_zero_parallel_chain','square_zero_triangle'):
            continue
        a = algebras[s['source_index']]
        m = modules[s['row_type_index']]
        p = s['quiver_vertex_order']
        vertices = [[flint.fmpq(x) for x in e] for e in a['vertex_idempotents']]
        positions = [(2,1)] if family == 'square_zero_parallel_chain' else [(1,0),(2,1)]
        for i,j in positions:
            ideal = span(multiply(multiply(vertices[p[i]],v,a['contracted_table']),vertices[p[j]],a['contracted_table']) for v in a['radical_basis'])
            assert len(ideal) == 1
            vector = ideal[0]
            assert not any(action(vector,m['matrices']))
            witness = None
            for b,e in enumerate(ELEMENTS):
                if len(span([vector,e])) == 1:
                    witness = {'type':'basis_vector','basis_index':b}
                    break
            if witness is None:
                for b in range(6):
                    for c in range(b+1,6):
                        difference = tuple(int(k==b)-int(k==c) for k in range(6))
                        if len(span([vector,difference])) == 1 and any(m['matrices'][b]):
                            assert m['matrices'][b] == m['matrices'][c]
                            witness = {'type':'equal_nonzero_row_actors','basis_indices':[b,c],
                                       'common_row_matrix':m['matrices'][b]}
                            break
                    if witness is not None:
                        break
            record = {'source_index':a['index'],'row_type_index':m['type_index'],
                'family':family,'peirce_left_vertex':p[i],'peirce_right_vertex':p[j],
                'ideal_vector':vector,'literal_killing_witness':witness}
            counts['killed' if witness else 'exception'] += 1
            records.append(record)
    summary = {'tested_ideal_records':len(records),'counts':dict(counts),
        'exceptional_source_indices':sorted({r['source_index'] for r in records if r['literal_killing_witness'] is None}),
        'exceptions':[r for r in records if r['literal_killing_witness'] is None]}
    (HERE/'literal_ideal_records.json').write_text(json.dumps(records,indent=2)+'\n')
    (HERE/'literal_ideal_summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps({k:v for k,v in summary.items() if k != 'exceptions'},indent=2))


if __name__ == '__main__':
    main()
