#!/usr/bin/env python3
"""Validate the frozen Cohen scope packet and adopt root-reviewed placements."""
from pathlib import Path
import collections, csv, datetime, hashlib, json, sys

R = Path(__file__).resolve().parents[1]
D = R / 'records'
W = R.parents[1]
P = 'HUMAN_COHEN_VARIANTS_01'
OUT = D / 'APPROVED_COHEN_VARIANTS_HUMAN_PLACEMENTS_01.json'

def sha(b):
    return hashlib.sha256(b).hexdigest()

def digest(p):
    return sha(p.read_bytes())

def text_hash(s):
    return sha(s.encode())

def read_tsv(p):
    with p.open(newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))

def read_json(name):
    return json.loads((D / (P + '_' + name + '.json')).read_text())

def check_file(x):
    p = Path(x['path'])
    if not p.is_absolute():
        p = W / p
    assert digest(p) == x['sha256'], str(p)
    if 'bytes' in x:
        assert p.stat().st_size == x['bytes'], str(p)
    return p

def check_region(p, region, strip=True):
    lines = p.read_text().splitlines(keepends=True)
    s = ''.join(lines[region['line_start'] - 1:region['line_end']])
    if strip:
        s = s.strip()
    assert text_hash(s) == region['sha256'], (str(p), region)

freeze_path = D / (P + '_FREEZE.json')
freeze = read_json('FREEZE')
frozen_files = freeze['files'] + [freeze['selection'], freeze['selection_receipt']] + freeze['code']
for item in frozen_files:
    check_file(item)
entries = read_json('ENTRY_MAP')
variants = read_json('VARIANT_BINDINGS')
cases = {x['case_key']: x for x in read_json('CASE_COMPARISON')}
selection = read_json('SELECTION')
sources = read_json('SOURCE_RECEIPTS')['sources']
credits = read_json('CREDITS')
assert (len(entries), len(variants), len(cases), len(sources)) == (73, 104, 19, 51)
assert {x['row_id'] for x in entries} == {x['row_id'] for x in selection['selected']}
assert collections.Counter(x['whole_entry_tier'] for x in entries) == {'a': 5, 'd': 68}
assert all(x['new_mathematical_verdict'] is None and not x['strict_movement'] and not x['printed'] for x in entries)
assert not any('MELLIN' in x['row_id'] for x in entries)
census = {x['row_id']: x for x in read_tsv(D / 'HUMAN_ENTRY_CENSUS.tsv')}
if not OUT.exists():
    assert all(not census[x['row_id']]['whole_entry_tier'] for x in entries)

needed = {x['registration_cache_line']: x for x in variants}
seen = []
for lineno, line in enumerate((W / 'work/input_registration_cache/SOURCE_RECORDS.jsonl').open(), 1):
    if lineno not in needed:
        continue
    original = json.loads(line)
    v = needed[lineno]
    assert original['row_id'] == v['row_id']
    raw = original['raw_text']
    assert text_hash(raw) == v['raw_text_sha256']
    assert len(raw) == v['raw_characters']
    assert v['statement_read_in_full']
    seen.append(v['raw_text_sha256'])
assert (len(seen), len(set(seen))) == (104, 51)

source_keys = {s['source_key'] for s in sources}
local_files = {}
for s in sources:
    assert s['human_source'] is True
    for f in s['local_files']:
        check_file(f)
        local_files[f['path']] = f
assert all(set(e['human_source_keys']) <= source_keys for e in entries)

paper_bindings = read_json('PAPER_PROOF_BINDINGS')
regions_checked = 0
for p in paper_bindings:
    for f in p['alias_file_receipts']:
        source_path = check_file(f)
        check_region(source_path, dict(line_start=p['line_start'], line_end=p['line_end'], sha256=p['statement_content_hash']))
        for region in p['actual_proof_regions_read']:
            check_region(source_path, region)
            regions_checked += 1
