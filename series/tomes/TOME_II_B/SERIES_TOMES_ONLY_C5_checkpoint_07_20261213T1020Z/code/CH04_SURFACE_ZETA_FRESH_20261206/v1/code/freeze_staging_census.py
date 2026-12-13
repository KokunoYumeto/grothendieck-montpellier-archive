#!/usr/bin/env python3
"""Freeze a SHA-256 payload census, with explicit self-exclusion."""
import datetime
import hashlib
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
manifest = root / "receipts/staging_census.json"
checksum = root / "receipts/staging_census.sha256"
if manifest.exists() or checksum.exists():
    raise RuntimeError("Refusing to overwrite an existing frozen census")
started = datetime.datetime.now(datetime.timezone.utc).isoformat()
rows = []
for path in sorted(root.rglob("*")):
    if path.is_symlink():
        raise AssertionError("Unexpected symlink: " + str(path))
    if not path.is_file():
        continue
    raw = path.read_bytes()
    stat = path.stat()
    rows.append({
        "path": path.relative_to(root).as_posix(),
        "bytes": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "mtimeUTC": datetime.datetime.fromtimestamp(stat.st_mtime, datetime.timezone.utc).isoformat()
    })
census = {
    "status": "FROZEN_STAGING_ONLY",
    "root": str(root),
    "censusStartedUTC": started,
    "censusCompletedUTC": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "payloadFileCount": len(rows),
    "payloadBytes": sum(row["bytes"] for row in rows),
    "scope": "Every file present before writing this census; the census and its checksum are explicitly self-excluded. No canonical TOME or old artifacts are included or changed.",
    "selfExcludedRelativePaths": ["receipts/staging_census.json", "receipts/staging_census.sha256"],
    "hashAlgorithm": "SHA-256 computed from actual file bytes during this execution",
    "files": rows
}
manifest.write_text(json.dumps(census, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
manifest_hash = hashlib.sha256(manifest.read_bytes()).hexdigest()
checksum.write_text(manifest_hash + "  staging_census.json\n", encoding="ascii")
all_files = sorted(p for p in root.rglob("*") if p.is_file())
result = {
    "status": census["status"],
    "root": str(root),
    "censusStartedUTC": started,
    "censusCompletedUTC": census["censusCompletedUTC"],
    "payloadFileCount": len(rows),
    "payloadBytes": census["payloadBytes"],
    "completeStagingFileCount": len(all_files),
    "completeStagingBytes": sum(p.stat().st_size for p in all_files),
    "censusFile": str(manifest),
    "censusBytes": manifest.stat().st_size,
    "censusSHA256": manifest_hash,
    "checksumFileSHA256": hashlib.sha256(checksum.read_bytes()).hexdigest(),
    "keyFiles": [r for r in rows if r["path"] in [
        "proofs/pre_source_attempt.md",
        "proofs/complete_reproof_225149.md",
        "proofs/independent_hilbert_pg_232007.md",
        "controls/exact_controls_frozen.js",
        "controls/replay_execution_result.json",
        "receipts/memory_content_verification.json",
        "receipts/source_opening_receipts.json"
    ]]
}
print(json.dumps(result, ensure_ascii=False, indent=2))
