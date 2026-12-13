#!/usr/bin/env python3
"""Reproduce the rejected v25 encoding from its exact retained logical inputs.

Default: hash the deterministic encoding without creating another transport.
An optional output is created exclusively outside the deliverable root.
This program does not validate or create a successful checkpoint.
"""
import argparse
import hashlib
import io
import json
import lzma
import os
from pathlib import Path, PurePosixPath
import stat
import tarfile
from datetime import datetime, timezone

INDEX = 'records/CHECKPOINT25_TEXT_ASSET_BUNDLE_INDEX_V25_20261206.json'
INDEX_SHA = '0fea8706c7d00cb0c59d48a3b19e6f6ef377f9a5a0641c0f5696ac59dbb2995e'
MAP = 'records/CHECKPOINT25_V25_SIZE_REJECTION_20261206/REPLAY_INPUT_MAP_V2.json'
PROFILE = dict(id=lzma.FILTER_LZMA2, dict_size=4194304,
               mode=lzma.MODE_NORMAL, mf=lzma.MF_BT4,
               nice_len=128, depth=0, lc=3, lp=0, pb=2)


def require(test, message):
    if not test:
        raise RuntimeError(message)


def identity(path):
    digest = hashlib.sha256()
    count = 0
    with path.open('rb') as stream:
        while chunk := stream.read(1048576):
            count += len(chunk)
            digest.update(chunk)
    return count, digest.hexdigest(), stat.S_IMODE(path.stat().st_mode)


def safe(root, name):
    p = PurePosixPath(name)
    require(not p.is_absolute() and '..' not in p.parts, 'Unsafe input path')
    out = root.joinpath(*p.parts)
    require(not out.is_symlink() and out.resolve().is_relative_to(root), 'Unsafe resolved input')
    return out


class Sink(io.RawIOBase):
    def __init__(self, output):
        self.output = output
        self.count = 0
        self.digest = hashlib.sha256()

    def writable(self):
        return True

    def write(self, data):
        self.count += len(data)
        self.digest.update(data)
        if self.output is not None:
            require(self.output.write(data) == len(data), 'Short encoded write')
        return len(data)


class CheckedReader:
    def __init__(self, stream):
        self.stream = stream
        self.count = 0
        self.digest = hashlib.sha256()

    def read(self, size=-1):
        data = self.stream.read(size)
        self.count += len(data)
        self.digest.update(data)
        return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    root = args.root.resolve()
    started = datetime.now(timezone.utc).isoformat()
    index_bytes = (root / INDEX).read_bytes()
    require(hashlib.sha256(index_bytes).hexdigest() == INDEX_SHA, 'Failed index identity differs')
    index = json.loads(index_bytes)
    mapping_bytes = (root / MAP).read_bytes()
    mapping = json.loads(mapping_bytes)
    expected = index['files']
    require(mapping['index_sha256'] == INDEX_SHA, 'Input map targets another index')
    by_path = {row['path']: row for row in mapping['files']}
    require(len(by_path) == len(expected) == len(mapping['files']), 'Input map cardinality differs')
    inputs = []
    for row in expected:
        m = by_path[row['path']]
        require(all(m[key] == row[key] for key in ('bytes', 'sha256', 'mode')), 'Input map identity differs')
        p = safe(root, m['retained_path'])
        want = (row['bytes'], row['sha256'], row['mode'])
        require(p.is_file() and identity(p) == want, 'Exact retained input missing: ' + row['path'])
        inputs.append((row, p))
    output = None
    if args.output is not None:
        target = args.output.resolve()
        require(not target.is_relative_to(root), 'Replayed transport must be outside logical root')
        output = target.open('xb')
    sink = Sink(output)
    try:
        with lzma.LZMAFile(sink, 'w', format=lzma.FORMAT_XZ,
                           check=lzma.CHECK_CRC64, filters=[PROFILE]) as encoded:
            with tarfile.open(fileobj=encoded, mode='w|', format=tarfile.PAX_FORMAT) as tar:
                for row, path in inputs:
                    info = tarfile.TarInfo(row['path'])
                    info.size, info.mode = row['bytes'], row['mode']
                    info.uid = info.gid = info.mtime = 0
                    info.uname = info.gname = ''
                    with path.open('rb') as source:
                        before = os.fstat(source.fileno())
                        reader = CheckedReader(source)
                        tar.addfile(info, reader)
                        after = os.fstat(source.fileno())
                    require((reader.count, reader.digest.hexdigest()) ==
                            (row['bytes'], row['sha256']), 'Input changed during replay')
                    require((before.st_ino, before.st_size, before.st_mtime_ns, before.st_mode) ==
                            (after.st_ino, after.st_size, after.st_mtime_ns, after.st_mode),
                            'Input metadata changed during replay')
        if output is not None:
            output.flush()
            os.fsync(output.fileno())
        require((sink.count, sink.digest.hexdigest()) ==
                (index['bundle']['bytes'], index['bundle']['sha256']),
                'Deterministic replay does not equal the original rejected encoding')
    finally:
        if output is not None:
            output.close()
    print(json.dumps(dict(format='checkpoint25-rejected-v25-exact-replay-v2',
                         started_utc=started,
                         completed_utc=datetime.now(timezone.utc).isoformat(),
                         files=len(inputs), input_bytes=sum(r['bytes'] for r, p in inputs),
                         input_map_sha256=hashlib.sha256(mapping_bytes).hexdigest(),
                         output_bytes=sink.count, output_sha256=sink.digest.hexdigest(),
                         output_created=args.output is not None,
                         exact_rejected_encoding_reproduced=True,
                         successful_checkpoint_claimed=False), indent=2))


if __name__ == '__main__':
    main()