assert len(paper_bindings) == 54
for p in read_json('SOURCE_CONTEXT_BINDINGS'):
    source_path = check_file(p['file'])
    for region in p['regions']:
        check_region(source_path, region, strip=False)
        regions_checked += 1
for p in credits['input_ai_method_records']:
    source_path = check_file(p['file'])
    check_region(source_path, p['method_binding'], strip=False)
    regions_checked += 1
for b in credits['paper_bibliography_bindings']:
    assert text_hash(b['recorded_bibliographic_text']) == b['bibliographic_text_sha256']
    source_path = W / 'inputs/TOME_I_A' / b['paper_source']
    body = source_path.read_text()
    assert b['recorded_bibliographic_text'] in body

for name, input_path, line_key in [
    ('LIBRARY_BINDINGS', 'index/LIBRARY_UNITS.jsonl', 'library_units_jsonl_line'),
    ('INTEGRATION_BINDINGS', 'index/STACKS_INTEGRATION.jsonl', 'integration_jsonl_line')
]:
    originals = (W / 'inputs/TOME_I_A' / input_path).read_text().splitlines()
    for b in read_json(name):
        old = json.loads(originals[b[line_key] - 1])
        for key, value in b['metadata_exact'].items():
            assert old.get(key) == value, (name, b['row_id'], key)
        for key, hash_key in [('statement', 'statement_sha256'), ('proof', 'proof_sha256')]:
            assert text_hash(old.get(key, '')) == b[hash_key], (name, b['row_id'], key)
        if name == 'LIBRARY_BINDINGS':
            assert text_hash(old.get('statement_before_cleanup', '')) == b['before_cleanup_sha256']

history = read_json('HISTORICAL_CHECKS')
original_history = {x['input_check_id']: x for x in read_tsv(D / 'INPUT_CHECKS.tsv')}
assert len(history) == 340
for h in history:
    old = original_history[h['input_check_id']]
    for key in ('date', 'who', 'type', 'outcome', 'event_sha256', 'current_run_action'):
        assert h[key] == old[key], (h['input_check_id'], key)
    assert h['recorded_event'] == json.loads(old['recorded_event'])
    assert set(h['source_row_ids']) <= set(json.loads(old['source_row_ids']))
assert set().union(*(set(x['historical_check_ids']) for x in entries)) == {x['input_check_id'] for x in history}

validation = {
    'frozen_packet_files_verified': len(frozen_files),
    'distinct_human_local_files_hash_verified': len(local_files),
    'raw_variant_bindings_verified': len(variants),
    'distinct_raw_bodies': len(set(seen)),
    'paper_statement_proof_bindings': len(paper_bindings),
    'additional_source_proof_context_and_method_regions_verified': regions_checked,
    'cleaned_library_witnesses_verified': 30,
    'integration_witnesses_verified': 14,
    'bibliography_bindings_verified': len(credits['paper_bibliography_bindings']),
    'historical_events_preserved': len(history),
    'tier_counts': {'a': 5, 'b': 0, 'c': 0, 'd': 68},
    'no_whole_entry_provenance_on_ai_material': True
}
if '--verify-only' in sys.argv:
    print(json.dumps(validation, indent=2))
    sys.exit(0)
assert not OUT.exists(), 'Immutable approval already exists'
protected = [R / 'INVENTORY.tsv', D / 'ADJUDICATIONS.tsv', D / 'INPUT_CHECKS.tsv']
before = {str(p.relative_to(R)): digest(p) for p in protected}
placements = []
for x in entries:
    notes = [cases[k] for k in x['case_keys']]
    search = x['row_id'] + ': ' + x['whole_statement_search'] + ' Exact comparisons: ' + ' | '.join(
        c['title'] + ': ' + c['tier_reason'] + ' Boundary: ' + c['scope_limit'] for c in notes)
    placements.append({
        'eid': x['row_id'], 'whole_entry_tier': x['whole_entry_tier'],
        'checked_statement_scope': ' | '.join(x['checked_scopes_latex']),
        'human_source_keys': '; '.join(x['human_source_keys']),
        'human_exact_locations': '; '.join(k + ': ' + v for k, v in x['human_exact_locations'].items()),
        'human_component_tiers': '; '.join(k + ': ' + v for k, v in x['human_component_tiers'].items()),
        'whole_statement_search': search, 'who': x['actual_reader'],
        'source_relation_and_limits': x['variant_comparison'],
        'variant_sha256s': x['variant_sha256s'],
        'historical_check_ids': x['historical_check_ids'],
        'new_mathematical_verdict': 'none', 'printed_label': 'not printed'
    })
