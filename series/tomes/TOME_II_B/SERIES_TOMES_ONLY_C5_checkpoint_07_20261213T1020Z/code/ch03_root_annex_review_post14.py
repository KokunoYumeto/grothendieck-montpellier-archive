"""Record completed root readings, without applying the consolidation proposal.

This program records human-readable tool-output review by the root model.  Hash,
row-count, and insertion checks are mechanical provenance checks, not proofs.
It is a one-shot append-only receipt builder; existing output is never replaced.
"""
from __future__ import annotations

import csv
import difflib
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
OUTPUT = BASE / "records/CH03_ROOT_CONSOLIDATION_ANNEX_REVIEW_POST14.json"


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def annex(name: str, expected: int, fields: list[str], limit: str) -> dict:
    path = BASE / f"records/CH03_CONSOLIDATED_{name}.tsv"
    with path.open(newline="") as stream:
        rows = list(csv.DictReader(stream, delimiter="\t"))
    assert len(rows) == expected, (name, len(rows), expected)
    assert all(field in rows[0] for field in fields)
    return {
        "path": str(path.relative_to(BASE)),
        "sha256": sha(path),
        "rows": expected,
        "root_read_fields": fields,
        "reading_limit": limit,
        "disposition": "core mathematical scope reviewed; proposal not applied",
    }


