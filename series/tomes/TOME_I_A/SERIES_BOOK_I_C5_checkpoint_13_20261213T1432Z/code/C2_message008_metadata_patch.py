"""Apply the reviewed source-identity warning and bounded French reading addendum.

No proof/adjudication/event/printed-text changes. Original receipts stay immutable.
"""
from pathlib import Path
import csv
import datetime
import hashlib
import io
import json

ROOT = Path(__file__).resolve().parents[2]
PACKET = ROOT / "records/C2/MESSAGE_008_SOURCE_AUDIT"
sha = lambda data: hashlib.sha256(data).hexdigest()
proposal = json.loads((PACKET / "CURRENT_METADATA_PATCH_V1.json").read_text())
prepared = []
for change in proposal["changes"]:
    path = ROOT / change["file"]
    old = path.read_bytes()
    assert sha(old) == change["before_sha256"], path
    if "fields" in change:
        lines = old.splitlines(keepends=True)
        matches = [i for i, line in enumerate(lines)
                   if line.startswith((change["row_id"] + "\t").encode())
                   and ("\t" + change["citation_key"] + "\t").encode() in line]
        assert len(matches) == 1, matches
        i = matches[0]
        replacement = lines[i]
        for delta in change["fields"].values():
            before, after = delta["before"].encode(), delta["after"].encode()
            assert replacement.count(before) == 1
            replacement = replacement.replace(before, after, 1)
        lines[i] = replacement
        new = b"".join(lines)
        old_rows = list(csv.DictReader(io.StringIO(old.decode()), delimiter="\t"))
        new_rows = list(csv.DictReader(io.StringIO(new.decode()), delimiter="\t"))
        assert len(old_rows) == len(new_rows)
        changed = [(a, b) for a, b in zip(old_rows, new_rows) if a != b]
        assert len(changed) == 1
        assert {k for k in changed[0][0] if changed[0][0][k] != changed[0][1][k]} == set(change["fields"])
        scope = {"changed_candidate_rows": 1, "changed_fields": list(change["fields"])}
    else:
        addition = (PACKET / change["append_source"]).read_bytes()
        header, body = addition.split(b"\n", 1)
        assert old.split(b"\n", 1)[0].rstrip(b"\r") == header.rstrip(b"\r")
        assert old.endswith(b"\n")
        old_rows = list(csv.DictReader(io.StringIO(old.decode()), delimiter="\t"))
        add_rows = list(csv.DictReader(io.StringIO(addition.decode()), delimiter="\t"))
        assert len(add_rows) == change["row_count_change"] == 18
        old_keys = {r["source_key"] for r in old_rows}
        assert all(r["source_key"] not in old_keys for r in add_rows)
        assert len({r["source_key"] for r in add_rows}) == 18
        new = old + body
        scope = {"historical_bytes_preserved_as_prefix": True, "source_reading_rows_added": 18,
                 "source_keys": [r["source_key"] for r in add_rows]}
    assert sha(new) == change["after_sha256"], path
    prepared.append((path, old, new, scope))

unchanged = [ROOT / "TOME_I_A" / p for p in
             ["PROVENANCE.tsv", "LITERATURE.tsv", "CHECK_EVENTS.tsv", "records/CURRENT_RUN_CHECK_EVENTS.tsv",
              "INVENTORY.tsv", "TOME.pdf", "TOME_WITH_HIS_TEXT.pdf"]]
before_unchanged = {str(p.relative_to(ROOT)): sha(p.read_bytes()) for p in unchanged}
for path, old, new, scope in prepared:
    assert path.read_bytes() == old
    path.write_bytes(new)
    assert sha(path.read_bytes()) == sha(new)
assert all(sha(p.read_bytes()) == before_unchanged[str(p.relative_to(ROOT))] for p in unchanged)
receipt = {
    "applied_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "who": "GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/integrate_tome_a",
    "review": "A_DISTINCT_METADATA_REVIEW.md",
    "proposal_sha256": sha((PACKET / "CURRENT_METADATA_PATCH_V1.json").read_bytes()),
    "exact_proposed_after_hashes_matched": True,
    "changes": [dict(path=str(p.relative_to(ROOT)), before_sha256=sha(old), after_sha256=sha(new), **scope)
                for p, old, new, scope in prepared],
    "unchanged_hashes": before_unchanged,
    "mathematical_movement": False,
    "new_proof_check_count": 0,
    "historical_reader_dates_and_scope": "Preserved. Appended readings retain the source worker's own attribution and original actual timestamps.",
    "scope": "Metadata review and application only. No new primary-source reading by the integrator is claimed.",
}
out = PACKET / "A_METADATA_APPLICATION_RECEIPT.json"
assert not out.exists()
out.write_text(json.dumps(receipt, indent=2) + "\n")
out.chmod(0o444)
print(json.dumps({"receipt": str(out), "sha256": sha(out.read_bytes()), "changes": receipt["changes"]}))
