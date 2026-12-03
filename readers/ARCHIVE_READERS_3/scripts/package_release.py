#!/usr/bin/env python3
"""Package the current deliverables without sources, caches, or nested archives."""
import argparse
import csv
import datetime as dt
import hashlib
import json
from pathlib import Path
import time
import zipfile

ROOT = Path(__file__).resolve().parents[1]


def included(path):
    rel = path.relative_to(ROOT)
    if not path.is_file() or any(p in {"build", "__pycache__"} for p in rel.parts):
        return False
    if path.suffix.lower() in {".zip", ".pyc"} or path.name.startswith("probe_formula"):
        return False
    if len(rel.parts) == 1 and (path.suffix in {".aux", ".out", ".toc", ".log", ".fls", ".fdb_latexmk"}
                                or path.name.endswith((".ar-links.tsv", ".ar-scans.tsv"))):
        return False
    return True


def sha(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for data in iter(lambda: f.read(4 * 1024 * 1024), b""):
            h.update(data)
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--checkpoint", type=int)
    ap.add_argument("--final", action="store_true")
    args = ap.parse_args()
    if bool(args.checkpoint) == args.final:
        ap.error("choose --checkpoint N or --final")
    now = dt.datetime.now(dt.timezone.utc).isoformat()
    if args.final:
        checks = json.loads((ROOT / "validation/RELEASE_CHECKS.json").read_text())
        if checks.get("issues") or checks.get("status") != "passed" or checks.get("editions_checked") != 36:
            raise SystemExit("Release checks are not complete; refusing final archive")
        filename = "ARCHIVE_READERS_3_FINAL.zip"
        status = {"created_utc": now, "status": "Final release; all declared release gates passed.",
                  "source_pages": 925, "final_delivery_pending": False}
    else:
        filename = f"ARCHIVE_READERS_3_checkpoint_{args.checkpoint:02d}.zip"
        status = {"checkpoint": args.checkpoint, "created_utc": now,
                  "status": "Work in progress; semantic review and translations complete, final layout verification and release assembly ongoing.",
                  "source_pages": 925, "final_delivery_pending": True}
    archive = ROOT.parent / filename
    if archive.exists():
        raise SystemExit(f"Refusing to overwrite {archive}")
    (ROOT / "validation/CHECKPOINT_STATUS.json").write_text(json.dumps(status, indent=2) + "\n")
    manifest = ROOT / "validation/RELEASE_FILE_MANIFEST.tsv"
    if args.final:
        files = sorted(p for p in ROOT.rglob("*") if included(p) and p != manifest)
        with manifest.open("w", newline="") as f:
            w = csv.writer(f, delimiter="\t", lineterminator="\n")
            w.writerow(["path", "bytes", "sha256"])
            w.writerows((p.relative_to(ROOT).as_posix(), p.stat().st_size, sha(p)) for p in files)
    files = sorted(p for p in ROOT.rglob("*") if included(p))
    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as z:
        for p in files:
            z.write(p, p.relative_to(ROOT).as_posix())
    with zipfile.ZipFile(archive) as z:
        bad = z.testzip()
        if bad:
            raise SystemExit(f"ZIP CRC failed: {bad}")
        if len(z.namelist()) != len(set(z.namelist())):
            raise SystemExit("Duplicate archive paths")
    metadata = {"path": str(archive), "bytes": archive.stat().st_size,
                "sha256": sha(archive), "files": len(files)}
    meta_name = "final_archive_metadata.json" if args.final else f"checkpoint_{args.checkpoint:02d}_metadata.json"
    (ROOT.parent / meta_name).write_text(json.dumps(metadata, indent=2) + "\n")
    if not args.final:
        state_path = ROOT.parent / "run_state.json"
        state = json.loads(state_path.read_text())
        state.update(last_checkpoint_epoch=time.time(), checkpoint=args.checkpoint)
        state_path.write_text(json.dumps(state, indent=2) + "\n")
    print(json.dumps(metadata, indent=2))


if __name__ == "__main__":
    main()
