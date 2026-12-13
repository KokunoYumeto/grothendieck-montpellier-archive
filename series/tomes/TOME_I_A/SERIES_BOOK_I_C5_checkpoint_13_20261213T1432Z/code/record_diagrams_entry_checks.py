#!/usr/bin/env python3
"""Record check scope for exact current statements, without editing inventory."""
import csv
import hashlib
import json
from pathlib import Path

base = Path('SERIES_BOOK_I/TOME_I_A')
source = Path('inputs/TOME_I_A/volumes/VOL_III_D_SCHEMES/VOL_III_D_SCHEMES_papers_stage2/papers/diagrams/VOL_III_D_SCHEMES_papers_diagrams.tex')
sha = hashlib.sha256(source.read_bytes()).hexdigest()
assert sha == '54e9ee06b1d7cf1722652b16dd7eba8e6cd632675a0dc28c49e2bda5848f1741'
checks = {
    'theorem-coinduction': 'A: exact action/adjunction, injective argument, natural signed coinduced contraction; source-aware proof reading',
    'theorem-ordinary': 'B: both unbounded canonical comparisons; direct-sum first resolution, product second resolution, K-injective and totalization checks',
    'theorem-mixed': 'C: source-aware full proof plus separate root frozen statement-driven reconstruction reviewed; exact product signs and module spectral sequence checked',
    'theorem-images': 'D: bounded lifting, bounded-below telescope, derived left adjoints and upper-bound truncation-unit argument; no left-completeness assumption',
    'lemma-exact-nerves': 'Created kernels/cokernels and exact colimits; both abelian full-faithfulness and endpoint image conditions checked',
    'lemma-coinduction': 'Last-edge canonical evaluation, repeated-vertex unit and degree-two cocycle; explicit U dashv Q checked',
    'lemma-injectives': 'Enough injectives, coinduced summands, underlying injectives under (I), exact-adjoint converse checked',
    'lemma-contraction': 'Signed last-vertex degeneracy and naturality in both arguments checked',
    'example-point': 'Both explicit low-degree contraction calculations checked; not a computational substitute for general proof',
    'lemma-evaluation-adjoints': 'Direct-sum first left adjoint and finite-product opposite right adjoint checked',
    'proposition-first-resolution': 'Weak-string differential, append-final-vertex contraction, relative Ext acyclicity and signs checked',
    'proposition-second-resolution': 'Final-coefficient weak-string product, prepend-zero contraction, injectivity and coface identification checked',
    'corollary-Ext': 'Deduction from both checked resolutions and coinduced contraction',
    'lemma-relative-comparison': 'Bounded dimension shifting and finite-diagonal comparison checked, with boundedness retained',
    'lemma-derived-limit': 'Covariant projective representable resolution, K-projectivity, arbitrary-unbounded product total and signs checked',
    'lemma-mixed-model': 'Exact evaluation adjoint and levelwise K-injective homotopy-equivalence comparison checked',
    'proposition-mixed-bounded': 'Canonical zero-column augmentation and finite-diagonal totalization checked; Illusie VI 8.4.8 antecedent identified',
    'lemma-unbounded-adjoints': 'Induction exactness, generator, Grothendieck categories and exact adjoints preserving K-injectives checked; Illusie human source inspected',
    'lemma-unbounded-product': 'Finite-column quotient tower, degreewise surjectivity and cone of 1-shift checked over Ab',
    'lemma-essential-image': 'Finite truncation induction with explicit cone and connecting-morphism signs checked',
    'proposition-diagram-unbounded-images': 'Both explicit derived left adjoints, finite-column filtered-union exactness and Hom adjunction checks',
    'lemma-diagram-restricted-mate': 'Iteration of canonical one-sided mate on final-vertex coefficients; homotopy-equivalent K-injective extension; no arbitrary-coefficient opposite mate',
}
statements = []
for line in (base / 'records/PAPER_STATEMENTS.jsonl').open():
    item = json.loads(line)
    if item['whole_file_sha256'] == sha and item['label'] in checks:
        statements.append(item)
assert len(statements) == len(checks) == 22
rows = []
for item in statements:
    # The current statement is matched to its own label. Other inherited aliases
    # are visible as metadata but are not silently granted the same verdict.
    own = [x for x in item['row_ids'] if x.endswith(':' + item['label'])]
    assert len(own) == 1, item
    evidence = 'records/independent/DIAGRAMS_SOURCE_REVIEW.md'
    if item['label'] == 'theorem-mixed':
        evidence += '; records/independent/DIAGRAMS_MIXED_ROOT_REPROOF.md; records/independent/DIAGRAMS_MIXED_REVIEW_BY_SOURCES.md'
    rows.append({
        'inventory_id': own[0], 'label': item['label'],
        'current_source_sha256': sha, 'statement_sha256': item['statement_sha256'],
        'statement_lines': f"{item['line_start']}–{item['line_end']}",
        'check_scope': checks[item['label']],
        'review_outcome': 'No gap found within stated check scope; nonhuman review; no printed admission',
        'evidence': evidence,
        'unadjudicated_crosswalk_aliases': '; '.join(x for x in item['row_ids'] if x != own[0]),
        'version_limit': 'Current 54e9ee06b1d7 text only; older 6f94836eceaa statement versions and other aliases require separate reconciliation',
    })
dest = base / 'records/DIAGRAMS_ENTRY_CHECKS.tsv'
with dest.open('w', newline='') as handle:
    writer = csv.DictWriter(handle, fieldnames=rows[0], delimiter='\t')
    writer.writeheader()
    writer.writerows(rows)
print(f'Recorded {len(rows)} exact current statements; inventory and adjudications unchanged')
