#!/usr/bin/env python3
"""Append all86 incoming transfer dispositions without exposing mixed proof fields."""
from pathlib import Path
import csv
import datetime
import hashlib
import json
import re

B = Path(__file__).resolve().parents[1]
D = B / "records/CH04_SCOPE_ADJUDICATION_STAGE1_2026-12-05"
TARGET = B / "records/CH04_INCOMING_TRANSFER_ADJUDICATION_2026-12-05.tsv"
RECEIPT = B / "records/CH04_INCOMING_TRANSFER_ADJUDICATION_RECEIPT_2026-12-05.json"

def sha(b):
    return hashlib.sha256(b.encode() if isinstance(b, str) else b).hexdigest()

def table(p):
    with p.open() as f:
        return list(csv.DictReader(f, delimiter="\t"))

def info(p):
    return {"path": str(p), "sha256": sha(p.read_bytes()), "bytes": p.stat().st_size}

# Each mixed-field occurrence receives a separate disposition; these are not
# assertions of literal equality between old paragraphs and later declarations.
MIXED = {
  2: ("Chapter4", "U1089; current001 C.1c ledger", "Divisor-to-curve Lefschetz over complex n>=2 is injective with exact Griffiths cokernel. The pure current ledger witnesses that scope; the original mixed paragraph remains quarantined. Its prior accidental proof exposure is already recorded and is not reset."),
  3: ("Chapter4", "U1095", "The current formal statement gives universal A exactly at i=0 or2i=n. The older4000-character mixed C.1f witness remains truncated; the short ledger typo i0 is resolved by the later formal declaration, not silently corrected in the original."),
  4: ("Chapter4", "current001 C.1e ledger; U1088; U1089", "The V times P1 example asserts zero literal middle primitive kernel despite an infinite Griffiths cycle-class kernel. Preserve this specific vacuity counterexample separately from the general radical/stabilization formulas; no whole mixed body was displayed."),
  6: ("Chapter4; Chapter1 intersection conventions", "U1114;U1121", "IIB-C07 transfers the raw zero-section intersection example: Theta squared and the normal contribution -2degreeM are separate actual computations. The existing Chapter1 primitive example does not discharge them."),
  7: ("Chapter4", "U1113;U1124;U1130;U1141", "Atomic familyCH02-A41 requires the actual literal algebraic-equivalence A/A-prime/A-double-prime maps, ranges and affine localization separately. Repeated B-CE:letter-lefschetz IDs do not merge its four distinct families."),
  8: ("Chapter4", "current001 C.1c ledger", "Atomic familyCH02-A42 is specifically complex n>=2 divisor-to-curve injectivity with exact Griffiths cokernel. It is separate from the quintic failure and from generic Gysin."),
  9: ("Chapter4; Chapter12 generic restriction", "U1096", "Atomic familyCH02-A45 transfers the characteristic-zero geometric-generic Gysin image and excludes every-special-section assertions. U1096 separately records a later all-characteristic declaration; the stronger version is not inferred from the old alias."),
 10: ("Chapter4; Chapter12", "U1097", "Atomic familyCH02-A46 transfers all c<n<2c, a specified degree4c+2 construction, all complex embeddings, the positive top range and the generic-Gysin dependency. The explicit degree clause remains an additional source obligation beyond U1097's short formal statement."),
 11: ("Chapter4", "U1095", "Atomic familyCH02-A43 requires the full universal classification, finite source/infinite target for every1<=i<n/2, and the positive i=0 or2i=n cases. The scope record is not a completed proof."),
 12: ("Chapter4", "current001 C.1e ledger;U1088;U1089", "Atomic familyCH02-A49 is vacuous primitive positivity with nonzero Griffiths group. Fixed-variety positivity and universal positivity have different quantifiers and must remain distinct."),
 27: ("Chapter4", "U1113", "The older C.1b mixed paragraph and the complete formal quintic theorem are retained as separate versions. U1113 witnesses the actual group and hyperplane/complement claims; exact equality of every older explanatory clause is not asserted."),
 28: ("Chapter4", "current001 C.1c ledger", "This is a second exact C.1c mixed-field occurrence. Preserve its own map/source record and the prior accidental exposure; the rational injectivity/cokernel statement is supplied independently by the pure ledger."),
 29: ("Chapter4; exact low-dimensional scope recovery required", "", "The isolated heading says proved low-dimensional cases with restricted scope, but it does not identify every case or equivalence target. Do not equate this with the full universal A classification or with standard B for surfaces."),
 30: ("Chapter4", "current001 C.1e ledger;U1088;U1089", "This separate C.1e occurrence retains the same vacuity theme and its original mixed-witness hash. The current formal stabilization/radical declarations are companion witnesses, not a byte-equality replacement of its entire paragraph."),
 31: ("Chapter4", "U1095", "This second C.1f occurrence retains its own truncated4000-character witness. The later exact i=0 or2i=n classification is independently recorded; proof/history and missing original tail remain distinct."),
 32: ("Chapter4", "U1095", "C.1f-review is an inherited review occurrence attached to the universal-range family, not an additional theorem. Keep its original review provenance and do not count it as a new independent proof or admission."),
 33: ("Chapter4; Chapter3 quintic cycle input", "", "The heading specifies a generic quintic and an infinite-order difference of lines. The particular field, lines and order proof are not recovered from a pure declaration here; retain the4000-character witness and require its exact source statement."),
 34: ("Chapter4; Chapter12 geometric generic hyperplanes", "U1096;U1097", "C.1h concerns the exact Gysin image of a geometric generic hyperplane. Its older field/descent setup must be retained and compared against the later all-characteristic formal version; no assertion for all special hyperplanes is permitted."),
 35: ("Chapter4; Chapter12", "U1096;U1097", "C.1i asserts failure of every nontop universal A-prime/A-double-prime case. The positive top endpoint, c versus i=c-1 convention, actual defining field and every-embedding clause are independently witnessed in U1097; the older truncated mixed tail remains unavailable."),
 36: ("Chapter4", "U1089", "C.1j is the exact middle-positivity obstruction over C, expressed later as the Griffiths-kernel radical. Strict positivity, semidefiniteness and ordinary Hodge positivity on realized classes must stay distinct."),
 37: ("Chapter4; Chapter2 equivalence groups", "U1086", "The older C.1k heading names three consequences whereas U1086's later formal version lists four, including integral finite generation modulo torsion. Preserve both versions and compare the additional clause before any duplicate/equivalence claim."),
 40: ("Chapter5; Chapter4 input standardD", "U1084;U1085", "The older endpoint image criterion is tied to universal standardD. The later fixed-target criterion explicitly adds G_H^r(X)=0 and has a separate one-source/one-target version. Do not infer unconditional image lifting or collapse these quantifiers."),
 41: ("Chapter4", "U1088;U1092", "C.1o transfers projective-space stabilization of the exact positivity kernel. The d<=n formula, d>n vanishing and the threefold stabilization examples are retained as distinct current clauses; no whole-Chow semisimplicity follows."),
 42: ("Chapter4; Chapter9 Beauville decomposition", "U1088;U1094", "C.1p transfers the Beauville-graded test for abelian stabilizations. Preserve universal versus fixed-abelian quantification, all-ample versus symmetric-polarization formulas, and the exact nonpositive indices."),
 43: ("Chapter4; Chapter3 blowup geometry", "U1087;U1090;U1091", "C.1q contains the exceptional polynomial, ample-pencil test and stabilized-quintic comparison. Retain all three current formal witnesses, including normal-bundle/projectivization signs and required ambient G-vanishing; a single label cannot absorb them.")
}

