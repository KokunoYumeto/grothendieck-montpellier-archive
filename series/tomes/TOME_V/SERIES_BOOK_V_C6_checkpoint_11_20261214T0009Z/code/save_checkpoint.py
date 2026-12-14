"""Stream one current work tree to bounded ZIP parts and verify its contents.

Run only at the scheduled checkpoint boundary. No earlier checkpoint is
overwritten. The small reassembly ZIP describes the complete transport.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import io
import json
from pathlib import Path
import shutil
import zipfile

LIMIT = 95 * 1024 * 1024
BLOCK = 1024 * 1024


def useful_checkpoint_file(path, root):
    """Apply C6 telegrams002--005: useful evidence, one current tome pair.

    TeX inputs and proof/check records remain included. Only identified
    rebuild products and rendering/cache directories are omitted. Nothing
    is deleted from the working tree or from an earlier saved checkpoint.
    """
    rel = path.relative_to(root)
    parts = rel.parts
    if '__pycache__' in parts or path.suffix == '.pyc':
        return False
    if 'records' in parts and 'build' in parts:
        pos = parts.index('records')
        if parts[pos:pos + 2] == ('records', 'build'):
            return parts[pos + 2:] == ('BUILD_RESULT.json',)
    if path.suffix in {'.aux', '.toc', '.bbl', '.blg', '.lof', '.lot',
                       '.fls', '.fdb_latexmk', '.synctex', '.fmt'}:
        return False
    paper_outputs = {
        'papers/2612.00409/main.pdf',
        'papers/height_two_correspondences/HEIGHT_TWO_CORRESPONDENCES.pdf',
        'papers/2612.00410/PUBLICATION_SINGULAR_ALL_DIMENSIONS.pdf',
        'papers/2612.00412/main.pdf',
    }
    tome_relative = '/'.join(parts[1:]) if parts and parts[0] == 'TOME_V' else rel.as_posix()
    if tome_relative in paper_outputs:
        return False
    return True


class Parts(io.RawIOBase):
    def __init__(self, directory, archive_name):
        self.directory, self.archive_name = directory, archive_name
        self.total = 0
        self.whole_hash = hashlib.sha256()
        self.parts = []
        self.handle = None
        self.current_hash = None
        self.current_size = 0

    def writable(self):
        return True

    def seekable(self):
        return False

    def tell(self):
        return self.total

    def finish_part(self):
        if self.handle is not None:
            self.handle.close()
            self.parts.append({'name': self.path.name, 'bytes': self.current_size,
                               'sha256': self.current_hash.hexdigest()})
            self.handle = None

    def write(self, data):
        view = memoryview(data)
        original_size = len(view)
        while view:
            if self.handle is None:
                self.path = self.directory / f'{self.archive_name}.part{len(self.parts)+1:03d}'
                self.handle = self.path.open('xb')
                self.current_hash = hashlib.sha256()
                self.current_size = 0
            take = min(len(view), LIMIT - self.current_size)
            piece = view[:take]
            self.handle.write(piece)
            self.current_hash.update(piece)
            self.whole_hash.update(piece)
            self.current_size += take
            self.total += take
            view = view[take:]
            if self.current_size == LIMIT:
                self.finish_part()
        return original_size

    def flush(self):
        if self.handle:
            self.handle.flush()


REASSEMBLE = r'''"""Reassemble and verify the named checkpoint without loading it into memory."""
import hashlib, json, pathlib, sys, zipfile
base = pathlib.Path(__file__).resolve().parent
manifest = json.loads((base/'SPLIT_MANIFEST.json').read_text())
name = manifest['archive_name']
single = len(manifest['parts']) == 1 and manifest['parts'][0]['name'] == name
target = base/name
whole = hashlib.sha256()
size = 0
output = None if single else target.open('xb')
try:
 for part in manifest['parts']:
  digest = hashlib.sha256(); count = 0
  with (base/part['name']).open('rb') as source:
   while data := source.read(1024*1024):
    digest.update(data); whole.update(data); count += len(data); size += len(data)
    if output: output.write(data)
  assert count == part['bytes'] and digest.hexdigest() == part['sha256'], part['name']
finally:
 if output: output.close()
assert size == manifest['bytes'] and whole.hexdigest() == manifest['sha256']
with zipfile.ZipFile(target) as archive:
 assert archive.testzip() is None
 members = json.loads(archive.read('CHECKPOINT_MANIFEST.json'))['files']
 for item in members:
  digest = hashlib.sha256(); count = 0
  with archive.open(item['path']) as source:
   while data := source.read(1024*1024): digest.update(data); count += len(data)
  assert count == item['bytes'] and digest.hexdigest() == item['sha256'], item['path']
 print('Verified', len(members), 'files in', name)
 if '--extract' in sys.argv:
  destination = base/name.removesuffix('.zip')
  for item in archive.infolist():
   path = pathlib.PurePosixPath(item.filename)
   assert not path.is_absolute() and '..' not in path.parts
  archive.extractall(destination)
  print('Extracted to', destination)
'''


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('work_root', type=Path)
    parser.add_argument('output_directory', type=Path)
    parser.add_argument('archive_name')
    args = parser.parse_args()
    root = args.work_root.resolve()
    out = args.output_directory.resolve()
    out.mkdir(parents=True, exist_ok=True)
    assert not list(out.iterdir()), 'Use a new empty checkpoint directory.'
    assert root not in out.parents and out != root
    capacity = shutil.disk_usage(out)
    assert capacity.free > 500_000_000
    started = datetime.now(timezone.utc).isoformat()
    all_files = sorted(p for p in root.rglob('*') if p.is_file())
    items = [p for p in all_files if useful_checkpoint_file(p, root)]
    assert not any(p.is_symlink() for p in items), 'Materialize required sources first.'
    writer = Parts(out, args.archive_name)
    members = []
    with zipfile.ZipFile(writer, 'w', compression=zipfile.ZIP_DEFLATED,
                         compresslevel=6, allowZip64=True) as archive:
        for path in items:
            before = path.stat()
            name = path.relative_to(root).as_posix()
            digest = hashlib.sha256()
            count = 0
            with path.open('rb') as source, archive.open(name, 'w', force_zip64=True) as target:
                while data := source.read(BLOCK):
                    target.write(data)
                    digest.update(data)
                    count += len(data)
            after = path.stat()
            assert (before.st_size, before.st_mtime_ns) == (after.st_size, after.st_mtime_ns), name
            members.append({'path': name, 'bytes': count, 'sha256': digest.hexdigest()})
        archive.writestr('CHECKPOINT_MANIFEST.json', json.dumps({
            'started_utc': started, 'files': members,
            'logical_bytes': sum(p['bytes'] for p in members)}, indent=2)+'\n')
    writer.finish_part()
    if len(writer.parts) == 1:
        old = out / writer.parts[0]['name']
        old.rename(out / args.archive_name)
        writer.parts[0]['name'] = args.archive_name
    manifest = {'archive_name': args.archive_name, 'format': 'ZIP/DEFLATE',
                'started_utc': started, 'captured_utc': datetime.now(timezone.utc).isoformat(),
                'bytes': writer.total, 'sha256': writer.whole_hash.hexdigest(),
                'maximum_part_bytes': LIMIT, 'parts': writer.parts,
                'logical_files': len(members), 'logical_bytes': sum(p['bytes'] for p in members),
                'retention_rule': 'C6 telegrams002--005: current complete TeX/state/useful evidence; current tome PDFs once; identified rebuild products and renders omitted.',
                'omitted_rebuild_files': len(all_files) - len(items),
                'omitted_rebuild_bytes': sum(p.stat().st_size for p in all_files if p not in items),
                'capacity_free_bytes_before': capacity.free}
    # Verify a single bounded ZIP directly. For a multipart ZIP, join by streaming
    # to a temporary file in this output directory, then discard that duplicate.
    joined = out / args.archive_name
    temporary_join = len(writer.parts) > 1
    if temporary_join:
        with joined.open('xb') as target:
            for part in writer.parts:
                with (out / part['name']).open('rb') as source:
                    shutil.copyfileobj(source, target, BLOCK)
    with zipfile.ZipFile(joined) as archive:
        assert archive.testzip() is None
        for item in members:
            digest = hashlib.sha256(); count = 0
            with archive.open(item['path']) as source:
                while data := source.read(BLOCK):
                    digest.update(data); count += len(data)
            assert count == item['bytes'] and digest.hexdigest() == item['sha256'], item['path']
    if temporary_join:
        joined.unlink()
    manifest['verified_utc'] = datetime.now(timezone.utc).isoformat()
    manifest['verification'] = 'Every member CRC and logical-file SHA256 passed.'
    manifest_path = out / 'SPLIT_MANIFEST.json'
    manifest_path.write_text(json.dumps(manifest, indent=2)+'\n')
    helper = out / 'REASSEMBLE.py'
    helper.write_text(REASSEMBLE)
    companion = out / args.archive_name.replace('.zip', '_REASSEMBLY.zip')
    with zipfile.ZipFile(companion, 'x', zipfile.ZIP_DEFLATED) as archive:
        archive.write(manifest_path, manifest_path.name)
        archive.write(helper, helper.name)
        archive.writestr('README.txt', 'Keep the manifest and helper beside every named transport file.\n'
                         'Run python3 REASSEMBLE.py to verify; add --extract to restore.\n'
                         'A single bounded ZIP can also be opened directly.\n')
    print(json.dumps(manifest, indent=2), flush=True)


if __name__ == '__main__':
    main()
