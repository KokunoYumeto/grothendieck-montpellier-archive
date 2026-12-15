#!/usr/bin/env python3
"""Freeze seven additive Picard provenance proposals, never central statuses.

Only identity, source-capture, history and output consistency are validated.
No mathematical test, independent-credit event, approval or chapter is created.
"""
from pathlib import Path
from datetime import datetime, timezone
import argparse
import collections
import copy
import hashlib
import importlib.util
import json
import os

ROOT = Path(__file__).resolve().parents[3]
R = ROOT / 'SERIES_BOOK_I/TOME_I_B/records'
W = ROOT / 'work/tome_b_picard_provenance'
PREFIX = 'HUMAN_PICARD_04_REMAINING'
DATA = Path(__file__).with_name('picard_human_remaining_04_data.py')
WHO = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root/deligne_sa12_check_register; effort not exposed by the session'
BASE = {
    'HUMAN_PICARD_01_SCOPE_INVENTORY.json': 'cadeb4bc175c1770cf4d9ad61f89a5845251936b6cd6d3ee3cedf3ce43b62194',
    'HUMAN_PICARD_01_HISTORICAL_BINDINGS.json': '65c01fdf29ed10a2ba5d3d5e354738d1cb61a6e182977613cbc81721dd2097f5',
    'HUMAN_PICARD_02_FREEZE.json': '6a92e3cdd935b8ef86f6e79ad12d9ee11c246ad44f75bd4770807ed262152b62',
    'HUMAN_PICARD_02_ENTRY_MAP.json': '0a693d5ad5a4e10ef82ef7b36986f46ca9d05eb0dd3244c30d49a8665d4030bd',
    'HUMAN_PICARD_02_SOURCE_RECEIPTS.json': 'f5e3c7970417f8041cbee8157ca4b9fedabd3613d21ba148aaec6c6013270088',
    'HUMAN_PICARD_SOURCE_AUTHOR_ADDENDUM_01.json': '8e68b0e4081d5a69449d900529161b7feee42a66466cdf516b224c54d2214847',
    'HUMAN_PICARD_03_PRIORITY_FREEZE.json': '478f9858ea0297549478500e0626c86d765635c99a3ae2fea646e101fdcf7298',
    'HUMAN_PICARD_03_PRIORITY_SUPPLEMENT.json': 'c65e78ccd39a805dc52cf5cc782d5986bbeca984d4171d9ea6e21b1091b7a2ea',
}
AI_PATH = 'inputs/TOME_I_B/our_papers/public/2612.00257v1/descent_of_proper_families_and_abelian_schemes.tex'


def now(): return datetime.now(timezone.utc).isoformat()
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p): return json.loads(p.read_text())
def rel(p): return str(p.relative_to(ROOT))
def bind(p): return {'path': rel(p), 'sha256': digest(p), 'bytes': p.stat().st_size}


def new(p, obj):
    raw = obj if isinstance(obj, bytes) else (json.dumps(obj, ensure_ascii=False, indent=2) + '\n').encode()
    fd = os.open(p, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o444)
    with os.fdopen(fd, 'wb') as f: f.write(raw)
    return bind(p)


