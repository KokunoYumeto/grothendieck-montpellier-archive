#!/usr/bin/env python3
"""Inventory the supplied statement-only Lean corpus without certifying it.

Usage: python code/alpoge/audit_declarations.py INPUT_DIRECTORY OUTPUT_TSV
This is a lexical audit. It does not invoke Lean or inspect elaborated terms.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import re
from pathlib import Path


def remove_comments(text: str) -> str:
    # Preserve newlines and offsets. Lean permits nested block comments.
    out = list(text)
    depth = 0
    quoted = False
    i = 0
    while i < len(text):
        if depth:
            if text[i:i+2] == "/-":
                depth += 1
                out[i:i+2] = "  "
                i += 2
            elif text[i:i+2] == "-/":
                depth -= 1
                out[i:i+2] = "  "
                i += 2
            else:
                if text[i] != "\n":
                    out[i] = " "
                i += 1
        elif quoted:
            if text[i] == "\\":
                i += 2
            elif text[i] == '"':
                quoted = False
                i += 1
            else:
                i += 1
        elif text[i] == '"':
            quoted = True
            i += 1
        elif text[i:i+2] == "/-":
            depth = 1
            out[i:i+2] = "  "
            i += 2
        elif text[i:i+2] == "--":
            end = text.find("\n", i)
            if end < 0:
                end = len(text)
            out[i:end] = " " * (end-i)
            i = end
        else:
            i += 1
    if depth:
        raise ValueError("Unclosed block comment")
    return "".join(out)


def line_at(text: str, pos: int) -> int:
    return text.count("\n", 0, pos) + 1


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    rows = []
    for path in sorted(args.input.glob("*.lean")):
        data = path.read_bytes()
        text = data.decode("utf-8")
        cleaned = remove_comments(text)
        statement = re.search(r"^\s*def Statement\s*:\s*Prop", cleaned, re.M)
        theorem = re.search(r"^\s*theorem statement\s*:\s*Statement", cleaned, re.M)
        # Leading whitespace may include a newline; locate the declaration keyword.
        statement_line = line_at(cleaned, cleaned.find("def", statement.start())) if statement else ""
        theorem_line = line_at(cleaned, cleaned.find("theorem", theorem.start())) if theorem else ""
        counts = {word: len(re.findall(r"\b" + word + r"\b", cleaned))
                  for word in ("sorry", "admit", "axiom")}
        declarations = re.findall(r"^\s*(theorem|lemma)\s+([A-Za-z0-9_'.]+)", cleaned, re.M)
        rows.append({
            "file": path.name,
            "sha256": hashlib.sha256(data).hexdigest(),
            "bytes": len(data),
            "lines": len(text.splitlines()),
            "statement_definition_line": statement_line,
            "theorem_declaration_line": theorem_line,
            "sorry_tokens": counts["sorry"],
            "admit_tokens": counts["admit"],
            "axiom_tokens": counts["axiom"],
            "theorem_lemma_declarations": len(declarations),
            "literal_final_admission": bool(re.search(r"theorem statement\s*:\s*Statement\s*:=\s*sorry", cleaned)),
            "formal_check_in_this_run": "not run; lexical audit only",
            "mathematical_input_policy": "external theorem under the user's explicit premise",
        })
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)
    assert len(rows) == 41
    assert all(r["sorry_tokens"] == 1 and r["theorem_lemma_declarations"] == 1
               and r["literal_final_admission"] for r in rows)
    print(f"{len(rows)} files; {sum(r['lines'] for r in rows)} lines; "
          f"{sum(r['sorry_tokens'] for r in rows)} admitted statement declarations.")
    print("No proof compilation or kernel certificate was attempted or inferred.")


if __name__ == "__main__":
    main()
