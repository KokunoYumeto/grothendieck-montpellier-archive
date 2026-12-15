#!/usr/bin/env python3
"""Check the explicit complete integral ZM resolution for CP23.

Source-exposed check of the full-ring resolution in old B_CP23.tex.
The already checked contracted row resolution and cup computation are
not rerun.  The second source model inherits this resolution through
the separately saved literal ring isomorphism.
"""
from pathlib import Path
import json

from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form

HERE = Path(__file__).resolve().parent
TOME = HERE.parents[1]
DATA = json.loads((TOME / "code/c6_finmon_minimum/cp23_definition.json").read_text())
NAMES = [("x" + e["name"][1:] if e["name"].startswith("k") else e["name"])
         for e in DATA["elements"]]
TABLE = DATA["multiplication_table"]
N = len(NAMES)


def unit(name):
    return Matrix([int(i == NAMES.index(name)) for i in range(N)])


def multiply(v, w):
    answer = Matrix.zeros(N, 1)
    for i, x in enumerate(v):
        if x:
            for j, y in enumerate(w):
                if y:
                    answer[TABLE[i][j]] += x * y
    return answer


def integers(matrix):
    assert all(x.q == 1 for x in matrix)
    return [[int(x) for x in row] for row in matrix.tolist()]


def main():
    one, a, b, c, d, e, f, g = map(unit, ["1", "a", "b", "c", "d", "e", "f", "g"])
    x = {(i, j): unit(f"x{i}{j}") for i in range(3) for j in range(5)}
    idempotents = {"P": x[0, 0], "E": c - x[0, 0],
                   "F": one - c, "G": a - x[0, 0]}
    words = {
        "P": ["x00", "x10", "x20"],
        "E": ["x03", "x04", "x13", "x14", "x23", "x24", "c", "d", "f", "g"],
        "F": ["1", "x01", "x02", "x11", "x12", "x21", "x22", "a", "b", "e"],
        "G": ["x02", "x12", "x22", "a"],
    }
    bases = {}
    coordinates = {}
    generator_product_checks = 0
    for key, idem in idempotents.items():
        assert multiply(idem, idem) == idem
        basis = Matrix.hstack(*(multiply(unit(w), idem) for w in words[key]))
        assert basis.rank() == len(words[key])
        rows = list(basis.T.rref()[1])
        inverse = basis[rows, :].inv()

        def coords(v, basis=basis, rows=rows, inverse=inverse):
            out = inverse * v[rows, :]
            assert basis * out == v and all(y.q == 1 for y in out)
            return out

        for name in NAMES:
            coords(multiply(unit(name), idem))
            generator_product_checks += 1
        bases[key] = basis
        coordinates[key] = coords

    # Each tuple lists the image in each target projective summand.
    maps = [
        (["E"], ["P"], [(x[1, 0] - x[0, 0],)]),
        (["P", "F"], ["E"], [(x[0, 3] - x[0, 0],),
                                  (c + d - g - x[0, 0],)]),
        (["G", "G"], ["P", "F"],
         [(x[0, 0] - x[2, 0], b + e - f - x[0, 1]),
          (Matrix.zeros(N, 1), a - x[0, 0])]),
        (["P"], ["G", "G"], [(x[0, 2] - x[0, 0], -x[0, 2] + x[0, 0])]),
    ]
    differentials = []
    source_idempotent_checks = 0
    for source_terms, target_terms, images in maps:
        columns = []
        for source_term, image in zip(source_terms, images):
            for v, target_term in zip(image, target_terms):
                assert multiply(idempotents[source_term], v) == v
                coordinates[target_term](v)
                source_idempotent_checks += 1
            for word in words[source_term]:
                columns.append(Matrix.vstack(*[
                    coordinates[target_term](multiply(unit(word), v))
                    for target_term, v in zip(target_terms, image)]))
        differentials.append(Matrix.hstack(*columns))

    augmentation = Matrix([[1, 1, 1]])
    full = [augmentation] + differentials
    for left, right in zip(full, full[1:]):
        assert left * right == Matrix.zeros(left.rows, right.cols)
    ranks = [m.rank() for m in full]
    dimensions = [3, 10, 13, 8, 3]
    assert ranks[0] == 1
    assert all(ranks[i] + ranks[i + 1] == dimensions[i]
               for i in range(4))
    assert ranks[-1] == dimensions[-1]
    smith = []
    for matrix in full:
        diagonal = smith_normal_form(matrix, domain=ZZ)
        nonzero = [abs(int(diagonal[i, i]))
                   for i in range(min(diagonal.shape)) if diagonal[i, i]]
        assert all(v == 1 for v in nonzero)
        smith.append(nonzero)
    result = {
        "attribution": "GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_VI_B",
        "scope": "Full integral monoid-ring projective resolution; no cup or contracted-resolution replay",
        "basis_order": NAMES,
        "idempotents": {k: list(map(int, v)) for k, v in idempotents.items()},
        "projective_words": words,
        "projective_bases": {k: integers(v) for k, v in bases.items()},
        "projective_ranks": {k: v.cols for k, v in bases.items()},
        "chain_ranks": dimensions,
        "augmentation_and_differential_ranks": ranks,
        "nonzero_smith_entries": smith,
        "augmentation_matrix": integers(augmentation),
        "differential_matrices": [integers(m) for m in differentials],
        "idempotents_checked": 4,
        "generator_product_coordinates_checked": generator_product_checks,
        "source_idempotent_image_equations_checked": source_idempotent_checks,
        "all_composites_zero": True,
        "all_images_saturated": True,
        "complete_integral_exactness": True,
        "trivial_tensor_ranks": [1, 0, 1, 0, 1],
    }
    (HERE / "full_ring_resolution_check.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: result[k] for k in (
        "chain_ranks", "augmentation_and_differential_ranks", "nonzero_smith_entries",
        "generator_product_coordinates_checked", "source_idempotent_image_equations_checked",
        "all_composites_zero", "all_images_saturated", "complete_integral_exactness")}, indent=2))


if __name__ == "__main__":
    main()
