"""Compare the registered blind readings with the actual final page files."""
import csv
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
def rows(suffix):
    with (ROOT / ("K46-05_" + suffix)).open(encoding="utf-8", newline="") as src:
        return list(csv.DictReader(src, delimiter="\t"))
def normal(s):
    return " ".join(s.split())
def cell(s):
    return "<code>" + escape(normal(s)).replace("|", "&#124;") + "</code>"

blind = rows("blind.tsv")
locations = rows("collation.tsv")
assert len(blind) == len(locations)
differences = []
first_count = 0
for observation, loc in zip(blind, locations):
    n, place = int(loc["scan"]), loc["place"]
    assert (observation["scan"], observation["place"]) == (str(n), place)
    page = ROOT / "pages" / f"K46-05_46_scan{n:03}.tex"
    text = page.read_text(encoding="utf-8")
    a, b = int(loc["final start"]), int(loc["final stop"])
    final = text[a:b]
    reading = observation["what the crop shows"]
    first = loc["first-pass span"]
    audit = loc["audited span"]
    differs = normal(reading) != normal(first)
    first_count += differs
    if differs or normal(reading) != normal(final):
        line = text.count("\n", 0, a) + 1
        differences.append(" | ".join([str(n), f"{place} (l. {line})", cell(reading),
                                       cell(first), cell(audit), cell(final), loc["settlement"]]))
report = [
    "# Blind readings against the transcription", "",
    f"Of {len(blind)} observations, {first_count} differ literally from the first-pass span. "
    f"The table contains {len(differences)} places where the blind reading differs from the first or the final span. "
    "It includes differences of typography, TeX encoding and degree of doubt. Each final span comes directly "
    "from its page file. The coordinates in the collation table count Unicode characters after conversion "
    "of Windows line endings to single newlines.", "",
    "| Scan | Place on final page | Blind | First pass | After visual audit | Final page | Settlement |",
    "| --- | --- | --- | --- | --- | --- | --- |",
    *["| " + d + " |" for d in differences]
]
(ROOT / "K46-05_blind_compare.md").write_text("\n".join(report) + "\n", encoding="utf-8")
print(report[2])

