#!/usr/bin/env python3
"""Apply exactly the root-reviewed surface master candidates and retain history."""
import hashlib
import json
import os
import pathlib
import shutil
import stat
from datetime import datetime, timezone

ROOT = pathlib.Path('/workspace/scratch/5bf771930fc0/TOME_II_B')
PACKET = ROOT.parent / 'offline_exact_20261206/s2/post_return_20261206T2319Z/surface_master_application_v1_20261207'
REVIEW = PACKET / 'runs/actual_prepare_01'
STAGE = pathlib.Path('/dev/shm/tome_surface_master_application_v1_20261207')
DEST = ROOT / 'records/CH04_SURFACE_MASTER_APPLICATION_V1_20261207/runs'
ACTUAL = ROOT / 'records/CH04_SURFACE_ACTUAL_MASTER_APPLICATION_V1_20261207'


def now():
    return datetime.now(timezone.utc).isoformat()


def fp(p):
    h = hashlib.sha256()
    n = 0
    with pathlib.Path(p).open('rb') as f:
        for b in iter(lambda: f.read(1024 * 1024), b''):
            h.update(b)
            n += len(b)
    return {'bytes': n, 'sha256': h.hexdigest()}


def check(p, identity):
    actual = fp(p)
    assert actual == {k: identity[k] for k in ('bytes', 'sha256')}, str(p)


def write_new(p, obj):
    with pathlib.Path(p).open('x') as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
        f.write('\n')


