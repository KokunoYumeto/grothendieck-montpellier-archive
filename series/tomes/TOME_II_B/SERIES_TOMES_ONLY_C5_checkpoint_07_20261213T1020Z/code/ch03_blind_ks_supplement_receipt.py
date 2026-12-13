#!/usr/bin/env python3
"""Verify preserved freezes and record the independently prepared supplement.

Run only after compiling the TeX into an external build directory. This script
does not edit the TeX, rerun controls, retrieve sources, or inspect a chapter.
It records hashes and the existing exact-control and compiler outcomes.
"""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import re

import fitz


EXPECTED_FROZEN = {
    "records/derivations/ch03_blind_ks_final_first_attempt.md":
        "5b4816fc0993a3a8252e601a07fc5f50ff3427e70b7a68d60eb513687441cc60",
    "records/derivations/ch03_blind_ks_final_exposure_2026-12-05.json":
        "8f35f37e3306c7fbc5cc7715da2fb92165784855f6640dcd4806e39172a824b6",
    "records/CH03_BLIND_KS_PRIMARY_IMPORTS.json":
        "cea4091d5bf4b78527f3eb79b69f7101793ea198aef0fae5187fbe73a6860b88",
    "records/derivations/ch03_blind_ks_primary_import_review.md":
        "f1313ff2ef24da0f36c3063c5d6a2d7e87cf816dfa76a08d417b6bb0ec378418",
    "records/derivations/ch03_blind_ks_primary_imports.bib":
        "99f4382b6e5b3aaa9d9cedc7b27804350c99ba25d3627d11c6a4c810bd485feb",
    "code/ch03_blind_ks_import_sources.py":
        "bc71524082c3f9d4a9d9bdac6a8cc3495d1f54cb08caca7326bee986cf1bbe93",
}


