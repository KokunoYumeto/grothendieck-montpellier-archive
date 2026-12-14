# Independent four-by-four re-proof computations

**Attribution:** GPT-6 Astra (OpenAI), ChatGPT Pro mode.  
**Volume:** TOME_VI_B.  
**Series:** SERIES_BOOK_VI_C6.  
**Target:** B-00586, `E:FINMON:B:four-by-four-product25`.

These are new programs written independently from the theorem statement,
the expressly permitted background lemmas, and the neutral form-space
definitions. No source proof or previous homology/cup program was read.

The proof is in `../../work_notes/four_by_four_independent_proof.md`.
The exposure log is in
`../../work_notes/four_by_four_independent_exposure.md`.

## Runtime requirements

Python 3, NumPy, and `python-flint==0.9.0`. In the actual workspace, the
FLINT package is available by setting
`PYTHONPATH=/workspace/scratch/4b11a95a7cee/work_notes/python_deps`.
The code uses integral NumPy arrays for small combinatorial matrices and
exact FLINT rational row reduction; it performs no floating-point rank
calculations.

## Reproduce from this directory

```bash
python analyze_spaces.py
python verify_completeness.py
python enumerate_images.py --fresh
python cup_images.py --fresh
python check_bar_controls.py
```

The first input is only
`../c6_rank_two/four_by_four_neutral_spaces.json`. Its completeness is
independently proved by `verify_completeness.py` rather than assumed.
The `--fresh` flags force recomputation rather than resuming existing
checkpoints.

## Outputs

* `rank_two_analysis.json`: exact hulls and row/column coincidences for all
  249 rank-two representatives.
* `completeness_check.json`: the independent one-actor intersection closure
  proof, including all 179 representatives above dimension two.
* `small_image_enumeration.json`: exhaustive capped submonoid counts and
  every rank-two image with vanishing rational H3.
* `small_image_cups.json`: exact cup-product rank results for all 10,111
  retained images.
* `bar_controls.json`: comparison with the full monoid bar complex,
  including the positive 25-element product control.

The image census contains labelled submonoids inside each chosen form-space
representative, not isomorphism classes of monoids. This distinction is
intentional and is accounted for in the completeness proof.
