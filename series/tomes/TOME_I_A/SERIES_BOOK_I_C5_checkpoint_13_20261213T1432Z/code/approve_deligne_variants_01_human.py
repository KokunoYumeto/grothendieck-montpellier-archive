#!/usr/bin/env python3
"""Approve the individually reviewed Deligne placements, preserving the missing-tail hold."""
from pathlib import Path
import collections, csv, datetime, hashlib, json

R = Path(__file__).resolve().parents[1]
D = R / 'records'
W = R.parents[1]
P = 'HUMAN_DELIGNE_VARIANTS_01'
OUT = D / 'APPROVED_DELIGNE_VARIANTS_HUMAN_PLACEMENTS_01.json'
assert not OUT.exists(), 'Immutable approval already exists'

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def read_tsv(p):
    with p.open(newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))

def check_file(x):
    p = Path(x['path'])
    if not p.is_absolute():
        p = W / p
    assert p.exists(), str(p)
    assert digest(p) == x['sha256'], str(p)
    if 'bytes' in x:
        assert p.stat().st_size == x['bytes'], str(p)

freeze_path = D / (P + '_FREEZE.json')
freeze = json.loads(freeze_path.read_text())
for item in freeze['files'] + [freeze['selection'], freeze['selection_receipt'], freeze['code']]:
    check_file(item)
entries = json.loads((D / (P + '_ENTRY_MAP.json')).read_text())
variants = json.loads((D / (P + '_VARIANT_BINDINGS.json')).read_text())
cases = {x['case_key']: x for x in json.loads((D / (P + '_CASE_COMPARISON.json')).read_text())}
selection = json.loads((D / (P + '_SELECTION.json')).read_text())
sources = json.loads((D / (P + '_SOURCE_RECEIPTS.json')).read_text())['sources']
credits = json.loads((D / (P + '_CREDITS.json')).read_text())
assert len(entries) == 64 and len(variants) == 86 and len(cases) == 32
assert len(sources) == 62
assert {x['row_id'] for x in entries} == {x['row_id'] for x in selection['selected']}
eligible = [x for x in entries if x['whole_entry_tier']]
held = [x for x in entries if not x['whole_entry_tier']]
assert len(eligible) == 63
assert collections.Counter(x['whole_entry_tier'] for x in eligible) == {'a': 26, 'd': 37}
assert [x['row_id'] for x in held] == ['E:DOSSIER_EGA_SGA:C-SA23-ega-060']
assert not any('MELLIN' in x['row_id'] for x in entries)
assert all(x['new_mathematical_verdict'] is None and x['strict_movement'] is False and x['printed'] is False for x in entries)
census = {x['row_id']: x for x in read_tsv(D / 'HUMAN_ENTRY_CENSUS.tsv')}
assert all(not census[x['row_id']]['whole_entry_tier'] for x in entries)

# Recompute each statement binding against the actual source cache, not merely
# against the copied selection metadata. No source text is copied to this output.
needed = {x['registration_cache_line']: x for x in variants}
seen = []
for lineno, line in enumerate((W / 'work/input_registration_cache/SOURCE_RECORDS.jsonl').open(), 1):
    if lineno not in needed:
        continue
    original = json.loads(line)
    v = needed[lineno]
    assert original['row_id'] == v['row_id']
    h = hashlib.sha256(original['raw_text'].encode()).hexdigest()
    assert h == v['raw_text_sha256']
    assert len(original['raw_text']) == v['raw_characters']
    seen.append(h)
assert len(seen) == 86 and len(set(seen)) == 61
assert all(v['statement_read_in_full'] for v in variants if v['row_id'] != held[0]['row_id'])

file_bindings = {}
for s in sources:
    assert s['human_source'] is True
    for f in s['local_files']:
        check_file(f)
        file_bindings[f['path']] = f
for p in json.loads((D / (P + '_PAPER_PROOF_BINDINGS.json')).read_text()):
    for f in p['alias_file_receipts']:
        check_file(f)
for f in credits['paper_bibliography_bindings']:
    assert hashlib.sha256(f['recorded_bibliographic_text'].encode()).hexdigest() == f['bibliographic_text_sha256']

history = json.loads((D / (P + '_HISTORICAL_CHECKS.json')).read_text())
original_history = {x['input_check_id']: x for x in read_tsv(D / 'INPUT_CHECKS.tsv')}
assert len(history) == 266
for h in history:
    old = original_history[h['input_check_id']]
    for key in ('date', 'who', 'type', 'outcome', 'event_sha256', 'current_run_action'):
        assert h[key] == old[key], (h['input_check_id'], key)
    assert h['recorded_event'] == json.loads(old['recorded_event'])
    assert set(h['source_row_ids']).issubset(set(json.loads(old['source_row_ids'])))
assert set().union(*(set(x['historical_check_ids']) for x in entries)) == {x['input_check_id'] for x in history}

protected = [R / 'INVENTORY.tsv', D / 'ADJUDICATIONS.tsv', D / 'INPUT_CHECKS.tsv']
before = {str(p.relative_to(R)): digest(p) for p in protected}
placements = []
for x in eligible:
    case_notes = [cases[k] for k in x['case_keys']]
    # The common search route remains verbatim in the frozen packet. Here its
    # application is bound to each precise ID and its individually compared cases.
    search = x['row_id'] + ': ' + x['whole_statement_search'] + ' Exact comparisons: ' + ' | '.join(
        c['title'] + ': ' + c['tier_reason'] + ' Boundary: ' + c['scope_limit'] for c in case_notes)
    placements.append({
        'eid': x['row_id'], 'whole_entry_tier': x['whole_entry_tier'],
        'checked_statement_scope': ' | '.join(x['checked_scopes_latex']),
        'human_source_keys': '; '.join(x['human_source_keys']),
        'human_exact_locations': '; '.join(k + ': ' + v for k, v in x['human_exact_locations'].items()),
        'human_component_tiers': '; '.join(k + ': ' + v for k, v in x['human_component_tiers'].items()),
        'whole_statement_search': search,
        'who': x['actual_reader'],
        'source_relation_and_limits': x['variant_comparison'],
        'variant_sha256s': x['variant_sha256s'], 'required_variants': x['required_variants'],
        'historical_check_ids': x['historical_check_ids'],
        'new_mathematical_verdict': 'none', 'printed_label': 'not printed'
    })