def file_record(path):
    data = path.read_bytes()
    return {"path": str(path.resolve()), "bytes": len(data),
            "sha256": sha256(data).hexdigest()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build-dir", type=Path,
                        default=Path("/tmp/ch03_blind_ks_supplement_build"))
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    build = args.build_dir.resolve()
    if build == root or root in build.parents:
        raise ValueError("Build products and source caches must remain outside the deliverable.")
    output = args.output or root / "records/CH03_BLIND_KS_SUPPLEMENT_CHECK.json"
    preserved = []
    for relative, expected in EXPECTED_FROZEN.items():
        record = file_record(root / relative)
        assert record["sha256"] == expected, relative
        record["unchanged"] = True
        preserved.append(record)

    tex = root / "records/derivations/ch03_blind_ks_full_clifford_supplement.tex"
    controls_path = root / "records/CH03_BLIND_KS_NEW_METHOD_CONTROLS.json"
    controls = json.loads(controls_path.read_text())
    assert controls["all_expected_outcomes_verified"]
    assert controls["counts"] == {"positive": 16, "negative": 11, "total": 27}
    control_program = root / "code/ch03_blind_ks_new_method_controls.py"
    assert file_record(control_program)["sha256"] == controls["program_sha256"]

    stem = tex.stem
    pdf, log = build / f"{stem}.pdf", build / f"{stem}.log"
    assert pdf.stat().st_mtime >= tex.stat().st_mtime
    log_text = log.read_text()
    forbidden = [r"Overfull \\[hv]box", r"Undefined control sequence",
                 r"LaTeX Warning: (?:Reference|Citation).*undefined",
                 r"LaTeX Warning: Label\(s\) may have changed",
                 r"Missing character:"]
    for pattern in forbidden:
        assert not re.search(pattern, log_text), pattern
    warnings = [line for line in log_text.splitlines()
                if "Warning" in line or "warning" in line or "Underfull" in line]
    document = fitz.open(pdf)
    page_count = len(document)
    text_outside_page = []
    for number, page in enumerate(document, start=1):
        for block in page.get_text("blocks"):
            if block[6] != 0:
                continue
            rect = fitz.Rect(block[:4])
            if not page.rect.contains(rect):
                text_outside_page.append(number)
    assert not text_outside_page

    # These are generated display aids, not additional mathematical exposure.
    selected_pages = {}
    phrases = {"clifford_models": "Complex Clifford models",
               "volume_controls": "Invariant-volume generation"}
    for label, phrase in phrases.items():
        matches = [i for i, page in enumerate(document) if phrase in page.get_text()]
        if matches:
            number = matches[-1]
            image = build / f"{label}.png"
            document[number].get_pixmap(matrix=fitz.Matrix(1.5, 1.5)).save(image)
            selected_pages[label] = {"pdf_page": number + 1, "image": str(image)}

    manifest = root.parent / "tmp_sources/ch03_blind_ks_imports/opening_manifest.json"
    manifest_record = file_record(manifest)
    assert manifest_record["sha256"] == "4ad871caf568cad5cfd505e49316800b18a6fd094ca412e594df5a2daf603331"
    artifacts = [tex, controls_path,
                 root / "records/derivations/ch03_blind_ks_new_method_controls.md",
                 control_program, Path(__file__).resolve()]
    receipt = {
        "schema_version": 1,
        "frozen_at_utc": datetime.now(timezone.utc).isoformat(),
        "status": "Frozen before candidate-proof or integrated-chapter comparison",
        "chronology": {
            "original_statement_only_derivation_frozen": "2026-12-05T19:54:54.317712+00:00",
            "primary_import_audit_frozen": "2026-12-05T20:08:31.044455+00:00",
            "new_exact_controls_completed": controls["created_utc"],
            "checkpoint_write_hold_observed": True,
            "resume_received_before_final_supplement_edits": True,
            "primary_audit_was_frozen_before_supplement": True,
        },
        "exposure": {
            "candidate_proof_opened": False,
            "integrated_chapter_opened": False,
            "other_worker_mathematical_derivation_opened": False,
            "new_primary_source_content_after_import_audit_freeze": [],
            "permitted_reads": ["Own frozen first attempt and import-audit records",
                                "Own new supplement and programs",
                                "Machine-generated exact-control output and own compiled PDF"],
            "parent_notices": "Scope, storage, checkpoint, and verification instructions only; no parent proof text supplied.",
            "earlier_incidental_search_snippet": "Preserved without revision in the frozen primary-import audit; no candidate page was opened.",
        },
        "methods": {
            "spin_multiplicity": "Complete independent proof, including odd-real coefficient anticommutators, real-even chirality transitions, and all CM exterior transitions",
            "invariant_clifford_bimodule": "Distinct complete proof using invariant volumes or CM degree idempotents and finite amplification",
            "form_isomorphism": "Connected spin-cover fiber product, complex polynomial square root, and rational invertible intertwiner",
            "generic_circle_width": "Referenced without duplicating the earlier argument",
            "real_even_and_cm": "Proved explicitly, including the elementary Clifford models and relative CM dimension one",
            "external_representation_inputs": [
                "Zarhin (1983), Theorem 1.5.1 p.206, Theorems 2.2.1 and 2.3.1 pp.211-212",
                "van Geemen (2006), arXiv:math/0609839v1, Lemma 3.2 p.10"
            ],
        },
        "preserved_frozen_artifacts": preserved,
        "new_artifacts": [file_record(path) for path in artifacts],
        "controls": {"counts": controls["counts"], "all_expected_outcomes_verified": True,
                     "arithmetic": controls["arithmetic"],
                     "scope": controls["scope"]},
        "primary_source_reproduction": {
            "program": str(root / "code/ch03_blind_ks_import_sources.py"),
            "opening_manifest": manifest_record,
            "pdf_count": 5,
            "rendered_or_extracted_page_count": 26,
            "outputs_outside_deliverable": True,
            "page_processing_does_not_claim_additional_human_reading": True,
        },
        "build": {
            "first_engine_attempt": "pdflatex unavailable because pdflatex.fmt is absent; no source error reported",
            "successful_engine": "tectonic, with automatic rerun",
            "successful_command": ["tectonic", "--keep-logs", "--keep-intermediates", "--outdir", str(build), str(tex)],
            "pdf": file_record(pdf), "log": file_record(log), "page_count": page_count,
            "overfull_boxes": 0, "undefined_references_or_citations": 0,
            "missing_glyph_warnings": 0, "remaining_warning_lines": warnings,
            "text_blocks_outside_physical_pages": text_outside_page,
            "selected_display_pages": selected_pages,
        },
        "scope_limits": [
            "The exact controls are finite mechanism checks; general theorems are established by the written proofs.",
            "The supplement does not replace the independently frozen global spreading proof or the primary-import audit.",
            "No initial-cycle existence result or Chow-motive retraction is asserted.",
            "No master or chapter was read or edited."
        ],
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(receipt, indent=2) + "\n")
    print(json.dumps({"receipt": str(output), "receipt_sha256": file_record(output)["sha256"],
                      "supplement_sha256": file_record(tex)["sha256"],
                      "page_count": page_count, "controls": controls["counts"],
                      "selected_display_pages": selected_pages}, indent=2))


if __name__ == "__main__":
    main()
