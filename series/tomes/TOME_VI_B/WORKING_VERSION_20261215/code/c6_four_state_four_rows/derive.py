#!/usr/bin/env python3
"""Fresh B790 restricted-hull enumeration and exact binary certificates.

No archived target code or outputs are imported.  The three matrices are
the definitions in the already proved four-by-four hull theorem.
"""

from collections import Counter, defaultdict, deque
from itertools import combinations, product
from pathlib import Path
import json
import time


OUT = Path(__file__).resolve().parent
START = time.monotonic()
TRANS = list(product(range(4), repeat=4))
T_INDEX = {t: i for i, t in enumerate(TRANS)}
T_ID = T_INDEX[(0, 1, 2, 3)]
T_CONST = {T_INDEX[(j,) * 4] for j in range(4)}
COMPOSE = [
    [T_INDEX[tuple(f[g[j]] for j in range(4))] for g in TRANS]
    for f in TRANS
]
AUG = [
    tuple(int(f[j] == i) - int(f[0] == i)
          for i in range(1, 4) for j in range(1, 4))
    for f in TRANS
]
FORMS = {
    "216": (2, 2, 1, 1, 0, 0, 1, 1, 0),
    "217": (-1, 0, -1, -1, 0, 0, 0, 1, 0),
    "221": (2, 1, 1, 1, 0, 0, 1, 1, 0),
}
EXPECTED_HULL_SIZES = {"216": 60, "217": 140, "221": 82}


def mm(a, b):
    return tuple(sum(a[3 * i + k] * b[3 * k + j]
                     for k in range(3))
                 for i in range(3) for j in range(3))


def transpose(a):
    return tuple(a[3 * j + i] for i in range(3) for j in range(3))


def mod2(a):
    return tuple(x & 1 for x in a)


def xor_matrices(*items):
    return tuple(sum(a[k] for a in items) & 1 for k in range(9))


def mv(a, v):
    return tuple(sum(a[3 * i + j] * v[j] for j in range(3))
                 for i in range(3))


def outer(v, w):
    return tuple(v[i] * w[j] for i in range(3) for j in range(3))


def displacement(t):
    return tuple(int(TRANS[t][0] == i) for i in range(1, 4))


