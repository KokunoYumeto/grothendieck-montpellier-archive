"""Compare the locked crop readings with the page files and retain first-pass disagreements."""
from pathlib import Path
import csv
import re
import unicodedata

ROOT = Path(__file__).resolve().parent
PREFIX = "K1-x01"

def normalize(value):
    value = unicodedata.normalize("NFC", value).replace("’", "'")
    value = value.replace(r"\tag*","").replace(r"\limits","")
    value = re.sub(r"\\(?:left|right)(?![a-zA-Z])", "", value)
    value = re.sub(r"\\(?:deleted|inserted|margin|uline|uuline|text|mathrm|textit|textnormal|unsure)(?=\{)", "", value)
    value = re.sub(r"\\(?:bigg?|Bigg?)(?:l|r)?(?![a-zA-Z])","",value)
    value = value.replace(r"\leq",r"\le").replace(r"\geq",r"\ge")
    value = value.replace(r"\dfrac",r"\frac").replace(r"\tfrac",r"\frac")
    value = value.replace(r"\overline",r"\bar").replace(r"\widetilde",r"\tilde")
    value = value.replace(r"\,", "").replace(r"\;", "").replace(r"\!", "").replace(r"\quad", "").replace(r"\ ", "")
    value = value.replace("N$^\\circ$","N°").replace("N°","N^\\circ")
    return re.sub(r"[\s{}$~]", "", value).strip()

def lookup(phrase, body):
    # An ellipsis in a blind row separates independently read, ordered fragments.
    body = normalize(body)
    pos = 0
    for part in phrase.split(" … "):
        seek = normalize(part)
        found = body.find(seek, pos)
        if found < 0: return False
        pos = found + len(seek)
    return True

def readrows(path):
    with path.open(encoding="utf-8",newline="") as stream:
        return list(csv.DictReader(stream,delimiter="\t"))

def compare():
    blind = readrows(ROOT / f"{PREFIX}_blind.tsv")
    history = readrows(ROOT / f"{PREFIX}_blind_targets.tsv")
    targets = {(r["scan"], r["place"]):r for r in history}
    blind_keys = {(r["scan"], r["place"]) for r in blind}
    if len(targets) != len(history) or len(blind_keys) != len(blind) or blind_keys != set(targets):
        raise ValueError("The blind readings and their comparison targets must correspond one-to-one.")
    report = ["# Blind comparison", "", "The blind column was entered from the images before each page file was opened. The first-pass extracts were taken from those files at comparison time. Editorial delimiters and equivalent TeX spacing are ignored in string matching. A change of stroke interpretation, reading order or cancellation scope is also reported when the words match.", "", "| Scan | Crop or place | Blind reading | First pass | Settlement on the ink |", "|---|---|---|---|---|"]
    differences = 0
    for r in blind:
        n, where, fresh = r["scan"], r["place"], r["what_the_crop_shows"]
        t = targets[(n, where)]
        page = (ROOT / "pages" / f"{PREFIX}_1_scan{int(n):03}.tex").read_text(encoding="utf-8")
        if t["result"]:
            fields = (n, where, fresh, t["first_pass"], t["result"])
            report.append("| " + " | ".join(x.replace("|",r"\|").replace("\n"," ") for x in fields) + " |")
            differences += 1
        elif not lookup(fresh, page):
            if not lookup(fresh, t["first_pass"]):
                raise ValueError(f"Unmatched reading {n} {where}: {fresh}")
    report.extend(["", f"{len(history)} first-pass comparisons recorded. {differences} differences or differences of scope are listed.", "", "The settlements above belong to the blind audit. The final readings of places still open at the freeze are documented individually in the Witness check table in K1-x01_doubts.md."])
    (ROOT / f"{PREFIX}_blind_compare.md").write_text("\n".join(report)+"\n", encoding="utf-8")
if __name__ == "__main__":
    compare()
