# Independent coverage of the eight 20-element action images

This program takes only `../c6_rank_two/rank_two_eight_images_definition.json`
as mathematical input. It exhausts all monoids with one of those action
images, the specified 4-by-4 minimal band, and at most 22 elements. Extra
elements may have any of the 20 profiles, including the identity or a
constant pair. The mathematical coverage argument is in
`../../work_notes/rank_two_eight_independent.md`.

Dependencies: Python 3, python-flint 0.9.0, and a C++17 compiler. All matrix
ranks are computed over Q with `flint.fmpz_mat.rank`; no positive Betti
number over a finite field is used as evidence for rational nonvanishing.

From this directory, the complete fresh calculation is:

```sh
python prepare.py
g++ -std=c++17 -O3 -Wall -Wextra -o enumerate enumerate.cpp
./enumerate neutral_tables.txt lift_tables.txt lift_counts.csv
python check_homology.py --low-only
python check_high_homology.py --fresh
python summarize.py
```

The high-degree stage uses four worker processes. Without `--fresh`, it
can resume this run's existing outputs; use `--fresh` after changing an
input. The saved base-only and first high-degree outputs record preliminary
checks actually performed in this run and are unnecessary for a fresh run.

The actual result is 15404 labelled tables, reducing to 2986 literal
contracted-algebra/module data. All have H3(Q)>0 or H5(Q)>0. The output
`lift_homology_output.json` supplies exact ranks and all covered table
numbers. A missing H5 value means H3 was already positive. The summary
also includes explicit associative witnesses showing why identity and band
profiles cannot be omitted.

Author: GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_VI_B, 13 December 2026.
