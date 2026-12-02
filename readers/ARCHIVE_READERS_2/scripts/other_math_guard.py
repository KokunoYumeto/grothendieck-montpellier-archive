"""Preserve every mathematical token inside the 290 pages' diplomatic marks.

This supplements the supplied checker without modifying it. It keeps mark
contents, Latin letters, indices, and numerals. Text-wrapper prose is ignored
only by a mode-aware projection that still descends into its explicit math.
Candidate differences always require a separate contextual disposition.
"""
from pathlib import Path
from collections import Counter
import csv
import hashlib
import json
import re

from build_readers import Annotator, group_end, TEXTARGS, BOXARGS, MATHARGS, MATHENVS, KINDS

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "final_work"
REPORT = OUT / "reports"
MARKS = {"unsure", "deleted", "inserted"}
COMMAND = re.compile(r"\\([A-Za-z@]+|.)", re.S)


def bare_math(s):
    """Broad candidate rule, not a certificate that the content is mathematics."""
    if not s.strip():
        return False
    s = re.sub(r"\\[A-Za-z@]+", "", s)
    words = re.findall(r"[A-Za-zÀ-öø-ÿ]+", s)
    return all(len(w) <= 1 or w in {"Hom", "Aut", "Isom", "Spec", "Ker", "Im", "dim", "id", "End", "Ext", "Tor"} for w in words)


def project(t, math=False):
    """Return an ordered token list; never delete diplomatic-marker arguments."""
    out = []
    i = 0
    envs = []
    while i < len(t):
        c = t[i]
        if c == "%":
            n = t.find("\n", i)
            i = len(t) if n < 0 else n + 1
            continue
        if c.isspace():
            i += 1
            continue
        if c == "$":
            tok = "$$" if t[i:i+2] == "$$" else "$"
            out.append(tok)
            math = not math
            i += len(tok)
            continue
        if c == "{":
            z = group_end(t, i)
            child = project(t[i+1:z], math)
            out.extend((["{"] + child + ["}"]) if math else child)
            i = z + 1
            continue
        if c != "\\":
            if math:
                out.append(c)
            i += 1
            continue
        m = COMMAND.match(t, i)
        if not m:
            if math:
                out.append(c)
            i += 1
            continue
        cmd, token = m[1], m[0]
        end = m.end()
        if cmd in {"[", "("}:
            out.append(token)
            math = True
            i = end
            continue
        if cmd in {"]", ")"}:
            out.append(token)
            math = False
            i = end
            continue
        j = end
        while j < len(t) and t[j].isspace():
            j += 1
        if cmd in {"begin", "end"} and j < len(t) and t[j] == "{":
            z = group_end(t, j)
            env = t[j+1:z]
            previous = math
            if cmd == "begin":
                envs.append((env, math))
                if env in MATHENVS:
                    math = True
                elif env in {"tikzpicture", "tabular", "minipage"}:
                    math = False
            elif envs:
                _, math = envs.pop()
            if previous or math:
                out.extend([token, "{" + env + "}"])
            i = z + 1
            continue
        if cmd in BOXARGS:
            k = j
            def options(k):
                while True:
                    while k < len(t) and t[k].isspace():
                        k += 1
                    if k >= len(t) or t[k] != "[":
                        return k
                    depth = 1
                    k += 1
                    while k < len(t) and depth:
                        if t[k] == "{":
                            k = group_end(t, k) + 1
                            continue
                        if t[k] == "[": depth += 1
                        elif t[k] == "]": depth -= 1
                        k += 1
            k = options(k)
            valid = True
            for _ in range(BOXARGS[cmd]):
                if k >= len(t) or t[k] != "{":
                    valid = False
                    break
                k = options(group_end(t, k) + 1)
            if valid and k < len(t) and t[k] == "{":
                z = group_end(t, k)
                child = project(t[k+1:z], False)
                if math:
                    out.extend([token, "TEXT{"] + child + ["}"])
                else:
                    out.extend(child)
                i = z + 1
                continue
        if j < len(t) and t[j] == "{" and cmd in set(TEXTARGS) | set(MATHARGS) | set(KINDS):
            z = group_end(t, j)
            child_math = (cmd in MATHARGS) if cmd in set(TEXTARGS) | set(MATHARGS) else math
            child = project(t[j+1:z], child_math)
            if math:
                out.extend([token, "TEXT{" if cmd in TEXTARGS else "{"] + child + ["}"])
            else:
                out.extend(child)
            i = z + 1
            continue
        if math:
            out.append(token)
        i = end
    return out


