#!/usr/bin/env python3
"""Finite exact controls of grid-edge doubling and its stated slope scope."""
from fractions import Fraction as Q
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json

DELTA=Q(2,3)
BASE=None

def quotient(x,start):
    coordinate=x/DELTA-start
    k=coordinate.numerator//coordinate.denominator
    t=coordinate-k
    return BASE if not t else (k,t)

def double(point):
    if point is BASE:return BASE
    k,t=point;u=(2*t)%1
    return BASE if not u else (k,u)

def image(point,start,target_start,slope,translation):
    if point is BASE:return BASE
    k,t=point
    x=DELTA*(start+k+t)
    return quotient(slope*x+DELTA*translation,target_start)

maps=edges=point_checks=0
for start in range(-2,3):
 for target_start in range(-2,3):
  for n in range(5):
   for m in range(5):
    for slope in [-1,0,1]:
     for translation in range(-6,7):
      ends=[slope*start+translation,slope*(start+n)+translation]
      if min(ends)<target_start or max(ends)>target_start+m:continue
      maps+=1
      for k in range(n):
       y0=slope*(start+k)+translation
       y1=slope*(start+k+1)+translation
       assert abs(y1-y0) in (0,1)
       edges+=1
       for j in range(1,16):
        z=(k,Q(j,16))
        assert image(double(z),start,target_start,slope,translation)==double(image(z,start,target_start,slope,translation))
        point_checks+=1

# Literal one-source-object known cases: interval/grid quotients have k
# circle edges and a single vertex; the reduced cellular differential is0.
known=[]
for k in range(5):
 known.append({'grid_vertices':k+1,'quotient_circle_edges':k,'reduced_C0':0,
               'reduced_C1_rank':k,'higher_cells':0,'doubling_C1_scalar':2})

# Omitted slope2: image of the source edge is the two-edge word ab.
source_then_map=('a','b','a','b')
map_then_target=('a','a','b','b')
assert source_then_map!=map_then_target
z=(0,Q(3,8))
left=image(double(z),0,0,2,0)
right=double(image(z,0,0,2,0))
assert left!=right
out=Path(__file__).resolve().parents[1]/'work_notes/c7_grid_interval_controls.json'
assert not out.exists()
report={'executed_at_utc':datetime.now(timezone.utc).isoformat(),
 'program_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 'delta':str(DELTA),'labelled_affine_map_cases':maps,'elementary_edge_cases':edges,
 'exact_rational_naturality_checks':point_checks,'known_trivial_source_cases':known,
 'adverse_slope_two':{'source_doubling_then_map_word':list(source_then_map),
  'map_then_target_doubling_word':list(map_then_target),
  'source_parameter':'3/8','first_point':[left[0],str(left[1])],
  'second_point':[right[0],str(right[1])],'strict_naturality_failed':True},
 'scope':'Finite definition-based controls only: lengths0..4, grid origins−2..2, translations−6..6 and the stated slopes. All diagrams, all grid sizes and all degrees are covered by the written proof. The slope2 failure is a failure of this naturality construction outside the hypotheses, not a counterexample to the exact theorem.'}
out.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
