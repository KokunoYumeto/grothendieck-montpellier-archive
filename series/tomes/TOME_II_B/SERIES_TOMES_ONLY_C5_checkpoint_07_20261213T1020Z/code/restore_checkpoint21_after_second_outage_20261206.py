"""Restore and verify the exact durable checkpoint after the second outage.

This restores only checkpoint 21. Later staged records are merged separately.
The original archive, manifest, historical assets and check rows are preserved.
"""
from pathlib import Path, PurePosixPath
from datetime import datetime, timezone
import csv
import hashlib
import json
import shutil
import stat
import subprocess
import sys
import zipfile

ARCHIVE = Path('/tmp/tome_recovery_after_second_20261206/TOME_II_B_checkpoint_21.zip')
ROOT = Path('/tmp/tome_work_20261206/TOME_II_B')
WORKSPACE = Path('/workspace/scratch/5bf771930fc0')
EXPECTED_ARCHIVE_SHA = 'd033927951f730c5f59eb74025b28303035a9b1e2cad6d8f19baf63dcf5af794'
EXPECTED_MANIFEST_SHA = '2d41a18322dab3c1ef838c22853f6e56857cbdaf9b1b34fda9c60b8e322aa1b5'
EXPECTED_RESTORER_SHA = 'cd8140d3eafc7d3aebf1ed34df0ce3ffc506ba398a1f84e5ed350d18706688a8'

def utc():
    return datetime.now(timezone.utc).isoformat()

def require(condition, message):
    if not condition:
        raise RuntimeError(message)

def sha(path):
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(block)
    return digest.hexdigest()

def safe_relative(name):
    p = PurePosixPath(name)
    require(not p.is_absolute() and '..' not in p.parts and str(p) == name and name,
            'Unsafe or noncanonical relative name: ' + repr(name))
    return p

