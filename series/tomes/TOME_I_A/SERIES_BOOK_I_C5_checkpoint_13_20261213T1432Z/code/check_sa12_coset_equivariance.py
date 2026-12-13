#!/usr/bin/env python3
"""Finite controls for the equivariant coset argument, from group tables.

This checks a decisive distinction in small groups. It is not a formal proof
of a geometric theorem or of the profinite compactness argument.
"""
from pathlib import Path
import datetime, hashlib, itertools, json

ROOT = Path(__file__).resolve().parents[1]

def closure(gens, table, identity):
    out = set(gens) | {identity}
    while True:
        expanded = out | {table[x][y] for x in out for y in out}
        if expanded == out:
            return frozenset(out)
        out = expanded

def all_subgroups(table, identity):
    found = {frozenset({identity})}
    pending = list(found)
    while pending:
        h = pending.pop()
        for g in range(len(table)):
            k = closure(h | {g}, table, identity)
            if k not in found:
                found.add(k); pending.append(k)
    return sorted(found, key=lambda h: (len(h), sorted(h)))

def coset_action(h, table):
    cosets = sorted({frozenset(table[x][g] for x in h)
                     for g in range(len(table))}, key=lambda c: sorted(c))
    number = {c: i for i, c in enumerate(cosets)}
    action = [[number[frozenset(table[x][g] for x in c)]
               for g in range(len(table))] for c in cosets]
    return cosets, action

def equivariant_bijection(h, k, table):
    hc, ha = coset_action(h, table)
    kc, ka = coset_action(k, table)
    if len(hc) != len(kc):
        return None
    for perm in itertools.permutations(range(len(kc))):
        if all(perm[ha[i][g]] == ka[perm[i]][g]
               for i in range(len(hc)) for g in range(len(table))):
            return list(perm)
    return None

def conjugators(h, k, table, identity):
    inv = [next(j for j in range(len(table))
                if table[i][j] == table[j][i] == identity)
           for i in range(len(table))]
    return [g for g in range(len(table))
            if {table[table[inv[g]][x]][g] for x in h} == set(k)]

def check_group(name, table, identity):
    subgroups = all_subgroups(table, identity)
    mismatches = []
    pair_count = 0
    for h in subgroups:
        for k in subgroups:
            pair_count += 1
            eq = equivariant_bijection(h, k, table) is not None
            conj = bool(conjugators(h, k, table, identity))
            if eq != conj:
                mismatches.append([sorted(h), sorted(k), eq, conj])
    assert not mismatches
    return {'group': name, 'order': len(table),
            'subgroups': [sorted(h) for h in subgroups],
            'ordered_subgroup_pairs_checked': pair_count,
            'mismatches': mismatches}, subgroups

perms = list(itertools.permutations(range(3)))
index = {p: i for i, p in enumerate(perms)}
s3 = [[index[tuple(p[q[j]] for j in range(3))] for q in perms]
      for p in perms]
v4 = [[a ^ b for b in range(4)] for a in range(4)]
s3_result, s3_subgroups = check_group('S_3', s3, index[(0, 1, 2)])
v4_result, v4_subgroups = check_group('C_2 x C_2', v4, 0)

positive = [h for h in s3_subgroups if len(h) == 2][:2]
negative = [h for h in v4_subgroups if len(h) == 2][:2]
positive_map = equivariant_bijection(*positive, s3)
negative_map = equivariant_bijection(*negative, v4)
assert positive[0] != positive[1] and positive_map is not None
assert len(coset_action(negative[0], v4)[0]) == len(coset_action(negative[1], v4)[0]) == 2
assert negative_map is None

result = {
    'recorded_at': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'who': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root',
    'method': 'Enumerate subgroup closures, right coset actions and all bijections directly from multiplication tables; compare independently computed conjugates.',
    'groups': [s3_result, v4_result],
    'positive_control': {'group': 'S_3', 'subgroups': [sorted(h) for h in positive],
                         'equivariant_bijection': positive_map},
    'negative_control': {'group': 'C_2 x C_2', 'subgroups': [sorted(h) for h in negative],
                         'equal_coset_counts': 2, 'equivariant_bijection': negative_map,
                         'cardinality_only_implication': 'fails as required'},
    'scope': 'Finite diagnostic only; no geometric or profinite formal certificate.',
    'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
}
out = ROOT / 'records/SA12_COSET_EQUIVARIANCE_CONTROL.json'
assert not out.exists()
out.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'pairs': sum(r['ordered_subgroup_pairs_checked'] for r in result['groups']),
                  'mismatches': 0, 'negative_control': 'cardinality-only implication fails',
                  'receipt_sha256': hashlib.sha256(out.read_bytes()).hexdigest()}))
