#!/usr/bin/env python3
"""Finite diagnostics for punctured graphs and circle local systems.

Construct every simple labelled graph on 1,...,5 vertices and puncture
each vertex.  Build the compact graph core by replacing the puncture
with one distinct cut vertex for every incident edge.  Compute ordinary
Betti numbers from connected components; compute relative Betti numbers
of (Y,{v}) from incidence-matrix ranks over F_2 and F_3.

For all matrices in GL_2(F_2), GL_2(F_3), GL_3(F_2), compare the ranks of
T-I with separately enumerated kernels and images.  Invertibility is
selected by a permutation determinant, without using that rank routine.

These are supplementary finite diagnostics.  They do not prove the
general conical-end or local-system theorems.  Written from the finite
models specified in the C7 task, without reading another check program.
GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_V; SERIES_BOOK_V_C7.
"""

from __future__ import annotations

import collections
import datetime
import hashlib
import itertools
import json
from pathlib import Path


def rank_mod_prime(matrix: list[list[int]], columns: int, prime: int) -> int:
    """Row reduction, with an explicit column count for an empty matrix."""
    rows = [[entry % prime for entry in row] for row in matrix]
    assert all(len(row) == columns for row in rows)
    pivot_row = 0
    for column in range(columns):
        candidate = next(
            (i for i in range(pivot_row, len(rows)) if rows[i][column]), None
        )
        if candidate is None:
            continue
        rows[pivot_row], rows[candidate] = rows[candidate], rows[pivot_row]
        inverse = pow(rows[pivot_row][column], prime - 2, prime)
        rows[pivot_row] = [(inverse * x) % prime for x in rows[pivot_row]]
        for i in range(len(rows)):
            if i != pivot_row and rows[i][column]:
                factor = rows[i][column]
                rows[i] = [
                    (x - factor * y) % prime
                    for x, y in zip(rows[i], rows[pivot_row])
                ]
        pivot_row += 1
        if pivot_row == len(rows):
            break
    return pivot_row


def component_count(vertices, edges) -> int:
    adjacency = {vertex: set() for vertex in vertices}
    for left, right in edges:
        assert left in adjacency and right in adjacency and left != right
        adjacency[left].add(right)
        adjacency[right].add(left)
    unseen = set(vertices)
    components = 0
    while unseen:
        components += 1
        stack = [unseen.pop()]
        while stack:
            for neighbor in adjacency[stack.pop()]:
                if neighbor in unseen:
                    unseen.remove(neighbor)
                    stack.append(neighbor)
    return components


def puncture_core(vertex_count: int, edges, puncture: int):
    vertices = [("original", i) for i in range(vertex_count) if i != puncture]
    core_edges = []
    for edge_index, (left, right) in enumerate(edges):
        if puncture in (left, right):
            other = right if left == puncture else left
            cut = ("cut", edge_index)
            vertices.append(cut)
            core_edges.append((("original", other), cut))
        else:
            core_edges.append((("original", left), ("original", right)))
    return vertices, core_edges


def relative_coboundary(vertex_count: int, edges, puncture: int):
    retained = [i for i in range(vertex_count) if i != puncture]
    columns = {vertex: index for index, vertex in enumerate(retained)}
    matrix = []
    for left, right in edges:
        row = [0] * len(retained)
        if left != puncture:
            row[columns[left]] = -1
        if right != puncture:
            row[columns[right]] = 1
        matrix.append(row)
    return matrix


