"""Root finite controls written from definitions before reading worker control code.

This verifies the finite words and markings used in a proof candidate. It is
not a proof of an identity for arbitrary profinite words or of a human theorem.
"""
from pathlib import Path
from datetime import datetime, timezone
from fractions import Fraction
from itertools import product
import argparse, hashlib, json

IDENTITY = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root'


def reduce_word(word):
    out = []
    for letter in word:
        if out and out[-1] == -letter:
            out.pop()
        else:
            out.append(letter)
    return tuple(out)


def inverse(word):
    return tuple(-x for x in reversed(word))


def power(word, exponent):
    return reduce_word((word if exponent >= 0 else inverse(word)) * abs(exponent))


def substitute(word, images):
    out = ()
    for letter in word:
        value = images[abs(letter) - 1]
        out = reduce_word(out + (value if letter > 0 else inverse(value)))
    return out


def compose(left, right):
    return tuple(substitute(word, left) for word in right)


def identity(rank):
    return tuple((i,) for i in range(1, rank + 1))


def generator(rank, letter):
    i = abs(letter)
    assert 1 <= i < rank
    images = list(identity(rank))
    if letter > 0:
        images[i - 1], images[i] = (i, i + 1, -i), (i,)
    else:
        images[i - 1], images[i] = (i + 1,), (-(i + 1), i, i + 1)
    return tuple(images)


def artin(rank, word):
    images = identity(rank)
    for letter in word:
        images = compose(images, generator(rank, letter))
    return images


def inner(rank, word):
    return tuple(reduce_word(word + (i,) + inverse(word)) for i in range(1, rank + 1))


def permutation(rank, word):
    labels = list(range(1, rank + 1))
    for letter in word:
        i = abs(letter) - 1
        labels[i], labels[i + 1] = labels[i + 1], labels[i]
    return tuple(labels)


def delete_by_paths(rank, word, removed):
    labels = list(range(1, rank + 1))
    answer = []
    for letter in word:
        i = abs(letter) - 1
        if removed not in labels[i:i + 2]:
            retained_index = i + 1 - int(labels.index(removed) < i)
            answer.append(retained_index if letter > 0 else -retained_index)
        labels[i], labels[i + 1] = labels[i + 1], labels[i]
    assert labels[removed - 1] == removed, 'The removed strand must be fixed.'
    return reduce_word(answer)


def delete_by_free_group(rank, word, removed):
    assert permutation(rank, word)[removed - 1] == removed
    kept = [i for i in range(1, rank + 1) if i != removed]
    renumber = {i: j + 1 for j, i in enumerate(kept)}
    quotient = tuple(() if i == removed else (renumber[i],) for i in range(1, rank + 1))
    action = artin(rank, word)
    return tuple(substitute(action[i - 1], quotient) for i in kept)


def exponent_sum(word):
    return sum(1 if x > 0 else -1 for x in word)


