#!/usr/bin/env python3
"""Add precise diagram-source readings and the root's separate integer receipts."""
import csv
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

target = Path('SERIES_BOOK_I/TOME_I_A/records/SOURCE_ACCESS.tsv')
with target.open() as handle:
    reader = csv.DictReader(handle, delimiter='\t')
    fields, rows = reader.fieldnames, list(reader)
existing = {row['source_key'] for row in rows}
now = datetime.now(timezone.utc).isoformat()
who = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/sources'


def add(key, authors, title, locator, path, scope, caveat, access='read locally',
        worker=who, date=now, hash_path=None):
    if key in existing:
        return
    local = hash_path or (path if not path.startswith('https:') else None)
    sha = hashlib.sha256(Path(local).read_bytes()).hexdigest() if local else ''
    rows.append(dict(zip(fields, [key, authors, title, locator, access, path, sha,
                                 scope, caveat, worker, date])))
    existing.add(key)


illusie = 'inputs/reference/latex_sources/illusie-cotangent-complex-editions/tex/volume-II-francais-corrige.tex'
icaveat = 'Supplied AI-produced corrected French transcription; no new original-print collation; no whole-chapter verification'
add('IllusieII-good-module-adjoints', 'Luc Illusie', 'Complexe cotangent et déformations II',
    'VI 5.4 pp.45–46, lines 7126–7203; VI 5.7(b) pp.52–53, lines 7696–7817', illusie,
    'Complete displayed definitions and module left-adjoint construction; opposite evaluation formulas', icaveat)
add('IllusieII-equivariant-nerves', 'Luc Illusie', 'Complexe cotangent et déformations II',
    'VI 8.1.1–8.1.7 pp.87–90, lines 10714–11016', illusie,
    'Equivariant action, both nerves, Proposition 8.1.6 statement and its proof-omitted notice, invertible-action ring definition',
    icaveat + '; Proposition 8.1.6 explicitly leaves proof to the reader; not all later 8.1.7 examples inspected')
add('IllusieII-one-sided-adjunctions', 'Luc Illusie', 'Complexe cotangent et déformations II',
    'VI 8.2.1–8.2.7 pp.90–96, lines 11035–11590; 8.3.1(iii) p.97, lines 11671–11683', illusie,
    'Canonical mate condition, one-sided pseudo-category square, complete coinduction and induction constructions and printed adjunction/injectivity arguments',
    icaveat + '; some coherence and induction-adjunction checks are stated as immediate, dual or similar; source-aware current check fills those local implications')
add('IllusieII-bounded-ordinary-comparison', 'Luc Illusie', 'Complexe cotangent et déformations II',
    'VI 8.4.1–8.4.3 pp.105–108, lines 12449–12776; especially Theorem 8.4.2 and Corollary 8.4.2.1', illusie,
    'Both bounded canonical RHom comparisons and bounded cohomological image criterion under the one-sided axiom and (I); entire displayed statements and printed proofs',
    icaveat + '; all earlier 6.6 and 8.3 dependency proofs not independently reverified; this is a theorem-level antecedent, correcting stale historical-only metadata')
add('IllusieII-bounded-mixed-comparison', 'Luc Illusie', 'Complexe cotangent et déformations II',
    'VI 8.4.6–8.4.8.2 pp.112–114, lines 13101–13380', illusie,
    'Mixed Hom definition, derived adjunction statements, Theorem 8.4.8 and full printed proof, spectral sequence and bounded-below model',
    icaveat + '; E in D-minus and F in D-plus retained; not an arbitrary-unbounded theorem')
add('SGA4VI-total-topos', 'Grothendieck; Verdier', 'SGA 4, Exposé VI',
    '7.4.1–7.4.3, lines 4583–4755',
    'inputs/TOME_I_A/latex_sources/SGA4_FR/current/06/06.tex',
    'Definition, all three assertions of Proposition 7.4.2 and complete printed proof with Lemma 7.4.2.2; all four parts of Remark 7.4.3',
    'Supplied French transcription; no original-facsimile collation; 7.4.4 not included')
add('BhattScholze-replete-descent', 'Bhargav Bhatt; Peter Scholze', 'The pro-étale topology for schemes',
    'Replete definition lines 823–833; Proposition 3.3.6, lines 1031–1060',
    'inputs/TOME_I_A/library/B2_BhattScholze/proetale.tex',
    'Definition and complete local theorem/proof read; primary author PDF https://people.mpim-bonn.mpg.de/scholze/proetale.pdf also opened to match numbering',
    'Uses repleteness and all-transition cartesianness; prior left-completeness theorem not independently reverified in full')
