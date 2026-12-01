"""Compare the dated blind slips with the encoded page readings. Run with Python 3."""
import argparse
import csv
import re
from pathlib import Path
from unicodedata import normalize

OUT = Path(__file__).resolve().parent

def simplified(value):
    # For the search only, expose the first reading of a doubt, and ignore layout.
    while True:
        match = re.search(r"\\unsure\{", value)
        if not match:
            break
        level = 1
        for end in range(match.end(), len(value)):
            level += (value[end] == "{") - (value[end] == "}")
            if not level:
                break
        body = value[match.end():end].split("|", 1)[0]
        value = value[:match.start()] + body + value[end + 1:]
    value = re.sub(r"\\widehat\s*\{?([AB]|\\Delta)\}?", r"\1^\\wedge", value)
    value = value.replace(r"\prime", "'").replace(r"\longmapsto", r"\mapsto")
    value = re.sub(r"\\(?:rightarrow|longrightarrow)\b", r"\\to", value)
    value = re.sub(r"\\(?:left|right|bigl|bigr|quad|qquad|displaystyle|allowbreak|text|mathrm|uline|underline|ttfamily|handwritten|inserted|deleted|noindent|par|enspace|medskip|raggedright)\b", "", value)
    value = value.replace(r"\,", "").replace(r"\!", "").replace(r"\&", "&").replace(r"\$", "$")
    value = re.sub(r"""[\s{}$"&]""", "", value)
    return normalize("NFC", value).casefold()

def check(clip, page):
    haystack = simplified(page)
    needles = [simplified(word) for word in clip.split("…") if word.strip()]
    cursor = 0
    for needle in needles:
        pos = haystack.find(needle, cursor)
        if pos == -1:
            return "different order" if all(n in haystack for n in needles) else "wording or encoding differs"
        cursor = pos + len(needle)
    return "ordered excerpts found"

def read_tsv(file):
    with file.open(encoding="utf-8", newline="") as stream:
        return list(csv.reader(stream, delimiter="\t"))[1:]

def md(s):
    return s.replace("|", r"\|")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pages", type=Path, default=OUT / "pages")
    parser.add_argument("--raw", action="store_true", help="Print only the nonmatching locators")
    args = parser.parse_args()
    slips = read_tsv(OUT / "K107-01_blind.tsv")
    notes_file = OUT / "K107-01_blind_decisions.tsv"
    decisions = {(n, p): (d, first) for n,p,d,first in read_tsv(notes_file)} if notes_file.exists() else {}
    report = ["# Blind reading compared with the page files", "",
              "The slips were deposited before reopening each page. Ellipses separate excerpts. The search ignores spacing, typographic wrappers and case, uses the first candidate of a marked reading, and tests excerpt order. The table includes facsimile judgments about strokes, placement and earlier readings that a string search cannot make.", "",
              "| Scan | Place | Blind excerpt | Search on first-pass page | Search on these pages | Settlement before the witness |",
              "|---|---|---|---|---|---|"]
    seen = 0
    for n, place, clip in slips:
        page = (args.pages / f"K107-01_107_scan{n}.tex").read_text(encoding="utf-8")
        status = check(clip, page)
        if args.raw:
            if status != "ordered excerpts found":
                print(f"{n}\t{place}\t{clip}\t{status}")
            continue
        decision, first = decisions.get((n, place), ("", "unrecorded"))
        if status != "ordered excerpts found" or decision:
            report.append("| " + " | ".join(map(md, [n, place, clip, first, status, decision or "Unadjudicated."])) + " |")
            seen += 1
    if not args.raw:
        report.extend(["", f"Compared {len(slips)} slips. The table records {seen} differences or special adjudications. See the page audit for the complete dated rereading and the witness table for subsequent decisions on frozen marks.", ""])
        (OUT / "K107-01_blind_compare.md").write_text("\n".join(report), encoding="utf-8")
        print(f"{len(slips)} slips, {seen} rows in the report.")

if __name__ == "__main__":
    main()
