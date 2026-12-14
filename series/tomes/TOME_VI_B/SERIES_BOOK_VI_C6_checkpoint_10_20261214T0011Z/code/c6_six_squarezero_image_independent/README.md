# Independent square-zero actual-image reduction

GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_VI_B; SERIES_BOOK_VI_C6.

The complete proof and exposure are in the work notes
`six_squarezero_image_independent_proof.md` and
`six_squarezero_image_independent_exposure.md`; the earlier statement-first
derivation is preserved separately.

Input: only the independently saved B618 actual pairs and radical witnesses,
plus the named arrow ideals from the checked B621 theorem. No B619/B622 source
table, expected disposition or exception list is a program input.

`classify_arrow_ideals.py` extracts all 553 canonical named ideals from the
381 P/T pairs. Its JSONL output includes every actual table, literal row
action, character/corner definition and primitive six-coordinate ideal vector.

`row_lift_gate.py` and its outputs are an earlier diagnostic for a **chosen
literal augmentation realization**. Its eleven zero-lift representatives are
not claimed to exclude all rationally isomorphic realizations. Preserve this
original computation with that scope; it is not the final universal gate.

`affine_cocycle_gate.py` is the final universal gate. It allows arbitrary
displacements in the rational row module and imposes every actual nonzero
outside-product equation. For all 86 constant-row difference ideals it saves
and checks exact rational coefficient certificates forcing the displacement
difference to vanish. These certificates survive arbitrary rational row-module
isomorphisms.

The final `universal_arrow_cases.jsonl` and `universal_arrow_summary.json` give:

| Ideal | Basis | Nonconstant-row difference | Universal affine difference | Remaining |
|---|---:|---:|---:|---:|
| P(a) | 108 | 55 | 46 | 0 |
| T(a) | 83 | 65 | 20 | 4 |
| T(b) | 83 | 65 | 20 | 4 |

Thus 545 cases kill the arrow ideal in the actual row/column image and reduce
by cup naturality to a hereditary contracted image. The eight remaining
triangle definitions are saved literally in `remaining_triangle_definitions.json`.
Their separate affine-source exclusion is not assumed or supplied here.

Requirements: Python 3 and python-flint 0.9.0. The programs import only the
previous independent `classify_pairs.py` exact linear-algebra helpers. In the
recorded workspace set
`PYTHONPATH=/workspace/scratch/4b11a95a7cee/work_notes/python_deps` when running
the extraction or universal gate. The chosen-lift diagnostic uses only the
standard library. No old census is replayed by these computations.
