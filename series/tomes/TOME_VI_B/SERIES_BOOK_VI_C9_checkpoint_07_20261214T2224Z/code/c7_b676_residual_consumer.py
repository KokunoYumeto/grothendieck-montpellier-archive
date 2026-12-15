#!/usr/bin/env python3
"""Read-only independent consumer of the fresh B676 residual certificates.

Reconstructs the literal transformations, source/compression products,
bar boundaries and every asserted binary matrix identity.  It imports no
producer code and never rewrites producer outputs.  A deliberately altered
copy of each kind of cup certificate must fail with an explicit residual.
"""
import copy
import hashlib
import itertools
import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "code/c7_b676_four_rows_pair_image"
OUT = ROOT / "work_notes/c7_b676_residual_consumer_report.json"


def read(name):
    return json.loads((SRC / name).read_text())


def compose(f, g):
    return tuple(f[x] for x in g)


def delta(f):
    return [int(f[0] == i) for i in range(1, len(f))]


def linear(f):
    return [[int(f[j] == i) ^ int(f[0] == i)
             for j in range(1, len(f))] for i in range(1, len(f))]


def zero(r, c):
    return [[0] * c for _ in range(r)]


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b))) % 2
             for j in range(len(b[0]))] for i in range(len(a))]


def transpose(a):
    return [list(x) for x in zip(*a)]


def matrix_rank(columns, nrows):
    """Row elimination, independently of the producers' column pivot method."""
    rows = [sum(((c >> i) & 1) << j for j, c in enumerate(columns))
            for i in range(nrows)]
    rank = 0
    for j in range(len(columns)):
        candidate = next((i for i in range(rank, nrows)
                          if (rows[i] >> j) & 1), None)
        if candidate is None:
            continue
        rows[rank], rows[candidate] = rows[candidate], rows[rank]
        for i in range(nrows):
            if i != rank and ((rows[i] >> j) & 1):
                rows[i] ^= rows[rank]
        rank += 1
        if rank == nrows:
            break
    return rank


