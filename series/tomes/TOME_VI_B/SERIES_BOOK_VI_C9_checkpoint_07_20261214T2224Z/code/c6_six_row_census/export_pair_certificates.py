"""Export canonical survivor pairs and literal duplicate-isomorphism witnesses.

This consumes completed C6 calculations; it does not rerun their searches.
Every exported duplicate has a checked source-table isomorphism and an
invertible rational intertwiner for the two full triangular modules.
"""
from collections import defaultdict
from pathlib import Path
import gzip
import json
import sys
from algebra_census import flint
from canonicalize_row_modules import normal_form, encoded_key

HERE = Path(__file__).parent


def load_gzip(name, key):
    with gzip.open(HERE/name,'rt') as f:
        return {r[key]:r for r in map(json.loads,f)}


def monoid(record):
    return [[x if x >= 0 else 6 for x in row]+[6] for row in record['contracted_table']]+[[6]*7]


def encoded(m):
    return [[str(m[i,j]) for j in range(m.ncols())] for i in range(m.nrows())]


def witness(first,second,algebras):
    order1,order2 = first['canonical_source_order'],second['canonical_source_order']
    phi = [None]*7
    for a,b in zip(order1,order2):
        phi[a] = b
    t1,t2 = monoid(algebras[first['source_index']]),monoid(algebras[second['source_index']])
    assert sorted(phi) == list(range(7))
    assert all(phi[t1[i][j]] == t2[phi[i]][phi[j]] for i in range(7) for j in range(7))
    s1 = flint.fmpq_mat(2,2,[flint.fmpq(x) for x in first['canonical_basis_change']])
    s2 = flint.fmpq_mat(2,2,[flint.fmpq(x) for x in second['canonical_basis_change']])
    p = s2*s1.inv()
    v1 = [flint.fmpq_mat(2,2,m) for m in first['matrices']+[[0,0,0,0]]]
    v2 = [flint.fmpq_mat(2,2,m) for m in second['matrices']+[[0,0,0,0]]]
    assert p.det() and all(v2[phi[i]]*p == p*v1[i] for i in range(7))
    return {'first_source_index':first['source_index'],'second_source_index':second['source_index'],
        'first_row_type_index':first['type_index'],'second_row_type_index':second['type_index'],
        'first_table':t1,'second_table':t2,'isomorphism_first_to_second':phi,
        'first_row_matrices':first['matrices'],'second_row_matrices':second['matrices'],
        'intertwiner_first_to_second':encoded(p),
        'verified_identity':'V2(phi(a)) P = P V1(a), all seven a; phi(ab)=phi(a)phi(b)'}


def main():
    algebras = load_gzip('contracted_algebras.jsonl.gz','index')
    modules = load_gzip('row_modules.jsonl.gz','type_index')
    survivors = json.loads((HERE/'four_family_survivors.json').read_text())
    groups = defaultdict(list)
    pair_status = {}
    with gzip.open(HERE/'row_reduction_certificates.jsonl.gz','rt') as f:
        for r in map(json.loads,f):
            key = r['actual_pair_index']
            assert key not in pair_status or pair_status[key] == r['status']
            pair_status[key] = r['status']
    for s in survivors:
        groups[(s['status'],s['actual_pair_index'])].append(modules[s['row_type_index']])
    output,witnesses = [],[]
    witnessed = set()
    for (family,pairid),members in sorted(groups.items()):
        m = members[0]
        a = algebras[m['source_index']]
        word = a['monoid_isomorphism_key']
        table = [[int(word[7*i+j]) for j in range(7)] for i in range(7)]
        mats = m['matrices']+[[0,0,0,0]]
        normal,change = normal_form([mats[i] for i in m['canonical_source_order']])
        alpha,beta,c = normal
        output.append({'family':family,'pair_index':pairid,'canonical_table':table,
            'canonical_matrices':[[str(alpha[i]),str(c[i]),'0',str(beta[i])] for i in range(7)],
            'producer_source_and_row_indices':[[v['source_index'],v['type_index']] for v in members]})
        for other in members[1:]:
            kind = 'source_automorphism' if other['source_index'] == m['source_index'] else 'distinct_literal_source_records'
            if (family,kind) not in witnessed:
                w = witness(m,other,algebras)
                w.update(family=family,duplicate_kind=kind)
                witnesses.append(w)
                witnessed.add((family,kind))
    (HERE/'canonical_survivor_pairs.json').write_text(json.dumps(output,indent=2)+'\n')
    (HERE/'duplicate_pair_witnesses.json').write_text(json.dumps(witnesses,indent=2)+'\n')
    print(json.dumps({'canonical_survivor_pairs':len(output),'explicit_duplicate_witnesses':len(witnesses),
        'witnessed_categories':sorted([list(x) for x in witnessed]),
        'all_pair_dispositions_isomorphism_invariant':True},indent=2))


def export_prefilter():
    algebras = load_gzip('contracted_algebras.jsonl.gz','index')
    seen = set()
    with gzip.open(HERE/'row_modules.jsonl.gz','rt') as source, \
            gzip.open(HERE/'canonical_prefilter_pairs.jsonl.gz','wt') as target:
        for m in map(json.loads,source):
            pairid = m['actual_pair_index']
            if pairid in seen:
                continue
            seen.add(pairid)
            a = algebras[m['source_index']]
            word = a['monoid_isomorphism_key']
            table = [[int(word[7*i+j]) for j in range(7)] for i in range(7)]
            mats = m['matrices']+[[0,0,0,0]]
            normal,change = normal_form([mats[i] for i in m['canonical_source_order']])
            alpha,beta,c = normal
            units = sum(any(table[i][j] == table[j][i] == 0 for j in range(7)) for i in range(7))
            record = {'pair_index':pairid,'canonical_table':table,'unit_order':units,
                'canonical_matrices':[[str(alpha[i]),str(c[i]),'0',str(beta[i])] for i in range(7)]}
            target.write(json.dumps(record)+'\n')
    print(json.dumps({'exported_prefilter_pairs':len(seen)}))


if __name__ == '__main__':
    export_prefilter() if '--prefilter' in sys.argv else main()
