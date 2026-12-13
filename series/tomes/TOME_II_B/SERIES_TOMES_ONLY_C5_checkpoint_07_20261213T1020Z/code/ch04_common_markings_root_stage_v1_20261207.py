#!/usr/bin/env python3
"""Root retention and actual nonpublishing stage after complete source review."""
import datetime as dt
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import resource
import shutil
import stat
import subprocess

BASE = Path('/workspace/scratch/5bf771930fc0')
ROOT = BASE / 'TOME_II_B'
PACKET = BASE / 'offline_exact_20261206/s2/post_return_20261206T2319Z/common_markings_master_streaming_v1_20261207'
OUT = ROOT / 'records/CH04_COMMON_MARKINGS_MASTER_TRANSACTION_V1_20261207'
REVIEW = BASE / 'offline_exact_20261206/root_common_markings_application_v1_20261207/review'
STAGE = Path('/dev/shm/tome_common_markings_master_stage_v1_20261207')
CENSUS = 'FINAL_SOURCE_PACKET_CENSUS_V1.json'
CENSUS_SHA = 'f0366fde8c2f718045f655119cd13b0b16e33c4737a4c80ef53ffbbf49281f2c'


def now():
    return dt.datetime.now(dt.timezone.utc).isoformat()


def ident(p):
    h = hashlib.sha256(); n = 0
    with Path(p).open('rb') as f:
        for b in iter(lambda: f.read(1048576), b''):
            h.update(b); n += len(b)
    return {'bytes': n, 'sha256': h.hexdigest()}


def require(p, x):
    assert ident(p) == {k: x[k] for k in ('bytes', 'sha256')}, str(p)


def write(p, data):
    with p.open('x', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2); f.write('\n')


