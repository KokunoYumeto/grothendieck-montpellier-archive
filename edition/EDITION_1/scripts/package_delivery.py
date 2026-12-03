#!/usr/bin/env python3
"""Package the edition, never unchanged supplied files or earlier ZIPs.

Checkpoint scheduling is owned by the active work session; --checkpoint does
not create a timer or upload by itself.  The archive contains reproducibility
records and an exact file/hash inventory, plus active compilation logs if asked.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
from pathlib import Path
import time
import zipfile


def sha(data):
    return hashlib.sha256(data).hexdigest()


def sha_file(path):
    digest = hashlib.sha256()
    with path.open('rb') as handle:
        for block in iter(lambda: handle.read(8 * 1024 * 1024), b''):
            digest.update(block)
    return digest.hexdigest()


def files(root):
    # Session-owned diagnostic directories may reside on another scratch
    # filesystem behind a symlink. Preserve their original archive paths.
    for directory, _, names in os.walk(root, followlinks=True):
        for name in names:
            yield Path(directory) / name


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--edition", type=Path, default=Path(__file__).resolve().parents[1])
    ap.add_argument("--source", type=Path, required=True)
    ap.add_argument("--output", type=Path, required=True)
    ap.add_argument("--checkpoint", type=int)
    ap.add_argument("--work", type=Path)
    args = ap.parse_args()
    originals = {}
    for path in args.source.rglob("*"):
        if path.is_file():
            originals.setdefault(sha_file(path), []).append(path.relative_to(args.source).as_posix())
    chosen, rejected = [], []
    for path in sorted(files(args.edition)):
        if not path.is_file() or path.suffix in {".zip", ".pyc"} or "__pycache__" in path.parts:
            continue
        relative = path.relative_to(args.edition).as_posix()
        chosen.append((relative, path))
    # Preserve active diagnostic records and scripts as well as compile logs.
    # Prepared corpus copies and extracted supplied research remain excluded;
    # committed changes are already represented by pages_changed and FIXES.
    if args.work:
        for path in sorted(files(args.work)):
            if not path.is_file() or path.suffix not in {".log", ".stdout", ".tsv", ".csv", ".json", ".md", ".py", ".txt"}:
                continue
            if any(x in path.parts for x in {"pages", "research", "tex_install"}):
                continue
            chosen.append(("work_records/" + path.relative_to(args.work).as_posix(), path))
    metadata = {"kind": "checkpoint" if args.checkpoint else "final", "checkpoint_number": args.checkpoint,
                "created_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                "files": [],
                "unchanged_input_files_excluded": rejected,
                "source_zip_required": "ARCHIVE_EDITION_1.zip",
                "contains_earlier_checkpoint_zips": False}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    if args.output.exists():
        raise FileExistsError(f"Refusing to overwrite delivery: {args.output}")
    with zipfile.ZipFile(args.output, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as z:
        # Retain at most one member in memory. A complete visual-review archive
        # can contain gigabytes of PNGs; buffering the entire archive's source
        # bytes is unnecessary and can terminate an otherwise valid checkpoint.
        for name, path in chosen:
            data = path.read_bytes()
            digest = sha(data)
            if digest in originals:
                rejected.append({"path": name, "reason": "unchanged supplied source", "matches": originals[digest]})
                continue
            z.writestr(name, data)
            metadata['files'].append({'path':name,'bytes':len(data),'sha256':digest})
        z.writestr('PACKAGE_MANIFEST.json', (json.dumps(metadata,ensure_ascii=False,indent=2)+'\n').encode())
    with zipfile.ZipFile(args.output) as z:
        bad = z.testzip()
        if bad:
            raise RuntimeError(f"ZIP integrity failure: {bad}")
        for info in z.infolist():
            if info.filename.endswith(".zip"):
                raise RuntimeError("Nested ZIP prohibited")
            if sha(z.read(info)) in originals:
                raise RuntimeError(f"Unchanged input leaked into ZIP: {info.filename}")
    print(json.dumps({"path": str(args.output.resolve()), "files": len(metadata['files'])+1, "bytes": args.output.stat().st_size,
                      "sha256": sha_file(args.output), "unchanged_inputs_rejected": len(rejected)}), flush=True)


if __name__ == "__main__":
    main()
