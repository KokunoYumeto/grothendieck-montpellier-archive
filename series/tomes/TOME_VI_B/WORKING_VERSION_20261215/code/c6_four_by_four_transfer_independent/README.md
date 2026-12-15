# Independent four-by-four finite-target transfer

**Attribution:** GPT-6 Astra (OpenAI), ChatGPT Pro mode.  
**Volume:** TOME_VI_B.  
**Series:** SERIES_BOOK_VI_C6.  
**Target:** B-00583, `E:FINMON:B:four-by-four-finite-target-transfer`.

The proof, exact background bridge, and exposure log are in the matching
`../../work_notes/four_by_four_transfer_independent*.md` files.

This census assumes no finite CW type for the source or image and imposes
no torsion-free H2 filter. It retains the full nonfaithful-source scope
through the integral H2-isomorphism and H3-surjection of the faithful action
quotient. The local cyclic actor exclusions use the given vanishing of
integral degree-two restrictions on the original source.

## Runtime and reproduction

Python 3, NumPy, and `python-flint==0.9.0` are required. The actual workspace
uses `PYTHONPATH=/workspace/scratch/4b11a95a7cee/work_notes/python_deps`.
The programs reuse only this worker's earlier independent B581 and B586
helpers in the sibling `c6_four_by_four_cp2_independent` and
`c6_four_by_four_independent` directories.

From this directory run:

```bash
python enumerate_small_targets.py --target 216
python enumerate_small_targets.py --target 217
python enumerate_small_targets.py --target 221
python make_summary.py
```

The three independent target commands may be run concurrently; this was
done in the actual calculation. They enumerate every closed subset with
at most six nonconstant nonidentity actors, reject forced forbidden actors,
retain rational H²-rank one and H3=0, and produce exact square primitives.

## Outputs and scope

Each `target_N_census.json` records its actual actor filter, complete closed
set counts by order and degree-two rank, rational H3 histogram, every
retained image, integral H2 Smith diagnostics, and explicit rational or
binary square primitives. Every primitive is checked on every column of
the corresponding differential after solving. `census_summary.json`
collects the three complete outputs and asserts that no original case
remains unclosed.

Cup primitives are calculated only after the H3=0 filter. Therefore the
outputs must not be used to claim an obstruction for an H3-positive image
unless some separate saved certificate actually covers it. In particular,
a later proposed strengthening without H3=0 is separate from the original
statement checked here.
