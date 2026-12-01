"""Regenerate the comparison from the returned page files, blind TSV and collation."""
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PACKET = "K116-01"
def sha(value):
    return hashlib.sha256(value.encode("utf-8")).hexdigest()

def cell(value):
    return str(value).replace("|", "\\|").replace("\n", " ")

def compare():
    collation = json.loads((ROOT / f"{PACKET}_collation.json").read_text(encoding="utf-8"))
    with (ROOT / f"{PACKET}_blind.tsv").open(encoding="utf-8", newline="") as f:
        blind = list(csv.DictReader(f, delimiter="\t"))
    positions = [(row["scan"], row["place"]) for row in blind]
    assert len(positions) == len(set(positions))
    seen = []
    lines = ["# Blind comparison for K116-01", "",
        "The blind column records the visual reading made before reopening each page. "
        "The comparator verifies the returned page, reconstructs the original first pass from the recorded changes, "
        "checks its SHA-256, and verifies the quoted source at its recorded character offset. "
        "French typography, Unicode mathematical names and equivalent LaTeX spellings are compared by reading. "
        "A change in alternatives or certainty counts as a difference.", ""]
    totals = []
    differences = 0
    for scan, data in collation.items():
        text = (ROOT / "pages" / data["file"]).read_text(encoding="utf-8")
        assert sha(text) == data["current_sha256"], data["file"]
        for start, stop, previous in reversed(data["inverse_edits"]):
            text = text[:start] + previous + text[stop:]
        assert sha(text) == data["first_sha256"], (scan, "first pass")
        entries = data["entries"]
        rows = [row for row in blind if row["scan"] == scan]
        assert len(entries) == len(rows)
        diff_rows = []
        for entry, row in zip(entries, rows):
            place = entry["place"]
            seen.append((scan, place))
            assert place == row["place"] and entry["blind_reading"] == row["what_the_crop_shows"]
            assert text.startswith(entry["anchor"], entry["offset"]), (scan, place)
            if entry["different"]:
                diff_rows.append([place, entry["first_reading"], row["what_the_crop_shows"], entry["settlement"]])
        differences += len(diff_rows)
        totals.append(f"| {scan} | {len(entries)} | {len(diff_rows)} |")
        if diff_rows:
            lines.extend([f"## Scan {scan}", "", "| Place | First pass | Blind reading | Settlement from the scan |","|---|---|---|---|"])
            lines.extend("| " + " | ".join(map(cell, r)) + " |" for r in diff_rows)
            lines.append("")
    assert seen == positions
    lines.extend(["## Totals", "", "| Scan | Compared places | Differences |", "|---|---:|---:|",
                  *totals, f"| **Total** | **{len(blind)}** | **{differences}** |", "",
                  "The separate unusual-words list on scan 7 included “équivalences cohomologiques”. "
                  "The sheet reads “équivalences faibles”, as in the first pass. This list entry is outside the blind TSV counts."])
    (ROOT / f"{PACKET}_blind_compare.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print(f"Verified {len(blind)} blind places, {differences} differences, {len(collation)} source pages.")

if __name__ == "__main__":
    compare()
