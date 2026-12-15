#!/usr/bin/env python3
"""Record the bounded, post-freeze source comparison for eight Witt targets.

This program records hashes and exact mappings.  It does not infer a
mathematical verdict from source keywords or promote any common registry.
Run from any directory; the unpacked inputs must remain at their recorded
scratch-workspace paths.
"""
import csv
import hashlib
import json
import re
import zipfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parents[1]
SOURCE = WORKSPACE / "sources/TOME_II_A"
FINAL = WORKSPACE / "sources/TOME_II_A_AG_FINAL/index/STACKS_INTEGRATION_FINAL.jsonl"
CP30 = WORKSPACE / "retrieved/FIRST_VERSION_II_cp26_to_cp30.zip"
EXTERNAL = WORKSPACE / "external_sources/witt_covectors"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def receipt(path):
    data = path.read_bytes()
    return {"path": str(path), "bytes": len(data), "sha256": sha(data)}


def main():
    maps = [json.loads(x) for x in
            (ROOT / "records/CHAPTER04_REMAINING_WITT_COVECTORS_SOURCE_MAP_NOT_BLIND.jsonl")
            .read_text().splitlines() if x.strip()]
    ids = {x["source_id"] for x in maps}
    entries = {}
    with (SOURCE / "index/ENTRIES_TOME.tsv").open() as stream:
        for line, row in enumerate(csv.DictReader(stream, delimiter="\t"), 2):
            if row["eid"] in ids:
                # The supplied text cell omits the last closing brace.  Keep
                # its exact bytes/hash and record the parsing-only repair.
                raw = row["text"]
                try:
                    payload = json.loads(raw)
                    parsing = "none"
                except json.JSONDecodeError:
                    payload = json.loads(raw + "}")
                    parsing = "one closing brace appended in memory only"
                entries[row["eid"]] = (line, row, payload, parsing)
    assert set(entries) == ids

    final_rows = []
    final_count = 0
    pattern = re.compile(r"witt.{0,30}covector|covector.{0,30}witt|ghost component|"
                         r"witt ring.scheme|residue identification", re.I)
    keyword_matches = []
    for line, raw in enumerate(FINAL.read_text().splitlines(), 1):
        if not raw.strip():
            continue
        row = json.loads(raw)
        final_count += 1
        if row.get("eid") in ids or any(i in raw for i in ids):
            final_rows.append({"line": line, "row": row})
        text = str(row.get("title", "")) + "\n" + str(row.get("statement", ""))
        if pattern.search(text):
            keyword_matches.append({"line": line, "row": row})
    with (SOURCE / "index/LIBRARY.tsv").open() as stream:
        library_matches = [row for row in csv.DictReader(stream, delimiter="\t")
                           if any(i in "\n".join(row.values()) for i in ids)]

    target_data = [
        ("WC01", "classical theorem verified at cited scope", "classical Witt construction",
         ["thm:ch04-witt-schemes"],
         ["TomeACh04HesselholtWitt: Lemma 1, Proposition 2, pp. 1-3",
          "TomeACh04SerreLocalFields: II section 6, Theorems 6-7, pp. 40-42"]),
        ("WC02", "unrestricted statement refuted; flat-source sufficient replacement proved",
         "source correction; novelty not claimed",
         ["lem:ch04-ghost-detection-flat", "cex:ch04-ghost-detection"], []),
        ("WC03", "verified with coordinate Frobenius restricted to characteristic p",
         "classical operator construction",
         ["subsec:ch04-witt-operators", "eq:ch04-witt-fv"],
         ["TomeACh04HesselholtWitt: Lemmas 3 and 8, pp. 3 and 6",
          "TomeACh04SerreLocalFields: II section 6, pp. 42-44"]),
        ("WC04", "old h2 formula refuted; exponent correction and divisibility proved",
         "classical FV identity with source coordinate correction",
         ["comp:ch04-witt-integral-coordinate", "eq:ch04-witt-fv"],
         ["TomeACh04SerreLocalFields: II section 6, pp. 43-44"]),
        ("WC05", "verified as stated for perfect values; unrestricted comparison refuted",
         "classical covector construction; explicit scope check",
         ["prop:ch04-covector-comparison"], []),
        ("WC06", "classical theorem verified with perfect field and marked residue for DVR uniqueness",
         "classical strict p-ring theorem; manuscript scope clarification",
         ["thm:ch04-strict-witt-ring"],
         ["TomeACh04SerreLocalFields: II section 5, Theorem 3, p. 36, Proposition 10 and Theorem 5, pp. 38-39; II section 6, Theorem 8, p. 43",
          "TomeACh02KedlayaWitt: Lemmas 3.3.2 and 3.3.5; Proposition 3.3.6"]),
        ("WC07", "prescribed stagewise action verified; uniqueness from finite-field points refuted",
         "classical scalar transport with explicit source uniqueness correction; novelty not claimed",
         ["eq:ch04-covector-denominators", "eq:ch04-covector-field-identification",
          "prop:ch04-covector-scalar-action", "cex:ch04-covector-point-uniqueness"],
         ["TomeACh04HesselholtWitt: Lemma 5(iii), p. 4"]),
        ("WC08", "isolated mathematical clauses verified; physical uncertainties preserved",
         "separate handwritten occurrence of classical constructions",
         ["subsec:ch04-witt-operators", "prop:ch04-covector-comparison",
          "thm:ch04-strict-witt-ring", "prop:ch04-covector-scalar-action"],
         ["TomeACh04SerreLocalFields: II sections 5-6, pp. 36-44"]),
    ]
    out = []
    for original, (target, verdict, origin, labels, refs) in zip(maps, target_data):
        line, row, payload, parsing = entries[original["source_id"]]
        record = dict(original)
        record.update({
            "target": target,
            "original_entry": {
                "file": "sources/TOME_II_A/index/ENTRIES_TOME.tsv", "line": line,
                "raw_text_sha256": sha(row["text"].encode()),
                "raw_text_bytes": len(row["text"].encode()),
                "parsing_only_adjustment": parsing,
                "raw_hash_matches_isolation_map":
                    sha(row["text"].encode()) == original["source_versions"][0]["raw_sha256"],
                "statement_at": row["statement_at"], "proof_at": row["proof_at"],
                "original_lines": payload.get("lines", []),
                "original_status_on_pages": payload.get("status_on_pages"),
                "original_class": payload.get("class"),
                "original_fate": payload.get("fate"),
                "original_review_record": payload.get("review_record"),
            },
            "statement_faithfulness": verdict,
            "mathematical_origin": origin,
            "current_check": "fresh same-model derivation frozen before source proof comparison",
            "worker_model": "GPT-6 Astra Pro (OpenAI)",
            "effort": "not independently exposed",
            "human_expert_review": "none recorded",
            "output_file": "chapters/ch04_witt_covectors.tex",
            "output_labels": labels,
            "exact_opened_literature": refs,
            "final_integration_exact_eid_match": False,
            "library_result_number": None,
            "master_registry_mutated_by_worker": False,
            "post_freeze_mathematical_supplement": (
                "A ring-scheme-over-Z counterexample was derived in the final source-aware pass: "
                "X(A)=W_2(A) direct-sum A[p] as a square-zero extension via w_1; "
                "f(a,t)=a+(0,t^(p+1)). Ghosts equal the projection's ghosts, while the "
                "additive defect in F_p[t,s] is t^p s+t s^p. This extra strict-Z scope "
                "argument is not retroactively included in the frozen blind check."
                if target == "WC02" else None),
        })
        out.append(record)
    (ROOT / "records/CONTINUATION_WITT_COVECTORS_SOURCE_MAP.jsonl").write_text(
        "".join(json.dumps(x, ensure_ascii=False, sort_keys=True) + "\n" for x in out))

    leaves = list(range(3, 12)) + list(range(17, 26)) + [80, 81]
    leaf_receipts = [receipt(SOURCE / f"his_french/129/129_scan{n:03}.tex") for n in leaves]
    cp_names = ["work/book/bt_finite_dieudonne/PRIMARY_READING_129_002_013.md",
                "work/book/bt_finite_dieudonne/PRIMARY_READING_129_014_030.md",
                "work/book/bt_finite_dieudonne/PRIMARY_READING_129_047_055_080_082.md"]
    cp_reads = []
    with zipfile.ZipFile(CP30) as z:
        for name in cp_names:
            data = z.read(name)
            cp_reads.append({"member": name, "bytes": len(data), "sha256": sha(data),
                             "read_scope": "complete reading note, post-freeze"})
    external_receipts = []
    for name in ["Hesselholt_Witt_vectors.pdf", "Kedlaya_Witt_vectors.html"]:
        path = EXTERNAL / name
        if path.exists():
            external_receipts.append(receipt(path))
    report = {
        "recorded_at_utc": datetime.now(timezone.utc).isoformat(),
        "model": "GPT-6 Astra Pro (OpenAI)", "effort": "not independently exposed",
        "blind_freeze": receipt(ROOT / "checks/CONTINUATION_WITT_COVECTORS_BLIND_RECEIPT.json"),
        "frozen_derivation": receipt(ROOT / "records/CONTINUATION_WITT_COVECTORS_BLIND.md"),
        "frozen_sha256_expected": "7a39ab60a98777589e9eb73e6fc9f7fe2f462f967e9282d0935d77200e227b7f",
        "predecessor_post_freeze": receipt(ROOT / "records/ROOT_CHAPTER04_WITT_COVECTORS_STATEMENT_LED.md"),
        "original_entries": receipt(SOURCE / "index/ENTRIES_TOME.tsv"),
        "manuscript_full_transcriptions_read": leaf_receipts,
        "physical_scan_images_examined": False,
        "cp30_zip": receipt(CP30), "cp30_full_reading_notes": cp_reads,
        "final_integration": {**receipt(FINAL), "json_rows": final_count,
                              "exact_eid_matches": final_rows,
                              "narrow_title_statement_regex": pattern.pattern,
                              "narrow_keyword_matches": keyword_matches,
                              "interpretation": "bounded exact-eid and named-topic check; no claim to a complete subject search"},
        "library_catalogue": {**receipt(SOURCE / "index/LIBRARY.tsv"),
                              "exact_eid_matches": library_matches},
        "serre_opened_input": {**receipt(SOURCE / "library/D11_SerreLocalFields/D11_SerreLocalFields.txt"),
                                "edition": "Local Fields, English translation by M. J. Greenberg, Springer GTM 67, 1979",
                                "read_pages": "printed pages 36-44, completely; II sections 5-6",
                                "manuscript_french_citation_is_not_the_inspected_edition": True},
        "external_primary_sources": external_receipts,
        "kedlaya_web_reading": {
            "url": "https://kskedlaya.org/prismatic/sec_Witt.html",
            "opened_sections": "3.1-3.3; especially Lemmas 3.3.2 and 3.3.5 and Proposition 3.3.6",
            "local_snapshot": "not saved: subsequent urllib request returned HTTP 406; the prior web-tool reading succeeded",
            "local_content_hash_claimed": False,
        },
        "hesselholt_visual_formula_check": "PDF pages 1 and 4 rendered and visually inspected; Dwork condition v_p(n)>=1 and Lemma 5(iii) confirmed",
        "mathematical_verdict_not_inferred_by_this_program": True,
        "common_registries_modified": False,
    }
    assert report["frozen_derivation"]["sha256"] == report["frozen_sha256_expected"]
    assert not final_rows and not library_matches
    (ROOT / "checks/CONTINUATION_WITT_COVECTORS_SOURCES.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"targets": len(out), "full_manuscript_leaves": len(leaf_receipts),
                      "cp30_notes": len(cp_reads), "final_json_rows": final_count,
                      "final_eid_matches": len(final_rows),
                      "final_narrow_keyword_matches": len(keyword_matches),
                      "library_eid_matches": len(library_matches),
                      "raw_hashes_match": all(x["original_entry"]["raw_hash_matches_isolation_map"] for x in out),
                      "frozen_derivation_unchanged": True}, indent=2))


if __name__ == "__main__":
    main()
