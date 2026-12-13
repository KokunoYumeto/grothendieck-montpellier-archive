"""Pin the exact Jannsen/Voisin primary PDFs outside the deliverable."""
from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen

BASE = Path(__file__).resolve().parents[2]
SOURCES = [
    ("ch03_jannsen2006_author.pdf", "https://epub.uni-regensburg.de/556/1/05-2006.pdf"),
    ("ch03_voisin2014_published.pdf", "https://webusers.imj-prg.fr/~claire.voisin/Articlesweb/JDG-97-1-A8-Voisin.pdf"),
]


def main():
    rows = []
    for name, url in SOURCES:
        path = BASE / "tmp_sources" / name
        if not path.exists():
            request = Request(url, headers={"User-Agent": "Mathematical-source-verification/1.0"})
            with urlopen(request, timeout=45) as response:
                blob = response.read()
            if not blob.startswith(b"%PDF"):
                raise ValueError(f"Not a PDF: {url}")
            part = path.with_suffix(".pdf.part")
            part.write_bytes(blob)
            part.replace(path)
        blob = path.read_bytes()
        rows.append({"path": str(path), "url": url, "bytes": len(blob), "sha256": hashlib.sha256(blob).hexdigest()})
    receipt = {"recorded_utc": datetime.now(timezone.utc).isoformat(), "supplied_source_search": "Filename search plus exact-title/content searches over source/library and source/latex_sources found no full primary TeX body for either paper; unrelated Theorem3.9 hits excluded. Primary institutional/author PDFs used.", "sources": rows}
    output = BASE / "TOME_II_B/records/research/CH03_NILPOTENCE_FAMILY_FETCH_RECEIPT.json"
    output.write_text(json.dumps(receipt, indent=2) + "\n")
    print(json.dumps(receipt, indent=2))


if __name__ == "__main__":
    main()
