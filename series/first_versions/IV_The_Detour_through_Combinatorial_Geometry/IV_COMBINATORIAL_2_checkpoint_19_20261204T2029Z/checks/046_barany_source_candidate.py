"""Exact rational upper bounds for a source-only numerical candidate.

No assertion here refutes the packing theorem.  The witness concerns the
standalone triangle estimate in Barany--Dolbilin (1988), Lemma 1, p. 108.
"""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import json

records = []
root3_lower = Q(1732050807, 10**9)
assert root3_lower**2 < 3
for delta in (Q(1, 10), Q(99, 1000)):
    # Alternating-series upper bounds; the next omitted terms are negative.
    cos_upper = sum((-1)**k * delta**(2*k) / factorial(2*k)
                    for k in range(5))
    sin_upper = sum((-1)**k * delta**(2*k+1) / factorial(2*k+1)
                    for k in range(3))
    assert 0 < delta <= Q(1, 10) and cos_upper < 1
    # Area = sin(pi/3+delta)/2, so the excess over the printed lower bound is
    # sqrt(3)(cos(delta)-1)/4 + sin(delta)/4 - (229/1000) delta.
    upper_gap = root3_lower * (cos_upper-1)/4 + sin_upper/4 - Q(229,1000)*delta
    assert upper_gap < 0
    records.append({'delta':str(delta), 'upper_bound_for_area_minus_printed_bound':str(upper_gap),
                    'decimal_upper_bound':float(upper_gap),'status':'PASS'})
# A conservative 11/50 coefficient suffices for the source's later comparison:
# positive delta: 1/4-delta/4 >= 9/40 > 11/50;
# negative delta: 1/2-|delta| >= 2/5 > 11/50.
assert Q(9,40) > Q(11,50) and Q(2,5) > Q(11,50)
assert Q(11,50)/Q(565,1000) > Q(3,10)
records.append({'claim':'conservative triangle coefficient 11/50 preserves the later 0.3 angle-sum contradiction', 'status':'PASS'})
out=Path(__file__).with_suffix('.json')
out.write_text(json.dumps({'scope':'source-only; no theorem refutation','records':records},indent=2))
print(json.dumps({'records':len(records),'status':'PASS','output':str(out)}))
