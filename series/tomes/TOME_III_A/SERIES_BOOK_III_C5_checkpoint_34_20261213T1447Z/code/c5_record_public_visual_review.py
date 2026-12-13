"""Record root's actual eighteen-page viewing of the first arithmetic draft."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

A = Path(__file__).resolve().parents[1]
R = A / "records/C5_A_build/REVIEW_attempt5_review1"
MANIFEST = R / "TOME/RENDER_MANIFEST.json"
IDENTITY = "GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root"

def sha(path):
    with Path(path).open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()

assert sha(MANIFEST) == "5e5f4e123417d462fc47ea110fe9357fc260bc01f5b1016cbbadae3725d599f7"
m = json.loads(MANIFEST.read_text())
assert m["image_count"] == 18
assert sha(m["pdf"]) == m["pdf_sha256"]
pages = []
for entry in m["images"]:
    assert sha(entry["image"]) == entry["sha256"]
    page = dict(entry)
    page["actually_viewed"] = True
    page["reviewer"] = IDENTITY
    page["observation"] = "Entire rendered page actually opened in the root conversation; no clipping, missing glyph or overlap observed."
    if page["physical_page"] == 11:
        page["observation"] += " The long subsection heading has visibly expanded interword spacing but remains legible."
    if page["physical_page"] == 14:
        page["observation"] += " Equation (1.60) is close to its number, with both still distinct and legible."
    pages.append(page)
assert [p["physical_page"] for p in pages] == list(range(1, 19))
out = {
    "recorded_at_utc": datetime.now(timezone.utc).isoformat(),
    "identity": IDENTITY,
    "edition": "TOME",
    "pdf": m["pdf"],
    "pdf_sha256": m["pdf_sha256"],
    "source_freeze_sha256": m["source_freeze_sha256"],
    "render_manifest_sha256": sha(MANIFEST),
    "view_interval_clock_lower_bound_utc": "2026-12-12T12:56:29+00:00",
    "view_method": "Actual tools.view_image calls displayed to root: page 1, then pairs 2–3, 4–5, 6–7, 8–9, 10–11, 12–13, 14–15, 16–17, then page 18.",
    "per_page_clock_times_claimed": False,
    "earlier_truncated_six_image_attempt": "Excluded completely: no actual root view credit was assigned to its truncated output.",
    "pages": pages,
    "actual_images_opened_and_inspected": 18,
    "blocking_visual_findings": [],
    "accepted_for_current_partial_draft": True,
    "whole_tome_or_chapter_complete": False,
    "new_mathematical_proof_credit": 0,
    "unchanged_automated_audit": str(R / "AUDIT.json"),
    "automated_audit_sha256": sha(R / "AUDIT.json"),
    "render_manifest_mutated": False,
}
destination = R / "ROOT_PUBLIC_ACTUAL_VISUAL_REVIEW.json"
with destination.open("x") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)
    f.write("\n")
print(json.dumps({"path": str(destination), "sha256": sha(destination),
                  "recorded_at_utc": out["recorded_at_utc"], "actual_pages": 18}, indent=2))
