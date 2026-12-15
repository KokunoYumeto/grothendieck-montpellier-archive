"""Reproduce the finite tables; the general quotient is proved in the text."""
from datetime import datetime, timezone
from itertools import product
from pathlib import Path
import hashlib
import json

# 0=e and 1=u are the supported F2 elements; 2=tau, 3=eta.
def add(a, b):
    if a == 3:
        return b
    if b == 3:
        return a
    if a == 2:
        return b
    if b == 2:
        return a
    return (a + b) % 2

def mul(a, b):
    if a == 3 or b == 3:
        return 3
    if a == 2 or b == 2:
        return 2
    return a * b % 2

def evaluate(a):
    return 2 if a == 3 else a

for a, b, c in product(range(4), repeat=3):
    assert add(add(a, b), c) == add(a, add(b, c))
    assert mul(mul(a, b), c) == mul(a, mul(b, c))
    assert mul(a, add(b, c)) == add(mul(a, b), mul(a, c))
    assert mul(add(a, b), c) == add(mul(a, c), mul(b, c))
for a, b in product(range(4), repeat=2):
    assert add(a, b) == add(b, a)
    assert mul(a, b) == mul(b, a)
    assert evaluate(add(a, b)) == add(evaluate(a), evaluate(b))
    assert evaluate(mul(a, b)) == mul(evaluate(a), evaluate(b))
for a in range(4):
    assert add(a, 3) == a
    assert mul(a, 3) == 3
    assert mul(a, 1) == a
for a, b in product(range(2), repeat=2):
    assert add(a, b) == (a + b) % 2
for a in range(3):
    assert add(a, 2) == a
assert 3 != 2 and evaluate(3) == evaluate(2)
order = [3, 2, 0, 1]
names = {3: "eta", 2: "tau", 0: "e", 1: "u"}
root = Path(__file__).resolve().parents[1]
out = {
    "completed_utc": datetime.now(timezone.utc).isoformat(),
    "credit": "GPT-6 Astra (OpenAI), ChatGPT Pro mode; root",
    "scope": "Source-aware reproducible replay of the four-element operation-table control. Universal normal forms are proved separately.",
    "status": "PASS",
    "ordered_triples": 64,
    "laws_per_triple": 4,
    "ordered_pairs": 16,
    "element_order": [names[a] for a in order],
    "addition": [[names[add(a, b)] for b in order] for a in order],
    "multiplication": [[names[mul(a, b)] for b in order] for a in order],
    "program_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
}
target = root / "records/C7_split_zero_nullary_controls.json"
target.write_text(json.dumps(out, indent=2) + "\n")
print(json.dumps(out, indent=2))
