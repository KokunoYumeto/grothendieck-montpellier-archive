"""Freeze the documentary inputs to the 138-row exposed placement review.

Run once in the original workspace with the supplied source tree present.
The resulting derived packet is sufficient to rerun build_ch01_final_placements.py
without shipping original source files or allowing later inventory admissions to
change this review's baseline.  This program never edits the master inventory.
"""

import ast
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT.parent
OUT = ROOT / "records/CH01_PLACEMENT_INPUTS.json"
EXPECTED_ADMIT_SHA = "02815c1299ba2f520cdb230d1e48e1ef106de871bd6f3cc06e8b7d6a7d718ebc"
EXPECTED_CANDIDATE_SHA = "c041afd6947369b0696ae337484240871279c90502837c3b983ef58b0a93db4f"
BASELINE = {
    "IDX-" + n for n in """
    00001 00002 00004 00462 00463 00464 00467 00468 00469 00470 00471
    00542 00543 00544 00545 00547 00548 00549 02184 02190 02191 02341
    02343 02344 02644 02645 02647 02648 02656 02657 02658 02660 02666
    02668 02670 02706 02708 02914 02915 02917 02919 02920 02921 02923
    02924 02925 02926 02930 03053 03308 03309 03310 05510 07923
    """.split()
}
EXACT_ID_ROWS = {
    "IDX-" + n for n in "02846 03296 03313 03314 03401 03402 03403 03405 03406 03407".split()
}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def table(path):
    with path.open() as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def main():
    admission_path = ROOT / "code/admit_ch01.py"
    candidate_path = ROOT / "records/CH01_INDEX_PLACEMENT_CANDIDATES.tsv"
    master_path = ROOT / "INVENTORY.tsv"
    abstract_path = ROOT / "records/ABSTRACT_KERNEL_INDEX_MAPPING.tsv"
    volume_path = BASE / "source/volumes/VOL_III_A_MOTIVES/INVENTORY.tsv"
    source_index_path = BASE / "source/index/ENTRIES_TOME.tsv"
    assert sha(admission_path) == EXPECTED_ADMIT_SHA, "Baseline admission script changed; do not silently refresh the historical packet."
    assert sha(candidate_path) == EXPECTED_CANDIDATE_SHA
    rows = table(candidate_path)
    assert len(rows) == len({row["row_id"] for row in rows}) == 138
    parsed = ast.parse(admission_path.read_text())
    groups = next(
        ast.literal_eval(node.value)
        for node in parsed.body
        if isinstance(node, ast.Assign)
        and any(isinstance(target, ast.Name) and target.id == "GROUPS" for target in node.targets)
    )
    admitted = {"IDX-" + n: group for group in groups for n in group[1].split()}
    assert set(admitted) == BASELINE and len(BASELINE) == 54
    master = {row["row_id"]: row for row in table(master_path)}
    volume = {row["item"]: (line, row) for line, row in enumerate(table(volume_path), 2)}
    leads = {}
    for row in rows:
        if row["row_id"] in EXACT_ID_ROWS:
            line, witness = volume[row["eid"]]
            leads[row["eid"]] = {"line": line, "statement_or_lead": witness["statement_or_lead"]}
    packet = {
        "schema": "ch01-placement-inputs-v1",
        "purpose": "Frozen derivative inputs for an exposed row-by-row review, not new mathematical admissions.",
        "date": "2026-12-05",
        "source_hashes": {
            "code/admit_ch01.py": sha(admission_path),
            "records/CH01_INDEX_PLACEMENT_CANDIDATES.tsv": sha(candidate_path),
            "INVENTORY.tsv": sha(master_path),
            "records/ABSTRACT_KERNEL_INDEX_MAPPING.tsv": sha(abstract_path),
            "source/index/ENTRIES_TOME.tsv": sha(source_index_path),
            "source/volumes/VOL_III_A_MOTIVES/INVENTORY.tsv": sha(volume_path),
        },
        "baseline_admissions": admitted,
        "inventory_snapshot": {
            row["row_id"]: {key: master[row["row_id"]][key] for key in ("printed_label", "status")}
            for row in rows
        },
        "abstract_mapping_row_ids": [row["row_id"] for row in table(abstract_path)],
        "exact_id_editorial_leads": leads,
    }
    OUT.write_text(json.dumps(packet, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"path": str(OUT), "rows": len(rows), "baseline_admissions": len(admitted), "sha256": sha(OUT)}, indent=2))


if __name__ == "__main__":
    main()
