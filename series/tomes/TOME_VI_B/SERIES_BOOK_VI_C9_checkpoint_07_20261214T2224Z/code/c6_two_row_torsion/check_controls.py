"""Bounded exact controls for the two-row torsion argument.

Exhaust all signed graphs on at most three vertices, including loops and
both signs on one pair.  Compare Smith normal forms with the spanning-tree
normal form.  Separately construct the regular-column cyclic monoids for
q=3,4 from their multiplication rules, verify associativity, the four-term
cycles, and the degree-two balanced tensor presentation.  These finite
controls do not replace the universal proof or establish finite CW type.
"""
from itertools import product, combinations_with_replacement
from pathlib import Path
import json
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form


def invariants(rows, generators):
    mat = Matrix(rows) if rows else Matrix.zeros(0, generators)
    diag = smith_normal_form(mat, domain=ZZ)
    nonzero = [abs(int(diag[i, i])) for i in range(min(diag.shape)) if diag[i, i]]
    return generators-len(nonzero), sorted(x for x in nonzero if x > 1)


def graph_prediction(n, edges):
    adjacency = [[] for _ in range(n)]
    for i, j, negative in edges:
        adjacency[i].append((j, negative)); adjacency[j].append((i, negative))
    components, seen = [], set()
    for root in range(n):
        if root in seen:
            continue
        parity, stack, unbalanced = {root: 0}, [root], False
        while stack:
            i = stack.pop(); seen.add(i)
            for j, s in adjacency[i]:
                value = parity[i] ^ s
                if j in parity:
                    unbalanced |= parity[j] != value
                else:
                    parity[j] = value; stack.append(j)
        components.append((0 in parity, unbalanced))
    anchored = next(u for a, u in components if a)
    b = sum(not a and not u for a, u in components)
    u = sum(not a and u for a, u in components)
    return (b, [2]*u) if anchored else (b+1, [2]*max(0, u-1))


graph_count = 0
for n in range(1, 4):
    pairs = list(combinations_with_replacement(range(n), 2))
    for choices in product(range(4), repeat=len(pairs)):
        edges = []
        rows = [[1]+[0]*n]  # x_0=0; last generator is the common translation c.
        for (i, j), choice in zip(pairs, choices):
            for sign in range(2):
                if choice & (1 << sign):
                    row = [0]*(n+1)
                    row[i] += 1
                    row[j] += 1 if sign else -1
                    row[-1] -= sign
                    rows.append(row); edges.append((i, j, sign))
        actual = invariants(rows, n+1)
        predicted = graph_prediction(n, edges)
        assert actual == predicted, (n, choices, actual, predicted)
        graph_count += 1


def cyclic_control(q):
    elements = [('g', a) for a in range(q)] + [('b', i, j) for i in range(2) for j in range(q)]
    def mul(a, b):
        if a[0] == b[0] == 'g': return ('g', (a[1]+b[1]) % q)
        if a[0] == 'g': return b
        if b[0] == 'g': return ('b', a[1], (a[2]+b[1]) % q)
        return ('b', a[1], b[2])
    assert all(mul(mul(a,b),c) == mul(a,mul(b,c)) for a,b,c in product(elements, repeat=3))
    e, f = ('b', 0, 0), ('b', 1, 0)
    for j in range(q):
        a = ('b', 0, j)
        boundary = {}
        for s,t,coefficient in [(a,f,1),(e,f,-1),(a,e,-1),(e,e,1)]:
            for key, coeff in [(t,coefficient),(mul(s,t),-coefficient),(s,coefficient)]:
                boundary[key] = boundary.get(key,0)+coeff
        assert not any(boundary.values())
    rows = [[1]+[0]*(q-1)]
    for m in elements:
        chi = int(m[0] == 'g')
        def action(j): return (j+m[1]) % q if m[0] == 'g' else m[2]
        for j in range(q):
            row=[0]*q
            row[action(j)] += 1; row[action(0)] -= 1
            row[j] -= chi; row[0] += chi
            rows.append(row)
    answer = invariants(rows,q)
    assert answer == (0,[q]), (q,answer)
    return {'q':q,'monoid_order':len(elements),'associativity_triples':len(elements)**3,
            'four_term_cycles':q,'H2_free_rank':answer[0],'H2_torsion':answer[1],
            'finite_CW_hypothesis_omitted_conclusion_fails':True}


result={'signed_graphs_checked':graph_count,'vertices_max':3,
        'signed_graph_smith_normal_forms':'all agree with proved normal form',
        'negative_controls':[cyclic_control(3),cyclic_control(4)],
        'scope':'Exact bounded checks; universal signed-graph theorem and Miller input remain mathematical proofs.'}
output=Path(__file__).with_name('control_results.json')
output.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