def main():
    if TARGET.exists() or RECEIPT.exists():
        raise SystemExit("Append-only transfer review already exists")
    rows = table(D / "CH01_CH02_TRANSFER_OCCURRENCES.tsv")
    reviews = {}
    review_files = sorted(D.glob("UNIT_REVIEW_*.json"))
    for p in review_files:
        for r in json.loads(p.read_text())["reviews"]:
            reviews[r["unit_id"]] = (p, r)
    units = {r["unit_id"]: r for r in table(D / "STATEMENT_UNITS.tsv")}
    out = []
    originals = {}
    for row in rows:
        path = B / row["source_table"]
        if path not in originals:
            originals[path] = table(path)
        original = originals[path][int(row["logical_row"])-1]
        raw = original[row["source_statement_field"]]
        assert sha(raw) == row["source_statement_sha256"]
        ids = json.loads(row["unit_ids"])
        refs = []
        if ids:
            assert all(i in reviews for i in ids)
            home = " | ".join(dict.fromkeys(reviews[i][1]["home"] for i in ids))
            reason = " ".join(reviews[i][1]["reason"] for i in ids)
            refs = [str(reviews[i][0].relative_to(B)) + "#" + i for i in ids]
            state = "All retained pure witness text reviewed; original witness limits and missing definitions remain."
        elif row["source_table"] == "records/CH02_LATER_CHAPTER_TRANSFERS.tsv":
            home, companions, reason = MIXED[int(row["logical_row"])]
            refs = companions.split(";") if companions else []
            state = "Mixed original retained by hash/locator; exact current declarations or separately read scope fields supply only the stated bounded comparison."
        else:
            sid = row["source_id"]
            if sid == "IIB-C14":
                home = "Chapter4; Chapter2 Picard-Albanese prerequisites"
                reason = "This exact IDEA occurrence transfers mixed ample degree-one Lefschetz, both rational inverse maps and the exact exponent denominator as separate assertions. The denominator theorem alone does not close the mixed theorem. The three equal IDEA witnesses keep separate source/version records and inherited checks."
                refs = ["records/CH04_STATEMENT_INTAKE_SANITIZED_TARGETS_2026-12-05.md#S4", "U0142"]
            elif sid == "IIB-C23":
                home = "Chapter4"
                reason = "This IDEA transfers two cutoffs, actual degree projectors, primitive projectors and string projectors. These require their own operator statements; the integral universal algebra theorem alone does not discharge every clause."
                refs = ["U0149","U0150","U0151","U0154","U0157"]
            else:
                raise AssertionError(row["occurrence_id"])
            state = "Prior exact IDEA review and independently read mathematical scope fields retained; mixed IDEA mechanism body not re-displayed or certified."
        out.append({
            "occurrence_id": row["occurrence_id"],
            "source_table": row["source_table"],
            "logical_row": row["logical_row"],
            "source_id": row["source_id"] or row["eid"],
            "atomic_family_id": row["atomic_family_id"],
            "original_row_sha256": row["original_row_sha256"],
            "original_source_statement_sha256": row["source_statement_sha256"],
            "original_statement_characters": row["source_statement_characters"],
            "original_statement_locator": row["original_statement_locator"] or row["readable_locator"] or row["leaf_locator"] or row["source_locators"],
            "retained_unit_ids": row["unit_ids"],
            "mathematical_home": home,
            "individual_scope_reason": reason,
            "current_pure_witness_or_review_links": json.dumps(refs),
            "exact_duplicate_policy": "Literal statement hash equality only; IDs/labels/family names do not establish equality.",
            "read_and_recovery_state": state,
            "inherited_witness_limit": row["scope_completeness"] or row["witness_limit"] or row["quarantine"],
            "mathematical_admission": "none",
            "history_and_ownership": "Original occurrence/version/ID/ownership and prior checks retained; no source or master change."
        })
    with TARGET.open("w") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]), delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(out)

    ch03 = []
    for name in ["CH03_TRANSFER_ADMISSION_PROPOSAL.tsv","CH03_CONSOLIDATED_TRANSFER_PROPOSAL.tsv","CH03_CONSOLIDATED_INDEX_PROPOSAL.tsv"]:
        p = B / "records" / name
        rs = table(p)
        fields = [k for k in rs[0] if k in ["scope_families","current_disposition","current_clause_disposition","remaining_scope","individual_reason","source_and_proof_limit","proposed_mathematical_status","admission"]]
        hits = []
        for r in rs:
            found = {k:r[k] for k in fields if re.search(r"Chapter\s*(?:[4-9]|1[0-6])\b",r[k],re.I)}
            if found:
                hits.append({"occurrence_id":r.get("decision_id") or r.get("occurrence_id"),"source_id":r["source_id"],"matched_scope_fields":found})
        ch03.append({**info(p),"rows_scanned":len(rs),"fields_scanned":fields,"exact_named_later_home_matches":hits})
    receipt = {
        "at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "actor": "/root/blind_surface_final",
        "model": "GPT-6 Astra (OpenAI), ChatGPT Pro mode",
        "reasoning_effort": "not separately exposed",
        "human_check": False,
        "decision": "All86 incoming Chapter1/2 occurrences have an individual documentary home/scope disposition; this does not certify complete recovery or proof of their statements.",
        "counts": {"occurrences":len(out),"pure_witness_occurrences_reviewed":sum(bool(json.loads(x["retained_unit_ids"])) for x in out),"mixed_original_occurrences_kept_quarantined":sum(not json.loads(x["retained_unit_ids"]) for x in out),"source_tables":len(originals)},
        "input": info(D / "CH01_CH02_TRANSFER_OCCURRENCES.tsv"),
        "source_tables": [info(p) for p in originals],
        "output": info(TARGET),
        "read_review_batches": [info(p) for p in review_files],
        "read_evidence": [
            "Chunkd29d03: all39 pure statement units, all86 metadata rows and transfer-table schemas.",
            "Chunk72ebf5: mixed-field structural metadata only, not bodies; exact source statement hashes verified mechanically.",
            "Chunk9bc11d: canonical RESULTS_CITED statement fields C.1b,c,e,f, no key_step/status/proof fields.",
            "Chunkb86d41: complete current formal companion statements U1081-U1101.",
            "Chunk2df102: Chapter1 IDEA core destination and missing-clause fields only; mixed exact_statement and reason fields withheld.",
            "Chunkb29423: selected original mathematical remaining-scope fields and Chapter3 named-later-home matches. Those scope fields include short inherited method hints; this is declared documentary exposure, not a statement-only proof role."
        ],
        "chapter3_post_admission_check": {
            "admission": info(B / "records/CH03_CHAPTER_ADMISSION.json"),
            "tables": ch03,
            "finding": "Within these exact named-home scope fields, no new Chapter4 outgoing row is declared. One mixed-projective-tensor scope is explicitly earmarked for later Chapter6 reuse, appearing in one transfer source and two index occurrences. Preserve its finite-dimensional/projectivity/character hypotheses and Chapter3 proof scope.",
            "limit": "This is a bounded outgoing-table and named-home search, not a claim that every Chapter3 sentence or embedded original_record_json has been re-read. The earlier full Chapter3 annex review remains separate.",
            "open_global_claims": "The four Chapter3 global surface claims remain OPEN and may not be used as unconditional Chapter4 input."
        },
        "masters_modified": False,
        "frozen_inputs_modified": False,
        "mathematical_admission": False,
        "remaining_gates": [
            "Recover exact statements for ID-only leaf witnesses and exposition headings.",
            "Preserve older mixed/truncated paragraph tails as unavailable; current companion declarations do not establish whole-text equality.",
            "Bind all declared operators, cycle equivalences, coefficient fields, signs and primary hypotheses before proof/admission.",
            "Read and retain distinct proof/IDEA methods in the later authorized proof-comparison stage; this transfer scope review does not certify those methods."
        ]
    }
    RECEIPT.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"table":info(TARGET),"receipt":info(RECEIPT),"counts":receipt["counts"]},indent=2))

if __name__ == "__main__":
    main()