def lexical_marks(text):
    """Linear escape scan also sees marks inside manuscript-page labels."""
    out = []
    i = 0
    while i < len(text):
        if text[i] == "%":
            n = text.find("\n", i)
            i = len(text) if n < 0 else n + 1
            continue
        if text[i] != "\\":
            i += 1
            continue
        m = COMMAND.match(text, i)
        if not m:
            i += 1
            continue
        cmd = m[1]
        j = m.end()
        if cmd in MARKS:
            while j < len(text) and text[j].isspace(): j += 1
            if j < len(text) and text[j] == "{":
                z = group_end(text, j)
                out.append({"macro": cmd, "line": text.count("\n", 0, i)+1, "raw": text[j+1:z]})
            else:
                out.append({"macro": cmd, "line": text.count("\n", 0, i)+1, "unbraced": True, "raw": text[j:j+60]})
        i = m.end()
    return out


def main():
    frozen = list(csv.DictReader((REPORT / "other_TRANSLATION_FREEZE.tsv").open(), delimiter="\t"))
    assert len(frozen) == 290
    mapping_file = REPORT / "other_MATH_MARK_ALIGNMENT.json"
    mappings = json.loads(mapping_file.read_text()) if mapping_file.exists() else {}
    all_records = []
    candidates = []
    extras = []
    errors = []
    hashes = []
    math_mode_count = 0
    tested = 0
    for row in frozen:
        page = row["page"]
        cote = page.split("_scan")[0]
        data = {}
        for language, base in (("FR", ROOT / "archive_work/french"), ("EN", OUT / "english_new")):
            path = base / cote / (page + ".tex")
            text = path.read_text()
            an = Annotator(page, text, language)
            an.walk(text)
            records = [x for x in an.raw_records if x["macro"] in MARKS]
            data[language] = {mappings.get(x["source_id"], x["source_id"]) if language == "EN" else x["source_id"]:x for x in records}
            lex = lexical_marks(text)
            parsed = Counter((x["macro"], x["line"], x["raw"]) for x in records)
            extra = []
            for x in lex:
                key = (x["macro"], x["line"], x["raw"])
                if parsed[key]:
                    parsed[key] -= 1
                else:
                    extra.append(x)
            data[language + "_extra"] = extra
            if language == "EN":
                sha = hashlib.sha256(path.read_bytes()).hexdigest()
                hashes.append({"page": page, "English_sha256": sha, "freeze_sha_matches": sha == row["English sha256"]})
        if set(data["FR"]) != set(data["EN"]):
            errors.append({"page": page, "error": "FR/EN IDs differ after explicit alignment"})
        for sid, fr in data["FR"].items():
            if sid not in data["EN"]: continue
            en = data["EN"][sid]
            if fr["math"] or en["math"]: math_mode_count += 1
            fproj = project(fr["raw"], fr["math"] or bare_math(fr["raw"]))
            eproj = project(en["raw"], en["math"] or bare_math(en["raw"]))
            if fproj or eproj:
                tested += 1
                d = {"source_id": sid, "page": page, "macro": fr["macro"],
                     "French_line": fr["line"], "English_line": en["line"],
                     "English_ordinal_id": en["source_id"],
                     "French_math_mode": fr["math"], "English_math_mode": en["math"],
                     "French": fr["raw"], "English": en["raw"],
                     "French_projected": fproj, "English_projected": eproj,
                     "identical": fproj == eproj}
                all_records.append(d)
                if fproj != eproj: candidates.append(d)
        fextra, eextra = data["FR_extra"], data["EN_extra"]
        extras.append({"page": page, "FR": fextra, "EN": eextra, "identical": fextra == eextra})
    report = {"pages": 290, "scope": "All unsure/deleted/inserted records; explicit nested math and bare symbolic alternatives included.",
              "math_mode_records": math_mode_count, "projected_records_compared": tested,
              "candidates": candidates, "lexical_extra_marks": [x for x in extras if x["FR"] or x["EN"]],
              "all_records": all_records, "hashes": hashes, "errors": errors,
              "explicit_English_to_French_alignment": mappings}
    (REPORT / "other_MATH_MARK_GUARD.json").write_text(json.dumps(report, ensure_ascii=False, indent=2)+"\n")
    (REPORT / "other_MATH_MARK_CANDIDATES.json").write_text(json.dumps(candidates, ensure_ascii=False, indent=2)+"\n")
    print(json.dumps({"pages": 290, "math_mode_records": math_mode_count, "projected_records": tested,
                      "candidates": len(candidates), "extra_mark_pages": len(report["lexical_extra_marks"]),
                      "extra_marks_identical": all(x["identical"] for x in extras), "errors": errors}, indent=2))


if __name__ == "__main__":
    main()
