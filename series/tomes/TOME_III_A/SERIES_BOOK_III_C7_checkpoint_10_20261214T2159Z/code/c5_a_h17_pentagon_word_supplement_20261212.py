"""Check the remaining convention-specific finite pentagon words.

This supplements the root program after comparison with the worker's result
tables. No worker control source code has been read or imported.
"""
from pathlib import Path
from datetime import datetime, timezone
import argparse, hashlib, importlib.util, json

source = Path(__file__).with_name('c5_a_h17_four_strand_control_20261212.py')
assert hashlib.sha256(source.read_bytes()).hexdigest() == '5269c35ce97d9d34d5630e0ced21baf0417b7c6ac48b03515cb14d8b4c5e9514'
spec = importlib.util.spec_from_file_location('root_finite_words', source)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

c1, a, c3 = (1,), (2,), (3,)
delta, b = (1, 2, 3, 1, 2, 1), (1, 3)
L, R = c1 + a * 2 + c1, c3 + a * 2 + c3
A12, A13 = c1 * 2, a + c1 * 2 + m.inverse(a)
A23, A24, A34 = a * 2, c3 + a * 2 + m.inverse(c3), c3 * 2
tests = [
    ('half twist exchanges the two cabled generators', delta + L + m.inverse(delta), R),
    ('left product in the pentagon convention', L, A12 + A13),
    ('right product in the pentagon convention', R, A24 + A34),
    ('other pentagon argument centralizes the last half twist', A23 + A24 + c3, c3 + A23 + A24),
]
positives = []
for name, left, right in tests:
    assert m.artin(4, left) == m.artin(4, right), name
    positives.append(name)
E = a + b * 2 + m.inverse(a)
negatives = {
    'identify left and right cabled generators': m.artin(4, L) == m.artin(4, R),
    'omit the square in the half twist expression': m.artin(4, delta) == m.artin(4, a + b),
    'wrong second-deletion Schreier image': m.equal_mod_braid_center(m.delete_by_paths(4, E, 2), (2, 2)),
    'erase the nontrivial fourth-deletion peripheral': m.equal_mod_braid_center(m.delete_by_paths(4, L, 4), ()),
}
assert not any(negatives.values())
parser = argparse.ArgumentParser()
parser.add_argument('--output', type=Path, required=True)
args = parser.parse_args()
assert not args.output.exists()
r = {'identity': m.IDENTITY, 'executed_at_utc': datetime.now(timezone.utc).isoformat(),
     'code_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
     'base_code_sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
     'passed': positives, 'negative_controls': negatives,
     'scope': 'Four additional finite braid-word convention checks and four required negative controls; no arbitrary profinite identity certified.',
     'worker_control_source_read': False, 'canonical_status_change': False}
with args.output.open('x') as stream:
    stream.write(json.dumps(r, indent=2) + '\n')
print(json.dumps(r, indent=2))
