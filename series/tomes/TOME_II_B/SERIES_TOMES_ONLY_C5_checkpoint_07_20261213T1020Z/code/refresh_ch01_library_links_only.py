#!/usr/bin/env python3
"""Refresh only the two existing Chapter 1 result-library locator rows.

Default is a read-only JSON dry run.  --apply additionally requires the exact
LIBRARY_LINKS.tsv hash from that dry run.  This script does not read or write
inventory, check events, admission state, chapter, master, or report files.
"""
from pathlib import Path
import argparse
import csv
import hashlib
import io
import json
import os
import re
import tempfile


ROOT = Path(__file__).resolve().parents[1]
LABEL = "thm:special-bivariant-equivalence"
EIDS = {
    "E:RESEARCH_SA05:c:bivariant-equivalence",
    "E:VOL_III_A_MOTIVES_papers:thm-chow-bivariant-equivalence",
}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def aux_locator(path):
    data = path.read_bytes()
    matches = re.findall(
        r"\\newlabel\{" + re.escape(LABEL) + r"\}\{\{([^{}]*)\}\{([^{}]*)\}",
        data.decode(),
    )
    if len(matches) != 1:
        raise RuntimeError(f"Expected exactly one {LABEL} in {path.name}")
    return {"file": path.name, "sha256": digest(data),
            "theorem_number": matches[0][0], "page": matches[0][1]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true")
    parser.add_argument("--expected-links-sha256")
    args = parser.parse_args()
    if args.apply and not args.expected_links_sha256:
        parser.error("--apply requires --expected-links-sha256 from a reviewed dry run")

    path = ROOT / "LIBRARY_LINKS.tsv"
    original_bytes = path.read_bytes()
    original_sha = digest(original_bytes)
    if args.expected_links_sha256 and args.expected_links_sha256 != original_sha:
        raise RuntimeError("LIBRARY_LINKS.tsv changed after the reviewed dry run")

    reader = csv.DictReader(io.StringIO(original_bytes.decode()), delimiter="\t")
    columns = reader.fieldnames
    required = {"eid", "library_number", "tome", "label", "theorem_number", "page"}
    if columns is None or not required.issubset(columns):
        raise RuntimeError("Unexpected library-link table schema")
    rows = list(reader)
    old_rows = [dict(r) for r in rows]

    primary = aux_locator(ROOT / "TOME.aux")
    with_his = aux_locator(ROOT / "TOME_WITH_HIS_TEXT.aux")
    seen = set()
    changes = []
    for row in rows:
        if row["eid"] not in EIDS:
            continue
        if row["eid"] in seen:
            raise RuntimeError("Duplicate target library-link row")
        seen.add(row["eid"])
        if (row["library_number"], row["tome"], row["label"]) != (
            "442.109", "TOME_II_B", LABEL
        ):
            raise RuntimeError("A target row has changed identity or stable library number")
        old = {"theorem_number": row["theorem_number"], "page": row["page"]}
        row["theorem_number"] = primary["theorem_number"]
        row["page"] = primary["page"]
        changes.append({"eid": row["eid"], "old": old,
                        "new": {"theorem_number": row["theorem_number"],
                                "page": row["page"]}})
    if seen != EIDS:
        raise RuntimeError("Both pre-existing target rows must be present")
    assert len(rows) == len(old_rows)
    for old, new in zip(old_rows, rows):
        for field in columns:
            if old["eid"] not in EIDS or field not in {"theorem_number", "page"}:
                assert old[field] == new[field]

    buf = io.StringIO(newline="")
    writer = csv.DictWriter(buf, fieldnames=columns, delimiter="\t", lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    proposed_bytes = buf.getvalue().encode()

    if args.apply:
        # Recheck the sole mutation target immediately before atomic replacement.
        if path.read_bytes() != original_bytes:
            raise RuntimeError("Concurrent library-link edit detected; no write performed")
        mode = path.stat().st_mode
        with tempfile.NamedTemporaryFile(
            mode="wb", prefix="LIBRARY_LINKS.refresh_", suffix=".tmp",
            dir=ROOT, delete=False
        ) as handle:
            temporary = Path(handle.name)
            handle.write(proposed_bytes)
        try:
            os.chmod(temporary, mode)
            os.replace(temporary, path)
        finally:
            if temporary.exists():
                temporary.unlink()

    report = {
        "mode": "applied" if args.apply else "dry_run_no_shared_file_changes",
        "only_mutation_target_if_applied": str(path),
        "source_aux": primary,
        "with_his_aux_for_comparison": with_his,
        "with_his_same_number_and_page": (
            primary["theorem_number"] == with_his["theorem_number"]
            and primary["page"] == with_his["page"]
        ),
        "original_links_sha256": original_sha,
        "proposed_links_sha256": digest(proposed_bytes),
        "row_count_unchanged": len(rows),
        "stable_library_number": "442.109",
        "stable_url_unchanged": (
            "https://kokunoyumeto.github.io/results-library/c/0442/2/index.html"
            "#e-research-sa05-c-bivariant-equivalence"
        ),
        "changes": changes,
        "writes_inventory_check_events_admission_state_chapter_master_report": False,
        "script_sha256": digest(Path(__file__).read_bytes()),
    }
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()

