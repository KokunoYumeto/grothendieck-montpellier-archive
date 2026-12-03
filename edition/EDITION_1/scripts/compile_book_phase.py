#!/usr/bin/env python3
"""Compile an explicit set of prepared standalone masters to settled references."""
import argparse
import concurrent.futures
import csv
import importlib.util
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('edition_builder', root / 'build_edition.py')
builder = importlib.util.module_from_spec(spec)
spec.loader.exec_module(builder)

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('directory', type=Path)
parser.add_argument('--form', action='append', required=True)
parser.add_argument('--jobs', type=int, default=4)
parser.add_argument('--name', required=True)
args = parser.parse_args()
paths = sorted({p for suffix in args.form for p in args.directory.glob('*_' + suffix + '.tex')})
results = []
with concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as pool:
    futures = {pool.submit(builder.compile_tex, path, 2): path for path in paths}
    for future in concurrent.futures.as_completed(futures):
        result = future.result()
        results.append(result)
        print(json.dumps(result, ensure_ascii=False), flush=True)
report = args.directory / 'reports' / ('COMPILE_' + args.name + '.tsv')
builder.write_tsv(report, list(results[0]), sorted(results, key=lambda row: row['book']))
if any(not row['ok'] for row in results):
    raise SystemExit(1)
