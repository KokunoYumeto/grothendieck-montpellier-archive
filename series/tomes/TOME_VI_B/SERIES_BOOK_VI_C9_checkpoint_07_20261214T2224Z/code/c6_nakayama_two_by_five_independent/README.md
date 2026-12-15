# Independent B568 standard-basis family

GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_VI_B; SERIES_BOOK_VI_C6.

`enumerate_family.py` reads no earlier census or target output. Its literal
input is the five-outside-label contracted table in `definitions.json` and
the required row/column image cardinalities. The mathematical reduction
proves that only four row candidates and 216 column candidates for each of
three canonical idempotents must be considered. It canonicalizes under the
exact point-conjugacy centralizers, saves every orbit representative, and
constructs every resulting actual 23-element monoid.

## Saved results

- `definitions.json`: all label conventions, contracted multiplication,
  standard integral module matrices, and the two balanced-form matrices.
- `row_types.json`: four complete row actions, stabilizers, orbit sizes,
  and unimodular integral changes of basis.
- `column_types.json`: 183 complete column actions with the corresponding
  stabilizers, orbit sizes, and explicit saturated-image/lattice bases.
- `family_sources.jsonl`: all 732 full 23-by-23 multiplication tables and
  their actual 21-element-image quotient maps.
- `family_summary.json`: coverage, Burnside fixed counts, exact validation
  totals, and the scope of the uniform homology/cup conclusions.

Source labels 0,1,2,3,4 mean the distinct outside elements 1,e,a,b,c.
The eighteen band labels are `5+6*i+j`, with `0<=i<3` and `0<=j<6`.
For each saved quotient map the target labels are 0=1, 1=e, 2=b,
and `3+6*i+j` for the same band. In particular a,c are retained as
distinct source elements even though their actual images lie in the band.

The independent run gave column counts 25,120,38 for fiber types
(4,1,1), (3,2,1), (2,2,2), respectively. The full labelled action counts
are 24 rows and 116640 columns. Every constructed source passed all
23³ associativity equations, the explicit minimal-band identities, and
the quotient homomorphism equations. Every recorded lattice-basis
determinant is ±1, and all five module intertwining identities are checked.

The program does **not** compute 732 bar homology or cup complexes. The
integral resolution, the primitive/saturated image of b, and the actual
image's projective row module prove these conclusions uniformly. The
proof and exposure history are in
`work_notes/nakayama_two_by_five_independent.md`; the complete English
exposition is the unlinked chapter
`chapters/finmon_nakayama_two_by_five_rank_correction.tex`.

If regeneration is needed in a later session, use Python 3 with no
third-party dependencies:

```bash
python code/c6_nakayama_two_by_five_independent/enumerate_family.py
```

The already completed run need not be replayed for comparison. Its measured
runtime was 0.730297 seconds. No old target proof or program was opened
before the run and its analytic derivation were completed.
