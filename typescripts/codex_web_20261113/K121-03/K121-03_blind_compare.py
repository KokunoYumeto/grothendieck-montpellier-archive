"""Rebuild the blind comparison from its two ledgers and the delivered page files."""
import csv
from pathlib import Path
import re
import unicodedata

BASE = Path(__file__).resolve().parent
PREFIX = "K121-03"


def read_tsv(suffix):
    with (BASE / f"{PREFIX}_{suffix}.tsv").open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source, delimiter="\t"))


def notation(text):
    equivalents = (
        (r"\overline", "bar"), (r"\varnothing", "∅"), (r"\complement", "C"),
        (r"\subset", "⊂"), (r"\supset", "⊃"), (r"\cap", "∩"), (r"\cup", "∪"),
        (r"\forall", "∀"), (r"\exists", "∃"), (r"\Rightarrow", "⇒"),
        (r"\in ", "∈"), (r"\Lambda", "Λ"), (r"\Phi", "Φ"),
    )
    result = unicodedata.normalize("NFC", text)
    for command, symbol in equivalents:
        result = result.replace(command, symbol)
    return re.sub(r"[\s{}$\\_^~]", "", result).casefold()


def markdown_row(values):
    escaped = (value.replace("|", r"\|").replace("\n", " ") for value in values)
    return "| " + " | ".join(escaped) + " |"


def main():
    readings = read_tsv("blind")
    alignments = read_tsv("blind_alignment")
    by_place = {(r["scan"], r["place"]): r for r in alignments}
    keys = {(r["scan"], r["place"]) for r in readings}
    if len(keys) != len(readings) or len(by_place) != len(alignments) or by_place.keys() != keys:
        raise ValueError("The two blind-reading ledgers do not identify the same places.")

    report = [
        "# Blind comparison", "",
        "The blind readings were recorded from the scans before each first-pass page file was reopened. "
        "The table gives the places that required a decision during the second reading. "
        "The first-pass column gives the recorded reading. Its literal TeX excerpt and the line and column of "
        "the corresponding final passage are in the [alignment table](K121-03_blind_alignment.tsv). "
        "The final locator includes any later change documented in the witness check.", "",
        markdown_row(["Scan", "Place", "Blind reading", "First-pass reading", "Decision on the scan", "Final locator"]),
        markdown_row(["---"] * 6),
    ]
    differences = 0
    for blind in readings:
        scan, place = blind["scan"], blind["place"]
        match = by_place[scan, place]
        page = BASE / "pages" / f"{PREFIX}_121_scan{scan}.tex"
        source = page.read_text(encoding="utf-8")
        locator = match["locator"]
        line = int(match["final line"])
        column = int(match["final column"])
        offset = sum(len(s) for s in source.splitlines(keepends=True)[:line - 1]) + column - 1
        if source.count(locator) != 1 or not source.startswith(locator, offset):
            raise ValueError(f"{scan}, {place}: cannot align the final TeX at {line}:{column}.")
        agreed = notation(blind["what the crop shows"]) == notation(match["first reading"])
        if agreed and match["decision"] == "agrees":
            continue
        differences += 1
        report.append(markdown_row([
            scan, place, blind["what the crop shows"], match["first reading"], match["decision"], locator,
        ]))
    report.extend([
        "", f"{len(readings)} aligned readings. {len(readings) - differences} agreed. "
        f"The table records {differences} differences or separately adjudicated readings. "
        "All final locators have been matched to unique positions in the delivered page files.",
    ])
    (BASE / f"{PREFIX}_blind_compare.md").write_text("\n".join(report) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
