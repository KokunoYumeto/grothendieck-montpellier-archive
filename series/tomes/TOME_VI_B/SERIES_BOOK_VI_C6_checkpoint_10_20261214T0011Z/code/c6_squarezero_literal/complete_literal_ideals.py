"""Complete only the unresolved B619 literal test using right products.

Source-exposed step: the complete old B_six_square_zero_targets.tex and
both literal-ideal programs have now been read. The initial525 witnesses
are retained; only the111 unresolved records need a new product search.
All final witness identities and two-sided ideal properties are checked.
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


def main():
    with gzip.open(PREVIOUS/'contracted_algebras.jsonl.gz','rt') as f:
        algebras = {a['index']:a for a in map(json.loads,f)}
    with gzip.open(PREVIOUS/'row_modules.jsonl.gz','rt') as f:
        modules = {m['type_index']:m for m in map(json.loads,f)}
    survivors = {s['row_type_index']:s for s in json.loads((PREVIOUS/'four_family_survivors.json').read_text())}
    records = json.loads((HERE/'literal_ideal_records.json').read_text())
    counts,family_counts = Counter(),Counter()
    exceptions = []
    for r in records:
        a = algebras[r['source_index']]
        m = modules[r['row_type_index']]
        table,ideal = a['contracted_table'],tuple(r['ideal_vector'])
        assert span([ideal]+[multiply(ideal,e,table) for e in ELEMENTS]
                    +[multiply(e,ideal,table) for e in ELEMENTS]) == (ideal,)
        assert not any(sum((flint.fmpq(c)*flint.fmpq_mat(2,2,v) for c,v in zip(ideal,m['matrices'])),flint.fmpq_mat(2,2)))
        witness = r['literal_killing_witness']
        if witness is None:
            for p in range(6):
                for q in range(p+1,6):
                    difference = tuple(int(k==p)-int(k==q) for k in range(6))
                    if len(span([ideal,difference])) != 1:
                        continue
                    assert m['matrices'][p] == m['matrices'][q] and not any(m['matrices'][p])
                    z = next((z for z in range(6) if table[p][z] == table[q][z] and table[p][z] >= 0),None)
                    if z is not None:
                        witness = {'type':'nonzero_right_product','basis_indices':[p,q],
                                   'right_factor':z,'common_product':table[p][z]}
                        break
                if witness:
                    break
            r['literal_killing_witness'] = witness
        if witness:
            kind = witness['type']
            if kind == 'basis_vector':
                p = witness['basis_index']
                assert len(span([ideal,ELEMENTS[p]])) == 1 and not any(m['matrices'][p])
            else:
                p,q = witness['basis_indices']
                difference = tuple(int(k==p)-int(k==q) for k in range(6))
                assert len(span([ideal,difference])) == 1 and m['matrices'][p] == m['matrices'][q]
                if kind == 'equal_nonzero_row_actors':
                    assert any(m['matrices'][p])
                else:
                    assert kind == 'nonzero_right_product' and not any(m['matrices'][p])
                    z = witness['right_factor']
                    assert table[p][z] == table[q][z] == witness['common_product'] >= 0
            counts[kind] += 1
            family_counts[(r['family'],'killed')] += 1
        else:
            # The eight actual failures have no literal basis-vector/difference
            # relation at all; this is checked without assuming their number.
            assert all(len(span([ideal,e])) != 1 for e in ELEMENTS)
            assert all(len(span([ideal,tuple(int(k==p)-int(k==q) for k in range(6))])) != 1
                       for p in range(6) for q in range(p+1,6))
            s = survivors[r['row_type_index']]
            order = s['quiver_vertex_order']
            quotient = 'a' if r['peirce_left_vertex'] == order[2] else 'b'
            r.update(census_index=a['census_index'],opposite=a['opposite'],
                     quotient_arrow=quotient,
                     faithful_W_dimensions=[1,1,3] if quotient == 'a' else [2,1,2],
                     contracted_table=table,row_matrices=m['matrices'],
                     primitive_idempotents=a['vertex_idempotents'],
                     intrinsic_triangle_vertices=[order[2],order[1],order[0]])
            exceptions.append(r)
            family_counts[(r['family'],'exception')] += 1
    summary = {'tested_ideal_records':len(records),'successful_ideals':sum(counts.values()),
               'witness_counts':dict(counts),'exceptional_ideals':len(exceptions),
               'exceptional_source_indices':sorted(r['source_index'] for r in exceptions),
               'family_counts':[{'family':k[0],'status':k[1],'count':v} for k,v in family_counts.items()]}
    (HERE/'literal_ideal_certificates.json').write_text(json.dumps(records,indent=2)+'\n')
    (HERE/'literal_ideal_completed_summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    (HERE/'eight_triangle_definitions.json').write_text(json.dumps(exceptions,indent=2)+'\n')
    print(json.dumps(summary,indent=2))
    for r in sorted(exceptions,key=lambda r:r['source_index']):
        print(r['source_index'],r['census_index'],r['opposite'],r['ideal_vector'],r['faithful_W_dimensions'])


if __name__ == '__main__':
    main()
