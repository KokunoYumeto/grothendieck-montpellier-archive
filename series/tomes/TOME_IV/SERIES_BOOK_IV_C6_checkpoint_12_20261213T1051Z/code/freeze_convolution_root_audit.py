"""Bind the completed root proof/source/context review to the final packet."""
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter
import csv
import hashlib
import json
import re

R = Path(__file__).resolve().parents[1]
W = R.parent / "work_analysis/convolution_chapter"
A = R.parent / "work_analysis/convolution_root_independent"
WHO = "GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV root"
DEST = A / "CONVOLUTION_AUDIT_RECEIPT.json"
assert not DEST.exists()

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()

def read(path):
    with path.open(newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))

def write_rows(path, rows):
    assert not path.exists()
    with path.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)

def clean(text):
    return "".join(line for line in text.splitlines(keepends=True)
                   if not line.lstrip().startswith(r"\resultid{"))

now = datetime.now(timezone.utc).isoformat()
chapter = R / "chapters/06_convolution.tex"
text = chapter.read_text()
candidate = json.loads((W / "CHAPTER_CANDIDATE_RECEIPT.json").read_text())
assert candidate["numbers_final"]
assert candidate["chapter_sha256"] == sha(chapter)
assert candidate["chapter_mathematical_sha256"] == digest(clean(text))
assert candidate["aux_sha256"] == sha(R / "TOME.aux")
for name, value in candidate["files"].items():
    assert sha(W / name) == value, name

# Verify the exact map back to the pre-annotation text actually read by root.
layout_path = R / "records/CONVOLUTION_LAYOUT_REPAIRS.json"
layout = json.loads(layout_path.read_text())
assert sha(chapter) == layout["after_sha256"]
reversed_text = text
for item in reversed(layout["display_repairs"]):
    assert reversed_text.count(item["after"]) == 1
    reversed_text = reversed_text.replace(item["after"], item["before"], 1)
caption = layout["caption_repair"]
assert reversed_text.count("[" + caption["after"] + "]") == 1
reversed_text = reversed_text.replace("[" + caption["after"] + "]",
                                      "[" + caption["before"] + "]", 1)
assert digest(reversed_text) == layout["before_sha256"]
assert digest(clean(reversed_text)) == "35868603ee27a8f01750baea7c3e38c5ed9fea59c08f82d7e5cf2c0b277af4ce"

contexts = json.loads((W / "CHAPTER_STATEMENT_CONTEXTS.json").read_text())
dedup = json.loads((A / "CHAPTER_06_CONTEXT_EXACT_DEDUPLICATION.json").read_text())
parts = {item["id"]: item["text"] for item in dedup["parts"]}
changed_contexts = []
for label, item in dedup["mapping"].items():
    old = "\n\n".join(parts[number] for number in item["parts"])
    assert digest(old) == item["sha256"]
    if old != contexts[label]:
        assert old.replace(caption["before"], caption["after"]) == contexts[label]
        changed_contexts.append(label)
assert set(changed_contexts) == {"ex:conv-eight-three-five", "rem:conv-welch"}

formal = json.loads((W / "CHAPTER_PRINTED_STATEMENTS.json").read_text())
status = {item["label"]: item for item in read(W / "CHAPTER_STATUS_CANDIDATES.tsv")}
notes = json.loads((A / "CHAPTER_06_PER_LABEL_NOTES.json").read_text())
assert len(formal) == len(status) == len(notes) == len(contexts) == 45
assert {item["label"] for item in formal} == set(status) == set(notes) == set(contexts)
formal_verdicts = []
for item in formal:
    label = item["label"]
    s = status[label]
    statement = clean(item["statement_tex"])
    assert digest(statement) == item["statement_sha256"]
    assert statement in clean(text)
    assert item["environment"] == "definition" or item["proof_labels"]
    assert (item["environment"] == "definition") == (s["access_tier"] == "definition")
    reason = notes[label] + " Whole-statement source classification: " + s["tier_reason"]
    formal_verdicts.append({
        "label": label, "status": s["mathematical_status"], "origin": s["origin"],
        "statement_faithfulness": s["statement_faithfulness"],
        "formal_or_ai_check": "Root statement-input reconstruction frozen before the prepared proof comparison, with prior summary exposure retained. Exact whole-source, context and final-text comparison completed. The added integer-path proof is root-authored and separately targeted-checked by the chapter writer; no new root-independent claim is made for that addition.",
        "human_expert_review": "none recorded",
        "access_tier": s["access_tier"], "reason": reason,
        "statement_sha256": digest(statement),
        "context_sha256": digest(contexts[label]),
        "checked_by": WHO, "checked_at": now,
    })
