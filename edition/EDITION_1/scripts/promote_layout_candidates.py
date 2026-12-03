#!/usr/bin/env python3
"""Verify and promote source-local layout repairs, retaining exact edit hunks.

The lexical comparison erases only layout constructs. It is not a new reading
of a scan and does not certify diagram geometry or mathematical correctness.
Both projected forms must have a successful, matching isolated proof.
"""
from pathlib import Path
import argparse
import csv
import hashlib
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from archive_walker import group_end
from mark_projection import annotate


def canonical(text):
    while True:
        match = re.search(r"\\ArchiveFit(?:Math)?\{", text)
        if not match:
            break
        start = match.end() - 1
        end = group_end(text, start)
        text = text[:match.start()] + text[start + 1:end] + text[end + 1:]
    text = re.sub(r"(?<!\\)%[^\n]*", "", text)
    text = re.sub(r"\\(?:begin|end)\{aligned\}", "", text)
    text = re.sub(r"\\emergencystretch\s*=\s*6em", "", text)
    text = re.sub(r"\\hspace\*?\{[^}]*\}", "", text)
    text = re.sub(r"\\(?:noindent|par|allowbreak|begingroup|endgroup|qquad|quad)(?![A-Za-z])", "", text)
    text = re.sub(r"\\[\[\]()$]|\$", "", text)
    text = re.sub(r"\\\\(?:\[[^\]]*\])?", "", text)
    return re.sub(r"[\s{}&]", "", text)


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--candidates", type=Path, required=True)
    parser.add_argument("--pages", type=Path, required=True)
    parser.add_argument("--proof", type=Path, action="append", required=True)
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    rows = []
    for candidate in sorted(args.candidates.rglob("*.tex")):
        relative = candidate.relative_to(args.candidates)
        old_path = args.pages / relative
        old, new = old_path.read_text(), candidate.read_text()
        assert canonical(old) == canonical(new), f"Non-layout lexical change: {relative}"
        row = {"file": "pages/" + relative.as_posix(), "changed": old != new,
               "before_sha256": digest(old), "after_sha256": digest(new),
               "lexical_layout_erasure_equal": True, "proofs": []}
        for form in ("reading", "full"):
            name = relative.parts[0] + "_" + candidate.stem + "_" + form
            choices = [p / name for p in args.proof if (p / name / "result.json").exists()]
            projected, _ = annotate(new, candidate.stem, form)
            matches = [p for p in choices if projected in (p / "test.tex").read_text()]
            assert matches, f"No matching proof: {relative} {form}"
            proof = max(matches, key=lambda p: (p / "result.json").stat().st_mtime_ns)
            result = json.loads((proof / "result.json").read_text())
            log = (proof / "test.log").read_text()
            over = [float(x) for x in re.findall(r"Overfull \\[hv]box \(([\d.]+)pt", log)]
            assert result["status"] == "pass", (relative, form, result["status"])
            assert not [v for v in over if v > 2], (relative, form, over)
            assert "Missing character" not in log, (relative, form, "missing glyph")
            row["proofs"].append({"form": form, "folder": str(proof),
                                  "pdf_sha256": hashlib.sha256((proof / "test.pdf").read_bytes()).hexdigest(),
                                  "style_sha256": hashlib.sha256((proof / "archive.sty").read_bytes()).hexdigest(),
                                  "overfull_over_2pt": 0, "max_overfull_pt": max(over, default=0),
                                  "missing_characters": 0})
        rows.append((row, old_path, candidate, old, new))
    if args.apply:
        with (ROOT / "FIXES.tsv").open("a", encoding="utf-8", newline="") as handle:
            writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
            for row, old_path, candidate, old, new in rows:
                if old == new:
                    continue
                reason = ("Complete-book layout audit: local fit wrappers with a 70-percent lower bound; "
                          "where necessary, paragraph or formula breaks at existing boundaries, suppression "
                          "of indentation before full-width boxes, or local paragraph stretch. All source "
                          "words, mathematical symbols, marks, alternatives and their order survive the "
                          "documented layout-erasure comparison; both projected forms compile without "
                          "overfull boxes above 2pt or missing characters. No scan rereading or proof check.")
                writer.writerow([row["file"], 1, old, new, reason])
                old_path.write_text(new)
                target = ROOT / "pages_changed" / candidate.relative_to(args.candidates)
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(new)
    report = {"scope": "Source-local layout repair; lexical invariant plus actual projected-form compilation.",
              "limitations": "Not a manuscript rereading, diagram-geometric certificate, or mathematical proof check.",
              "applied": args.apply, "candidates": len(rows), "changed": sum(r[0]["changed"] for r in rows),
              "pages": [r[0] for r in rows]}
    output = ROOT / "reports/LAYOUT_ROOT_ROUND2.json"
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"candidates": report["candidates"], "changed": report["changed"], "applied": args.apply}))


if __name__ == "__main__":
    main()
