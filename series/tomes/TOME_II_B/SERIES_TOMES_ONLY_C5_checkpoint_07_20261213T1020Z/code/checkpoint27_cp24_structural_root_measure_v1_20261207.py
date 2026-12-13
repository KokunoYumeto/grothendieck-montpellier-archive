#!/usr/bin/env python3
"""Approve the actually completed analysis and run one reviewed measurement."""
import hashlib
import json
import os
from pathlib import Path
import resource
import shutil
import subprocess
from datetime import datetime, timezone

ROOT = Path('/workspace/scratch/5bf771930fc0/TOME_II_B')
SOURCE = ROOT.parent / 'offline_exact_20261206/s1/post_return_20261206T2319Z/checkpoint27_cp24_structural_measurement_v1_20261207/code/measure_cp24_immutable_skeleton_v1_20261207.py'
RUN = Path('/tmp/tome_checkpoint27_cp24_structural_measurement_v1_20261207')
REC = ROOT / 'records/CHECKPOINT27_CP24_STRUCTURAL_ACTUAL_ANALYSIS_V1_20261207'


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


def main():
    assert not REC.exists()
    assert fp(SOURCE) == {'bytes': 51438, 'sha256': '94ca7b813836eecbe3d4e3a426bb3f9390d58f884615839cfabf4d8e41e5a106'}
    complete = json.loads((RUN / 'ANALYSIS_COMPLETE.json').read_text())
    result = json.loads((RUN / 'ANALYSIS_RESULT.json').read_text())
    assert complete['all_inputs_unchanged'] and not complete['encoding_performed']
    assert complete['execution']['exit_code'] == 0 and complete['result']['status'] == 'PASS'
    assert complete['result']['complete_historical_stream']['complete_xz_footer_and_eof']
    assert complete['result']['complete_historical_stream']['all_tar_bytes_accounted_for']
    assert result['original_members'] == 3538 and result['patch_nodes'] == 5
    assert result['stored_unique_blob_bytes'] == 310448914
    assert result['physical_payload_bytes_before_TAR'] == 317439580
    assert fp(RUN / 'compact_recipe.json') == result['recipe_identity']
    assert fp(RUN / 'encoding_sources.json') == result['encoding_sources_identity']
    REC.mkdir()
    retained = []
    for path in sorted(RUN.rglob('*')):
        if path.is_file() and (path.suffix == '.json' or path.name in ['stdout.txt', 'stderr.txt']):
            assert path.stat().st_size <= 16 * 1024 * 1024
            rel = path.relative_to(RUN)
            target = REC / 'actual_analysis_metadata' / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(path, target)
            assert fp(target) == fp(path)
            retained.append({'path': rel.as_posix(), **fp(path)})
    approval = {
        'actual_root_approval_utc': now(),
        'reviewer': 'GPT-6 Astra (OpenAI), ChatGPT Pro; reasoning effort not separately exposed; root TOME_II_B',
        'actual_read_scope': 'Root fully read the3,130-byte ANALYSIS_RESULT and12,131-byte ANALYSIS_COMPLETE, including all six candidate comparisons, actual full-history/raw-TAR outcomes, process limits/RSS, unchanged-input guard and private artifact identities.',
        'analysis_complete': fp(RUN / 'ANALYSIS_COMPLETE.json'), 'analysis_result': fp(RUN / 'ANALYSIS_RESULT.json'),
        'actual_analysis_completed_utc': complete['actual_completed_utc'],
        'actual_analysis_child_maxrss_kib': complete['execution']['actual_child_maxrss_kib'],
        'decision': 'Authorize one measure invocation of the unchanged source against the authenticated completed analysis. Actual compressed size and original reconstruction remain to be established.',
        'actual_raw_counts': {key: result[key] for key in ['original_members', 'unique_nodes', 'historical_alias_nodes', 'patch_nodes', 'raw_nodes', 'stored_unique_blob_count', 'stored_unique_blob_bytes', 'skeleton_bytes', 'recipe_bytes', 'physical_payload_bytes_before_TAR']},
        'interpretation': 'Five recipes copy authenticated historical bytes. The links table copies none and correctly stays a full raw blob. The 251,280,599-byte raw payload reduction is not a compressed saving claim. Both old combined candidates are reused rather than re-encoded.',
        'measure_scope': 'One compact8 native encoding, independent complete compact decode, original TAR/member reconstruction, exact original4 compressed byte comparison and original complete XZ decode; all before/after inputs and private artifacts remain guarded.',
        'production_full_cold_and_durable_save_pending': True,
        'retained_metadata': retained,
        'binary_original_payloads_copied_to_canonical': False,
    }
    write_json(REC / 'ROOT_ACTUAL_ANALYSIS_REVIEW_AND_MEASURE_APPROVAL_V1.json', approval)
    command = ['/usr/bin/python3', '-u', str(SOURCE), 'measure', '--output-root', str(RUN)]
    started = now()
    write_json(REC / 'ACTUAL_MEASURE_LAUNCH_V1.json', {'actual_started_utc': started, 'command': command, 'output_root': str(RUN)})
    with (REC / 'measure_stdout.txt').open('xb') as out, (REC / 'measure_stderr.txt').open('xb') as err:
        child = subprocess.run(command, env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1'), stdout=out, stderr=err)
    receipt = {'actual_started_utc': started, 'actual_completed_utc': now(), 'command': command,
               'exit_code': child.returncode, 'actual_maxrss_kib': resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss,
               'stdout': fp(REC / 'measure_stdout.txt'), 'stderr': fp(REC / 'measure_stderr.txt'),
               'production_checkpoint_verified_or_saved': False}
    write_json(REC / 'ACTUAL_MEASURE_EXECUTION_V1.json', receipt)
    print(json.dumps(receipt, indent=2))
    assert child.returncode == 0, 'Actual measurement outcome retained; no success or cause inferred.'


if __name__ == '__main__':
    main()
