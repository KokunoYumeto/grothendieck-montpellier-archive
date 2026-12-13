"""Validate and repair the 23 omitted Chapter 6 per-EID library aliases.

Preparation and execution are separate.  With no flag this validates and prints
the proposed receipt without writing anything.  Root may execute with --apply
after the checkpoint release.  The inventory and immutable admission, audit,
candidate, and checking records are never changed.  This is a link/annotation
correction, not a mathematical check or a fresh admission.
"""
from pathlib import Path
from datetime import datetime, timezone
import argparse
import csv
import difflib
import hashlib
import io
import json
import os
import re


ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT.parent
WORK = BASE / "work_analysis/convolution_chapter"
CANDIDATES = ROOT / "records/CONVOLUTION_MISSING_LIBRARY_LINK_CANDIDATES.tsv"
PREPARATION = ROOT / "records/CONVOLUTION_MISSING_LIBRARY_LINK_PREPARATION.json"
RECEIPT = ROOT / "records/CONVOLUTION_LIBRARY_ALIAS_CORRECTION.json"
CHAPTER = ROOT / "chapters/06_convolution.tex"
LINKS = ROOT / "LIBRARY_LINKS.tsv"
FIELDS = ["eid", "library_number", "tome", "label", "theorem_number", "page"]


def sha_bytes(value):
    return hashlib.sha256(value).hexdigest()


def sha(path):
    return sha_bytes(path.read_bytes())


def table(path):
    with path.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream, delimiter="\t")
        return reader.fieldnames, list(reader)


def stripped(text):
    return "".join(line for line in text.splitlines(keepends=True)
                   if not line.lstrip().startswith(r"\resultid{"))


