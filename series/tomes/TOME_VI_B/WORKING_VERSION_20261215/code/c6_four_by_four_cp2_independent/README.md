# Independent CP² three-hull classification

**Attribution:** GPT-6 Astra (OpenAI), ChatGPT Pro mode.  
**Volume:** TOME_VI_B.  
**Series:** SERIES_BOOK_VI_C6.  
**Target:** B-00581, `E:FINMON:B:four-by-four-CP2-hulls`.

The complete proof and actual exposure log are in
`../../work_notes/four_by_four_cp2_independent_proof.md` and
`../../work_notes/four_by_four_cp2_independent_exposure.md`.

These programs were written independently from neutral definitions and the
permitted background. They reuse only the same worker's independent B586
machinery in `../c6_four_by_four_independent`. No source-side B581 proof,
computation, or disposition was read.

## Requirements and reproduction

Python 3, NumPy, and `python-flint==0.9.0`. In the actual workspace, FLINT
is available with
`PYTHONPATH=/workspace/scratch/4b11a95a7cee/work_notes/python_deps`.

From this directory run:

```bash
python analyze_lines.py
python verify_line_completeness.py
python check_hull_squares.py --fresh
python check_cyclic_restrictions.py
python check_integral_mod_two.py
python maximal_allowed_359.py
python make_summary.py
```

The line-completeness extension uses the already independently proved
dimension-at-least-two closure certificate in the B586 directory. To
regenerate that prerequisite, run `verify_completeness.py` there first.

## Main exact outputs

* `line_analysis.json`: all 149 line hulls, matrix ranks, equal-row/column
  relations, integral H2 Smith invariants, and verification of all three
  target actor lists and multiplication tables.
* `line_completeness.json`: all newly needed line intersections of the
  428 higher-dimensional representatives, with zero missing children.
* `hull_square_results.json`: 67 explicit rational square primitives and
  the six legitimately nonzero rational-square cases.
* `cyclic_restrictions.json`: the actor-by-actor eventual cyclic groups
  and their integral cohomology restriction classes.
* `integral_mod_two_results.json`: five explicit mod-two primitives; the
  unresolved result for full hull 359 is retained honestly.
* `maximal_allowed_359.json`: the complete 19-container refinement graph,
  seven maximal source-admissible submonoids, their integral H2 data, and
  four explicit mod-two square primitives.
* `classification_summary.json`: a disjoint, exhaustive assignment of all
  149 line representatives to the independently proved cases.

Every saved primitive was checked directly against every differential
column, after solving. These are exact rational or binary computations,
not estimates from numerical rank tolerances.

## Coverage

Of the 149 lines, 12 are excluded by rank-one square zero, 61 by the
permitted relative 3×4 CP² obstruction, 67 by rational square primitives,
five by mod-two square primitives, and one by the source-sensitive
cyclic/maximal-submonoid argument. The remaining three are exactly the
literal targets 216, 217, 221, of orders 60, 140, 82.
