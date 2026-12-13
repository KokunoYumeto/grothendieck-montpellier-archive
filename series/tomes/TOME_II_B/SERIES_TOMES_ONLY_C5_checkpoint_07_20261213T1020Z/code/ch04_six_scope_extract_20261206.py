#!/usr/bin/env python3
"""Bounded documentary extraction of six supplied source-index records."""
from pathlib import Path
import csv
import datetime
import hashlib
import io
import json
import re
import subprocess
import zipfile

WORK = Path("/workspace/scratch/5bf771930fc0")
STAGE = WORK / "memory_recovery_20261206_1233/TOME_II_B"
OUT = STAGE / "records/source_audits/ch04_six_scope_20261206"
SOURCE = WORK / "source/index/ENTRIES_TOME.tsv"
TARGETS = {
    "CL-SA07-201": ("U0149", "IDX-00953", "corner grading"),
    "CL-SA07-211": ("U0159", "IDX-00963", "wrong inverse support"),
    "CL-SA07-213": ("U0161", "IDX-00965", "dual/opposite compatibility"),
    "CL-SA07-214": ("U0162", "IDX-00966", "extreme components"),
    "CL-SA07-215": ("U0163", "IDX-00967", "six-dimensional algebra"),
    "CL-SA07-216": ("U0164", "IDX-00968", "Lefschetz locus"),
}

def sha(data):
    return hashlib.sha256(data).hexdigest()

def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        if path.read_bytes() != data:
            raise RuntimeError("Refusing to overwrite audit bytes: " + str(path))
    else:
        with path.open("xb") as stream:
            stream.write(data)
    if path.read_bytes() != data:
        raise RuntimeError("Readback mismatch: " + str(path))
    return {"path": str(path), "bytes": len(data), "sha256": sha(data)}

