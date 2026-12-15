"""Exact rational witnesses for the displayed point classifier's boundary branch.

This is a branch-equivalent implementation with fresh names, not a quotation
of the source program.  The correction adds an inclusive segment test.
"""
from fractions import Fraction as F
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

def classify(vertices, point, corrected=False):
    parity = -1
    trace = []
    for index, first in enumerate(vertices):
        second = vertices[(index + 1) % len(vertices)]
        cross = ((first[0]-point[0])*(second[1]-point[1])
                 -(first[1]-point[1])*(second[0]-point[0]))
        on_segment = (
            cross == 0
            and min(first[0],second[0]) <= point[0] <= max(first[0],second[0])
            and min(first[1],second[1]) <= point[1] <= max(first[1],second[1])
        )
        descending = second[0] <= point[0] < first[0]
        ascending = first[0] <= point[0] < second[0]
        trace.append(dict(edge=index, determinant=str(cross),
                          on_segment=on_segment, descending=descending,
                          ascending=ascending))
        if corrected and on_segment:
            return 0, trace
        if descending:
            if cross > 0:
                parity = -parity
            elif cross == 0:
                return 0, trace
        elif ascending:
            if cross < 0:
                parity = -parity
            elif cross == 0:
                return 0, trace
    return parity, trace

start = datetime.now(timezone.utc)
triangle = [(F(0),F(0)),(F(2),F(1)),(F(1),F(3))]
square = [(F(0),F(0)),(F(1),F(0)),(F(1),F(1)),(F(0),F(1))]
cases = [
    ("unique_rightmost_vertex",triangle,(F(2),F(1)),-1),
    ("left_vertical_side",square,(F(0),F(1,2)),1),
    ("right_vertical_side",square,(F(1),F(1,2)),-1),
]
results = []
for name, polygon, point, expected_literal in cases:
    literal, trace = classify(polygon,point)
    corrected, repaired_trace = classify(polygon,point,True)
    assert literal == expected_literal
    assert corrected == 0
    assert any(row["on_segment"] for row in trace)
    results.append(dict(name=name,vertices=[[str(x),str(y)] for x,y in polygon],
                        query=[str(x) for x in point],
                        geometrically_on_boundary=True,literal_output=literal,
                        corrected_output=corrected,literal_trace=trace))
for point, expected in [((F(1,2),F(1,2)),1),((F(2),F(1,2)),-1)]:
    assert classify(square,point)[0] == expected
    assert classify(square,point,True)[0] == expected

result = {
    "started_utc":start.isoformat(),
    "completed_utc":datetime.now(timezone.utc).isoformat(),
    "program_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "source_url":"https://jeffe.cs.illinois.edu/teaching/comptop/2023/notes/01-simple-polygons.html",
    "scope":"Three exact boundary witnesses and two nonboundary controls; no global computational certification.",
    "arithmetic":"fractions.Fraction; no rounding",
    "cases":results,
    "all_assertions_passed":True,
}
Path(__file__).with_suffix(".json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps(result,indent=2))