now = datetime.datetime.now(datetime.timezone.utc).isoformat()
root_reads = []
for rel, scope in [
    ('inputs/TOME_I_A/latex_sources/EGA_FR/source/ega4/ega0-19-fr.tex', 'Complete numbered passages 19.2.1–19.2.5, lines 730–872, and 19.4.6–19.4.7 with their complete printed proofs, lines 1635–1799; held transcription read, no new image collation claimed.'),
    ('inputs/TOME_I_A/latex_sources/EGA_FR/source/ega4/ega4-errata-addenda-list3-fr.tex', 'Erratum IV 8, printed p. 347, and adjacent context, lines 290–307.'),
    ('inputs/TOME_I_A/his_french/23/23_scan061.tex', 'Entire supplied transcription of scan 061, including deletion of the locality hypothesis on the target in the depth statement.'),
    ('inputs/TOME_I_A/his_french/23/23_scan065.tex', 'Entire supplied transcription of scan 065; semi-exactness and its explicit link to EGA 19.4.7, descent suggestion, formal-projectivity proof outline and final direct pro-Tor question.')
]:
    root_reads.append({'path': rel, 'sha256': digest(W / rel), 'scope': scope})
receipt = {
    'root_review_completed': True, 'root_approved_at': now,
    'root_reader': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root',
    'packet_freeze': str(freeze_path.relative_to(R)), 'packet_freeze_sha256': digest(freeze_path),
    'root_review_scope': 'All 64 ID-to-tier/case mappings, all 32 complete case comparisons, scope report, search log, all 62 source-catalog scope/access/reader boundaries, all 61 distinct raw bodies including the one incomplete prefix, all 21 cleaned-library statements, all seven AI-method records and five upstream-credit limitations, all library/integration credit metadata, and all 63 distinct bibliography records. The 15 integration statements occur among the raw bodies. Their full proof reread belongs to /root/sources, not root. Frozen artifact hashes and all 266 retained historical events verified programmatically. Original source receipt read limits are retained; no recursive human-proof audit is asserted.',
    'root_current_primary_reading_interval_utc': ['2026-12-10T06:30:56+00:00', now],
    'root_current_primary_readings': root_reads,
    'other_root_readings': 'Earlier complete root readings of the original lifting assertion, Deligne letter, Bergman compactness and full pro-Tor source passages are recorded in their separate immutable receipts; this approval does not redatestamp or broaden them.',
    'human_placements': placements,
    'held_rows': [{'eid': held[0]['row_id'], 'reason': 'The original imported JSON stops after 4000 characters. The stronger current witness does not restore its missing wording or credits. The visible prefix is read and preserved; no whole-entry placement.', 'whole_entry_tier': ''}],
    'scope_clarifications': [
        'EGA IV4, Erratum IV 8, p. 347 suppresses Proposition 19.3.12 because its proof is erroneous. Shorthand descriptions of withdrawal of the proof in the frozen comparison must be read with this exact correction: the proposition is suppressed, not merely its proof. This does not by itself refute the assertion, whose independent reconstruction is separately recorded.',
        'The closed quotient case has a closed ideal, as the raw statement explicitly says; no claim for arbitrary non-ideal subgroups is made.',
        'Descriptions of the assembled current form as new distinguish it from the inspected component statements only. They are not a priority claim or a certificate of exhaustive literature absence.',
        'Local and nonlocal pro-Tor variants remain distinct. The broad whole IDs have tier (d); the historical local result is credited to Deligne. The arbitrary-base field classification remains distinct from his Artinian presentation assertion.',
        'The continuous extension criterion is the Yoneda reformulation of EGA 19.2.2. The strict quotient statement allows infinite free rank and an intermediate submodule that need not be a target-algebra submodule.',
        'For semi-exactness, the human letter supplies the explicit middle-exactness statement without a printed proof. EGA 19.4.7 supplies its named smoothness consequence; it is not itself a printed middle-exactness theorem.',
        'Access tier (a) includes human statements without a printed proof under the task rule. Bibliography verification claims inherited from an AI manuscript remain historical metadata unless a current actual-access receipt verifies the cited passage.'
    ],
    'validation': {'frozen_packet_files_verified': len(freeze['files']) + 3,
                   'distinct_human_local_files_hash_verified': len(file_bindings),
                   'raw_variant_bindings_verified': 86, 'historical_events_preserved': 266,
                   'tier_counts': {'a': 26, 'b': 0, 'c': 0, 'd': 37},
                   'no_whole_entry_provenance_on_ai_material': True},
    'protected_files_before': before,
    'new_mathematical_checks': 0, 'new_strict_progress': 0,
    'printed_admission': False, 'tome_b_opened': False, 'all_prior_freezes_preserved': True
}
OUT.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + '\n')
OUT.chmod(0o444)
assert before == {str(p.relative_to(R)): digest(p) for p in protected}
print(json.dumps({'approved_at': now, 'placements': 63, 'held': 1,
                  'approval_sha256': digest(OUT), 'tiers': {'a': 26, 'd': 37}}, indent=2))
