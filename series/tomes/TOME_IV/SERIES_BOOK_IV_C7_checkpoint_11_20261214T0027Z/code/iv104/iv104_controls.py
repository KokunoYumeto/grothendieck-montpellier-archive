"""Finite permutation controls for the corrected stabilizer intersections.

All groups are constructed as sets of explicit permutations. Composition is
left action composition: compose(g, h)[x] = g[h[x]]. No group library is used.
GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV; SERIES_BOOK_IV_C7.
"""

from datetime import datetime, timezone
from itertools import permutations, product
import json


def compose(g, h):
    return tuple(g[h[x]] for x in range(len(g)))


def inverse(g):
    return tuple(g.index(x) for x in range(len(g)))


def sign(g):
    return (-1) ** sum(g[i] > g[j] for i in range(len(g)) for j in range(i + 1, len(g)))


def power(g, exponent):
    answer = tuple(range(len(g)))
    for _ in range(exponent):
        answer = compose(g, answer)
    return answer


def closure(generators):
    identity = tuple(range(len(generators[0])))
    result, frontier = {identity}, [identity]
    while frontier:
        old = frontier.pop()
        for g in generators:
            new = compose(g, old)
            if new not in result:
                result.add(new)
                frontier.append(new)
    return result


def check_intersections(H, Z, G, s, t):
    identity = tuple(range(len(next(iter(G)))))
    n = len(identity)
    assert {h[s] for h in H} == set(range(n))
    assert all(compose(h, z) == compose(z, h) for h in H for z in Z)
    assert all(compose(z, w) == compose(w, z) for z in Z for w in Z)
    assert Z <= G
    assert all(compose(g, z) == compose(z, g) for g in G for z in Z)
    assert all(len({z[x] for z in Z}) == len(Z) for x in range(n))
    orbit_s, orbit_t = {z[s] for z in Z}, {z[t] for z in Z}
    T = {g for g in G if g[s] in orbit_s and g[t] in orbit_t}
    delta = []
    for x in (s, t):
        coordinate = {}
        for g in T:
            matches = [z for z in Z if z[x] == g[x]]
            assert len(matches) == 1
            coordinate[g] = matches[0]
        assert set(coordinate.values()) == Z
        assert all(coordinate[compose(g, h)] == compose(coordinate[g], coordinate[h]) for g in T for h in T)
        delta.append(coordinate)
    kernels = [{g for g in T if d[g] == identity} for d in delta]
    K = {g for g in G if g[s] == s and g[t] == t}
    assert kernels[0] & kernels[1] == K
    assert kernels[0] & Z == {identity} == kernels[1] & Z
    inverse_checks = 0
    for d, Ti in zip(delta, kernels):
        alpha = {(u, z): compose(u, z) for u, z in product(Ti, Z)}
        assert set(alpha.values()) == T and len(set(alpha.values())) == len(alpha)
        beta = {g: (compose(g, inverse(d[g])), d[g]) for g in T}
        assert all(alpha[beta[g]] == g for g in T)
        assert all(beta[g] == pair for pair, g in alpha.items())
        inverse_checks += len(T) + len(alpha)
    return {"group_order": len(G), "scalar_order": len(Z), "T_order": len(T),
            "T0_order": len(kernels[0]), "T1_order": len(kernels[1]),
            "pair_stabilizer_order": len(K), "two_sided_inverse_checks": inverse_checks}, K


def main():
    S4 = set(permutations(range(4)))
    identity4 = tuple(range(4))
    A4 = {g for g in S4 if sign(g) == 1}
    normalizer = {g for g in S4 if {compose(compose(g, h), inverse(g)) for h in A4} == A4}
    assert normalizer == S4
    oriented_edges = {(s, t) for s in range(4) for t in range(4) if s != t}
    orbit = {(h[0], h[1]) for h in A4}
    assert orbit == oriented_edges and len(A4) == len(oriented_edges) == 12
    assert {h for h in A4 if (h[0], h[1]) == (0, 1)} == {identity4}
    # Source (89): with trivial scalars T_H is trivial, and U0 x U1 -> H is injective.
    U0 = {h for h in A4 if h[0] == 0}
    U1 = {h for h in A4 if h[1] == 1}
    assert len({compose(u, v) for u, v in product(U0, U1)}) == len(U0) * len(U1) == 9
    tetra, K = check_intersections(A4, {identity4}, normalizer, 0, 1)
    assert K == {identity4, (0, 1, 3, 2)}
    tetra.update({"oriented_edge_count": len(oriented_edges), "H_order": len(A4),
                  "normalizer_order": len(normalizer), "source_89_product_count": 9,
                  "incorrect_intersection_identity_fails": len(K) != 1})

    r = tuple(3 * (x // 3) + ((x % 3 + 1) % 3) for x in range(6))
    layer_swap = tuple((x + 3) % 6 for x in range(6))
    H = closure([r, layer_swap])
    Z = closure([r])
    G = {g for g in permutations(range(6)) if compose(g, r) == compose(r, g)}
    nontrivial, _ = check_intersections(H, Z, G, 0, 3)
    assert nontrivial["group_order"] == 18
    assert nontrivial["scalar_order"] == 3
    assert nontrivial["T_order"] == 9

    # Negative control: without transitivity a nonidentity commuting scalar may fix s.
    fixed_point_scalar = (0, 2, 1)
    bad_Z = closure([fixed_point_scalar])
    ambiguous = [z for z in bad_Z if z[0] == 0]
    assert len(ambiguous) == 2
    # Negative control: in S3, the evaluation coordinate for C3 is not a homomorphism.
    r3 = (1, 2, 0)
    Z3 = closure([r3])
    reflection = (1, 0, 2)
    d = lambda g: next(z for z in Z3 if z[0] == g[0])
    assert d(compose(reflection, reflection)) != compose(d(reflection), d(reflection))
    result = {"completed_utc": datetime.now(timezone.utc).isoformat(),
              "tetrahedral_source_scope": tetra,
              "nontrivial_scalar_split": nontrivial,
              "negative_controls": {"nontransitive_evaluation_ambiguous": len(ambiguous) == 2,
                                    "noncentralizing_coordinate_homomorphism_fails": True},
              "status": "PASS"}
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