now = datetime.datetime.now(datetime.timezone.utc).isoformat()
root_reads = []
for rel, scope in [
    ('inputs/TOME_I_A/latex_sources/EGA_FR/source/ega4/ega0-19-fr.tex', 'Complete held lines 3469–3569: Theorem 19.7.2, its entire printed proof, Remark 19.7.3 and Definition 19.8.1. No current root scan collation claimed.'),
    ('inputs/TOME_I_A/his_french/22/22_scan013.tex', 'Entire held mathematical transcription: Cohen terminology and its undefined additional property.'),
    ('inputs/TOME_I_A/his_french/22/22_scan014.tex', 'Entire held mathematical transcription: the existence question and its square-zero formulation.'),
    ('inputs/TOME_I_A/his_french/22/22_scan020.tex', 'Entire held mathematical transcription of the openness questions and qualifications.'),
    ('inputs/TOME_I_A/his_french/22/22_scan021.tex', 'Entire mathematical transcription and its qualifications read. Incidental personal footer is neither reproduced nor used.'),
    ('inputs/TOME_I_A/stacks/README.md', 'Entire README: declared revision d3e53496bbd24b82a1d87ce513c913923ebbebb2; does not determine the separate nested cotangent-file revision.')
]:
    root_reads.append({'path': rel, 'sha256': digest(W / rel), 'scope': scope})
