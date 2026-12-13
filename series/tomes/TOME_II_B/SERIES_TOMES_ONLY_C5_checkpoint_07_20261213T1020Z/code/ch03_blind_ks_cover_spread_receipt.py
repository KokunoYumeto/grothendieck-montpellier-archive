#!/usr/bin/env python3
"""Freeze the separate cover/spreading addendum and its primary-source audit.

Reads only own artifacts, fixed source receipts, primary-source manifests, and
the externally compiled addendum. It never reads a production chapter or proof.
"""

from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import re

import fitz


ROOT = Path(__file__).resolve().parents[1]
BUILD = Path("/tmp/ch03_blind_ks_cover_spread_build")
OLD_RECEIPT_HASH = "dcc3741a187efad0cfad99cb25aa6b5df3fadb652c5f822f922961cd540a38f4"


def record(path):
    path = Path(path)
    data = path.read_bytes()
    return {"path": str(path.resolve()), "bytes": len(data), "sha256": sha256(data).hexdigest()}


def main():
    now = datetime.now(timezone.utc).isoformat()
    old_path = ROOT / "records/CH03_BLIND_KS_SUPPLEMENT_CHECK.json"
    old_record = record(old_path)
    assert old_record["sha256"] == OLD_RECEIPT_HASH
    old = json.loads(old_path.read_text())
    preserved = []
    for item in old["preserved_frozen_artifacts"] + old["new_artifacts"]:
        current = record(item["path"])
        assert current["sha256"] == item["sha256"], item["path"]
        current["unchanged"] = True
        preserved.append(current)
    preserved.append({**old_record, "unchanged": True})

    source_manifest_path = ROOT.parent / "tmp_sources/ch03_blind_ks_cover_spread/opening_manifest.json"
    source_manifest = json.loads(source_manifest_path.read_text())
    for source in source_manifest["sources"]:
        assert record(source["path"])["sha256"] == source["expected_sha256"]
    fh_manifest_path = ROOT.parent / "tmp_sources/ch03_blind_ks_clifford_primary/opening_manifest.json"
    fh_manifest = json.loads(fh_manifest_path.read_text())
    assert record(fh_manifest["source"])["sha256"] == fh_manifest["source_sha256"]

    fh_rows = [
        ["Clifford convention and universal relations", "Section 20.1, pp.301-302, equations (20.1)-(20.2)"],
        ["Clifford basis, dimension, and parity", "Lemma 20.3, p.302"],
        ["Orthogonal Lie algebra embedding", "Lemma 20.7, p.304; construction pp.303-304"],
        ["Full even-dimensional Clifford exterior model", "Lemma 20.9, pp.304-305, including its proof"],
        ["Even-algebra parity blocks", "Equation (20.13), p.305"],
        ["Half-spin irreducibility and weights", "Proposition 20.15, pp.305-306, including its proof"],
        ["Odd-dimensional Clifford algebra and its even matrix algebra", "Lemma 20.16 and equation (20.18), p.306"],
        ["Odd spin irreducibility", "Proposition 20.20, p.307, including its proof"],
        ["Spin double cover", "Proposition 20.28, pp.308-309; last connectedness step explicitly left as an exercise"],
        ["Exterior powers as column Schur functors", "Section 6.1, p.76, and equation (6.2), p.77"],
        ["GL exterior irreducibility", "Theorem 6.3(4), p.78; proof via Lemmas 6.22-6.23, pp.84-86"],
        ["Pieri multiplicities", "Equations (6.8)-(6.9), p.79, with their local explanation"],
        ["Odd orthogonal exterior powers", "Theorem 19.14, p.295; proof explicitly left as an exercise"],
    ]
    fh_audit = {
        "frozen_at_utc": now,
        "status": "Primary-source verification after independent supplement freeze",
        "source": record(fh_manifest["source"]),
        "bibliography": fh_manifest["bibliography"],
        "doi": fh_manifest["doi"],
        "existing_bibkey": "CH03-FultonHarris1991",
        "opening_manifest": record(fh_manifest_path),
        "program": record(ROOT / "code/ch03_blind_ks_clifford_primary_open.py"),
        "read_as_primary_text": ["pp.75-88", "pp.294-296", "pp.298-312"],
        "machine_processed_pages": [p["printed_page"] for p in fh_manifest["pages"]],
        "visually_inspected_primary_pages": [77, 304],
        "scan_pagination": "Zero-based PDF index = printed page +13 on pp.75-88; +12 on pp.294-312. The early offset was corrected after original-page visual inspection.",
        "exact_locators": [{"fact": fact, "locator": locator} for fact, locator in fh_rows],
        "combined_orthogonal_graded_identity": "No exact combined proved locator identified in the opened pages; retain the explicit signed-diagonal proof.",
        "exposure_boundary": {
            "parent_bibliography_lead": True,
            "prior_receipt_displayed_only_source_record": "KS-PRI-FULTON-HARRIS",
            "candidate_or_integrated_chapter_opened": False,
            "other_worker_mathematical_derivation_opened": False,
            "independent_supplement_unchanged": True,
        },
        "source_scope": "Classical Clifford models, spin/exterior representations, and standard multiplicities only. These citations do not replace the independently frozen full saturation or form-isomorphism proofs.",
    }
    fh_output = ROOT / "records/CH03_BLIND_KS_CLIFFORD_PRIMARY_LOCATORS.json"
    fh_output.write_text(json.dumps(fh_audit, indent=2) + "\n")

    tex = ROOT / "records/derivations/ch03_blind_ks_cover_spread_addendum.tex"
    pdf, log = BUILD / f"{tex.stem}.pdf", BUILD / f"{tex.stem}.log"
    assert pdf.stat().st_mtime >= tex.stat().st_mtime
    log_text = log.read_text()
    for pattern in [r"Overfull \\[hv]box", r"Undefined control sequence",
                    r"LaTeX Warning: (?:Reference|Citation).*undefined",
                    r"LaTeX Warning: Label\(s\) may have changed", r"Missing character:"]:
        assert not re.search(pattern, log_text), pattern
    tex_text = tex.read_text()
    bad_display = r"\\\[((?:(?!\\\]).)*?\\label\{[^}]+\}(?:(?!\\\]).)*?)\\\]"
    assert not re.search(bad_display, tex_text, re.S)
    document = fitz.open(pdf)
    outside = []
    for number, page in enumerate(document, start=1):
        for block in page.get_text("blocks"):
            if block[6] == 0 and not page.rect.contains(fitz.Rect(block[:4])):
                outside.append(number)
    assert not outside
    displays = {}
    for key, phrase in [("hilbert_specialization", "Constancy including special"),
                        ("transcendental_projector", "algebraic transcendental projector")]:
        pages = [i for i, page in enumerate(document) if phrase.lower() in page.get_text().lower()]
        if pages:
            index = pages[-1]
            image = BUILD / f"{key}.png"
            document[index].get_pixmap(matrix=fitz.Matrix(1.5, 1.5)).save(image)
            displays[key] = {"pdf_page": index + 1, "image": str(image)}

    artifact_paths = [tex,
        ROOT / "records/derivations/ch03_blind_ks_cover_spread_new_sources.bib",
        ROOT / "records/derivations/ch03_blind_ks_clifford_primary_locators.md",
        ROOT / "code/ch03_blind_ks_cover_spread_sources.py",
        ROOT / "code/ch03_blind_ks_clifford_primary_open.py",
        Path(__file__).resolve(), fh_output]
    receipt = {
        "schema_version": 1,
        "frozen_at_utc": now,
        "status": "Separate geometric addendum complete; prior freezes preserved",
        "pre_handoff_format_correction": {
            "scope": "Display-only escaping in the new companion Markdown source-locator table was corrected before handoff. The TeX addendum, mathematical content, primary-source exposure, and all twelve prior freezes were unchanged.",
            "preliminary_addendum_receipt_sha256": "72ccb7685def519d44d97407490038e4f4be77b7de34f14a3a2976e0b71e9cea",
            "preliminary_classical_locator_receipt_sha256": "61a642dc1685b17bd637323a3afa0bf962ce306980bce088c71bd6bb127351d7"
        },
        "method_origin": {
            "inverse_lefschetz_surface_equivalence": "Original statement-only first attempt, Section 3, expanded in full",
            "global_hilbert_baire_specialization": "Original statement-only first attempt, Sections 8-9, expanded in full",
            "generic_group_exceptional_locus": "Expanded independently using the already verified Zarhin classification and analytic endomorphism loci",
            "primitive_to_transcendental_target": "Original first attempt and frozen supplement, with an explicit source projector added to isolate the complete T class",
        },
        "exposure": {
            "candidate_proof_opened": False,
            "integrated_chapter_opened": False,
            "other_worker_mathematical_derivation_opened": False,
            "own_prior_derivations_and_audits_read": True,
            "parent_mathematical_steering": "After reading the frozen supplement, parent requested the standard algebraic transcendental projector (NS basis/dual and H0,H4 projectors) so restriction to T becomes equality of the complete pure T class.",
            "parent_primary_source_leads": "Existing original Fulton-Harris scan, exact source receipt, and already opened Huybrechts/van Geemen bibliography leads; no project proof supplied.",
            "new_primary_reading": ["Grothendieck's Hilbert-scheme paper and erratum", "Fulton's public primary chapter-19 preview", "Fulton-Harris bounded original pages"],
            "unopened_search_results": "Classical-title searches also returned third-party book OCR, secondary discussions, an unrelated Beyond Grothendieck's Standard Conjectures result, and an OpenMath comparison listing. These search snippets were not opened or used as mathematical evidence. Only the primary works itemized here were relied on.",
            "earlier_incidental_candidate_search_result": "Unchanged record in the frozen primary-import audit; no candidate page opened.",
        },
        "preserved_prior_freezes": preserved,
        "new_artifacts": [record(path) for path in artifact_paths],
        "new_primary_source_manifest": record(source_manifest_path),
        "new_primary_sources": source_manifest["sources"],
        "primary_locator_scope": {
            "Grothendieck": "Theorems 3.1 p.259 and 3.2 p.260; properness/Lemma 3.7 pp.264-265; Hilbert functor p.265. These correspond to expose pp.11,12,16,17. Published erratum p.302 checked.",
            "Fulton": "Chapter 19 Summary p.370 directly states regular-embedding cycle-class compatibility; p.371 supplies Borel-Moore orientation setup. Only the publisher's two-page public primary preview was opened, not the complete proof chapter.",
            "Kunnemann_and_Rizov": "Exact original/preprint locators reused from the unchanged primary-import audit.",
            "Fulton_Harris": record(fh_output),
        },
        "mathematical_precision": [
            "Inverse Lefschetz is an actual codimension-two rational correspondence with exact chosen normalization.",
            "Finite etale over the moduli stack; finite surjective, possibly ramified, over the coarse component.",
            "Determinant descent supplies a relative ample line without assuming a universal primitive line bundle.",
            "The fixed right multiplier is a representation-model operator, not an invariant primitive vector.",
            "Generic cycles are projected before parameterization so their entire degree-four class equals the fixed flat tensor.",
            "Complete proper Hilbert components are retained; special fiber fundamental cycles include generic length multiplicities.",
            "The explicit NS Gram-matrix projector isolates the pure transcendental source class at Picard jumps.",
            "All prescribed rational form/sign/duality/isogeny/multiplier/normalization choices are implemented by the full target-transfer theorems.",
        ],
        "new_unproved_existence_hypotheses": [],
        "foundational_inputs_left_explicit": ["Lefschetz (1,1)", "Hodge-Riemann", "Albanese one-forms", "Bertini", "Resolution of singularities", "Smooth proper topological local triviality", "Weight-one Hodge/abelian equivalence"],
        "computational_control_scope": "No claim that the earlier finite saturation controls establish the geometric specialization theorem. That theorem is proved in the addendum using the stated primary imports.",
        "build": {
            "engine": "tectonic with automatic rerun", "pdf": record(pdf), "log": record(log),
            "page_count": len(document), "overfull_boxes": 0,
            "undefined_references_or_citations": 0, "missing_glyph_warnings": 0,
            "text_blocks_outside_pages": outside, "representative_pages": displays,
            "remaining_warning_lines": [line for line in log_text.splitlines()
                                        if "Warning" in line or "warning" in line or "Underfull" in line],
        },
        "storage": "All programs and bounded receipts inside the deliverable; all external PDFs, source page images, OCR, and build products outside it.",
        "production_edits": False,
    }
    output = ROOT / "records/CH03_BLIND_KS_COVER_SPREAD_ADDENDUM.json"
    output.write_text(json.dumps(receipt, indent=2) + "\n")
    print(json.dumps({"addendum": record(tex), "receipt": record(output),
                      "classical_locator_receipt": record(fh_output),
                      "page_count": len(document), "representative_pages": displays,
                      "preserved_freeze_count": len(preserved)}, indent=2))


if __name__ == "__main__":
    main()
