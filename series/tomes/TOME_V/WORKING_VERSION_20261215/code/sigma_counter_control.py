#!/usr/bin/env python3
"""Definition-derived finite control for SA21-B-Sigma-counter.
Written after the full manual proof and before opening the supplied
finite_axioms.py implementation. The seven source families and expected
claims are exposed statement data; no witness-discovery claim is made.
"""
from datetime import datetime, timezone
from itertools import combinations
from pathlib import Path
import hashlib
import json

START = datetime.now(timezone.utc).isoformat()
NAMES = ("a", "b", "c", "p", "k", "x", "xp")
POINTS = ("a", "b", "c", "p")
POINT_BIT = dict(zip(POINTS, (1, 2, 4, 8)))
DATA = {"a": frozenset((1,)), "b": frozenset((2,)),
        "c": frozenset((4,)), "p": frozenset((8,)),
        "k": frozenset((1, 2, 7)),
        "x": frozenset((1, 2, 7, 15)),
        "xp": frozenset((1, 2, 11))}

def bor(values):
    out = 0
    for value in values:
        out |= value
    return out

def contained(a, b):
    return a & b == a

def residual(family, member):
    return member & ~bor(t for t in family if t != member and contained(t, member))

def admissible(family):
    if any(not residual(family, t) for t in family):
        return False
    for bit in POINT_BIT.values():
        if bor(family) & bit:
            containing = [t for t in family if t & bit]
            least = [t for t in containing if all(contained(t, u) for u in containing)]
            if len(least) != 1:
                return False
    return True

def closed_subfamily(small, large):
    return small <= large and all(
        b in small for a in small for b in large if contained(b, a))

def native_refines(small, large):
    carrier = {}
    for a in small:
        choices = [b for b in large if contained(residual(small, a), residual(large, b))]
        if len(choices) != 1:
            return False
        carrier[a] = choices[0]
    return all(contained(carrier[a], carrier[b]) for a in small for b in small
               if contained(a, b))

def native_compatible(left, right):
    union = left | right
    return (admissible(union) and closed_subfamily(left, union)
            and closed_subfamily(right, union))

def powerset(items):
    items = tuple(items)
    for size in range(len(items) + 1):
        for part in combinations(items, size):
            yield frozenset(part)

assert all(admissible(DATA[z]) for z in NAMES)
INC = {(u, v) for u in NAMES for v in NAMES if closed_subfamily(DATA[u], DATA[v])}
REF = {(u, v) for u in NAMES for v in NAMES if native_refines(DATA[u], DATA[v])}
PAST = {v: frozenset(u for u in NAMES if (u, v) in INC) for v in NAMES}

def in_sigma(deployment):
    return not deployment or any(all((u, v) in INC for u in deployment) for v in deployment)

NATIVE_COMP = {(u, v) for u in NAMES for v in NAMES
               if native_compatible(DATA[u], DATA[v])}
COMP = {(u, v) for u, v in NATIVE_COMP if in_sigma(PAST[u] & PAST[v])}
FIGURES = tuple(f for f in powerset(NAMES)
                if all(PAST[z] <= f for z in f)
                and all((u, v) in COMP for u in f for v in f))
FIGSET = frozenset(FIGURES)
ZERO = frozenset()
assert len(FIGURES) == 21
assert all(PAST[z] in FIGSET for z in NAMES)
RAW = {f: frozenset().union(*(DATA[z] for z in f)) for f in FIGURES}
assert all(admissible(RAW[f]) for f in FIGURES)
assert len(set(RAW.values())) == 21
FREF = {(f, g): native_refines(RAW[f], RAW[g]) for f in FIGURES for g in FIGURES}
FCOMP = {(f, g): any(f <= h and g <= h for h in FIGURES) for f in FIGURES for g in FIGURES}
DISJ = {(f, g): FCOMP[f, g] and not f & g for f in FIGURES for g in FIGURES}
SUPPORT = {f: bor(RAW[f]) for f in FIGURES}

def rest(f, g):
    return frozenset(z for z in f if FREF[PAST[z], g])

# Full refinement order and the elementary detection formula.
assert all(FREF[f, f] for f in FIGURES)
assert all(not (FREF[f, g] and FREF[g, f]) or f == g for f in FIGURES for g in FIGURES)
assert all(not (FREF[f, g] and FREF[g, h]) or FREF[f, h]
           for f in FIGURES for g in FIGURES for h in FIGURES)
assert all(FREF[f, g] == all(any((u, v) in REF for v in g) for u in f)
           for f in FIGURES for g in FIGURES)
assert all(not (FCOMP[f, g] and FREF[f, g]) or f <= g for f in FIGURES for g in FIGURES)
assert all(FCOMP[f, g] == all((u, v) in COMP for u in f for v in g)
           for f in FIGURES for g in FIGURES)
assert all(FCOMP[f, g] == (f | g in FIGSET) for f in FIGURES for g in FIGURES)

# All elementary carriers in all figures, and the internal relation.
CARRIERS = {}
for u in NAMES:
    for f in FIGURES:
        if FREF[PAST[u], f]:
            choices = [v for v in f if (u, v) in REF]
            least = [v for v in choices if all((v, w) in INC for w in choices)]
            assert len(least) == 1, (u, f, choices)
            CARRIERS[u, f] = least[0]
RHO = {(u, v) for u, v in REF if CARRIERS[u, PAST[v]] == v}
assert all(not ((u, v) in RHO and (v, w) in RHO) or (u, w) in RHO
           for u in NAMES for v in NAMES for w in NAMES)
EXPECTED_PAST = {"a": {"a"}, "b": {"b"}, "c": {"c"}, "p": {"p"},
                 "k": {"a", "b", "k"}, "x": {"a", "b", "k", "x"},
                 "xp": {"a", "b", "xp"}}
