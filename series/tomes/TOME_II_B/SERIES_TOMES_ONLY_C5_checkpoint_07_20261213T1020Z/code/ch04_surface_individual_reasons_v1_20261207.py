#!/usr/bin/env python3
"""Preserve the first checker outcome and give seven rows individual reasons."""
import csv
import hashlib
import importlib.util
import json
import os
import pathlib
import shutil
from datetime import datetime, timezone

ROOT = pathlib.Path('/workspace/scratch/5bf771930fc0/TOME_II_B')
PACKET = ROOT.parent / 'offline_exact_20261206/s2/post_return_20261206T2319Z/surface_master_application_v1_20261207'
RECORD = ROOT / 'records/CH04_SURFACE_INDIVIDUAL_REASON_CORRECTION_V1_20261207'
HELPER = PACKET / 'code/raw_records_accepted_v2.py'
REASONS = {
    'TOME-II-B-CH04-SURFACE-AUX-SMOOTH-FLAGS': 'lem:ch04-simultaneous-smooth-flags proves simultaneous smoothness of every prefix for comparable positive degrees and compatible finite first jets, with the printed range 1 <= c <= D-1. The proof supplies separate finite, medium and high degree arguments; the full statement is our deduction, not a verbatim attribution to Bucur–Kedlaya. Its curve endpoint makes no coherent-H1 or fundamental-group claim.',
    'TOME-II-B-CH04-SURFACE-AUX-FINITE-JET-NORMALIZATION': 'cor:ch04-bertini-finite-jet-normalization computes the exact finite-scheme sample-space factor q^(cz) and the local rank estimate 1-L(Q,D,c) <= c Q^(-D+c-1). The reason for its separate row is the explicit correction of the cited Taylor normalization and rank-bound exponent, with only those printed quantitative claims in scope.',
    'TOME-II-B-CH04-SURFACE-AUX-MEDIUM-RATE': 'ex:ch04-bertini-medium-rate exhibits two exact failures of the specified Bucur–Kedlaya Lemma 2.5 inequality: A^3/F2 with m=k=3,r=6,degrees24 and the final-surface case A^7/F2 with m=7,k=5,r=11,degrees88. The single-point lower bounds contradict that numerical rate; neither example is presented as a refutation of their separate asymptotic existence theorem.',
    'TOME-II-B-CH04-SURFACE-AUX-DEGREE-ONE-BOUND': 'ex:ch04-bertini-degree-one-bound isolates the degree-one endpoint U=X=A^1/Fq, n=m=d=e=1 in the specified Bucur–Kedlaya Lemma 2.6. Its actual probability q^(-2) is positive while the displayed upper bound is zero. This explicit endpoint counterexample makes no claim that every high-degree instance fails.',
    'TOME-II-B-CH04-SURFACE-AUX-EULER-LEADING-TERM': 'prop:ch04-surface-euler-leading-term proves the explicit complete-intersection coefficient v(product w_i)(3(sum w_i)^2+sum w_i^2)/24 and its O(t^(D-1)) remainder. The separately retained Koszul/Hilbert finite-difference proof complements the classical HRR calculation and gives geometric-genus growth when coherent H1 is fixed.',
    'TOME-II-B-CH04-SURFACE-AUX-POINTED-COUNTS': 'cor:ch04-pointed-cover-point-counts uses a rational point of the base surface to replace the absence of small closed points by arbitrary prescribed counts b_d=n_d while retaining the cover theorem, including its prime-to-M degree. This pointed-base extension is a distinct printed deduction and does not stand for the unpromoted pointed-fibration source row IDX-07309.',
    'TOME-II-B-CH04-SURFACE-AUX-WEIL-SUM-DESCENT': 'lem:ch04-weil-sum-tate-descent proves original-field divisor Tate descent from a smooth surface cut in a Weil restriction times projective space. The primitive conjugate sum, nonzero self coefficient, vanishing cross terms and final norm are explicit. The argument does not assume Tate over the extension field or an algebraic inverse on all cohomology.',
}


def now():
    return datetime.now(timezone.utc).isoformat()


def sha(b):
    return hashlib.sha256(b).hexdigest()


def identity(p):
    b = p.read_bytes()
    return {'path': str(p.relative_to(ROOT)), 'bytes': len(b), 'sha256': sha(b)}


def write_new(p, obj):
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open('x') as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
        f.write('\n')


