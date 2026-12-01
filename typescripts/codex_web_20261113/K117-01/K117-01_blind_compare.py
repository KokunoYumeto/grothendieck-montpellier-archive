"""Compare the pre-opening crop readings with the recorded first-pass readings.

Run next to the pages/ directory. Each row also carries a literal TeX excerpt
from the settled page. Where a subsequent witness decision touches that
excerpt, the extra column preserves both stages of comparison.
"""
from pathlib import Path
import csv
import re
import unicodedata

ROOT = Path(__file__).resolve().parent
PACKET = "K117-01"

def normalized(text):
    return " ".join(unicodedata.normalize("NFC", text).split())

def cell(text):
    return text.replace("\\", "\\\\").replace("|", "\\|").replace("\n", " ")

def compare():
    with (ROOT / f"{PACKET}_blind.tsv").open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream, delimiter="\t"))
    pages = {}
    differences = []
    missing = []
    for row in rows:
        scan = int(row["scan"])
        if scan not in pages:
            pages[scan] = normalized((ROOT / "pages" / f"{PACKET}_117_scan{scan:03}.tex").read_text(encoding="utf-8"))
        if not row["first page reading"] or not row["settled reading"]:
            raise ValueError(f"Incomplete comparison for scan {scan}: {row['place']}")
        excerpt = row.get("final page excerpt") or row["page excerpt"]
        if not excerpt or any(normalized(piece) not in pages[scan] for piece in excerpt.split(" || ")):
            missing.append(f"scan {scan}, {row['place']}")
        if normalized(row["first page reading"]) != normalized(row["what the crop shows"]):
            differences.append(row)
    if missing:
        raise ValueError("Settled excerpt absent in " + ", ".join(missing))
    result = [
        f"# {PACKET} · Blind comparison", "",
        f"The pre-opening record contains {len(rows)} places on {len(pages)} scans. "
        f"The first and blind descriptions differ at {len(differences)} places, including differences in "
        "lettering, position, confidence and punctuation. Every listed place has a corresponding excerpt in the page file. "
        "The crop decision was made before consulting the witness. Where a later witness decision changed the cited "
        "excerpt, the last column gives its final TeX. [Witness check](K117-01_doubts.md#witness-check)", "",
        "| Scan | Place and crop | First page reading | Blind reading | Settlement on the crop | Final TeX where the witness changed the excerpt |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for row in differences:
        vals = [row["scan"], row["place"] + " (" + row["crop"] + ")", row["first page reading"],
                row["what the crop shows"], row["settled reading"] + " — " + row["settlement"]]
        final_excerpt = row.get("final page excerpt", "")
        code = " … ".join(chr(96) + part.replace("|", "\\|") + chr(96)
                          for part in final_excerpt.split(" || ")) if final_excerpt else "—"
        result.append("| " + " | ".join([*map(cell, vals), code]) + " |")
    if not differences:
        result.append("| — | All observed readings agree. | | | | |")
    (ROOT / f"{PACKET}_blind_compare.md").write_text("\n".join(result) + "\n", encoding="utf-8")
    return len(rows), len(differences)

if __name__ == "__main__":
    checked, different = compare()
    print(f"{checked} recorded places compared; {different} differences; all settled excerpts found.")

