#!/usr/bin/env python3
"""Freeze the completed S7 source-comparison packet without editing masters."""
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
T = ROOT / "TOME_II_B"
R = T / "records/derivations"
D = R / "CH04_S7_INTEGRATION11_2026-12-06"
F = R / "CH04_S7_INTEGRATION_FREEZE11_2026-12-06.json"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    assert not F.exists(), "Preserve the previous freeze; choose a new revision."
    packet = json.loads((D / "INTEGRATION_PACKET.json").read_text())
    bib = T / "TOME_references.bib"
    bib_sha = sha(bib)
    expected_bib_sha = "f3b9e9097b6594d5b6d9d2cc81106340f4aa842b31a6a23337be64633a8a5c9a"
    assert bib_sha == expected_bib_sha, "Root changed the bibliography; refresh only its read-only delta."
    registered = set(re.findall(r"@\w+\s*\{\s*([^,]+),", bib.read_text()))
    keys = packet["citation_keys"]
    fragment = R / "CH04_S7_axes_new_bibliography_2026-12-06.bib"
    supplied = set(re.findall(r"@\w+\s*\{\s*([^,]+),", fragment.read_text()))
    missing = sorted(set(keys) - registered)
    assert len(keys) == 15 and len(missing) == 10
    assert set(missing) <= supplied
    ledger_path = R / "CH04_S7_axes_source_ledger09_2026-12-06.json"
    ledger = json.loads(ledger_path.read_text())
    raw = {x["key"]: x for x in ledger["used_raw_primaries"]}
    raw["CH03-Kunnemann1993"] = {
        "key": "CH03-Kunnemann1993",
        "url": "https://gdz.sub.uni-goettingen.de/download/pdf/PPN356556735_0113/LOG_0011.pdf",
        "cache": "/tmp/ch04_axes_clean_sources/kunnemann1993.pdf",
        "sha256": "dafb9dfe1faa2e8de061a0ae0eaeb638be6c977a767e4f33e9c67d300fbf0cd3",
        "locators": ["Theorems 5.1-5.2, printed p.96, PDF page index12"],
        "render": "/tmp/ch04_axes_clean_sources/kunnemann_p96_credit10.png",
        "render_sha256": "dfe65f4f004c245bdd3a72f6e01a679c8b2dbba9c49e5a40d2b217c43a6dff62",
        "exposure": "Actual rendering inspected in revision10; not a new concordance-phase primary opening.",
    }
    locator_notes = {
        "CH04-SGA7II": ["XV3.4(i),(iii), pp.195-196", "XVIII5.2.2, p.282", "XIX2.1, pp.331-332",
                        "XXI1.4 and proof, pp.374-376", "XXII3.1-3.2, p.410"],
        "CH03-BlochEGAIV31966": ["IV8.8.2, pp.28-29", "IV8.9.1, p.34", "IV8.10.5(xii), pp.37-38"],
        "CH04-EGAIV4": ["IV17.7.8, p.75", "IV17.16.3(i), p.106", "IV18.1.1, pp.109-110"],
        "BCE-SGA4XVI": ["XVI2.2, p.214", "XVI4.1, pp.232-233"],
        "CH04-SGA5VII": ["VII7.1-7.2, pp.318-320; root reported reading through proof"],
    }
    latex = []
    for x in ledger["supplied_latex_only"]["files"]:
        p = ROOT / "source/latex_sources" / x["path"]
        latex.append({**x, "current_path": str(p), "current_sha256": sha(p),
                      "action_this_phase": "hash only; source body not newly displayed"})
    p = ROOT / "source/latex_sources/SGA5_FR/current/s5.tex"
    latex.append({"current_path": str(p), "current_sha256": sha(p),
                  "locators": "VII7.1-7.2, pp.318-320", "action_this_phase": "hash only; prior S6/root proof reading retained"})
    delta = {
        "utc": datetime.now(timezone.utc).isoformat(),
        "identity": packet["identity"], "phase": packet["phase"],
        "master_bibliography_read_only": {"path": str(bib), "sha256": bib_sha},
        "fragment": {"path": str(fragment), "sha256": sha(fragment)},
        "source_ledger": {"path": str(ledger_path), "sha256": sha(ledger_path)},
        "missing_keys": missing, "existing_keys": sorted(set(keys) & registered),
        "exact_locator_notes": locator_notes, "raw_primary_receipts": raw,
        "supplied_latex_current_hashes": latex,
        "exposure": "No new external primary opened in this concordance. Exact prior primary consultation locators and their bounded exposure are inherited from source ledger09 and credit revision10.",
        "cache_limit": "Old raw-primary /tmp paths in ledger09 are historical and may be absent after the documented reset. They are not reconstructed or claimed currently available. Kunnemann revision10 has its own later receipt.",
        "classical_credit": "Kunnemann Theorems5.1-5.2 are credited beside the Pontryagin normalization; earlier Chapter3 degree-two inverse is cross-referenced. No new key is needed for that credit.",
        "metadata_limits": ["Olsson publication year2012, author PDF heading2011; stable key retained.",
                            "Katz general-weight exponent is a proved printed counterexample; no author erratum verified.",
                            "D'Addezio issue number not independently verified and not supplied.",
                            "Mazur-Messing reading was publisher front matter only, not a claim of full book reading."],
        "no_master_mutation": True,
    }
    (D / "CITATION_DELTA.json").write_text(json.dumps(delta, ensure_ascii=False, indent=2) + "\n")
    # The earlier draft is preserved explicitly; its only generation defect was
    # the metadata parser missing citation commands split across input lines.
    prior = R / "CH04_S7_INTEGRATION11_DRAFT01_2026-12-06"
    files = sorted(p for p in D.rglob("*") if p.is_file())
    files += [T / "code/ch04_axes_occurrence_concordance11.py", Path(__file__).resolve()]
    prior_files = sorted(p for p in prior.rglob("*") if p.is_file())
    manifest = {
        "utc": datetime.now(timezone.utc).isoformat(), "identity": packet["identity"],
        "phase": packet["phase"], "status": "Frozen comparison/handoff; no compile or master admission.",
        "production_candidates": packet["production_candidates"],
        "counts_by_pool": packet["counts_by_pool"], "counts_by_coverage": packet["counts_by_coverage"],
        "occurrences": packet["occurrence_count"], "exact_reviewed_pure_units": len(packet["reviewed_units"]),
        "files": [{"path": str(p.relative_to(T)), "bytes": p.stat().st_size, "sha256": sha(p)} for p in files],
        "preserved_initial_draft": [{"path": str(p.relative_to(T)), "bytes": p.stat().st_size, "sha256": sha(p)} for p in prior_files],
        "operational_corrections": ["Two manually copied unit-hash literals corrected before the first generator run after the pin check rejected them.",
                                    "The initial generated draft had a linewise citation parser; final extraction handles multiline citations and asserts the exact fifteen-key census. No mathematical/coverage change."],
        "root_owned_next_actions": ["review/admission", "bibliography and literature merge", "wrapper integration", "dual build", "master occurrence-status updates"],
        "inputs_unchanged": True,
    }
    for path, expected in packet["input_hashes"].items():
        assert sha(Path(path)) == expected, (path, "input changed before final freeze")
    assert sha(bib) == bib_sha
    assert all(sha(T / rel) == h for rel, h in packet["production_candidates"].items())
    F.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"manifest": str(F), "sha256": sha(F), "utc": manifest["utc"],
                      "files": len(files), "preserved_draft_files": len(prior_files),
                      "report": str(D / "REVIEW_AND_HANDOFF.md"),
                      "report_sha256": sha(D / "REVIEW_AND_HANDOFF.md"),
                      "citation_keys": len(keys), "missing_keys": len(missing)}, indent=2))


if __name__ == "__main__":
    main()
