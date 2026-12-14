"""Fresh exact row-syzygy reduction for the six-dimensional census.

Source-exposed reconstruction, using the earlier producer's projective-cover
and split-summand methods. Every successful reduction has literal rational
matrix identities. An unsuccessful bounded splitting search is never an
exclusion; its case must instead satisfy the checked local-corner theorem.
No prescribed counts enter the calculation.
"""
from collections import Counter, defaultdict
from pathlib import Path
import gzip
import json
import random
import time
from algebra_census import flint, multiply, span, ZERO

HERE = Path(__file__).parent


def zero(r, c):
    return flint.fmpq_mat(r, c)


def eye(n):
    return flint.fmpq_mat(n, n, [int(i == j) for i in range(n) for j in range(n)])


def matrix(rows):
    return flint.fmpq_mat([[flint.fmpq(x) for x in row] for row in rows])


def encoded(x):
    return [[str(x[i,j]) for j in range(x.ncols())] for i in range(x.nrows())]


def columns(x):
    r, k = x.transpose().rref()
    return flint.fmpq_mat(x.nrows(), k, [r[j,i] for i in range(x.nrows()) for j in range(k)])


def join(parts):
    assert parts
    n = parts[0].nrows()
    assert all(p.nrows() == n for p in parts)
    return flint.fmpq_mat(n, sum(p.ncols() for p in parts),
                         [p[i,j] for i in range(n) for p in parts for j in range(p.ncols())])


def coordinates(b):
    n, k = b.nrows(), b.ncols()
    if not k:
        return zero(0, n)
    r, rank = b.transpose().rref()
    assert rank == k
    pivots = [next(j for j in range(n) if r[i,j]) for i in range(k)]
    inverse = matrix([[b[i,j] for j in range(k)] for i in pivots]).inv()
    c = zero(k, n)
    for i in range(k):
        for j, p in enumerate(pivots):
            c[i,p] = inverse[i,j]
    assert c*b == eye(k)
    return c


def kernel(x):
    r, rank = x.rref()
    n = x.ncols()
    pivots = [next(j for j in range(n) if r[i,j]) for i in range(rank)]
    free = [j for j in range(n) if j not in pivots]
    b = zero(n, len(free))
    for c, j in enumerate(free):
        b[j,c] = 1
        for i, p in enumerate(pivots):
            b[p,c] = -r[i,j]
    assert not any(x*b) and b.rank() == n-rank
    return b


def linear(coefficients, actions):
    result = zero(actions[0].nrows(), actions[0].ncols())
    for c, a in zip(coefficients, actions):
        if c:
            result += flint.fmpq(c)*a
    return result


def block(parts):
    n = sum(p.nrows() for p in parts)
    result, offset = zero(n, n), 0
    for p in parts:
        for i in range(p.nrows()):
            for j in range(p.ncols()):
                result[offset+i,offset+j] = p[i,j]
        offset += p.nrows()
    return result


class Algebra:
    def __init__(self, record):
        self.record = record
        self.table = record['contracted_table']
        self.e = [[flint.fmpq(x) for x in v] for v in record['vertex_idempotents']]
        self.j = record['radical_basis']
        self.pdims = [1+sum(row[k] for row in record['radical_components']) for k in range(len(self.e))]
        self.left = []
        self.projects = {}
        for a in range(6):
            l = zero(6, 6)
            for b in range(6):
                z = self.table[a][b]
                if z >= 0:
                    l[z,b] = 1
            self.left.append(l)

    def projective(self, k):
        if k not in self.projects:
            e = flint.fmpq_mat(6, 1, self.e[k])
            b = columns(join([l*e for l in self.left]))
            c = coordinates(b)
            actions = [c*l*b for l in self.left]
            assert b.ncols() == self.pdims[k]
            assert all(l*b == b*m for l,m in zip(self.left, actions))
            self.projects[k] = b, actions
        return self.projects[k]

    def top(self, actions):
        radical = columns(join([linear(j, actions) for j in self.j]))
        multiplicities = [join([radical, linear(e, actions)]).rank()-radical.ncols() for e in self.e]
        assert sum(multiplicities) == actions[0].nrows()-radical.ncols()
        return radical, multiplicities, sum(a*b for a,b in zip(multiplicities, self.pdims))