def bit_indices(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def reduced(v, basis):
    remainder = 0
    while v:
        p = v.bit_length() - 1
        if p not in basis:
            remainder |= 1 << p
            v ^= 1 << p
        else:
            v ^= basis[p]
    return remainder


def column_basis(columns):
    basis = {}
    for v in columns:
        v = reduced(v, basis)
        if v:
            basis[v.bit_length() - 1] = v
    return basis


def kernel_relations(columns):
    basis = {}
    relations = []
    for j, original in enumerate(columns):
        v, relation = original, 1 << j
        while v:
            p = v.bit_length() - 1
            if p not in basis:
                basis[p] = (v, relation)
                break
            v ^= basis[p][0]
            relation ^= basis[p][1]
        if not v:
            relations.append(relation)
    return relations


def apply_columns(columns, vector):
    out = 0
    for j in bit_indices(vector):
        out ^= columns[j]
    return out


def dot(a, b):
    return (a & b).bit_count() & 1


def construct_hull(name, form):
    right = defaultdict(list)
    for t in range(256):
        right[mm(transpose(AUG[t]), form)].append(t)
    actors = []
    for s in range(256):
        for t in right[mm(form, AUG[s])]:
            actors.append((s, t))
    actors.sort(key=lambda x: (not (x[0] in T_CONST
                                   and x[1] in T_CONST),
                               TRANS[x[0]], TRANS[x[1]]))
    index = {a: i for i, a in enumerate(actors)}
    assert len(actors) == EXPECTED_HULL_SIZES[name]
    assert all(s in T_CONST and t in T_CONST for s, t in actors[:16])
    identity = index[(T_ID, T_ID)]
    multiplication = [
        [index[(COMPOSE[s][a], COMPOSE[b][t])]
         for a, b in actors]
        for s, t in actors
    ]
    for a in range(len(actors)):
        for k in range(16):
            assert multiplication[a][k] < 16
            assert multiplication[k][a] < 16
    extended = [[0] * 4 for _ in range(4)]
    for i in range(1, 4):
        for j in range(1, 4):
            extended[i][j] = form[(i - 1) * 3 + j - 1]

    def cocycle(a, b):
        return extended[TRANS[actors[a][1]][0]][TRANS[actors[b][0]][0]]

    forbidden = set()
    cyclic_records = []
    for a in range(len(actors)):
        positions, powers = {}, []
        x = a
        while x not in positions:
            positions[x] = len(powers)
            powers.append(x)
            x = multiplication[x][a]
        cycle = powers[positions[x]:]
        identities = [c for c in cycle if multiplication[c][c] == c]
        assert len(identities) == 1
        e = identities[0]
        g = multiplication[e][a]
        restriction = sum(cocycle(c, g) for c in cycle) % len(cycle)
        if restriction:
            forbidden.add(a)
        cyclic_records.append({
            "actor": a, "cycle": cycle, "identity": e,
            "generator": g, "restriction": restriction,
        })
    return {
        "name": name, "form": form, "actors": actors,
        "identity": identity, "multiplication": multiplication,
        "forbidden": forbidden, "cyclic_records": cyclic_records,
    }


def enumerate_candidates(hull):
    mult = hull["multiplication"]
    identity = hull["identity"]
    actors = hull["actors"]
    forbidden = hull["forbidden"]
    all_candidates = {}
    subset_counts = []

    for core in combinations(range(4), 2):
        allowed = [
            a for a, (_, t) in enumerate(actors)
            if a >= 16 and a != identity and a not in forbidden
            and all(TRANS[t][u] in core for u in core)
        ]
        allowed_mask = sum(1 << a for a in allowed)
        closure_cache = {}

        def closure(seed):
            if seed in closure_cache:
                return closure_cache[seed]
            current = seed
            items = list(bit_indices(seed))
            queue = deque(items)
            while queue:
                a = queue.popleft()
                for b in tuple(items):
                    for p in (mult[a][b], mult[b][a]):
                        if p < 16 or p == identity or (current >> p) & 1:
                            continue
                        if not (allowed_mask >> p) & 1:
                            closure_cache[seed] = None
                            return None
                        current |= 1 << p
                        if current.bit_count() > 7:
                            closure_cache[seed] = None
                            return None
                        items.append(p)
                        queue.append(p)
            closure_cache[seed] = current
            return current

        seen, queue = {0}, deque([0])
        while queue:
            current = queue.popleft()
            if current.bit_count() == 7:
                all_candidates.setdefault(current, []).append(core)
                continue
            for a in allowed:
                if (current >> a) & 1:
                    continue
                result = closure(current | (1 << a))
                if result is not None and result not in seen:
                    seen.add(result)
                    queue.append(result)
        distribution = Counter(m.bit_count() for m in seen)
        record = {
            "core": core, "allowed_optional": len(allowed),
            "closed_counts_by_optional_size": dict(sorted(distribution.items())),
        }
        subset_counts.append(record)
        print(json.dumps({"phase": "enumeration", "hull": hull["name"],
                          **record}), flush=True)
    return all_candidates, subset_counts


def bar_data(hull, optional):
    q = len(optional)
    assert q == 7
    position = {a: i for i, a in enumerate(optional)}
    mult = hull["multiplication"]
    aa = [mod2(AUG[hull["actors"][a][0]]) for a in optional]
    bb = [mod2(AUG[hull["actors"][a][1]]) for a in optional]

    def product_letter(a, b):
        return position.get(mult[optional[a]][optional[b]])

    def c1(j, a, i):
        return (j * q + a) * 3 + i

    def c2(j, a, b, i):
        return ((j * q + a) * q + b) * 3 + i

    d1 = []
    for j, a, i in product(range(3), range(q), range(3)):
        value = 0
        for k in range(3):
            if bb[a][3 * k + j]:
                value ^= 1 << (k * 3 + i)
            if aa[a][3 * k + i]:
                value ^= 1 << (j * 3 + k)
        d1.append(value)

    d2 = []
    for j, a, b, i in product(range(3), range(q), range(q), range(3)):
        value = 0
        for k in range(3):
            if bb[a][3 * k + j]:
                value ^= 1 << c1(k, b, i)
            if aa[b][3 * k + i]:
                value ^= 1 << c1(j, a, k)
        ab = product_letter(a, b)
        if ab is not None:
            value ^= 1 << c1(j, ab, i)
        assert apply_columns(d1, value) == 0
        d2.append(value)

    def third_columns():
        for j, a, b, c, i in product(range(3), range(q), range(q),
                                    range(q), range(3)):
            value = 0
            for k in range(3):
                if bb[a][3 * k + j]:
                    value ^= 1 << c2(k, b, c, i)
                if aa[c][3 * k + i]:
                    value ^= 1 << c2(j, a, b, k)
            ab = product_letter(a, b)
            bc = product_letter(b, c)
            if ab is not None:
                value ^= 1 << c2(j, ab, c, i)
            if bc is not None:
                value ^= 1 << c2(j, a, bc, i)
            assert apply_columns(d2, value) == 0
            yield value
    return d1, d2, third_columns


def cup_primitive(hull, optional):
    elements = list(range(16)) + [hull["identity"]] + list(optional)
    position = {a: i for i, a in enumerate(optional)}
    form = mod2(hull["form"])
    left, right, alpha, beta, base = {}, {}, {}, {}, {}
    for a in elements:
        s, t = hull["actors"][a]
        left[a], right[a] = mod2(AUG[s]), mod2(AUG[t])
        alpha[a], beta[a] = displacement(s), displacement(t)
        base[a] = mod2(outer(mv(form, alpha[a]),
                             mv(transpose(form), beta[a])))

    equations = []
    basis = {}
    for n, p in product(elements, repeat=2):
        np = hull["multiplication"][n][p]
        rhs = xor_matrices(
            outer(mv(form, alpha[n]), mv(transpose(form), beta[p])),
            base[np], mm(transpose(right[n]), base[p]),
            mm(base[n], left[p]),
        )
        for i, j in product(range(3), repeat=2):
            row = 0
            if np in position:
                row ^= 1 << (9 * position[np] + 3 * i + j)
            for k in range(3):
                if p in position and right[n][3 * k + i]:
                    row ^= 1 << (9 * position[p] + 3 * k + j)
                if n in position and left[p][3 * k + j]:
                    row ^= 1 << (9 * position[n] + 3 * i + k)
            value = rhs[3 * i + j]
            equations.append((row, value))
            while row:
                pivot = row.bit_length() - 1
                if pivot not in basis:
                    basis[pivot] = (row, value)
                    break
                row ^= basis[pivot][0]
                value ^= basis[pivot][1]
            if not row and value:
                return None
    solution = 0
    for pivot in sorted(basis):
        row, value = basis[pivot]
        if value ^ dot(row ^ (1 << pivot), solution):
            solution |= 1 << pivot
    assert all(dot(row, solution) == value for row, value in equations)

    correction = {
        a: tuple((solution >> (9 * position[a] + k)) & 1 for k in range(9))
        for a in optional
    }
    full = {
        a: xor_matrices(base[a], correction.get(a, (0,) * 9))
        for a in elements
    }
    checked = 0
    for n, p in product(elements, repeat=2):
        np = hull["multiplication"][n][p]
        actual = xor_matrices(full[np], mm(transpose(right[n]), full[p]),
                              mm(full[n], left[p]))
        expected = mod2(outer(mv(form, alpha[n]),
                              mv(transpose(form), beta[p])))
        assert actual == expected
        checked += 9
    return {
        "nonzero_corrections": {
            str(a): sum(value << k for k, value in enumerate(correction[a]))
            for a in optional if any(correction[a])
        },
        "scalar_equations_checked": checked,
    }


def decide(hull, mask, cores):
    optional = tuple(bit_indices(mask))
    d1, d2, third_columns = bar_data(hull, optional)
    rank1 = len(column_basis(d1))
    record = {"optional_actors": optional, "invariant_pairs": cores,
              "rank_d1_F2": rank1, "b2_F2": 9 - rank1}
    if rank1 != 8:
        record["decision"] = "second_Betti_number"
        return record
    basis2 = column_basis(d2)
    rank2 = len(basis2)
    b3 = 63 - rank1 - rank2
    record.update(rank_d2_F2=rank2, b3_F2=b3)
    assert b3 >= 0
    if b3:
        for z in kernel_relations(d1):
            rem = reduced(z, basis2)
            if not rem:
                continue
            p = rem.bit_length() - 1
            ell = sum(((reduced(1 << j, basis2) >> p) & 1) << j
                      for j in range(63))
            assert apply_columns(d1, z) == 0
            assert all(dot(ell, col) == 0 for col in d2)
            assert dot(ell, z) == 1
            record.update(decision="third_homology",
                          cycle_hex=hex(z), cocycle_hex=hex(ell),
                          pairing_F2=1)
            return record
        raise AssertionError("Positive third rank without a cycle witness")
    primitive = cup_primitive(hull, optional)
    if primitive is not None:
        record.update(decision="square_primitive_F2", **primitive)
        return record
    rank3 = len(column_basis(third_columns()))
    b4 = 441 - rank2 - rank3
    assert b4 >= 0
    record.update(rank_d3_F2=rank3, b4_F2=b4)
    record["decision"] = "fourth_Betti_number" if b4 != 1 else "unresolved"
    return record


def main():
    hulls = []
    finite = []
    for name, form in FORMS.items():
        hull = construct_hull(name, form)
        candidates, counts = enumerate_candidates(hull)
        hulls.append((hull, candidates))
        finite.append({
            "hull": name, "matrix": form,
            "actors": [[list(TRANS[s]), list(TRANS[t])]
                       for s, t in hull["actors"]],
            "identity_index": hull["identity"],
            "forbidden_actors": sorted(hull["forbidden"]),
            "local_cyclic_records": hull["cyclic_records"],
            "invariant_pair_enumerations": counts,
            "distinct_order24_candidates": len(candidates),
            "candidates": [
                {"optional_actors": list(bit_indices(mask)),
                 "invariant_pairs": cores}
                for mask, cores in sorted(candidates.items())
            ],
        })
    (OUT / "candidates.json").write_text(json.dumps(finite, indent=2) + "\n")
    print(json.dumps({"phase": "candidates_saved",
                      "total_distinct_with_hull":
                      sum(len(c) for _, c in hulls)}), flush=True)

    results = []
    summaries = []
    for hull, candidates in hulls:
        decisions = Counter()
        records = []
        for index, (mask, cores) in enumerate(sorted(candidates.items()), 1):
            record = decide(hull, mask, cores)
            decisions[record["decision"]] += 1
            records.append(record)
            if index % 100 == 0:
                print(json.dumps({"phase": "certification",
                                  "hull": hull["name"], "done": index,
                                  "total": len(candidates),
                                  "decisions": dict(decisions)}), flush=True)
        results.append({"hull": hull["name"], "records": records})
        summaries.append({"hull": hull["name"],
                          "distinct_order24_candidates": len(candidates),
                          "decisions": dict(sorted(decisions.items()))})
        print(json.dumps({"phase": "hull_finished", **summaries[-1]}), flush=True)
    (OUT / "certificates.json").write_text(json.dumps(results, indent=2) + "\n")
    summary = {
        "target": "B790", "coefficient_field": "F2",
        "one_fresh_complete_run": True,
        "hulls": summaries,
        "all_candidates_excluded":
        not any(row["decision"] == "unresolved"
                for part in results for row in part["records"]),
        "elapsed_seconds": time.monotonic() - START,
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2), flush=True)


if __name__ == "__main__":
    main()
