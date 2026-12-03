#!/usr/bin/env python3
"""Verify a completed release ZIP against its internal SHA-256 manifest."""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
import zipfile


BOOKS = (
    "AR37", "AR78", "AR79", "AR81", "AR103", "AR-STACKS",
    "AR-QUILLEN", "AR134-1", "AR161",
)
FORMS = ("FR_lecture", "FR_complet", "EN_reading", "EN_full")
REPORTS = (
    "README.md", "CHANGES_EN.tsv", "TERMS_CHANGED.tsv", "TERMS_ADDED.tsv",
    "REPORT.tsv", "REPORT_EXCEPTIONS.md", "CHECK_EVENTS.tsv",
    "OPEN_DECISIONS.md", "TYPESETTING.md", "SUSPECT_READINGS.tsv",
    "EN_WRITTEN_HERE.tsv", "style.tex", "scripts/build.py",
    "validation/RELEASE_CHECKS.json", "validation/RELEASE_FILE_MANIFEST.tsv",
)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("archive", type=Path)
    args = ap.parse_args()
    issues = []
    manifest_name = "validation/RELEASE_FILE_MANIFEST.tsv"
    required = set(REPORTS)
    for key in BOOKS:
        required.update(f"{key}_{language}_master.tex" for language in ("FR", "EN"))
        required.update(f"{key}_{form}.{ext}" for form in FORMS for ext in ("tex", "pdf"))
    with zipfile.ZipFile(args.archive) as z:
        names = z.namelist()
        unique = set(names)
        if len(names) != len(unique):
            issues.append("Duplicate archive member names")
        issues.extend(f"Missing required member: {name}" for name in sorted(required - unique))
        for name in names:
            parts = Path(name).parts
            if name.startswith("/") or ".." in parts:
                issues.append(f"Unsafe member path: {name}")
            if name.lower().endswith((".zip", ".pyc")) or any(x in {"build", "__pycache__"} for x in parts):
                issues.append(f"Excluded intermediate or nested archive: {name}")
            if parts and parts[0] in {"source", "french", "french_before", "upload"}:
                issues.append(f"Unrequested input-source tree: {name}")
        rows = list(csv.DictReader(io.StringIO(z.read(manifest_name).decode("utf-8")), delimiter="\t"))
        recorded = {row["path"] for row in rows}
        if len(recorded) != len(rows):
            issues.append("Duplicate file-manifest paths")
        if recorded != unique - {manifest_name}:
            issues.append("Manifest membership differs from ZIP membership")
        for row in rows:
            if row["path"] not in unique:
                continue
            h = hashlib.sha256()
            size = 0
            with z.open(row["path"]) as f:
                for data in iter(lambda: f.read(4 * 1024 * 1024), b""):
                    h.update(data)
                    size += len(data)
            if size != int(row["bytes"]) or h.hexdigest() != row["sha256"]:
                issues.append(f"Manifest digest/size mismatch: {row['path']}")
        english = [n for n in names if n.startswith("english_new/") and n.endswith(".tex")]
        if len(english) != 925:
            issues.append(f"Expected 925 English page files, found {len(english)}")
        release = json.loads(z.read("validation/RELEASE_CHECKS.json"))
        if release["status"] != "passed" or release["issues"] or release["editions_checked"] != 36:
            issues.append("Archived release-gate result is not passed for all 36 editions")
    result = {
        "archive": str(args.archive.resolve()), "files": len(names),
        "manifest_entries_verified": len(rows), "English_pages": len(english),
        "editions": 36, "status": "passed" if not issues else "failed", "issues": issues,
    }
    print(json.dumps(result, indent=2))
    raise SystemExit(bool(issues))


if __name__ == "__main__":
    main()
