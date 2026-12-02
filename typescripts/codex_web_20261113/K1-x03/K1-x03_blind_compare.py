"""Compare the independently saved crop readings with the transcribed places.

The alignment file preserves the first-pass excerpt when the page itself has
since been corrected. The last column also checks for the decided excerpt
in the current page. Run from any directory with Python 3.
"""
import csv
import re
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent

# These are the audit differences for which the marked passage subsequently
# gained a candidate or was settled in the witness check.
WITNESS_LINKS = {
    ("33", "slanting note"): ("033.03", "033.04"),
    ("33", "source in parentheses"): ("033.06",),
    ("33", "proof connective"): ("033.08",),
    ("34", "below final estimate"): ("034.18",),
    ("40", "au-dessous du sup, biffé"): ("040.05",),
    ("41", "petits mots devant le groupe long"): ("041.03",),
    ("42", "première suite dans le dual"): ("042.06",),
    ("44", "ajout au crayon en bas à droite"): ("044.19",),
    ("46", "Next word, over horizontal stroke"): ("046.19",),
    ("48", "Cancelled before donnée"): ("048.01",),
    ("48", "Subscript to Kronecker symbol"): ("048.14",),
    ("50", "Small norm reference"): ("050.15",),
}

def plain(text):
    """Compare reading, abstracting from TeX layout; keep content of deletions."""
    text = re.sub(r"%[^\n]*", "", text)
    def clean(s):
        acc = []
        i = 0
        while i < len(s):
            m = re.match(r"\\(unsure|uline|uuline|deleted|inserted|margin|boxed|text|handwritten)\{", s[i:])
            if not m:
                acc.append(s[i])
                i += 1
                continue
            j = i + m.end()
            end, lvl = j, 1
            while end < len(s) and lvl:
                lvl += (s[end] == "{") - (s[end] == "}")
                end += 1
            inner = s[j:end-1]
            if m[1] == "unsure":
                inner = inner.split("|", 1)[0]
            acc.append(clean(inner))
            i = end
        return "".join(acc)
    s = clean(text)
    s = s.replace("\\,", " ").replace("\\!", "").replace("~", " ")
    return re.sub(r"\s+", "", s.replace("$", ""))

def table(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.reader(f, delimiter="\t"))

def compare():
    readings = table(OUT/"K1-x03_blind.tsv")[1:]
    aligned_rows = table(OUT/"K1-x03_blind_alignment.tsv")[1:]
    align = {tuple(r[:2]): r[2:] for r in aligned_rows}
    keys = [tuple(r[:2]) for r in readings]
    if len(align) != len(aligned_rows) or len(set(keys)) != len(keys):
        raise ValueError("A scan and place occurs twice in the reading or alignment table.")
    if set(align) - set(keys):
        raise ValueError("An aligned place is missing from the blind reading.")
    def cell(s, literal=False):
        s = escape(s).replace("|", "&#124;").replace("\n", " ")
        return "<code>"+s+"</code>" if literal else s
    results = []
    checked = 0
    for scan, place, blind in readings:
        if (scan, place) not in align:
            continue
        first, decided, reason = align[scan, place]
        page = (OUT/"pages"/f"K1-x03_1_scan{int(scan):03}.tex").read_text(encoding="utf-8")
        checked += 1
        if plain(blind) != plain(first):
            present = "yes" if plain(decided) in plain(page) else "see witness table"
            results.append([scan, place, blind, first, decided, reason, present])
    lines = ["# Independent crop readings compared with the first transcription", "",
             f"{checked} aligned readings. {len(results)} different readings.", "",
             "The comparison includes words, signs, punctuation and differences in TeX representation. It ignores spacing and editorial wrappers and compares the first candidate in a doubt mark. The first-transcription column gives the excerpt saved before the audit edit. Each decision belongs to that audit. A later witness decision can supersede it. The last column checks whether the preferred excerpt can be found on the current page with the same comparison rules.", "",
             "| Scan | Place in scan | Blind crop reading | First transcription | Decided on crop | Reason | Preferred excerpt found on current page |",
             "|---|---|---|---|---|---|---|"]
    if checked < len(readings):
        lines[3:3] = [f"{len(readings)-checked} blind readings still await alignment.", ""]
    witness = (OUT/"K1-x03_doubts.md").read_text(encoding="utf-8")
    for row in results:
        fields = [cell(s, i in (2,3,4)) for i,s in enumerate(row)]
        for mark in WITNESS_LINKS.get(tuple(row[:2]), ()):
            anchor = "w-"+mark.replace(".", "-")
            if f'id="{anchor}"' in witness:
                fields[-1] += f" · [Final witness decision {mark}](K1-x03_doubts.md#{anchor})"
        lines.append("| "+" | ".join(fields)+" |")
    (OUT/"K1-x03_blind_compare.md").write_text("\n".join(lines)+"\n", encoding="utf-8")
    return len(results)

if __name__ == "__main__":
    print(compare())
