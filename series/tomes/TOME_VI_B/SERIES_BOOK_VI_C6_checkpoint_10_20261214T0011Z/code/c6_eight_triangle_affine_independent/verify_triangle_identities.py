#!/usr/bin/env python3
"""Independent exact checks for the eight literal triangle families.

Input is definition-only data, copied without alteration.  The program checks
the chosen Peirce basis and exhausts every three-point row realization after
the invariant-root-line normalization proved in the accompanying note.
It performs no old affine search and imports no source outcomes.
"""

from fractions import Fraction as F
from itertools import permutations, product
from pathlib import Path
import json


HERE = Path(__file__).resolve().parent
RECORDS = json.loads((HERE / "definitions.json").read_text())


def vec(*entries):
    return tuple(F(x) for x in entries)


ZERO6 = vec(0, 0, 0, 0, 0, 0)
UNIT6 = vec(1, 0, 0, 0, 0, 0)
Q = tuple(tuple(F(i == j) for j in range(6)) for i in range(6))


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def scale(c, x):
    return tuple(c * a for a in x)


def linear(coefficients, vectors):
    answer = (F(0),) * len(vectors[0])
    for c, v in zip(coefficients, vectors):
        answer = add(answer, scale(c, v))
    return answer


def algebra_product(x, y, table):
    answer = [F(0)] * 6
    for i, xi in enumerate(x):
        for j, yj in enumerate(y):
            k = table[i][j]
            if k >= 0:
                answer[k] += xi * yj
    return tuple(answer)


ARROWS = {
    763: (
        vec(0, 0, 1, -1, -1, 1),
        Q[1],
        vec(0, 0, 1, -1, 0, 0),
    ),
    764: (
        Q[1],
        vec(0, 0, 1, -1, -1, 1),
        vec(0, 0, 1, -1, 0, 0),
    ),
    1261: (
        vec(0, 1, -1, 1, 0, 0),
        vec(0, 0, 0, 0, 1, -1),
        Q[1],
    ),
    1262: (
        vec(0, 0, 0, 0, 1, -1),
        vec(0, 1, -1, 1, 0, 0),
        Q[1],
    ),
    4187: (
        vec(0, 1, -1, 0, 0, 0),
        vec(0, 1, 0, 0, -1, 1),
        Q[1],
    ),
    4188: (
        vec(0, 1, 0, 0, -1, 1),
        vec(0, 1, -1, 0, 0, 0),
        Q[1],
    ),
    4513: (
        Q[2],
        vec(0, 1, 0, 0, -1, 1),
        Q[1],
    ),
    4514: (
        vec(0, 1, 0, 0, -1, 1),
        Q[2],
        Q[1],
    ),
}


