#!/usr/bin/env python3
"""Apply root-authorized N02/N05/N06 and note-only spacing repairs.

No inventory, check-event, mathematical-status or bibliography data edits.
Run once; subsequent calls fail rather than erase the before-state receipt.
"""
from pathlib import Path
import datetime
import hashlib
import json
import re

BOOK = Path(__file__).resolve().parents[1]
REC = BOOK / "records"
OUT = REC / "CH03_N_EDITORIAL_REPAIR_RECEIPT.json"
assert not OUT.exists(), "Preserve the existing immutable repair receipt."

def sha(b):
    return hashlib.sha256(b).hexdigest()

def atomic(path, b):
    q = path.with_suffix(path.suffix + ".editorial-tmp")
    q.write_bytes(b)
    q.replace(path)

at = datetime.datetime.now(datetime.timezone.utc).isoformat()
before = {}
after = {}
diffs = []
master_names = ["INVENTORY.tsv", "CHECK_EVENTS.tsv", "records/INVENTORY_AMENDMENTS.jsonl"]
masters = {n: sha((BOOK / n).read_bytes()) for n in master_names}

edits = {
    "chapters/03_products_parity.tex": [
        ("rational linear combinations; we also\ntake direct summands.",
         "rational linear combinations; we also\ntake finite direct sums and direct summands.", "N02")
    ],
    "chapters/03_chow_finite_criteria.tex": [
        ("$P_\\nu$ in $\\kappa_1,\\ldots,\\kappa_q$, of types $(r_\\nu,d_\\nu)$,\nsuch that",
         "$P_\\nu$ in $\\kappa_1,\\ldots,\\kappa_q$, of types $(r_\\nu,d_\\nu)$,\n\\[\n+ P_\\nu:V^{\\otimes r_\\nu}\\longrightarrow L^{\\otimes d_\\nu},\n+\\]\n+where $r_\\nu$ is the input arity, the number of copies of $V$ on which\n+the expression acts, such that", "N05"),
        ("superspace $F=\\Q^{u\\mid v}$ put $T_r=F^{\\otimes r}$.",
         "superspace\n+\\[\n+ F=\\Q^{u\\mid v}=\\Q^u_{\\mathrm{even}}\\oplus\\Q^v_{\\mathrm{odd}},\n+\\]\n+put $T_r=F^{\\otimes r}$.", "N06"),
        ("\\end{equation}\nA generator in the $m$th summand has bidegree $(m,1)$:",
         "\\end{equation}\n+Thus $R$ is polynomial on its even coordinate generators and exterior\n+on its odd coordinate generators.\n+A generator in the $m$th summand has bidegree $(m,1)$:", "N06")
    ],
}
# Remove patch-format continuation markers inside the literal replacement strings.
edits = {k: [(a, b.replace("\n+", "\n"), n) for a,b,n in v] for k,v in edits.items()}

for name, replacements in edits.items():
    p = BOOK / name
    b = p.read_bytes(); before[name] = b
    text = b.decode("utf-8")
    for old, new, note_id in replacements:
        assert text.count(old) == 1, (name, note_id, "expected one exact source")
        line = text[:text.index(old)].count("\n") + 1
        text = text.replace(old, new, 1)
        diffs.append({"file": name, "note": note_id, "before_line": line,
                      "old": old, "new": new})
    after[name] = text.encode("utf-8")

bibname = "TOME_references.bib"
bib = (BOOK / bibname).read_bytes(); before[bibname] = bib
text = bib.decode("utf-8")
spans = []
for m in re.finditer(r"(?im)^\s*note\s*=\s*\{", text):
    start = m.end(); depth = 1; end = start
    while depth and end < len(text):
        if text[end] in "{}" and (end == 0 or text[end - 1] != "\\"):
            depth += 1 if text[end] == "{" else -1
        end += 1
    assert depth == 0
    spans.append((start, end - 1))

def spacing(s):
    # Insert whitespace only. Numbers, punctuation, edition data, URLs and keys survive.
    words = (r"Theorems?|Lemmas?|Propositions?|Corollar(?:y|ies)|Definitions?|"
             r"Remarks?|[Ss]ections?|[Tt]ag|[Ee]quations?|[Ff]ormulas?|Appendix")
    s = re.sub(r"\b(" + words + r")(?=[0-9(])", r"\1 ", s)
    s = re.sub(r"\b(pp?\.?)(?=\d)", r"\1 ", s)
    s = re.sub(r"\b(opened|dated|and|preceding|failed)(?=\d)", r"\1 ", s)
    months = "January|February|March|April|May|June|July|August|September|October|November|December"
    s = re.sub(r"(?<=\d)(?=(?:" + months + r"))", " ", s)
    s = re.sub(r"(" + months + r")(?=\d)", r"\1 ", s)
    s = s.replace("arXivv3", "arXiv v3")
    s = s.replace("Expos{\\'e}XV", "Expos{\\'e} XV")
    s = s.replace("Th{\\'e}or{\\`e}me2.1", "Th{\\'e}or{\\`e}me 2.1")
    # Named cited-author/year strings are prose here, not citation keys.
    s = s.replace("Nagel2004", "Nagel 2004").replace("Griffiths1969", "Griffiths 1969")
    return s

bib_changes = []
for start,end in reversed(spans):
    old = text[start:end]; new = spacing(old)
    if new != old:
        assert re.sub(r"\s", "", old) == re.sub(r"\s", "", new)
        bib_changes.append({"before_line": text[:start].count("\n") + 1,
                            "old_note": old, "new_note": new})
        text = text[:start] + new + text[end:]
after[bibname] = text.encode("utf-8")
assert re.sub(rb"\s", b"", bib) == re.sub(rb"\s", b"", after[bibname])
assert re.findall(rb"\d+", bib) == re.findall(rb"\d+", after[bibname])

history = REC / "HISTORY_CH03_BEFORE_N_EDITORIAL_REPAIR"
assert not history.exists()
history.mkdir()
for name,b in before.items():
    (history / Path(name).name).write_bytes(b)
for name,b in after.items():
    atomic(BOOK / name, b)

postmasters = {n: sha((BOOK / n).read_bytes()) for n in master_names}
assert postmasters == masters
receipt = {
    "applied_utc": at,
    "approval": "Root explicitly authorized three strictly editorial N02/N05/N06 chapter clarifications and note-only bibliography locator spacing; no new proof events/status changes.",
    "scope": "Definition/notation clarity and insertion of whitespace only; no mathematical scope changed.",
    "chapter_changes": diffs,
    "bibliography_note_changes": list(reversed(bib_changes)),
    "changed_note_fields": len(bib_changes),
    "bibliography_nonwhitespace_identical": True,
    "bibliography_exact_number_sequence_identical": True,
    "before_sha256": {n:sha(b) for n,b in before.items()},
    "after_sha256": {n:sha(b) for n,b in after.items()},
    "masters_before_after_unchanged": masters,
    "untouched_root_owned_chapters": ["chapters/03_diagonal_graphs.tex", "chapters/03_nilpotence_kuga_satake.tex"],
    "source_snapshot_directory": str(history.relative_to(BOOK)),
    "program_sha256": sha(Path(__file__).read_bytes()),
}
atomic(OUT, (json.dumps(receipt, ensure_ascii=False, indent=2) + "\n").encode())
print(json.dumps({"receipt":str(OUT), "receipt_sha256":sha(OUT.read_bytes()),
                  "chapter_clarifications":len(diffs), "changed_note_fields":len(bib_changes),
                  "after_sha256":receipt["after_sha256"], "masters_unchanged":True}, indent=2))