def main():
    resource.setrlimit(resource.RLIMIT_AS, (192 << 20, 192 << 20))
    assert not OUT.exists() and not REVIEW.exists() and not STAGE.exists()
    assert ident(PACKET / CENSUS)['sha256'] == CENSUS_SHA
    census = json.loads((PACKET / CENSUS).read_bytes())
    rows = census['files_excluding_this_census']
    assert len(rows) == 42 and sum(x['bytes'] for x in rows) == 522237
    assert census['status'] == 'FROZEN_SOURCE_ONLY_NOT_EXECUTED'
    actual_files = {p.relative_to(PACKET).as_posix() for p in PACKET.rglob('*') if p.is_file()}
    assert actual_files == {x['path'] for x in rows} | {CENSUS}
    for row in rows:
        rel = PurePosixPath(row['path'])
        assert not rel.is_absolute() and '..' not in rel.parts
        p = PACKET / row['path']
        assert not p.is_symlink()
        require(p, row)
        assert stat.S_IMODE(p.stat().st_mode) == row['mode']
    c = json.loads((PACKET / 'APPLICATION_CONTRACT_V1.json').read_bytes())
    for name, identity in c['baseline_masters'].items():
        require(ROOT / name, identity)
    for row in c['current_source_files']:
        require(ROOT / row['path'], row)
    for row in c['evidence'].values():
        require(ROOT / row['path'], row)
    OUT.mkdir()
    allrows = rows + [{'path': CENSUS, **ident(PACKET / CENSUS), 'mode': stat.S_IMODE((PACKET / CENSUS).stat().st_mode)}]
    for row in allrows:
        src, dst = PACKET / row['path'], OUT / row['path']
        dst.parent.mkdir(parents=True, exist_ok=True)
        assert not dst.exists()
        shutil.copyfile(src, dst); os.chmod(dst, row['mode']); require(dst, row)
    approval = json.loads((PACKET / 'SOURCE_APPROVAL_TEMPLATE_V1.json').read_bytes())
    assert approval['status'] == 'PENDING_ROOT_SOURCE_REVIEW'
    assert approval['approved_for_external_staging'] is False
    approval.update({
        'status': 'APPROVED_FOR_EXTERNAL_STAGING',
        'approved_for_external_staging': True,
        'actual_utc': now(),
        'note': 'Actual root source review and exact retention. The original pending template is preserved unchanged.',
        'root_read_scope': {
            'prepare_common_markings_application_v1.py': 'All 563 lines read in three bounded displays.',
            'verify_common_markings_publication_v1.py': 'All 349 lines read in two bounded displays.',
            'raw_records_accepted_v2.py': 'Complete source reread; exact accepted helper.',
            'raw_records_streaming_v1.py': 'Complete source reread; exact accepted helper.',
            'guide': 'Complete 14,362-byte guide read.',
            'contract': 'All semantic contract fields and all input guards read; 73 current public source guards independently hashed against the actual files.',
            'predecessor_diffs': 'Retained and hashed; no claim to have reread every line of the full predecessor diffs.',
            'historical_inputs': 'Exact byte retention and bindings to previously reviewed proposal/actual receipts; no new first-proof claim.',
        },
        'review_findings': [
            'Both complete masters and histories are streamed; only bounded rows/small metadata are materialized.',
            'Both source-order serializations are guarded; 8,436 source identities and every untouched raw row stay exact.',
            'V4 live statement bodies/digests are rederived from TeX; stale historical conditional hashes and inherited contract statement_sha256 fields are preserved only as history, never consumed as current binding.',
            'Twenty-nine actual event attachments preserve the six allowed types, original exposure, all old event bytes, and exact printed labels.',
            'The one root control is explicitly +8I and is not represented as a computation of the printed +4I bound.',
            'Actual three-pass dual build and both thirty-page visual scopes are bound, with independent retained reader evidence.',
            'Separate verifier does not import the stager, reads full applied tables through EOF, and requires a later root APPLIED receipt.',
            'Only new external tmpfs candidates are authorized by this receipt; no master publication, chapter admission, or completion is authorized or claimed.',
        ],
        'retained_packet_census': {'path': str((OUT / CENSUS).relative_to(ROOT)), **ident(OUT / CENSUS)},
        'retained_file_count': len(allrows),
        'retained_payload_bytes': sum(x['bytes'] for x in allrows),
    })
    approval_path = OUT / 'ROOT_ACTUAL_SOURCE_APPROVAL_V1.json'
    write(approval_path, approval)
    execution_dir = OUT / 'actual_staging'
    execution_dir.mkdir()
    command = ['/usr/bin/python3', '-u', str(PACKET / 'code/prepare_common_markings_application_v1.py'),
               '--approval', str(approval_path), '--review', str(REVIEW), '--stage', str(STAGE)]
    start = now()
    pre = {'actual_started_utc': start, 'command': command, 'approval': ident(approval_path),
           'protected_masters': c['baseline_masters'], 'canonical_master_publication_authorized': False,
           'review': str(REVIEW), 'stage': str(STAGE)}
    write(execution_dir / 'PRE_EXECUTION_V1.json', pre)
    with (execution_dir / 'stdout.txt').open('xb') as stdout, (execution_dir / 'stderr.txt').open('xb') as stderr:
        proc = subprocess.Popen(command, stdout=stdout, stderr=stderr)
        pid, status, usage = os.wait4(proc.pid, 0)
        proc.returncode = os.waitstatus_to_exitcode(status)
    for name, identity in c['baseline_masters'].items():
        require(ROOT / name, identity)
    post = {**pre, 'actual_completed_utc': now(), 'exit_code': proc.returncode,
            'actual_wait_status': status, 'actual_child_maxrss_kib': usage.ru_maxrss,
            'stdout': ident(execution_dir / 'stdout.txt'), 'stderr': ident(execution_dir / 'stderr.txt'),
            'canonical_masters_unchanged': True,
            'status': 'STAGING_COMPLETED_ROOT_PREVIEW_REVIEW_PENDING' if proc.returncode == 0 else 'STAGING_FAILED_NO_CANONICAL_PUBLICATION'}
    write(execution_dir / 'ACTUAL_EXECUTION_V1.json', post)
    print(json.dumps(post, indent=2))
    assert proc.returncode == 0


if __name__ == '__main__':
    main()