def equal_mod_braid_center(left, right):
    difference = exponent_sum(left) - exponent_sum(right)
    if difference % 6:
        return False
    central_power = power((1, 2, 3), difference // 6)
    return artin(3, left) == compose(inner(3, central_power), artin(3, right))


def pure_abelian_coordinates(word):
    labels = [1, 2, 3]
    crossings = {(1, 2): 0, (1, 3): 0, (2, 3): 0}
    for letter in word:
        i = abs(letter) - 1
        pair = tuple(sorted(labels[i:i + 2]))
        crossings[pair] += 1 if letter > 0 else -1
        labels[i], labels[i + 1] = labels[i + 1], labels[i]
    assert labels == [1, 2, 3]
    assert all(v % 2 == 0 for v in crossings.values())
    linking = {k: v // 2 for k, v in crossings.items()}
    return (linking[1, 2] - linking[1, 3], linking[2, 3] - linking[1, 3])


def perm_compose(left, right):
    return tuple(left[right[i]] for i in range(len(left)))


def labelled_motion(flips, translation):
    p = list(range(10))
    for block, flip in enumerate(flips):
        if flip:
            p[2 * block], p[2 * block + 1] = p[2 * block + 1], p[2 * block]
    for value in range(4):
        p[6 + value] = 6 + (value ^ translation)
    return tuple(p)


def run():
    passed, negative = [], []

    def check(name, condition, data=None):
        assert condition, name
        passed.append({'name': name, 'data': data})

    def reject(name, false_condition):
        assert not false_condition, 'Negative control unexpectedly passed: ' + name
        negative.append(name)

    for rank in (3, 4):
        for i in range(1, rank):
            check(f'inverse generator {rank}/{i}', compose(generator(rank, i), generator(rank, -i)) == identity(rank))
        for i in range(1, rank - 1):
            check(f'Artin braid relation {rank}/{i}', artin(rank, (i, i + 1, i)) == artin(rank, (i + 1, i, i + 1)))
    check('central full twist action', artin(3, (1, 2) * 3) == inner(3, (1, 2, 3)))
    c1, a, c3 = (1,), (2,), (3,)
    b = c1 + c3
    delta = (1, 2, 3, 1, 2, 1)
    L, R = c1 + a * 2 + c1, c3 + a * 2 + c3
    P1 = a + c1 * 2 + a
    C, D, E = a * 2, b * 2, a + b * 2 + inverse(a)
    exact = [
        ('half twist factorization', delta, (a + b) * 2),
        ('half twist exchanges outer generators', delta + c1 + inverse(delta), c3),
        ('half twist fixes middle generator', delta + a + inverse(delta), a),
        ('left cabling centralizes middle', a + L, L + a),
        ('right cabling centralizes middle', a + R, R + a),
        ('pentagon first argument centralizes outer', P1 + c1, c1 + P1),
        ('left cabling center expression', L, (c1 + a) * 3 + inverse(a * 2)),
        ('right cabling center expression', R, (a + c3) * 3 + inverse(a * 2)),
    ]
    for name, left, right in exact:
        check(name, artin(4, left) == artin(4, right))
    x, y, v = (1, 1), (2, 2), (2,)
    words = {'C': C, 'D': D, 'E': E, 'L': L, 'R': R, 'P1': P1, 'P2': c3 * 2, 'Q1': c1 * 2, 'Q2': a * 2}
    expectations = {
        2: {'C': (), 'D': y, 'E': x, 'L': x, 'R': y, 'P1': x, 'P2': y, 'Q1': (), 'Q2': ()},
        4: {'C': y, 'D': x, 'E': v + x + inverse(v), 'L': inverse(y), 'R': (), 'P1': inverse(x), 'P2': (), 'Q1': x, 'Q2': y},
    }
    deletion_records = []
    for removed, expected in expectations.items():
        for name, target in expected.items():
            deleted = delete_by_paths(4, words[name], removed)
            check(f'two deletion definitions {removed}/{name}', artin(3, deleted) == delete_by_free_group(4, words[name], removed))
            check(f'centerless deletion value {removed}/{name}', equal_mod_braid_center(deleted, target))
            deletion_records.append({'removed': removed, 'word': name, 'deleted_word': deleted, 'target': target, 'central_exponent_difference': (exponent_sum(deleted) - exponent_sum(target)) // 6})
    fold_targets = {'C': y, 'D': x * 2, 'E': v + x * 2 + inverse(v), 'L': inverse(y), 'R': inverse(y), 'P1': inverse(x), 'P2': x, 'Q1': x, 'Q2': y}
    fold = lambda word: tuple((1 if abs(k) in (1, 3) else 2) * (1 if k > 0 else -1) for k in word)
    for name, target in fold_targets.items():
        check('folding value ' + name, equal_mod_braid_center(fold(words[name]), target))
    check('folded half twist is central', equal_mod_braid_center(fold(delta), ()))
    reject('folded half twist is already trivial before central quotient', artin(3, fold(delta)) == identity(3))
    abelian = []
    for removed, targets in [(2, [(0, 0), (0, 1), (1, 0)]), (4, [(0, 1), (1, 0), (-1, -1)])]:
        for name, target in zip(('C', 'D', 'E'), targets):
            value = pure_abelian_coordinates(delete_by_paths(4, words[name], removed))
            check(f'pure abelian coordinate {removed}/{name}', value == target)
            abelian.append({'removed': removed, 'word': name, 'actual': value, 'expected': target})
    reject('omit the surviving conjugation in the third Schreier generator', equal_mod_braid_center(delete_by_paths(4, E, 4), x))
    reject('exchange the two deletion coordinates', pure_abelian_coordinates(delete_by_paths(4, D, 2)) == (1, 0))
    wrong_R = c3 + a * 2 + inverse(c3)
    reject('replace the final positive half twist by its inverse', artin(4, a + wrong_R) == artin(4, wrong_R + a))
    try:
        delete_by_paths(4, a, 2)
    except AssertionError:
        negative.append('forget a strand not fixed by the word')
    else:
        raise AssertionError('The invalid-domain negative control passed.')
    deck_a = labelled_motion((0, 1, 1), 1)
    deck_b = labelled_motion((1, 0, 1), 2)
    candidates = {labelled_motion(flips, t) for flips in product((0, 1), repeat=3) for t in range(4)}
    centralizer = {p for p in candidates if all(perm_compose(p, q) == perm_compose(q, p) for q in (deck_a, deck_b))}
    check('complete labelled Klein centralizer', len(centralizer) == 32)
    adjustments = {labelled_motion(flips, t) for flips in product((0, 1), repeat=3) if sum(flips) % 2 == 0 for t in range(4)}
    check('realizable adjustment image', len(adjustments) == 16)
    fixed = (0, 1, 2, 3, 6, 7, 8, 9)
    repairs = lambda p, group: [q for q in group if all(perm_compose(q, p)[i] == i for i in fixed)]
    check('repair all retained labels', all(repairs(p, adjustments) for p in centralizer))
    deck = {tuple(range(10)), deck_a, deck_b, perm_compose(deck_a, deck_b)}
    failures = sum(not repairs(p, deck) for p in centralizer)
    check('deck-only failed cases counted', failures == 24)
    reject('deck motions alone repair every centralizing permutation', failures == 0)
    for z in (Fraction(1, 2), Fraction(2, 3), Fraction(3, 2)):
        four_coordinate = z * z
        five_coordinate = z ** 2
        check('two retained coordinates at ' + str(z), four_coordinate == five_coordinate)
        reject('old retention has the same coordinate at ' + str(z), z ** -4 == four_coordinate)
    return dict(identity=IDENTITY, finished_at_utc=datetime.now(timezone.utc).isoformat(), code_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                passed_count=len(passed), negative_controls_count=len(negative), passed=passed, negative_controls=negative,
                deletion_records=deletion_records, abelian_coordinates=abelian,
                marking_counts=dict(centralizer=32,adjustments=16,deck_only_failures=failures),
                worker_control_code_read_before_this_program=False, scope='Finite words, two concrete deletion definitions, six abelian vectors, and finite markings only.',
                arbitrary_profinite_relation_proved_by_program=False, formal_certificate=False, canonical_status_change=False)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    assert not args.output.exists()
    result = run()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open('x') as stream:
        stream.write(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k:result[k] for k in ['finished_at_utc','code_sha256','passed_count','negative_controls_count','marking_counts','scope']},indent=2))
