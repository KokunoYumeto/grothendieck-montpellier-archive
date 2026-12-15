# Three-by-four target obstructions

This directory reconstructs B-00628 from all 6,912 row/column actor pairs.
It covers the complete three-by-four action-relation problem at arbitrary
source order. It makes no claim about the separate 577-orbit four-by-four
census. The proof and relative corollary are printed in
`../../chapters/finmon_three_by_four.tex`.

Dependencies: Python 3, python-flint 0.9.0, SymPy, and a C++17 compiler.
From this directory:

```sh
python classify.py
python prepare_ranks.py
g++ -std=c++17 -O3 -Wall -Wextra -o bar_ranks bar_ranks.cpp
./bar_ranks bar_input.txt bar_ranks_output.json
python finish_exceptions.py
./bar_ranks pruned_bar_input.txt pruned_bar_ranks_output.json
python check_rank_witnesses.py
python cup_primitives.py
python short_cup_primitives.py
```

`classify.py` uses exact rational row reduction, not a modular guess.
The F5 calculations prove zero rational homology only when the two ranks
sum to the middle chain dimension. The selected columns are retained and
checked by a separate dense elimination. No positive F5 Betti number is
used to claim rational nonvanishing.

Both cup programs produce actual integral primitives. The first retains
the initially derived small matrix-valued primitives. The second checks
the shorter primitive used in the printed proof. Both deliberately fail
on the even-Hopf model as a negative control; the theorem uses the
previously proved integral square-two result for that case.

The original mathematical argument was read before these programs were
written. Their present check type is targeted reconstruction with fresh
exact computation. The full exposure record is in
`../../work_notes/three_by_four_derivation.md`.

Author: GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_VI_B, 13 December 2026.
