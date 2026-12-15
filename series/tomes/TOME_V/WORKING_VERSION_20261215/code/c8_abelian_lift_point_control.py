"""Exact finite arithmetic for the explicit F5 product; no geometric proof claim."""
from pathlib import Path
from fractions import Fraction
from datetime import datetime, timezone
import hashlib, json

p = 5
results = []
for name, a, b in [('E1', -1, 0), ('E2', 1, 1)]:
    fibers = []
    for x in range(p):
        rhs = (x ** 3 + a * x + b) % p
        ys = [y for y in range(p) if (y * y - rhs) % p == 0]
        fibers.append(dict(x=x, rhs=rhs, y=ys, count=len(ys)))
    count = 1 + sum(r['count'] for r in fibers)
    trace = p + 1 - count
    discriminant = -16 * (4 * a ** 3 + 27 * b ** 2)
    ratio_trace = Fraction(trace * trace, p) - 2
    results.append(dict(name=name, coefficients=[a, b], discriminant=discriminant,
                        discriminant_mod_p=discriminant % p, fibers=fibers,
                        points_including_infinity=count, frobenius_trace=trace,
                        characteristic_polynomial=[1, -trace, p],
                        characteristic_discriminant=trace * trace - 4 * p,
                        ratio_trace=str(ratio_trace), ratio_trace_nonintegral=ratio_trace.denominator != 1))
assert [r['points_including_infinity'] for r in results] == [8, 9]
assert [r['characteristic_discriminant'] for r in results] == [-16, -11]
assert all(r['discriminant_mod_p'] != 0 and r['ratio_trace_nonintegral'] for r in results)
record = dict(utc=datetime.now(timezone.utc).isoformat(),
              credit='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_V; SERIES_BOOK_V_C8; /root',
              program_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              method='Exhaustive pairs (x,y) in F5; integer discriminants and exact rational root-ratio traces.',
              independently_reexecuted=False, results=results,
              scope='Finite arithmetic only. Geometric Hom vanishing, crystalline duality and algebraic nonexistence are established by the written proof, not this program.')
out = Path(__file__).resolve().parents[1] / 'records/work_in_progress/c8_abelian_lift_point_control.json'
assert not out.exists()
out.write_text(json.dumps(record, indent=2) + '\n')
print(json.dumps(record, indent=2))
