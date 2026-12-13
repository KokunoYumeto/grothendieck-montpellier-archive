"""Finite, definition-based tests of the append-vertex bar contraction.

No general theorem is inferred from these tests.  Objects and morphisms are
actual simplices and order-preserving maps, not matrices supplied by a proof.
The coefficient functor sends every vertex to Z and j<=k to 2**(k-j).
"""
from collections import Counter
from itertools import combinations_with_replacement
from datetime import datetime, timezone
from pathlib import Path
import hashlib
import json


def add(out, key, value):
    out[key] += value
    if not out[key]:
        del out[key]


def linear(operation, vector, *args):
    result = Counter()
    for key, coefficient in vector.items():
        for target, multiplier in operation(key, *args).items():
            add(result, target, coefficient * multiplier)
    return result


def boundary(key, n, augmented=True):
    objects, arrows = key
    r = len(arrows)
    if not objects:
        return Counter()
    if r == 0:
        return Counter({((), ()): 2 ** (n - objects[0][0])}) if augmented else Counter()
    out = Counter()
    add(out, (objects[1:], arrows[1:]), 2 ** (objects[1][0] - objects[0][0]))
    for a in range(1, r):
        composite = tuple(arrows[a - 1][x] for x in arrows[a])
        target = (objects[:a] + objects[a + 1:], arrows[:a - 1] + (composite,) + arrows[a + 1:])
        add(out, target, (-1) ** a)
    add(out, (objects[:-1], arrows[:-1]), (-1) ** r)
    return out


def endofunctor(key, n):
    objects, arrows = key
    new_objects = tuple(a + (n,) for a in objects)
    new_arrows = tuple(g + (len(objects[i]),) for i, g in enumerate(arrows))
    return (new_objects, new_arrows)


def prisms(key, n):
    objects, arrows = key
    eo, ea = endofunctor(key, n)
    r = len(arrows)
    u, v = Counter(), Counter()
    vertex = (n,)
    for k in range(r + 1):
        uk = (eo[:k + 1] + objects[k:], ea[:k] + (tuple(range(len(objects[k]))),) + arrows[k:])
        vk = (eo[:k + 1] + (vertex,) * (r - k + 1), ea[:k] + ((len(objects[k]),),) + ((0,),) * (r - k))
        add(u, uk, (-1) ** k)
        add(v, vk, (-1) ** k)
    return u, v


def homotopy(key, n, corrected=True):
    objects, arrows = key
    if not objects:
        return Counter({(((n,),), ()): 1})
    u, v = prisms(key, n)
    out = u.copy()
    for k, z in v.items():
        add(out, k, -z)
    r = len(arrows)
    if corrected:
        add(out, (((n,),) * (r + 2), ((0,),) * (r + 1)), (-1) ** (r + 1) * 2 ** (n - objects[0][0]))
    return out


def chains(n, max_dimension, degree):
    objects = [a for size in range(1, max_dimension + 2) for a in combinations_with_replacement(range(n + 1), size)]
    def extend(objs, arrows, remaining):
        if remaining == 0:
            yield (objs, arrows)
            return
        source = objs[-1]
        for size in range(1, max_dimension + 2):
            for gamma in combinations_with_replacement(range(len(source)), size):
                target = tuple(source[x] for x in gamma)
                yield from extend(objs + (target,), arrows + (gamma,), remaining - 1)
    for a in objects:
        yield from extend((a,), (), degree)


def check_identity(key, n, corrected=True):
    value = linear(boundary, homotopy(key, n, corrected), n)
    hd = linear(lambda k, level: homotopy(k, level, corrected), boundary(key, n), n)
    for k, z in hd.items():
        add(value, k, z)
    return value == Counter({key: 1})


def main():
    started = datetime.now(timezone.utc).isoformat()
    scopes, total = [], 0
    for n in range(3):
        for degree in range(4):
            count = 0
            # Includes degenerate simplices and identity arrows in every degree.
            for key in chains(n, 2, degree):
                assert check_identity(key, n), (n, degree, key)
                count += 1
            total += count
            scopes.append({"n": n, "maximum_domain_dimension": 2, "chain_degree": degree, "generators": count, "failures": 0})
    bad_key = (((0,), (0,)), ((0,),))
    assert not check_identity(bad_key, 0, corrected=False)
    result = {
        "started_at_utc": started,
        "completed_at_utc": datetime.now(timezone.utc).isoformat(),
        "who": "TOME_I_A /root/integrate_tome_a",
        "coefficient_functor": "F(j)=Z; F(j<=k) is multiplication by2^(k-j)",
        "scope": scopes,
        "total_tested_generators": total,
        "corrected_contraction_failures": 0,
        "uncorrected_degree_one_constant_bar_negative_control": "rejected as required",
        "limits": "Finite sign and coefficient-map control only; the written all-degree cancellation proof supplies the general result. No statement-only or independent-main credit.",
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    destination = Path(__file__).resolve().parents[1] / "records/C2_INTEGRATION/APPEND_PRISM_DISTINCT_CONTROLS.json"
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
