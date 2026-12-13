#!/usr/bin/env python3
"""Retain both completed source reviews and execute analysis only."""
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
SOURCE = WORK / 'offline_exact_20261206/s1/post_return_20261206T2319Z/checkpoint27_cp24_structural_measurement_v1_20261207'
REVIEW = WORK / 'offline_exact_20261206/s2/post_return_20261206T2319Z/cp24_structural_source_review_v1_20261207'
CM = WORK / 'offline_exact_20261206/s2/post_return_20261206T2319Z/cm_center_scope_note_v1_20261207'
REC = ROOT / 'records/CHECKPOINT27_CP24_STRUCTURAL_SOURCE_REVIEW_V1_20261207'
RUN = Path('/tmp/tome_checkpoint27_cp24_structural_measurement_v1_20261207')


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


def write_json(path, value):
    with path.open('x') as f:
        json.dump(value, f, indent=2, ensure_ascii=False)
        f.write('\n')


def retain(src, dst, names):
    assert not dst.exists()
    dst.mkdir(parents=True)
    for name in names:
        target = dst / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src / name, target)
        assert fp(src / name) == fp(target)


def main():
    assert not REC.exists() and not RUN.exists()
    source_census = SOURCE / 'FINAL_STRUCTURAL_PREPARATION_CENSUS_V1.json'
    review_census = REVIEW / 'FINAL_REVIEW_CENSUS_V2.json'
    assert fp(source_census)['sha256'] == '7a3043bd38b43bf34da6783a7545f0fe2c4a437ed42be323e0b49df469435094'
    assert fp(review_census)['sha256'] == '7d7b5844731abab0b76108eee640370f6d7d90d1467802c619a1f0d46e1fbfc3'
    source_rows = json.loads(source_census.read_text())['files']
    review_rows = json.loads(review_census.read_text())['files_excluding_this_census']
    for src, rows in [(SOURCE, source_rows), (REVIEW, review_rows)]:
        for row in rows:
            assert '..' not in Path(row['path']).parts
            assert fp(src / row['path']) == {k: row[k] for k in ['bytes', 'sha256']}
    cm_receipt = json.loads((CM / 'PHYSICAL_PRESERVATION_RECEIPT_V1.json').read_text())
    for row in cm_receipt['files']:
        assert fp(CM / row['path']) == {k: row[k] for k in ['bytes', 'sha256']}
    REC.mkdir()
    retain(SOURCE, REC / 'source_packet', [row['path'] for row in source_rows] + [source_census.name])
    retain(REVIEW, REC / 'independent_source_review', [row['path'] for row in review_rows] + [review_census.name])
    cm_dst = ROOT / 'records/CH04_CM_CENTER_CURRENT_PUBLIC_SOURCE_SCOPE_V1_20261207'
    retain(CM, cm_dst, [row['path'] for row in cm_receipt['files']] + ['PHYSICAL_PRESERVATION_RECEIPT_V1.json'])
    approval = {
        'actual_root_approval_utc': now(),
        'reviewer': 'GPT-6 Astra (OpenAI), ChatGPT Pro; reasoning effort not separately exposed; root TOME_II_B',
        'actual_read_scope': 'Root fully read all911 candidate source lines in five untruncated windows; complete12,352-byte decision plan; all control source and outputs, receipts, interface binding, handoff and censuses; complete12,841-byte independent review and its bindings.',
        'source': fp(SOURCE / 'code/measure_cp24_immutable_skeleton_v1_20261207.py'),
        'source_census': fp(source_census), 'independent_review_census': fp(review_census),
        'decision': 'Authorize the separate analyze invocation only. No compressor, production archive, mathematical gate, or durable-save claim is authorized by this source review.',
        'accepted_guards': ['Exact original TAR skeleton and member coverage', 'Typed immutable historical providers only, with bounded COPY and sequential LITERAL ranges', 'No mutable current payload source or internal dependency cycle', 'Full historical EOF capture and complete raw member check', 'Bounded source and process limits with no increase of inherited finite limits', 'Conservative simultaneous-artifact free-space guards', 'Separate later measurement decision, exact original compressed byte comparison and full cold production gates retained'],
        'root_metadata_observation': 'Root independently read the original CP24 catalog:3,538 members and no zero-byte members. The separate reviewer also checked the historical catalog; no hypothetical empty-member extension is claimed.',
        'next_required_gate': 'Read actual ANALYSIS_RESULT and ANALYSIS_COMPLETE before deciding on measure.',
        'source_packet_files_retained': len(source_rows) + 1,
        'independent_review_files_retained': len(review_rows) + 1,
        'canonical_production_mutation': False,
    }
    write_json(REC / 'ROOT_ACTUAL_SOURCE_REVIEW_AND_ANALYSIS_APPROVAL_V1.json', approval)
    command = ['/usr/bin/python3', '-u', str(SOURCE / 'code/measure_cp24_immutable_skeleton_v1_20261207.py'), 'analyze', '--output-root', str(RUN)]
    started = now()
    write_json(REC / 'ACTUAL_ANALYSIS_LAUNCH_V1.json', {'actual_started_utc': started, 'command': command, 'output_root': str(RUN), 'encoding_authorized': False})
    with (REC / 'analysis_stdout.txt').open('xb') as out, (REC / 'analysis_stderr.txt').open('xb') as err:
        result = subprocess.run(command, env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1'), stdout=out, stderr=err)
    receipt = {'actual_started_utc': started, 'actual_completed_utc': now(), 'command': command,
               'exit_code': result.returncode, 'actual_maxrss_kib': resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss,
               'stdout': fp(REC / 'analysis_stdout.txt'), 'stderr': fp(REC / 'analysis_stderr.txt'),
               'encoding_authorized_or_run_by_this_wrapper': False, 'checkpoint_saved': False}
    write_json(REC / 'ACTUAL_ANALYSIS_EXECUTION_V1.json', receipt)
    print(json.dumps(receipt, indent=2))
    assert result.returncode == 0, 'Actual analysis outcome retained; no success or cause inferred.'


if __name__ == '__main__':
    main()
