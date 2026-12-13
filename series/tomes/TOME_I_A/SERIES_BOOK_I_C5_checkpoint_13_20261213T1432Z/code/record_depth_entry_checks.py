#!/usr/bin/env python3
"""Exact depth check bindings; does not edit inventory or adjudications."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

BASE = Path('SERIES_BOOK_I/TOME_I_A')
INPUT = Path('inputs/TOME_I_A')
CURRENT = '703b0e67f43a78b952ce781636c690883b5d59cc6aeabe24f2df5bb95fea0cfc'
HISTORICAL = {
    'b49149abfbe2ee377909276e5607529b6a745d6912d6a04cb61212ee31dad767',
    '37d2dd448f5ffa827b5a0a9e3e3a446def3c76190ba93d88966a9c3a1e31de4c',
}
PROOF_SHA = '4b3209f8a53c43a62807a6deff237e530c5dc3deaa770b82fc842b2698ab90de'
LABELS = {
    'thm-vsd-pair': 'Finite transverse model, arbitrary good-basis sandwich, UCT endpoint and natural finite dual, n=3 boundary, componentwise Eyral application',
    'thm-vsd-brieskorn': 'Weighted cone, link connectivity, integral Pham join action, h cubed equals minus identity, exponent two and determinant, exact depth and degree shifts',
    'lem-vsd-transverse': 'Cofinal product basis, deleted-face strong deformation retraction, natural sheaf comparison, stable based homotopy system and empty-complement case',
    'rem-vsd-epi': 'Relative homotopy endpoint is surjective; punctured real-space counterexample; actual wording located in annotated SGA 2',
    'ex-vsd-six': 'Exact ten facets, integral Smith presentation, suspension and cone counts, van Kampen/Mayer-Vietoris, Hurewicz and UCT shifts',
}
SPECIAL = {
    'E:VOL_III_D_SCHEMES:theorem-finite-conical-depth-criterion':
        'Index and integration variants read: finite connected link, n>=3, cone-vertex criterion; included in the checked current general-pair theorem',
    'E:VOL_III_D_SCHEMES:theorem-known-eyral-local-global':
        'Index and integration variants read separately: human theorem for every n>=1, second-countable Hausdorff polyhedral pair, and its finite-dimensional complex-analytic application; Eyral Theorem 2.4 and Proposition 1.9 directly inspected; Hardt triangulation remains a cited human input',
    'E:VOL_III_D_SCHEMES:lemma-cone-local-invariants':
        'Index and integration variants read: cone on a nonempty connected finite polyhedron, support only at vertex, local groups and depth condition; specialization of checked finite transverse-model argument',
    'E:VOL_III_D_SCHEMES:lemma-six-vertex-torsion-complex':
        'Index and integration variants read: exact six vertices and ten facets, H1=Z/2 and other reduced homology zero; directly checked by boundary presentation and classical human triangulation',
    'E:VOL_III_D_SCHEMES:theorem-finite-local-hurewicz-counterexample':
        'Index and integration variants read: finite four-dimensional cone with A below degree 4 zero, A4=Z/2, P2=0 and P3=Z/2; exact nine-vertex realization checked',
}
PROVENANCE = {
    'thm-vsd-pair': 'Grothendieck question; Hamm-Le negative answer/correction retained via inspected SGA annotation, original chapter not read; finite CW UCT/Hurewicz in Hatcher; global clause Eyral',
    'thm-vsd-brieskorn': 'Exact negative family credited to Hamm-Le through inspected SGA annotation; integral calculation derived from inspected Milnor-Pham proof; current explicit formula inherited from AI predecessor, no novelty certificate',
    'lem-vsd-transverse': 'Elementary barycentric construction in predecessor; Eyral very-good local basis and Petersen natural sheaf comparison inspected; no new priority assertion',
    'rem-vsd-epi': 'Inspected annotated SGA 2 endpoint plus standard relative homotopy sequence; no original-1968-print collation',
    'ex-vsd-six': 'Balagopalan primary 2018 slides exact facets and Hatcher RP2 homology/van Kampen/Mayer-Vietoris/Hurewicz/UCT; distinct inherited Balagopalan2014 passage not read',
}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def write_tsv(path, rows):
    with path.open('w', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=rows[0], delimiter='\t')
        writer.writeheader()
        writer.writerows(rows)


frozen_path = BASE / 'records/independent/DEPTH_ROOT_REPROOF.md'
assert digest(frozen_path.read_bytes()) == PROOF_SHA
freeze = json.loads((BASE / 'records/independent/DEPTH_ROOT_FREEZE.json').read_text())
assert freeze['sha256'] == PROOF_SHA
receipt = {
    'recorded_at': datetime.now(timezone.utc).isoformat(),
    'worker': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/sources',
    'frozen_root_file': str(frozen_path),
    'frozen_root_at': freeze['frozen_at'],
    'frozen_root_sha256_checked': PROOF_SHA,
    'reading_order': 'Root reconstruction and freeze read in full before current topological proofs; continued source-aware review thereafter',
    'review_exposure': 'Root proof exposed; this is not a new statement-only reconstruction',
    'file_unchanged': True,
    'evidence': 'records/independent/DEPTH_REVIEW_BY_SOURCES.md',
    'review_sha256': digest((BASE / 'records/independent/DEPTH_REVIEW_BY_SOURCES.md').read_bytes()),
    'review_frozen': True,
}
(BASE / 'records/independent/DEPTH_REVIEW_RECEIPT.json').write_text(
    json.dumps(receipt, indent=2, ensure_ascii=False) + '\n')

statements = [json.loads(line) for line in (BASE / 'records/PAPER_STATEMENTS.jsonl').open()]
current = {r['label']: r for r in statements
           if r['whole_file_sha256'] == CURRENT and r['label'] in LABELS}
assert set(current) == set(LABELS)
current_file = INPUT / current['thm-vsd-pair']['source_paths'][1]
text = current_file.read_text()
assert digest(current_file.read_bytes()) == CURRENT


def proof_blocks(s):
    return re.findall(r'\\begin\{proof\}.*?\\end\{proof\}', s, re.S)


def definitions(s):
    start = s.index('Let $K$')
    return s[start:s.index(r'\begin{main}', start)]


topological_proofs = proof_blocks(text)
assert len(topological_proofs) == 4
version_rows = []
for sha in [CURRENT] + sorted(HISTORICAL):
    group = [r for r in statements if r['whole_file_sha256'] == sha and r['label'] in LABELS]
    assert len(group) == 5
    path = INPUT / group[0]['source_paths'][0]
    candidate = path.read_text()
    assert digest(path.read_bytes()) == sha
    assert definitions(candidate) == definitions(text)
    assert proof_blocks(candidate) == topological_proofs
    for row in group:
        assert row['statement_sha256'] == current[row['label']]['statement_sha256']
        for source_path in row['source_paths']:
            assert digest((INPUT / source_path).read_bytes()) == sha
    version_rows.append({
        'whole_file_sha256': sha,
        'source_paths': '; '.join(group[0]['source_paths']),
        'target_sha256': CURRENT,
        'definitions_identical': 'yes',
        'four_topological_proof_blocks_identical': 'yes',
        'five_topological_statement_hashes_identical': 'yes',
        'definitions_sha256': digest(definitions(candidate).encode()),
        'topological_proofs_sha256': digest('\n'.join(proof_blocks(candidate)).encode()),
        'reading_basis': 'Current full text read; historical full diffs inspected; exact definition/proof/statement identity independently asserted by this script',
        'scope_limit': 'Only the five topological labels; algebraic remark unadjudicated; editorial metadata differences do not receive mathematical verdicts',
    })
write_tsv(BASE / 'records/DEPTH_VERSION_RECONCILIATION.tsv', version_rows)

# Keep only identity/locator/hash metadata in the deliverable, never source text.
source_records = [json.loads(line) for line in (BASE / 'records/SOURCE_RECORDS.jsonl').open()]
rows = []
for r in statements:
    sha, label = r['whole_file_sha256'], r['label']
    if sha not in HISTORICAL | {CURRENT} or label not in LABELS:
        continue
    for row_id in r['row_ids']:
        exact = [{
            'source_kind': record.get('source_kind'),
            'locators': record.get('locators', []),
            'raw_text_sha256': record.get('raw_text_sha256'),
        } for record in source_records if record.get('row_id') == row_id
            and record.get('source_kind') in {'index', 'integration variant'}]
        rows.append({
            'inventory_id': row_id,
            'label': label,
            'whole_file_sha256': sha,
            'statement_sha256': r['statement_sha256'],
            'statement_lines': f"{r['line_start']}–{r['line_end']}",
            'exact_index_and_integration_bindings': json.dumps(exact, ensure_ascii=False, separators=(',', ':')),
            'check_scope': LABELS[label],
            'entry_scope_reconciliation': SPECIAL.get(row_id, 'Exact PAPER statement checked; all definitions and topological proof text match the current target'),
            'version_scope': 'Current attached v3' if sha == CURRENT else 'Historical mathematical text identical, established by full diff inspection and exact proof/definition hashes',
            'human_provenance': PROVENANCE[label],
            'review_outcome': 'No mathematical gap found in this exact scope; nonhuman review; no novelty or printed admission',
            'evidence': 'records/independent/DEPTH_ROOT_REPROOF.md; records/independent/DEPTH_REVIEW_BY_SOURCES.md; records/DEPTH_VERSION_RECONCILIATION.tsv; records/DEPTH_FINITE_MODEL_CHECKS.json',
        })
assert len(rows) == 17 and len({r['inventory_id'] for r in rows}) == 17
assert {r['inventory_id'] for r in rows if r['inventory_id'].startswith('E:')} == set(SPECIAL)
write_tsv(BASE / 'records/DEPTH_ENTRY_CHECKS.tsv', rows)
print(f'Recorded {len(rows)} exact topological entry checks and {len(version_rows)} version bindings; frozen file and inventory unchanged')
