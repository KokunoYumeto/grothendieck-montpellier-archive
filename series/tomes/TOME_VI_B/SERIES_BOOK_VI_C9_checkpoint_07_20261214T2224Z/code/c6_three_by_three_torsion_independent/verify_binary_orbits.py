#!/usr/bin/env python3
"""Standalone exact verification of the six mod-3 form orbits for B633.

No input certificate is read. All 27 transformations, all 40 projective
forms, and all 36 independent relabellings are generated from definitions.
No homology, Smith, or source-side computation is replayed.
"""
import itertools
import json
from pathlib import Path

WORDS = list(itertools.product(range(3), repeat=3))
PERMS = [p for p in WORDS if len(set(p)) == 3]
REPS = [
    (0, 0, 0, 1),
    (0, 0, 1, 2),
    (0, 1, 0, 2),
    (0, 1, 1, 0),
    (0, 1, 1, 1),
    (1, 2, 2, 1),
]
BINARY = {(0, 0, 0, 1), (0, 1, 1, 0), (0, 1, 1, 1)}

def aug(f):
    return [[int(f[j] == i) - int(f[0] == i) for j in (1, 2)]
            for i in (1, 2)]

def mul(a, b):
    return [[sum(a[i][t] * b[t][j] for t in range(2))
             for j in range(2)] for i in range(2)]

def tr(a):
    return [list(row) for row in zip(*a)]

def matrix(v):
    return [list(v[:2]), list(v[2:])]

def flat(a):
    return tuple(x for row in a for x in row)

def normal(v):
    v = tuple(x % 3 for x in v)
    if not any(v):
        return v
    scale = pow(next(x for x in v if x), -1, 3)
    return tuple(scale * x % 3 for x in v)

def orbit(v):
    return sorted({normal(flat(mul(tr(aug(p)), mul(matrix(v), aug(q)))))
                   for p in PERMS for q in PERMS})

def balance(v, sigma, tau):
    left = mul(tr(aug(tau)), matrix(v))
    right = mul(matrix(v), aug(sigma))
    return tuple(left[i][j] - right[i][j] for i in range(2)
                 for j in range(2))

def main():
    forms = {normal(v) for v in itertools.product(range(3), repeat=4)
             if any(v)}
    seen = set()
    orbits = []
    for rep in REPS:
        orb = orbit(rep)
        assert not (seen & set(orb))
        seen.update(orb)
        row = {"representative": rep, "orbit_size": len(orb),
               "projective_forms": orb, "binary_representative": rep in BINARY}
        if rep in BINARY:
            balanced = []
            max_abs_entry = 0
            for i, sigma in enumerate(WORDS):
                for j, tau in enumerate(WORDS):
                    defect = balance(rep, sigma, tau)
                    max_abs_entry = max(max_abs_entry,
                                        *(abs(x) for x in defect))
                    if all(x % 3 == 0 for x in defect):
                        assert all(x == 0 for x in defect)
                        balanced.append((i, j))
            row.update({
                "actor_pairs_checked": len(WORDS) ** 2,
                "maximum_absolute_balance_defect": max_abs_entry,
                "balanced_actor_count": len(balanced),
                "all_mod_three_balanced_actors_balance_integrally": True,
                "balanced_actor_indices": balanced,
            })
        orbits.append(row)
    assert seen == forms
    result = {
        "attribution": "GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_VI_B; SERIES_BOOK_VI_C6",
        "definitions": {
            "transformations": WORDS,
            "augmentation": "A_f(i,j)=[f(j)=i]-[f(0)=i], i,j=1,2",
            "balanced": "A_tau^t L = L A_sigma",
            "projective_normalization": "Reduce mod 3 and scale the first nonzero entry to 1",
            "relabelling": "L -> A_p^t L A_q for independent permutations p,q",
        },
        "all_projective_forms": len(forms),
        "disjoint_orbit_count": len(orbits),
        "covered_projective_forms": len(seen),
        "orbits": orbits,
        "success": True,
    }
    out = Path(__file__).with_name("binary_orbit_certificate.json")
    out.write_text(json.dumps(result, indent=2))
    print("All 40 projective forms covered by six disjoint orbits.")
    print("Orbit sizes:", [x["orbit_size"] for x in orbits])
    print("Binary hull counts:", [x["balanced_actor_count"] for x in orbits
                                  if x["binary_representative"]])
    print("All three binary lifting checks passed on all 729 actor pairs.")
    print("Saved", out.name)

if __name__ == "__main__":
    main()