def main():
    started = utc()
    require(ARCHIVE.stat().st_size == 530615752, 'Archive size differs')
    require(sha(ARCHIVE) == EXPECTED_ARCHIVE_SHA, 'Archive SHA differs')
    require(not ROOT.exists(), 'Refuse to replace an existing restoration root')
    with zipfile.ZipFile(ARCHIVE) as package:
        members = package.infolist()
        names = [entry.filename for entry in members]
        require(len(names) == len(set(names)), 'Duplicate ZIP member')
        prefix = 'TOME_II_B/'
        require(all(name.startswith(prefix) for name in names), 'Unexpected ZIP root')
        manifest_raw = package.read(prefix + 'PACKAGE_MANIFEST.json')
        require(hashlib.sha256(manifest_raw).hexdigest() == EXPECTED_MANIFEST_SHA,
                'Manifest SHA differs')
        manifest = json.loads(manifest_raw)
        require(manifest['checkpoint'] == 21 and manifest['completion_status'] == 'INCOMPLETE',
                'Unexpected checkpoint identity')
        file_rows = manifest['files']
        by_path = {row['path']: row for row in file_rows}
        require(len(by_path) == len(file_rows) == 5113, 'Unexpected manifest census')
        for name in by_path:
            safe_relative(name)
        bundle = manifest['historical_asset_bundle']
        safe_relative(bundle['path'])
        direct = {name: row for name, row in by_path.items() if row['storage'] == 'zip_member'}
        expected_zip = {prefix + name for name in direct}
        expected_zip.update({prefix + 'PACKAGE_MANIFEST.json', prefix + bundle['path']})
        require(set(names) == expected_zip and len(members) == 2677,
                'Unexpected outer ZIP members')
        ROOT.mkdir(parents=True)
        for number, info in enumerate(members, 1):
            relative = info.filename[len(prefix):]
            safe_relative(relative)
            mode = (info.external_attr >> 16) & 0xFFFF
            require(not stat.S_ISLNK(mode) and not info.is_dir(),
                    'Unexpected link or directory member')
            target = ROOT / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            require(target.resolve().is_relative_to(ROOT.resolve()), 'Escaping target')
            digest = hashlib.sha256()
            count = 0
            with package.open(info) as source, target.open('xb') as destination:
                for block in iter(lambda: source.read(1024 * 1024), b''):
                    destination.write(block)
                    digest.update(block)
                    count += len(block)
            require(count == info.file_size, 'ZIP member size mismatch: ' + relative)
            if relative in direct:
                expected = direct[relative]
            elif relative == bundle['path']:
                expected = bundle
            else:
                expected = {'bytes': len(manifest_raw), 'sha256': EXPECTED_MANIFEST_SHA}
            require(count == expected['bytes'] and digest.hexdigest() == expected['sha256'],
                    'Extracted member mismatch: ' + relative)
            if number % 600 == 0:
                print(json.dumps({'zip_members_verified': number}), flush=True)

    restorer = ROOT / 'code/restore_historical_assets.py'
    require(sha(restorer) == EXPECTED_RESTORER_SHA, 'Inspected restorer bytes changed')
    history_run = subprocess.run([sys.executable, str(restorer)], cwd=ROOT,
                                 capture_output=True, text=True)
    require(history_run.returncode == 0,
            'Historical restore failed: ' + history_run.stdout + history_run.stderr)
    print(history_run.stdout, end='', flush=True)
    for number, row in enumerate(file_rows, 1):
        target = ROOT / row['path']
        require(target.is_file() and not target.is_symlink(),
                'Missing restored ordinary file: ' + row['path'])
        require(target.stat().st_size == row['bytes'] and sha(target) == row['sha256'],
                'Full restored-file verification failed: ' + row['path'])
    empty_rows = manifest['empty_generated_auxiliaries_represented_by_metadata']
    require(len(empty_rows) == 56, 'Unexpected empty-file census')
    for row in empty_rows:
        safe_relative(row['path'])
        target = ROOT / row['path']
        require(target.is_file() and target.stat().st_size == 0
                and sha(target) == row['sha256'], 'Empty-file mismatch: ' + row['path'])
    require((ROOT / 'REPORT.md').read_text().splitlines()[0] == 'INCOMPLETE',
            'Original report status changed')
    census = {}
    for name in ('INVENTORY.tsv', 'CHECK_EVENTS.tsv'):
        with (ROOT / name).open(newline='') as stream:
            records = list(csv.DictReader(stream, delimiter='\t'))
        census[name] = {'rows': len(records), 'sha256': sha(ROOT / name)}
    require(census['INVENTORY.tsv']['rows'] == 9753
            and census['CHECK_EVENTS.tsv']['rows'] == 18647, 'Master counts changed')
    require(census['INVENTORY.tsv']['sha256']
            == 'f01ea771f4230bced0ba7c46b115e1980e1ba91147eb1366f76c2e36f90c9d87',
            'Inventory differs from retained baseline')
    require(census['CHECK_EVENTS.tsv']['sha256']
            == 'ea902d12d87749f467a59d175f265a89e9529ef08367a99659587d026e7fde8e',
            'Check events differ from retained baseline')
    for name in ('source', 'source_updates'):
        alias = ROOT.parent / name
        require(not alias.exists() and not alias.is_symlink(), 'Existing source alias')
        alias.symlink_to(WORKSPACE / name, target_is_directory=True)
    code_destination = ROOT / 'code' / Path(__file__).name
    require(not code_destination.exists(), 'Restoration code name already exists')
    shutil.copyfile(__file__, code_destination)
    receipt = {
        'started_utc': started, 'completed_and_full_readback_utc': utc(),
        'status': 'EXACT CHECKPOINT21 BASELINE RESTORED; POST-CHECKPOINT WORK NOT YET MERGED',
        'archive_path': str(ARCHIVE), 'archive_bytes': ARCHIVE.stat().st_size,
        'archive_sha256': EXPECTED_ARCHIVE_SHA,
        'library_file_id': 'libfile_fde3_f-51ffdfefde90819186e8a6ce20f63462_c6789dc4b4d481919ad633aabe6d84d0',
        'file_id': 'file_00000000907c81f4840ab20cd29806cf',
        'manifest_sha256': EXPECTED_MANIFEST_SHA,
        'ordinary_original_files_verified': len(file_rows),
        'empty_original_files_verified': len(empty_rows),
        'historical_restorer_sha256': EXPECTED_RESTORER_SHA,
        'historical_restore_stdout': history_run.stdout,
        'historical_restore_stderr': history_run.stderr,
        'physical_master_census': census,
        'authored_restoration_code': {
            'path': str(code_destination.relative_to(ROOT)),
            'sha256': sha(code_destination)
        },
        'scope': 'Actual second restoration time; no backdating to the first restoration. All original checkpoint bytes verified. Later lost/staged work is reconciled separately.'
    }
    destination = ROOT / 'records/CHECKPOINT21_SECOND_ACTUAL_RESTORATION_20261206.json'
    require(not destination.exists(), 'Receipt already exists')
    destination.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + '\n')
    require(json.loads(destination.read_text()) == receipt, 'Receipt readback failed')
    print(json.dumps({'receipt': str(destination), 'sha256': sha(destination),
                      'completed_utc': receipt['completed_and_full_readback_utc'],
                      'physical_master_census': census}, indent=2), flush=True)

if __name__ == '__main__':
    main()
