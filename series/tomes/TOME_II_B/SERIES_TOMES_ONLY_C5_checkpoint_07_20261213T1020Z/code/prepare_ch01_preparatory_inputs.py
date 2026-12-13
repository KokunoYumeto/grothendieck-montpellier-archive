"""Freeze statement-only metadata for the two earlier Chapter 1 audit builders.

Original papers and inherited proof bodies are deliberately not copied.  The
packet contains only the selected mathematical statement fields and locators
already used by the retained candidate/statement-only tables.
"""

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT.parent


def table(path):
    with path.open() as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


scope = (set(range(20)) | set(range(52, 66)) | {70} | set(range(72, 77)) |
         set(range(78, 107)) | set(range(121, 126)) | set(range(128, 166)) |
         set(range(189, 199)) | set(range(201, 204)))
readpack = json.loads((BASE / "tmp_sources/ch01_statement_readpack.json").read_text())
selected = [row for pos, row in enumerate(readpack) if pos in scope]
for row in selected:
    assert not any("proof" in key.lower() for key in row["math"])
links = json.loads((BASE / "tmp_sources/ch01_idonly_itemlinks.json").read_text())
needed = {int(row["row_id"].split("-")[1]) for row in selected} | {5403, 5510, 7923} | {int(n) for n in links}
index = table(BASE / "source/index/ENTRIES_TOME.tsv")
locators = {row["row_id"]: row for row in table(ROOT / "records/INVENTORY_LOCATORS.tsv")}
packet = {
    "schema": "ch01-preparatory-inputs-v1",
    "selected_statement_records": selected,
    "id_only_links": links,
    "index_entries": {
        str(n): {"eid": index[n - 1]["eid"],
                 "text": index[n - 1]["text"] if n in ({5403, 5510, 7923} | {int(v) for v in links}) else ""}
        for n in sorted(needed)
    },
    "locators": {"IDX-%05d" % n: locators["IDX-%05d" % n] for n in sorted(needed)},
}
out = ROOT / "records/CH01_PREPARATORY_INPUTS.json"
out.write_text(json.dumps(packet, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"path": str(out), "selected_rows": len(needed)}, indent=2))
