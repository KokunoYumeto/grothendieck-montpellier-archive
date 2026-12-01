"""Compare the time-ordered blind observations with anchored first-pass readings.

The original anchors and settlements were recorded while auditing each page.
Reading the current page files as well keeps later corrections distinguishable
from the historical, independent comparison.
"""
import csv
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent

def records(name):
    with (ROOT / name).open(newline="", encoding="utf-8") as source:
        return list(csv.DictReader(source, delimiter="\t"))

def normalized(value):
    return re.sub(r"\s+", " ", value).strip()

def row(cells):
    return "| " + " | ".join(str(cell).replace("|", r"\|") for cell in cells) + " |"

def main():
    blind = {(r["scan"], r["place"]): r["what the crop shows"] for r in records("K154-10_blind.tsv")}
    aligned = records("K154-10_first_reading.tsv")
    assert set(blind) == {(r["scan"], r["place"]) for r in aligned}
    differences, moved = [], []
    for r in aligned:
        scan, place = r["scan"], r["place"]
        observed = blind[scan, place]
        page = ROOT / "pages" / f"K154-10_154_scan{scan}.tex"
        current = page.read_text(encoding="utf-8")
        anchor = r["page-file anchor"]
        if anchor not in current:
            moved.append((scan, place, anchor))
        if normalized(observed) != normalized(r["first reading"]):
            differences.append((scan, place, r["first reading"], observed, r["settlement"]))
    lines = ["# Blind comparison", "",
             f"{len(aligned)} places compared across the page files. {len(differences)} differences in the independent readings.",
             "The first-pass column describes the literal TeX anchor recorded before the audit edits. A separate check below locates those anchors in the delivered pages.", "",
             "| Scan | Place | First pass | Blind reading | Settled on the crop |", "|---|---|---|---|---|"]
    lines.extend(row(d) for d in differences)
    lines += ["", "## Check against the page files", "",
              f"{len(aligned)-len(moved)} original anchors still occur verbatim. {len(moved)} changed in the audit or witness check. The latter are listed below. The page audit shows the replacements.", "",
              "| Scan | Place | Former anchor |", "|---|---|---|"]
    lines.extend(row((scan, place, chr(96)+anchor+chr(96))) for scan, place, anchor in moved)
    (ROOT / "K154-10_blind_compare.md").write_text("\n".join(lines)+"\n", encoding="utf-8")

if __name__ == "__main__":
    main()