assert Counter(item["access_tier"] for item in formal_verdicts) == {"a": 3, "d": 38, "definition": 4}
assert Counter(item["status"] for item in formal_verdicts) == {"proved": 38, "known, cited": 7}

rows = read(W / "CHAPTER_ROW_CANDIDATES.tsv")
assert len(rows) == 190 and all(item["coverage"] == "full" for item in rows)
assert Counter(item["proposed_status"] for item in rows) == {"proved": 163, "known, cited": 27}
source = {item["row_id"]: item for item in json.loads((W / "CHAPTER_SOURCE_ASSERTIONS.json").read_text())}
identity = json.loads((A / "CHAPTER_06_ASSERTION_IDENTITY_RESOLUTION.json").read_text())
assert sha(W / "CHAPTER_SOURCE_ASSERTIONS.json") == identity["source_assertions_sha256"]
assert len(source) == 190
verdicts = []
occurrences = []
for item in rows:
    row_id = item["row_id"]
    assertion = source[row_id]
    assert digest(assertion["available_assertion"]) == assertion["source_assertion_sha256"]
    assert digest(assertion["original_selected_assertion"]) == assertion["original_selected_assertion_sha256"]
    labels = item["printed_labels"].split(";")
    assert labels == assertion["printed_labels"]
    assert all(label in notes for label in labels)
    instances = json.loads(item["source_occurrences"])
    occurrences.extend(instances)
    verdicts.append({
        "row_id": row_id, "source_id": item["source_id"],
        "review_decision": "approved for exact new admission",
        "status": item["proposed_status"], "printed_labels": item["printed_labels"],
        "source_assertion_sha256": assertion["source_assertion_sha256"],
        "original_selected_assertion_sha256": assertion["original_selected_assertion_sha256"],
        "source_occurrence_count": len(instances),
        "individual_source_scope_reason": item["reason"] + " Root comparison for this exact available assertion: "
            + " | ".join(label + ": " + notes[label] for label in labels),
        "reviewer": WHO, "reviewed_at": now,
    })
assert len(occurrences) == 554
preserved = json.loads((W / "CHAPTER_HISTORICAL_CHECK_PRESERVATION.json").read_text())
assert preserved["historical_events"] == 147
assert sha(R.parent / preserved["historical_file"]) == preserved["historical_file_sha256"]
write_rows(A / "FORMAL_VERDICTS.tsv", formal_verdicts)
write_rows(A / "ROW_VERDICTS.tsv", verdicts)

