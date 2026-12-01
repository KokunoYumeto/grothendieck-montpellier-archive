"""Align blind crop readings with the first reading of each returned page.

The UTF-8 TSV files and the final page files beside this script are the only
inputs. Python 3, standard library. Running the script regenerates the report.
"""
import csv
import hashlib
import re
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PREFIX = "K131-02"


def read_tsv(suffix):
    with (ROOT / (PREFIX + suffix)).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def get_first_readings():
    changes = defaultdict(list)
    for row in read_tsv("_reading_changes.tsv"):
        changes[row["scan"]].append(row)
    first = {}
    for scan, rows in changes.items():
        path = ROOT / "pages" / f"{PREFIX}_131_scan{int(scan):03}.tex"
        text = path.read_bytes().decode("utf-8")
        for row in reversed(rows):
            if row["stage"] == "unaltered":
                continue
            offset = int(row["offset"])
            after = row["after"]
            if text[offset:offset + len(after)] != after:
                raise ValueError(f"Cannot reverse {row['stage']} on scan {scan} at offset {offset}")
            text = text[:offset] + row["before"] + text[offset + len(after):]
        expected = {r["first_pass_sha256"] for r in rows}
        if expected != {hashlib.sha256(text.encode("utf-8")).hexdigest()}:
            raise ValueError(f"First-reading digest mismatch on scan {scan}")
        first[scan] = text
    return first


def common(value):
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", value)).strip()


def escape(value):
    return value.replace("|", r"\|").replace("\n", " ")


def main():
    first = get_first_readings()
    blind = {}
    for r in read_tsv("_blind.tsv"):
        key = (r["scan"], r["place"])
        if key in blind:
            raise ValueError(f"Duplicate blind entry {key}")
        blind[key] = r["what_the_crop_shows"]
    aligned = read_tsv("_blind_alignment.tsv")
    counts, differences = Counter(), Counter()
    lines = ["# Blind comparison", "",
             "Each row below gives a first reading, the reading made from the crop before reopening that page, and the decision on the ink. The readings come from two passes by the same AI transcriber. First-pass LaTeX was recovered from the delivered pages by reversing the recorded edits. Its SHA-256 and the line and text of every aligned excerpt were checked before the comparisons.", "",
             "The TSV alignment expresses the first-pass excerpt in the notation of the blind entry. The comparison ignores differences in whitespace and Unicode normalization. A difference can concern a letter, an interpretation of a stroke, a degree of doubt or an additional detail in the description.", "",
             "| Scan | TeX line | Crop | First-pass reading | Blind crop reading | Settlement at second reading |",
             "|---|---|---|---|---|---|"]
    for row in aligned:
        scan, place = row["scan"], row["place"]
        key = (scan, place)
        text = first[scan]
        excerpt = row["first_pass_TeX"]
        pos = text.find(excerpt)
        if not excerpt or pos < 0 or text.count("\n", 0, pos) + 1 != int(row["first_pass_line"]):
            raise ValueError(f"Cannot locate the first-pass passage at {key}")
        observed = blind.pop(key)
        previous = row["first_pass_reading_in_blind_notation"]
        counts[scan] += 1
        if common(observed) != common(previous):
            if not row["settlement"]:
                raise ValueError(f"Difference has no settlement at {key}")
            differences[scan] += 1
            cells = (scan, row["first_pass_line"], place, previous, observed, row["settlement"])
            lines.append("| " + " | ".join(escape(v) for v in cells) + " |")
    if blind or set(counts) != set(first):
        raise ValueError("A page or a blind entry is missing from the comparison")
    lines += ["", "## Counts by scan", "", "| Scan | Crop readings | Differences |", "|---|---:|---:|"]
    lines += [f"| {s} | {counts[s]} | {differences[s]} |" for s in sorted(counts, key=int)]
    summary = f"{len(aligned)} crop readings compared across {len(first)} pages. {sum(differences.values())} differences."
    lines += ["", summary, "", "The subsequent witness decisions are in the “Witness check” table of K131-02_doubts.md.", ""]
    (ROOT / (PREFIX + "_blind_compare.md")).write_bytes("\n".join(lines).encode("utf-8"))
    print(summary)


if __name__ == "__main__":
    main()