EXPECTED_REF = {"a": {"a"}, "b": {"b"}, "c": {"c"}, "p": {"p"},
                "k": {"a", "b", "c", "k"}, "x": set(NAMES),
                "xp": {"a", "b", "p", "xp"}}
EXPECTED_RHO = {"a": {"a"}, "b": {"b"}, "c": {"c"}, "p": {"p"},
                "k": {"c", "k"}, "x": {"p", "x", "xp"}, "xp": {"p", "xp"}}
assert all(PAST[z] == EXPECTED_PAST[z] for z in NAMES)
assert all({u for u in NAMES if (u, z) in REF} == EXPECTED_REF[z] for z in NAMES)
assert all({u for u in NAMES if (u, z) in RHO} == EXPECTED_RHO[z] for z in NAMES)
EXPECTED_BAD = {frozenset(pair) for pair in [("c", "k"), ("c", "x"),
                ("p", "x"), ("p", "xp"), ("k", "xp"), ("x", "xp")]}
assert {frozenset((u, v)) for u, v in combinations(NAMES, 2) if (u, v) not in COMP} == EXPECTED_BAD

# Lieux, all ordinary shadows, At8--10, and both directions of At9Sigma.
LIEUX = frozenset(v for v in NAMES if all(u == v for u in NAMES if (u, v) in REF))
assert LIEUX == frozenset(POINTS)
ELL = {f: frozenset(p for p in LIEUX if FREF[PAST[p], f]) for f in FIGURES}
OPEN = {z: frozenset(p for p in LIEUX if (p, z) in RHO) for z in NAMES}
assert all(OPEN[z] for z in NAMES)
assert all(bor(POINT_BIT[p] for p in ELL[f]) == SUPPORT[f] for f in FIGURES)
assert all(DISJ[f, g] == (SUPPORT[f] & SUPPORT[g] == 0) for f in FIGURES for g in FIGURES)
assert all(u == v or (u, v) not in COMP or all(DISJ[PAST[p], PAST[q]] for p in OPEN[u] for q in OPEN[v])
           for u in NAMES for v in NAMES)
for u in NAMES:
    for v in NAMES:
        k = PAST[u] & PAST[v]
        outside_test = all(DISJ[PAST[p], PAST[q]]
                           for p in ELL[PAST[u]] - ELL[k]
                           for q in ELL[PAST[v]] - ELL[k])
        assert ((u, v) in COMP) == (in_sigma(k) and outside_test)

# Every restriction input and every relative D/matching-overlap input.
REFINERS = {f: tuple(p for p in FIGURES if FREF[p, f]) for f in FIGURES}
restriction_inputs = 0
for f in FIGURES:
    for p in REFINERS[f]:
        for h in FIGURES:
            if h <= f:
                r = rest(p, h)
                assert r in FIGSET
                assert SUPPORT[r] == (SUPPORT[p] & SUPPORT[h])
                restriction_inputs += 1
relative_inputs = d_hypotheses = matching_hypotheses = 0
c_failures = []
for f in FIGURES:
    for g in FIGURES:
        if not FCOMP[f, g]:
            continue
        k = f & g
        assert SUPPORT[k] == (SUPPORT[f] & SUPPORT[g])
        for p in REFINERS[f]:
            for q in REFINERS[g]:
                rp, rq = rest(p, k), rest(q, k)
                relative_inputs += 1
                if DISJ[rp, rq]:
                    d_hypotheses += 1
                    assert DISJ[p, q], (f, g, p, q)
                if FCOMP[rp, rq] and not FCOMP[p, q]:
                    c_failures.append((f, g, p, q))
                if rp == rq:
                    matching_hypotheses += 1
                    assert FCOMP[p, q], (f, g, p, q)
                    candidate = p | q
                    assert candidate in FIGSET and FREF[candidate, f | g]
                    assert rest(candidate, f) == p and rest(candidate, g) == q
                    solutions = [s for s in REFINERS[f | g]
                                 if rest(s, f) == p and rest(s, g) == q]
                    assert solutions == [candidate]
assert c_failures
f, g, p, q = PAST["k"], PAST["x"], PAST["k"], PAST["xp"]
assert (f, g, p, q) in c_failures
assert rest(p, f & g) == PAST["k"] and rest(q, f & g) == frozenset(("a", "b"))
assert REFINERS[ZERO] == (ZERO,)
END = datetime.now(timezone.utc).isoformat()
ordered = lambda f: [z for z in NAMES if z in f]
result = {
    "status": "PASS", "started_utc": START, "completed_utc": END,
    "program_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "scope": "Definition-derived seven-family model; all figure carriers, point laws, Sigma pairs, relative D and matching/binary unique-gluing inputs. Arbitrary indexed gluing is proved in the manual proof, not inferred from a finite program.",
    "author_source_program_exposure_before_writing": False,
    "counts": {"elementary_objects": 7, "figures": len(FIGURES),
               "incidence_pairs": len(INC), "elementary_refinement_pairs": len(REF),
               "internal_pairs": len(RHO), "figure_refinement_pairs": sum(FREF.values()),
               "carrier_domains": len(CARRIERS), "restriction_inputs": restriction_inputs,
               "relative_inputs": relative_inputs, "D_hypotheses": d_hypotheses,
               "matching_hypotheses": matching_hypotheses, "C_failures": len(c_failures)},
    "figures": [ordered(f) for f in FIGURES],
    "counterexample": {"F": ordered(f), "G": ordered(g), "P": ordered(p), "Q": ordered(q),
                       "restricted_P": ordered(rest(p, f & g)), "restricted_Q": ordered(rest(q, f & g))}}
out = Path(__file__).with_name("sigma_counter_control_results.json")
out.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, sort_keys=True))
