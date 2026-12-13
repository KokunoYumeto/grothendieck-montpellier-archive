"""Fetch inspected primary PDFs into scratch only and record byte hashes."""
import concurrent.futures
import hashlib
import json
import urllib.request
from pathlib import Path

base = Path(__file__).parent / "source_inspection"
base.mkdir(exist_ok=True)
sources = [
    ("Hatcher_AT.pdf", "https://pi.math.cornell.edu/~hatcher/AT/AT.pdf"),
    ("Groth_AGT_2013.pdf", "https://msp.org/agt/2013/13-1/agt-v13-n1-p10-s.pdf"),
    ("Grothendieck_XIIb_edition.pdf", "https://webusers.imj-prg.fr/~georges.maltsiniotis/groth/ps/Der-ChXIIb-012.pdf"),
]


def get(item):
    name, url = item
    target = base / name
    if not target.exists():
        with urllib.request.urlopen(url, timeout=40) as response:
            target.write_bytes(response.read())
    data = target.read_bytes()
    if not data.startswith(b"%PDF-"):
        raise ValueError(f"Not a PDF: {name}")
    return {"file": name, "url": url, "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest(), "delivery": "source; excluded from deliverables"}


with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
    results = list(pool.map(get, sources))
(base.parent / "primary_source_receipts.json").write_text(json.dumps(results, indent=2) + "\n")
print(json.dumps(results, indent=2))
