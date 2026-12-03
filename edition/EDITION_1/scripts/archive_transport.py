#!/usr/bin/env python3
"""Losslessly split/reassemble one ZIP for a size-bounded durable file transfer.

The pieces are byte ranges of the original ZIP, not additional archives. No
archive member, compressed byte, path, or timestamp is changed. The manifest
checks each piece and the reconstructed original before reporting success.
"""
import argparse
import hashlib
import json
from pathlib import Path


def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda: f.read(8 * 1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest='operation', required=True)
    s = sub.add_parser('split')
    s.add_argument('archive', type=Path)
    s.add_argument('--directory', type=Path, required=True)
    s.add_argument('--manifest', type=Path, required=True)
    s.add_argument('--piece-bytes', type=int, default=400 * 1024 * 1024)
    j = sub.add_parser('join')
    j.add_argument('manifest', type=Path)
    j.add_argument('--directory', type=Path, required=True)
    j.add_argument('--output', type=Path, required=True)
    a = p.parse_args()
    if a.operation == 'split':
        if not 0 < a.piece_bytes <= 512 * 1024 * 1024:
            raise ValueError('Each transfer piece must fit the file-service limit')
        a.directory.mkdir(parents=True, exist_ok=True)
        result = {'archive': a.archive.name, 'bytes': a.archive.stat().st_size,
                  'sha256': digest(a.archive), 'encoding': 'ordered raw byte ranges',
                  'parts': []}
        with a.archive.open('rb') as src:
            n = 1
            while src.tell() < result['bytes']:
                part = a.directory / (a.archive.name + f'.part{n:03d}')
                part_hash = hashlib.sha256()
                part_bytes = 0
                with part.open('xb') as dst:
                    while part_bytes < a.piece_bytes:
                        data = src.read(min(8*1024*1024, a.piece_bytes-part_bytes))
                        if not data:
                            break
                        dst.write(data);part_hash.update(data);part_bytes += len(data)
                result['parts'].append({'name': part.name, 'bytes': part_bytes,
                                        'sha256': part_hash.hexdigest()})
                n += 1
        a.manifest.parent.mkdir(parents=True, exist_ok=True)
        a.manifest.write_text(json.dumps(result, indent=2) + '\n')
        print(json.dumps(result))
    else:
        manifest = json.loads(a.manifest.read_text())
        h = hashlib.sha256()
        total = 0
        with a.output.open('xb') as dst:
            for item in manifest['parts']:
                path = a.directory / item['name']
                if path.stat().st_size != item['bytes'] or digest(path) != item['sha256']:
                    raise ValueError('Incorrect transfer piece: ' + item['name'])
                with path.open('rb') as src:
                    for data in iter(lambda: src.read(8 * 1024 * 1024), b''):
                        h.update(data)
                        total += len(data)
                        dst.write(data)
        if total != manifest['bytes'] or h.hexdigest() != manifest['sha256']:
            raise ValueError('Reassembled ZIP failed its whole-file identity check')
        print(json.dumps({'pass': True, 'path': str(a.output), 'bytes': total,
                          'sha256': h.hexdigest()}))


if __name__ == '__main__':
    main()
