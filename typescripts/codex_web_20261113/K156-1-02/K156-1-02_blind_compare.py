"""Recheck the ink-first record, first-pass alignments and delivered pages with Python 3."""
import csv
import re
from pathlib import Path
import unicodedata

out = Path(__file__).resolve().parent
tag = "K156-1-02"

def norm(s):
    s = unicodedata.normalize("NFC", s)
    pattern = re.compile(r"\\unsure\{((?:[^{}]|\{[^{}]*\})*)\}")
    s = pattern.sub(lambda m: m[1].split("|")[0], s)
    s = re.sub(r"\\(?:deleted|inserted|uline|uuline|underline|mathrm|text|textnormal|mathit|displaystyle)(?![a-zA-Z])", "", s)
    s = re.sub(r"\\(?:,|;|!|:|quad\b|qquad\b)", "", s)
    s = re.sub(r"\\ne(?![a-zA-Z])", r"\\neq", s)
    return re.sub(r"[\s{}$]", "", s)

def occurs(snippet, body):
    remaining = norm(body)
    for part in snippet.split(" § "):
        p = norm(part)
        idx = remaining.find(p)
        if idx < 0: return False
        remaining = remaining[idx+len(p):]
    return True

def read(name):
    with (out / name).open(encoding="utf-8",newline="") as file:
        return list(csv.reader(file, delimiter="\t"))[1:]

def page(n):
    return (out / "pages" / f"{tag}_156-1_scan{int(n):03}.tex").read_text(encoding="utf-8")

def md(s):
    return s.replace("|",r"\|").replace("\n"," ")

FINAL_NOTES = {
    ("18","defining disjunction"): "Cross-page comparison with scan 19 put x first and retained a. The witness did not resolve the letter.",
    ("22","set factor"): "The witness check added plain E, after the calligraphic E and epsilon.",
    ("22","second map"): "The later occurrence uses the first candidate from the factor above.",
    ("23","bottom of margin"): "Une was resolved on the rotated detail during the witness check. The preceding word is still open.",
    ("23","transition"): "The witness check added On a donc after the two earlier readings.",
    ("24","qualifying block"): "The witness check added a Fraktur P after the calligraphic and plain P.",
    ("24","boundary"): "The later, subscripted P uses the first candidate from the definition.",
    ("25","choice"): "Fraktur P was added as a third alphabet candidate at this page's first occurrence."
}

def compare():
    blind = read(tag+"_blind.tsv")
    aligned = {(n,k):(a,b,kind,reason) for n,k,a,b,kind,reason in read("blind_alignment.tsv")}
    lines = ["# Blind comparison", "", "Blind records were saved from the images before reopening each page. First-pass spans were checked while the original still existed. The last column records the return to the ink. Spaces, math wrappers and the first-candidate doubt styling are disregarded for the lookup; § separates discontiguous parts. Layout alignments preserve spatial readings that do not serialize in visual reading order.", "", "| Scan | Crop or place | Blind | Page at comparison | Decision on the ink |", "|---|---|---|---|---|"]
    revisions = read("reading_revisions.tsv") if (out/"reading_revisions.tsv").exists() else []
    versions = {}
    for scan in sorted({n for n,k,r in blind}):
        body = page(scan)
        stages = {}
        for phase in ("witness","notation","audit"):
            if phase == "audit":
                stages["audited"] = body
            for n,p,index,before,after,reason in reversed(revisions):
                if n != scan or p != phase:
                    continue
                i = int(index)
                if body[i:i+len(after)] != after:
                    raise ValueError(f"{scan}: revision no longer aligned at {i}")
                body = body[:i]+before+body[i+len(after):]
        versions[scan] = (body,stages["audited"])
    changes = layouts = 0
    for n,k,r in blind:
        a,b,kind,reason = aligned[n,k]
        original,audited = versions[n]
        if not occurs(b,audited) or (revisions and not occurs(a,original)):
            raise ValueError(f"{n} {k}: first or settled span is absent")
        if kind == "different":
            changes += 1
            later = FINAL_NOTES.get((n,k))
            if later:
                reason += " " + later
            lines.append("| "+" | ".join(map(md,[n,k,r,a,reason]))+" |")
        if kind == "layout": layouts += 1
    lines += ["",f"{len(blind)} blind entries; {changes} reading differences and {layouts} layout alignments. All first-pass and audited spans were verified against the page files by replaying the recorded revisions in reverse."]
    (out / (tag+"_blind_compare.md")).write_text("\n".join(lines)+"\n", encoding="utf-8")
    print(lines[-1])

if __name__ == "__main__": compare()
