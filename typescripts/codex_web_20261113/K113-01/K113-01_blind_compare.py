"""Compare the 187 blind readings with their first and final page passages.

Run beside the extracted pages directory. Only the Python standard library is used.
Final offsets count Unicode code points after conversion to LF line endings.
"""
import csv
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EXCERPT_BREAK = " ⟦…⟧ "
READING_MACRO = re.compile(r"\\(unsure|handwritten)\{")
SPACING = re.compile(r"\\(?:qquad|quad)\b|\\[ ,;:!]")

def rows(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source, delimiter="\t"))

def first_readings(text):
    """Unwrap editorial readings but retain cancellation and insertion boundaries."""
    result = []
    pos = 0
    while match := READING_MACRO.search(text, pos):
        result.append(text[pos:match.start()])
        start = match.end()
        end = start
        depth = 1
        while depth and end < len(text):
            if text[end:end+2] in (r"\{", r"\}", "\\\\"):
                end += 2
                continue
            depth += (text[end] == "{") - (text[end] == "}")
            end += 1
        if depth:
            # An aligned excerpt may end inside a source group. Preserve it literally.
            result.append(text[match.start():])
            return "".join(result)
        body = text[start:end-1]
        if match[1] == "unsure":
            body = body.partition("|")[0]
        result.append(first_readings(body))
        pos = end
    result.append(text[pos:])
    return "".join(result)

def normalized(text, scan):
    text = first_readings(text)
    text = text.replace(r"\$", "PRINTEDDOLLAR")
    if scan not in {"002", "005", "007", "009", "011", "013"}:
        text = text.replace("$", "")
    text = text.replace("PRINTEDDOLLAR", "$")
    text = SPACING.sub("", text)
    text = text.replace(r"\tag*", "").replace(r"\text{", "{")
    text = text.replace(r"\longrightarrow", r"\to").replace(r"\longmapsto", r"\mapsto")
    return "".join(text.split()).replace("{", "").replace("}", "")

def prose(text):
    return text.replace("|", r"\|").replace("\n", " ")

def code(text):
    if not text:
        return "*absent*"
    backtick = chr(96)
    runs = re.findall(backtick + "+", text)
    fence = backtick * (1 + max(map(len, runs), default=0))
    body = prose(text)
    if body.startswith(backtick) or body.endswith(backtick):
        body = " " + body + " "
    return fence + body + fence

def checked_final(row, pages):
    text = pages[row["scan"]]
    intervals = json.loads(row["final_offsets"])
    start = intervals[0][0]
    assert int(row["final_line"]) == 1 + text[:start].count("\n")
    assert all(0 <= left < right <= len(text) for left, right in intervals)
    excerpt = EXCERPT_BREAK.join(text[left:right] for left, right in intervals)
    assert excerpt == row["final_page_reading"], (row["scan"], row["place"])
    return excerpt

def table(result, entries):
    result += ["| Scan · final line · place | Blind crop reading | First page | Final page | How the reading was settled |",
               "|---|---|---|---|---|"]
    for row in entries:
        decision = row["settlement"]
        if row["witness_decision"]:
            decision += " " + row["witness_decision"]
        locator = f"{row['scan']} · {row['final_line']} · {row['place']}"
        columns = [locator, code(row["blind"]), code(row["first_page_reading"]),
                   code(row["final_page_reading"]), prose(decision)]
        result.append("| " + " | ".join(columns) + " |")

def main():
    blind = rows("K113-01_blind.tsv")
    alignment = rows("K113-01_blind_alignment.tsv")
    assert len(blind) == len(alignment)
    pages = {f"{n:03}": (ROOT / "pages" / f"K113-01_113_scan{n:03}.tex").read_text(encoding="utf-8")
             for n in range(2, 14)}
    first_differences = []
    later_only = []
    final_count = 0
    for raw, row in zip(blind, alignment):
        key = (raw["scan"], raw["place"], raw["what the crop shows"])
        assert key == (row["scan"], row["place"], row["blind"])
        final = checked_final(row, pages)
        scan = row["scan"]
        independent = normalized(row["blind"], scan)
        first_diff = independent != normalized(row["first_page_reading"], scan)
        final_diff = independent != normalized(final, scan)
        final_count += final_diff
        if first_diff:
            first_differences.append(row)
        elif final_diff:
            later_only.append(row)
    by_scan = Counter(row["scan"] for row in first_differences)
    distribution = ", ".join(f"{scan} ({by_scan[scan]})" for scan in sorted(by_scan))
    result = [
        "# Blind comparison for cote 113, scans 2–13", "",
        f"The second reading recorded {len(blind)} passages before their page files were reopened. "
        f"{len(first_differences)} differed from the first page reading. Another {len(later_only)} agreed with the first reading "
        f"and differ from the final passage. The first-pass differences by scan are {distribution}.", "",
        "The columns reproduce the LaTeX excerpts. Comparison disregards whitespace, braces, some presentation commands and alternatives after the first reading of a doubt mark. "
        "Differences in the extent of a cancellation, letter style, or the extent of an excerpt are included. A matched normalized string can therefore still have different literal markup. "
        "⟦…⟧ separates two nonadjacent excerpts on the same line. The alignment TSV preserves all 187 comparisons and their literal first, frozen and final excerpts.", "",
        "## Where the blind reading differed from the first page", ""
    ]
    table(result, first_differences)
    result += ["", "## Where the first reading agreed and the final page differs", ""]
    if later_only:
        table(result, later_only)
    else:
        result.append("None.")
    result += ["", f"{len(blind)} passages compared. {len(first_differences)} differences from the first page. "
                   f"{final_count} differences from the final page under the same comparison.", ""]
    (ROOT / "K113-01_blind_compare.md").write_text("\n".join(result), encoding="utf-8", newline="\n")
    print(f"{len(blind)} aligned passages, {len(first_differences)} initial differences, {len(later_only)} later-only, {final_count} final.")

if __name__ == "__main__":
    main()

