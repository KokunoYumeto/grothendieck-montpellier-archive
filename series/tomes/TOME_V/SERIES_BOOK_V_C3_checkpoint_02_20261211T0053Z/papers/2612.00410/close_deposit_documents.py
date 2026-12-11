"""One-time documentary closure; the certified TeX/PDF bytes are never edited."""
from pathlib import Path
from datetime import datetime, timezone
import csv
import difflib
import hashlib
import json
import shutil

P = Path(__file__).resolve().parent
R = P.parents[2] / "archive_inventory" / "singular_full_nonwriter"
S = P / "records" / "pending_documents_before_receipt_closure_193702"
N = P / "records" / "nonwriter"

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def entry(path, base=P):
    return {"file": str(path.relative_to(base)), "sha256": digest(path),
            "bytes": path.stat().st_size}

def save_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")

def replace_once(text, old, new):
    assert text.count(old) == 1, (old[:90], text.count(old))
    return text.replace(old, new, 1)

receipt = json.loads((R / "FINAL_NONWRITER_RECEIPT.json").read_text())
completed = receipt["completed_UTC"]
assert completed == "2026-12-10T19:37:02.232578+00:00"
assert receipt["proofread_verdict"] == "matches"
for key in ("gate_0", "gate_3", "gate_5"):
    assert receipt[key].startswith("PASS:")

expected = {
    "PUBLICATION_SINGULAR_ALL_DIMENSIONS.tex":
    "5f51aa4cecfaaadfad4cc2ff07a810623c38775a78d58536125189d0eb74711e",
    "02i_SINGULAR_FIBER_ALL_DIMENSIONS_STAGED.tex":
    "b69b39fdbac9215cef578f834b4924ff6785e3de8441b78eb83d65c0accbb30b",
    "PUBLICATION_SINGULAR_ALL_DIMENSIONS.pdf":
    "5fa72e8a7322dd4cf36124585267c4e02c6f4c67ce23aaec9c608a40d33aa17c",
    "PUBLICATION_SINGULAR_ALL_DIMENSIONS.log":
    "31130d95c4b7d026a8a8b46949a58020a17330639f178904c18c9930f9ff6849",
    "REFERENCES.bib":
    "2ff0f5b86ce9fd0df68d8b0ad158336b61e7081622ca2d0ddf02f5173a9814a7",
    "CANONICAL_BIBLIOGRAPHY_ADDITIONS.bib":
    "0b1a61f308ed1377a5e67275fcdf5422dcd192b0d5998ebedd942acf6018caf9",
}
for name, sha in expected.items():
    assert digest(P / name) == sha, name

pending = [
    "PROVENANCE.tsv", "GATES.md", "DEPOSIT.md", "POSTING.json",
    "PROVENANCE_COVERAGE.json", "REFERENCES.bib",
    "BIBLIOGRAPHY_VERIFICATION.json", "DEPOSIT_PREPARATION_MANIFEST.json",
    "FINAL_TEX_FREEZE_MANIFEST.json", "CURRENT_UNIT_MANIFEST.json",
    "ASSEMBLY_MANIFEST.json", "CANONICAL_STATEMENT_PROVENANCE_METADATA.json",
    "CANONICAL_STATEMENT_PROVENANCE_METADATA.tsv",
    "CANONICAL_BIBLIOGRAPHY_ADDITIONS.bib",
]
assert not S.exists(), "One-time closure already started; inspect rather than overwrite."
S.mkdir(parents=True)
for name in pending:
    shutil.copy2(P / name, S / name)
save_json(S / "PRESERVATION_MANIFEST.json", {
    "preserved_UTC": datetime.now(timezone.utc).isoformat(),
    "meaning": "Exact pending documents immediately before attaching the completed final review.",
    "final_review_completed_UTC": completed,
    "files": [entry(S / name, S) for name in pending],
})

N.mkdir(parents=True, exist_ok=True)
copied = []
for record in receipt["supporting_records"]:
    src = Path(record["file"])
    assert digest(src) == record["sha256"], src
    rel = src.relative_to(R)
    dst = N / rel
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)
    copied.append(entry(dst))
for src in sorted((R / "latex_record_derivatives").iterdir()):
    if src.is_file():
        dst = N / "latex_record_derivatives" / src.name
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
        copied.append(entry(dst))
extra = [
    "PROOFREAD.md", "FINAL_NONWRITER_RECEIPT.json", "FINAL_NONWRITER_REPORT.md",
    "FINAL_NONWRITER_REPORT_LATEX.md", "FINAL_NONWRITER_REPORT_LATEX.patch",
    "FINAL_REPORT_PRESENTATION_CORRECTION.json",
    "GATE5_ADDITIONAL_SOURCE_COMPARISONS.md",
    "GATE5_REGULARITY_SOURCE_COMPARISONS.md",
    "FROZEN_PROOFS_POSTFREEZE_COMPARISON.md",
]
for name in extra:
    shutil.copy2(R / name, N / name)
    copied.append(entry(N / name))
