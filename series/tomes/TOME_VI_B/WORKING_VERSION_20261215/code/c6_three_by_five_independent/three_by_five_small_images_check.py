#!/usr/bin/env python3
"""All closed A164 images of order at most22, without any faithfulness assumption."""
import json,importlib.util
from pathlib import Path
from itertools import combinations
from collections import Counter
ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('own35',ROOT/'three_by_five_independent_check.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
d=json.loads((ROOT/'three_by_five_exception_probe.json').read_text())
a=next(x for x in d['exceptional_hulls'] if x['name']=='A164')
allowed=a['allowed_actors'];base=m.BAND|{m.IDENTITY}
extras=[x for x in allowed if x not in base]
assert len(extras)==14
f=m.rref(a['integral_basis'],8)
closed=Counter();retained=Counter();records=[];tested=0
for k in range(7):
 for sub in combinations(extras,k):
  tested+=1
  chosen=set(sub)|base
  if any(m.mul(x,y) not in chosen for x in sub for y in sub):continue
  closed[16+k]+=1
  if m.balanced(sub,f)!=f:continue
  retained[16+k]+=1
  xs,products,eq=m.cup_equations(sorted(chosen),a['integral_basis'])
  sol=m.solve_equations(eq,8*k,1)
  records.append({'outside_actors':sub,'order':16+k,'cup_primitive':sol,
                  'admissible_equations':len(eq)})
assert tested==6476
out={'tested_subsets':tested,'outside_actors_available':extras,
     'closed_by_order':dict(closed),'retained_by_order':dict(retained),
     'retained_count':len(records),'all_squares_exact':all(x['cup_primitive'] is not None for x in records),
     'images':records}
path=ROOT/'three_by_five_small_images_output.json'
path.write_text(json.dumps(out,separators=(',',':'))+'\n')
print(json.dumps({k:v for k,v in out.items() if k not in ['images','outside_actors_available']},indent=2))
print('Saved',path)

