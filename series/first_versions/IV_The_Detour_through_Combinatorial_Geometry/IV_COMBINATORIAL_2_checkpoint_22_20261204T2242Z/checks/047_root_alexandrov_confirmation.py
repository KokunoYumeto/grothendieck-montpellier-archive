"""Independent exact check of the bounded Alexandrov v1 p. 7 display."""
from fractions import Fraction
from pathlib import Path
import hashlib
import json


def ceil(q):
    return -((-q.numerator) // q.denominator)


source = Path('external_sources/maps_047/Alexandrov2023v1.pdf')
assert hashlib.sha256(source.read_bytes()).hexdigest() == '246c4eef58f0ff1f5241ff3b878130b2ff643e30ed77cb0be3bd862be2d34dc4'
records = []
six = ceil(Fraction(27 * 2, 2 * (6 - 1)))
assert six == 6
records.append({'check': 'preceding six-dimensional incidence bound', 'exact': six, 'passed': True})
literal = ceil(Fraction(46 * 4, 2 * (7 - 1)))
assert literal == 16 and literal != 23
records.append({'check': 'literal printed multiplier gives 16, not 23', 'exact': literal, 'passed': True})
repaired = ceil(Fraction(46 * six, 2 * (7 - 1)))
assert repaired == 23
records.append({'check': 'preceding proved lower bound repairs multiplier', 'exact': repaired, 'passed': True})
report = {'reviewer': 'root', 'independent_of': 'maps_writer certificate', 'source_sha256': hashlib.sha256(source.read_bytes()).hexdigest(), 'records': records, 'scope': 'Literal local equality only; no counterexample to the asserted lower bound or main theorem.'}
Path('book/checks/047_root_alexandrov_confirmation.json').write_text(json.dumps(report, indent=2) + '\n')
print(json.dumps(report))