def module(p, name):
    spec = importlib.util.spec_from_file_location(name, p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def span(p, a, b):
    lines = p.read_bytes().splitlines(keepends=True)
    assert 1 <= a <= b <= len(lines)
    return {'source_path': rel(p), 'line_start': a, 'line_end': b,
            'sha256': hashlib.sha256(b''.join(lines[a-1:b])).hexdigest(),
            'whole_file_sha256': digest(p),
            'byte_rule': 'UTF-8 file splitlines(keepends=True), one-based inclusive bounds; original line endings retained'}


def verify_span(s):
    expected = span(ROOT / s['source_path'], s['line_start'], s['line_end'])
    assert expected == s, s['source_path']


def capture_index():
    index, bindings, failures = {}, [], []
    for n in (18, 19, 20, 21):
        p = W / f'PRIMARY_FETCH_{n:02d}.json'
        bindings.append(bind(p))
        for c in read(p):
            if 'sha256' in c:
                assert digest(ROOT / c['path']) == c['sha256'], c['key']
                index[c['key']] = c
            else:
                failures.append({'receipt': rel(p), **c})
    return index, bindings, failures


def source_cards(data, captures, moment):
    cards = []
    for s in data.SOURCES:
        if 'reuse_path' in s:
            p = ROOT / s['reuse_path']
            assert digest(p) == s['reuse_sha256']
            cap = {'path': rel(p), 'sha256': digest(p), 'bytes': p.stat().st_size,
                   'url': s['url'], 'status': 'Earlier original capture reused; no new acquisition clock.'}
        else:
            cap = captures[s['capture']]
            p = ROOT / cap['path']
        card = {'source_key': s['key'], 'full_source': s['title'],
                'human_source': True, 'component_access_tier': 'a',
                'primary_url': cap['url'], 'local_files': [bind(p)],
                'exact_locator': s['locator'], 'actual_text_read_pdf_pages': s['pages'],
                'actual_visual_read_pdf_pages': s['visual_pages'],
                'printed_proof_boundary': s['proof'], 'access_and_scope_boundary': s['boundary'],
                'capture': cap, 'actual_reader': WHO, 'reading_confirmed_as_of_utc': moment,
                'clock_boundary': 'Real confirmation clock; capture clocks remain separate. No per-page reading clock is invented.',
                'recursive_all_references_read': False, 'new_mathematical_verdict': False,
                'human_expert_review': 'none recorded'}
        if 'images' in s:
            card['viewed_image_bindings'] = [bind(W / 'visual' / name) for name in s['images']]
        cards.append(card)
    for s in data.STACKS:
        cap = captures['Stacks_' + s['tag']]
        cards.append({'source_key': 'Stacks_' + s['tag'],
                      'full_source': 'The Stacks Project Authors, current online text, ' + s['locator'] + ', tag ' + s['tag'] + '.',
                      'human_source': True, 'component_access_tier': 'a', 'primary_url': cap['url'],
                      'local_files': [bind(ROOT / cap['path'])],
                      'exact_locator': s['locator'] + ', tag ' + s['tag'],
                      'actual_read_scope': s['read'], 'method_read': s['method'],
                      'printed_proof_boundary': s['proof'], 'access_and_scope_boundary': s['boundary'],
                      'capture': cap, 'actual_reader': WHO, 'reading_confirmed_as_of_utc': moment,
                      'clock_boundary': 'Real confirmation clock; capture clocks are separate and no earlier per-reading time is fabricated.',
                      'recursive_all_references_read': False, 'new_mathematical_verdict': False,
                      'human_expert_review': 'none recorded'})
    assert len(cards) == len({s['source_key'] for s in cards}) == 16
    return cards


def ai_exposure(moment):
    p = ROOT / AI_PATH
    lines = p.read_text().splitlines()
    twin = ROOT / 'inputs/TOME_I_B/field/hexagon/2612.00257v1/descent_of_proper_families_and_abelian_schemes.tex'
    # A second existing location is recorded only when it is actually identical.
    twins = [bind(twin)] if twin.exists() and digest(twin) == digest(p) else []
    return {
        'kind': 'Exposure to an existing AI-authored imported proof; not a human source or a new independent check',
        'source': bind(p), 'byte_identical_existing_locations': twins,
        'version_boundary': 'The path ends in v1, but the actual header identifies Version 2, 2 December 2026. The actual bytes, not the directory suffix, determine this reading.',
        'actual_read_spans': [span(p, 1, 327), span(p, 679, 725)],
        'not_fully_read_spans': [{'line_start': 328, 'line_end': 678}],
        'whole_paper_read': False,
        'author_and_review_credit_raw_header': lines[:3],
        'credit_binding': span(p, 1, 3),
        'historical_review_record_binding': span(p, 699, 699),
        'credit_interpretation': 'GPT-6 Astra, ChatGPT Pro mode, OBJ_H037, 26 November 2026: example and special cases; Claude Opus 5.5 at effort max, 1 December 2026: theorems and text; GPT-6 Astra, ChatGPT Pro mode, 2 December 2026: historical review. No human expert check is recorded by these credits.',
        'inspected_argument_components': [
            'Introductory object-descent and extension statements, exact function equalizer, and complete elliptic cusp example.',
            'Complete-local parameter descent and approximation, including stated deformation-theoretic imports.',
            'The current proper-cover formal-algebraization proof, with its nilpotent, modification and contraction steps.',
            'Full faithfulness, prescribed full torsion comparison, connected-puncture proper descent and finite-normalization extension in the read window.',
            'Final SGA 7 application remarks, credit record and bibliography.'
        ],
        'unread_original_human_imports': [
            'Schlessinger, Theorem 2.11, original complete proof.',
            'Artin, original contraction theorem, complete proof.',
            'Full flattening and all formal GAGA inputs in their original human proofs.',
            'Brochard, Proposition 2.14, original complete proof.',
            'All recursive trace, moduli, étale descent and commutative-algebra references.'
        ],
        'actual_reader': WHO, 'reading_confirmed_as_of_utc': moment,
        'reading_mode': 'Source-aware comparison after exposure to supplied AI statements and proofs',
        'human_source': False, 'human_expert_review': 'none recorded',
        'independent_reconstruction': False, 'full_main_independent_accepted': False,
        'new_check_event_registered': False, 'new_mathematical_verdict': False,
        'all_recursive_imports_read': False,
    }


def build():
    parents = []
    for name, h in BASE.items():
        p = R / name
        assert digest(p) == h, name
        parents.append(bind(p))
    helpers = module(Path(__file__).with_name('picard_human_audit_02.py'), 'picard_helpers_04')
    data = module(DATA, 'picard_remaining_data_04')
    base = read(R / 'HUMAN_PICARD_02_ENTRY_MAP.json')
    prior = read(R / 'HUMAN_PICARD_03_PRIORITY_SUPPLEMENT.json')
    author = read(R / 'HUMAN_PICARD_SOURCE_AUTHOR_ADDENDUM_01.json')
    moment = now()
    captures, acquisitions, failures = capture_index()
    added = source_cards(data, captures, moment)
    sources = copy.deepcopy(read(R / 'HUMAN_PICARD_02_SOURCE_RECEIPTS.json')['sources'])
    sources += copy.deepcopy(prior['new_human_sources']) + added
    source_map = {s['source_key']: s for s in sources}
    assert len(sources) == len(source_map) == 83
    source_map['SGA7VIII']['full_source'] = author['superseding_full_source']
    for s in sources:
        for b in s['local_files'] + s.get('viewed_image_bindings', []):
            assert digest(ROOT / b['path']) == b['sha256'], b['path']
    entries = copy.deepcopy(base['entries'])
    index = {e['row_id']: e for e in entries}
    for e in prior['entries']:
        index[e['row_id']] = copy.deepcopy(e)
    entries = [index[e['row_id']] for e in entries]
    pending = {e['row_id'] for e in entries if e['whole_entry_tier_proposed'] is None}
    assert pending == set(prior['pending_row_ids']) and len(pending) == 7
    new_ids = []
    for case in data.CASES:
        e = next(e for e in entries if e['case_key'] == case['label'])
        assert e['row_id'] in pending
        e.update({'whole_entry_tier_proposed': 'd',
                  'placement_state': 'proposal for root review; not accepted by this packet',
                  'checked_scope_latex': case['scope'], 'human_source_keys': case['keys'],
                  'whole_statement_reason': case['reason'], 'remaining_limitations': case['limits'],
                  'scope_comparison_matrix': [dict(zip(('part', 'human_component', 'current_joining_step_or_limit'), v)) for v in case['matrix']],
                  'dependency_reading_boundaries': [dict(zip(('role', 'read', 'not_read'), v)) for v in case['dependencies']],
                  'reading_confirmed_as_of_utc': moment, 'search_record_key': 'bounded-priority-search-04',
                  'proposal_history_base_sha256': BASE['HUMAN_PICARD_02_ENTRY_MAP.json']})
        e['supplement_applied_fields'].append('remaining_exact_placement_supplement_04')
        helpers.refresh_sources(e, source_map)
        assert chr(92) * 2 not in e['checked_scope_latex'], e['case_key']
        new_ids.append(e['row_id'])
    assert len(set(new_ids)) == 7 and set(new_ids) == pending
    for e in entries:
        helpers.check_entry(e)
        assert all(k in source_map for k in e['human_source_keys'])
    counts = collections.Counter(e['whole_entry_tier_proposed'] for e in entries)
    assert counts == {'a': 6, 'd': 36}
    groups = copy.deepcopy(base['groups'])
    for g in groups:
        tiers = {next(e['whole_entry_tier_proposed'] for e in entries if e['row_id'] == rid) for rid in g['row_ids']}
        assert len(tiers) == 1
        g['whole_entry_tier_proposed'] = tiers.pop()
    gc = collections.Counter(g['whole_entry_tier_proposed'] for g in groups)
    assert len(groups) == 41 and gc == {'a': 5, 'd': 36}
    stat = {**base['counts'], 'proposed_tier_d_occurrences': 36, 'pending_occurrences': 0,
            'proposed_tier_d_groups': 36, 'pending_groups': 0,
            'newly_proposed_occurrences_in_this_supplement': 7,
            'human_source_records': 83, 'new_source_records': 16,
            'selected_occurrences_with_provenance_proposal': 42,
            'volume_statements_outside_selected_set': 307}
    repeated = [
        {'source_key': 'Archive59', 'actual_read_scope': 'Original scan 13, manuscript folio 12, visually reread; cancellations and partly ambiguous marginal handwriting retained.',
         'source_bindings': source_map['Archive59']['local_files'],
         'viewed_image_bindings': [bind(W / 'visual/Groth_Archive_cote59_pdf013.png')]},
        {'source_key': 'ACM2024', 'actual_read_scope': 'Whole original PDF page 13 reread, including all of Section 1.7.2 and the neighboring 1.7.3; the previous standing-convention and title readings remain separately bound.',
         'source_bindings': source_map['ACM2024']['local_files']},
    ]
    for s in repeated:
        s.update(actual_reader=WHO, reading_confirmed_as_of_utc=moment, recursive_all_references_read=False)
    exposure = ai_exposure(moment)
    search = {
        'packet': PREFIX, 'search_record_key': 'bounded-priority-search-04', 'recorded_at_utc': moment,
        'reader': WHO, 'kind': 'Bounded primary-source searches and acquisitions; no exhaustive priority claim',
        'query_topics_actually_searched': [
            'Genus-one curves, Jacobians, torsors, degree-one Picard schemes and explicit real complete intersections.',
            'Euler characteristic of external products, Riemann–Roch for curves, and the Künneth formula.',
            'Krishnamoorthy–Pál normal-base extension of abelian schemes via full torsion groups.',
            'Romagny–Rydh–Zalamansky effective epimorphisms, canonical finite factorizations and the cusp equalizer.',
            'McQuillan version 3 algebraization, proper modifications, nilpotents and the exact consistency hypotheses.',
            'Moret-Bailly flat gluing/descent and its original setup.',
            'Polynomial-ring local dimensions, henselization, equality of completions, étale smooth coordinates and henselian lifting.'
        ],
        'acquisition_receipts': acquisitions, 'failed_acquisitions': failures,
        'auxiliary_reading_not_counted_as_a_source_card': {
            'capture': captures['Harpaz_Rational_Elliptic_Fibrations'],
            'actual_read_scope': 'Whole PDF 1–9, especially genus-one/Jacobian/torsor discussion in Section 2, PDF 4–5.',
            'reason_excluded_from_placement_credit': 'Narrower number-field course context; Taelman Section 2 supplies the inspected arbitrary-scheme formulation used in the proposals.',
            'reading_confirmed_as_of_utc': moment,
        },
        'already_registered_capture_not_recounted': {'key': 'Stacks_03BM', 'registered_in': 'HUMAN_PICARD_03_PRIORITY_SUPPLEMENT.json'},
        'excluded_search_hits': 'AI-authored or unclear-origin mirrors, including OpenMaths/LeanTrough-style results, were not treated as human primary sources; no provenance credit is based on those hits.',
        'scope_boundary': 'Searches and full bounded readings identify human components. Failure to locate the whole current assembly is not evidence of novelty.',
        'root_approval': False, 'central_status_mutations': 0, 'independent_credits_added': 0,
    }
    source_record = {
        'packet': PREFIX, 'recorded_at_utc': moment, 'reader': WHO,
        'kind': 'Cumulative source-card view, with sixteen additive cards and an explicitly applied author addendum',
        'sources': sources, 'new_source_keys': [s['source_key'] for s in added],
        'human_source_records': 83, 'new_source_records': 16,
        'additional_primary_readings': repeated,
        'author_addendum_application': {'source_key': 'SGA7VIII', 'superseding_full_source': author['superseding_full_source'],
                                       'binding': bind(R / 'HUMAN_PICARD_SOURCE_AUTHOR_ADDENDUM_01.json')},
        'inherited_immutable_inputs': parents, 'all_recursive_imports_read': False,
        'human_expert_review': 'none recorded', 'mathematical_correctness_tested': False,
        'source_copies_in_deliverable': 0,
    }
    target_conventions = [
        span(ROOT / 'inputs/TOME_I_B/volumes/VOL_III_C_PICARD/papers/paper_05/extensions/VOL_III_C_PICARD_papers_05b_extensions.tex', 69, 107),
        span(ROOT / 'inputs/TOME_I_B/volumes/VOL_III_C_PICARD/papers/paper_05/torsors/VOL_III_C_PICARD_papers_05a_torsors.tex', 883, 917),
        span(ROOT / 'inputs/TOME_I_B/volumes/VOL_III_C_PICARD/papers/paper_10/VOL_III_C_PICARD_papers_10.tex', 206, 211),
        span(ROOT / 'inputs/TOME_I_B/volumes/VOL_III_C_PICARD/papers/paper_10/VOL_III_C_PICARD_papers_10_completion.tex', 209, 225),
    ]
    packet = {
        'packet': PREFIX, 'recorded_at_utc': moment, 'reader': WHO,
        'kind': 'Additive source-aware provenance proposals; cumulative view of the selected exact occurrences',
        'application_order': ['HUMAN_PICARD_02_ENTRY_MAP.json', 'HUMAN_PICARD_SOURCE_AUTHOR_ADDENDUM_01.json',
                              'HUMAN_PICARD_03_PRIORITY_SUPPLEMENT.json', PREFIX + '_ENTRY_MAP.json'],
        'application_boundary': 'Only the seven listed new proposals replace their earlier pending proposal fields. Earlier statements, proof bytes, source receipts, freezes and historical reviews remain unchanged. This view does not replace separate root approval records.',
        'inherited_immutable_inputs': parents, 'entries': entries, 'groups': groups,
        'new_whole_entry_proposal_row_ids': new_ids, 'counts': stat,
        'new_target_read_bindings': target_conventions,
        'source_receipts_file': 'SERIES_BOOK_I/TOME_I_B/records/' + PREFIX + '_SOURCE_RECEIPTS.json',
        'ai_exposure_file': 'SERIES_BOOK_I/TOME_I_B/records/' + PREFIX + '_AI_IMPORT_EXPOSURE.json',
        'historical_binding_sha256': BASE['HUMAN_PICARD_01_HISTORICAL_BINDINGS.json'],
        'all_131_historical_check_events_retained': True,
        'human_statement_access_rule': 'An exact accessible human statement can qualify for tier (a) even if a printed proof is absent. The seven (d) proposals reflect whole-scope joining arguments, not proof absence or time pressure.',
        'root_approval': False, 'selected_42_provenance_proposals_complete': True,
        'whole_volume_human_phase_complete': False, 'selected_local_target_texts_read_complete': True,
        'all_imported_proofs_read': False, 'all_key_primary_dependencies_read': False,
        'central_status_mutations': 0, 'independent_credits_added': 0,
        'new_mathematical_verdicts': 0, 'printed_statements': [],
        'mathematical_status': 'review unfinished; no new verdict',
    }
    outputs = [new(R / (PREFIX + '_ENTRY_MAP.json'), packet),
               new(R / (PREFIX + '_SOURCE_RECEIPTS.json'), source_record),
               new(R / (PREFIX + '_AI_IMPORT_EXPOSURE.json'), exposure),
               new(R / (PREFIX + '_SEARCH_RECORDS.json'), search)]
    notes = [
        '# Picard: seven remaining selected provenance placements', '',
        f'Recorded at {moment}. Reader: {WHO}.', '',
        'This supplement proposes tier (d) for seven exact occurrences previously left pending. The selected set now has 42 occurrence proposals: 6 in (a), 36 in (d), none in (b) or (c), and none pending. Its 41 provenance groups contain 5 in (a) and 36 in (d). These are proposal counts; separate root approval records remain authoritative.', '',
        'The full volume inventory has 12 papers and 349 statement occurrences. The 307 occurrences outside this selected set have not been placed by this packet. Completion of the selected provenance comparisons does not complete the volume’s human phase, mathematical examination, or recursive reading of imported proofs.', '',
        'No central status, independent-credit event, current mathematical verdict or printed statement is created. All original raw hashes, 131 historical check events and AI credits are retained by binding. No source bodies are copied into the deliverable.', '',
        '## Exact new proposals', '',
        '| Exact occurrence | Proposed tier | Comparison |', '|---|---|---|',
    ]
    current = [e for e in entries if e['row_id'] in new_ids]
    for e in current:
        notes.append('| `' + e['row_id'] + '` | (d) | ' + e['statement_label'] + ' |')
    for e in current:
        notes += ['', '## ' + e['statement_label'], '',
                  'Exact occurrence: `' + e['row_id'] + '`.', '', e['checked_scope_latex'], '',
                  e['whole_statement_reason'], '', '| Part | Inspected human component | Current joining step or limit |',
                  '|---|---|---|']
        for m in e['scope_comparison_matrix']:
            notes.append('| ' + m['part'] + ' | ' + m['human_component'] + ' | ' + m['current_joining_step_or_limit'] + ' |')
        notes += ['', e['remaining_limitations'], '', 'Human source locators:', '']
        for k in e['human_source_keys']:
            notes.append('- ' + k + ': ' + source_map[k]['exact_locator'] + '. [' + source_map[k]['full_source'] + '](' + source_map[k]['primary_url'] + ')')
    notes += ['', '## Source and proof boundaries', '',
              'There are 83 cumulative human source cards, of which 16 are new. The current cards record whether the displayed proof was read, whether it is an announced statement, which original imports remain unopened, and the exact field, flatness, normality, finiteness or consistency assumptions. The SGA 7 VIII author correction is applied from the separate frozen addendum; SGA 7 IX is credited to Grothendieck, with the Raynaud appendix separately identified.', '',
              'The RRZ polynomial cusp equalizer is explicitly human prior work. The completed elliptic construction, the corrected object-descent package and the reduction from arbitrary proper covers are separately described as current joining steps. The McQuillan and Moret-Bailly sources are not expanded beyond their inspected hypotheses.', '',
              'The imported ProperDescent text was read at lines 1–327 and 679–725; its middle lines 328–678 were not read in full here. Its actual Version 2 header and all author/review credits are bound in the AI exposure record. The source-aware reading does not grant independent credit or validate historical reviewer claims.', '',
              'Harpaz’s course notes were read at the bounded initial pages but receive no separate placement credit because the Taelman formulation supplies the arbitrary-scheme scope. Failed Milne and MIT acquisitions are preserved without reading claims. Stacks 03BM was already counted in supplement 03 and is not counted again.', '',
              'Acquisition clocks and reading-confirmation clocks are distinct. Every reported confirmation clock is the actual build time; no earlier per-page clock is fabricated. Byte-identical copies remain locations, and input crosswalk relations are not promoted to identities.', '']
    outputs.append(new(R / (PREFIX + '_SCOPE_COMPARISON.md'), '\n'.join(notes).encode()))
    columns = ['row_id', 'whole_entry_tier_proposed', 'raw_text_sha256', 'whole_file_sha256',
               'human_source_keys', 'source_locators', 'mathematical_status', 'root_approval', 'printed']
    tsv = ['\t'.join(columns)]
    for e in entries:
        vals = []
        for key in columns:
            value = e[key]
            vals.append(json.dumps(value, ensure_ascii=False) if isinstance(value, (list, bool)) else str(value))
        assert all('\t' not in v and '\n' not in v for v in vals)
        tsv.append('\t'.join(vals))
    outputs.append(new(R / (PREFIX + '_ENTRY_MAP.tsv'), ('\n'.join(tsv) + '\n').encode()))
    validation = {
        'packet': PREFIX, 'checked_at_utc': now(), 'kind': 'Mechanical identity and capture validation only',
        'counts': stat, 'all_42_raw_statement_and_local_proof_bindings_match': True,
        'all_prior_frozen_input_bindings_match': True, 'all_83_source_keys_unique_and_resolve': True,
        'all_source_capture_hashes_match': True, 'seven_new_row_ids_exactly_equal_previous_pending_set': True,
        'all_131_inherited_historical_events_retained_by_binding': True,
        'ai_import_read_spans_and_credits_bound': True, 'no_crosswalk_identity_propagation': True,
        'no_parsed_double_backslashes_in_new_checked_scopes': True,
        'no_central_mutations': True, 'no_approvals_or_independent_credits': True,
        'no_printed_entries': True, 'no_source_copies_in_deliverable': True,
        'mathematical_correctness_tested': False, 'all_imported_proofs_read': False,
    }
    outputs.append(new(R / (PREFIX + '_VALIDATION.json'), validation))
    freeze = {'packet': PREFIX, 'frozen_at_utc': now(), 'reader': WHO, 'outputs': outputs,
              'code': [bind(Path(__file__)), bind(DATA), bind(Path(__file__).with_name('picard_human_audit_02.py'))],
              'inherited_immutable_inputs': parents, 'counts': stat, 'source_aware_only': True,
              'root_approval': False, 'central_status_mutations': 0,
              'verify_command': 'python SERIES_BOOK_I/TOME_I_B/code/picard_human_remaining_04.py --verify-frozen'}
    frozen = new(R / (PREFIX + '_FREEZE.json'), freeze)
    os.chmod(Path(__file__), 0o444)
    os.chmod(DATA, 0o444)
    print(json.dumps({'freeze': frozen, 'counts': stat, 'outputs': outputs}, ensure_ascii=False, indent=2))


def verify():
    frozen = read(R / (PREFIX + '_FREEZE.json'))
    for b in frozen['outputs'] + frozen['code'] + frozen['inherited_immutable_inputs']:
        assert digest(ROOT / b['path']) == b['sha256'], b['path']
    helpers = module(Path(__file__).with_name('picard_human_audit_02.py'), 'picard_helpers_04_verify')
    packet = read(R / (PREFIX + '_ENTRY_MAP.json'))
    sr = read(R / (PREFIX + '_SOURCE_RECEIPTS.json'))
    ai = read(R / (PREFIX + '_AI_IMPORT_EXPOSURE.json'))
    search = read(R / (PREFIX + '_SEARCH_RECORDS.json'))
    for e in packet['entries']: helpers.check_entry(e)
    for b in packet['new_target_read_bindings']: verify_span(b)
    for s in sr['sources']:
        for b in s['local_files'] + s.get('viewed_image_bindings', []):
            assert digest(ROOT / b['path']) == b['sha256'], b['path']
    for s in sr['additional_primary_readings']:
        for b in s['source_bindings'] + s.get('viewed_image_bindings', []):
            assert digest(ROOT / b['path']) == b['sha256'], b['path']
    for b in [ai['source']] + ai['byte_identical_existing_locations']:
        assert digest(ROOT / b['path']) == b['sha256'], b['path']
    for s in ai['actual_read_spans'] + [ai['credit_binding'], ai['historical_review_record_binding']]: verify_span(s)
    for b in search['acquisition_receipts']:
        assert digest(ROOT / b['path']) == b['sha256'], b['path']
    assert len(packet['entries']) == 42 and len(packet['groups']) == 41
    assert len(sr['sources']) == 83 and len(sr['new_source_keys']) == 16
    assert len(packet['new_whole_entry_proposal_row_ids']) == 7
    assert not packet['root_approval'] and not packet['independent_credits_added']
    assert not packet['central_status_mutations'] and not packet['printed_statements']
    print(json.dumps({'verified_at_utc': now(), 'freeze_sha256': digest(R / (PREFIX + '_FREEZE.json')),
                      'counts': packet['counts'], 'mutations': 0, 'mathematical_correctness_tested': False}, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify-frozen', action='store_true')
    args = parser.parse_args()
    verify() if args.verify_frozen else build()