for name in ("PROOFREAD.md", "FINAL_NONWRITER_RECEIPT.json",
             "FINAL_NONWRITER_REPORT_LATEX.md"):
    shutil.copy2(R / name, P / name)
assert digest(P / "PROOFREAD.md") == \
    "d429af45cc4c5421afe4e66eb3d1b2eaee6839ce1e3322b3e40e47b423afdc76"
assert digest(P / "FINAL_NONWRITER_RECEIPT.json") == \
    "9248f5a2fb37b9f7a34f38dd5212ff92eb6c9dc2b5b752ccd52eee7eee6cbdd3"

old_time = "2026-12-10T19:14:38.231536+00:00"
text = (P / "PROVENANCE.tsv").read_text()
assert text.count(old_time) == 13
(P / "PROVENANCE.tsv").write_text(text.replace(old_time, completed))
with (P / "PROVENANCE.tsv").open() as stream:
    rows = list(csv.DictReader(stream, delimiter="\t"))
assert len(rows) == 13 and all(len(row) == 9 for row in rows)
assert all(row["checked_at"] == completed for row in rows)

text = (P / "GATES.md").read_text()
text = replace_once(text,
    "The complete source is **prepared; final deposit readiness is pending the nonwriter's final PDF and document receipt**. No submission has occurred. The mathematical body and its source comparisons have a favorable nonwriter read, including all final deltas.",
    "The complete source is **ready for deposit**. No submission has occurred. "
    "The completed nonwriter receipt at " + completed + " gives **Verdict: matches** "
    "and **PASS for gates 0, 3 and 5** on the exact source and all 48 pages of the final PDF. "
    "The complete document and bibliography checks are included. "
    "See `PROOFREAD.md` and `FINAL_NONWRITER_RECEIPT.json`.")
text = replace_once(text,
    "The nonwriter performed external searches and read the retrieved nearest source passages, recorded in the two `GATE5_*_SOURCE_COMPARISONS.md` files and the source ledger.",
    "The nonwriter performed external searches and read the retrieved nearest source passages, recorded in "
    "`records/nonwriter/latex_record_derivatives/GATE5_ADDITIONAL_SOURCE_COMPARISONS_LATEX.md`, "
    "`records/nonwriter/latex_record_derivatives/GATE5_REGULARITY_SOURCE_COMPARISONS_LATEX.md` "
    "and the source ledger. Their exact original notes and presentation-only patches remain alongside these derivatives.")
text = replace_once(text,
    "**Remaining gate:** the nonwriter must finish its all-page read on this candidate's PDF and review this TSV/GATES pair. Its final proofread will bind the actual upload-source hash; this document does not substitute a prior favorable read for that final receipt.",
    "**Completed final read:** the nonwriter inspected all 48 pages of this exact PDF and read the complete "
    "TSV, gates, deposit metadata and all 19 bibliography entries. The receipt binds the upload-source hash "
    "and records the actual final review time. The pending documents remain byte-for-byte under "
    "`records/pending_documents_before_receipt_closure_193702/`; the new TSV check time identifies this "
    "completed review, while the earlier source-ledger time is preserved in `PROVENANCE_COVERAGE.json`.")
text = replace_once(text,
    "All final statuses are subject only to the explicitly remaining document/PDF read, not to an unstated mathematical assumption. No result is stated as a conditional theorem.",
    "The final mathematical, source, document and PDF checks are completed at the exact scopes of "
    "`FINAL_NONWRITER_RECEIPT.json`. No result is stated as a conditional theorem. "
    "This readiness record performs no online submission.")
(P / "GATES.md").write_text(text)

text = (P / "DEPOSIT.md").read_text()
text = replace_once(text,
    "**Final nonwriter document/PDF receipt is pending; no submission has occurred.**",
    "**Ready for deposit after the completed nonwriter review; no submission has occurred.**")
text = replace_once(text,
    "Final readiness will be marked only after a `PROOFREAD.md` with `Verdict: matches` for the exact upload TeX and the final all-page PDF receipt are present.",
    "`PROOFREAD.md` gives `Verdict: matches` for the exact upload TeX. "
    "`FINAL_NONWRITER_RECEIPT.json`, completed at " + completed + ", records PASS for gates 0, 3 and 5 "
    "and the actual inspection of all 48 final PDF pages. The nine-column TSV uses that completed-review "
    "time; the preceding source-credit time and pending document bytes remain preserved.")
(P / "DEPOSIT.md").write_text(text)

