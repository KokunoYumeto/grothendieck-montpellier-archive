"""Reproduce the comparison and verify every settled span against the returned pages.

The blind TSV was written from the images before consulting each page file.
The alignment TSV retains the literal span extracted at reconciliation time.
Line numbers are one-based. Space and line wrapping are ignored. A span can be
a single disputed character within a longer doubtful reading or cancellation.
"""
import csv
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent
ID = "K133-03"

def read_tsv(name):
    with (BASE / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))

def page(n):
    return (BASE / "pages" / f"{ID}_133_scan{int(n):03}.tex").read_text(encoding="utf-8")

def locate(body, wanted, near=0):
    """Find a literal span, allowing formatting whitespace, nearest its cited line."""
    pat = r"\s*".join(map(re.escape, re.findall(r"\S+", wanted)))
    found = [(body[:m.start()].count("\n")+1, m.group(0)) for m in re.finditer(pat, body)]
    if not found:
        raise ValueError(f"Span absent near line {near}: {wanted}")
    return min(found, key=lambda x: abs(x[0] - int(near)))

def equal(a, b):
    return re.sub(r"[\s$]+", "", a) == re.sub(r"[\s$]+", "", b)

def display(s):
    return s.replace("|", r"\|").replace("\n", " ").replace("\x60", "'")

def main():
    blind = read_tsv(ID + "_blind.tsv")
    readings = {(r["scan"], r["place"]): r["what the crop shows"] for r in blind}
    anchors = read_tsv(ID + "_comparison_spans.tsv")
    assert len(set(readings)) == len(blind) == len(anchors)
    out = ["# Blind reading against the page files", "",
           "The blind column records the image-only reading entered before the page file was opened. The following columns preserve the first-pass span, the settlement on rereading the ink, and the text after witness collation. Every final span is located in its page file. A difference can be a letter, a competing reading or LaTeX notation for the same visible sign. The alignment TSV also contains the agreements.", ""]
    rows, later = [], []
    changed = final_differences = 0
    for r in anchors:
        n, place = r["scan"], r["place"]
        independent = readings.pop((n, place))
        final = r.get("final span") or r["settled span"]
        body = page(n)
        if r.get("final column"):
            last_line = int(r["final line"])
            start = sum(map(len, body.splitlines(keepends=True)[:last_line-1])) + int(r["final column"]) - 1
            if body[start:start+len(final)] != final:
                raise ValueError(f"Final span mismatch at scan {n}, line {last_line}, {place}")
        else:
            last_line, _ = locate(body, final, r["first line"])
        different = not equal(independent, r["first span"])
        different_final = not equal(independent, final)
        changed += int(different)
        final_differences += int(different_final)
        if different or different_final:
            follow = r.get("witness follow-up") or ""
            cells = [n, place, independent, r["first span"], r["settled span"], final,
                     f"Line {last_line}. {r['settlement']} {follow}".rstrip()]
            fields = [display(v) for v in cells]
            for j in range(2, 6):
                fields[j] = chr(96) + fields[j] + chr(96)
            row = "| " + " | ".join(fields) + " |"
            (rows if different else later).append(row)
    assert not readings
    header = ["| Scan | Place | Blind | First pass | After second reading | Final text | Decision |",
              "|---|---|---|---|---|---|---|"]
    out.extend([f"{len(anchors)} aligned places. {changed} differ from the first pass. "
                f"{final_differences} differ in literal notation from the final span.", "",
                "## Differences from the first pass", "", *header, *rows, ""])
    if later:
        out.extend(["## Agreements with the first pass that differ from the final notation",
                    "", *header, *later, ""])
    (BASE / (ID + "_blind_compare.md")).write_text("\n".join(out), encoding="utf-8")

if __name__ == "__main__":
    main()