def cover(algebra, actions):
    dimension = actions[0].nrows()
    radical, top, pdim = algebra.top(actions)
    generated, generators = radical, []
    for k, multiplicity in enumerate(top):
        e = linear(algebra.e[k], actions)
        found = 0
        for c in range(dimension):
            v = flint.fmpq_mat(dimension, 1, [e[i,c] for i in range(dimension)])
            candidate = join([generated, v])
            if candidate.rank() == generated.ncols():
                continue
            generated = columns(candidate)
            generators.append((k,v))
            found += 1
        assert found == multiplicity
    pieces, projectives = [], []
    for k, v in generators:
        b, p = algebra.projective(k)
        f = zero(dimension, b.ncols())
        for c in range(b.ncols()):
            w = linear([b[i,c] for i in range(6)], actions)*v
            for i in range(dimension):
                f[i,c] = w[i,0]
        pieces.append(f)
        projectives.append(p)
    f = join(pieces)
    assert f.ncols() == pdim and f.rank() == dimension
    p = [block([m[a] for m in projectives]) for a in range(6)]
    assert all(actions[a]*f == f*p[a] for a in range(6))
    k = kernel(f)
    c = coordinates(k)
    result = [c*a*k for a in p]
    assert all(p[a]*k == k*result[a] for a in range(6))
    return result, {'projective_vertices':[a for a,v in generators],
        'differential':encoded(f), 'kernel':encoded(k),
        'projective_cover_dimension':pdim, 'kernel_dimension':k.ncols()}


def hom(source, target):
    k, n = source[0].nrows(), target[0].nrows()
    equations = []
    for a in range(6):
        for i in range(n):
            for j in range(k):
                row = [flint.fmpq(0)]*(n*k)
                for l in range(n):
                    row[l*k+j] += target[a][i,l]
                for l in range(k):
                    row[i*k+l] -= source[a][l,j]
                if any(row):
                    equations.append(row)
    solution = kernel(matrix(equations) if equations else zero(0,n*k))
    return [flint.fmpq_mat(n,k,[solution[i,c] for i in range(n*k)]) for c in range(solution.ncols())]


def split(source, target, seed):
    k, n = source[0].nrows(), target[0].nrows()
    if n < k:
        return None
    inclusions, retractions = hom(source,target), hom(target,source)
    if not inclusions or not retractions:
        return None
    def check(f,g):
        product = g*f
        if not product.det():
            return None
        f = f*product.inv()
        assert g*f == eye(k)
        assert all(target[a]*f == f*source[a] and source[a]*g == g*target[a] for a in range(6))
        return f,g
    for f in inclusions:
        for g in retractions:
            result = check(f,g)
            if result:
                return result
    rng = random.Random(seed)
    for attempt in range(12):
        f = sum((rng.randrange(-2,3)*m for m in inclusions), zero(n,k))
        g = sum((rng.randrange(-2,3)*m for m in retractions), zero(k,n))
        result = check(f,g)
        if result:
            return result
    return None


def remove_projectives(algebra, actions, seed):
    records = []
    while actions[0].nrows():
        found = False
        for vertex, dimension in enumerate(algebra.pdims):
            if dimension > actions[0].nrows():
                continue
            b,p = algebra.projective(vertex)
            splitting = split(p,actions,seed+vertex)
            if splitting is None:
                continue
            f,g = splitting
            k = kernel(g)
            c = coordinates(k)
            result = [c*m*k for m in actions]
            assert all(actions[a]*k == k*result[a] for a in range(6))
            records.append({'vertex':vertex,'inclusion':encoded(f),'retraction':encoded(g),'complement':encoded(k)})
            actions,found = result,True
            break
        if not found:
            break
    return actions,records


def square_zero(algebra, first):
    radical, top, dimension = algebra.top(first)
    assert not radical.ncols()
    q = algebra.record['quiver']
    n = len(q)
    reach = [[bool(x) for x in row] for row in q]
    for k in range(n):
        for i in range(n):
            for j in range(n):
                reach[i][j] |= reach[i][k] and reach[k][j]
    possible = [i for i,x in enumerate(top) if x and any(q[j][i] for j in range(n))]
    acyclic = [i for i in possible if not reach[i][i]]
    detail = {'possible_Tor2_vertices':possible,'acyclic_possible_Tor2_vertices':acyclic}
    if not acyclic:
        return 'square_zero_persistence' if possible else 'square_zero_Tor2_zero', detail
    assert n == 3
    entries = sorted(x for row in q for x in row if x)
    if entries == [1,2]:
        family = 'square_zero_parallel_chain'
    elif entries == [1,1,1]:
        family = 'square_zero_triangle'
    else:
        raise AssertionError(('unclassified_square_zero',q))
    # Verify a relabeling to the claimed acyclic algebra, not merely edge counts.
    from itertools import permutations
    expected = [[0,0,0],[2 if family.endswith('parallel_chain') else 1,0,0],
                [0 if family.endswith('parallel_chain') else 1,1,0]]
    orders = [p for p in permutations(range(3))
        if all(q[p[i]][p[j]] == expected[i][j] for i in range(3) for j in range(3))]
    assert orders
    detail.update(family=family,quiver_vertex_order=orders[0])
    return family,detail


def local_corner(algebra, actions):
    d = algebra.record
    if d['semisimple_dimension'] != 2:
        return None
    c = d['radical_components']
    if sorted(c[i][i] for i in range(2)) != [0,3] or c[0][1]+c[1][0] != 1:
        return None
    local = next(i for i in range(2) if c[i][i] == 3)
    other = 1-local
    if c[other][local] != 1 or c[local][other] != 0:
        return None
    if any(linear(e,actions).rank() != 1 for e in algebra.e):
        return None
    e = algebra.e[local]
    for j in algebra.j:
        corner = multiply(multiply(e,j,algebra.table),e,algebra.table)
        if any(linear(corner,actions)):
            return None
    return {'local_vertex':local,'scalar_vertex':other,
            'checked_dependency':'lem:finmon-six-local-corner-odd'}


