"""Reproduce the crop-to-page collation. Run with Python 3 beside the returns."""
import csv
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
PREFIX = "K46-04"
TICK = chr(96)

def group(text, start):
    level = 1
    for pos in range(start + 1, len(text)):
        if pos and text[pos - 1] == "\\":
            continue
        if text[pos] == "{":
            level += 1
        if text[pos] == "}":
            level -= 1
        if level == 0:
            return text[start + 1:pos], pos + 1
    raise ValueError(f"Unclosed group after position {start}")

def norm(text):
    """Compare running readings. Retain case, alphabet, position and punctuation."""
    # A doubt offers several readings; the first is the reading of record.
    while match := re.search(r"\\unsure\{", text):
        s, e = group(text, match.end() - 1)
        text = text[:match.start()] + s.split("|", 1)[0] + text[e:]
    text = re.sub(r"\\(?:uline|uuline|uwave|dashuline|deleted|inserted|margin|mathrm|operatorname|text|textcircled)(?![A-Za-z])", "", text)
    text = re.sub(r"\\(?:,|;|!| |quad(?![A-Za-z])|qquad(?![A-Za-z]))", "", text)
    for name in ("longrightarrow", "rightarrow", "to"):
        text = re.sub(r"\\" + name + r"(?![A-Za-z])", "→", text)
    text = text.replace(r"\Longrightarrow","⇒").replace(r"\Rightarrow","⇒")
    text = text.replace(r"\Longleftrightarrow","⇔").replace(r"\Leftrightarrow","⇔")
    text = text.replace(r"\ldots","…").replace("...","…").replace("’","'")
    text = text.replace(r"\textsuperscript{o}","°")
    text = text.replace(r"^{o}","°").replace(r"^{\rm o}","°")
    text = re.sub(r"\\rm(?![A-Za-z])","",text)
    return re.sub(r"[\s{}$]","",text)

def page(root, n):
    return (root / f"{PREFIX}_46_scan{n:03}.tex").read_text(encoding="utf-8")

def rows(file):
    with (HERE / file).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))

def code(value):
    return TICK + value.replace("|",r"\|").replace("\n"," ") + TICK

def main():
    locs = {(int(r["scan"]),r["place"]): r for r in rows(PREFIX+"_blind_locations.tsv")}
    source = rows(PREFIX+"_blind.tsv")
    report = ["# Blind readings and their settlement","",
              "The TSV fixes the independent crop readings made before each page was reopened. The local spans identify the same place in the first transcription and the returned page. The comparison ignores spacing and equivalent TeX spellings. It retains letter case, accents, punctuation, indices and mathematical alphabets. A difference of writing state, placement or arrow decoration is listed when the crop bears on it.",""]
    counts = {}
    report += ["| Scan | Crop or place | Blind | First pass | Returned reading | Settlement on the scan |","|---|---|---|---|---|---|"]
    for row in source:
        n, place, blind = int(row["scan"]), row["place"], row["what_the_crop_shows"]
        final = page(HERE/"pages", n)
        record = locs.get((n,place))
        if record:
            first, finalspan = record["first_pass"],record["final_span"]
            if finalspan not in final:
                raise ValueError(f"Cannot locate scan {n}, {place!r}: {finalspan!r}")
            differs = record["different"] == "yes"
            reason = record["decision"]
            if record["different"] not in ("yes","equivalent") and norm(blind) not in norm(first):
                raise ValueError(f"Unexplained first-pass difference at {n}, {place!r}")
        else:
            if norm(blind) not in norm(final):
                raise ValueError(f"Blind reading needs collation at {n}, {place!r}")
            differs = False
        if differs:
            counts[n] = counts.get(n,0) + 1
            report.append("| " + " | ".join([str(n), place, code(blind), code(first),code(finalspan),reason.replace("|",r"\|")]) + " |")
    total = sum(counts.values())
    report[4:4] = [f"{len(source)} blind entries across 14 scans. {total} differences in wording, marks or writing state. Counts by scan: " + ", ".join(f"{n} ({c})" for n,c in sorted(counts.items())) + ".",""]
    (HERE/(PREFIX+"_blind_compare.md")).write_text("\n".join(report)+"\n", encoding="utf-8", newline="\n")
    print(f"{len(source)} blind readings, {total} listed differences.")
if __name__ == "__main__":
    main()
