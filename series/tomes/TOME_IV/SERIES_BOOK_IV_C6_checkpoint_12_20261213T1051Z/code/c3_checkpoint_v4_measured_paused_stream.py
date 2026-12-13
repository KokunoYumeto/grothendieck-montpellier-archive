"""Stream the current authored Book IV work into <=95 MiB transport volumes.

No input archive, source cache, dependency payload, or prior checkpoint is
included. The active source trees are hardlinked to a private snapshot while every
writer stays paused through compression and complete post-write hash verification. Prior reviewed images/PDFs are included only in their first scheduled save;
later saves retain their manifests and named save receipts. Uploads are separate
explicit provider calls and never use this script to send messages.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import os
from pathlib import Path
import shutil
import stat
import time
from datetime import datetime, timezone
import zipfile

TOME = Path(__file__).resolve().parents[1]
RESTORE = TOME.parent
WORK = RESTORE
LIMIT = 95 * 1024 * 1024
BLOCK = 1024 * 1024


def sha(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as f:
        while b := f.read(BLOCK):
            h.update(b)
    return h.hexdigest()


def utc():
    return datetime.now(timezone.utc).isoformat()


class VolumeWriter(io.RawIOBase):
    def __init__(self, directory, stem):
        self.directory, self.stem = directory, stem
        self.paths, self.current, self.size, self.total = [], None, 0, 0

    def writable(self):
        return True

    def seekable(self):
        return False

    def tell(self):
        return self.total

    def write(self, data):
        view = memoryview(data)
        written = len(view)
        while view:
            if self.current is None or self.size == LIMIT:
                if self.current is not None:
                    self.current.close()
                path = self.directory / f'{self.stem}.stream{len(self.paths)+1:03d}'
                self.current = path.open('xb')
                self.paths.append(path)
                self.size = 0
            take = min(len(view), LIMIT - self.size)
            self.current.write(view[:take])
            self.size += take
            self.total += take
            view = view[take:]
        return written

    def flush(self):
        if self.current is not None and not self.current.closed:
            self.current.flush()

    def finish(self):
        if self.current is not None:
            self.current.close()
        result = []
        for i, old in enumerate(self.paths, 1):
            name = self.stem + '.zip' if len(self.paths) == 1 else self.stem + f'.zip.part{i:03d}'
            new = self.directory / name
            if new.exists():
                raise RuntimeError('Never overwrite an earlier checkpoint volume: ' + str(new))
            old.rename(new)
            result.append(new)
        self.paths = result
        return result


class CountingWriter(io.RawIOBase):
    """Count the identical nonseekable ZIP byte stream without retaining bytes."""
    def __init__(self):
        self.total = 0
    def writable(self):
        return True
    def seekable(self):
        return False
    def tell(self):
        return self.total
    def write(self, data):
        count = len(data)
        self.total += count
        return count


class ConcatenatedReader(io.RawIOBase):
    def __init__(self, paths):
        self.paths = paths
        self.sizes = [p.stat().st_size for p in paths]
        self.offset = 0
        self.total = sum(self.sizes)

    def readable(self):
        return True

    def seekable(self):
        return True

    def tell(self):
        return self.offset

    def seek(self, offset, whence=0):
        target = offset if whence == 0 else self.offset + offset if whence == 1 else self.total + offset
        if target < 0:
            raise ValueError('negative seek')
        self.offset = target
        return target

    def read(self, size=-1):
        remaining = self.total - self.offset if size < 0 else min(size, self.total - self.offset)
        chunks = []
        position = self.offset
        for path, length in zip(self.paths, self.sizes):
            if position >= length:
                position -= length
                continue
            take = min(remaining, length - position)
            with path.open('rb') as f:
                f.seek(position)
                chunks.append(f.read(take))
            remaining -= take
            self.offset += take
            position = 0
            if not remaining:
                break
        return b''.join(chunks)


def resource_record(step):
    return {'at_utc': utc(), 'step': step,
            'disk': dict(zip(['total', 'used', 'free'], shutil.disk_usage(WORK))),
            'meminfo': Path('/proc/meminfo').read_text(),
            'cgroup_memory_max': {str(p): p.read_text().strip() for p in Path('/sys/fs/cgroup').rglob('memory.max')}}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--number', type=int, required=True)
    ap.add_argument('--out-message', type=Path, required=True)
    args = ap.parse_args()
    number = args.number
    stem = f'SERIES_BOOK_IV_C3_checkpoint_{number:02d}'
    clock = json.loads((TOME / 'records/c3/RUN_CLOCK.json').read_text())
    epoch = datetime.fromisoformat(clock['start_utc']).timestamp()
    due = epoch + 2700 * number
    if time.time() < due:
        raise RuntimeError(f'The fixed 45-minute checkpoint is not due until {datetime.fromtimestamp(due,timezone.utc).isoformat()}')
    destination = WORK / 'deliveries' / stem
    if destination.exists():
        raise RuntimeError('Checkpoint destination already exists; inspect any partial save instead of overwriting.')
    pause_path = TOME / 'records/c3/checkpoints/CP07_ALL_WRITERS_PAUSED.json'
    pause = json.loads(pause_path.read_text())
    if number != 7 or pause.get('all_writers_paused_through_hash_verification') is not True:
        raise RuntimeError('This reviewed derivative requires the actual CP07 writer-pause receipt.')
    measurement = resource_record('before hardlinked checkpoint snapshot and streaming under full writer pause')
    if measurement['disk']['free'] < 64 * 1024 * 1024:
        raise RuntimeError('Less than64MiB free for checkpoint metadata; resolve disk pressure.')
    recdir = TOME / 'records/c3/checkpoints'
    recdir.mkdir(parents=True, exist_ok=True)
    (recdir / f'{stem}_RESOURCES.json').write_text(json.dumps(measurement, indent=2) + '\n')
    if args.out_message.name != stem + '_out.md':
        raise RuntimeError('Outgoing message must use the exact checkpoint name.')
    destination.mkdir(parents=True)
    snapshot = destination / 'snapshot'
    snapshot.mkdir()
    excluded = []
    prior_retention = TOME / 'records/c2/REVIEW_RETENTION.json'
    retention = json.loads(prior_retention.read_text()) if prior_retention.exists() else {'objects': []}
    inherited = {x['relative_path']: x for x in retention['objects']}
    current_retention = TOME / 'records/c3/REVIEW_RETENTION.json'
    current_objects = json.loads(current_retention.read_text())['objects'] if current_retention.exists() else []
    omit = {x['relative_path'] for x in retention['objects'] if x.get('superseded')}
    omit.update(x['relative_path'] for x in current_objects
                if x.get('superseded') and x['first_checkpoint_number'] < number)
    inherited_exclusions = RESTORE / 'CHECKPOINT_EXCLUSIONS.json'
    inherited_receipt = snapshot / 'INHERITED_C2_CP08_CHECKPOINT_EXCLUSIONS.json'
    shutil.copyfile(inherited_exclusions, inherited_receipt)
    files = [inherited_receipt]
    for base in [TOME, RESTORE / 'work_analysis']:
        for source in sorted(base.rglob('*')):
            if not source.is_file():
                continue
            rel = source.relative_to(RESTORE).as_posix()
            if source.is_symlink():
                raise RuntimeError('Unexpected authored-tree symlink: ' + rel)
            if ('milnor_primary_review' in source.parts or
                ({'source_views', 'source_review'} & set(source.parts) and source.suffix.lower() in {'.png','.jpg','.jpeg','.webp','.pdf'})):
                excluded.append({'path': rel, 'reason': 'Original human-source page raster; source receipt and exact locator retained', 'sha256': sha(source)})
                continue
            if source.suffix.lower() in {'.zip', '.deb', '.tar', '.gz', '.bz2', '.xz', '.pyc'} or '__pycache__' in source.parts:
                excluded.append({'path': rel, 'reason': 'input/archive/runtime bytecode excluded', 'sha256': sha(source)})
                continue
            if rel in omit:
                rec = inherited.get(rel) or next((x for x in current_objects if x['relative_path']==rel), {})
                excluded.append({'path': rel, 'reason': 'superseded review image/PDF already deposited; named retention receipt preserved', 'sha256': sha(source), 'first_checkpoint': rec.get('first_checkpoint')})
                continue
            before = source.stat()
            target = snapshot / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            os.link(source, target)
            after = source.stat()
            if target.stat().st_ino != after.st_ino or target.stat().st_dev != after.st_dev:
                raise RuntimeError('Snapshot hardlink identity failed: ' + rel)
            if (before.st_size, before.st_mtime_ns) != (after.st_size, after.st_mtime_ns):
                raise RuntimeError('Authored file changed during snapshot: ' + rel)
            files.append(target)
    message = snapshot / args.out_message.name
    shutil.copyfile(args.out_message, message)
    files.append(message)
    exclusions = snapshot / 'CHECKPOINT_EXCLUSIONS.json'
    exclusions.write_text(json.dumps({'at_utc': utc(), 'rules': 'Only authored TOME_IV and work_analysis trees. Input/source/dependency caches outside these trees are excluded by construction. No prior checkpoint ZIPs are copied.', 'excluded': excluded}, indent=2) + '\n')
    files.append(exclusions)
    manifest = snapshot / 'MANIFEST.tsv'
    with manifest.open('w', newline='') as f:
        writer = csv.writer(f, delimiter='\t', lineterminator='\n')
        writer.writerow(['path', 'bytes', 'sha256'])
        for path in sorted(files):
            writer.writerow([path.relative_to(snapshot).as_posix(), path.stat().st_size, sha(path)])
    files.append(manifest)
    # Measure this exact frozen ZIP stream before allocating its transport files.
    sizing = CountingWriter()
    with zipfile.ZipFile(sizing, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=6, allowZip64=True) as archive:
        for path in sorted(files):
            archive.write(path, path.relative_to(snapshot).as_posix())
    before_stream = resource_record('after exact ZIP-size preflight and before transport allocation')
    reserve = 128 * 1024 * 1024
    if before_stream['disk']['free'] < sizing.total + reserve:
        raise RuntimeError('Insufficient disk for measured ZIP bytes plus128MiB reserve: ' + str(sizing.total))
    output = VolumeWriter(destination, stem)
    with zipfile.ZipFile(output, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=6, allowZip64=True) as archive:
        for path in sorted(files):
            archive.write(path, path.relative_to(snapshot).as_posix())
    # Every linked snapshot file must retain its complete manifest bytes.
    with manifest.open(newline='') as f:
        for entry in csv.DictReader(f, delimiter='\t'):
            frozen = snapshot / entry['path']
            if frozen.stat().st_size != int(entry['bytes']) or sha(frozen) != entry['sha256']:
                raise RuntimeError('Writer-pause content drift: ' + entry['path'])
    if output.total != sizing.total:
        raise RuntimeError('ZIP byte count differs from the frozen preflight stream.')
    parts = output.finish()
    whole_hash = hashlib.sha256()
    volume_records = []
    for path in parts:
        if path.stat().st_size > LIMIT:
            raise RuntimeError('Transport volume exceeds95MiB.')
        with path.open('rb') as f:
            while block := f.read(BLOCK):
                whole_hash.update(block)
        volume_records.append({'name': path.name, 'bytes': path.stat().st_size, 'sha256': sha(path)})
    with zipfile.ZipFile(ConcatenatedReader(parts)) as archive:
        bad = archive.testzip()
        if bad:
            raise RuntimeError('ZIP CRC failure: ' + bad)
        members = len(archive.infolist())
    receipt = {'at_utc': utc(), 'checkpoint': stem, 'number': number,
               'scheduled_due_utc': datetime.fromtimestamp(due, timezone.utc).isoformat(),
               'whole_bytes': sum(x['bytes'] for x in volume_records),
               'whole_sha256': whole_hash.hexdigest(), 'volumes': volume_records,
               'members': members, 'manifest_sha256': sha(manifest),
               'crc_verified_all_members': True, 'streamed_no_whole_archive_buffer': True,
               'provider_saves': 'pending; actual provider receipts are separate',
               'snapshot_method': 'same-filesystem hardlinks during complete writer pause',
               'all_manifest_file_hashes_reverified_after_compression': True,
               'writer_pause_receipt_sha256': sha(pause_path),
               'exact_zip_size_preflight_bytes': sizing.total,
               'actual_stream_matches_size_preflight': output.total == sizing.total,
               'preallocation_resource_measurement': before_stream,
               'free_disk_reserve_required_bytes': reserve}
    receipt_path = destination / (stem + '_SPLIT_MANIFEST.json')
    receipt_path.write_text(json.dumps(receipt, indent=2) + '\n')
    if len(parts) > 1:
        script = """from pathlib import Path