def main():
    started = now()
    assert not RECORD.exists()
    assert sha(HELPER.read_bytes()) == '9b133fcdea1eee15f4f2a830e67f408dcd9544539352d3d577b413d631b12b31'
    module_spec = importlib.util.spec_from_file_location('accepted_raw_records', HELPER)
    helper = importlib.util.module_from_spec(module_spec)
    module_spec.loader.exec_module(helper)
    csv.field_size_limit(16 * 1024 * 1024)
    manifest = json.loads((PACKET / 'runs/actual_prepare_01/STAGED_OUTPUT_MANIFEST_V1.json').read_bytes())
    for ent in manifest['outputs']:
        raw = (ROOT / ent['path']).read_bytes()
        assert len(raw) == ent['bytes'] and sha(raw) == ent['sha256']
    # Preserve the exact successful readback and the actual one-problem checker.
    retained = []
    retention_base = ROOT / 'records/CH04_SURFACE_MASTER_APPLICATION_V1_20261207/runs'
    for src in sorted((PACKET / 'runs').rglob('*')):
        if not src.is_file():
            continue
        assert not src.is_symlink()
        dst = retention_base / src.relative_to(PACKET / 'runs')
        if dst.exists():
            assert dst.read_bytes() == src.read_bytes()
        else:
            dst.parent.mkdir(parents=True, exist_ok=True)
            with dst.open('xb') as f:
                f.write(src.read_bytes())
            shutil.copymode(src, dst)
        retained.append(identity(dst))
    previous_checker = json.loads((retention_base / 'postapplication_verify_01/UNMODIFIED_CHECKER_RECEIPT_V1.json').read_bytes())
    assert previous_checker['last_stdout_line'] == 'not complete: 1 problems'
    inv_path = ROOT / 'INVENTORY.tsv'
    amend_path = ROOT / 'records/INVENTORY_AMENDMENTS.jsonl'
    old_inv = inv_path.read_bytes()
    old_amend = amend_path.read_bytes()
    header, header_raw, rows = helper.parse_tsv(old_inv)
    assert len(rows) == 9783
    found = {row['row_id']: (row, raw) for row, raw in rows if row['row_id'] in REASONS}
    assert set(found) == set(REASONS)
    RECORD.mkdir()
    changes = []
    replacements = {}
    for rid, reason in REASONS.items():
        before, raw = found[rid]
        assert before['printed_label'] in reason
        assert before['reason'] == 'Distinct printed auxiliary/correction/example in the accepted surface treatment. No blanket promotion of an external theorem, unrelated source row or Chapter 4.'
        after = dict(before, reason=reason)
        replacements[rid] = helper.row_bytes(header, after)
        with (RECORD / (rid + '.before.raw.tsv')).open('xb') as f:
            f.write(raw)
        changes.append({'row_id': rid, 'before_record': before, 'after_record': after})
    new_inv = header_raw + b''.join(replacements.get(row['row_id'], raw) for row, raw in rows)
    after_header, after_header_raw, after_rows = helper.parse_tsv(new_inv)
    assert header == after_header and header_raw == after_header_raw
    assert len(after_rows) == len(rows)
    for (before, before_raw), (after, after_raw) in zip(rows, after_rows):
        assert before['row_id'] == after['row_id']
        if before['row_id'] in REASONS:
            assert {k: v for k, v in before.items() if k != 'reason'} == {k: v for k, v in after.items() if k != 'reason'}
            assert after['reason'] == REASONS[before['row_id']]
        else:
            assert before_raw == after_raw
    source_ids = [r['source_id'] for r, _ in rows if r['row_id'].startswith('IDX-')]
    assert len(source_ids) == 8436
    assert source_ids == [r['source_id'] for r, _ in after_rows if r['row_id'].startswith('IDX-')]
    amendments = [dict(event='TOME-II-B-SURFACE-INDIVIDUAL-REASONS-V1-20261207', recorded_utc=started, kind='reason-only metadata correction after actual supplied checker outcome', chapter_admitted=False, **x) for x in changes]
    appended = b''.join(helper.json_line(x) for x in amendments)
    new_amend = old_amend + appended
    with (RECORD / 'EXACT_ADDED_AMENDMENTS.jsonl').open('xb') as f:
        f.write(appended)
    write_new(RECORD / 'ROOT_REVIEWED_REASON_CHANGES.json', {'actual_utc': started, 'reasons': REASONS, 'only_changed_inventory_field': 'reason', 'prior_checker_outcome': previous_checker, 'no_mathematical_or_status_change': True})
    for target, old, new in [(inv_path, old_inv, new_inv), (amend_path, old_amend, new_amend)]:
        assert target.read_bytes() == old
        temp = target.with_name(target.name + '.individual_reasons_v1_new')
        assert not temp.exists()
        with temp.open('xb') as f:
            f.write(new)
            f.flush()
            os.fsync(f.fileno())
        shutil.copymode(target, temp)
        assert temp.read_bytes() == new
        os.replace(temp, target)
        assert target.read_bytes() == new
    protected = []
    for ent in manifest['outputs']:
        if ent['path'] in ('INVENTORY.tsv', 'records/INVENTORY_AMENDMENTS.jsonl'):
            continue
        raw = (ROOT / ent['path']).read_bytes()
        assert len(raw) == ent['bytes'] and sha(raw) == ent['sha256']
        protected.append(ent['path'])
    receipt = {'status': 'APPLIED_EXACT_REASON_ONLY_CORRECTION', 'actual_started_utc': started, 'actual_applied_and_verified_utc': now(), 'before': [{'path': 'INVENTORY.tsv', 'bytes': len(old_inv), 'sha256': sha(old_inv)}, {'path': 'records/INVENTORY_AMENDMENTS.jsonl', 'bytes': len(old_amend), 'sha256': sha(old_amend)}], 'after': [identity(inv_path), identity(amend_path)], 'changed_rows': list(REASONS), 'only_changed_inventory_field': 'reason', 'unchanged_inventory_rows_exact_raw_bytes': len(rows)-7, 'source_rows_preserved_in_order': len(source_ids), 'amendment_old_prefix_preserved': True, 'new_amendments': 7, 'other_five_master_files_unchanged': protected, 'earlier_actual_results_retained': retained, 'no_new_mathematical_test_or_proof_event': True, 'chapter4_admitted': False, 'remaining': 'Run the unchanged supplied checker again; preserve its actual result separately.'}
    write_new(RECORD / 'ACTUAL_CORRECTION_RECEIPT.json', receipt)
    print(json.dumps({k:v for k,v in receipt.items() if k!='earlier_actual_results_retained'},indent=2))


if __name__ == '__main__':
    main()
