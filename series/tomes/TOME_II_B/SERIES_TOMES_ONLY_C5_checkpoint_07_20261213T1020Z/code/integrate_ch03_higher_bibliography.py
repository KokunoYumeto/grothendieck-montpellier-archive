"""Integrate the independently checked higher-diagonal primary references."""
from pathlib import Path
from datetime import datetime, timezone
import re, json, hashlib

root = Path(__file__).resolve().parents[1]
p = root / "TOME_references.bib"
old = p.read_text()
source = (root / "records/CH03_HIGHER_DIAGONAL_REFERENCES_PROPOSED.bib").read_text()
seen = set(re.findall(r"(?m)^@\w+\{([^,]+),", old))
starts = list(re.finditer(r"(?m)^@\w+\{([^,]+),", source))
parts, added = [], []
for i, m in enumerate(starts):
    key = m.group(1)
    if key in seen:
        continue
    end = starts[i + 1].start() if i + 1 < len(starts) else len(source)
    entry = source[m.start():end].strip()
    assert "Verified:" in entry, key
    parts.append(entry)
    added.append(key)
new = old.rstrip() + "\n\n" + "\n\n".join(parts) + "\n"
p.write_text(new)
record = {
    "saved_utc": datetime.now(timezone.utc).isoformat(),
    "added": added,
    "old_sha256": hashlib.sha256(old.encode()).hexdigest(),
    "new_sha256": hashlib.sha256(new.encode()).hexdigest(),
    "source": "records/CH03_HIGHER_DIAGONAL_REFERENCES_PROPOSED.bib",
    "root_exposed_review": "Complete section read; no mathematical gap found at the cited scopes. In the Hilbert proof, the ordered incidence degree h! cancels its projector coefficient, giving the marked unit, and multiplicativity kills2h+1 positive-index factors. Voisin2015 section5 and its later author correction are kept separate from the unaffected section3 theorem.",
    "limits": "Known-source integration and exposed deduction review; no independent root reproof of the source Heisenberg/decomposition theorems.",
}
(root / "records/CH03_HIGHER_BIBLIOGRAPHY_INTEGRATION.json").write_text(
    json.dumps(record, indent=2) + "\n"
)
print(json.dumps(record, indent=2))
