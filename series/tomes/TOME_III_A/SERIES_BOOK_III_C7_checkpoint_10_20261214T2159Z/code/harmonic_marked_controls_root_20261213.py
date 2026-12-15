#!/usr/bin/env python3
"""Exact, bounded controls for the six-point marking, written by /root.

Exposure: the frozen fresh attempt, its controls, and C's marking calculation
were read before this program was written. This is a distinct implementation,
not an independent proof or a membership test for a profinite GT element.
All braid equalities below use the faithful Artin action on an ordinary free
group. Affine and Fox computations start from their product definitions.
"""
from collections import deque
from datetime import datetime, timezone
from itertools import combinations, product
from pathlib import Path
import argparse
import hashlib
import json


def reduce_word(word):
    stack = []
    for letter in word:
        if stack and stack[-1] == -letter:
            stack.pop()
        else:
            stack.append(letter)
    return tuple(stack)


def inv(word):
    return tuple(-x for x in reversed(word))


def mul(*words):
    return reduce_word(x for word in words for x in word)


def substitute(word, images):
    return mul(*(images[abs(x)-1] if x > 0 else inv(images[abs(x)-1]) for x in word))


def compose(first, second):
    return tuple(substitute(word, first) for word in second)


def artin_generator(n, letter):
    images = [(j,) for j in range(1, n+1)]
    j = abs(letter)
    if letter > 0:
        images[j-1], images[j] = (j+1,), (-(j+1), j, j+1)
    else:
        images[j-1], images[j] = (j, j+1, -j), (j,)
    return tuple(images)


def artin(n, word):
    action = tuple((j,) for j in range(1, n+1))
    for letter in word:
        action = compose(action, artin_generator(n, letter))
    return action


def same_braid(n, first, second):
    return artin(n, first) == artin(n, second)


def delete_label(n, word, deleted):
    labels = list(range(1, n+1))
    output = []
    for letter in word:
        j = abs(letter)-1
        if deleted not in labels[j:j+2]:
            rank = sum(label != deleted for label in labels[:j])+1
            output.append(rank if letter > 0 else -rank)
        labels[j], labels[j+1] = labels[j+1], labels[j]
    return reduce_word(output), labels


I = ((1, 0), (0, 1))


def mm(a, b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)) for i in range(2))


def mv(a, v):
    return tuple(sum(a[i][j]*v[j] for j in range(2)) for i in range(2))


