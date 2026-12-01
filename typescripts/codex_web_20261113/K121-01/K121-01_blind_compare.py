"""Compare the independent crop ledger with the corresponding lines of the page files.

Python 3. The default writes K121-01_blind_compare.md beside this script. With
--unmatched the program prints only readings which still need a recorded decision.
--pages can also select the first-pass pages. Their digests select the original
line numbers before the horizontal rules and slanted-margin comment were encoded.
"""
import argparse
import csv
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ID = "K121-01"


def group_end(text, start):
    depth = 0
    pos = start
    while pos < len(text):
        char = text[pos]
        if char == "\\":
            pos += 2
            continue
        if char == "{":
            depth += 1
        elif char == "}":
            depth -= 1
            if depth == 0:
                return pos
        pos += 1
    raise ValueError("Unclosed group at " + str(start))


def normalize(text):
    """Remove typesetting differences, retaining the first reading of a doubt mark."""
    text = re.sub(r"\\overline\b", r"\\bar", text)
    text = re.sub(r"\\geq\b", r"\\ge", text)
    text = re.sub(r"\\leq\b", r"\\le", text)
    while match := re.search(r"\\unsure\s*\{", text):
        start = match.end() - 1
        end = group_end(text, start)
        first = text[start+1:end].split("|", 1)[0]
        text = text[:match.start()] + first + text[end+1:]
    text = re.sub(r"\\(?:deleted|inserted|margin|uline|uuline|text|mathrm|operatorname|textcircled)\b", "", text)
    text = re.sub(r"\\(?:left|right|bigl|bigr|quad|qquad|noindent|hfill)\b", "", text)
    text = re.sub(r"\\[,;! ]", "", text)
    text = text.replace(r"\longrightarrow", r"\to").replace(r"\rightarrow", r"\to")
    text = text.replace(r"\ldots", "…").replace(r"\cdots", "…").replace("...", "…")
    text = text.replace(r"\textsuperscript", "^").replace("’", "'").replace("«", "“").replace("»", "”")
    text = text.replace(r"\{", "⦃").replace(r"\}", "⦄")
    return re.sub(r"[\s{}$]", "", text)


def rows(path):
    with path.open(encoding="utf8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def keyed(table):
    result = {(r["scan"], r["place"]): r for r in table}
    if len(result) != len(table):
        raise ValueError("Duplicate reading locations")
    return result


def source_line(lines, span):
    bounds = [int(number) for number in span.split("-")]
    if not 1 <= bounds[0] <= bounds[-1] <= len(lines):
        raise ValueError(f"Line range {span} outside page")
    return "\n".join(lines[bounds[0]-1:bounds[-1]])


def compare(pages, wanted):
    blind = keyed(rows(ROOT / (ID + "_blind.tsv")))
    locations = keyed(rows(ROOT / (ID + "_blind_locations.tsv")))
    decisions = keyed(rows(ROOT / (ID + "_adjudications.tsv")))
    if locations.keys() != blind.keys():
        raise ValueError("The line index and blind ledger have different locations")
    stored_pages = {}
    comparisons = []
    for (scan, place), row in blind.items():
        if wanted and int(scan) not in wanted:
            continue
        if scan not in stored_pages:
            data = (pages / f"{ID}_121_scan{int(scan):03}.tex").read_bytes()
            stored_pages[scan] = (hashlib.sha256(data).hexdigest(), data.decode("utf8").splitlines())
        digest, lines = stored_pages[scan]
        loc = locations[scan, place]
        column = "first-pass lines" if digest == loc["first-pass page SHA-256"] else "current lines"
        span = loc[column]
        reading = row["what the crop shows"]
        found = normalize(reading) in normalize(source_line(lines, span))
        comparisons.append((scan, place, span, reading, found, decisions.get((scan, place))))
    adjoining = [r for key, r in decisions.items() if key not in blind and (not wanted or int(r["scan"]) in wanted)]
    return comparisons, adjoining


def literal(value):
    ticks = chr(96)
    longest = max((len(run) for run in re.findall(ticks + "+", value)), default=0)
    fence = ticks * (longest + 1)
    return fence + " " + value + " " + fence if longest else fence + value + fence


def report(entries, adjoining):
    count = sum(bool(d and d["phase"]=="second reading") for _, _, _, _, _, d in entries)
    lines = [
        "# Blind comparison", "",
        f"The independent ledger contains {len(entries)} crop readings in this comparison. Each is matched to its own TeX line or lines. The {count} decisions for the first and second readings include differences in wording or signs, checks of cancellations and equivalent ways of representing the same strokes. The line numbers below refer to the page files selected for this run. The witness table in K121-01_doubts.md gives the final reading at every place that still carried a doubt mark when the text was frozen.", "",
    ]
    witness = []
    for scan in dict.fromkeys(e[0] for e in entries):
        lines.extend([f"## Scan {scan}", ""])
        for n, place, span, reading, found, decision in entries:
            if n != scan:
                continue
            lead = f"- **{place}** (line {span}). "
            if decision and decision["phase"] == "witness":
                witness.append(lead.replace("** (line", f"** (scan {scan}, line") + decision["settlement"])
            elif decision:
                lines.extend([lead + f"First pass {literal(decision['first pass'])}. Blind reading {literal(reading)}. {decision['settlement']}", ""])
            elif not found:
                lines.extend([lead + f"Literal match absent for {literal(reading)}. A decision is required.", ""])
    if adjoining:
        lines.extend(["## Adjoining text in the same crop", ""])
        for r in adjoining:
            lines.extend([f"- **Scan {r['scan']}, {r['place']}.** {r['settlement']}", ""])
    if witness:
        lines.extend(["## Earlier agreements reopened at the witness check", ""])
        for item in witness:
            lines.extend([item, ""])
    return "\n".join(lines)


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf8")
    parser = argparse.ArgumentParser()
    parser.add_argument("--pages", type=Path, default=ROOT/"pages")
    parser.add_argument("--scan", type=int, action="append")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--unmatched", action="store_true")
    args = parser.parse_args()
    data, adjoining = compare(args.pages, args.scan)
    missing = [r for r in data if not r[4] and not r[5]]
    if args.unmatched:
        for n, loc, span, reading, _, _ in missing:
            print(f"{n} | line {span} | {loc} | {reading}")
        return int(bool(missing))
    result = report(data, adjoining)
    if args.scan and not args.output:
        print(result)
    else:
        destination = args.output or ROOT/(ID+"_blind_compare.md")
        destination.write_text(result, encoding="utf8")
    if missing:
        print(f"{len(missing)} locations still need a recorded decision.")
    return int(bool(missing))


if __name__ == "__main__":
    raise SystemExit(main())
