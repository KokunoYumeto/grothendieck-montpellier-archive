"""Independent lexical command audit of the frozen 290-page tranche.

Consumes TeX escape tokens left-to-right, so the second backslash of a row
break can never be mistaken for the start of a control word. It audits both
page inventories and each aligned raw line; it does not rely on check_pages.
Only audit reports are written. No source or English page is modified.
"""
from collections import Counter, defaultdict
from pathlib import Path
import csv
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "final_work"
REPORT = OUT / "reports"
ASCII_LETTERS = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ@")
GREEK = set("alpha beta gamma delta epsilon varepsilon zeta eta theta vartheta iota kappa varkappa lambda mu nu xi omicron pi varpi rho varrho sigma varsigma tau upsilon phi varphi chi psi omega Gamma Delta Theta Lambda Xi Pi Sigma Upsilon Phi Psi Omega".split())
RELATIONS = set("equiv sim simeq cong approx asymp propto neq ne le leq ge geq ll gg lesssim gtrsim subset subseteq supset supseteq sqsubset sqsubseteq sqsupset sqsupseteq in notin ni owns prec preceq succ succeq parallel nparallel perp mid nmid vdash dashv models bowtie smile frown doteq triangleq coloneqq iff implies to mapsto longmapsto gets leftarrow rightarrow leftrightarrow longleftarrow longrightarrow longleftrightarrow Leftarrow Rightarrow Leftrightarrow Longleftarrow Longrightarrow Longleftrightarrow hookrightarrow hookleftarrow twoheadrightarrow twoheadleftarrow leftharpoonup leftharpoondown rightharpoonup rightharpoondown rightleftharpoons not".split())


def tokenize(text):
    words = []
    symbols = []
    line = 1
    col = 1
    i = 0
    while i < len(text):
        c = text[i]
        if c == "\n":
            line += 1
            col = 1
            i += 1
            continue
        if c == "%":
            end = text.find("\n", i)
            if end < 0:
                break
            col += end - i
            i = end
            continue
        if c != "\\":
            col += 1
            i += 1
            continue
        start = i
        start_col = col
        i += 1
        if i >= len(text):
            symbols.append({"command": "", "line": line, "col": col})
            break
        if text[i] in ASCII_LETTERS:
            j = i
            while j < len(text) and text[j] in ASCII_LETTERS:
                j += 1
            words.append({"command": text[i:j], "line": line, "col": start_col})
            i = j
        else:
            symbols.append({"command": text[i], "line": line, "col": start_col})
            i += 1
        col += i - start
    return words, symbols


def diff(fr, en):
    return {"added": dict(en - fr), "removed": dict(fr - en)}


