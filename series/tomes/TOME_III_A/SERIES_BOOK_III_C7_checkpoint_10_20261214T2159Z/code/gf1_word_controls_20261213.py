"""Bounded controls for GF1; no finite calculation certifies full profinite GT."""
from datetime import datetime, timezone
from itertools import product
from pathlib import Path
import hashlib
import json


def free_reduce(word):
    result = []
    for letter in word:
        if result and result[-1] == -letter:
            result.pop()
        else:
            result.append(letter)
    return tuple(result)


def inverse(word):
    return tuple(-letter for letter in reversed(word))


def substitute(word, images):
    return free_reduce(tuple(letter for symbol in word
                             for letter in (images[symbol - 1] if symbol > 0
                                            else inverse(images[-symbol - 1]))))


def compose_aut(left, right):
    return tuple(substitute(word, left) for word in right)


IDENTITY_AUT = ((1,), (2,), (3,))
ARTIN = {
    'u': ((1, 2, -1), (1,), (3,)),
    'v': ((1,), (2, 3, -2), (2,)),
}


def braid_action(word):
    answer = IDENTITY_AUT
    for letter in word:
        answer = compose_aut(answer, ARTIN[letter])
    return answer


def perm_product(left, right):
    return tuple(left[right[i]] for i in range(3))


def perm_inverse(value):
    return tuple(value.index(i) for i in range(3))


ONE = (0, 1, 2)
TAU = (1, 0, 2)
SIGMA = (0, 2, 1)


def direct_product(left, right):
    return (perm_product(left[0], right[0]), (left[1] + right[1]) % 7)


def evaluate(word, generators):
    result = (ONE, 0)
    for letter in word:
        value = generators[abs(letter) - 1]
        if letter < 0:
            value = (perm_inverse(value[0]), -value[1] % 7)
        result = direct_product(result, value)
    return result


def run():
    started = datetime.now(timezone.utc).isoformat()
    braid_pairs = [('uvu', 'vuv'), ('uvuu', 'vuvu'),
                   ('uvuv', 'uuvu'), ('uvuuvu', 'uvuvuv'),
                   ('uvuvuvu', 'uuvuvuv'), ('uvuvuvv', 'vuvuvuv')]
    for left, right in braid_pairs:
        assert braid_action(left) == braid_action(right), (left, right)
    assert braid_action('uvuvuv') != IDENTITY_AUT
    assert braid_action('uv') != braid_action('vu')
    r, q = SIGMA, TAU
    p = perm_inverse(perm_product(q, r))
    assert perm_product(perm_product(p, q), r) == ONE
    assert perm_product(perm_product(p, r), q) != ONE
    assert perm_product(perm_inverse(r), perm_inverse(q)) == p
    assert perm_product(perm_inverse(q), perm_inverse(r)) != p
    noncentral = ((TAU, 0), (SIGMA, 0), (TAU, 1))
    assert evaluate((1, 2, -1), noncentral) != evaluate((2,), noncentral)
    central = ((TAU, 0), (ONE, 1), (SIGMA, 0))
    erased = ((TAU, 0), (ONE, 0), (SIGMA, 0))
    checked = zero_exponent = 0
    for length in range(6):
        for word in product((1, -1, 2, -2, 3, -3), repeat=length):
            exponent = sum(1 if a == 2 else -1 if a == -2 else 0 for a in word)
            actual = evaluate(word, central)
            expected = direct_product(evaluate(word, erased), (ONE, exponent % 7))
            assert actual == expected
            checked += 1
            if exponent == 0:
                assert actual == evaluate(word, erased)
                zero_exponent += 1
    assert evaluate((2,), central) != evaluate((2,), erased)
    assert free_reduce((1, 2, -2, -1)) == ()
    assert free_reduce((2, 1, -2, -1)) != ()
    return {
        'started_at_utc': started,
        'completed_at_utc': datetime.now(timezone.utc).isoformat(),
        'actor': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root',
        'braid_word_pairs_checked': braid_pairs,
        'central_collection_words_checked': checked,
        'zero_X_exponent_words_checked': zero_exponent,
        'central_group': 'S3 x C7, with central X of exact order seven',
        'negative_controls': [
            'Reversed three-cycle factor order rejected in S3.',
            'Wrong inverse-product order rejected in S3.',
            'Dropping the central exponent rejected for P=X in C7.',
            'Applying central collection to a noncentral X rejected.',
            'The full braid central word has nonidentity Artin action.',
            'Commuting the braid generators rejected.',
            'Reversing the cancellation order in the free word rejected.'
        ],
        'scope': 'Bounded definition-based controls only. Arbitrary permutations and finite words are not asserted to be GT elements. The universal profinite central-collection argument and the full word proof are proved separately.',
        'outcome': 'PASS'
    }


if __name__ == '__main__':
    record = run()
    record['program_sha256'] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    target = Path(__file__).resolve().parents[1] / 'records/C5_root/gf1_integration_20261213/WORD_CONTROL_RUN.json'
    with target.open('x') as handle:
        json.dump(record, handle, ensure_ascii=False, indent=2)
        handle.write('\n')
    print(json.dumps(record, ensure_ascii=False, indent=2))