def rank(rows):
    a = [list(map(F, row)) for row in rows]
    r = 0
    for col in range(len(a[0]) if a else 0):
        pivot = next((i for i in range(r, len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        c = a[r][col]
        a[r] = [x / c for x in a[r]]
        for i in range(len(a)):
            if i != r and a[i][col]:
                c = a[i][col]
                a[i] = [x - c * y for x, y in zip(a[i], a[r])]
        r += 1
    return r


def rank2(m):
    return rank((m[:2], m[2:]))


def multiply2(a, b):
    return (
        a[0] * b[0] + a[1] * b[2],
        a[0] * b[1] + a[1] * b[3],
        a[2] * b[0] + a[3] * b[2],
        a[2] * b[1] + a[3] * b[3],
    )


def augmentation(f):
    return (
        F(f[1] == 1) - F(f[0] == 1),
        F(f[2] == 1) - F(f[0] == 1),
        F(f[1] == 2) - F(f[0] == 2),
        F(f[2] == 2) - F(f[0] == 2),
    )


def compose(f, g):
    return tuple(f[g[i]] for i in range(3))


def conjugate(f, p):
    inverse = tuple(p.index(i) for i in range(3))
    return tuple(p[f[inverse[i]]] for i in range(3))


PERMS = tuple(permutations(range(3)))
TRANSFORMS = tuple(product(range(3), repeat=3))
IDENTITY = (0, 1, 2)
ZERO2 = (F(0),) * 4
IDENTITY2 = (F(1), F(0), F(0), F(1))


def common_orbit_key(rows):
    return min(tuple(conjugate(f, p) for f in rows) for p in PERMS)


def assert_triangle(record):
    table = record["contracted_table"]
    old_es = [tuple(map(F, row)) for row in record["primitive_idempotents"]]
    es = [old_es[i] for i in record["intrinsic_triangle_vertices"]]
    arrows = ARROWS[record["source_index"]]
    assert linear((1, 1, 1), es) == UNIT6
    assert rank(es + list(arrows)) == 6
    for i in range(3):
        for j in range(3):
            assert algebra_product(es[i], es[j], table) == (
                es[i] if i == j else ZERO6
            )
    for arrow, (left, right) in zip(arrows, ((0, 1), (1, 2), (0, 2))):
        for i in range(3):
            assert algebra_product(es[i], arrow, table) == (
                arrow if i == left else ZERO6
            )
            assert algebra_product(arrow, es[i], table) == (
                arrow if i == right else ZERO6
            )
        for other in arrows:
            assert algebra_product(arrow, other, table) == ZERO6
    ideal = tuple(map(F, record["ideal_vector"]))
    assert ideal == arrows["ab".index(record["quotient_arrow"])]
    supplied = tuple(tuple(map(F, row)) for row in record["row_matrices"])
    for i in range(6):
        for j in range(6):
            k = table[i][j]
            assert multiply2(supplied[i], supplied[j]) == (
                supplied[k] if k >= 0 else ZERO2
            )
    assert linear(es[1], supplied) == ZERO2
    assert rank2(linear(es[0], supplied)) == 1
    assert rank2(linear(es[2], supplied)) == 1
    assert linear(arrows[0], supplied) == ZERO2
    assert linear(arrows[1], supplied) == ZERO2
    assert rank2(linear(arrows[2], supplied)) == 1
    return es, arrows, supplied


def row_realizations(record, es, arrows, supplied):
    # Normalize the unique invariant line to Q(e_1-e_0).
    # Similarity preserves its character, the quotient character, and rank.
    domains = [(IDENTITY,)]
    for m in supplied[1:]:
        domains.append(tuple(
            f for f in TRANSFORMS
            if (r := augmentation(f))[2] == 0
            and r[0] == m[0] and r[3] == m[3]
            and rank2(r) == rank2(m)
        ))
    raw_bound = 1
    for domain in domains:
        raw_bound *= len(domain)
    table = record["contracted_table"]
    accepted = []
    for rows in product(*domains):
        valid = True
        for i in range(6):
            for j in range(6):
                result = compose(rows[i], rows[j])
                k = table[i][j]
                if (k >= 0 and result != rows[k]) or (
                    k < 0 and len(set(result)) != 1
                ):
                    valid = False
                    break
            if not valid:
                break
        if not valid:
            continue
        matrices = tuple(augmentation(f) for f in rows)
        # These checks are a complete isotype test for the thin c-module.
        if linear(es[1], matrices) != ZERO2:
            continue
        if any(rank2(linear(es[i], matrices)) != 1 for i in (0, 2)):
            continue
        if any(linear(arrows[i], matrices) != ZERO2 for i in (0, 1)):
            continue
        if rank2(linear(arrows[2], matrices)) != 1:
            continue
        accepted.append(rows)
    orbits = {}
    for rows in accepted:
        orbits.setdefault(common_orbit_key(rows), []).append(rows)
    return domains, raw_bound, accepted, orbits


def zero_product_terms(a, b, table, rows):
    terms = []
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            if ai and bj and table[i][j] < 0:
                result = compose(rows[i], rows[j])
                assert len(set(result)) == 1
                terms.append({
                    "i": i, "j": j, "coefficient": str(ai * bj),
                    "row": result[0],
                })
    return terms


def alpha_at(a, rows, origin):
    return tuple(sum(
        ai * (F(rows[i][origin] == k) - F(origin == k))
        for i, ai in enumerate(a)
    ) for k in range(3))


def main():
    output = {
        "attribution": "GPT-6 Astra (OpenAI), ChatGPT Pro mode",
        "tome": "TOME_VI_B",
        "input_scope": "eight definition-only records; no source proof or outcomes",
        "arithmetic": "exact rational arithmetic",
        "families": [],
    }
    total_bound = 0
    total_accepted = 0
    for record in RECORDS:
        sid = record["source_index"]
        es, arrows, supplied = assert_triangle(record)
        domains, bound, accepted, orbits = row_realizations(
            record, es, arrows, supplied
        )
        assert accepted
        total_bound += bound
        total_accepted += len(accepted)
        a, b, c = arrows
        certificates = []
        for key, rows_in_orbit in sorted(orbits.items()):
            # Use a representative with the invariant root line normalized.
            rows = min(rows_in_orbit)
            terms = zero_product_terms(a, b, record["contracted_table"], rows)
            origins = [
                i for i in range(3)
                if alpha_at(a, rows, i) == (F(0),) * 3
                and all(term["row"] == i for term in terms)
            ]
            if sid != 4514:
                assert origins
            else:
                # The note supplies the column retraction lemma for this case.
                assert any(alpha_at(a, rows, i) == (F(0),) * 3 for i in range(3))
            certificates.append({
                "rows": [list(row) for row in rows],
                "zero_product_terms": terms,
                "origins_killing_every_row_term": origins,
            })
        output["families"].append({
            "source_index": sid,
            "census_index": record["census_index"],
            "opposite": record["opposite"],
            "triangle_basis_verified": True,
            "a": list(map(str, a)), "b": list(map(str, b)),
            "c": list(map(str, c)),
            "domain_sizes": list(map(len, domains)),
            "root_normalized_candidate_bound": bound,
            "root_normalized_realizations": len(accepted),
            "simultaneous_S3_orbits": len(orbits),
            "row_cup_certificates": certificates,
            "column_lemma_needed": sid == 4514,
        })
    output["total_candidate_bound"] = total_bound
    output["total_root_normalized_realizations"] = total_accepted
    output["total_simultaneous_S3_orbits"] = sum(
        f["simultaneous_S3_orbits"] for f in output["families"]
    )
    (HERE / "verification.json").write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({
        "candidate_bound": total_bound,
        "root_normalized_realizations": total_accepted,
        "orbits": output["total_simultaneous_S3_orbits"],
        "families": [
            [f["source_index"], f["root_normalized_candidate_bound"],
             f["root_normalized_realizations"], f["simultaneous_S3_orbits"]]
            for f in output["families"]
        ],
    }, indent=2))


if __name__ == "__main__":
    main()
