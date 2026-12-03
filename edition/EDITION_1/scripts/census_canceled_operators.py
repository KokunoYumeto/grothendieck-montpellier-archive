#!/usr/bin/env python3
"""Inventory specified operator/underbrace constructs inside source cancellations.

Counts and bounds describe the current source, before presentation projection;
they do not claim that the corresponding glyphs are visible in a PDF.
"""
from __future__ import annotations

import argparse
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from archive_walker import occurrences, group_end, CMD
from census_deleted_alignments import alignment_ranges, fit_ranges

TARGETS = {"varinjlim", "varprojlim", "underbrace"}


def skip_space(text, pos):
    while pos < len(text):
        if text[pos].isspace():
            pos += 1
        elif text[pos] == "%":
            end = text.find("\n", pos)
            pos = len(text) if end < 0 else end + 1
        else:
            break
    return pos


def token_end(text, pos):
    pos = skip_space(text, pos)
    if pos >= len(text):
        return pos
    if text[pos] == "{":
        end = group_end(text, pos)
        if end < 0:
            raise ValueError(f"Unbalanced argument at offset {pos}")
        return end + 1
    match = CMD.match(text, pos)
    return match.end() if match else pos + 1


def construct_end(text, start, macro):
    end = start + len(macro) + 1
    if macro == "underbrace":
        end = token_end(text, end)
    while True:
        pos = skip_space(text, end)
        limit = re.match(r"\\(?:limits|nolimits|displaylimits)(?![A-Za-z])", text[pos:])
        if limit:
            end = pos + limit.end()
            continue
        if pos < len(text) and text[pos] in "_^":
            end = token_end(text, pos + 1)
            continue
        return end


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pages", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    rows, errors = [], []
    files, counts, outside, unbraced_candidates = 0, Counter(), Counter(), []
    for path in sorted(args.pages.rglob("*.tex")):
        files += 1
        text = path.read_text()
        if not any("\\" + macro in text for macro in TARGETS):
            continue
        collected = []
        try:
            nodes = occurrences(text, collected)
            alignments, fits = alignment_ranges(text), fit_ranges(text)
            cancellations = [n for n in nodes if n["macro"] in ("deleted", "xout")]
            marks = [n for n in nodes if n["macro"] in ("unsure", "illegible")]
            brace_cancellation_starts = {n["start"] for n in cancellations}
            # Also describe a single-token deletion if it is literally one of
            # the target commands. It is a structural edge case, not assumed
            # to be a correctly rendered mathematical argument.
            for kind, name, start, math, inside in collected:
                if kind == "cmd" and name in ("deleted", "xout") and start not in brace_cancellation_starts:
                    argstart = skip_space(text, start + len(name) + 1)
                    match = CMD.match(text, argstart)
                    if match and match[1] in TARGETS:
                        rec = {"macro": name, "start": start, "end": match.end(),
                               "line": text.count("\n", 0, start) + 1,
                               "mode": "math" if math else "text", "inside": inside,
                               "arg": match[0], "unbraced": True}
                        cancellations.append(rec)
                        unbraced_candidates.append({"file": str(path.relative_to(args.pages)),
                                                    "line": rec["line"], "source": text[start:match.end()]})
            for kind, macro, start, math, inside in collected:
                if kind != "cmd" or macro not in TARGETS:
                    continue
                counts[macro] += 1
                end = construct_end(text, start, macro)
                containing = sorted([n for n in cancellations if n["start"] < start < n["end"]],
                                    key=lambda n: n["start"])
                if not containing:
                    outside[macro] += 1
                    continue
                outer, nearest = containing[0], containing[-1]
                within_marks = [n for n in marks if start <= n["start"] and n["end"] <= end]
                over_marks = [n for n in marks if n["start"] < start and end <= n["end"]]
                envs = [(s, e, env) for s, e, env in alignments if s <= start < e]
                aligned = min(envs, key=lambda r: r[1] - r[0]) if envs else None
                relative = path.relative_to(args.pages)
                rows.append({
                    "file": str(relative), "page": path.stem, "language": relative.parts[0],
                    "construct": macro, "line": text.count("\n", 0, start) + 1,
                    "start_offset": start, "end_offset": end,
                    "mode": "math" if math else "text", "inside": ";".join(inside),
                    "outer_macro": outer["macro"], "outer_mode": outer["mode"],
                    "outer_line": outer["line"], "outer_start_offset": outer["start"],
                    "outer_end_offset": outer["end"], "enclosing_deletion_depth": len(containing),
                    "nearest_macro": nearest["macro"], "nearest_mode": nearest["mode"],
                    "nearest_line": nearest["line"], "nearest_start_offset": nearest["start"],
                    "nearest_end_offset": nearest["end"],
                    "construct_fully_inside_nearest_scope": end <= nearest["end"],
                    "unbraced_target_cancellation": any(n.get("unbraced") for n in containing),
                    "within_aligned": bool(aligned), "aligned_environment": aligned[2] if aligned else "",
                    "aligned_start_offset": aligned[0] if aligned else "",
                    "aligned_end_offset": aligned[1] if aligned else "",
                    "aligned_line": text.count("\n", 0, aligned[0]) + 1 if aligned else "",
                    "unsure_marks_in_construct": sum(n["macro"] == "unsure" for n in within_marks),
                    "illegible_marks_in_construct": sum(n["macro"] == "illegible" for n in within_marks),
                    "enclosing_uncertainty_marks": len(over_marks),
                    "outer_total_marks": sum(outer["start"] < n["start"] and n["end"] <= outer["end"] for n in marks),
                    "enclosing_fit": ";".join(kind for s, e, kind in fits if s < start and end <= e),
                    "source_sha256": hashlib.sha256(text.encode()).hexdigest(),
                    "construct_sha256": hashlib.sha256(text[start:end].encode()).hexdigest(),
                    "source": text[start:end],
                    "outer_scope_excerpt": text[outer["start"]:min(outer["end"], outer["start"] + 220)],
                    "nearest_cancellation_source": text[nearest["start"]:nearest["end"]],
                })
        except Exception as exc:
            errors.append({"file": str(path), "error": str(exc)})
    output = args.output
    output.mkdir(parents=True, exist_ok=True)
    scope = "All current FR/EN source files; specified constructs within deleted/xout scopes, before projection, not a PDF visibility claim."
    (output / "CANCELED_OPERATOR_CENSUS.json").write_text(json.dumps({
        "files": files, "scope": scope, "errors": errors, "constructs": rows,
        "unbraced_candidates": unbraced_candidates,
    }, ensure_ascii=False, indent=2) + "\n")
    fields = [key for key in rows[0] if key not in ("source", "outer_scope_excerpt", "nearest_cancellation_source")] if rows else []
    with (output / "CANCELED_OPERATOR_CENSUS.tsv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, delimiter="\t", lineterminator="\n", extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
    summary = {"files": files, "errors": errors, "source_occurrences_all": dict(counts),
               "source_occurrences_outside_cancellation": dict(outside),
               "canceled_constructs": len(rows), "unique_source_pages": len({r["page"] for r in rows}),
               "canceled_by_construct": dict(Counter(r["construct"] for r in rows)),
               "within_aligned": sum(r["within_aligned"] for r in rows),
               "without_internal_or_enclosing_uncertainty": sum(not (r["unsure_marks_in_construct"] or r["illegible_marks_in_construct"] or r["enclosing_uncertainty_marks"]) for r in rows),
               "unbraced_target_cancellations": unbraced_candidates}
    (output / "CANCELED_OPERATOR_SUMMARY.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary))


if __name__ == "__main__":
    main()
