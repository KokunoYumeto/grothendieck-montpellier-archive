#!/usr/bin/env python3
"""Retain the exact recorder correction and run its one scoped attempt."""
import hashlib
import json
import os
from pathlib import Path
import resource
import shutil
import subprocess
from datetime import datetime, timezone

ROOT = Path('/workspace/scratch/5bf771930fc0/TOME_II_B')
WORK = ROOT.parent
SOURCE = WORK / 'offline_exact_20261206/s1/post_return_20261206T2319Z/checkpoint27_cp24_recorder_continuation_v2_20261207'
REVIEW = WORK / 'offline_exact_20261206/s2/post_return_20261206T2319Z/cp24_recorder_continuation_review_v1_20261207'
OLD = Path('/tmp/tome_checkpoint27_cp24_structural_measurement_v1_20261207')
RUN = Path('/tmp/tome_checkpoint27_cp24_recorder_continuation_v2_20261207')
REC = ROOT / 'records/CHECKPOINT27_CP24_RECORDER_CONTINUATION_ROOT_V2_20261207'


def now():
    return datetime.now(timezone.utc).isoformat()


def fp(path):
    h = hashlib.sha256()
    n = 0
    with path.open('rb') as f:
        while chunk := f.read(1024 * 1024):
            h.update(chunk)
            n += len(chunk)
    return {'bytes': n, 'sha256': h.hexdigest()}


def save(path, value):
    with path.open('x') as f:
        json.dump(value, f, indent=2, ensure_ascii=False)
        f.write('\n')


def retain(src, dst, census_name, expected_sha, key):
    census = src / census_name
    assert fp(census)['sha256'] == expected_sha
    rows = json.loads(census.read_text())[key]
    dst.mkdir(parents=True)
    for row in rows:
        assert fp(src / row['path']) == {k: row[k] for k in ['bytes', 'sha256']}
        target = dst / row['path']
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src / row['path'], target)
        assert fp(target) == fp(src / row['path'])
    shutil.copyfile(census, dst / census.name)
    return fp(census)


def main():
    assert not REC.exists() and not RUN.exists()
    REC.mkdir()
    src_id = retain(SOURCE, REC / 'source_packet', 'FINAL_RECORDER_PACKET_CENSUS_V2.json', 'bf06184d99da460df702311eea0a693662e2098faa52661f1bc558ef82948e2f', 'files')
    review_id = retain(REVIEW, REC / 'independent_source_review', 'FINAL_RECORDER_REVIEW_CENSUS_V1.json', '2c7991c2a351300410164db1e0262ba44f8bc23e1e4820189b01887dd8bf3ebb', 'files_excluding_this_census')
    failure_rows = []
    for name in ['FAILED_MEASUREMENT.json', 'encode/ACTUAL_EXECUTION.json', 'encode/stdout.txt', 'encode/stderr.txt', 'compact8_encoder.stderr.txt']:
        src = OLD / name
        dst = REC / 'literal_v1_failure_metadata' / name
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dst)
        assert fp(src) == fp(dst)
        failure_rows.append({'path': name, **fp(src)})
    partial = fp(OLD / 'cp24_compact8.tar.xz')
    assert partial == {'bytes': 335872, 'sha256': 'ab3d166a480c63ea221ec3b2bbf68df574d0c5b7cba69685765e17976282c2b7'}
    save(REC / 'ROOT_SOURCE_REVIEW_AND_ONE_ATTEMPT_APPROVAL_V2.json', {
        'actual_root_approval_utc': now(),
        'reviewer': 'GPT-6 Astra (OpenAI), ChatGPT Pro; reasoning effort not separately exposed; root TOME_II_B',
        'actual_read_scope': 'Root fully read all289 recorder source lines, complete9,895-byte V1-function diff, complete4,497-byte plan, handoff, all mocked-control source/output/receipt, and the complete6,234-byte independent review plus its bindings.',
        'source_packet_census': src_id, 'independent_review_census': review_id,
        'observed_v1_failure': 'The actual encode worker exited1 with ChildProcessError at wait4. Its assembly exception was not retained before that collection failure. Native stderr is empty; cause of the earlier assembly/native termination is unestablished.',
        'literal_v1_failure_metadata': failure_rows, 'literal_v1_partial_kept_external': partial,
        'decision': 'Authorize one attempt with corrected exception persistence and actual child-status collection; unchanged normalized TAR assembly/profile and authenticated V1 analysis. No loop, base recopy, reanalysis or production claim.',
        'critical_guards': ['Persist original assembly exception before cleanup', 'Accept native success only from actual wait4 zero status without assembly/cleanup error', 'ECHILD never supplies invented zero or RSS', 'Entire literal V1 runtime and all old bound inputs are checked before/after', 'New exclusive external output; nonincreasing process caps'],
        'mocked_controls_scope': 'Ten actual mocked-control cases by the author, fully read by root and separate reviewer. No actual encoder was started by those controls.',
        'independent_decode_original_reconstruction_full_cold_and_save_pending': True,
    })
    command = ['/usr/bin/python3', '-u', str(SOURCE / 'code/record_cp24_compact_encoding_continuation_v2_20261207.py'), '--output-root', str(RUN)]
    started = now()
    save(REC / 'ACTUAL_RECORDER_LAUNCH_V2.json', {'actual_started_utc': started, 'command': command, 'output_root': str(RUN)})
    with (REC / 'recorder_stdout.txt').open('xb') as out, (REC / 'recorder_stderr.txt').open('xb') as err:
        result = subprocess.run(command, env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1'), stdout=out, stderr=err)
    receipt = {'actual_started_utc': started, 'actual_completed_utc': now(), 'command': command,
               'exit_code': result.returncode, 'actual_child_maxrss_kib': resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss,
               'stdout': fp(REC / 'recorder_stdout.txt'), 'stderr': fp(REC / 'recorder_stderr.txt'),
               'full_measurement_or_production_pass_claimed': False}
    save(REC / 'ACTUAL_RECORDER_EXECUTION_V2.json', receipt)
    print(json.dumps(receipt, indent=2))


if __name__ == '__main__':
    main()
