#!/usr/bin/env python3
"""Bounded opening of the existing original Fulton--Harris book scan.

This program reads primary-source pages only. It never reads a project proof.
PDF, page images, OCR, and the opening manifest stay outside the deliverable.
"""

from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import subprocess

import fitz


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT.parent / "tmp_sources/ch03_fulton_harris.pdf"
CACHE = ROOT.parent / "tmp_sources/ch03_blind_ks_clifford_primary"
EXPECTED = "d49ed4712a5f0372507eab5c501a4db0be44ab9fe205afddb4340a0e65c54bad"
PRINTED_PAGES = list(range(75, 89)) + list(range(294, 313))


def main():
    assert sha256(SOURCE.read_bytes()).hexdigest() == EXPECTED
    assert ROOT not in CACHE.resolve().parents
    CACHE.mkdir(parents=True, exist_ok=True)
    document = fitz.open(SOURCE)
    records = []
    for printed in PRINTED_PAGES:
        # The scan has different offsets in these two bounded ranges.
        # Headers verified visually: printed 77 at index 90, 304 at index 316.
        index = printed + (13 if 75 <= printed <= 88 else 12)
        image = CACHE / f"p{printed}.png"
        text = CACHE / f"p{printed}.txt"
        document[index].get_pixmap(matrix=fitz.Matrix(1.7, 1.7)).save(image)
        result = subprocess.run(["tesseract", str(image), "stdout"],
                                stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                text=True, check=True)
        text.write_text(result.stdout)
        records.append({"printed_page": printed, "pdf_index": index,
                        "image": str(image), "ocr": str(text)})
    record = {
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "source": str(SOURCE), "source_sha256": EXPECTED,
        "bibliography": "Fulton, W., & Harris, J. (1991). Representation Theory: A First Course. Springer.",
        "doi": "https://doi.org/10.1007/978-1-4612-0979-9",
        "prior_provenance_receipt_used_only_for_source_identification":
            str(ROOT / "records/CH03_KS_CLASSICAL_PRIMARY_RECEIPTS.json"),
        "program_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "pages": records,
        "scope": "Primary-source pages only; no project derivation opened",
    }
    manifest = CACHE / "opening_manifest.json"
    manifest.write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps({"manifest": str(manifest),
                      "manifest_sha256": sha256(manifest.read_bytes()).hexdigest(),
                      "printed_pages": PRINTED_PAGES}, indent=2))


if __name__ == "__main__":
    main()