evidence_names = [
    "FREEZE.json", "INDEPENDENT_REPROOF.md", "POST_FREEZE_COMPARISON.md",
    "POST_COMPARISON_RECEIPT.json", "FINITE_CONTROLS.json", "POST_COMPARISON_CONTROLS.json",
    "UNDERLYING_DRAFT_ASSERTIONS.json", "CHAPTER_06_PRIMARY_SCOPE_ADDENDUM.json",
    "CHAPTER_06_SYNTACTIC_COMPARISON.json", "CHAPTER_06_CONTENT_DIFF.txt",
    "CHAPTER_06_CONTEXT_EXACT_DEDUPLICATION.json", "CHAPTER_06_PER_LABEL_NOTES.json",
    "CHAPTER_06_ASSERTION_IDENTITY_RESOLUTION.json",
    "HORN_JOHNSON_PRINTED_PAGE_REVIEW.json", "HORN_JOHNSON_PRINTED_PROOF_REPAIR.md",
    "CURRENT_RUN_ATTRIBUTION_ADDENDUM.json", "FORMAL_VERDICTS.tsv", "ROW_VERDICTS.tsv",
]
record = {
    "created_at": now, "reviewer": WHO, "approved_for_admission": True,
    "approval_scope": "Complete mathematical text, all45 formal scopes,190 whole source assertions,554 occurrences, exact contexts, individual origins/access tiers, and human/AI provenance. Final PDF, quote and binding gates remain separately required.",
    "chapter_path": str(chapter.relative_to(R.parent)), "chapter_sha256": sha(chapter),
    "mathematical_text_sha256": digest(clean(text)),
    "stripping_rule": "Delete only complete resultid lines, preserving every other byte.",
    "full_chapter_read": True, "formal_statement_count": 45,
    "formal_status_counts": dict(Counter(item["status"] for item in formal_verdicts)),
    "access_tier_counts": dict(Counter(item["access_tier"] for item in formal_verdicts)),
    "contexts_approved": True, "context_sha256": sha(W / "CHAPTER_STATEMENT_CONTEXTS.json"),
    "inventory_context_review": {
        "all_45_contexts_read": True,
        "empty_contexts_approved_as_self_contained": [label for label, value in contexts.items() if not value.strip()],
        "exact_context_read_map": str((A / "CHAPTER_06_CONTEXT_EXACT_DEDUPLICATION.json").relative_to(R.parent)),
        "later_changes_verified_by_exact_inverse": changed_contexts,
        "later_change_scope": "Only the shorter binary-corollary caption; every hypothesis and mathematical context is otherwise byte-identical.",
    },
    "eligible_inventory_row_ids": [item["row_id"] for item in rows],
    "eligible_row_statuses": {item["row_id"]: item["proposed_status"] for item in rows},
    "source_occurrences": 554, "historical_events_preserved": 147,
    "source_assertion_identity_resolution_sha256": sha(A / "CHAPTER_06_ASSERTION_IDENTITY_RESOLUTION.json"),
    "candidate_files": candidate["files"],
    "candidate_receipt_sha256": sha(W / "CHAPTER_CANDIDATE_RECEIPT.json"),
    "root_evidence_files": {name: sha(A / name) for name in evidence_names},
    "layout_repair_receipt_sha256": sha(layout_path),
    "bibliography_verification_receipt_sha256": sha(R / "records/CONVOLUTION_BIBLIOGRAPHY_VERIFIED_ADDENDUM.json"),
    "independence_boundary": json.loads((A / "FREEZE.json").read_text()),
    "additional_root_authorship": "The direct integer-path lemma was written by root after its separate main reconstruction and checked by the writer. Its proof is not counted as an independent root reproof of the root's own later text.",
    "source_corrections": "The manuscript3-by5 locator is folio14; MWW's entrywise intermediate step has an explicit counterexample and partial-sum repair; HJ's p167 padding choice and p168 completion are corrected with direct inspected-page evidence. The cited theorems remain proved at their actual scopes.",
    "no_authoritative_table_mutation": True,
}
DEST.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n")
gate = R / "records/GATES_CONVOLUTION.md"
assert not gate.exists()
gate.write_text(
    "# Chapter6 mathematical admission gates\n\n"
    + "Reviewed by " + WHO + " at " + now + ".\n\n"
    + "The whole chapter,45 exact formal blocks and their contexts,190 complete available source assertions, "
    + "554 occurrences and147 historical events are bound in the independent audit. "
    + "The original190 selected strings remain alongside36 recovered formal draft assertions. "
    + "The18 source reclassifications and10 tightened family mappings were individually compared. "
    + "Three exact Grothendieck statements have tier a;38 fully proved refinements have tier d;four definitions retain definition status. "
    + "No human expert review is claimed. Actual source image/proof scopes and the separate prior-exposure boundaries are recorded.\n\n"
    + "The proof controls cover ordered noncommutative maps, finite/infinite groups, empty supports, "
    + "zero-weight endpoints, exact/proper kernels, odd/even labels, all overlap equality cases, "
    + "integer and prime-cycle comparisons, composite failures, binary compression and Welch's full domains. "
    + "The explicit layout inverse preserves all equations and hypotheses; the shorter caption preserves its adjacent human credit.\n\n"
    + "This is the mathematical/source gate. Both final PDFs, logs, quote review and actual page-image bindings "
    + "must pass the separate final-page transaction before inventory admission.\n"
    + "\n## Individual formal decisions\n\n"
    + "\n\n".join("### " + item["label"] + "\n\n"
        + item["status"] + "; access tier " + item["access_tier"] + ". "
        + item["reason"] for item in formal_verdicts) + "\n"
)
print(json.dumps({
    "audit_sha256": sha(DEST), "formal_verdicts_sha256": sha(A / "FORMAL_VERDICTS.tsv"),
    "row_verdicts_sha256": sha(A / "ROW_VERDICTS.tsv"), "gates_sha256": sha(gate),
    "formal_statements": 45, "eligible_rows": 190, "source_occurrences": 554,
}, indent=2))
