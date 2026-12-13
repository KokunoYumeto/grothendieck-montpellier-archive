"""Merge primary references opened for the geometric and boundary checks."""
from pathlib import Path
from datetime import datetime, timezone
import re, json, hashlib, shutil

root = Path(__file__).resolve().parents[1]
p = root / "TOME_references.bib"
old = p.read_text()
seen = set(re.findall(r"(?m)^@\w+\{([^,]+),", old))
parts = []
added = []
for relative in (
    "records/CH03_ROOT_EXTRA_REFERENCES.bib",
    "records/CH03_QUOTIENT_PROJECTIVITY_REFERENCES_PROPOSED.bib",
):
    source = (root / relative).read_text()
    starts = list(re.finditer(r"(?m)^@\w+\{([^,]+),", source))
    for i, match in enumerate(starts):
        key = match.group(1)
        if key in seen:
            continue
        end = starts[i + 1].start() if i + 1 < len(starts) else len(source)
        entry = source[match.start():end].strip()
        entry = entry.replace(
            " The downloaded primary HTML is pinned outside the returned manuscript archive; "
            "receipt CH03\\_HIGHER\\_DIAGONAL\\_FETCH\\_RECEIPT.json.", ""
        )
        assert "Verified:" in entry, key
        parts.append(entry)
        added.append({"key": key, "source": relative})
        seen.add(key)
new = old.rstrip() + "\n\n" + "\n\n".join(parts) + "\n"
new = new.replace(
    "typed pairing conventions checked}",
    "typed pairing conventions checked. Additionally opened in the version-two PDF: "
    "I, Corollary 1.2, p. 9; I, Theorems 8.4--8.5, pp. 35--36 and section 9, p. 41; "
    "III, Lemmas 6.8--6.9 and Summary 6.11, pp. 106--108}",
)
p.write_text(new)
record = {
    "saved_utc": datetime.now(timezone.utc).isoformat(),
    "added": added,
    "old_sha256": hashlib.sha256(old.encode()).hexdigest(),
    "new_sha256": hashlib.sha256(new.encode()).hexdigest(),
    "previous_receipts_preserved": True,
    "scope": "Bibliographic integration only.",
}
(root / "records/CH03_ROOT_EXTRA_BIBLIOGRAPHY_INTEGRATION.json").write_text(
    json.dumps(record, indent=2) + "\n"
)
logs = root / "logs/ch03_first_integration"
logs.mkdir(exist_ok=True)
for name in ("TOME", "TOME_WITH_HIS_TEXT"):
    for ext in (".log",):
        source = root / (name + ext)
        if source.exists():
            shutil.copy2(source, logs / (name + "_graph_alignment_failure" + ext))
print(json.dumps(record, indent=2))
