"""Pin primary pagination witnesses outside the returned TOME tree.

The supplied primary TeX remains the mathematical reading source.  These
PDFs provide published numbering/pagination and bibliographic verification.
No downloaded original is copied into the deliverable.
"""
from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen

BASE = Path(__file__).resolve().parents[2]
OUT = BASE / "tmp_sources"
SOURCES = [
    ("ch03_ogrady2014_published.pdf", "https://ems.press/content/serial-article-files/39800"),
    ("ch03_moonen_yin2013v1.pdf", "https://arxiv.org/pdf/1311.1185v1"),
    ("ch03_moonen_yin2014v1.pdf", "https://arxiv.org/pdf/1405.1646v1"),
    ("ch03_voisin2015_published.pdf", "https://webusers.imj-prg.fr/~claire.voisin/Articlesweb/smalldiagpublie.pdf"),
    ("ch03_stacks_0BD0.html", "https://stacks.math.columbia.edu/tag/0BD0"),
    ("ch03_stacks_0BD4.html", "https://stacks.math.columbia.edu/tag/0BD4"),
]


def main() -> None:
    OUT.mkdir(exist_ok=True)
    fetched = []
    for name, url in SOURCES:
        path = OUT / name
        if not path.exists():
            req = Request(url, headers={"User-Agent": "Mathematical-source-verification/1.0"})
            with urlopen(req, timeout=45) as response:
                blob = response.read()
            if name.endswith(".pdf") and not blob.startswith(b"%PDF"):
                raise ValueError(f"Not a PDF: {url}")
            temp = path.with_suffix(path.suffix + ".part")
            temp.write_bytes(blob)
            temp.replace(path)
        blob = path.read_bytes()
        fetched.append({"path": str(path), "url": url, "sha256": hashlib.sha256(blob).hexdigest(), "bytes": len(blob)})
    record = {"recorded_utc": datetime.now(timezone.utc).isoformat(), "purpose": "Primary pagination and norm-ampleness witnesses; source TeX takes precedence for mathematical reading", "sources": fetched}
    target = BASE / "TOME_II_B" / "records" / "research" / "CH03_HIGHER_DIAGONAL_FETCH_RECEIPT.json"
    target.write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps(record, indent=2))


if __name__ == "__main__":
    main()