receipt = {
    'root_review_completed': True, 'root_approved_at': now,
    'root_reader': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root',
    'packet_freeze': str(freeze_path.relative_to(R)), 'packet_freeze_sha256': digest(freeze_path),
    'root_review_scope': 'All 73 ID-to-tier/case mappings, all 19 complete case comparisons, the complete scope report and search log; all 51 distinct raw statement bodies representing 104 variants; all 30 cleaned-library statements and all 14 integration statements; all 51 source-catalog access/reader/scope limitations; all six AI method-credit records, five upstream-original-access limitations and two external AI/origin-unverified comparisons; all 30 library and 14 integration credit mappings apart from repeated historical-check prose; all 35 distinct bibliography bodies represented by 86 bindings; all 54 source-proof relationship mappings and six source-context records. Historical checks verified against the original register, not re-performed. The source-aware full AI proof readings belong to /root/sources, not to this root review. No independent proof or mathematical status is admitted by this provenance operation.',
    'root_current_reading_time_boundary': 'The current packet review occurred after its 2026-12-10T06:59:11.344794+00:00 freeze and before this approval clock. Exact per-read instants were not recorded and are not reconstructed.',
    'root_current_primary_readings': root_reads,
    'root_live_human_readings': [
        {'url': 'https://mathoverflow.net/questions/339694/looking-for-a-simple-one-dimensional-noetherian-domain-whose-regular-locus-is-no/339759', 'reference': 'turn131853160view0', 'scope': 'Murayama answer, lines 70–96, read in full, including his quotation of Hochster Proposition 1 and Example 1 and finite-character explanation. Other displayed question/answer context was also encountered. The original Hochster proof was not opened.', 'capture_path': 'work/human_cohen_root_review/murayama2019_root_web_result.json', 'capture_sha256': digest(W / 'work/human_cohen_root_review/murayama2019_root_web_result.json')},
        {'url': 'https://mathoverflow.net/a/501563', 'reference': 'turn639899251view1', 'scope': 'Murayama 2025 answer, mathematical lines 80–85, read in full: the separate two-dimensional local example and the Kunz implication. No original Brodmann–Rotthaus or Nishimura proof read by root.'},
        {'url': 'https://mathoverflow.net/a/339759', 'reference': 'turn639899251view0', 'scope': 'Initial direct-answer route failed; the complete question URL above subsequently succeeded.'}
    ],
    'human_placements': placements, 'held_rows': [],
    'scope_clarifications': [
        'The five whole-entry tier-(a) cusp construction placements credit Hochster through inspected open human statements, chiefly the exact quotation and explanation by Murayama. This follows the task rule covering human statements without printed proofs. It does not claim access to Hochster’s original proof: the original PDF route returned challenge HTML, as preserved in the source packet.',
        'Nonopenness applications, scalar-extension formulas and the present compound lifting statements remain tier (d). Their components carry their own human-access tiers and exact source limits; no absence-of-priority claim is inferred.',
        'The local complete theorem in EGA 19.7.2 does not by itself state the nonlocal Cohen theorem or the arbitrary-ideal tower. Remark 19.7.3 is not used to discard completeness. Uniqueness means uniqueness up to a marked isomorphism; derivations give possible nontrivial marked automorphisms.',
        'The older module theorem has a completeness hypothesis on its strict clause. The current two-quotient argument removes that hypothesis. These variants retain distinct scopes; no formal smoothness of the flat target algebra is inserted.',
        'The cotangent assertion concerns the ordinary cotangent complex and projectivity of arbitrary rank on adic quotients. Completed cotangent theorems under pseudo-finite-type hypotheses remain comparisons, not sources of the full ordinary statement. The Ext assertion retains completeness and finite coefficient modules.',
        'The arbitrary-ideal assertion imposes no completeness on the base, but requires the specified target completeness. The nilpotent boundary is not generalized to an arbitrary nil ideal; the explicit localized-integer example belongs only to variants that actually state it.',
        'Finite-field and arbitrary-field nonopen-smooth-locus variants, and finite-field versus arbitrary-positive-characteristic Frobenius variants, remain separately bound. Algebraic scalar extension includes inseparable extensions but claims nothing for arbitrary transcendental extensions.',
        'The undefined additional property in the manuscript Cohen terminology and the qualified openness questions are retained. No unrestricted answer to every possible strengthened interpretation is asserted.',
        'STACKS_REVISION_ADDENDUM.json corrects the top-level held Stacks revision label to d3e53496bbd24b82a1d87ce513c913923ebbebb2. The passage bytes and hashes stay unchanged. Earlier immutable receipts are retained with this additive correction; the separate cotangent source revision is not inferred.',
        'Inherited bibliography and earlier AI or formal-check claims remain historical metadata. Michel Hua remains the sole named human contributor to his cited AI-produced work, with the separate proof-origin disclosure; neither his AI text nor OpenMaths or Feld supplies a human provenance component here.'
    ],
    'validation': validation, 'protected_files_before': before,
    'new_mathematical_checks': 0, 'new_strict_progress': 0,
    'printed_admission': False, 'tome_b_opened': False, 'all_prior_freezes_preserved': True
}
# Exact count of distinct inherited bibliographic bodies, not a manually inferred count.
receipt['distinct_bibliography_bodies'] = len({x['recorded_bibliographic_text'] for x in credits['paper_bibliography_bindings']})
receipt['root_review_scope'] = receipt['root_review_scope'].replace('all 35 distinct bibliography bodies', 'all ' + str(receipt['distinct_bibliography_bodies']) + ' distinct bibliography bodies')
OUT.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + '\n')
OUT.chmod(0o444)
assert before == {str(p.relative_to(R)): digest(p) for p in protected}
print(json.dumps({'approved_at': now, 'placements': len(placements), 'held': 0,
                  'approval_sha256': digest(OUT), 'validation': validation}, indent=2))