def main():
    witness = "\\\\some \\sigma \\% \\alpha % \\beta\n\\gamma \\\\[2pt] \\delta"
    assert [x["command"] for x in tokenize(witness)[0]] == ["sigma", "alpha", "gamma", "delta"]
    assert [x["command"] for x in tokenize("\\\\\\sigma")[0]] == ["sigma"]
    frozen = list(csv.DictReader((REPORT / "other_TRANSLATION_FREEZE.tsv").open(), delimiter="\t"))
    assert len(frozen) == 290
    pages = []
    line_diffs = []
    order_diffs = []
    page_diffs = []
    symbol_diffs = []
    greek_relation_sequence_diffs = []
    global_fr = Counter()
    global_en = Counter()
    rowbreak_false_positives = []
    for row in frozen:
        page = row["page"]
        cote = page.split("_scan")[0]
        fpath = ROOT / "archive_work/french" / cote / (page + ".tex")
        epath = OUT / "english_new" / cote / (page + ".tex")
        fb = fpath.read_bytes()
        eb = epath.read_bytes()
        fr = fb.decode()
        en = eb.decode()
        ft, fs = tokenize(fr)
        et, es = tokenize(en)
        fc = Counter(x["command"] for x in ft)
        ec = Counter(x["command"] for x in et)
        global_fr.update(fc)
        global_en.update(ec)
        delta = diff(fc, ec)
        if delta["added"] or delta["removed"]:
            page_diffs.append({"page": page, **delta})
        flines = fr.splitlines()
        elines = en.splitlines()
        assert len(flines) == len(elines), page
        assert fr.endswith("\n") == en.endswith("\n"), page
        fg = defaultdict(list)
        eg = defaultdict(list)
        fsg = defaultdict(list)
        esg = defaultdict(list)
        for token in ft:
            fg[token["line"]].append(token["command"])
        for token in et:
            eg[token["line"]].append(token["command"])
        for token in fs:
            fsg[token["line"]].append(token["command"])
        for token in es:
            esg[token["line"]].append(token["command"])
        for n in range(1, len(flines) + 1):
            fd, ed = Counter(fg[n]), Counter(eg[n])
            d = diff(fd, ed)
            if d["added"] or d["removed"]:
                line_diffs.append({"page": page, "line": n, **d,
                                   "FR": flines[n - 1], "EN": elines[n - 1]})
            elif fg[n] != eg[n]:
                order_diffs.append({"page": page, "line": n,
                                    "FR_commands": fg[n], "EN_commands": eg[n],
                                    "FR": flines[n - 1], "EN": elines[n - 1]})
            gfr = [c for c in fg[n] if c in GREEK | RELATIONS]
            gen = [c for c in eg[n] if c in GREEK | RELATIONS]
            if gfr != gen:
                greek_relation_sequence_diffs.append({"page": page, "line": n, "FR": gfr, "EN": gen})
            sd = diff(Counter(fsg[n]), Counter(esg[n]))
            if sd["added"] or sd["removed"]:
                symbol_diffs.append({"page": page, "line": n, **sd,
                                     "FR": flines[n - 1], "EN": elines[n - 1]})
        for lang, source, true in (("FR", fr, fc), ("EN", en, ec)):
            naive = Counter(re.findall(r"\\([A-Za-z]+)", source))
            surplus = naive - true
            if surplus:
                rowbreak_false_positives.append({"page": page, "language": lang, "naive_surplus": dict(surplus)})
        sha = hashlib.sha256(eb).hexdigest()
        pages.append({"page": page, "French_path": str(fpath.relative_to(ROOT)),
                      "English_path": str(epath.relative_to(OUT)),
                      "French_sha256": hashlib.sha256(fb).hexdigest(),
                      "English_sha256": sha, "freeze_sha_matches": sha == row["English sha256"],
                      "French_commands": dict(sorted(fc.items())),
                      "English_commands": dict(sorted(ec.items())),
                      "Greek_delta": diff(Counter({k: fc[k] for k in GREEK}), Counter({k: ec[k] for k in GREEK})),
                      "relation_delta": diff(Counter({k: fc[k] for k in RELATIONS}), Counter({k: ec[k] for k in RELATIONS})),
                      "French_control_symbols": dict(Counter(x["command"] for x in fs)),
                      "English_control_symbols": dict(Counter(x["command"] for x in es))})
    data = {"scope_pages": len(pages),
            "tokenizer": "TeX escape tokens consumed left-to-right; ASCII letter/@ control words; unescaped comments excluded; rowbreaks are control-symbol tokens.",
            "limits": "Lexical command audit, not a TeX macro expansion or mathematical proof. All observed command-count and command-order discrepancies receive manual contextual review.",
            "page_inventory_diffs": page_diffs, "line_inventory_diffs": line_diffs,
            "line_order_diffs": order_diffs, "naive_regex_surplus": rowbreak_false_positives,
            "control_symbol_line_diffs": symbol_diffs,
            "Greek_relation_line_sequence_diffs": greek_relation_sequence_diffs,
            "globally_new_control_words": {k: v for k, v in global_en.items() if k not in global_fr},
            "global_added_occurrences": dict(global_en - global_fr),
            "global_removed_occurrences": dict(global_fr - global_en), "pages": pages}
    (REPORT / "other_COMMAND_TOKEN_AUDIT.json").write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    (REPORT / "other_COMMAND_TOKEN_CANDIDATES.json").write_text(json.dumps({k: data[k] for k in ("page_inventory_diffs", "line_inventory_diffs", "line_order_diffs", "control_symbol_line_diffs")}, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"pages": len(pages), "page_diffs": len(page_diffs), "line_diffs": len(line_diffs),
                      "order_diffs": len(order_diffs), "freeze_mismatches": sum(not p["freeze_sha_matches"] for p in pages),
                      "Greek_delta_pages": sum(bool(p["Greek_delta"]["added"] or p["Greek_delta"]["removed"]) for p in pages),
                      "relation_delta_pages": sum(bool(p["relation_delta"]["added"] or p["relation_delta"]["removed"]) for p in pages),
                      "added_commands": dict(global_en-global_fr), "removed_commands": dict(global_fr-global_en)}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