def check_graphs():
    by_size = []
    degree_histogram = collections.Counter()
    graph_count = puncture_count = field_checks = wrong_core_failures = 0
    known_examples = []
    for vertex_count in range(1, 6):
        possible_edges = list(itertools.combinations(range(vertex_count), 2))
        local_graphs = local_punctures = 0
        for mask in range(1 << len(possible_edges)):
            edges = [edge for i, edge in enumerate(possible_edges) if mask & (1 << i)]
            graph_count += 1
            local_graphs += 1
            for puncture in range(vertex_count):
                puncture_count += 1
                local_punctures += 1
                degree = sum(puncture in edge for edge in edges)
                degree_histogram[degree] += 1
                vertices, core_edges = puncture_core(vertex_count, edges, puncture)
                assert len(vertices) == vertex_count - 1 + degree
                assert len(core_edges) == len(edges)
                components = component_count(vertices, core_edges)
                ordinary = [components, len(core_edges) - len(vertices) + components]
                assert min(ordinary) >= 0
                chi_ordinary = ordinary[0] - ordinary[1]
                matrix = relative_coboundary(vertex_count, edges, puncture)
                relative_results = {}
                original_components = component_count(range(vertex_count), edges)
                expected_relative = [original_components - 1, len(edges) - vertex_count + original_components]
                for prime in (2, 3):
                    rank = rank_mod_prime(matrix, vertex_count - 1, prime)
                    relative = [vertex_count - 1 - rank, len(edges) - rank]
                    assert min(relative) >= 0
                    # Independent graph-component calculation tests the Betti
                    # dimensions; Euler alone would cancel the matrix rank.
                    assert relative == expected_relative
                    chi_relative = relative[0] - relative[1]
                    assert chi_ordinary - chi_relative == degree
                    field_checks += 1
                    relative_results[str(prime)] = {
                        "rank": rank,
                        "betti": relative,
                        "euler": chi_relative,
                    }
                # Deliberately wrong control: use the entire unpunctured graph
                # as the ordinary core.  The identity must fail in actual cases.
                original_components = component_count(range(vertex_count), edges)
                original_b1 = len(edges) - vertex_count + original_components
                wrong_chi = original_components - original_b1
                if wrong_chi - relative_results["2"]["euler"] != degree:
                    wrong_core_failures += 1
                if (vertex_count, mask, puncture) in ((1, 0, 0), (2, 1, 0), (3, 7, 0)):
                    known_examples.append({
                        "vertices": vertex_count, "edges": edges, "puncture": puncture,
                        "degree": degree, "ordinary_betti": ordinary,
                        "ordinary_euler": chi_ordinary, "relative": relative_results,
                    })
        by_size.append({
            "vertices": vertex_count, "graphs": local_graphs,
            "punctures": local_punctures, "field_checks": 2 * local_punctures,
        })
    assert wrong_core_failures > 0
    return {
        "graphs": graph_count, "punctures": puncture_count,
        "field_checks": field_checks, "primes": [2, 3], "by_size": by_size,
        "degree_histogram": dict(sorted(degree_histogram.items())),
        "identity_checks_passed": field_checks,
        "independent_relative_betti_checks_passed": field_checks,
        "negative_control": {
            "wrong_model": "ordinary cohomology of the entire unpunctured graph",
            "failed_cases": wrong_core_failures,
            "assertion": "At least one actual failure is required and observed.",
        },
        "known_examples": known_examples,
    }


def determinant_mod_prime(matrix, prime):
    dimension = len(matrix)
    total = 0
    for permutation in itertools.permutations(range(dimension)):
        inversions = sum(
            permutation[i] > permutation[j]
            for i in range(dimension) for j in range(i + 1, dimension)
        )
        product = 1
        for row, column in enumerate(permutation):
            product *= matrix[row][column]
        total += (-1 if inversions % 2 else 1) * product
    return total % prime


def finite_vector_image(matrix, vector, prime):
    return tuple(sum(a * b for a, b in zip(row, vector)) % prime for row in matrix)


def power_dimension(cardinality, prime):
    power = 1
    dimension = 0
    while power < cardinality:
        power *= prime
        dimension += 1
    assert power == cardinality
    return dimension


def enumerate_kernel_and_image(matrix, dimension, prime):
    vectors = list(itertools.product(range(prime), repeat=dimension))
    images = [finite_vector_image(matrix, vector, prime) for vector in vectors]
    kernel_size = sum(value == (0,) * dimension for value in images)
    image_size = len(set(images))
    return kernel_size, image_size