def mi(a):
    det = a[0][0]*a[1][1]-a[0][1]*a[1][0]
    assert det in (-1, 1)
    return ((a[1][1]//det, -a[0][1]//det), (-a[1][0]//det, a[0][0]//det))


def affine_mul(a, b):
    linear = mm(a[0], b[0])
    shifted = mv(a[0], b[1])
    return linear, tuple(a[1][j]+shifted[j] for j in range(2))


def affine_inv(a):
    linear = mi(a[0])
    return linear, mv(linear, tuple(-x for x in a[1]))


def affine_word(word, images):
    answer = (I, (0, 0))
    for letter in word:
        item = images[abs(letter)-1]
        answer = affine_mul(answer, item if letter > 0 else affine_inv(item))
    return answer


def gaussian_mul(a, b):
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]


def gaussian_add(a, b):
    return a[0]+b[0], a[1]+b[1]


def gaussian_inv_unit(a):
    assert a[0]*a[0]+a[1]*a[1] == 1
    return a[0], -a[1]


def fox_chain(word, character):
    value = (1, 0)
    chain = [(0, 0) for _ in character]
    for letter in word:
        j = abs(letter)-1
        if letter > 0:
            chain[j] = gaussian_add(chain[j], value)
            value = gaussian_mul(value, character[j])
        else:
            value = gaussian_mul(value, gaussian_inv_unit(character[j]))
            chain[j] = gaussian_add(chain[j], (-value[0], -value[1]))
    return value, tuple(chain)


def comm(a, b):
    return mul(a, b, inv(a), inv(b))


def laurent_fox(word):
    prefix = [0, 0]
    derivatives = [{}, {}]
    for letter in word:
        j = abs(letter)-1
        if letter < 0:
            prefix[j] -= 1
        exponent = tuple(prefix)
        derivatives[j][exponent] = derivatives[j].get(exponent, 0)+(1 if letter > 0 else -1)
        if letter > 0:
            prefix[j] += 1
    return tuple(prefix), tuple({key: value for key, value in derivative.items() if value} for derivative in derivatives)


def finite_gaussian_power(a, exponent, modulus):
    result = (1, 0)
    while exponent:
        if exponent & 1:
            result = tuple(x % modulus for x in gaussian_mul(result, a))
        a = tuple(x % modulus for x in gaussian_mul(a, a))
        exponent >>= 1
    return result


def run():
    result = {}
    for n in (3, 4, 5):
        for j in range(1, n):
            assert same_braid(n, (j, -j), ())
        for j in range(1, n-1):
            assert same_braid(n, (j, j+1, j), (j+1, j, j+1))
    A, B = (2, 3, 2), (1, 1, 4, 4)
    six_words = {'W': mul(A, B, inv(A)), 'X': mul(A, A), 'Y': B}
    expected = {'W': (2, 1, 1, -2), 'X': (2, 2), 'Y': (3, 3)}
    r = ((3, 2, 1, 1, -2, -3), (3, 2, 2, -3), (3, 3))
    deletion = {}
    for index, (name, word) in enumerate(six_words.items()):
        obtained, labels = delete_label(5, word, 2)
        assert labels == list(range(1, 6))
        assert same_braid(4, obtained, expected[name])
        reordered = mul((3,), obtained, (-3,))
        assert same_braid(4, reordered, r[index])
        deletion[name] = {'deleted_word': obtained, 'reordered_word': reordered}
    assert not same_braid(4, mul((-3,), expected['W'], (3,)), r[0])
    result['five_strand_deletion_and_positive_reordering'] = deletion
    table = ((r[1], mul(inv(r[1]), r[0], r[1]), r[2]),
             (r[0], r[2], mul(inv(r[2]), r[1], r[2])))
    for generator in (1, 2):
        for index in range(3):
            assert same_braid(4, mul((generator,), r[index], (-generator,)), table[generator-1][index])
    full_twist = (1, 2, 3)*4
    assert same_braid(4, mul(r[0], r[1], r[2], (1, 2)*3), full_twist)
    result['faithful_Artin_braid_controls'] = {'conjugation_table_equalities': 6, 'central_product_identity': True, 'wrong_reordering_rejected': True}
    minus = ((-1, 0), (0, -1))
    reflections = ((minus, (0, 1)), (minus, (1, 1)), (minus, (1, 0)))
    origin = (minus, (0, 0))
    assert affine_word((1, 2, 3), reflections) == origin
    orbifold_table = (((2,), (-2, 1, 2), (3,)), ((1,), (3,), (-3, 2, 3)))
    matrices = []
    for row in orbifold_table:
        images = tuple(affine_word(word, reflections) for word in row)
        assert affine_mul(affine_mul(images[0], images[1]), images[2]) == origin
        first = affine_mul(images[2], origin)[1]
        second = affine_mul(images[0], origin)[1]
        matrices.append(tuple(zip(first, second)))
    U, L = matrices
    assert U == ((1, 1), (0, 1)) and L == ((1, 0), (-1, 1))
    S = mm(mm(U, L), U)
    a = affine_word((3, -2), reflections)[1]
    d = affine_word((1, -2), reflections)[1]
    T = tuple(zip(a, d))
    J = ((0, -1), (1, 0))
    assert mm(mm(T, J), mi(T)) == S
    assert abs(T[0][0]*T[1][1]-T[0][1]*T[1][0]) == 1
    result['orbifold_basis_derived_from_affine_product'] = {'U': U, 'L': L, 'S': S, 'a': a, 'd': d, 'T': T}
    char = ((0, 1), (-1, 0))
    ac, dc = fox_chain((2, -1, -1), char), fox_chain((1, 2, -1, -1, -1), char)
    assert ac == ((1, 0), ((-1, -1), (1, 0)))
    assert dc == ((1, 0), ((1, -1), (0, 1)))
    assert dc[1] == tuple(gaussian_mul((0, 1), x) for x in ac[1])
    assert ac[1][1] == (1, 0)
    result['compact_integral_Fox_basis'] = {'a_chain': ac, 'd_chain': dc, 'Gaussian_second_coordinate_unit': True, 'nonprimitive_alternative_norm': 2}
    linear_Y = mm(mm(L, mm(U, U)), L)
    assert mv(linear_Y, (1, 0)) == (-1, 0)
    small = [()]+[(x,) for x in (1, -1, 2, -2)]
    small += [word for word in product((1, -1, 2, -2), repeat=2) if word[0] != -word[1]]
    for left, right in product(small, repeat=2):
        word = comm(left, right)
        value = affine_word(word, ((linear_Y, (0, 0)), reflections[2]))
        derivative = fox_chain(word, ((-1, 0), (-1, 0)))[1][1]
        assert derivative[1] == 0
        assert value == (I, (derivative[0], 0))
    bad = affine_word(comm((1,), (2,)), ((linear_Y, (0, 0)), reflections[2]))
    assert bad != (I, (0, 0))
    result['affine_translation_Fox_control'] = {'commutators_checked': len(small)**2, 'ordinary_commutator_without_hexagon_nontrivial': bad}
    edges = list(combinations(range(5), 2))
    retained = ([0, 1, 3, 4], [0, 2, 4], [1, 2, 3])
    graph = {edge: set() for edge in edges}
    for labels in retained:
        subset = list(combinations(labels, 2))
        for edge in subset[1:]:
            graph[subset[0]].add(edge)
            graph[edge].add(subset[0])
    visited = {edges[0]}; queue = deque([edges[0]]); tree = []
    while queue:
        vertex = queue.popleft()
        for neighbor in sorted(graph[vertex]):
            if neighbor not in visited:
                visited.add(neighbor); queue.append(neighbor); tree.append((vertex, neighbor))
    assert visited == set(edges) and len(tree) == 9
    result['integral_linking_detection'] = {'ten_edges': edges, 'spanning_tree_of_equality_constraints': tree, 'integral_conclusion': 'Every coordinate is equal by nine exact difference relations; no division or field rank is used.'}
    finite = []
    for p in (3, 5, 7, 11, 13, 17, 19):
        torus = {(a, b) for a, b in product(range(p), repeat=2) if (a*a+b*b) % p == 1}
        epsilon = 1 if p % 4 == 1 else -1
        order = p-epsilon
        assert len(torus) == order
        squares = {finite_gaussian_power(t, 2, p) for t in torus}
        tested = {t for t in torus if finite_gaussian_power(t, order//2, p) == (1, 0)}
        assert squares == tested and len(squares)*2 == order
        ambient = None
        if epsilon == -1:
            units = {(a, b) for a, b in product(range(p), repeat=2) if (a, b) != (0, 0)}
            ambient = {finite_gaussian_power(t, 2, p) for t in units}
            assert torus <= ambient and torus != squares
        finite.append({'p': p, 'torus_order': order, 'torus_squares': len(squares), 'ambient_square_test_fails_to_detect_character': ambient is not None})
    result['finite_norm_one_tests'] = finite
    beta = comm(comm((1,), (2,)), comm((1, 1), (2,)))
    fstar = mul(substitute(beta, ((2,), (1,))), inv(beta))
    assert laurent_fox(beta) == ((0, 0), ({}, {}))
    assert laurent_fox(fstar) == ((0, 0), ({}, {}))
    q = (mm(U, U), mm(L, L))
    def mod_matrix_word(word):
        value = I
        for letter in word:
            item = q[abs(letter)-1]
            value = mm(value, item if letter > 0 else mi(item))
            value = tuple(tuple(x % 3 for x in row) for row in value)
        return value
    assert mod_matrix_word(beta) == ((2, 0), (0, 2))
    assert mod_matrix_word(fstar) == I
    result['weak_data_negative_control'] = {'beta_word': beta, 'f_word': fstar, 'exact_Laurent_Fox_derivatives_zero': True, 'beta_mod3': mod_matrix_word(beta), 'f_mod3': mod_matrix_word(fstar), 'GT_membership_claimed': False}
    result['identity_GT_element_known_case'] = {'beta_identity': True, 'f_identity': True, 'matrix_identity': I, 'scalar_one': True}
    result['limits'] = 'Exact finite word and lattice calculations only. No profinite GT membership, generic GT relation, whole theorem, independence, or canonical status is certified by this program.'
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    started = datetime.now(timezone.utc).isoformat()
    results = run()
    payload = {'actual_actor': '/root', 'published_identity': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode', 'started_at_utc': started, 'finished_at_utc': datetime.now(timezone.utc).isoformat(), 'program_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(), 'results': results, 'all_assertions_passed': True}
    with args.output.open('x') as stream:
        json.dump(payload, stream, indent=2, ensure_ascii=False)
        stream.write('\n')
    print(json.dumps({'output': str(args.output), 'sha256': hashlib.sha256(args.output.read_bytes()).hexdigest(), 'started_at_utc': started, 'finished_at_utc': payload['finished_at_utc'], 'all_assertions_passed': True}))


if __name__ == '__main__':
    main()
