"""Freeze this worker's source-checked S7 comparison without overwriting history."""
from __future__ import annotations

import datetime
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RECORDS = ROOT / "records" / "derivations"

PREDECESSORS = {
    "CH04_S7_axes_clean_attempt01_2026-12-05.md": "3be297ff0fb7d799c04e41219691d9e0348a5d05ca57be2e2164673c9b2f0c89",
    "CH04_S7_axes_clean_attempt02_2026-12-06.md": "e6cda7247b0d658cc212b96254407f2a30d18c69d8316907125ab32c2478b60b",
    "CH04_S7_axes_clean_attempt03_2026-12-06.md": "a09719bd18f45176ce2111fd4045acc0c92841421159e51af43a5f155d69d080",
    "CH04_S7_axes_clean_provenance03_2026-12-06.md": "85b7fb6b5884f8d78c80acda34f4d6903459118651459d9602444df032fb1b3c",
    "CH04_S7_axes_clean_audit_addendum04_2026-12-06.md": "8162d6038b764e77b288824d4fca423ab0e775d3836851536d84ddfad738dd11",
    "CH04_S7_axes_inherited_comparison_preprimary05_2026-12-06.md": "231b0a9e040f9977c7086e111cfb717381f065e8db8229e1e6bf31117fe581e4",
}

NEW_FILES = [
    RECORDS / "CH04_S7_axes_inherited_comparison_sourcechecked06_2026-12-06.md",
    RECORDS / "CH04_S7_axes_clean_exposure06_2026-12-06.json",
    RECORDS / "CH04_S7_axes_clean_primary_fetch06_2026-12-06.json",
    ROOT / "code" / "ch04_axes_clean_fetch_comparison_sources.py",
    Path(__file__).resolve(),
]

SUPPLIED = [
    "EGA_FR/source/ega4/ega4-8-fr.tex",
    "EGA_FR/source/ega4/ega4-17-fr.tex",
    "EGA_FR/source/ega4/ega4-18-fr.tex",
    "EGA_FR/source/ega3/ega3-7-fr.tex",
    "SGA4_FR/current/16/16.tex",
    "SGA4_FR/current/fichiers-configuration-latex/numerotation.tex",
    "SGA7_FR/current/expose_XV_body.tex",
]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    for name, expected in PREDECESSORS.items():
        actual = sha256(RECORDS / name)
        if actual != expected:
            raise SystemExit(f"Predecessor hash mismatch: {name}")
    stamp = datetime.datetime.now(datetime.timezone.utc).isoformat()
    rows = [
        {"path": str(p), "bytes": p.stat().st_size, "sha256": sha256(p)}
        for p in NEW_FILES
    ]
    supplied_root = ROOT.parent / "source" / "latex_sources"
    sources = [
        {"path": str(supplied_root / p), "sha256": sha256(supplied_root / p)}
        for p in SUPPLIED
    ]
    receipt = RECORDS / "CH04_S7_axes_clean_comparison06_FREEZE_2026-12-06.json"
    if receipt.exists():
        raise SystemExit("Refusing to overwrite an existing freeze receipt")
    sidecar = NEW_FILES[0].with_suffix(NEW_FILES[0].suffix + ".freeze.txt")
    if sidecar.exists():
        raise SystemExit("Refusing to overwrite an existing derivation freeze")
    manifest = {
        "utc": stamp,
        "identity": "GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed; TOME_II_B; same-model work; no human verification; subject to root review",
        "status": "source-checked comparison frozen; no S7 production",
        "files": rows,
        "preserved_predecessors_verified": PREDECESSORS,
        "supplied_latex_sources": sources,
        "raw_pdf_hash_receipt": str(NEW_FILES[2]),
    }
    with receipt.open("x", encoding="utf-8") as stream:
        json.dump(manifest, stream, indent=2)
        stream.write("\n")
    with sidecar.open("x", encoding="utf-8") as stream:
        stream.write(f"UTC {stamp}\nSHA256 {rows[0]['sha256']}\n")
    receipt_sidecar = receipt.with_suffix(receipt.suffix + ".freeze.txt")
    with receipt_sidecar.open("x", encoding="utf-8") as stream:
        stream.write(f"UTC {stamp}\nSHA256 {sha256(receipt)}\n")
    print(json.dumps({"utc": stamp, "files": rows, "receipt": str(receipt), "receipt_sha256": sha256(receipt)}, indent=2))


if __name__ == "__main__":
    main()
