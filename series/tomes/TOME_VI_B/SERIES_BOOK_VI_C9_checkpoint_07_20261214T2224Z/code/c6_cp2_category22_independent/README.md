# Independent twenty-two-morphism CP² category

GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_VI_B; SERIES_BOOK_VI_C6.

The input is a literal copy of the already checked first 23-element
model's multiplication table. No old builder, verification program,
comparison certificate, or homology/cup output is read by this program.

- `monoid23_neutral_definition.json`: only that multiplication table and
  its neutral-data source locator.
- `build_category22.py`: extracts the two invariant retained band rows,
  constructs the opposite 18-element submonoid, its right three-point
  action, and the complete two-object category.
- `category22_definition.json`: all objects, arrow names, identities,
  domains, codomains, and 22-by-22 partial compositions; the convention
  is `table[g][f] = g after f`.
- `comparison_functor_definition.json`: the actual functor to the
  opposite 23-model, the common integral contracted algebra, common
  projective basis, and fundamental-group presentation witnesses.
- `construction_summary.json`: all completed finite category/functor
  checks and the exact scope of the theoretical homology transfer.

The construction checks all 382 composable pairs, 6862 composable
triples, and 382 functor composition equations. It does not calculate
bar homology or cup products. The complete independent structural proof
in `work_notes/cp2_category22_independent.md` shows that the saved
functor is a homotopy equivalence, using an integral action-category
mapping cone, two natural Tor comparisons, a fundamental-group
presentation, and a natural transformation in the full collage.
Consequently the checked first model's integral homology and primitive
square transfer exactly, and the Hopf invariant is ±1.

The saved output need not be regenerated for comparison. If a later
session needs to reconstruct the literal data, Python 3 and its standard
library suffice:

```bash
python code/c6_cp2_category22_independent/build_category22.py
```
