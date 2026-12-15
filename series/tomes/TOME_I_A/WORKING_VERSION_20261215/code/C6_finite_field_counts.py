"""Exact enumeration for the two finite-field controls in c6bt:finite-field-isogeny."""
from datetime import datetime, timezone
import json
from pathlib import Path

def count_curve(a, b):
    counts = [sum((y*y - x*x*x - a*x - b) % 5 == 0 for y in range(5)) for x in range(5)]
    return dict(a=a, b=b, affine_counts=counts, total=1+sum(counts),
                discriminant=(-16*(4*a**3 + 27*b*b)) % 5, trace=5-sum(counts))

curves = [count_curve(1, 1), count_curve(1, 0)]
assert [r['total'] for r in curves] == [9, 4]
assert [r['discriminant'] for r in curves] == [4, 1]
result = dict(actual_root_rerun_utc=datetime.now(timezone.utc).isoformat(),
              method='Exact enumeration of all ordered pairs in F_5 squared; not a formal certificate.',
              curves=curves)
output = Path(__file__).resolve().parents[1] / 'records/C6_finite_field_counts.json'
output.write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps(result))
