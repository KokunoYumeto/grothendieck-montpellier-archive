"""Bind the completed independent mathematical and visual Chapter 8 reviews."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import shutil


BOOK = Path(__file__).resolve().parents[1]
ROOT = BOOK.parent
W = ROOT / "work_analysis/conformal_chapter"
V = W / "final_visual_03"
A = ROOT / "work_analysis/conformal_root_final"
G = ROOT / "work_analysis/conformal_chapter_gates/gates_0_5"
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
load = lambda p: json.loads(Path(p).read_text())


def write(path, value):
    Path(path).write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def main():
    now = datetime.now(timezone.utc).isoformat()
    destination = BOOK / "records/CONFORMAL_FINAL_PAGE_BINDING.json"
    assert not destination.exists()
    audit_path = A / "CONFORMAL_AUDIT_RECEIPT.json"
    assert sha(audit_path) == "20c9fc282aa155d2b7c351a3bea4676108d98258acd62011b72d9ee5e67781f1"
    audit = load(audit_path)
    assert audit["approved_for_admission"]
    candidate_path = W / "CHAPTER_CANDIDATE_RECEIPT.json"
    assert sha(candidate_path) == audit["candidate_receipt_sha256"]
    candidate = load(candidate_path)
    for name, expected in candidate["files"].items():
        assert sha(W / name) == expected
    page_path = V / "FINAL_PAGE_BINDING_CANDIDATE.json"
    assert sha(page_path) == "8c592756905dcaba8619c5d24004a2259df5fdfa20ef2b556049e2f1b3e49094"
    page = load(page_path)
    assert page["page_gate_candidate_complete"]
    assert sha(BOOK / "TOME.aux") == candidate["aux_sha256"]
    build_path = BOOK / "records/build/BUILD_CHECK.json"
    build = load(build_path)
    geometry_path = V / "PAGE_BOUNDS.json"
    assert sha(geometry_path) == page["geometry_sha256"]
    geometry = load(geometry_path)
    visual = {"at": now, "scope": "Complete final page review: separately attributed fresh personal image views plus verified exact RGB identity with previously inspected pages. All intermediate observations are resolved; no new mathematical proof check is inferred from compilation.", "pdfs": {}}
    for stem, item in page["pdfs"].items():
        assert item["review_approved"]
        assert not build[stem]["log_problems"] and not build[stem]["overfull_above_2pt"]
        assert not geometry[stem]["text_right_edge_above_4pt"]
        assert item["covered_pdf_pages"] == list(range(1, geometry[stem]["pages"] + 1))
        receipt_path = ROOT / item["actual_review_receipt_path"]
        assert sha(receipt_path) == item["actual_review_receipt_sha256"]
        assert load(receipt_path)["review_approved"]
        for extension in ["pdf", "log"]:
            expected = item["sha256"] if extension == "pdf" else item["log_sha256"]
            assert sha(BOOK / f"{stem}.{extension}") == expected
            assert sha(BOOK / "records/build" / f"{stem}.{extension}") == expected
            assert build[stem][f"{extension}_sha256"] == expected
        visual["pdfs"][stem] = {"sha256": item["sha256"], "log_sha256": item["log_sha256"],
                               "inspected_pdf_pages": item["covered_pdf_pages"],
                               "newly_actually_viewed_pages": item["actual_fresh_views"],
                               "prior_identical_page_mappings": item["prior_exact_rgb_identity_map"],
                               "actual_view_or_identity_receipt": item["actual_review_receipt_path"],
                               "actual_view_or_identity_receipt_sha256": item["actual_review_receipt_sha256"],
                               "actual_reviewer": item["actual_reviewer"],
                               "complete_identity_chain": page["intermediate_review_binding_path"],
                               "complete_identity_chain_sha256": page["intermediate_review_binding_sha256"]}
    old_path = V / "PREVIOUS_SHARED_PAGE_RECORDS.json"
    assert not old_path.exists()
    write(old_path, {"saved_at": now, "scope": "Previous shared page metadata preserved before the final conformal page binding.",
                     "records": {name: {"sha256": sha(BOOK / "records/build" / name), "record": load(BOOK / "records/build" / name)} for name in ["VISUAL_REVIEW.json", "PAGE_BOUNDS.json"]}})
    write(BOOK / "records/build/VISUAL_REVIEW.json", visual)
    shutil.copyfile(geometry_path, BOOK / "records/build/PAGE_BOUNDS.json")
    gates_destination = BOOK / "records/GATES_CONFORMAL.md"
    assert not gates_destination.exists()
    shutil.copyfile(G / "GATES_0_8_CONFORMAL.md", gates_destination)
    shutil.copyfile(G / "GATES_0_8_CONFORMAL.json", BOOK / "records/GATES_CONFORMAL.json")
    write(destination, {"at": now, "approved": True,
                        "frozen_mathematical_audit_sha256": sha(audit_path),
                        "candidate_receipt_sha256": sha(candidate_path),
                        "chapter_sha256": sha(BOOK / "chapters/08_conformal.tex"),
                        "context_sha256": sha(W / "CHAPTER_STATEMENT_CONTEXTS.json"),
                        "aux_sha256": sha(BOOK / "TOME.aux"),
                        "build_check_sha256": sha(build_path),
                        "page_bounds_sha256": sha(BOOK / "records/build/PAGE_BOUNDS.json"),
                        "visual_review_sha256": sha(BOOK / "records/build/VISUAL_REVIEW.json"),
                        "cc0_view_receipt_sha256": page["pdfs"]["TOME"]["actual_review_receipt_sha256"],
                        "reader_view_receipt_sha256": page["pdfs"]["TOME_WITH_HIS_TEXT"]["actual_review_receipt_sha256"],
                        "private_final_page_candidate_sha256": sha(page_path),
                        "gates_markdown_sha256": sha(gates_destination),
                        "gates_json_sha256": sha(BOOK / "records/GATES_CONFORMAL.json"),
                        "source_credit_layout_rebind_sha256": sha(W / "CHAPTER_BIBLIOGRAPHY_AUX_REBIND.json"),
                        "scope": "Final shared source, complete separate proof/context/row/source review, clean final builds, all actual fresh or exact-identity page views, unchanged source read dates, and explicit source-credit bibliography rebind. Inventory admission is a separate guarded action."})
    print(json.dumps({"path": str(destination), "sha256": sha(destination), "approved": True}, indent=2))


if __name__ == "__main__":
    main()