def encoded(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="Apply the validated annotation/link correction.")
    args = parser.parse_args()
    assert not RECEIPT.exists(), "An immutable correction receipt already exists; do not repeat the transaction."

    preparation = json.loads(PREPARATION.read_text())
    assert sha(CANDIDATES) == preparation["candidate_sha256"]
    assert preparation["missing_eid_count"] == preparation["candidate_link_count"] == 23
    for name, expected in preparation["input_hashes"].items():
        assert sha(BASE / name) == expected, "Input changed since preparation: " + name

    admission_path = ROOT / "records/CONVOLUTION_ADMISSION_RECEIPT.json"
    changes_path = ROOT / "records/CONVOLUTION_ADMISSION_CHANGES.json"
    admission = json.loads(admission_path.read_text())
    changes = {item["row_id"]: item for item in json.loads(changes_path.read_text())}
    assert sha(CHAPTER) == admission["chapter_sha256"]
    before_chapter = CHAPTER.read_bytes()
    chapter_text = before_chapter.decode()
    mathematical_hash = sha_bytes(stripped(chapter_text).encode())
    assert mathematical_hash == admission["mathematical_text_sha256"]

    _, proposed = table(CANDIDATES)
    link_fields, links = table(LINKS)
    assert link_fields == FIELDS
    _, inventory_rows = table(ROOT / "INVENTORY.tsv")
    inventory = {row["row_id"]: row for row in inventory_rows}
    _, library_rows = table(BASE / "source_tome/index/LIBRARY.tsv")
    library = {row["eid"]: row for row in library_rows}
    _, selected_rows = table(WORK / "CHAPTER_ROW_CANDIDATES.tsv")
    selected = {row["row_id"]: row for row in selected_rows}
    assert len(proposed) == len({row["eid"] for row in proposed}) == 23
    assert len({row["inventory_row_id"] for row in proposed}) == 23
    assert len({row["label"] for row in proposed}) == 23

    aux_path = ROOT / "TOME.aux"
    pages = {match[1]: (match[2], match[3]) for match in re.finditer(
        r"\\newlabel\{([^}]+)\}\{\{([^}]*)\}\{([^}]+)\}", aux_path.read_text())}
    printed_labels = set(re.findall(r"\\label\{([^}]+)\}", chapter_text))
    all_printed_labels = set(pages)
    have = {row["eid"].strip() for row in links}
    want = {row["source_id"].strip() for row in inventory_rows
            if row["source_id"].strip() in library
            and row["printed_label"].strip() in all_printed_labels}
    assert want - have == {row["eid"] for row in proposed}, "The exact checker deficit changed."

    annotations = []
    for row in proposed:
        row_id, eid, label = row["inventory_row_id"], row["eid"], row["label"]
        current = inventory[row_id]
        source = library[eid]
        chosen = selected[row_id]
        admitted = changes[row_id]
        assert current["source_id"] == admitted["after"]["source_id"] == eid
        assert current["printed_label"] == admitted["after"]["printed_label"] == label
        assert current["status"] == admission["eligible_row_statuses"][row_id] == chosen["proposed_status"]
        assert chosen["coverage"] == "full"
        assert label in admitted["reviewed_labels"]
        assert row["approved_full_destinations"].split(";") == chosen["printed_labels"].split(";")
        assert set(chosen["printed_labels"].split(";")) == set(admitted["reviewed_labels"])
        assert row["library_number"] == source["library_number"]
        assert row["url"] == source["url"]
        assert row["survivor_field_retained"] == source["survivor"]
        assert row["tome"] == "TOME_IV"
        assert label in printed_labels and (row["theorem_number"], row["page"]) == pages[label]
        assert re.fullmatch(r"[0-9ivxlcdm]+", row["page"], re.I)
        assert re.fullmatch(r"[0-9]+\.[0-9]+", row["library_number"])
        assert eid not in have
        assert row["reason"] == chosen["reason"]
        assert not any(c in row["url"] for c in "{}\\\n\r")
        marker = r"\label{" + label + "}"
        assert chapter_text.count(marker) == 1
        annotation = (r"\resultid{\href{" + row["url"].replace("#", r"\#")
                      + "}{results library " + row["library_number"] + "}}\n")
        assert annotation not in chapter_text
        end = chapter_text.index("\n", chapter_text.index(marker)) + 1
        chapter_text = chapter_text[:end] + annotation + chapter_text[end:]
        annotations.append({"inventory_row_id": row_id, "eid": eid, "label": label,
                            "annotation_tex": annotation.rstrip("\n"),
                            "reason": row["reason"], "exact_identity_reason": row["exact_identity_reason"]})

    after_chapter = chapter_text.encode()
    assert stripped(before_chapter.decode()) == stripped(chapter_text)
    assert sha_bytes(stripped(chapter_text).encode()) == mathematical_hash
    before_links = LINKS.read_bytes()
    assert before_links.endswith(b"\n")
    output = io.StringIO(newline="")
    writer = csv.DictWriter(output, fieldnames=FIELDS, delimiter="\t", lineterminator="\n")
    writer.writerows({field: row[field] for field in FIELDS} for row in proposed)
    after_links = before_links + output.getvalue().encode()
    resulting = list(csv.DictReader(io.StringIO(after_links.decode()), delimiter="\t"))
    assert resulting[:len(links)] == links
    assert len(resulting) == len(links) + 23
    assert not want - {row["eid"] for row in resulting}

    protected = [ROOT / "INVENTORY.tsv", ROOT / "CHECK_EVENTS.tsv", ROOT / "PROVENANCE.tsv",
                 ROOT / "records/STATEMENT_STATUS.tsv", ROOT / "records/INTEGRATION_LINKS.tsv",
                 admission_path, changes_path, CANDIDATES, PREPARATION,
                 WORK / "CHAPTER_CANDIDATE_RECEIPT.json",
                 BASE / "work_analysis/convolution_root_independent/CONVOLUTION_AUDIT_RECEIPT.json"]
    protected_hashes = {str(path.relative_to(BASE)): sha(path) for path in protected}
    receipt = {
        "prepared_script": "TOME_IV/code/repair_convolution_library_aliases.py",
        "script_sha256": sha(Path(__file__)),
        "kind": "Post-admission per-EID library link and printed annotation correction",
        "applied": args.apply,
        "applied_at": datetime.now(timezone.utc).isoformat() if args.apply else None,
        "actor": "GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV root execution",
        "admission_receipt_sha256": sha(admission_path),
        "preparation_receipt_sha256": sha(PREPARATION),
        "candidate_file_sha256": sha(CANDIDATES),
        "aux_sha256": sha(aux_path),
        "source_library_sha256": sha(BASE / "source_tome/index/LIBRARY.tsv"),
        "links_before": len(links), "links_added": 23, "links_after": len(resulting),
        "library_links_before_sha256": sha_bytes(before_links),
        "library_links_after_sha256": sha_bytes(after_links),
        "chapter_before_sha256": sha_bytes(before_chapter),
        "chapter_after_sha256": sha_bytes(after_chapter),
        "stripped_source_before_sha256": mathematical_hash,
        "stripped_source_after_sha256": sha_bytes(stripped(chapter_text).encode()),
        "stripped_source_byte_identical": True,
        "inventory_statuses_changed": 0, "new_mathematical_check_events": 0,
        "immutable_records_preserved": protected_hashes,
        "annotations": annotations,
        "page_scope": "The supplied numbers/pages are from the admitted auxiliary file. The added annotations require a separate rebuild and page review; this receipt makes no claim about the rebuilt PDF.",
        "cause": preparation["defect"],
    }
    if not args.apply:
        print(json.dumps(receipt, ensure_ascii=False, indent=2))
        return

    backup = ROOT / "records/convolution/library_alias_correction_before"
    assert not backup.exists(), "The correction backup already exists."
    backup.mkdir(parents=True)
    (backup / "06_convolution.tex").write_bytes(before_chapter)
    (backup / "LIBRARY_LINKS.tsv").write_bytes(before_links)
    diff_path = ROOT / "records/CONVOLUTION_LIBRARY_ALIAS_CORRECTION.diff"
    diff = "".join(difflib.unified_diff(before_chapter.decode().splitlines(keepends=True),
                                     chapter_text.splitlines(keepends=True),
                                     fromfile="admitted/06_convolution.tex",
                                     tofile="annotations-corrected/06_convolution.tex"))
    temporary = []
    try:
        for path, data in [(CHAPTER, after_chapter), (LINKS, after_links)]:
            temp = path.with_name(path.name + ".library-alias-tmp")
            assert not temp.exists()
            temp.write_bytes(data)
            temporary.append((temp, path))
        for temp, path in temporary:
            os.replace(temp, path)
        assert sha(CHAPTER) == receipt["chapter_after_sha256"]
        assert sha(LINKS) == receipt["library_links_after_sha256"]
        for name, expected in protected_hashes.items():
            assert sha(BASE / name) == expected, "Protected record changed: " + name
        diff_path.write_text(diff)
        receipt["exact_annotation_diff"] = str(diff_path.relative_to(BASE))
        receipt["exact_annotation_diff_sha256"] = sha(diff_path)
        RECEIPT.write_bytes(encoded(receipt))
    except BaseException:
        CHAPTER.write_bytes(before_chapter)
        LINKS.write_bytes(before_links)
        for temp, _ in temporary:
            if temp.exists():
                temp.unlink()
        raise
    print(json.dumps({"receipt": str(RECEIPT), "receipt_sha256": sha(RECEIPT),
                      "links_added": 23, "links_after": len(resulting),
                      "chapter_sha256": sha(CHAPTER),
                      "stripped_source_sha256": mathematical_hash}, indent=2))


if __name__ == "__main__":
    main()
