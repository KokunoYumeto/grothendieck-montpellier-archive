"""Adopt reviewed credits and promote the actually inspected partial PDFs."""
from pathlib import Path
from datetime import datetime, timezone
import csv
import hashlib
import json
import shutil

A = Path(__file__).resolve().parents[1]
R = A / "records/C5_root/f61"
D = A / "records/C5_workers/a_source_map/f61_monograph_review/registry_supplement"
BUILD = A / "records/C5_A_build"
IDENTITY = "GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root"

def sha(path):
    with Path(path).open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()

def read(path):
    return json.loads(path.read_text())

def rows(path):
    with path.open(newline="") as f:
        r = csv.DictReader(f, delimiter="\t")
        return r.fieldnames, list(r)

review = read(D / "REGISTRY_SUPPLEMENT_REVIEW.json")
assert sha(D / "REGISTRY_SUPPLEMENT_REVIEW.json") == "402b77a41331d0a30d436a255879e6300ac232ed9c3b652c675a4b7669cbeaab"
proposals = {"PROVENANCE.tsv": ("PROVENANCE_F61_COMPLETE_PROPOSED.tsv", "9a14a736499e5fc05ed6bdaa79e73018deadee6110b9c1eb7f5edb491000754f", 9),
             "LITERATURE.tsv": ("LITERATURE_F61_PROPOSED.tsv", "e8f20caf87e10e68e4d8bcb9d81a659a8339f8b41640eee05262c100d3312ff7", 7)}
for name, (proposal, digest, count) in proposals.items():
    assert sha(D / proposal) == digest
    assert sha(A / name) == review["before_canonical_observation"][name]["sha256"]
    h, rr = rows(D / proposal)
    assert h == review["before_canonical_observation"][name]["header"]
    assert len(rr) == count
ph, pr = rows(D / proposals["PROVENANCE.tsv"][0])
oldh, old = rows(D.parent / "PROVENANCE_STRICT_USES_PROPOSED.tsv")
assert len(old) == 7 and len(pr) == 9 and pr[0]["statement"] == "paper"
for a, b in zip(old, pr[1:8]):
    for k in ["role", "names", "sources", "locators", "read"]:
        assert a[k] == b[k]
    assert b["new_and_whose"].startswith(a["new_and_whose"])
for row in pr:
    assert all("GPT" not in row[k] and "C5A" not in row[k] for k in ["names", "sources", "locators"])
    assert row["checked_at"] and "a_source_map" in row["checked_by"]
binding = read(R / "FIRST_ARITHMETIC_REGISTRY_BINDING.json")
for item in binding["changed_or_added_rows"]:
    expected = item["kind"].title() + " " + item["theorem_number"] + " [" + item["label"] + "]"
    assert any(p["statement"] == expected for p in pr)
freeze = read(BUILD / "SOURCE_FREEZE_attempt5.json")
assert all(sha(A / p) == h for p, h in freeze["source_hashes"].items())
public = read(BUILD / "REVIEW_attempt5_review1/ROOT_PUBLIC_ACTUAL_VISUAL_REVIEW.json")
reader_path = A / "records/C5_workers/a_fresh/f61/reader_visual_review_01/VISUAL_REVIEW_RECEIPT.json"
assert sha(reader_path) == "2832b81b05d8b3f128d08af68d18e24c7b9f952ba6d7e6445dc86bd7ca0912c6"
reader = read(reader_path)
assert public["actual_images_opened_and_inspected"] == reader["actual_successful_image_openings"] == 18
assert public["accepted_for_current_partial_draft"] and reader["visual_acceptance"]["accepted_for_this_render"]
assert all(p["actually_viewed"] for p in reader["pages"])
assert reader["visual_acceptance"]["blocking_visual_defects_observed"] == 0
now = datetime.now(timezone.utc).isoformat()
copies = []
for edition, visual in [("TOME", public), ("TOME_WITH_HIS_TEXT", reader)]:
    pdf = Path(visual["pdf"])
    assert sha(pdf) == visual["pdf_sha256"]
    for src, dst in [(pdf, A / (edition + ".pdf")),
                     (BUILD / (edition + "_attempt5_support") / (edition + ".log"), A / (edition + ".log"))]:
        assert src.is_file() and not dst.exists()
        shutil.copy2(src, dst)
        assert sha(src) == sha(dst)
        copies.append({"source": str(src.relative_to(A)), "destination": dst.name,
                       "bytes": dst.stat().st_size, "sha256": sha(dst)})
for name, (proposal, digest, count) in proposals.items():
    shutil.copyfile(D / proposal, A / name)
    assert sha(A / name) == digest

