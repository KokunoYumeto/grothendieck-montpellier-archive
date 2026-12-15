#!/usr/bin/env python3
"""Exact free-word/Fox control; new reconstruction, not the lost old program."""
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
import hashlib
import json

def reduce_word(word):
    out = []
    for letter in word:
        if out and out[-1] == -letter:
            out.pop()
        else:
            out.append(letter)
    return tuple(out)

def inverse(word):
    return tuple(-a for a in reversed(word))

def product(*words):
    return reduce_word(a for word in words for a in word)

def commutator(a, b):
    return product(a, b, inverse(a), inverse(b))

W, X, Y = (1,), (2,), (3,)
sigma_images = {1: (-2, -1, -3), 2: Y, 3: X}

def sigma(word):
    return product(*(sigma_images[a] if a > 0 else inverse(sigma_images[-a]) for a in word))

def clean(p):
    return {k: v for k, v in p.items() if v}

def fox(word, generator):
    """Abelianized left Fox derivative, from prefix traversal only."""
    prefix = [0, 0, 0]
    out = defaultdict(int)
    for a in word:
        index = abs(a) - 1
        if a > 0:
            if a == generator:
                out[tuple(prefix)] += 1
            prefix[index] += 1
        else:
            prefix[index] -= 1
            if -a == generator:
                out[tuple(prefix)] -= 1
    return clean(out)

def transformed(p):
    # sigma_ab: W -> (WXY)^(-1), X -> Y, Y -> X.
    out = defaultdict(int)
    for (a, b, c), v in p.items():
        out[(-a, c-a, b-a)] += v
    return clean(out)

def shifted(p, shift, factor=1):
    return {tuple(a+b for a, b in zip(k, shift)): factor*v for k, v in p.items()}

def add(*polys):
    out = defaultdict(int)
    for p in polys:
        for k, v in p.items():
            out[k] += v
    return clean(out)

def encoded(p):
    return [[list(k), v] for k, v in sorted(p.items())]

def run():
    started = datetime.now(timezone.utc).isoformat()
    assertions = 0
    for generator in (W, X, Y):
        assert sigma(sigma(generator)) == generator
        assertions += 1
    families = [commutator(X, Y), commutator(W, X), commutator(W, Y),
                product(commutator(W, X), commutator(X, Y))]
    records = []
    rejected = 0
    for A in families:
        F = product(A, inverse(sigma(A)))
        assert product(F, sigma(F)) == ()
        assert all(sum(1 if a == j else -1 if a == -j else 0 for a in F) == 0 for j in (1, 2, 3))
        a, b, c = [fox(F, j) for j in (1, 2, 3)]
        sa, sb, sc = [transformed(p) for p in (a, b, c)]
        assert a == shifted(sa, (-1, -1, 0))
        assert b == add(shifted(sa, (0, -1, 0)), shifted(sc, (0, 0, 0), -1))
        correct = add(shifted(sa, (-1, -1, -1)), shifted(sb, (0, 0, 0), -1))
        assert c == correct
        fundamental = add(shifted(a, (1, 0, 0)), shifted(a, (0, 0, 0), -1),
                          shifted(b, (0, 1, 0)), shifted(b, (0, 0, 0), -1),
                          shifted(c, (0, 0, 1)), shifted(c, (0, 0, 0), -1))
        assert not fundamental
        assertions += 6
        wrong_plus = add(shifted(sa, (-1, -1, -1)), sb)
        assert c != wrong_plus
        rejected += 1
        records.append(dict(A=A, F=F, a=encoded(a), b=encoded(b), c=encoded(c),
                            rejected_plus_residual=encoded(add(c, shifted(wrong_plus, (0, 0, 0), -1)))))
    script = Path(__file__).resolve()
    result = dict(identity='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root',
                  started_at_utc=started, finished_at_utc=datetime.now(timezone.utc).isoformat(),
                  script_sha256=hashlib.sha256(script.read_bytes()).hexdigest(), assertions=assertions,
                  negative_controls_rejected=rejected, actual_free_group_relations=True,
                  families_asserted_GT_elements=False, fresh_procedure_credit=0,
                  scope='Abelianized Fox chain rule for the involution and the two-factor identity only.',
                  historical_program_identity=False, families=records)
    folder = script.parents[1] / 'records/C5_root/fox_sign_recovered_v2'
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / 'EXECUTION.json'
    with path.open('x') as stream:
        json.dump(result, stream, indent=2)
        stream.write('\n')
    print(json.dumps({k: result[k] for k in ('started_at_utc', 'finished_at_utc', 'assertions', 'negative_controls_rejected', 'script_sha256')}))

if __name__ == '__main__':
    run()
