"""Recompare the independent crop readings, retaining the original and settled TeX locators."""
from pathlib import Path
import csv
import re
import unicodedata

root = Path(__file__).resolve().parent
prefix = "K122-02"

def table(suffix):
    with (root / (prefix + suffix)).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))

def canonical(value):
    return " ".join(unicodedata.normalize("NFC", value).split())

def md(value):
    return value.replace("|", "\\|").replace("\n", " ")

blind = {(row["scan"], row["place"]): row["what_crop_shows"] for row in table("_blind.tsv")}
comparisons = table("_collation.tsv")
lines = ["# Comparison of the blind readings", "", "The blind column records the independent crop reading. First-pass readings use the same plain-text transcription conventions. The collation table preserves the literal first-pass and audited TeX locators, including readings changed before freezing.", "", "| Scan | Place | First pass | Blind crop | Settlement |", "| --- | --- | --- | --- | --- |"]
differences = 0
coverage = set()
witness_file = root / (prefix + "_witness_patches.tsv")
patches = table("_witness_patches.tsv") if witness_file.exists() else []
if witness_file.exists():
    lines[2] += " Witness decisions made after the freeze are recorded in the [point-by-point witness table](K122-02_doubts.md#witness-check)."
for row in comparisons:
    key = row["scan"], row["place"]
    if key in coverage:
        raise ValueError(f"duplicate place {key}")
    coverage.add(key)
    page = (root / "pages" / f"{prefix}_122_scan{int(key[0]):03}.tex").read_text(encoding="utf-8")
    for change in reversed(patches):
        if change["scan"] == key[0]:
            at = int(change["offset"])
            final, frozen = change["after"], change["before"]
            if page[at:at+len(final)] != final:
                raise ValueError(f"cannot recover audited passage on scan {key[0]}")
            page = page[:at] + frozen + page[at+len(final):]
    if row["audited_tex"] not in page:
        raise ValueError(f"missing audited locator {key}")
    first = row["first_pass_reading"]
    new = blind[key]
    if canonical(first) != canonical(new):
        differences += 1
        lines.append("| " + " | ".join(md(value) for value in [*key, first, new, row["settlement"]]) + " |")
if coverage != set(blind):
    raise ValueError("blind and collation coverage differ")
lines.extend(["", f"{len(coverage)} places compared. {differences} differences. All audited TeX locators found.", ""])
(root / (prefix + "_blind_compare.md")).write_text("\n".join(lines), encoding="utf-8")
print(lines[-2])
