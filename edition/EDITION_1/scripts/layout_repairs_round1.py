#!/usr/bin/env python3
"""Exact local layout repairs prompted by the first complete Book I logs.

No source word, mathematical token, mark, or alternative is removed.  Wide
objects are fitted locally, with the style's70percent gate; two very wide
tables use landscape pages.  Repair decisions are recorded in FIXES.tsv.
"""
from pathlib import Path
import csv
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from archive_walker import occurrences


def transform(page, lang, fn, reason):
    cote = page.split("_scan")[0]
    relative = Path(lang) / cote / (page + ".tex")
    path = ROOT.parent / "work/pages" / relative
    old = path.read_text()
    new = fn(old)
    if old == new:
        return
    # A full page hunk is explicit and replayable; line1 is intentional.
    with (ROOT / "FIXES.tsv").open("a", encoding="utf-8", newline="") as handle:
        csv.writer(handle, delimiter="\t", lineterminator="\n").writerow(
            ["pages/" + relative.as_posix(), 1, old, new, reason])
    path.write_text(new)
    target = ROOT / "pages_changed" / relative
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(new)
    print(relative)


def fit_diagrams(text, indexes=None, landscape=False, array_sep=None):
    choices = [o for o in occurrences(text) if o["macro"] == "diagram" and not o["inside"]]
    for index, obj in reversed(list(enumerate(choices))):
        if indexes is not None and index not in indexes:
            continue
        if "\\ArchiveFit{" in obj["arg"]:
            continue
        inside = obj["arg"]
        if array_sep:
            inside = "{\\setlength\\arraycolsep{" + array_sep + "}" + inside + "}"
        new = "\\diagram{\\ArchiveFit{" + inside + "}}"
        if landscape:
            new = "\\begin{landscape}\n" + new + "\n\\end{landscape}"
        text = text[:obj["start"]] + new + text[obj["end"]:]
    return text


def final_parenthesis(text):
    # This is prose already carried by \text inside a displayed aligned line.
    # It becomes the immediately following paragraph so its alternatives wrap.
    start = text.rfind(" \\text{(\\unsure{")
    if start < 0:
        return text
    from archive_walker import group_end
    opening = text.index("{", start)
    end = group_end(text, opening)
    content = text[opening + 1:end]
    tail = text[end + 1:]
    assert tail.startswith("\n\\end{aligned}\n\\]"), tail[:80]
    prefix = re.sub(r"\\qquad\s*$", "", text[:start])
    return prefix + "\n\\end{aligned}\n\\]\n\\noindent " + content + tail[len("\n\\end{aligned}\n\\]"):]


def main():
    for lang in ("fr", "en"):
        for page in ("36_scan003", "36_scan004"):
            transform(page, lang, lambda s: re.sub(r"(?m)^\\rule\{\\linewidth\}", lambda m: "\\noindent" + m[0], s),
                      "Book I overflow: suppress paragraph indentation before an existing full-line rule; rule and all text unchanged.")
        transform("43_scan164", lang, lambda s: fit_diagrams(s, {0}, array_sep="1.5pt"),
                  "Book I table overflow: reduce empty array padding and fit only this table to the available line, retaining every cell and drawn bracket; local scale is gated at70percent.")
        transform("43_scan165", lang, lambda s: fit_diagrams(s, {0}, landscape=True, array_sep="2pt"),
                  "Book I wide Hom table: landscape leaf and reduced empty column padding, locally fitted with the70percent gate; all cells and marks retained.")
        transform("53_scan005", lang, lambda s: fit_diagrams(s, {0}, landscape=True),
                  "Book I wide devissage diagram: local landscape leaf and bounded fitting preserve every node, arrow, and alternative at readable size.")
        for page in ("53_scan006", "53_scan023", "53_scan026"):
            transform(page, lang, fit_diagrams,
                      "Book I diagram overflow: fit only the existing diagram block, without enlargement and with a70percent lower scale gate.")
        transform("53_scan023", lang, final_parenthesis,
                  "Book I full-form display overflow: the final prose parenthesis already inside text is placed immediately below the display so its unchanged alternatives can wrap.")
        transform("160_scan020", lang,
                  lambda s: s.replace(r"\resizebox{\marginparwidth}{!}{", r"\ArchiveFit{"),
                  "Book I scale audit: a long marginal note is promoted into the body; replace two fixed-margin resizes by local bounded fits to its actual available width, preserving both diagrams.")


if __name__ == "__main__":
    main()
