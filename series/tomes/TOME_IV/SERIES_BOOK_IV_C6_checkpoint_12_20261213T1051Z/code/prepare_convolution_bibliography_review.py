"""Preserve actual completed views before the seven-note bibliography repair."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import fitz

R = Path(__file__).resolve().parents[1]
W = R.parent / "work_analysis/convolution_chapter"
V = W / "final_visual"
H = W / "pre_bibliography_build"
assert not H.exists()

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

manifest_path = V / "PAGE_IDENTITY_AND_PENDING_REVIEW.json"
manifest = json.loads(manifest_path.read_text())
reader_path = V / "READER_VISUAL_REVIEW.json"
reader = json.loads(reader_path.read_text())
assert reader["all_pages_covered"] and reader["visual_layout_approved"]
assert reader["page_identity_manifest_sha256"] == sha(manifest_path)
assert reader["actual_new_page_numbers"] == manifest["pdfs"]["TOME_WITH_HIS_TEXT"]["pending_new_page_views"]
assert reader["pdf_sha256"] == sha(R / "TOME_WITH_HIS_TEXT.pdf")
info = manifest["pdfs"]["TOME"]
assert info["pdf_sha256"] == sha(R / "TOME.pdf") == "46fc2a324fce4773ffe9f2ae920fd2abbd1e3104d5103134cbe0901ed9fbe0be"
assert len(info["contact_sheets"]) == 17
actual_pages = []
for sheet in info["contact_sheets"]:
    assert sha(R.parent / sheet["path"]) == sheet["sha256"]
    actual_pages.extend(sheet["physical_pages"])
assert actual_pages == info["pending_new_page_views"]
now = datetime.now(timezone.utc).isoformat()
root_record = {
    "review_completed_at": now,
    "reviewer": "GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV root",
    "edition": "CC0",
    "pdf_sha256": info["pdf_sha256"], "log_sha256": info["log_sha256"],
    "page_identity_manifest_sha256": sha(manifest_path),
    "actual_new_page_numbers": actual_pages,
    "contact_sheets_actually_viewed": info["contact_sheets"],
    "previously_viewed_identical_pages": info["prior_identical_pages"],
    "all_pages_covered": True, "visual_layout_approved": True,
    "visual_defects": [],
    "actual_observation": "All seventeen contact sheets were separately displayed and visually inspected. The three repaired displays and shortened heading fit; equation labels, source annotations, tables, headers and bibliography lines have no clipping or collision.",
    "bibliography_metadata_correction_status": "Seven new bibliography notes need the required explicit Verified marker. Their correction and the changed-page review remain pending.",
    "admission_claim": False,
}
root_path = V / "CC0_VISUAL_REVIEW.json"
assert not root_path.exists()
root_path.write_text(json.dumps(root_record, ensure_ascii=False, indent=2) + "\n")
visual = {
    "at": now, "scope": "Actual complete visual-layout evidence for the pre-bibliography-correction PDFs, without an admission claim.",
    "review_receipts": {
        str(root_path.relative_to(R.parent)): sha(root_path),
        str(reader_path.relative_to(R.parent)): sha(reader_path),
    },
    "pdfs": {},
}
pixels = {
    "at": now, "render_scale": 1.3,
    "scope": "Exact pixels of PDFs whose complete actual page-view evidence is bound in VISUAL_REVIEW.json. This hashing is not another visual reading.",
    "pdfs": {},
}
for stem, item in manifest["pdfs"].items():
    assert sha(R / (stem + ".pdf")) == item["pdf_sha256"]
    visual["pdfs"][stem] = {
        "sha256": item["pdf_sha256"], "log_sha256": item["log_sha256"],
        "inspected_pdf_pages": list(range(1, item["total_pages"] + 1)),
    }
    document = fitz.open(R / (stem + ".pdf"))
    pages = []
    for number, page in enumerate(document, 1):
        pix = page.get_pixmap(matrix=fitz.Matrix(1.3, 1.3), alpha=False)
        pages.append({
            "physical_page": number, "pixel_sha256": hashlib.sha256(pix.samples).hexdigest(),
            "width": pix.width, "height": pix.height, "channels": pix.n,
        })
    pixels["pdfs"][stem] = {"pdf_sha256": item["pdf_sha256"], "pages": pages}
H.mkdir()
(H / "VISUAL_REVIEW.json").write_text(json.dumps(visual, indent=2) + "\n")
pixels["previous_visual_review_sha256"] = sha(H / "VISUAL_REVIEW.json")
(H / "APPROVED_PAGE_PIXELS.json").write_text(json.dumps(pixels, indent=2) + "\n")
source = (R / "code/prepare_convolution_visual_review.py").read_text()
source = source.replace("pre_chapter6_build", "pre_bibliography_build")
source = source.replace("O=W/'final_visual'", "O=W/'final_visual_bibliography'")
destination = R / "code/prepare_convolution_final_visual.py"
assert not destination.exists()
destination.write_text(source)
print(json.dumps({
    "cc0_review_sha256": sha(root_path),
    "reader_review_sha256": sha(reader_path),
    "previous_visual_review_sha256": sha(H / "VISUAL_REVIEW.json"),
    "previous_pixel_manifest_sha256": sha(H / "APPROVED_PAGE_PIXELS.json"),
    "cc0_pages_actually_newly_viewed": len(actual_pages),
    "next_script": str(destination),
}, indent=2))