def higher(algebra, first, row, tid):
    stable,removed = remove_projectives(algebra,first,tid)
    assert stable[0].nrows()
    initial = stable
    record = {'initial_projective_summands_removed':removed,
              'initial_stable_actions':[encoded(m) for m in stable], 'syzygies':[]}
    for depth in range(1,5):
        following,c = cover(algebra,stable)
        following,removed = remove_projectives(algebra,following,tid+depth)
        record['syzygies'].append({'cover':c,'removed_projectives':removed,
                                  'stable_actions':[encoded(m) for m in following],
                                  'stable_dimension':following[0].nrows()})
        if not following[0].nrows():
            assert depth == 1
            raw = algebra.record.get('raw_pd2_algebra_type')
            assert raw
            actions = {name:linear(v,row) for name,v in zip(raw['basis_names'],raw['basis'])}
            assert actions['e'].rank() == actions['f'].rank() == actions['b'].rank() == 1
            assert not any(actions['a']) and not any(actions['c'])
            for name in ('x','z'):
                if name in actions:
                    assert not any(actions[name])
            record.update(family=raw['family'],row_projective_dimension=2,
                          named_basis_row_actions={k:encoded(v) for k,v in actions.items()})
            return raw['family'],record
        splitting = split(initial,following,tid+100*depth)
        if splitting:
            f,g = splitting
            record.update(period=depth,recurrence_inclusion=encoded(f),recurrence_retraction=encoded(g))
            return 'split_syzygy_recurrence',record
        if following[0].nrows() > 24:
            break
        stable = following
    corner = local_corner(algebra,row)
    if corner:
        record['local_corner'] = corner
        return 'odd_local_corner',record
    return 'UNRESOLVED',record


def main():
    start = time.monotonic()
    with gzip.open(HERE/'contracted_algebras.jsonl.gz','rt') as f:
        algebras = {a['index']:a for a in map(json.loads,f)}
    cache,counts,pairs = {},Counter(),defaultdict(set)
    survivors = []
    with gzip.open(HERE/'row_modules.jsonl.gz','rt') as source, \
            gzip.open(HERE/'row_reduction_certificates.jsonl.gz','wt') as target:
        for line in source:
            m = json.loads(line)
            sid,tid = m['source_index'],m['type_index']
            d = algebras[sid]
            detail = {}
            if d['status'] != 'split_basic':
                assert d['status'] == 'nonsplit_or_nonbasic'
                status = 'nonsplit_structural'
            else:
                if sid not in cache:
                    cache[sid] = Algebra(d)
                a = cache[sid]
                v = [flint.fmpq_mat(2,2,x) for x in m['matrices']]
                assert v[0] == eye(2)
                assert all(v[i]*v[j] == (v[a.table[i][j]] if a.table[i][j] >= 0 else zero(2,2))
                           for i in range(6) for j in range(6))
                first,initial = cover(a,v)
                detail['row_cover'] = initial
                if not first[0].nrows():
                    status = 'projective'
                else:
                    radical,top,pdim = a.top(first)
                    detail.update(first_syzygy_actions=[encoded(x) for x in first],
                                  first_syzygy_top_multiplicities=top,
                                  first_syzygy_radical_dimension=radical.ncols())
                    if pdim == first[0].nrows():
                        status = 'projective_dimension_one'
                    elif d['radical_power_dimensions'][1] == 0:
                        status,extra = square_zero(a,first)
                        detail.update(extra)
                    else:
                        status,extra = higher(a,first,v,tid)
                        detail.update(extra)
            counts[status] += 1
            pairs[status].add(m['actual_pair_index'])
            certificate = {'source_index':sid,'row_type_index':tid,
                'actual_pair_index':m['actual_pair_index'],'status':status,**detail}
            target.write(json.dumps(certificate)+'\n')
            if status in ('square_zero_parallel_chain','square_zero_triangle','Nakayama5_times_Q','loop_cycle6'):
                survivors.append(certificate)
            if (tid+1)%2000 == 0:
                print('reduced',tid+1,dict(counts),'seconds',round(time.monotonic()-start,2),flush=True)
    summary = {'complete':not counts['UNRESOLVED'],'literal_module_record_counts':dict(counts),
        'actual_pair_isomorphism_counts':{k:len(v) for k,v in pairs.items()},
        'literal_survivor_records':len(survivors),
        'actual_survivor_pairs':len({s['actual_pair_index'] for s in survivors}),
        'seconds':time.monotonic()-start}
    (HERE/'row_reduction_summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    (HERE/'four_family_survivors.json').write_text(json.dumps(survivors,indent=2)+'\n')
    print(json.dumps(summary,indent=2),flush=True)


if __name__ == '__main__':
    main()
