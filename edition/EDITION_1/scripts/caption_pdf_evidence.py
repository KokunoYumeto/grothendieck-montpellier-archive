#!/usr/bin/env python3
"""Preserve exactly four diagnostic caption fixtures as lossless base64.

These fixtures are evidence, not publication PDFs. Their original byte streams
remain recoverable outside the publication tree, and checkpoint retention
independently compares decoded bytes with each original ZIP member.
"""
from pathlib import Path
import argparse
import base64
from datetime import datetime, timezone
import hashlib
import json
import os

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = "reports/caption_keep/PDF_EVIDENCE.json"
ALLOWED_ORIGINAL_PATHS = frozenset(
    f"reports/caption_keep/{name}/test.pdf"
    for name in ("before_reading", "after_reading", "before_full", "after_full")
)
FORMAT = "diagnostic-caption-pdf-base64/v1"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def write_new_or_same(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        if path.read_bytes() != data:
            raise ValueError("Refusing to replace different evidence: " + str(path))
        return
    temporary = path.with_name(path.name + ".new")
    with temporary.open("xb") as handle:
        handle.write(data)
    os.replace(temporary, path)


def outside_directory(directory, edition):
    directory = directory.resolve()
    if directory == edition.resolve() or edition.resolve() in directory.parents:
        raise ValueError("Decoded diagnostic PDFs must be outside the publication tree")
    directory.mkdir(parents=True, exist_ok=True)
    return directory


def target_path(directory, relative):
    target = directory / relative
    resolved = target.resolve()
    if directory.resolve() not in resolved.parents:
        raise ValueError("Evidence output would escape its selected directory")
    return target


def read_verified(edition, require_no_originals=True):
    edition = Path(edition)
    manifest = json.loads((edition / MANIFEST).read_text(encoding="utf-8"))
    if manifest.get("format") != FORMAT:
        raise ValueError("Unrecognized diagnostic evidence format")
    records = manifest.get("files", [])
    if (len(records) != 4 or
            {r.get("original_path") for r in records} != ALLOWED_ORIGINAL_PATHS):
        raise ValueError("Encoded retention is restricted to the exact four caption fixtures")
    decoded = {}
    for row in records:
        original = row["original_path"]
        expected_encoded = original + ".b64"
        if row.get("encoded_path") != expected_encoded:
            raise ValueError("Unexpected encoded evidence path: " + original)
        encoded = (edition / expected_encoded).read_bytes()
        if len(encoded) != row["encoded_bytes"] or digest(encoded) != row["encoded_sha256"]:
            raise ValueError("Encoded evidence hash/size mismatch: " + original)
        if not encoded.endswith(b"\n") or b"\n" in encoded[:-1] or b"\r" in encoded:
            raise ValueError("Expected one canonical base64 line: " + original)
        try:
            data = base64.b64decode(encoded[:-1], validate=True)
        except (ValueError, base64.binascii.Error) as exc:
            raise ValueError("Invalid base64 evidence: " + original) from exc
        if base64.b64encode(data) + b"\n" != encoded:
            raise ValueError("Noncanonical base64 evidence: " + original)
        if (len(data) != row["original_bytes"] or digest(data) != row["original_sha256"]
                or not data.startswith(b"%PDF-")):
            raise ValueError("Decoded PDF hash, size or signature mismatch: " + original)
        original_path = edition / original
        if original_path.exists():
            if require_no_originals:
                raise ValueError("Diagnostic PDF remains in publication tree: " + original)
            if original_path.read_bytes() != data:
                raise ValueError("Original and encoded fixture differ: " + original)
        decoded[original] = data
    return manifest, decoded


def verify(edition, require_no_originals=True):
    manifest, _ = read_verified(edition, require_no_originals)
    return manifest["files"]


def encode(edition, preserve_dir):
    edition = Path(edition)
    preserve_dir = outside_directory(Path(preserve_dir), edition)
    manifest_path = edition / MANIFEST
    if manifest_path.exists():
        manifest, data_by_path = read_verified(edition, require_no_originals=False)
    else:
        records, data_by_path = [], {}
        for original in sorted(ALLOWED_ORIGINAL_PATHS):
            data = (edition / original).read_bytes()
            if not data.startswith(b"%PDF-"):
                raise ValueError("Fixture is not a PDF: " + original)
            data_by_path[original] = data
            encoded = base64.b64encode(data) + b"\n"
            write_new_or_same(target_path(preserve_dir, original), data)
            write_new_or_same(edition / (original + ".b64"), encoded)
            records.append({
                "original_path": original,
                "original_bytes": len(data),
                "original_sha256": digest(data),
                "encoded_path": original + ".b64",
                "encoded_bytes": len(encoded),
                "encoded_sha256": digest(encoded),
                "encoding": "RFC4648 base64; one ASCII line and final LF",
                "role": "diagnostic caption fixture, not a publication PDF"
            })
        manifest = {
            "format": FORMAT,
            "created_utc": datetime.now(timezone.utc).isoformat(),
            "purpose": "Retain the exact four diagnostic PDF byte streams without delivering nonpublication PDFs. No existing checkpoint ZIP or publication PDF is changed.",
            "decision": "OPEN_DECISIONS.md, OD-050",
            "decode_command": "python3 scripts/caption_pdf_evidence.py decode --edition . --output-dir ../restored_caption_fixtures",
            "files": records
        }
        write_new_or_same(manifest_path, (json.dumps(manifest, indent=2) + "\n").encode())
        read_verified(edition, require_no_originals=False)
    # Verify all backup copies before removing any of the four package copies.
    for original, data in data_by_path.items():
        backup = target_path(preserve_dir, original)
        write_new_or_same(backup, data)
        if backup.read_bytes() != data:
            raise ValueError("Working preservation copy differs: " + original)
    for original, data in data_by_path.items():
        path = edition / original
        if path.exists():
            if path.read_bytes() != data:
                raise ValueError("Fixture changed during encoding: " + original)
            path.unlink()
    return verify(edition)


def decode(edition, output_dir):
    edition = Path(edition)
    output_dir = outside_directory(Path(output_dir), edition)
    _, data_by_path = read_verified(edition)
    results = []
    for original, data in sorted(data_by_path.items()):
        output = target_path(output_dir, original)
        write_new_or_same(output, data)
        if output.read_bytes() != data:
            raise ValueError("Decoded output differs: " + original)
        results.append({"original_path": original, "output": str(output),
                        "bytes": len(data), "sha256": digest(data)})
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["encode", "verify", "decode"])
    parser.add_argument("--edition", type=Path, default=ROOT)
    parser.add_argument("--preserve-dir", type=Path)
    parser.add_argument("--output-dir", type=Path)
    args = parser.parse_args()
    if args.command == "encode":
        if args.preserve_dir is None:
            parser.error("encode requires --preserve-dir outside the publication tree")
        records = encode(args.edition, args.preserve_dir)
    elif args.command == "decode":
        if args.output_dir is None:
            parser.error("decode requires --output-dir outside the publication tree")
        records = decode(args.edition, args.output_dir)
    else:
        records = verify(args.edition)
    print(json.dumps({"pass": True, "command": args.command,
                      "fixture_count": len(records), "files": records}, indent=2))


if __name__ == "__main__":
    main()