allrows = list(itertools.product(range(4), repeat=4))
h = [f for f in allrows if all(f[i] // 2 == i // 2 for i in range(4))]
h.remove((0, 1, 2, 3))
h.insert(0, (0, 1, 2, 3))
flat = [f for f in allrows if len(set(f)) > 1 and len({v // 2 for v in f}) == 1]
actors = [(f, (0, 1)) for f in h]
actors += [(f, (j, j)) for f in flat for j in (0, 1)]
actors += [((i,) * 4, (j,) * 2) for i in range(4) for j in range(2)]
assert len(actors) == 80
lookup = {v: i for i, v in enumerate(actors)}
product = [[lookup[(compose(f, g), compose(v, u))]
            for g, v in actors] for f, u in actors]
stored = read("actors.json")
assert stored["outside_count"] == 72
assert stored["actors"] == [[list(f), list(g)] for f, g in actors]
assert stored["product"] == product
for permutation in stored["symmetries"]:
    assert sorted(permutation) == list(range(80))
    assert permutation[0] == 0
    for a in range(80):
        for b in range(80):
            assert permutation[product[a][b]] == product[permutation[a]][permutation[b]]

rowmat = [linear(f) for f, _ in actors]
shift = [delta(f) for f, _ in actors]
column0 = [g[0] for _, g in actors]
lam = [0, 1, 1]
pair_equations = 0


def check_pair_certificate(record):
    full = record["outside"] + list(range(72, 80))
    assert 0 in full and len(full) == len(set(full))
    assert set(record["X"]).issubset({str(a) for a in full if 0 < a < 72})
    matrices = {}
    for a in full:
        x = record["X"].get(str(a), [0] * 9)
        assert len(x) == 9 and set(x).issubset({0, 1})
        matrices[a] = [[x[3*i+j] ^ (column0[a] * shift[a][i] * lam[j])
                        for j in range(3)] for i in range(3)]
    for a in full:
        for b in full:
            z = product[a][b]
            assert z in full
            left = matmul(matrices[a], rowmat[b])
            right = matmul(rowmat[a], matrices[b])
            for i in range(3):
                for j in range(3):
                    lhs = matrices[z][i][j] ^ left[i][j] ^ right[i][j]
                    rhs = column0[b] * shift[a][i] * lam[j]
                    if lhs != rhs:
                        return {"actor_a": a, "actor_b": b, "product": z,
                                "row": i, "column": j, "lhs": lhs,
                                "rhs": rhs, "residual": lhs ^ rhs}
    return None


candidates = read("candidates.json")
certificates = read("certificates.json")
failures = read("ansatz_failures.json")
assert len(candidates) == 345 and len(certificates) == 343 and len(failures) == 2
assert len({tuple(x) for x in candidates}) == len(candidates)
assert {tuple(x) for x in candidates} == ({tuple(x["outside"]) for x in certificates}
                                        | {tuple(x) for x in failures})
for rec in certificates:
    assert check_pair_certificate(rec) is None
    pair_equations += 9 * (len(rec["outside"]) + 8) ** 2
negative_pair = copy.deepcopy(certificates[0])
changed_actor = negative_pair["outside"][1]
negative_pair["X"].setdefault(str(changed_actor), [0] * 9)[0] ^= 1
pair_rejection = check_pair_certificate(negative_pair)
assert pair_rejection is not None


def make_compression(record):
    source = record["source_outside"]
    action = {a: tuple(f) for a, f in zip(source, record["outside_actions"])}
    assert len(source) == 7 and len(action) == 7
    for a in range(72, 80):
        action[a] = (actors[a][1][0],) * 5
    labels = source + list(range(72, 80))
    assert action[0] == tuple(range(5))
    for a in labels:
        for b in labels:
            assert compose(action[b], action[a]) == action[product[a][b]]
    positions = {a: i for i, a in enumerate(source)}
    rows = [actors[a][0] for a in source] + [(i,) * 4 for i in range(4) for s in range(5)]
    cols = [action[a] for a in source] + [(s,) * 5 for i in range(4) for s in range(5)]
    def band(i, s):
        return 7 + 5*i + s
    table = []
    for a in range(27):
        line = []
        for b in range(27):
            if a < 7 and b < 7:
                z = product[source[a]][source[b]]
                value = positions[z] if z in positions else band(actors[z][0][0], actors[z][1][0])
            elif a < 7:
                i, s = divmod(b - 7, 5)
                value = band(rows[a][i], s)
            elif b < 7:
                i, s = divmod(a - 7, 5)
                value = band(i, cols[b][s])
            else:
                value = band((a - 7)//5, (b - 7) % 5)
            line.append(value)
        table.append(line)
    for a in range(27):
        for b in range(27):
            z = table[a][b]
            assert rows[z] == compose(rows[a], rows[b])
            assert cols[z] == compose(cols[b], cols[a])
            for c in range(27):
                assert table[z][c] == table[a][table[b][c]]
    return rows, cols, table


def bar_ranks(rows, cols, table):
    left = [linear(f) for f in rows]
    right = [linear(f) for f in cols]
    def c0(i, j):
        return 3*i+j
    def c1(i, a, j):
        return 18*i+3*(a-1)+j
    d1 = []
    for i, a, j in itertools.product(range(4), range(1, 7), range(3)):
        boundary = 0
        for k in range(4):
            boundary ^= right[a][k][i] << c0(k, j)
        for k in range(3):
            boundary ^= left[a][k][j] << c0(i, k)
        d1.append(boundary)
    d2 = []
    for i, a, b, j in itertools.product(range(4), range(1, 7), range(1, 7), range(3)):
        boundary = 0
        for k in range(4):
            boundary ^= right[a][k][i] << c1(k, b, j)
        z = table[a][b]
        if 0 < z < 7:
            boundary ^= 1 << c1(i, z, j)
        for k in range(3):
            boundary ^= left[b][k][j] << c1(i, a, k)
        composition = 0
        for k in range(72):
            if (boundary >> k) & 1:
                composition ^= d1[k]
        assert composition == 0
        d2.append(boundary)
    return matrix_rank(d1, 12), matrix_rank(d2, 72), left, right


def check_five_cup(record, rows, cols, table, left, right):
    l = record["balanced_generator"]
    assert len(l) == 4 and all(len(row) == 3 for row in l)
    assert any(v for row in l for v in row)
    assert all(v in (0, 1) for row in l for v in row)
    for a in range(27):
        assert matmul(transpose(right[a]), l) == matmul(l, left[a])
    alpha, beta = [delta(f) for f in rows], [delta(f) for f in cols]
    matrices = []
    for a in range(27):
        x = record["X"].get(str(a), [0]*12)
        assert len(x) == 12 and set(x).issubset({0, 1})
        la = [sum(l[i][k]*alpha[a][k] for k in range(3)) % 2 for i in range(4)]
        bl = [sum(beta[a][k]*l[k][j] for k in range(4)) % 2 for j in range(3)]
        matrices.append([[x[3*i+j] ^ (la[i]*bl[j]) for j in range(3)] for i in range(4)])
    assert set(record["X"]).issubset({str(a) for a in range(1, 7)})
    for a in range(27):
        for b in range(27):
            z = table[a][b]
            first = matmul(transpose(right[a]), matrices[b])
            last = matmul(matrices[a], left[b])
            for i in range(4):
                for j in range(3):
                    lhs = matrices[z][i][j] ^ first[i][j] ^ last[i][j]
                    rhs = ((sum(l[i][k]*alpha[a][k] for k in range(3)) % 2)
                           * (sum(beta[b][k]*l[k][j] for k in range(4)) % 2))
                    if lhs != rhs:
                        return {"actor_a": a, "actor_b": b, "product": z,
                                "row": i, "column": j, "lhs": lhs,
                                "rhs": rhs, "residual": lhs ^ rhs}
    return None


five = read("five_state_certificates.json")
assert len(five) == 52 and read("five_state_unresolved.json") == []
counts = {"b2": 0, "b3": 0, "cup": 0}
five_equations = 0
rank_records = []
five_negative = None
for rec in five:
    assert rec["source_outside"] == failures[rec["case"]]
    rows, cols, table = make_compression(rec)
    r1, r2, left, right = bar_ranks(rows, cols, table)
    assert (r1, r2) == (rec["rank_d1"], rec["rank_d2"])
    b2, b3 = 12-r1, 72-r1-r2
    assert (b2, b3) == (rec["b2"], rec["b3"])
    counts[rec["exclusion"]] += 1
    if rec["exclusion"] == "b2":
        assert b2 != 1
    elif rec["exclusion"] == "b3":
        assert b2 == 1 and b3 > 0
    else:
        assert b2 == 1 and b3 == 0
        assert check_five_cup(rec, rows, cols, table, left, right) is None
        five_equations += 27*27*12
        if five_negative is None:
            changed = copy.deepcopy(rec)
            changed["X"].setdefault("1", [0]*12)[0] ^= 1
            residual = check_five_cup(changed, rows, cols, table, left, right)
            assert residual is not None
            five_negative = {"case": rec["case"], "action_number": rec["action_number"],
                             "altered_actor": 1, "altered_entry": [0, 0], "rejection": residual}
    rank_records.append({"case": rec["case"], "action_number": rec["action_number"],
                         "rank_d1": r1, "rank_d2": r2, "b2": b2, "b3": b3,
                         "exclusion": rec["exclusion"]})
assert counts == {"b2": 24, "b3": 16, "cup": 12}
report = {
    "scope": "Independent read-only literal-definition and certificate consumer; producer coverage is reviewed separately in prose.",
    "utc_completed": datetime.now(timezone.utc).isoformat(),
    "producer_files_unchanged": True,
    "inputs": {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
               for p in sorted(SRC.glob("*.json"))},
    "consumer_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "actors": 80, "literal_products_verified": 6400, "symmetry_product_checks": 16*80*80,
    "pair_certificates": 343, "pair_matrix_scalar_equations": pair_equations,
    "pair_negative_control": {"outside": negative_pair["outside"],
                              "altered_actor": changed_actor, "altered_entry": [0, 0],
                              "rejection": pair_rejection},
    "five_state_actions": 52, "bar_chain_compositions_verified": 52*432,
    "compression_associativity_checks": 52*27**3,
    "five_state_exclusions": counts, "five_cup_scalar_equations": five_equations,
    "five_negative_control": five_negative,
    "exact_rank_records": rank_records, "result": "pass"
}
OUT.write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps({k: v for k, v in report.items()
                  if k not in ("inputs", "exact_rank_records")}, indent=2))
