"""Merge exact older-route references, preserving the previous merge receipt."""
from pathlib import Path
import re, json, hashlib
from datetime import datetime, timezone

root = Path(__file__).resolve().parents[1]
path = root / "TOME_references.bib"
old = path.read_text()
seen = set(re.findall(r"(?m)^@\w+\{([^,]+),", old))
parts = []
added = []
for relative in (
    "records/CH03_EARLIER_REFERENCES_PROPOSED.bib",
    "records/CH03_PARITY_MIXED_REFERENCES_PROPOSED.bib",
):
    source = (root / relative).read_text()
    starts = list(re.finditer(r"(?m)^@\w+\{([^,]+),", source))
    for i, match in enumerate(starts):
        key = match.group(1)
        if key in seen:
            continue
        end = starts[i + 1].start() if i + 1 < len(starts) else len(source)
        entry = "\n".join(
            line for line in source[match.start():end].splitlines()
            if not line.startswith("%")
        ).strip()
        assert "Verified:" in entry, key
        parts.append(entry)
        added.append({"key": key, "source": relative})
        seen.add(key)
new = old.rstrip() + "\n\n" + "\n\n".join(parts) + "\n"
new = new.replace(
    "Theorem 6.2.5 and Corollary 6.2.6, pp. 70--71;",
    "Theorem 5.1.4 and its full proof, pp. 52--53; "
    "Theorem 6.2.5 and Corollary 6.2.6, pp. 70--71;",
)
new = new.replace(
    "translation/tensor exchange (3.1), p. 158. Exact statements",
    "translation/tensor exchange (3.1), p. 158; "
    "formula (3.7) and local argument, p. 160. Exact statements",
)
path.write_text(new)
record = {
    "saved_utc": datetime.now(timezone.utc).isoformat(),
    "added": added,
    "old_sha256": hashlib.sha256(old.encode()).hexdigest(),
    "new_sha256": hashlib.sha256(new.encode()).hexdigest(),
    "existing_notes_extended": [
        "O'Sullivan Theorem5.1.4 pp52--53",
        "Mukai formula3.7 p160",
    ],
    "scope": "Opened bibliographic inputs only; no master inventory promotion.",
}
(root / "records/CH03_EARLIER_BIBLIOGRAPHY_INTEGRATION.json").write_text(
    json.dumps(record, indent=2) + "\n"
)
print(json.dumps(record, indent=2))
