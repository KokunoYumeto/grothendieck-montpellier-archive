#!/usr/bin/env python3
"""Actual fourth review; provenance and checks of inherited proofs are not movement."""
from pathlib import Path
import collections, csv, datetime, hashlib, json

R = Path(__file__).resolve().parents[1]
D = R / 'records'
START = datetime.datetime(2026, 12, 10, 0, 49, 12, tzinfo=datetime.timezone.utc)
NOW = datetime.datetime.now(datetime.timezone.utc)
assert NOW >= START + datetime.timedelta(hours=6), 'Review 04 is not yet due'
OUT = D / 'PROGRESS_REVIEW_04.json'
assert not OUT.exists(), 'A dated review is immutable'

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):
    with p.open(newline='') as f: return list(csv.DictReader(f, delimiter='\t'))
def write(p, rr):
    with p.open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rr[0]), delimiter='\t')
        w.writeheader(); w.writerows(rr)

prior = json.loads((D / 'PROGRESS_REVIEW_03.json').read_text())
assert prior['strict_movement'] and prior['consecutive_reviews_without_movement'] == 0
old = {x['row_id']: x for x in rows(D / 'PROGRESS_REVIEW_03_ROWS.tsv')}
inv = rows(R / 'INVENTORY.tsv')
adj = rows(D / 'ADJUDICATIONS.tsv')
ad = {x['row_id']: x for x in adj}
human = {x['row_id']: x for x in rows(D / 'HUMAN_ENTRY_CENSUS.tsv')}
assert len(inv) == len(old) == len(human) == 10440
assert all(x['statement'] == x['place'] == '' and x['printed_label'] == 'not printed' for x in inv)

# These are exact inherited theorem formulations with supplied proofs. The new
# work checks their full scope; none was an inherited unresolved question.
allowed_new_checks = {
    'PAPER:a2e9a6c5a208:theorem-deligne-tor',
    'PAPER:834f8b2ba46f:theorem-deligne-tor',
    'E:RESEARCH_SA23:SA23-B1-3',
    'E:VOL_III_D_SCHEMES:theorem-deligne-pro-tor-comparison',
    'PAPER:a2e9a6c5a208:theorem-deligne-fields',
    'PAPER:834f8b2ba46f:theorem-deligne-fields',
    'E:RESEARCH_SA23:SA23-B2-2',
    'E:VOL_III_D_SCHEMES:theorem-algebraic-field-universal-artinian-lifting'
}
new_checks = []
for a in adj:
    previous = old[a['row_id']]['current_math_status']
    if previous == 'not yet individually adjudicated':
        assert a['row_id'] in allowed_new_checks, ('Additional row requires individual movement review', a['row_id'])
        assert a['mathematical_status'] == 'proved'
        new_checks.append({'row_id': a['row_id'], 'checked_scope': a['checked_scope'],
                           'reason_not_strict_movement': 'New complete check of an inherited theorem with a supplied proof, not a resolution of an inherited undecided or open assertion.',
                           'proof_record': a['proof_record'], 'proof_sha256': a['proof_sha256'],
                           'comparison_record': a['comparison_record'], 'comparison_sha256': a['comparison_sha256']})
    else:
        assert previous == a['mathematical_status'], ('Changed prior status requires review', a['row_id'])
    for kind in ('proof', 'comparison'):
        assert sha(R / a[kind + '_record']) == a[kind + '_sha256']

snap = []
for i in inv:
    key = i['row_id']; a = ad.get(key); h = human[key]
    excluded = 'MELLIN' in key.upper() or '17_mellin_quotients' in (i.get('source', '') + ' ' + i.get('source_id', '')).lower()
    gate = ('Permanently excluded by the controlling prompt. Preserve the traceable input row; do not open, use, print or transfer its results.' if excluded else a['remaining_admission_work'] if a else 'Exact human placement and mathematical admission remain pending; no mathematical openness verdict inferred from work not yet done.')
    snap.append({'row_id': key,
                 'current_math_status': i['status'] or ('excluded from admission' if excluded else 'not yet individually adjudicated'),
                 'checked_scope': a['checked_scope'] if a else '',
                 'human_tier': h['whole_entry_tier'] or ('excluded' if excluded else 'pending'),
                 'remaining_gate': gate,
                 'inherited_status_metadata': old[key]['inherited_status_metadata'],
                 'printed_label': i['printed_label'],
                 'evidence': a['proof_record'] + '; ' + a['comparison_record'] if a else 'records/SOURCE_RECORDS.jsonl; records/INPUT_CHECKS.tsv',
                 'inherited_metadata_origin': 'Unchanged inherited assertions from review03; no new conclusion inferred from metadata.',
                 'source_placement_evidence': h['evidence']})
write(D / 'PROGRESS_REVIEW_04_ROWS.tsv', snap)
groups = rows(D / 'PROGRESS_REVIEW_03_QUESTION_GROUPS.tsv')
for g in groups:
    ids = g['associated_rows'].split('; ')
    g['rows_with_current_mathematical_checks'] = '; '.join(x for x in ids if x in ad)
    g['current_gate'] = 'No whole-question conclusion inferred from this broad inherited grouping. Exact current scopes and remaining gates are in PROGRESS_REVIEW_04_ROWS.tsv.'
    if 'E:DOSSIER_EGA_SGA:C-SA13-227' in ids:
        g['current_gate'] += ' The valuation assertion and Gauss repair retain their previous verdict, already counted at review03. Model compatibility and the whole inherited group remain separate.'
