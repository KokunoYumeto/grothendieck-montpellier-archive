"""Retain actual CP25 execution records after the verified snapshot is closed."""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import shutil
import zipfile

BASE = Path('/workspace/scratch/5bf771930fc0')
ROOT = BASE / 'TOME_II_B'
RUNTIME = BASE / 'checkpoint25_v26_20261206T1920Z/runtime'
ARCHIVE = RUNTIME.parent / 'TOME_II_B_checkpoint_25.zip'
DEST = ROOT / 'records/CHECKPOINT25_V26_SUCCESSFUL_RUNTIME_20261206'
EXPECTED_ZIP = 'b2be01077aabcbde4cabfb8b923becd89e1c92461af4ef689c167bb2a50035be'
EXPECTED_MANIFEST = '7494a53160e710f45f162f1532577bb674c6596b7294cf4ee60ab7ab8fc95305'
EXPECTED_OLD = 'bba6883e446a7542c2ed561c02e5adc6b3d3af14d98322f723ba546ffa3b178f'


def sha(path: Path) -> str:
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def identity(path: Path) -> dict:
    return {'path': str(path), 'bytes': path.stat().st_size, 'sha256': sha(path)}


def main() -> None:
    begun = dt.datetime.now(dt.timezone.utc).isoformat()
    assert not DEST.exists(), 'Refuse an existing post-snapshot record directory.'
    assert ARCHIVE.stat().st_size == 532838638 and sha(ARCHIVE) == EXPECTED_ZIP
    verification = json.loads((RUNTIME / 'verification.stdout').read_text())
    cold = json.loads((RUNTIME / 'COLD_REPLAY_RESULT.json').read_text())
    assert sha(RUNTIME / 'verification.stdout') == '73c3c82845d87a80c34195c998a89875cb50a844089f15e8d663609831f9f67a'
    assert sha(RUNTIME / 'COLD_REPLAY_RESULT.json') == '390be987a9b33ef981556b09adf93d7fb4bbe144cdb456a7196b58183ae1ad74'
    for name in ('prepare', 'writer', 'verification', 'cold_replay'):
        execution = json.loads((RUNTIME / (name + '.execution.json')).read_text())
        assert execution['returncode'] == 0
        for key in ('stdout', 'stderr'):
            recorded = execution[key]
            p = Path(recorded['path'])
            assert p.stat().st_size == recorded['bytes'] and sha(p) == recorded['sha256']
    assert verification['sha256'] == EXPECTED_ZIP
    assert verification['manifest_sha256'] == EXPECTED_MANIFEST
    assert verification['independent_frozen_tree_comparison']['all_paths_sizes_sha256_and_modes'] == 'passed'
    assert verification['independent_supplied_source_exclusion']['nonempty_collisions'] == 0
    assert cold['sha256'] == EXPECTED_ZIP and cold['manifest_sha256'] == EXPECTED_MANIFEST
    for key in ('canonical_manifest_fully_disk_replayed', 'current_provider_map_and_readback_match',
                'all_transport_containers_retained_in_archive', 'temporary_payloads_unlinked',
                'archive_unchanged', 'no_full_tree_clone_created',
                'no_original_input_or_supplied_source_tree_read'):
        assert cold[key] is True, key
    assert len(cold['readback_files']) == 6388
    assert cold['alias_current_logical_files_fully_replayed'] == 31
    assert cold['directories']['directories'] == 327
    old = ROOT / 'PACKAGE_MANIFEST.json'
    retained = ROOT / 'records/history/CHECKPOINT25_CP24_BASELINE_V25_20261206/PACKAGE_MANIFEST_CHECKPOINT24.json'
    assert sha(old) == EXPECTED_OLD and old.read_bytes() == retained.read_bytes()
    with zipfile.ZipFile(ARCHIVE) as z:
        manifest_bytes = z.read('TOME_II_B/PACKAGE_MANIFEST.json')
    assert hashlib.sha256(manifest_bytes).hexdigest() == EXPECTED_MANIFEST
    assert json.loads(manifest_bytes)['checkpoint'] == 25
    DEST.mkdir()
    copied = []
    for path in sorted(RUNTIME.iterdir()):
        assert path.is_file(), path
        if path.name == 'TEXT_ASSETS_CP25_V26.tar.xz':
            continue  # Sole declared external transport encoding, already in the ZIP.
        target = DEST / path.name
        shutil.copy2(path, target)
        assert identity(path)['sha256'] == identity(target)['sha256']
        copied.append(identity(target))
    temporary = ROOT / '.PACKAGE_MANIFEST.cp25_install.tmp'
    with temporary.open('xb') as f:
        f.write(manifest_bytes)
        f.flush()
        os.fsync(f.fileno())
    os.chmod(temporary, old.stat().st_mode & 0o7777)
    os.replace(temporary, old)
    assert sha(old) == EXPECTED_MANIFEST
    record = {
        'recording_started_utc': begun,
        'recording_completed_utc': dt.datetime.now(dt.timezone.utc).isoformat(),
        'freeze_released_after_actual_cold_replay_completed_utc': cold['completed_utc'],
        'archive': identity(ARCHIVE),
        'manifest_installed': identity(old),
        'prior_manifest_retained_exactly': identity(retained),
        'full_verification_completed_utc': verification['verified_at_utc'],
        'cold_replay_scope': cold['scope'],
        'runtime_records_copied_exactly': copied,
        'external_encoding_not_logical_file': identity(RUNTIME / 'TEXT_ASSETS_CP25_V26.tar.xz'),
        'save_status_at_this_record': 'not inferred; separate actual save receipt required',
        'snapshot_scope': 'These execution receipts and this record postdate CP25 and are retained for the next checkpoint. No successful archive is changed.',
        'mathematical_scope': 'No new mathematical proof, reproof, or chapter admission is inferred from packaging checks.'
    }
    p = DEST / 'RELEASE_AND_CANONICAL_INSTALL.json'
    p.write_text(json.dumps(record, indent=2, ensure_ascii=False) + '\n')
    for path in (ROOT / 'REPORT.md', ROOT / 'PROGRESS_LEDGER.md'):
        with path.open('a') as f:
            f.write('\n\n### CP25 actual archive verification, ' + record['recording_completed_utc'] + '\n\n')
            f.write('The 532,838,638-byte archive passed full independent frozen-tree and supplied-source verification at 19:26:19 UTC, then archive-only bounded disk replay at 19:27:14 UTC. Every ordinary file was written, reopened, and hashed; 31 immutable aliases and all 327 directory paths/modes were checked. All three compressed streams were read to complete tar/XZ EOF. This was file-by-file replay, not simultaneous whole-tree restoration or cache eviction. The exact actual receipts are retained in records/CHECKPOINT25_V26_SUCCESSFUL_RUNTIME_20261206. The freeze is released. Save completion is recorded separately; no progress-review movement or mathematical admission is inferred.\n')
    assert (ROOT / 'REPORT.md').read_text().splitlines()[0] == 'INCOMPLETE'
    print(json.dumps({'record': identity(p), 'manifest': identity(old), 'copied_files': len(copied)}, indent=2))


if __name__ == '__main__':
    main()