report = f"""\n\n## {now}: first arithmetic section, registries and rendered PDFs

The current partial draft has five numbered proved statements and five proof anchors, in both editions: Lemma 1.1 on printed page 5; Theorem 1.2 on page 7; Lemma 1.3 on page 9; Theorem 1.4 and Lemma 1.5 on page 11. The native F61 source occurrence is preserved and bound to Theorem 1.4. Four new auxiliary inventory identities do not mean four additional inherited gap closures. There are now 10,431 inventory rows, five proved and 10,426 unassessed, and 21 actual check-event rows. The source and received histories of every other row are unchanged.

The canonical provenance table has nine rows, covering all five printed statements and the current paper scope. Its statement names/numbers come from both actual auxiliary files. Seven earlier human-use rows retain their human fields and reading scopes exactly. The bibliography ledger has five verified human references at their bounded actual reading scopes, and two explicitly marked earlier AI records. The five printed compound statements are tier (d); printed-scope counts are (a) 0, (b) 0, (c) 0, (d) 5. Their named human interfaces were accessed directly, as the individual records specify. This is not a classification of the 10,426 unassessed input rows. There is no tier-(c) printed entry, and no printed entry rests on AI material as human provenance. No exhaustive novelty claim is made.

Attempt 1 produced no PDF because the driver-imposed absolute-read restriction prevented the Lua font loader from opening its installed data file. The ordinary TeX read policy was restored while retaining no-shell-escape, restrictive output access, exact input hashes and unsuppressed diagnostics. Attempt 2 public output had five overfull boxes, four exceeding 2 pt; the reader output had none. The ordinary line-breaking repair removed those problems. Current attempt 5 has zero overfull boxes, zero missing characters, zero undefined references, zero bibliographic warnings and zero rerun requests in both editions. Both source freezes and all thirteen canonical inputs remain exact. A nonblocking underfull heading line and the reader epstopdf shell-escape notice remain recorded, not suppressed.

The automated audit checked all 18 physical pages, 94 anchors and 93 internal links in each edition. Root actually viewed all 18 public pages, and the separate a_fresh reviewer actually viewed all 18 reader pages. Earlier truncated multi-image attempts were credited zero. The long subsection heading has visibly expanded spacing; equation (1.60) is close to its number, without observed overlap. Neither was a blocking visual defect. Both exact PDFs are now at the tome root beside their exact logs. This promotes the checked partial draft only; it does not admit the unfinished arithmetic chapter, complete the tome, or supply a whole-tome referee reading.

The corrected abstract explicitly includes the commutator and finite-kernel assumptions. The algebraic averaged-coordinate correction is now printed as Lemma 1.5, with the older literal coordinate credited separately and its unproved tangential identification excluded from the conclusion. Exact bindings, source hashes and review limits are in FIRST_ARITHMETIC_REGISTRY_BINDING.json and FIRST_SECTION_DOCUMENTARY_COMPLETION.json under records/C5_root/f61.
"""
with (A / "REPORT.md").open("a") as f:
    f.write(report)
with (A / "NEW_FINDINGS.md").open("a") as f:
    f.write("\n\n## Current printed bindings — " + now + "\n\n"
            "The previously planned labels are now printed and proved: Lemma 1.1 (affine congruence, page 5), "
            "Theorem 1.2 (uniform congruence, page 7), Lemma 1.3 (determinant, page 9), Theorem 1.4 "
            "(specific inflation class, page 11), and Lemma 1.5 (exact renormalization, page 11). "
            "All five are bound to their actual compiled source and check events. The native F61 decision "
            "is one settlement; the other inventory identities are auxiliary and carry no novelty claim. "
            "The general relative abelian question remains unresolved.\n")
with (A / "NOTATION.md").open("a") as f:
    f.write("\n\n## Printed normalization supplement\n\n"
            r"The first section is now printed. In Lemma 1.5, \(\eta\in\mathbb Z_3\) is the old coordinate parameter, "
            r"\(\mathcal B_\eta\) its averaged extension, and \(L_\kappa=(\kappa_3-1)/3\). "
            r"The exact comparison is \(\mathcal T_3=2\mathcal B_\eta-2(1-\eta)L_\kappa\). "
            "This is an algebraic identity in the fixed marking; it is not a tangential arithmetic identification.\n")
with (A / "DECISIVE_STEPS.md").open("a") as f:
    f.write("\n\n## Actual integration and additional exact control\n\n"
            "The five statements and their proof anchors are now printed and registered. Root's independent "
            "42-edge implementation, performed after source exposure, checked the six affine integer identities "
            "with 187 assertions and rejected six altered constants. This complements the frozen shared verifier "
            "without creating another independent reconstruction. The source-aware eight-to-twenty-two normalization "
            "bridge was separately replayed by the nonwriter. Full exact results and limits remain in their records.\n")
out = {"at_utc": now, "identity": IDENTITY, "provenance_rows": 9, "literature_rows": 7,
       "human_literature_rows": 5, "AI_literature_rows": 2, "canonical_copies": copies,
       "source_freeze_sha256": sha(BUILD / "SOURCE_FREEZE_attempt5.json"),
       "all_thirteen_canonical_inputs_unchanged": True,
       "root_public_actual_views": 18, "separate_reader_actual_views": 18,
       "reader_receipt_sha256": sha(reader_path),
       "public_receipt_sha256": sha(BUILD / "REVIEW_attempt5_review1/ROOT_PUBLIC_ACTUAL_VISUAL_REVIEW.json"),
       "source_credit_review_sha256": sha(D / "REGISTRY_SUPPLEMENT_REVIEW.json"),
       "canonical_provenance_sha256": sha(A / "PROVENANCE.tsv"),
       "canonical_literature_sha256": sha(A / "LITERATURE.tsv"),
       "chapter_admission": False, "whole_tome_complete": False, "new_proof_procedures": 0}
destination = R / "FIRST_SECTION_DOCUMENTARY_COMPLETION.json"
with destination.open("x") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)
    f.write("\n")
print(json.dumps({"at": now, "receipt": str(destination), "sha256": sha(destination),
                  "provenance_rows": 9, "literature_rows": 7, "canonical_PDFs": 2}, indent=2))