def main():
    started = now()
    manifest_path = REVIEW / 'STAGED_OUTPUT_MANIFEST_V1.json'
    preview_path = REVIEW / 'CHANGE_PREVIEW_V1.json'
    assert fp(manifest_path)['sha256'] == '5c384e55cb83f6330f46bfc9e0d190201e54365806c697c90cca9db8de50bdf8'
    assert fp(preview_path)['sha256'] == 'd568fa3faa45d2a439be2cf4c14b774733b40da0635b6fdfd2dcf0b82104d55b'
    manifest = json.loads(manifest_path.read_bytes())
    preview = json.loads(preview_path.read_bytes())
    assert manifest['status'] == 'PASS_STAGED_ONLY' and manifest['canonical_writes'] == 0
    assert manifest['stage_directory'] == str(STAGE)
    assert len(manifest['outputs']) == 7
    for path, identity in manifest['before']['masters'].items():
        check(ROOT / path, identity)
    for ent in manifest['outputs']:
        check(STAGE / ent['path'], ent)
    gate_path = ROOT / 'records/CH04_SURFACE_FINAL_PUBLICATION_GATES_V1_20261207/ACTUAL_PUBLICATION_GATES_V1.json'
    check(gate_path, manifest['gate_manifest'])
    gate = json.loads(gate_path.read_bytes())
    for ent in gate['canonical_source_files']:
        check(ROOT / ent['path'], ent)
    for edition in gate['editions'].values():
        for kind in ('pdf', 'aux'):
            check(ROOT / edition[kind]['path'], edition[kind])
    expected = {x['after']['row_id']: (x['before'], x['after']) for x in preview['changes']}
    expected.update({x['row_id']: (None, x) for x in preview['insertions']})
    amendments = [json.loads(s) for s in (REVIEW / 'PROPOSED_INVENTORY_AMENDMENTS_V1.jsonl').read_text().splitlines()]
    assert len(amendments) == 11
    for x in amendments:
        assert (x['before_record'], x['after_record']) == expected[x['row_id']]
    event_projection = json.loads((REVIEW / 'ROOT_REVIEW_EXACT_EVENT_PROJECTION_V1.json').read_bytes())
    reconstructed_events = []
    for group in event_projection['lossless_grouping_of_all_event_fields']:
        reconstructed_events.extend(dict(group['common'], **member) for member in group['members'])
    assert reconstructed_events == preview['events']
    assert not DEST.exists() and not ACTUAL.exists()
    ACTUAL.mkdir()
    retained = []
    for src in sorted((PACKET / 'runs').rglob('*')):
        if not src.is_file():
            continue
        assert not src.is_symlink()
        rel = src.relative_to(PACKET / 'runs')
        dst = DEST / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        with src.open('rb') as inp, dst.open('xb') as out:
            shutil.copyfileobj(inp, out, length=1024 * 1024)
        shutil.copymode(src, dst)
        identity = fp(src)
        check(dst, identity)
        retained.append({'path': str(dst.relative_to(ROOT)), **identity})
    review_decision = {
        'status': 'ACCEPTED_FOR_EXACT_CANONICAL_APPLICATION',
        'actual_root_review_completed_utc': now(),
        'reviewed_preview': {'path': str((DEST / 'actual_prepare_01/CHANGE_PREVIEW_V1.json').relative_to(ROOT)), **fp(preview_path)},
        'reviewed_prepared_manifest': {'path': str((DEST / 'actual_prepare_01/STAGED_OUTPUT_MANIFEST_V1.json').relative_to(ROOT)), **fp(manifest_path)},
        'root_read_scope': 'Root read every changed noncheck field, all ten exact current printed statements, all new checks and method/credit fields, the losslessly grouped 98 events, all literature changes, all 28 changed backlink placements and three additions, all three current-discovery rows, the complete findings addition, and the nonduplicated metadata of all eleven amendments. Repeated statement and gate strings were compared for exact equality. All retained_previous values were compared literally with the corresponding before fields; unchanged historical strings were not claimed as freshly reread.',
        'truncation_resolution': 'One 24-token truncation in the finite-jet event list was resolved by reading its complete event list and the complete event grouping. An overlarge first amendment display was replaced by the exact nonduplicated metadata read and complete before/after equality comparisons.',
        'retained_evidence': retained,
        'exact_permitted_counts': manifest['counts'],
        'scope_limit': 'This application changes precisely the seven candidate master/document files. IDX-07309 and IDX-05652 remain untouched. No Chapter 4 admission or tome completion.',
        'candidate_status_strings': 'STAGED_CANDIDATE_NOT_PUBLISHED is retained as the truthful historical state of the staged proposals and amendments. This later actual application receipt, not a rewritten staging timestamp, records publication.',
    }
    write_new(ACTUAL / 'ROOT_EXACT_PREVIEW_ACCEPTANCE.json', review_decision)
    # One same-directory replacement at a time bounds peak extra workspace to
    # the largest master, while the verified small before-images remain kept.
    assert shutil.disk_usage(ROOT).free > max(x['bytes'] for x in manifest['outputs']) + 8 * 1024 * 1024
    journal_path = ACTUAL / 'ACTUAL_FILE_APPLICATION_JOURNAL.jsonl'
    applied = []
    with journal_path.open('x') as journal:
        for ent in manifest['outputs']:
            target = ROOT / ent['path']
            check(target, manifest['before']['masters'][ent['path']])
            temporary = target.with_name(target.name + '.surface_application_v1_new')
            assert not temporary.exists()
            with (STAGE / ent['path']).open('rb') as inp, temporary.open('xb') as out:
                shutil.copyfileobj(inp, out, length=1024 * 1024)
                out.flush()
                os.fsync(out.fileno())
            os.chmod(temporary, stat.S_IMODE(target.stat().st_mode))
            check(temporary, ent)
            os.replace(temporary, target)
            check(target, ent)
            event = {'actual_replaced_and_readback_utc': now(), 'path': ent['path'], **fp(target)}
            journal.write(json.dumps(event, ensure_ascii=False) + '\n')
            journal.flush()
            os.fsync(journal.fileno())
            applied.append(event)
    for ent in manifest['outputs']:
        check(ROOT / ent['path'], ent)
    receipt = {
        'status': 'APPLIED', 'canonical_master_publication': True,
        'actual_started_utc': started, 'actual_applied_utc': now(),
        'prepared_manifest_sha256': fp(manifest_path)['sha256'],
        'actual_canonical_outputs': applied,
        'counts': manifest['counts'],
        'root_preview_acceptance': {'path': str((ACTUAL / 'ROOT_EXACT_PREVIEW_ACCEPTANCE.json').relative_to(ROOT)), **fp(ACTUAL / 'ROOT_EXACT_PREVIEW_ACCEPTANCE.json')},
        'chapter4_admitted': False, 'whole_tome_complete': False,
        'remaining': 'Exact read-only postapplication verification and the unmodified supplied mechanical checker.',
    }
    write_new(ACTUAL / 'ACTUAL_APPLICATION_RECEIPT.json', receipt)
    print(json.dumps(receipt, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