def json_bytes(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode("utf-8")

def parse_complete_prefix_fields(fragment):
    dec = json.JSONDecoder()
    pos = 0
    fields = {}
    ranges = {}
    incomplete = None
    while True:
        while pos < len(fragment) and (fragment[pos].isspace() or fragment[pos] == ","):
            pos += 1
        if pos == len(fragment):
            break
        begin = pos
        try:
            key, end = dec.raw_decode(fragment, pos)
            if not isinstance(key, str):
                raise ValueError("Field key is not a string")
            pos = end
            while pos < len(fragment) and fragment[pos].isspace():
                pos += 1
            if fragment[pos:pos+1] != ":":
                raise ValueError("Missing field colon")
            pos += 1
            while pos < len(fragment) and fragment[pos].isspace():
                pos += 1
            value_start = pos
            value, end = dec.raw_decode(fragment, pos)
            fields[key] = value
            ranges[key] = {"decoded_fragment_char_start": begin,
                           "decoded_fragment_char_end_exclusive": end,
                           "value_char_start": value_start}
            pos = end
        except (json.JSONDecodeError, ValueError, IndexError) as error:
            incomplete = {"char_start": begin, "tail": fragment[begin:],
                          "error": str(error)}
            break
    return fields, ranges, incomplete

raw = SOURCE.read_bytes()
lines = raw.splitlines(keepends=True)
offsets = [0]
for line in lines:
    offsets.append(offsets[-1] + len(line))
reader = csv.DictReader(io.StringIO(raw.decode("utf-8"), newline=""), delimiter="\t")
assert reader.fieldnames == ["eid","kind","source","volume","in_volume_inventory","statement_at","proof_at","questions","text"]
previous_line = reader.line_num
entries = []
for row in reader:
    start_line = previous_line + 1
    end_line = reader.line_num
    previous_line = end_line
    claim = row["eid"].split(":")[-1]
    if claim not in TARGETS:
        continue
    unit, index, topic = TARGETS[claim]
    record_raw = raw[offsets[start_line-1]:offsets[end_line]]
    fragment = row["text"]
    fields, field_ranges, incomplete = parse_complete_prefix_fields(fragment)
    original_rel = row["statement_at"].rsplit(":", 1)[0]
    candidates = [WORK / "source/runs" / original_rel,
                  WORK / "source" / original_rel]
    entry = {
        "unit": unit, "index": index, "claim": claim, "topic": topic,
        "source_file": str(SOURCE), "source_sha256": sha(raw),
        "source_physical_lines_inclusive": [start_line, end_line],
        "source_byte_interval_zero_based_half_open": [offsets[start_line-1], offsets[end_line]],
        "source_record_raw_sha256": sha(record_raw),
        "row": row,
        "decoded_text_characters": len(fragment),
        "decoded_text_utf8_bytes": len(fragment.encode("utf-8")),
        "decoded_text_sha256": sha(fragment.encode("utf-8")),
        "at_exact_4000_character_boundary": len(fragment) == 4000,
        "complete_prefix_fields": fields,
        "complete_field_decoded_offsets": field_ranges,
        "incomplete_tail_field": incomplete,
        "mathematical_statement_field_complete": "statement" in fields,
        "original_locator_as_supplied": row["statement_at"],
        "original_locator_unit_not_verified_without_source": True,
        "expected_original_candidates": [{"path": str(p), "exists": p.is_file()} for p in candidates],
    }
    entry["saved_raw_record"] = save(OUT / "excerpts" / (index + "_raw_tsv_record.txt"), record_raw)
    entry["saved_decoded_fragment"] = save(OUT / "excerpts" / (index + "_complete_supplied_text.txt"), fragment.encode("utf-8"))
    entry["saved_complete_statement_field"] = save(OUT / "excerpts" / (index + "_statement.txt"), fields["statement"].encode("utf-8"))
    entries.append(entry)
assert len(entries) == 6 and {x["claim"] for x in entries} == set(TARGETS)
save(OUT / "SIX_SOURCE_RECORDS_EXACT.json", json_bytes(entries))
commands = [
    ["rg","-l","--no-heading","-g","*.tsv","-g","*.json","-g","*.jsonl","-g","*.csv","-g","*.md","-g","*.tex","-g","*.txt",
     r"CL-SA07-(201|211|213|214|215|216)","source","source_updates"],
    ["rg","--files","source","source_updates","-g","*DOSSIER_MOTIFS*"],
]
searches = []
for command in commands:
    result = subprocess.run(command, cwd=WORK, check=False, capture_output=True)
    searches.append({"command": command, "cwd": str(WORK), "exit_code": result.returncode,
                     "stdout": result.stdout.decode("utf-8"), "stderr": result.stderr.decode("utf-8")})
archive = WORK / "source_updates/TOME_II_B_in_001/FIRST_VERSION_II_cp26_to_cp30.zip"
archive_result = {"path": str(archive), "exists": archive.is_file()}
if archive.is_file():
    with zipfile.ZipFile(archive) as handle:
        names = handle.namelist()
    matching = [x for x in names if "DOSSIER_MOTIFS" in x or "CL-SA07-" in x]
    archive_result.update({"member_count": len(names), "matching_member_names": matching,
                           "archive_sha256": sha(archive.read_bytes()),
                           "content_read_scope": "member names only; no unrelated archive member read"})
receipt = {
    "utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "purpose": "Documentary source scope only; not an independent mathematical proof",
    "source": {"path": str(SOURCE), "bytes": len(raw), "sha256": sha(raw)},
    "exact_identifier_searches": searches, "supplied_update_archive": archive_result,
    "summary": [{"unit": x["unit"], "index": x["index"], "claim": x["claim"],
                 "lines": x["source_physical_lines_inclusive"],
                 "characters": x["decoded_text_characters"],
                 "complete_statement": x["mathematical_statement_field_complete"],
                 "first_incomplete_field_tail": None if x["incomplete_tail_field"] is None else x["incomplete_tail_field"]["tail"][:90]}
                for x in entries],
    "no_root_newproof_files_read": True, "source_files_mutated": False,
    "production_mutated": False, "master_mutated": False,
}
result = save(OUT / "EXTRACTION_RECEIPT.json", json_bytes(receipt))
print(json.dumps({"receipt": result, "summary": receipt["summary"]}, ensure_ascii=False))
