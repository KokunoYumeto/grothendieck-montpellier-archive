"""Compare independently normalized curve models with the frozen fibre count.

GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C4 / TOME_III_B.
The root has read the worker's code. This is a different counting route,
not an additional blind reproof. Frozen worker files are never overwritten.
"""
from collections import Counter
from datetime import datetime, timezone
from functools import lru_cache
import hashlib
import importlib.util
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
B = Path(__file__).resolve().parents[1]
W = B / 'records/C4_workers/chapter5_count_reproof'
D = B / 'records/C4_root/chapter5_reproof/controls'
D.mkdir(parents=True, exist_ok=True)
WHO = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C4; TOME_III_B / root'


def sha(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


class TupleField:
    def __init__(self, p, degree=1, binomial=0):
        self.p, self.degree, self.binomial = p, degree, binomial
        self.q = p ** degree
        self.elements = tuple(self.decode(i) for i in range(self.q))
        self.zero, self.one = self.const(0), self.const(1)
        self.squares = Counter(self.mul(a, a) for a in self.elements)

    def decode(self, value):
        return tuple((value // self.p ** j) % self.p for j in range(self.degree))

    def const(self, value):
        return (value % self.p,) + (0,) * (self.degree - 1)

    def sub(self, a, b):
        return tuple((x - y) % self.p for x, y in zip(a, b))

    @lru_cache(maxsize=None)
    def mul(self, a, b):
        out = [0] * self.degree
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                power = i + j
                out[power % self.degree] += x * y * (
                    self.binomial if power >= self.degree else 1)
        return tuple(x % self.p for x in out)

    def power(self, a, n):
        value = self.one
        for _ in range(n):
            value = self.mul(value, a)
        return value

    def product(self, values):
        result = self.one
        for value in values:
            result = self.mul(result, value)
        return result

    def generator(self):
        for candidate in self.elements[2:]:
            powers = {self.power(candidate, j) for j in range(self.q - 1)}
            if len(powers) == self.q - 1:
                return candidate
        raise AssertionError('No generator')

    def curve_count(self):
        return 1 + sum(self.squares[self.product(
            self.sub(x, self.const(j)) for j in range(5))] for x in self.elements)

    def odd_normalized_count(self, d, twist):
        # x = w/(w-1), w = twist*z^d, v = y*(w-1)^3/z^((d-1)/2).
        # The resulting squarefree polynomial has degree 4*d+1 and genus 2*d.
        assert d % 2 == 1 and (self.q - 1) % d == 0
        affine = 0
        for z in self.elements:
            w = self.mul(twist, self.power(z, d))
            value = self.product([
                twist, z, self.sub(w, self.one),
                self.sub(self.const(2), w),
                self.sub(self.const(3), self.mul(self.const(2), w)),
                self.sub(self.const(4), self.mul(self.const(3), w))])
            affine += self.squares[value]
        return affine + 1  # Odd degree: one rational point at infinity.

    def even_control_count(self):
        # v = y*(z^2-1)^3/z gives a squarefree polynomial of degree eight.
        affine = 0
        over_zero = None
        for z in self.elements:
            w = self.mul(z, z)
            value = self.product([
                self.sub(w, self.one), self.sub(self.const(2), w),
                self.sub(self.const(3), self.mul(self.const(2), w)),
                self.sub(self.const(4), self.mul(self.const(3), w))])
            affine += self.squares[value]
            if z == self.zero:
                over_zero = self.squares[value]
        over_infinity = self.squares[self.const(-6)]
        return affine + over_infinity, over_zero + over_infinity


def main():
    manifest = json.loads((W / 'PRIMARY_FREEZE_MANIFEST.json').read_text())
    for row in manifest['files']:
        assert sha(B / row['path']) == row['sha256'], row['path']
    frozen = json.loads((W / 'CONTROL_RESULTS.json').read_text())
    models, compared = {}, []
    for q, degree, binomial in [(7, 1, 0), (13, 1, 0), (19, 1, 0),
                                (49, 2, 3), (343, 3, 2)]:
        models[q] = TupleField(q if degree == 1 else 7, degree, binomial)
    generators = {q: f.generator() for q, f in models.items()}
    for row in frozen['valid_covers']:
        f = models[row['q']]
        twist = f.power(generators[f.q], row['twist_exponent'])
        count = f.odd_normalized_count(row['d'], twist)
        assert count == row['Y_points'], (row, count)
        assert f.curve_count() == row['C_points']
        compared.append({'q': f.q, 'd': row['d'],
                         'twist_exponent': row['twist_exponent'],
                         'normalized_model_count': count,
                         'frozen_fibre_count': row['Y_points']})
    invalid = []
    for row in frozen['invalid_coprimality']:
        count, endpoints = models[row['q']].even_control_count()
        assert count == row['actual_Y_points']
        assert endpoints == row['points_above_P_and_Q']
        invalid.append({'q': row['q'], 'degree_eight_model_count': count,
                        'points_at_zero_and_infinity': endpoints})

    # Replay the original definitions into a separate directory, preserving seals.
    spec = importlib.util.spec_from_file_location('frozen_controls', W / 'finite_field_controls.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.ROOT = D / 'exact_replay'
    module.ROOT.mkdir(exist_ok=True)
    module.main()
    replay = json.loads((module.ROOT / 'CONTROL_RESULTS.json').read_text())
    original_timestamp, replay_timestamp = frozen.pop('at_utc'), replay.pop('at_utc')
    assert frozen == replay
    assert (W / 'FINITE_FIELD_CONTROLS.tex').read_bytes() == (module.ROOT / 'FINITE_FIELD_CONTROLS.tex').read_bytes()
    for row in manifest['files']:
        assert sha(B / row['path']) == row['sha256'], row['path']

    report = {'utc': datetime.now(timezone.utc).isoformat(), 'who': WHO,
              'program_sha256': sha(Path(__file__)),
              'worker_manifest_sha256': sha(W / 'PRIMARY_FREEZE_MANIFEST.json'),
              'scope': 'Normalized hyperelliptic equations counted by direct square-root multiplicities, compared with frozen point-fibre enumeration. Bounded controls only; no computation of section classes.',
              'valid_model_comparisons': compared,
              'invalid_coprimality_comparisons': invalid,
              'exact_replay': {'equal_except_timestamp': True,
                               'original_timestamp': original_timestamp,
                               'replay_timestamp': replay_timestamp,
                               'frozen_files_unchanged': True},
              'independent_blind_reproof_credit': False,
              'passed': True}
    (D / 'ROOT_CONTROL_COMPARISON.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps({'passed': True, 'normalized_models': len(compared),
                      'invalid_coprimality_models': len(invalid),
                      'frozen_files_unchanged': True}))


if __name__ == '__main__':
    main()