posting = json.loads((P / "POSTING.json").read_text())
posting.update({
    "status": "ready_for_deposit",
    "ready_to_post": True,
    "submitted": False,
    "final_review_completed_UTC": completed,
    "proofread_sha256": digest(P / "PROOFREAD.md"),
    "final_review_receipt": "FINAL_NONWRITER_RECEIPT.json",
    "final_review_receipt_sha256": digest(P / "FINAL_NONWRITER_RECEIPT.json"),
    "final_review_verdict": "matches",
    "gate_0": "PASS", "gate_3": "PASS", "gate_5": "PASS",
    "source_credit_check_UTC": old_time,
    "pending_documents_preserved": str(S.relative_to(P)),
})
save_json(P / "POSTING.json", posting)

coverage = json.loads((P / "PROVENANCE_COVERAGE.json").read_text())
coverage["final_document_review"] = {
    "status": "completed",
    "completed_UTC": completed,
    "verdict": "matches",
    "receipt": entry(P / "FINAL_NONWRITER_RECEIPT.json"),
    "proofread": entry(P / "PROOFREAD.md"),
    "provenance": entry(P / "PROVENANCE.tsv"),
    "all_final_PDF_pages_actually_viewed": 48,
}
coverage["prior_pending_documents"] = str(S.relative_to(P))
coverage["original_source_credit_check_time_preserved"] = old_time
save_json(P / "PROVENANCE_COVERAGE.json", coverage)

changed = ["PROVENANCE.tsv", "GATES.md", "DEPOSIT.md", "POSTING.json",
           "PROVENANCE_COVERAGE.json"]
patch = ""
for name in changed:
    patch += "".join(difflib.unified_diff(
        (S / name).read_text().splitlines(True),
        (P / name).read_text().splitlines(True),
        fromfile="pending/" + name, tofile="ready/" + name))
(P / "DOCUMENTARY_CLOSURE.patch").write_text(patch)

deposit_files = [
    "PROVENANCE.tsv", "PROVENANCE_COVERAGE.json", "GATES.md", "DEPOSIT.md",
    "POSTING.json", "REFERENCES.bib", "BIBLIOGRAPHY_VERIFICATION.json",
    "PROOFREAD.md", "FINAL_NONWRITER_RECEIPT.json",
    "FINAL_NONWRITER_REPORT_LATEX.md", "PUBLICATION_SINGULAR_ALL_DIMENSIONS.tex",
    "PUBLICATION_SINGULAR_ALL_DIMENSIONS.pdf",
    "02i_SINGULAR_FIBER_ALL_DIMENSIONS_STAGED.tex", "BUILD_CHECK.json",
    "upload/smooth_hurewicz_fibration_with_one_singular_point.tex",
    "upload/smooth_hurewicz_fibration_with_one_singular_point.pdf",
    "upload/REFERENCES.bib",
]
save_json(P / "DEPOSIT_PREPARATION_MANIFEST.json", {
    "created_UTC": datetime.now(timezone.utc).isoformat(),
    "status": "ready for deposit; not submitted",
    "final_review_completed_UTC": completed,
    "supersedes_pending_manifest_preserved_at": str(
        (S / "DEPOSIT_PREPARATION_MANIFEST.json").relative_to(P)),
    "files": [entry(P / name) for name in deposit_files],
    "primary_PDFs_excluded": True,
})
for name, sha in expected.items():
    assert digest(P / name) == sha, name
assert digest(P / "upload/REFERENCES.bib") == expected["REFERENCES.bib"]
assert digest(P / "upload/smooth_hurewicz_fibration_with_one_singular_point.tex") == \
    expected["PUBLICATION_SINGULAR_ALL_DIMENSIONS.tex"]
assert digest(P / "upload/smooth_hurewicz_fibration_with_one_singular_point.pdf") == \
    expected["PUBLICATION_SINGULAR_ALL_DIMENSIONS.pdf"]
save_json(P / "DOCUMENTARY_CLOSURE.json", {
    "closed_UTC": datetime.now(timezone.utc).isoformat(),
    "author": "GPT-6 Astra (OpenAI), ChatGPT Pro mode; funar_independent_check",
    "final_review_completed_UTC": completed,
    "preserved_pending_snapshot": entry(S / "PRESERVATION_MANIFEST.json"),
    "changes": "Only final review attachment, thirteen checked_at values, readiness and exact receipt links. No mathematical, TeX, PDF or bibliography edit.",
    "patch": entry(P / "DOCUMENTARY_CLOSURE.patch"),
    "before": [entry(S / name, S) for name in changed],
    "after": [entry(P / name) for name in changed],
    "copied_reviewer_records": list({x["file"]: x for x in copied}.values()),
    "unchanged_certified_files": [
        {"file": name, "sha256": sha} for name, sha in expected.items()],
    "canonical_mutation_performed_by_this_closure": False,
    "online_submission_performed": False,
})
print(json.dumps({
    "ready": posting["ready_to_post"],
    "review_completed": completed,
    "patch": entry(P / "DOCUMENTARY_CLOSURE.patch"),
    "record": entry(P / "DOCUMENTARY_CLOSURE.json"),
    "posting": entry(P / "POSTING.json"),
    "proofread": entry(P / "PROOFREAD.md"),
}, indent=2))