import hashlib,json
p=Path(__file__).resolve().parent
m=json.loads(next(p.glob('*_SPLIT_MANIFEST.json')).read_text())
out=p/(m['checkpoint']+'.zip')
h=hashlib.sha256()
with out.open('xb') as f:
 for v in m['volumes']:
  q=p/v['name'];g=hashlib.sha256()
  with q.open('rb') as a:
   while b:=a.read(1048576):g.update(b);h.update(b);f.write(b)
  assert q.stat().st_size==v['bytes'] and g.hexdigest()==v['sha256']
assert out.stat().st_size==m['whole_bytes'] and h.hexdigest()==m['whole_sha256']
print(out)
"""
        helper = destination / (stem + '_REASSEMBLY.zip')
        with zipfile.ZipFile(helper, 'x', compression=zipfile.ZIP_DEFLATED) as z:
            z.write(receipt_path, receipt_path.name)
            z.writestr(stem + '_reassemble.py', script)
        parts.append(helper)
    shutil.copyfile(receipt_path, recdir / receipt_path.name)
    shutil.rmtree(snapshot)
    print(json.dumps({'receipt': str(receipt_path), 'files_to_save': [str(p) for p in parts], 'members': members, 'bytes': receipt['whole_bytes']}, indent=2))


if __name__ == '__main__':
    main()