write(D / 'PROGRESS_REVIEW_04_QUESTION_GROUPS.tsv', groups)
hc = json.loads((D / 'HUMAN_ENTRY_CENSUS.json').read_text())
names = ['HENSELIAN_A_ISOLATED_ROOT_COMPARISON_RECEIPT.json',
         'HENSELIAN_B_CLEAN_ROOT_COMPARISON_RECEIPT.json',
         'MEROMORPHIC_ISOLATED_ROOT_COMPARISON_RECEIPT.json',
         'UNIFORM_PRESENTATIONS_ISOLATED_ROOT_COMPARISON_RECEIPT.json',
         'POWER_SERIES_ISOLATED_ROOT_COMPARISON_RECEIPT.json',
         'POSITIVE_CHARACTERISTIC_ISOLATED_ROOT_COMPARISON_RECEIPT.json',
         'NETWORK_MAIN_ISOLATED_ROOT_COMPARISON_RECEIPT.json',
         'NETWORK_SOURCE_ISOLATED_ROOT_COMPARISON_RECEIPT.json',
         'PROARTINIAN_LIFTING_ISOLATED_ROOT_COMPARISON_RECEIPT.json',
         'DELIGNE_PRO_TOR_ISOLATED_ROOT_COMPARISON_RECEIPT.json']
if (D / 'APPROVED_DELIGNE_FIELDS_ISOLATED.json').exists():
    names.append('DELIGNE_FIELDS_ISOLATED_ROOT_COMPARISON_RECEIPT.json')
strict = []
for name in names:
    p = D / 'independent' / name
    x = json.loads(p.read_text())
    strict.append({'path': str(p.relative_to(R)), 'sha256': sha(p), 'exact_rows': x['exact_rows']})
count = prior['consecutive_reviews_without_movement'] + 1
assert count == 1
review = {'review_number': 4, 'actual_review_at': NOW.isoformat(), 'started_at': START.isoformat(),
          'elapsed_seconds': (NOW - START).total_seconds(), 'previous_review_at': prior['actual_review_at'],
          'strict_movement': False, 'mathematical_questions_moved': 0, 'movement': [],
          'consecutive_reviews_without_movement': count,
          'decision': 'Continue Tome A. One consecutive review without strict movement; the two-review stopping condition has not been reached.',
          'next_review_due_utc': (START + datetime.timedelta(hours=7)).isoformat(),
          'main_question': 'Tome A complete under all controlling conditions.',
          'current_main_gate': 'Whole-volume human provenance, exact proof admission and complete chapter writing remain incomplete. No complete chapter or printed statement. No strictly smaller whole-tome mathematical gate has been proved since review03.',
          'general_proper_fixed_boundary_gate': 'The corrected complete source-aware proof remains accepted and now has an additional source-aware adversarial audit. The clean complete statement-only reconstruction requirement remains separately under work; no mathematical status change or strict movement is inferred from its audit.',
          'new_checks_of_inherited_theorems': new_checks,
          'not_counted_as_movement': ['human provenance placements', 'independent checks of inherited proved statements', 'source-aware proof audits', 'finite controls', 'typographic normalization', 'source recovery', 'evidence registration', 'checkpoint packaging'],
          'mathematical_rows': len(adj), 'mathematical_counts': dict(collections.Counter(x['mathematical_status'] for x in adj)),
          'human_tiers': hc['tiers'], 'human_pending': hc['pending'],
          'accepted_strict_main_groups': len(strict),
          'accepted_strict_main_occurrences': sum(len(x['exact_rows']) for x in strict),
          'accepted_isolated_question_groups': 1, 'accepted_isolated_question_occurrences': 1,
          'accepted_strict_receipts': strict,
          'all_row_snapshot': 'records/PROGRESS_REVIEW_04_ROWS.tsv', 'row_count': len(snap),
          'inherited_question_group_snapshot': 'records/PROGRESS_REVIEW_04_QUESTION_GROUPS.tsv', 'group_count': len(groups),
          'previous_row_snapshot_sha256': sha(D / 'PROGRESS_REVIEW_03_ROWS.tsv'),
          'current_adjudications_sha256': sha(D / 'ADJUDICATIONS.tsv'),
          'current_human_census_sha256': sha(D / 'HUMAN_ENTRY_CENSUS.tsv'),
          'printed_statements': 0, 'chapters': 0, 'tome_b_opened': False}
OUT.write_text(json.dumps(review, ensure_ascii=False, indent=2) + '\n')
with (R / 'PROGRESS_LEDGER.md').open('a') as f:
    f.write(f'''\n## Fourth actual progress review — {NOW.isoformat()}\n\nElapsed actual time: {(NOW-START).total_seconds()/3600:.4f} hours. **No strict movement since review03.** The {len(new_checks)} new occurrence checks concern inherited theorem formulations. The new source placements, pro-Tor comparison, source-aware global audit, controls and evidence registration do not change an inherited open question, admit a complete chapter or prove a smaller main mathematical gate. The valuation decision was already counted at review03 and is not counted again.\n\nAll {len(snap)} rows and {len(groups)} inherited question groups have dated state snapshots. Mathematical occurrences: {len(adj)}; human placements: {sum(hc['tiers'].values())}. Accepted strict main groups: {len(strict)}, covering {review['accepted_strict_main_occurrences']} occurrences, plus the separate valuation question. Zero chapters and printed statements; Tome B remains unopened.\n\nConsecutive reviews without strict movement: **1**. Continue Tome A. Next review: **07:49:12 UTC**. The timed-stop condition has not yet been reached.\n''')
print(json.dumps({'actual_review_at': NOW.isoformat(), 'strict_movement': False,
                  'consecutive_without_movement': count, 'decision': review['decision'],
                  'mathematical_rows': len(adj), 'human_tiers': hc['tiers'],
                  'strict_main_groups': len(strict), 'next_review': review['next_review_due_utc']}, indent=2))