def check_monodromy():
    groups = []
    for dimension, prime in ((2, 2), (2, 3), (3, 2)):
        tested = candidates = vector_checks = 0
        rank_histogram = collections.Counter()
        for flat in itertools.product(range(prime), repeat=dimension * dimension):
            candidates += 1
            matrix = [list(flat[i * dimension:(i + 1) * dimension]) for i in range(dimension)]
            if determinant_mod_prime(matrix, prime) == 0:
                continue
            differential = [
                [(matrix[i][j] - (i == j)) % prime for j in range(dimension)]
                for i in range(dimension)
            ]
            rank = rank_mod_prime(differential, dimension, prime)
            kernel_size, image_size = enumerate_kernel_and_image(differential, dimension, prime)
            kernel_dimension = power_dimension(kernel_size, prime)
            image_dimension = power_dimension(image_size, prime)
            assert kernel_dimension == dimension - rank
            assert image_dimension == rank
            cokernel_dimension = dimension - image_dimension
            assert kernel_dimension - cokernel_dimension == 0
            tested += 1
            vector_checks += prime ** dimension
            rank_histogram[rank] += 1
        expected = 1
        for i in range(dimension):
            expected *= prime ** dimension - prime ** i
        assert tested == expected
        groups.append({
            "dimension": dimension, "prime": prime, "matrix_candidates": candidates,
            "invertible_matrices": tested, "enumerated_vectors": vector_checks,
            "rank_T_minus_I_histogram": dict(sorted(rank_histogram.items())),
            "kernel_image_and_euler_checks_passed": tested,
        })
    scalar_checks = []
    for prime in (2, 3):
        monodromy = (-1) % prime
        differential = [[(monodromy - 1) % prime]]
        rank = rank_mod_prime(differential, 1, prime)
        kernel_size, image_size = enumerate_kernel_and_image(differential, 1, prime)
        h0 = power_dimension(kernel_size, prime)
        h1 = 1 - power_dimension(image_size, prime)
        assert [h0, h1] == ([1, 1] if prime == 2 else [0, 0])
        assert rank == (0 if prime == 2 else 1)
        scalar_checks.append({
            "prime": prime, "monodromy_minus_one": monodromy,
            "differential": differential[0][0], "rank": rank,
            "kernel_size": kernel_size, "image_size": image_size,
            "cohomology_dimensions": [h0, h1], "euler": h0 - h1,
        })
    wrong_scalar_rank = rank_mod_prime([[(2 + 1) % 3]], 1, 3)
    assert wrong_scalar_rank != scalar_checks[1]["rank"]
    return {
        "groups": groups, "invertible_matrices_total": sum(g["invertible_matrices"] for g in groups),
        "scalar_minus_one": scalar_checks,
        "negative_control": {
            "wrong_differential": "T+I at scalar T=-1 over F_3",
            "wrong_rank": wrong_scalar_rank,
            "correct_rank": scalar_checks[1]["rank"],
            "failure_observed": True,
        },
    }


def main():
    started = datetime.datetime.now(datetime.timezone.utc).isoformat()
    graphs = check_graphs()
    monodromy = check_monodromy()
    root = Path(__file__).resolve().parents[1]
    output = root / "records" / "proof_evidence" / "euler_models.json"
    result = {
        "actor": "GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_V; SERIES_BOOK_V_C7; /root/restore_state; /root",
        "started_utc": started,
        "completed_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "script": "code/check_euler_models.py",
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "status": "all finite diagnostics and required failing controls passed",
        "scope": "All simple labelled graphs on 1 to 5 vertices with every puncture, and the specified finite general linear groups.",
        "limit": "Supplementary finite diagnostics; no general theorem follows solely from this enumeration.",
        "graphs": graphs,
        "circle_monodromy": monodromy,
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({
        "output": str(output), "graphs": graphs["graphs"],
        "punctures": graphs["punctures"], "graph_field_checks": graphs["field_checks"],
        "monodromy_matrices": monodromy["invertible_matrices_total"],
        "status": result["status"],
    }))


if __name__ == "__main__":
    main()
