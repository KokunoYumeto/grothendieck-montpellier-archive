# Independent actual six-row census

GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_VI_B; SERIES_BOOK_VI_C6.

Definitions and complete proof are in
`work_notes/six_row_census_independent.md`,
`work_notes/six_row_census_independent_proof.md`, and
`work_notes/six_row_census_independent_exposure.md`.

The programs contain no expected family counts and read no source census.

## Programs and saved mathematical data

* `row_actions.py` derives the 13 augmentation matrices from all 27 literal
  three-point transformations. `row_actions.json` includes every matrix's
  transformation lifts and its multiplication table; `row_actions.txt` is the
  compact C++ input.
* `enumerate_pairs.cpp` exhausts actual seven-element zero monoids with unit
  group 1 or C2 and a full triangular homomorphism into that matrix monoid.
  It canonically quotients actual monoid isomorphisms and rational module
  isomorphisms. `pairs.jsonl` saves all 17,917 pairs and
  `enumeration_counts.json` the complete branch totals.
* `classify_pairs.py` uses exact rational FLINT arithmetic to identify the
  four structures. `survivors.jsonl` contains all 472 canonical surviving
  pairs and literal radical/corner witnesses. `classification_counts.json`
  contains every disposition and the unit-group breakdown.
* `monoids_without_row_gate.jsonl` and its counts JSON are the completed
  diagnostic enumeration of 17,129 actual monoids with unit-group order 1 or
  2, without row representations. No further algebraic computation was run
  on this diagnostic. Its reused count keys say `rational_module_pairs`, but
  the explicit mode field and the row schema identify actual monoids only.

## Reproduction

Requirements: Python 3, python-flint 0.9.0, and a C++20 compiler. From the tome
root, the main computation is:

```sh
python code/c6_six_row_census_independent/row_actions.py
g++ -std=c++20 -O3 -Wall -Wextra -o /tmp/c6_six_row_enumerate code/c6_six_row_census_independent/enumerate_pairs.cpp
/tmp/c6_six_row_enumerate code/c6_six_row_census_independent/row_actions.txt code/c6_six_row_census_independent/pairs.jsonl code/c6_six_row_census_independent/enumeration_counts.json
python code/c6_six_row_census_independent/classify_pairs.py
```

In the recorded workspace, FLINT was found by setting
`PYTHONPATH=/workspace/scratch/4b11a95a7cee/work_notes/python_deps` for the final
Python command. No compiled executable is needed as a retained artifact.

The actual main-run times were 5.74831 seconds for the table/module census and
4.765415 seconds for exact rational classification. To reproduce the separate
already-saved diagnostic, supply its output names and the additional option
`--all-monoids` to the enumerator. That run took 32.6875 seconds. Its unit-group
restriction is the same proved restriction, so it is not an enumeration of
monoids with arbitrary larger unit groups.

The canonical surviving counts are **209,172,76,15**. The originally supplied
**280,178,104,20** refer to a subsequently disclosed redundant source-index
convention, not this equivalence. No source list has yet been read or compared.
