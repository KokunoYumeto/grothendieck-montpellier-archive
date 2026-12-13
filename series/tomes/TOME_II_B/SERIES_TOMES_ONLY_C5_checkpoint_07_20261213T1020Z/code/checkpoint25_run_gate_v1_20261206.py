#!/usr/bin/env python3
"""Run one explicitly supplied checkpoint gate and preserve its actual output.

This logger does not confer approval, change a gate, or infer success from a
nonempty output. It preserves a subprocess return code and exact stream bytes.
All outputs must be new paths outside the canonical deliverable tree.
"""
import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys


def utc():
    return datetime.now(timezone.utc).isoformat()


def identity(path):
    value = hashlib.sha256()
    size = 0
    with path.open('rb') as stream:
        while chunk := stream.read(1048576):
            value.update(chunk)
            size += len(chunk)
    return dict(path=str(path), bytes=size, sha256=value.hexdigest())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--runtime', type=Path, required=True)
    parser.add_argument('--name', required=True)
    parser.add_argument('command', nargs=argparse.REMAINDER)
    args = parser.parse_args()
    canonical = Path(__file__).resolve().parents[1]
    runtime = args.runtime.resolve()
    assert runtime.is_dir() and not runtime.is_relative_to(canonical)
    assert re.fullmatch(r'[a-z0-9_]+', args.name)
    command = args.command
    if command and command[0] == '--':
        command = command[1:]
    assert command
    paths = {kind: runtime / (args.name + suffix) for kind, suffix in
             [('stdout', '.stdout'), ('stderr', '.stderr'),
              ('start', '.start.json'), ('execution', '.execution.json')]}
    assert all(not path.exists() for path in paths.values())
    started = utc()
    start = dict(started_utc=started, command=command, cwd=str(Path.cwd()),
                 logger=identity(Path(__file__).resolve()),
                 no_gate_or_approval_inferred=True)
    with paths['start'].open('x') as stream:
        json.dump(start, stream, indent=2)
        stream.write('\n')
        stream.flush()
        os.fsync(stream.fileno())
    environment = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
    with paths['stdout'].open('xb') as stdout, paths['stderr'].open('xb') as stderr:
        result = subprocess.run(command, stdout=stdout, stderr=stderr, env=environment,
                                check=False)
        stdout.flush()
        stderr.flush()
        os.fsync(stdout.fileno())
        os.fsync(stderr.fileno())
    record = dict(start, completed_utc=utc(), returncode=result.returncode,
                  stdout=identity(paths['stdout']), stderr=identity(paths['stderr']))
    with paths['execution'].open('x') as stream:
        json.dump(record, stream, indent=2)
        stream.write('\n')
        stream.flush()
        os.fsync(stream.fileno())
    print(json.dumps(record, indent=2), flush=True)
    raise SystemExit(result.returncode)


if __name__ == '__main__':
    main()