def main() -> None:
    assert not OUTPUT.exists(), "Append-only receipt already exists"
    generic_limit = (
        "Root read the listed core fields in bounded tool outputs, with exact "
        "repeated fields checked for equality and every occurrence mapping retained. "
        "This is not a new reading of every repeated original_record_json field, "
        "nor a fresh independent reproof of the source mathematics. Earlier proof "
        "and primary-source readings are reused only at their recorded scope."
    )
    reviewed = [
        annex("FAMILY_DECISIONS", 80,
              ["family_id", "exact_scope", "mathematical_status", "actual_labels", "remaining_boundary"],
              "Core scope/status/label/boundary reading completed in earlier root segments. Not every repeated method/exposure original was reread there."),
        annex("CANONICAL_CLAUSES", 50,
              ["occurrence_id", "statement", "scope_families", "current_labels", "current_clause_disposition", "source_witness_limit", "not_omitted_but_open", "admission"],
              generic_limit + " The argument-bearing exact_source_scope_body fields of rows42–50 and row17 were additionally read in full; the other bodies use prior proof readings, not a new all-body reading claim."),
        annex("REMAINING_GATES", 37,
              [], "All37 core remaining-gate records read, including the final row after resumption. No gate was closed merely from a proposed status."),
        annex("LEAF_PROPOSAL", 30,
              ["occurrence_id", "exact_source_statement", "proposed_mathematical_status", "primary_printed_label", "individual_reason", "source_and_proof_limit"],
              generic_limit + " All exact source clauses, individual reasons, statuses, labels and limits were read."),
        annex("IDEA_PROPOSAL", 51,
              ["occurrence_id", "source_id", "exact_source_statement", "proposed_mathematical_status", "all_actual_labels", "remaining_scope", "individual_reason", "source_and_proof_limit"],
              generic_limit + " Seventeen mathematical groups of three occurrences were checked for core-field equality; every occurrence was retained. A truncated group5 output was reread in full before completion was recorded."),
        annex("RESULT_PROPOSAL", 184,
              ["occurrence_id", "source_id", "exact_source_statement", "proposed_mathematical_status", "all_actual_labels", "remaining_scope", "individual_reason", "source_and_proof_limit"],
              generic_limit + " Sixty-six distinct source IDs:59 triples plus7 single earlier-collection entries A050–A056. All184 occurrence-to-source mappings were read, with exact core equality checked in repeated groups."),
        annex("LIBRARY_BACKLINKS_PROPOSED", 62,
              [], "All62 core source/survivor IDs and numbers, explicit alias chains, labels, alias decisions, observed auxiliary theorem/page values, and final auxiliary gates were read. These are snapshot page numbers, not final-build backlink certification. Distinct unmerged library numbers sharing a label remain distinct."),
        annex("CORRECTIONS", 16,
              [], "Every field of all16 correction records was read. The five destination repairs and the mathematical/source corrections are retained separately."),
        annex("FORMAL_ENVIRONMENTS", 122,
              [], "All122 core labels/aliases, kinds, integration state, scope, mathematical status, exposure and destinations were read (103 prior printed environments and19 candidate environments). The full repeated current_body and all receipt payloads were not newly reread in this annex pass; exact earlier proof readings remain the basis."),
        annex("KNOWN_INPUTS", 190,
              ["atom_id", "bibliography_keys", "statement", "exact_primary_locator", "targets", "primary_receipts", "reading_limit", "reuse_atom_id", "reuse_inventory_row", "source_ownership", "status", "input_integration"],
              generic_limit + " Rows1–150 were read before this resumption; the context-truncated151–175 output was not counted. Rows151–160,161–175,176–190 were then read in full bounded outputs. No annex reading is represented as a new primary-source opening."),
    ]
    before = BASE / "records/history/ch03_surface_zero_cycles_pre_family_method_integration_2026-12-05_7482bff8.tex"
    after = BASE / "chapters/03_surface_zero_cycles.tex"
    old, new = before.read_bytes(), after.read_bytes()
    assert hashlib.sha256(old).hexdigest() == "7482bff8c3c54589f0082d5aa47a613ec9fddb68065052e3db071958dc9b0e49"
    assert hashlib.sha256(new).hexdigest() == "83cd86d3f517dbf74da8f271fb7c11161aeb5a8b3580a0b74299511d83ad9210"
    old_lines, new_lines = old.splitlines(keepends=True), new.splitlines(keepends=True)
    operations = difflib.SequenceMatcher(None, old_lines, new_lines, autojunk=False).get_opcodes()
    assert all(op[0] in ("equal", "insert") for op in operations)
    insertions = [dict(old_after_line=a, new_start_line=c + 1, new_end_line=d, added_lines=d-c)
                  for tag, a, b, c, d in operations if tag == "insert"]
    assert sum(x["added_lines"] for x in insertions) == 131
    reconstructed = b"".join(new_lines[c:d][i] for tag, a, b, c, d in operations
                              if tag == "equal" for i in range(d-c))
    assert reconstructed == old
    masters = {}
    for name in ("INVENTORY.tsv", "CHECK_EVENTS.tsv", "LIBRARY_LINKS.tsv", "INVENTORY_AMENDMENTS.jsonl"):
        path = BASE / name
        if path.exists():
            masters[name] = sha(path)
    receipt = {
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "actor": "/root; GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed",
        "human_checked": False,
        "review_type": "post-exposure core mathematical scope and documentary consistency review",
        "earlier_root_receipt": "records/CH03_ROOT_REVIEW_AFTER_CHECKPOINT14.json",
        "annexes_reviewed": reviewed,
        "outstanding_separate_review": {
            "INDEX_PROPOSAL": 139,
            "TRANSFER_PROPOSAL": 72,
            "METHODS_AND_EXPOSURE": 35,
            "assigned_to": "/root/blind_surface_final",
            "instruction": "Read-only full mathematical scope/reason/exposure review; append-only receipt; no master changes or promotion of the global candidate.",
        },
        "stale_dispositions_sent_to_inventory": [
            "Integral-incidence IDEA reasons still demand the fresh primary receipt and say degree at most2; the checked finite-extension statement now has degree exactly2 under its stated rank-one hypotheses.",
            "Conditional Kuga–Satake IDEA reasons still say the fresh source audit is pending, although exact primary readings now exist; initial algebraicity and family assumptions remain explicit.",
            "The pg=0 IDEA reasons must distinguish now-closed local family/obstruction inputs from the still-unmet strict global independent-reproof requirement.",
            "Formal row63 finite incidence scope must be separated from the now separately checked family and rational-lattice extensions in rows66–68.",
            "Formal rows97–102 have stale higher-diagonal primary-matching language; the precise receipts in CH03_HIGHER_DIAGONAL_PRIMARY_RECEIPTS.json already establish the bounded matches recorded by known-input rows61–75.",
            "Nineteen DRAFT-CAND reasons should name the individual mathematical clause and remaining requirement, rather than distinguish records chiefly by a common file hash.",
        ],
        "additional_family_methods": {
            "root_read": "Full131-line insertion-only patch, complete integration receipt and proposed bibliography fragment read after the previously fully read local first derivation and primary audit.",
            "before_sha256": sha(before),
            "after_sha256": sha(after),
            "independent_mechanical_reconstruction": True,
            "insertions": insertions,
            "methods": [
                "FM1 arbitrary square-zero coefficients, shifted loop tangent, chain supertrace, resolution and homotopy comparison, proper pushforward and unlooping recover the actual determinant differential with the kernel/quotient sign.",
                "FM2 the wedge cofactor annihilates the presentation differential; determinant basis changes, contractible stabilization, common pullback presentations and homotopies give canonicality and arbitrary base change.",
                "FM3 the shifted perfect dual of the finite flat length family is fiberwise concentrated in degree0; finite-complex elimination gives the relative flat sheaf and Hom/Ext1 vanishings, hence the unique Cartier extension after every base change.",
            ],
            "decision": "Retain all three distinct local methods. This comparison adds no successful statement-only global proof and does not print or admit the candidate.",
            "bibliography_followup": "The Knudsen–Mumford fragment must carry an explicit verified status/note at its recorded bounded reading scope when it is integrated; no fresh primary opening was claimed.",
        },
        "master_hashes_observed": masters,
        "masters_modified_by_this_program": False,
        "chapter_admitted": False,
        "global_main_independent_reproof_requirement_met": False,
        "new_proof_or_source_opening_claimed_from_annex_review": False,
    }
    OUTPUT.write_text(json.dumps(receipt, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({"path": str(OUTPUT), "sha256": sha(OUTPUT), "created_utc": receipt["created_utc"], "annex_rows": sum(x["rows"] for x in reviewed), "inserted_lines_verified": 131}))


if __name__ == "__main__":
    main()
