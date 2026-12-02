"""Reproduce the collation from the blind TSV, the first-pass excerpts and the page files."""
import argparse
import csv
import difflib
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PREFIX = "K46-06"
STRIP = {"unsure", "inserted", "deleted", "handwritten", "uline", "uuline", "margin",
         "mathrm", "operatorname", "text", "texttt", "textsuperscript"}
MACRO = re.compile(r"\\([A-Za-z]+)\s*\{")

def flatten(s):
    """Remove editorial wrappers, retaining the first ink candidate in a doubt mark."""
    cursor = 0
    pieces = []
    while m := MACRO.search(s, cursor):
        pieces.append(s[cursor:m.start()])
        depth = 1
        end = m.end()
        while end < len(s) and depth:
            if s[end] in "{}" and (end == 0 or s[end-1] != "\\"):
                depth += 1 if s[end] == "{" else -1
            end += 1
        if depth:
            pieces.append(s[m.start():m.end()])
            cursor = m.end()
            continue
        name = m[1]
        argument = s[m.end():end-1]
        if name == "unsure":
            argument = argument.split("|", 1)[0]
        if name not in STRIP:
            pieces.append("\\" + name)
        pieces.append(flatten(argument))
        cursor = end
    return "".join(pieces) + s[cursor:]

def norm(s):
    s = s.replace("\\,", " ").replace("\\!", "").replace("~", " ").replace("’", "'")
    s = flatten(s)
    s = re.sub(r"\\(?:mathrm|operatorname|textsuperscript)\b\s*", "", s)
    return re.sub(r"[\s\$\{\}]", "", s)

def read_tsv(name):
    with (ROOT / (PREFIX + name)).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))

def page(folder, n):
    return (folder / f"{PREFIX}_46_scan{int(n):03}.tex").read_text(encoding="utf-8")

def cell(s):
    return s.replace("|", r"\|").replace(chr(10), " ")

def literal(s):
    fence = chr(96) * (1 + max((len(x) for x in re.findall(chr(96) + "+", s)), default=0))
    return fence + " " + cell(s) + " " + fence

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--first-pages", type=Path, help="optionally verify against retained first-pass files")
    args = parser.parse_args()
    readings = read_tsv("_blind.tsv")
    locations = {(r["scan"], r["place"]): r for r in read_tsv("_blind_locations.tsv")}
    assert len(locations) == len(readings), "a locator must exist for every blind reading"
    report = ["# Blind collation", "", "Each row below differs from the blind excerpt in the first pass, the final page or both. L is the line of that scan's final page file. The last text column gives the first candidate at the designated place. Alternative candidates and changes to markup appear in the audit and witness table.", "",
              "Comparison ignores spacing, math delimiters and editorial wrappers. An explicitly transcribed deletion still contributes its letters. Different commands for a similar visible sign are reported, with the explanation in the last column.", "",
              "| Scan, line | Place | Blind reading | First pass | Final excerpt | Decision on the crop |", "|---|---|---|---|---|---|"]
    first_differences = final_differences = union = 0
    for b in readings:
        n, place = b["scan"], b["place"]
        loc = locations[(n, place)]
        before, after = loc["first_reading"], loc["accepted"]
        if args.first_pages:
            assert norm(before) in norm(page(args.first_pages, n)), (n, place, "first pass")
        text = page(ROOT / "pages", n)
        # Exact locator line verified at collation; witness annotations can change the first
        # candidate. In that case the frozen first-candidate excerpt is also kept in this TSV.
        line = int(loc["line"])
        target = loc.get("final_after_witness", "") or after
        assert norm(target) in norm(text.splitlines()[line-1]), (n, place, target, line)
        blind = b["what_the_crop_shows"]
        first_diff = norm(before) != norm(blind)
        final_diff = norm(target) != norm(blind)
        first_differences += first_diff
        final_differences += final_diff
        if first_diff or final_diff:
            union += 1
            cols = [f"{n}, L{line}", cell(place), literal(blind), literal(before), literal(target), cell(loc["decision"])]
            report.append("| " + " | ".join(cols) + " |")
    report[2:2] = [f"{len(readings)} blind excerpts were compared. {first_differences} differed from the first pass. {final_differences} differ from the final first-candidate reading or its TeX encoding. The table covers all {union} places where either comparison differed.", ""]
    (ROOT / (PREFIX+"_blind_compare.md")).write_text("\n".join(report)+"\n", encoding="utf-8", newline="\n")
    print(f"{len(readings)} places checked; {first_differences} first-pass differences, {final_differences} final differences, {union} distinct places")
if __name__ == "__main__":
    main()
