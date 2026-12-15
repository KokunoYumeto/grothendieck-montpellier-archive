#!/usr/bin/env python3
"""Definition-based controls for extreme-corner removal; no census claim."""
from __future__ import annotations

import json
from datetime import datetime, timezone
from itertools import product
from pathlib import Path

import sympy as sp


def rank(rows, modulus=None):
    if not rows:
        return 0
    if modulus is None:
        return sp.Matrix(rows).rank()
    a = [[int(v) % modulus for v in row] for row in rows]
    r = 0
    for j in range(len(a[0])):
        pivot = next((i for i in range(r, len(a)) if a[i][j]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        inv = pow(a[r][j], -1, modulus)
        a[r] = [(x * inv) % modulus for x in a[r]]
        for i in range(len(a)):
            if i != r:
                c = a[i][j]
                a[i] = [(x-c*y) % modulus for x,y in zip(a[i],a[r])]
        r += 1
        if r == len(a):
            break
    return r


def band_monoid(side):
    def multiply(a, b):
        if a == 0:
            return b
        if b == 0:
            return a
        return a if side == "left" else b
    return [[multiply(a,b) for b in range(3)] for a in range(3)]


def invariant_vector(table, right=True):
    n = len(table)
    equations, rhs = [], []
    for a in range(n):
        for k in range(n):
            equations.append([
                int((table[i][a] if right else table[a][i]) == k)-int(i == k)
                for i in range(n)
            ])
            rhs.append(0)
    equations.append([1]*n)
    rhs.append(1)
    matrix = sp.Matrix(equations)
    augmented = matrix.row_join(sp.Matrix(rhs))
    return matrix.rank() == augmented.rank()


def collage(table, action):
    """table[a][b]=a after b; action[a][s]=a after the crossing s."""
    n, size = len(table), len(action[0])
    # Identity of the source; then all arrows of the sink; then crossings.
    src = [0]+[1]*n+[0]*size
    dst = [0]+[1]*n+[1]*size
    identities = {0, 1}
    def compose(f, g):
        assert src[f] == dst[g]
        if f == 0:
            return g
        if g == 0:
            return f
        if f <= n and g <= n:
            return 1+table[f-1][g-1]
        assert 1 <= f <= n and g > n
        return n+1+action[f-1][g-n-1]
    for f,g,h in product(range(len(src)), repeat=3):
        if src[f] == dst[g] and src[g] == dst[h]:
            assert compose(f,compose(g,h)) == compose(compose(f,g),h)
    for f in range(len(src)):
        assert compose(0 if dst[f] == 0 else 1, f) == f
        assert compose(f, 0 if src[f] == 0 else 1) == f
    return src, dst, identities, compose


def nerve_homology(category, field):
    src,dst,ids,compose = category
    arrows = [i for i in range(len(src)) if i not in ids]
    chains = [[(0,), (1,)]]
    chains.append([(a,) for a in arrows])
    for n in range(2, 4):
        chains.append([c+(a,) for c in chains[-1] for a in arrows
                       if dst[c[-1]] == src[a]])
    boundaries = [None]
    for n in range(1,4):
        row_index = {c:i for i,c in enumerate(chains[n-1])}
        matrix = [[0]*len(chains[n]) for _ in chains[n-1]]
        for j,c in enumerate(chains[n]):
            if n == 1:
                matrix[row_index[(dst[c[0]],)]][j] += 1
                matrix[row_index[(src[c[0]],)]][j] -= 1
                continue
            terms = [(c[1:], 1), (c[:-1], (-1)**n)]
            for k in range(1,n):
                composed = compose(c[k],c[k-1])
                if composed not in ids:
                    terms.append((c[:k-1]+(composed,)+c[k+1:],(-1)**k))
            for face,sign in terms:
                matrix[row_index[face]][j] += sign
        boundaries.append(matrix)
    for n in [2,3]:
        assert sp.Matrix(boundaries[n-1])*sp.Matrix(boundaries[n]) == sp.zeros(len(chains[n-2]),len(chains[n]))
    ranks = [0]+[rank(boundaries[n],field) for n in range(1,4)]
    betti = [len(chains[n])-ranks[n]-ranks[n+1] for n in range(3)]
    return {"chain_dimensions_through_3":[len(x) for x in chains], "betti_through_2":betti}


def main():
    left, right = band_monoid("left"), band_monoid("right")
    handedness = {
        "left_zero_adjoined_identity_right_projective":invariant_vector(left),
        "left_zero_adjoined_identity_left_projective":invariant_vector(left,False),
        "right_zero_adjoined_identity_right_projective":invariant_vector(right),
        "right_zero_adjoined_identity_left_projective":invariant_vector(right,False),
    }
    assert list(handedness.values()) == [True,False,False,True]
    cyclic = [[(a+b)%2 for b in range(2)] for a in range(2)]
    regular = collage(cyclic,cyclic)
    trivial_minimal_group = collage(left,[[0,1],[0,0],[1,1]])
    examples = {}
    for name,c in [("regular_C2_crossing",regular),
                   ("left_zero_corner_two_states",trivial_minimal_group)]:
        examples[name] = {"Q":nerve_homology(c,None),
                          "F2":nerve_homology(c,2),
                          "F3":nerve_homology(c,3)}
    assert examples["regular_C2_crossing"]["Q"]["betti_through_2"] == [1,0,0]
    assert examples["regular_C2_crossing"]["F3"]["betti_through_2"] == [1,0,0]
    assert examples["regular_C2_crossing"]["F2"]["betti_through_2"] == [1,1,1]
    for result in examples["left_zero_corner_two_states"].values():
        assert result["betti_through_2"] == [1,0,0]
    report = {
        "checked_at_utc":datetime.now(timezone.utc).isoformat(),
        "scope":"Typed category axioms, normalized nerve differential, low-degree coefficient and handedness controls. This is not a finite-category enumeration or proof-assistant certificate.",
        "handedness":handedness,
        "examples":examples,
        "quotient":"Both orbit quotients are the two-object interval, with Betti numbers [1,0,0] over all fields.",
        "required_failure":"The regular C2 crossing has nonzero mod-two H1 and H2, so the quotient fails at the prime dividing the minimal group order.",
        "status":"all specified controls passed"
    }
    target=Path(__file__).with_suffix('.json')
    target.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__ == '__main__':
    main()
