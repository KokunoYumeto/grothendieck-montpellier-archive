"""Bind actual post-admission annotation views and refresh only printed pages.

The original admission, proof audit and candidates remain immutable. This
separate receipt records root's actual ten-sheet CC0 review, the reader review,
the unchanged mathematical source, and the current auxiliary-file page map.
"""
from pathlib import Path
from datetime import datetime, timezone
import csv
import hashlib
import io
import json
import os
import re

R = Path(__file__).resolve().parents[1]
W = R.parent / "work_analysis/convolution_chapter"
V = W / "final_visual_aliases"
WHO = "GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV root"
csv.field_size_limit(10 ** 9)


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def load(p):
    return json.loads(p.read_text())


def encoded(v):
    return json.dumps(v, ensure_ascii=False, indent=2) + "\n"


def read(p):
    with p.open(newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def table(rows):
    s = io.StringIO(newline="")
    w = csv.DictWriter(s, fieldnames=list(rows[0]), delimiter="\t")
    w.writeheader()
    w.writerows(rows)
    return s.getvalue()


def atomic(p, contents):
    q = p.with_name(p.name + ".alias-pages-tmp")
    q.write_text(contents)
    os.replace(q, p)


def main():
    now = datetime.now(timezone.utc).isoformat()
    dest = R / "records/CONVOLUTION_ALIAS_FINAL_PAGE_BINDING.json"
    root_path = V / "CC0_VISUAL_REVIEW.json"
    assert not dest.exists() and not root_path.exists()
    ip = V / "PAGE_IDENTITY_AND_PENDING_REVIEW.json"
    ident = load(ip)
    reader_path = V / "READER_VISUAL_REVIEW.json"
    reader = load(reader_path)
    assert reader["visual_layout_approved"] and reader["all_pages_covered"]
    assert not reader["remaining_visual_defects"]
    assert reader["page_identity_manifest_sha256"] == sha(ip)
    assert reader["actual_new_page_numbers"] == ident["pdfs"]["TOME_WITH_HIS_TEXT"]["pending_new_page_views"]
    assert reader["previously_viewed_identical_pages"] == ident["pdfs"]["TOME_WITH_HIS_TEXT"]["prior_identical_pages"]
    v = ident["pdfs"]["TOME"]
    assert len(v["contact_sheets"]) == 10 and len(v["pending_new_page_views"]) == 37
    root = {
        "at": now, "reviewer": WHO, "approved": True,
        "pdf_sha256": v["pdf_sha256"], "log_sha256": v["log_sha256"],
        "identity_receipt_sha256": sha(ip),
        "newly_actually_viewed_pages": v["pending_new_page_views"],
        "prior_identical_pages": v["prior_identical_pages"],
        "contact_sheets_actually_viewed": v["contact_sheets"],
        "actual_observation": "Root separately displayed and visually inspected all ten CC0 contact sheets, covering 37 changed pages. The added source-alias lines wrap within the text block. Displays, headings, annotations, page breaks and cross-reference lists show no clipping or collision. The first attempted image call before the context boundary was truncated and receives no inspection credit; all ten later individual calls completed visibly.",
        "remaining_visual_defects": [],
        "scope": "Visual annotation/pagination review only. The 190 exact prior-page identities retain their prior actual-view evidence. No mathematical re-proof or additional source reading is claimed."
    }
    build = load(R / "records/build/BUILD_CHECK.json")
    bounds = load(R / "records/build/PAGE_BOUNDS.json")
    visual = {"at": now, "scope": "All pages covered after the 23-alias correction: 37 newly viewed pages in each edition, with exact RGB identity to 190 prior CC0 and 193 prior reader page views.", "pdfs": {}}
    for stem, receipt, path in [("TOME", root, root_path), ("TOME_WITH_HIS_TEXT", reader, reader_path)]:
        v = ident["pdfs"][stem]
        assert sha(R / (stem + ".pdf")) == v["pdf_sha256"] == receipt["pdf_sha256"] == build[stem]["pdf_sha256"]
        assert sha(R / (stem + ".log")) == v["log_sha256"] == receipt["log_sha256"] == build[stem]["log_sha256"]
        assert not build[stem]["log_problems"] and not build[stem]["overfull_above_2pt"]
        assert bounds[stem]["pdf_sha256"] == v["pdf_sha256"] and not bounds[stem]["text_right_edge_above_4pt"]
        complete = sorted(v["pending_new_page_views"] + [x["current_physical_page"] for x in v["prior_identical_pages"]])
        assert complete == list(range(1, v["total_pages"] + 1))
        for sheet in v["contact_sheets"]:
            assert sha(R.parent / sheet["path"]) == sheet["sha256"]
        visual["pdfs"][stem] = {
            "sha256": v["pdf_sha256"], "log_sha256": v["log_sha256"],
            "inspected_pdf_pages": complete,
            "newly_actually_viewed_pages": v["pending_new_page_views"],
            "prior_identical_page_mappings": v["prior_identical_pages"],
            "actual_view_receipt": str(path.relative_to(R.parent)),
            "actual_view_receipt_sha256": hashlib.sha256(encoded(root).encode()).hexdigest() if stem == "TOME" else sha(path),
            "prior_review_sha256": ident["prior_review_sha256"],
            "prior_pixel_manifest_sha256": ident["prior_pixel_manifest_sha256"]
        }
    alias_path = R / "records/CONVOLUTION_LIBRARY_ALIAS_CORRECTION.json"
    alias = load(alias_path)
    chapter = R / "chapters/06_convolution.tex"
    assert sha(chapter) == alias["chapter_after_sha256"]
    stripped = "".join(line for line in chapter.read_text().splitlines(keepends=True) if not line.lstrip().startswith(r"\resultid{"))
    assert hashlib.sha256(stripped.encode()).hexdigest() == alias["stripped_source_before_sha256"] == alias["stripped_source_after_sha256"]
    immutable = {p: h for p, h in alias["immutable_records_preserved"].items() if p != "TOME_IV/INVENTORY.tsv"}
    for p, h in immutable.items():
        assert sha(R.parent / p) == h, p
    aux = (R / "TOME.aux").read_text()
    pages = {m[1]: (m[2], m[3]) for m in re.finditer(r"\\newlabel\{([^}]+)\}\{\{([^}]*)\}\{([^}]+)\}", aux)}
    inv_path = R / "INVENTORY.tsv"
    links_path = R / "LIBRARY_LINKS.tsv"
    inventory, links = read(inv_path), read(links_path)
    by_id = {r["row_id"]: r for r in inventory}
    page_changes = []
    for number, name in enumerate(["FLAGS", "TRI", "REGULAR", "BASIS", "INCIDENCE", "CONVOLUTION"], 1):
        for old in load(R / ("records/" + name + "_ADMISSION_CHANGES.json")):
            row = by_id[old["row_id"]]
            labels = old["reviewed_labels"]
            assert all(label in pages for label in labels)
            new = "Chapter " + str(number) + ", " + ", ".join(pages[label][0] + " (page " + pages[label][1] + ")" for label in labels)
            if row["place"] != new:
                page_changes.append({"row_id": row["row_id"], "before": row["place"], "after": new})
                row["place"] = new
    link_changes = []
    for row in links:
        new = pages[row["label"]]
        assert new[0] == row["theorem_number"], "Theorem numbering must be unchanged."
        if (row["theorem_number"], row["page"]) != new:
            link_changes.append({"eid": row["eid"], "label": row["label"], "before": row["page"], "after": new[1]})
            row["theorem_number"], row["page"] = new
    assert len(inventory) == 7034 and len(links) == 305
    old_inv, old_links = read(inv_path), read(links_path)
    assert all({k:v for k,v in a.items() if k != "place"} == {k:v for k,v in b.items() if k != "place"} for a,b in zip(old_inv, inventory))
    vp = R / "records/build/VISUAL_REVIEW.json"
    before = {str(p.relative_to(R)): sha(p) for p in [inv_path, links_path, vp]}
    old_bytes = {p: p.read_bytes() for p in [inv_path, links_path, vp]}
    try:
        atomic(root_path, encoded(root))
        atomic(vp, encoded(visual))
        if page_changes:
            atomic(inv_path, table(inventory))
        if link_changes:
            atomic(links_path, table(links))
        receipt = {
            "at": now, "approved": True, "actor": WHO,
            "chapter_sha256": sha(chapter), "mathematical_text_sha256": alias["stripped_source_after_sha256"],
            "source_mathematically_byte_identical": True,
            "alias_correction_sha256": sha(alias_path),
            "original_admission_sha256": sha(R / "records/CONVOLUTION_ADMISSION_RECEIPT.json"),
            "original_final_page_binding_sha256": sha(R / "records/CONVOLUTION_FINAL_PAGE_BINDING.json"),
            "aux_sha256": sha(R / "TOME.aux"),
            "build_check_sha256": sha(R / "records/build/BUILD_CHECK.json"),
            "page_bounds_sha256": sha(R / "records/build/PAGE_BOUNDS.json"),
            "visual_review_sha256": sha(vp), "cc0_review_sha256": sha(root_path), "reader_review_sha256": sha(reader_path),
            "inventory_page_changes": page_changes, "library_page_changes": link_changes,
            "authoritative_before_sha256": before,
            "authoritative_after_sha256": {str(p.relative_to(R)): sha(p) for p in [inv_path, links_path, vp]},
            "immutable_records_preserved": immutable,
            "new_mathematical_events": 0, "inventory_status_changes": 0,
            "scope": "Post-admission annotation and page binding only; original proofs, decisions, source readings, dates, candidates and admission remain preserved."
        }
        atomic(dest, encoded(receipt))
    except Exception:
        for p, data in old_bytes.items():
            p.write_bytes(data)
        raise
    print(json.dumps({"receipt_sha256": sha(dest), "cc0_review_sha256": sha(root_path), "inventory_page_changes": len(page_changes), "library_page_changes": len(link_changes), "pdfs": {s:v["sha256"] for s,v in visual["pdfs"].items()}}, indent=2))


if __name__ == "__main__":
    main()