add('LaszloOlsson-unbounded-descent', 'Yves Laszlo; Martin Olsson', 'The six operations for sheaves on Artin stacks I: Finite coefficients',
    'Assumptions 2.1.2 p.112, 2.1.7 p.114; Lemma 2.1.10 pp.115–116; 2.2.1–2.2.3 pp.117–118; Examples 2.2.4–2.2.6 pp.119–120',
    'https://www.numdam.org/article/PMIHES_2008__107__109_0.pdf',
    'Primary publication text read at these exact definitions, assumptions, statements and printed proofs; full Theorem 2.2.3 proof',
    'Text-layer reading, no separate page-image check; flat augmentation, Serre coefficient class and local cohomological bounds retained; no whole six-operations proof claim',
    access='read primary publication PDF text')
add('Stacks-adjoint-injectives-diagrams', 'Stacks Project Authors', 'The Stacks Project',
    '015Z, pinned Lemma 12.29.1; homology.tex lines 7270–7312',
    'inputs/TOME_I_A/stacks/homology.tex', 'Complete statement and printed proof',
    'Converse uses enough injectives, as in the manuscript')
add('Stacks-projective-Hom-diagrams', 'Stacks Project Authors', 'The Stacks Project',
    '064B, pinned Lemma 13.19.8; derived.tex lines 6822–6835; preceding lifting lemmas lines 6780–6820',
    'inputs/TOME_I_A/stacks/derived.tex', 'Exact statement and printed duality-reference proof; adjacent lifting statements and their printed references',
    'Earlier dual homotopy lemmas not newly read in full; no complete dependency-tree claim')
add('Stacks-bounded-injective-diagrams', 'Stacks Project Authors', 'The Stacks Project',
    '070J, pinned Lemma 13.31.4; derived.tex lines 9688–9699',
    'inputs/TOME_I_A/stacks/derived.tex', 'Exact statement and entire printed proof, which cites two earlier lemmas',
    'Those earlier lemmas were not independently reverified in this pass')
add('Stacks-K-injective-existence-diagrams', 'Stacks Project Authors', 'The Stacks Project',
    '079P, Theorem 19.12.6', 'https://stacks.math.columbia.edu/tag/079P',
    'Complete printed theorem and transfinite construction proof read on primary website',
    'Earlier cardinal lemmas are cited inputs rather than newly independently verified; no local raw-byte hash',
    access='read primary website')
add('Stacks-telescopes-diagrams', 'Stacks Project Authors', 'The Stacks Project',
    '0949, pinned Lemma 13.33.7; derived.tex lines 10352–10376; following cohomology calculation through 10405',
    'inputs/TOME_I_A/stacks/derived.tex', 'Complete statements and printed proofs',
    'Pinned source; used for exact-coproduct sequential truncation argument')
add('Stacks-derived-products-diagrams', 'Stacks Project Authors', 'The Stacks Project',
    '07KC, pinned Lemma 13.34.2; derived.tex lines 10475–10503',
    'inputs/TOME_I_A/stacks/derived.tex', 'Complete statement and printed product construction proof',
    'Source itself omits uniqueness verification; no blanket exact-products hypothesis transferred to sheaf categories')

# These are the root's actual current-run source readings, not an assertion that
# this worker reopened the six sources. Preserve the distinct witness and scope.
receipts_path = Path('SERIES_BOOK_I/TOME_I_A/records/INTEGER_TENSOR_SOURCE_RECEIPTS.json')
if receipts_path.exists():
    receipt = json.loads(receipts_path.read_text())
    for key, src in zip([
        'Elliott2010-integer-root-receipt', 'BorgerWieland-plethory-root-receipt',
        'Hua2611v3-integer-root-receipt', 'Elliott-idempotent-withdrawal-root-receipt',
        'Stacks059M-root-receipt', 'Stacks04VN-root-receipt',
    ], receipt['sources']):
        add(key, src['author'], src['work'], src['locator'], src['url'], src['access'],
            'Imported scoped reading receipt from /root in records/INTEGER_TENSOR_SOURCE_RECEIPTS.json; not a new source reopening by /root/sources',
            access='read by /root; source-specific access in scope_read',
            worker='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root',
            date=receipt['recorded_at'], hash_path=src.get('local_source'))

with target.open('w', newline='') as handle:
    writer = csv.DictWriter(handle, fieldnames=fields, delimiter='\t')
    writer.writeheader()
    writer.writerows(rows)
print(f'Recorded {len(rows)} scoped source-access events; individual witness and limitations preserved')
