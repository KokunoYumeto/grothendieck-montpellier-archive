#!/usr/bin/env python3
"""Recover original B-00572 case numbers, without any homology calculation.

The source producer used at most SEVEN optional actors (order at most 24),
although the later surviving TSV has only the order-at-most-22 candidates.
Its case numbers are the zero-based positions of lexicographically least
representatives under row/column permutations and opposition.  The 332-row
TSV therefore cannot itself supply the old case numbers.

Only definitions, already checked forbidden actors, and exact rational
balancing ranks are used here.  The neutral H1--H8 tables are compared
entry by entry with the corresponding restrictions of the original hulls.
This is a source-exposed reconstruction of source identity, not a second
independent homology proof.  The output records exact original paths and
the portions read.  No original program is executed.
"""

from itertools import permutations
import json
from pathlib import Path

from recover_rank_two_hulls import augmentation, actor_rows, canonical
from recover_rank_two_images import multiply, relabel


HERE = Path(__file__).resolve().parent
WORKSPACE = HERE.parents[3]
ORIGINAL = WORKSPACE / "inputs/retrieved_finmon/reader90"


def main():
    definitions = json.loads((HERE / "six_rank_two_hulls_definitions.json").read_text())
    checked = json.loads((HERE / "six_rank_two_hulls_exact.json").read_text())
    neutral = json.loads((HERE / "rank_two_eight_images_definition.json").read_text())
    source_scopes = {
        "d_prepare_product_bounded_hulls.py":
            "Read complete 52-line file; lines 18--22 choose band-first order and forbidden actors; line 35 writes optional-actor limit 7.",
        "d_product_bounded_closure.cpp":
            "Read complete 60-line file; closure of allowed optional subsets, rank-7 filtering, and exhaustive queue. The original modular rank uses prime 65521.",
        "d_product_bounded_orbits.py":
            "Read complete 43-line file; lines 20--26 define symmetries; lines 28--35 take lex-min representatives from all candidates.",
        "b_rational_generic_hull_homology.py":
            "Read table_for, lines 9--13: row-major constants first, then remaining original lexicographic actors in their original order.",
        "d_product_bounded_binary.cpp":
            "Read lines 15--43, including case counter initialized to 0 at line 20 and incremented on output at line 40. Homology code is not executed here.",
        "C_linear_constant_composition.tex":
            "Read named-case passage, lines 60--72: hull137 cases152,169,279,291 and the opposite controls; generated indices for case152 and case168 opposition.",
        "A_current_work.md":
            "Read six-hull passage, lines 308--320: the named invariant-column cases137(152,169),188(168,204), in the eight-image list.",
    }
    sources = []
    for filename, scope in source_scopes.items():
        paths = list(ORIGINAL.rglob(filename))
        assert len(paths) == 1, (filename, paths)
        sources.append({"path": str(paths[0]), "read_scope": scope})

    result = {
        "scope": "Exact original case-number reconstruction for the eight literal images; no homology calculation.",
        "source_exposure": "Original source programs and named-case prose read; reconstruction is source-exposed.",
        "old_optional_actor_limit": 7,
        "old_order_bound": 24,
        "case_number_convention": "zero-based index in lex-min representative list",
        "rank_comparison": "Exact rational ranks are used. Each original raw row has squared norm at most8; every nonzero minor has absolute value at most8^(9/2)<65521, so the original prime65521 ranks agree.",
        "old_sources": sources,
        "hulls": [],
        "crosswalk": [],
    }

    for h in definitions["hulls"]:
        hull_number = h["orbit"]
        if hull_number not in (137, 188):
            continue
        lex = [tuple(map(tuple, a)) for a in h["actors_lexicographic"]]
        assert lex == sorted(lex)
        band = [((i,) * 4, (j,) * 4) for i in range(4) for j in range(4)]
        actors = band + [a for a in lex if a not in band]
        hc = next(x for x in checked["hulls"] if x["orbit"] == hull_number)
        assert actors == [tuple(map(tuple, a)) for a in hc["actors_band_first"]]
        ix = {a: i for i, a in enumerate(actors)}
        table = [[ix[multiply(a, b)] for b in actors] for a in actors]
        identity = ix[(tuple(range(4)), tuple(range(4)))]
        forbidden = set(hc["forbidden_indices"])
        optional = set(range(16, len(actors))) - forbidden - {identity}
        relations = {
            a: actor_rows(augmentation(actors[a][0]), augmentation(actors[a][1]))
            for a in optional
        }
        assert all(sum(x*x for x in row) <= 8 for rows in relations.values() for row in rows)

        def close(subset):
            subset = set(subset)
            todo = list(subset)
            while todo:
                a = todo.pop()
                for b in list(subset):
                    for c in (table[a][b], table[b][a]):
                        if c in forbidden:
                            return None
                        if c >= 16 and c != identity and c not in subset:
                            if len(subset) == 7:
                                return None
                            subset.add(c)
                            todo.append(c)
            return tuple(sorted(subset))

        seen = {()}
        queue = [()]
        for subset in queue:
            if len(subset) < 7:
                for a in sorted(optional - set(subset)):
                    closed = close(subset + (a,))
                    if closed is not None and closed not in seen:
                        seen.add(closed)
                        queue.append(closed)
        states = {
            subset for subset in seen
            if len(canonical(tuple(row for a in subset for row in relations[a]))) == 7
        }
        group = set()
        for p in permutations(range(4)):
            for q in permutations(range(4)):
                for opposite in (False, True):
                    transformed = [relabel(a, p, q, opposite) for a in actors]
                    if all(a in ix for a in transformed):
                        group.add(tuple(ix[a] for a in transformed))
        unseen = set(states)
        representatives = []
        while unseen:
            subset = min(unseen)
            orbit = {tuple(sorted(g[a] for a in subset)) for g in group}
            assert orbit <= unseen
            unseen.difference_update(orbit)
            representatives.append(subset)
        result["hulls"].append({
            "hull": hull_number, "identity_index": identity,
            "forbidden_indices": sorted(forbidden),
            "all_closed_subsets": len(seen), "rank_two_candidates": len(states),
            "symmetry_count": len(group), "orbit_representatives": len(representatives),
        })

        for image in neutral["images"]:
            image_actors = [tuple(map(tuple, a)) for a in image["actors"]]
            if not all(a in ix for a in image_actors):
                continue
            indices = [ix[a] for a in image_actors]
            assert indices[0] == identity and indices[1:17] == list(range(16))
            optional_subset = tuple(sorted(indices[17:]))
            case = representatives.index(optional_subset)
            reverse = {a: i for i, a in enumerate(indices)}
            restricted = [[reverse[table[a][b]] for b in indices] for a in indices]
            assert restricted == image["multiplication"]
            result["crosswalk"].append({
                "name": image["name"], "original_hull": hull_number,
                "original_case": case, "optional_hull_actor_indices": optional_subset,
                "neutral_to_hull_indices": indices,
                "literal_actor_and_multiplication_match": True,
            })

    result["crosswalk"].sort(key=lambda row: row["name"])
    assert len(result["crosswalk"]) == 8
    expected = [(137,152),(137,169),(137,279),(137,291),
                (188,168),(188,204),(188,208),(188,210)]
    assert [(x["original_hull"], x["original_case"]) for x in result["crosswalk"]] == expected
    out = HERE / "eight_original_case_crosswalk.json"
    out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"hulls": result["hulls"], "crosswalk": result["crosswalk"]}, indent=2))


if __name__ == "__main__":
    main()
