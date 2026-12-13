#!/usr/bin/env python3
"""Retain and bind the actual, completed seven-phase CP24 experiment.

This program does not run a codec, regenerate a checkpoint, or alter a master.
The root's mathematical/source/receipt review is recorded separately from these
bounded byte-identity and metadata checks. Original phase times remain literal.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import resource
import shutil
import stat

ROOT = Path('/workspace/scratch/5bf771930fc0/TOME_II_B')
RUN = Path('/tmp/tome_checkpoint27_cp24_exact_recovery_v4_20261207')
OUT = ROOT / 'records/CHECKPOINT27_CP24_FRESH_ACTUAL_ACCEPTANCE_V1_20261207'
COMPLETE = 'COMPLETE_FRESH_CP24_RECOVERY_AND_REPLAY_V4.json'
COMPLETE_ID = {'bytes': 50981, 'sha256': 'b9c34dbe7336c01d15fa0b20b783dc8da81a249c908f0d69be75ef16ec3c7739'}
CANDIDATE_ID = {'bytes': 23153448, 'sha256': '60ad52ab35997f969331232ec2dbce36a0d175f4a1891db97352d7a09b471286'}
RAW_ID = {'bytes': 564766720, 'sha256': 'd1808e3fdd545913b78c4fe00da5ed469916a5f03a74f1ab4a08f6a1c8afe495'}
COMPACT_RAW_ID = {'bytes': 323512320, 'sha256': '623d60fe7da3a0eb8edfa029ec0eb8c3550a50a44f13f9e7c529e60d24095cc7'}
ORIGINAL_XZ_ID = {'bytes': 44817076, 'sha256': 'a113aba39d910d40ee9ec0dffa8417c7a5a6f244537064ec34fbda072317ce0b'}
PHASES = [
    'recover_original_cp24_raw', 'recover_complete_historical_bases',
    'recover_exact_original_skeleton', 'recover_exact_compact8_encoding',
    'independent_complete_compact_decode',
    'independent_original_raw_reconstruction',
    'exact_original4_reproduction_and_eof',
]


def now():
    return dt.datetime.now(dt.timezone.utc).isoformat()


def ident(path):
    path = Path(path)
    assert path.is_file() and not path.is_symlink(), str(path)
    h = hashlib.sha256()
    n = 0
    with path.open('rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
            n += len(b)
    return {'bytes': n, 'sha256': h.hexdigest()}


def require(path, expected):
    got = ident(path)
    assert got == {k: expected[k] for k in ('bytes', 'sha256')}, (str(path), got, expected)
    return got


def record(path):
    return {'path': str(path.relative_to(ROOT)), **ident(path),
            'mode': stat.S_IMODE(path.stat().st_mode)}


def write(path, data):
    with path.open('x', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write('\n')


def main():
    resource.setrlimit(resource.RLIMIT_AS, (128 << 20, 128 << 20))
    started = now()
    assert not OUT.exists(), 'Never overwrite a prior acceptance attempt.'
    require(RUN / COMPLETE, COMPLETE_ID)
    full = json.loads((RUN / COMPLETE).read_bytes())
    assert full['status'] == 'EXACT_FRESH_CP24_RECOVERY_AND_FULL_REPLAY_PASS'
    assert list(full['results']) == PHASES and list(full['executions']) == PHASES
    assert full['target_candidate'] == CANDIDATE_ID
    assert full['target_compact_raw'] == COMPACT_RAW_ID
    assert full['original_raw_tar'] == RAW_ID and full['original_xz'] == ORIGINAL_XZ_ID
    assert full['unchanged_input_checks']['unchanged'] is True
    assert full['unchanged_input_checks']['exception'] is None
    assert full['production_archive_created'] is False
    assert full['canonical_files_written'] is False
    assert full['old_v1_analysis_and_v2_encoding_remain_separate_historical_events'] is True
    assert full['old_failure_cause_established'] is False
    assert full['new_original_xz_file_written'] is False
    for path, expected in full['immutable_input_snapshot']['files'].items():
        require(path, expected)
        assert stat.S_IMODE(Path(path).stat().st_mode) == full['immutable_input_snapshot']['modes'][path]
    phase_bindings = []
    for phase in PHASES:
        execution = json.loads((RUN / phase / 'ACTUAL_EXECUTION.json').read_bytes())
        result = json.loads((RUN / phase / 'stdout.txt').read_bytes())
        assert execution == full['executions'][phase]
        assert result == full['results'][phase]
        assert result['status'] == 'PASS'
        assert result['program'] == full['program']
        child = execution['child_observation']
        assert child['returncode'] == 0 and child['wait4_status'] == 0
        assert child['returncode_source'] == 'actual_wait4_status'
        assert child['signal_sent_by_recorder'] is None
        assert child['termination_error'] is None and child['already_reaped'] is False
        assert execution['recorder_exception'] is None
        assert execution['cleanup_observation'] is None
        require(RUN / phase / 'stdout.txt', execution['stdout'])
        require(RUN / phase / 'stderr.txt', execution['stderr'])
        assert execution['stderr']['bytes'] == 0
        phase_bindings.append({
            'phase': phase, 'actual_worker_started_utc': result['actual_started_utc'],
            'actual_worker_completed_utc': result['actual_completed_utc'],
            'actual_wait4_maxrss_kib': child['actual_native_child_maxrss_kib'],
            'per_process_address_space_cap_mib': execution['address_space_cap_mib'],
            'exit_code': 0,
        })
    decode = full['results']['independent_complete_compact_decode']
    dc = decode['independent_complete_compact_decode']
    assert dc['compressed'] == CANDIDATE_ID and dc['raw_tar'] == COMPACT_RAW_ID
    assert dc['single_xz_eof'] is True and dc['trailing_bytes'] == 0
    assert dc['tar_check']['members'] == 3358 and dc['tar_check']['status'] == 'PASS'
    providers = decode['actually_used_historical_providers']
    assert len(providers) == 17 and sum(p['bytes'] for p in providers) == 96849748
    assert len({p['path'] for p in providers}) == len(providers)
    rebuild = full['results']['independent_original_raw_reconstruction']
    assert rebuild['reconstruction_uses_original_raw_or_current_logical_file'] is False
    assert rebuild['complete_original_raw_tar_member_validation']['members'] == 3538
    assert rebuild['complete_original_raw_tar_member_validation']['status'] == 'PASS'
    final = full['results']['exact_original4_reproduction_and_eof']
    assert final['compressed_reference_compared_bytewise_through_exact_eof'] is True
    assert final['new_reencoded_original_xz_file_written'] is False
    assert final['reconstructed_raw_used_as_encoder_input'] is True
    assert final['original_cp24_byte_for_byte_reproduction']['raw_tar'] == RAW_ID
    assert final['original_cp24_byte_for_byte_reproduction']['compressed'] == ORIGINAL_XZ_ID
    assert final['complete_original_cp24_xz_decode']['single_xz_eof'] is True
    assert final['complete_original_cp24_xz_decode']['trailing_bytes'] == 0
    candidate = RUN / 'cp24_compact8_recovered_v4.tar.xz'
    require(candidate, CANDIDATE_ID)
    require(RUN / 'compact8.independently_decoded_v4.tar', COMPACT_RAW_ID)
    require(RUN / 'cp24.original_reconstructed_v4.tar', RAW_ID)
    encoding = json.loads((RUN / 'RECOVERY_ENCODING_ATTEMPT_V4.json').read_bytes())
    expected_members = encoding['expected_members']
    assert len(expected_members) == 3358
    assert len({p['path'] for p in expected_members}) == 3358
    assert sum(p['bytes'] for p in expected_members) == 317439580
    assert encoding['member_progress'] == {'current_member': None, 'completed_members': 3358}
    assert encoding['assembly_exception'] is None and not encoding['cleanup_errors']
    root_execution_path = ROOT / 'records/CHECKPOINT27_CP24_V4_ROOT_ACTUAL_EXECUTION_20261207/ACTUAL_ROOT_EXECUTION_V1.json'
    root_execution = json.loads(root_execution_path.read_bytes())
    assert root_execution['exit_code'] == 0 and root_execution['wait_status'] == 0
    assert root_execution['program_unchanged'] is True and root_execution['master_guards_unchanged'] is True
    for path, expected in root_execution['protected_master_guards'].items():
        require(ROOT / path, expected)
    allowlist_path = RUN / 'SMALL_METADATA_RETENTION_ALLOWLIST_V4.json'
    allowlist = json.loads(allowlist_path.read_bytes())
    assert allowlist['raw_tars_bases_skeleton_and_xz_candidate_excluded'] is True
    rows = allowlist['files']
    assert len({p['path'] for p in rows}) == len(rows)
    for row in rows:
        rel = PurePosixPath(row['path'])
        assert not rel.is_absolute() and '..' not in rel.parts
        assert row['bytes'] < 1_000_000
        require(RUN / row['path'], row)
    OUT.mkdir()
    copies = []
    for row in rows + [{'path': allowlist_path.name, **ident(allowlist_path)}]:
        src, dst = RUN / row['path'], OUT / 'actual_small_metadata' / row['path']
        dst.parent.mkdir(parents=True, exist_ok=True)
        assert not dst.exists()
        shutil.copyfile(src, dst)
        os.chmod(dst, stat.S_IMODE(src.stat().st_mode))
        require(dst, row)
        copies.append(record(dst))
    acceptance = {
        'status': 'ACTUAL_COMPACT_CP24_EXACT_RECONSTRUCTION_ACCEPTED_FOR_V32_SOURCE_INTEGRATION',
        'actual_identity_verification_started_utc': started,
        'actual_acceptance_written_utc': now(),
        'root_full_receipt_reading': 'The complete 50,981-byte actual receipt was read across bounded displays; the final encoder/decode sections and root wrapper receipt were read before this acceptance.',
        'root_source_review': record(ROOT / 'records/CHECKPOINT27_CP24_FRESH_RECOVERY_V4_SOURCE_REVIEW_20261207/ROOT_SOURCE_REVIEW_AND_EXECUTION_BOUNDARY_V1.json'),
        'root_actual_execution': record(root_execution_path),
        'retained_complete_receipt': record(OUT / 'actual_small_metadata' / COMPLETE),
        'retained_small_metadata': copies,
        'phases': phase_bindings,
        'freshly_rehashed_present_candidate': {'path': str(candidate), **CANDIDATE_ID, 'mode': stat.S_IMODE(candidate.stat().st_mode)},
        'freshly_rehashed_present_compact_raw': COMPACT_RAW_ID,
        'freshly_rehashed_present_reconstructed_original_raw': RAW_ID,
        'physical_member_count': 3358,
        'physical_payload_bytes': 317439580,
        'original_member_count': 3538,
        'historical_provider_count': 17,
        'historical_provider_bytes': 96849748,
        'source_and_native_identity_checks_remain_bound_to_actual_receipt': True,
        'original4_exact_eof_byte_comparison_accepted': True,
        'full_compact_decode_and_original_raw_reconstruction_accepted': True,
        'current_logical_file_or_original_raw_oracle_used_for_reconstruction': False,
        'fresh_root_codec_execution_performed_by_this_retention_program': False,
        'all_protected_masters_freshly_rehashed_unchanged': True,
        'old_v1_v2_events_and_failed_attempts_not_relabelled': True,
        'unexplained_prior_failure_cause_inferred': False,
        'approval_scope': 'Bind this exact compact representation and exact provider table into new reviewed v32 production sources. Conditional drafts remain unchanged historical drafts.',
        'not_yet_approved_or_performed': [
            'production freeze', 'current fresh stream encoding or size fit',
            'production archive writing', 'full six-stream archive verification',
            'CP25 regeneration in the new archive', 'cold-start verification',
            'durable checkpoint creation',
        ],
        'new_growth_reserve_or_archive_fit_claim': False,
        'identity_verification_peak_rss_kib': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
    }
    acceptance_path = OUT / 'ROOT_ACTUAL_ACCEPTANCE_V1.json'
    write(acceptance_path, acceptance)
    descriptor = {
        'format': 'tome-cp27-v32-actual-compact-cp24-production-binding-v1',
        'status': 'EXACT_REPRESENTATION_ADMITTED_PRODUCTION_GATES_REMAIN',
        'created_utc': now(),
        'compact_reconstruction_admitted': True,
        'runtime_candidate': {'path': str(candidate), **CANDIDATE_ID, 'mode': stat.S_IMODE(candidate.stat().st_mode)},
        'compact_raw_tar': COMPACT_RAW_ID,
        'physical_member_count': 3358,
        'physical_payload_bytes': 317439580,
        'recipe': full['recipe'],
        'original_raw_tar': RAW_ID,
        'original_xz': ORIGINAL_XZ_ID,
        'original_member_count': 3538,
        'original_profile': final['original_cp24_byte_for_byte_reproduction']['profile'],
        'original_container': 'XZ', 'original_check': 'CRC64',
        'historical_providers': providers,
        'historical_provider_count': 17, 'historical_provider_bytes': 96849748,
        'measurement_receipts': [
            record(OUT / 'actual_small_metadata' / COMPLETE),
            record(acceptance_path), record(root_execution_path),
        ],
        'replay_disk_phase_bytes': 323512320 + 96849748 + 44817076,
        'minimum_additional_reserve_bytes': 32 << 20,
        'scope': 'Only these measured representation identities are admitted. Current census, full production source review, actual output count, full verifier and cold replay remain required.',
    }
    descriptor_path = OUT / 'PRODUCTION_REPRESENTATION_BINDING_V1.json'
    write(descriptor_path, descriptor)
    print(json.dumps({'actual_completed_utc': now(), 'status': 'PASS',
                      'retained_files': len(copies), 'retained_payload_bytes': sum(p['bytes'] for p in copies),
                      'acceptance': record(acceptance_path), 'production_binding': record(descriptor_path)}, indent=2))


if __name__ == '__main__':
    main()
