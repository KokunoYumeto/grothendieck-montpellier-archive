#!/usr/bin/env python3
"""Recover the two original CP23 definitions and test a literal isomorphism.

Reads the already completed A164 hull/subset data.  Does not re-enumerate
submonoids or recompute any homology, resolution, or cup product.
"""
from itertools import permutations
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
TOME = HERE.parents[1]
SOURCE = TOME / "code/c6_three_by_five/hull_checks.json"


def conjugate(f, p):
    inverse = [p.index(i) for i in range(len(p))]
    return tuple(p[f[inverse[i]]] for i in range(len(p)))


def definition(hull, index):
    subset = hull["safe_subsets"][index]
    selected = list(range(15)) + subset
    one = hull["identity"]
    assert one in selected
    selected.remove(one)
    selected.insert(0, one)
    renumber = {v: i for i, v in enumerate(selected)}
    actors = [hull["actors_band_first"][i] for i in selected]
    table = [[renumber[hull["table_band_first"][i][j]] for j in selected]
             for i in selected]
    return {"original_case": index, "hull_indices": selected,
            "identity": 0, "actors": actors, "multiplication_table": table}


def main():
    saved = json.loads(SOURCE.read_text())
    assert saved["complete"]
    hull = next(h for h in saved["hulls"] if h["orbit"] == 164)
    assert hull["safe_subsets"] == sorted(
        hull["safe_subsets"], key=lambda s: (len(s), s))
    first, second = [definition(hull, i) for i in (1412, 1651)]
    assert len(first["actors"]) == len(second["actors"]) == 23
    known_path = TOME / "code/c6_finmon_minimum/cp23_definition.json"
    known = json.loads(known_path.read_text())
    assert first["actors"] == [[e["sigma"], e["tau"]]
                                for e in known["elements"]]
    assert first["multiplication_table"] == known["multiplication_table"]
    target = {tuple(map(tuple, a)): i for i, a in enumerate(second["actors"])}
    witness = None
    tried = 0
    for row_permutation in permutations(range(3)):
        for column_permutation in permutations(range(5)):
            tried += 1
            transformed = [
                (conjugate(a[0], row_permutation),
                 conjugate(a[1], column_permutation))
                for a in first["actors"]]
            if all(a in target for a in transformed):
                bijection = [target[a] for a in transformed]
                assert len(set(bijection)) == 23 and bijection[0] == 0
                assert all(
                    bijection[first["multiplication_table"][i][j]]
                    == second["multiplication_table"][bijection[i]][bijection[j]]
                    for i in range(23) for j in range(23))
                witness = {"row_permutation": row_permutation,
                           "column_permutation": column_permutation,
                           "element_bijection": bijection,
                           "product_equations_verified": 23 * 23}
                break
        if witness is not None:
            break
    result = {
        "attribution": "GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_VI_B",
        "scope": "Definition recovery and literal isomorphism only; no arithmetic replay",
        "saved_input": str(SOURCE.relative_to(TOME)),
        "checked_first_definition": str(known_path.relative_to(TOME)),
        "first_definition_matches_checked_model": True,
        "case_number_convention": "zero-based rank-then-lex order of safe outside subsets",
        "candidate_relabelings_tested": tried,
        "first": first, "second": second, "isomorphism": witness}
    (HERE / "two_cp23_definitions_and_isomorphism.json").write_text(
        json.dumps(result, indent=2) + "\n")
    print(json.dumps({"cases": [1412, 1651], "orders": [23, 23],
                      "candidate_relabelings_tested": tried,
                      "isomorphism": witness}, indent=2))


if __name__ == "__main__":
    main()
