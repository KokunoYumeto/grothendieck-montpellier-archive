"""Pin current primary witnesses for the modified-diagonal proof-status check."""
from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen

BASE = Path(__file__).resolve().parents[2]
SOURCES = [
    ("ch03_voisin_universal2024v2.pdf", "https://arxiv.org/pdf/2408.06893v2"),
    ("ch03_voisin_universal_author.pdf", "https://webusers.imj-prg.fr/~claire.voisin/Articlesweb/UniversaI1.pdf"),
    ("ch03_vial_motive2015_author.pdf", "https://www.math.uni-bielefeld.de/~vial/MultCK.pdf"),
    ("ch03_negut_oberdieck_yin2021.pdf", "https://faculty.bicmr.pku.edu.cn/~qizheng/files/MotDec.pdf"),
]


def main() -> None:
    items = []
    for name, url in SOURCES:
        path = BASE / "tmp_sources" / name
        if not path.exists():
            request = Request(url, headers={"User-Agent": "Mathematical-source-verification/1.0"})
            with urlopen(request, timeout=45) as response:
                blob = response.read()
            if not blob.startswith(b"%PDF"):
                raise ValueError(f"Not a primary PDF: {url}")
            part = path.with_suffix(".pdf.part")
            part.write_bytes(blob)
            part.replace(path)
        data = path.read_bytes()
        items.append({"path": str(path), "url": url, "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()})
    receipt = {"recorded_utc": datetime.now(timezone.utc).isoformat(), "supplied_source_search": "rg over source/library and source/latex_sources found no full primary body for arXiv2408.06893, arXiv1406.1073, or Negut--Oberdieck--Yin Motivic decompositions; hence primary author/pinned-arXiv fallback", "sources": items}
    output = BASE / "TOME_II_B" / "records" / "research" / "CH03_HIGHER_DIAGONAL_STATUS_FETCH_RECEIPT.json"
    output.write_text(json.dumps(receipt, indent=2) + "\n")
    print(json.dumps(receipt, indent=2))


if __name__ == "__main__":
    main()
