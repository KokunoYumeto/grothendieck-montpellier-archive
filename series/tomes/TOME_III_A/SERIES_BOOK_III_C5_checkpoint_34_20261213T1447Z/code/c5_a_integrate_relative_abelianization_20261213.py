"""Prepare, verify or explicitly apply the reviewed 01v append-only proposal.

Preparation writes only a reconstructible patch plan and bounded review files.
No before/staged register snapshots are made. Canonical mutation occurs only
under the explicit apply action with the exact reviewed plan digest.
"""
from pathlib import Path
from datetime import datetime, timezone
import argparse
import base64
import collections
import csv
import difflib
import hashlib
import io
import json
import os
import re
import tempfile

A = Path(__file__).resolve().parents[1]
P = A / "records/C5_workers/relative_abelianization_monograph_proposal_01"
D = A / "records/C5_root/relative_abelianization_integration_20261213"
DR = A / "records/C5_workers/relative_abelianization_integration_driver_01"
OLD_DRIVER = A / "code/c5_a_integrate_complete_quadratic_cut_20261213.py"
WHO = "GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root"
PREPARER = "GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / native_c_finalize"
RID = "A-3e707300244dd0976277"
LABEL = "prop:aq-relative-abelianization-splitting"
BODY = "chapters/01v_relative_abelianization_splitting.tex"
FIXED = {
    P / "FRAGMENT_MANIFEST.json": "736f48873b085bc1800036c4b6e36af3697ad443fe927d68926bf747ccf5d714",
    P / "RELATIVE_ABELIANIZATION_SPLITTING_PROPOSED_v2.tex": "78fd236ec8c18d6e24adf4494dfd39948c2aa7d051f925386ae9a9771bde8ec7",
    P / "FINAL_ACCEPTANCE_BINDINGS.json": "7776ca6fa70c7f3bad831a630a66c9366791574a3c4921752a6a4652409eb26c",
    OLD_DRIVER: "34ce2c450e5f8c24dfc558f13ec7add5c3fc904fd2300335655fb402971e5caf",
    A / "records/C5_root/relative_abelianization_derivation_20261213/ROOT_FINAL_FRAGMENT_REVIEW.json":
        "b5c822a3154986a93bf0484758cc4a92b7c0dae3a8902168bb0c5a13e15d7943",
}
csv.field_size_limit(10**9)
sha = lambda b: hashlib.sha256(b).hexdigest()
now = lambda: datetime.now(timezone.utc).isoformat()


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def checkpins(pins):
    for path, digest in pins.items():
        require(sha(Path(path).read_bytes()) == digest, "Pin changed: " + str(path))


def parse_table(raw):
    """Return parsed cells and exact physical bytes for each CSV record."""
    text = raw.decode("utf-8")
    lines = io.StringIO(text, newline="").readlines()
    reader = csv.reader(io.StringIO(text, newline=""), delimiter="\t")
    fields = next(reader)
    previous = reader.line_num
    header_raw = "".join(lines[:previous]).encode("utf-8")
    rows, raw_records = [], []
    for cells in reader:
        require(len(cells) == len(fields), "Malformed TSV row")
        rows.append(dict(zip(fields, cells)))
        raw_records.append("".join(lines[previous:reader.line_num]).encode("utf-8"))
        previous = reader.line_num
    require(header_raw + b"".join(raw_records) == raw, "TSV span accounting")
    return fields, rows, header_raw, raw_records


def table(path):
    fields, rows, _, _ = parse_table(Path(path).read_bytes())
    return fields, rows


def encode(fields, rows, header=False):
    out = io.StringIO(newline="")
    writer = csv.DictWriter(out, fields, delimiter="\t", lineterminator="\n")
    if header:
        writer.writeheader()
    writer.writerows(rows)
    return out.getvalue().encode("utf-8")


def source(name):
    return str(P / name)


def literal_notes():
    return {
        "NEW_FINDINGS.md": r"""## The whole relative factor in the abelianization

The local proposition prop:aq-relative-abelianization-splitting identifies the actual product \(\widehat{\mathrm{GT}}^{\mathrm{ab}}\simeq\widehat{\mathbb Z}^{\times}\times B_{\mathrm{rel}}\). Two complete proofs are retained: universal factorization of finite abelian characters and an explicit inverse in the abelianization. The arithmetic application passes through the actual image \(H_{\mathbb Q}\) using Kronecker--Weber. The equality \(B_{\mathrm{rel}}=0\) is equivalent to \(M_{\mathrm{glob}}=\overline{[G,G]}\), the assertion asked by Lochak and Schneps in their 2006 Question 1.2, author PDF p. 5. This does not decide the equality or infer its present-day status. The two stronger gentle-group native occurrences remain unchanged.
""",
        "OPEN_DECISIONS.md": r"""## Boundary after the relative abelianization splitting

The whole retained relative factor is now identified with \(\ker\lambda^{\mathrm{ab}}\) and with \(M_{\mathrm{glob}}/\overline{[G,G]}\). Its vanishing remains undecided by the present arguments. The exact historical correspondence is to Lochak--Schneps (2006), Section 1, Question 1.2, using author PDF pp. 3 and 5; no current field-status assertion follows. The received native occurrences 137.27 and 848.38 have additional gentle-group claims and keep their prior undecided status. The all-prime character criterion concerns a profinite abelian factor and does not replace it with a single-prime test.
""",
        "PROGRESS_LEDGER.md": r"""## Relative abelianization integrated

The actual integration time is recorded in records/C5_root/relative_abelianization_integration_20261213/INTEGRATION.json. One local proposition is integrated with both complete abstract proofs, the actual arithmetic-image application and the exact historical-question equivalence. Two targeted mathematical checks retain their actual dates and distinct scopes. Conversion, distinct human-source verification, bibliography work and integration create no additional CHECK or independent event. Both received gentle-group rows and all catalogue links remain unchanged. No chapter admission or PDF promotion occurs in this transaction.
""",
        "TOME_PLAN.md": r"""### Relative abelianization and the historical equality

Place chapters/01v_relative_abelianization_splitting.tex after the complete quadratic cut. Preserve the finite-character proof and the explicit-inverse proof in full, followed by the actual arithmetic-image application of Kronecker--Weber and the calculation of \(\ker\lambda^{\mathrm{ab}}\). Credit the comparable AI source for the shared arithmetic-section and relative-character method, and Lochak--Schneps for the precise 2006 question. The relative vanishing and the stronger gentle-source clauses remain separate decisions. New PDFs require the subsequent complete build and page review.
""",
    }


def make_operations():
    ops = []
    for name, part, key, count, columns in [
        ("INVENTORY.tsv", "INVENTORY_LOCAL_PROPOSED_22COL.tsv", "row_id", 1, 22),
        ("CHECK_EVENTS.tsv", "CHECK_EVENTS_PROPOSED_8COL.tsv", "check_id", 2, 8),
        ("PROVENANCE.tsv", "PROVENANCE_FINAL_9COL.tsv", None, 3, 9),
        ("HUMAN_ACCESS_TIERS.tsv", "HUMAN_ACCESS_TIER_PROPOSED_5COL.tsv", "statement_id", 1, 5),
    ]:
        ops.append(dict(path=name, kind="append_table", source=source(part),
                        key=key, records=count, columns=columns))
    ops += [
        dict(path="LITERATURE.tsv", kind="literature_delta",
             source=source("LITERATURE_FINAL_9COL.tsv"),
             delta=source("LITERATURE_FINAL_FIELD_DELTAS.json")),
        dict(path="TOME_references.bib", kind="append_bibliography",
             source=source("BIBLIOGRAPHY_ADDITIONS_PROPOSED.bib")),
        dict(path="TOME_BODY.tex", kind="insert_after",
             anchor="\\input{chapters/01u_complete_quadratic_residual_normalization.tex}\n",
             insertion="\\input{" + BODY + "}\n"),
        dict(path=BODY, kind="create_from_source",
             source=source("RELATIVE_ABELIANIZATION_SPLITTING_PROPOSED_v2.tex")),
    ]
    for name, part in [
        ("REPORT.md", "REPORT_ADDITION.md"),
        ("DECISIVE_STEPS.md", "DECISIVE_STEPS_ADDITION.md"),
        ("chapters/00_new_findings.tex", "NEW_FINDINGS_ADDITION.tex"),
    ]:
        ops.append(dict(path=name, kind="append_source", source=source(part)))
    ops.append(dict(path="NOTATION.md", kind="append_notation",
                    source=source("NOTATION_PROPOSED.tsv")))
    for name, text in literal_notes().items():
        ops.append(dict(path=name, kind="append_literal", text=text))
    require(len({op["path"] for op in ops}) == len(ops), "Duplicate target")
    return ops


def transform(op, old):
    kind = op["kind"]
    if kind == "create_from_source":
        require(old is None, "New chapter already exists")
        data = Path(op["source"]).read_bytes()
        require(len(data.splitlines()) == 392, "Wrong body line count")
        return data, {"delete_created_target_to_restore": True}
    require(old is not None and old.endswith(b"\n"), "Missing/unterminated target")
    if kind == "append_table":
        fields, rows, _, _ = parse_table(old)
        extra_fields, extra = table(op["source"])
        require(fields == extra_fields and len(fields) == op["columns"], "Schema mismatch")
        require(len(extra) == op["records"], "Wrong fragment count")
        if op["key"]:
            key = op["key"]
            require(len({r[key] for r in rows}) == len(rows), "Duplicate old key")
            require(not ({r[key] for r in rows} & {r[key] for r in extra}), "Existing key")
        if op["path"] == "INVENTORY.tsv":
            require(extra[0]["row_id"] == RID and extra[0]["status"] == "proved", "Wrong local INV")
            require(extra[0]["statement"] == extra[0]["source_statement"], "Statement mismatch")
            _, events = table(P / "CHECK_EVENTS_PROPOSED_8COL.tsv")
            require(json.loads(extra[0]["checks"]) == events, "INV/CHECK mismatch")
            # The immutable fragment contains the exact event list. The canonical
            # register requires this wrapper; no event or other INV cell changes.
            extra[0]["checks"] = json.dumps(
                {"inherited_recorded_events": [], "inherited_other_check_metadata": [],
                 "this_run": events}, ensure_ascii=False, separators=(",", ":"))
        if op["path"] == "CHECK_EVENTS.tsv":
            require(all(r["type"] == "targeted proof check" for r in extra), "Wrong CHECK type")
        if op["path"] == "PROVENANCE.tsv":
            require(all(r["checked_by"] and r["checked_at"] for r in extra), "Unchecked credit")
            require(all(not extra[0][k] for k in ("names", "sources", "locators")), "AI field spill")
        suffix = encode(fields, extra)
        return old + suffix, {"remove_suffix_bytes": len(suffix)}
    if kind == "literature_delta":
        fields, rows, raw_header, raw_records = parse_table(old)
        ff, final = table(op["source"])
        require(fields == ff and len(fields) == 9 and len(final) == 3, "Literature schema/count")
        byid = {r["identifier"]: r for r in final}
        require(set(byid) == {"MilneCFT", "C5AGentleQuadratic2026", "C5ALochakSchneps2006"},
                "Unexpected literature keys")
        delta = json.loads(Path(op["delta"]).read_text())["operations"]
        oldids = {r["identifier"] for r in rows}
        require(len(oldids) == len(rows), "Duplicate old literature key")
        require(not ({"C5AGentleQuadratic2026", "C5ALochakSchneps2006"} & oldids), "New source exists")
        index = next(i for i, r in enumerate(rows) if r["identifier"] == "MilneCFT")
        prior = rows[index]
        require(sha(json.dumps(prior, ensure_ascii=False, sort_keys=True).encode()) ==
                delta["MilneCFT"]["old_canonical_row_sha256"], "Milne baseline changed")
        revised = dict(prior)
        for key in ("identifier", "authors", "title", "date", "url"):
            require(byid["MilneCFT"][key] == prior[key], "Milne identity changed")
        for key, suffix in delta["MilneCFT"]["append_suffixes"].items():
            require(key in ("where_used", "how_used", "verification", "locator"), "Bad append field")
            revised[key] = prior[key] + " | " + suffix
        require(revised == byid["MilneCFT"], "Milne final row differs from approved appends")
        replacement = encode(fields, [revised])
        before_record = raw_records[index]
        raw_records[index] = replacement
        additions = [byid[k] for k in ("C5AGentleQuadratic2026", "C5ALochakSchneps2006")]
        for row in additions:
            require(row == delta[row["identifier"]]["row"], "New LIT row differs from delta")
        tail = encode(fields, additions)
        data = raw_header + b"".join(raw_records) + tail
        # This one changed raw record, not a full register, makes reversal byte-exact.
        return data, {"changed_identifier": "MilneCFT", "changed_record_index": index,
                      "prior_record_base64": base64.b64encode(before_record).decode(),
                      "replacement_record_sha256": sha(replacement),
                      "remove_new_tail_bytes": len(tail),
                      "all_other_old_records_raw_identical": True}
    if kind == "append_bibliography":
        part = Path(op["source"]).read_bytes()
        keys = set(re.findall(rb"@\w+\{([^,]+),", part))
        oldkeys = set(re.findall(rb"@\w+\{([^,]+),", old))
        require(keys == {b"C5AGentleQuadratic2026", b"C5ALochakSchneps2006"} and not keys & oldkeys,
                "Bibliography key collision")
        suffix = b"\n\n" + part
        return old + suffix, {"remove_suffix_bytes": len(suffix)}
    if kind == "insert_after":
        anchor, insertion = op["anchor"].encode(), op["insertion"].encode()
        require(old.count(anchor) == 1 and insertion not in old, "Body insertion anchor")
        return old.replace(anchor, anchor + insertion), {
            "remove_exact_insertion_after_anchor": True}
    if kind == "append_source":
        suffix = b"\n\n" + Path(op["source"]).read_bytes()
    elif kind == "append_literal":
        suffix = b"\n\n" + op["text"].encode()
    elif kind == "append_notation":
        fields, rows = table(op["source"])
        require(fields == ["symbol", "meaning"] and len(rows) == 8, "Notation schema/count")
        text = "## Relative abelianization splitting\n\n| Symbol | Meaning |\n|---|---|\n"
        text += "".join("| " + " | ".join(row[k].replace("|", r"\vert ") for k in fields)
                        + " |\n" for row in rows)
        suffix = b"\n\n" + text.encode()
    else:
        raise RuntimeError("Unknown operation: " + kind)
    return old + suffix, {"remove_suffix_bytes": len(suffix)}


def check_native_boundaries():
    _, rows = table(A / "INVENTORY.tsv")
    byid = {r["row_id"]: r for r in rows}
    for item in json.loads((P / "UNCHANGED_NATIVE_BOUNDARIES.json").read_text())["unchanged_received_rows"]:
        row = byid[item["row_id"]]
        require(sha(json.dumps(row, ensure_ascii=False, sort_keys=True).encode()) == item["row_sha256"],
                "Protected gentle native changed")


def prepare():
    checkpins(FIXED)
    require(not D.exists(), "Integration directory already exists")
    manifest = json.loads((P / "FRAGMENT_MANIFEST.json").read_text())
    pins = {str(p): h for p, h in FIXED.items()}
    for item in list(manifest["active_files"].values()) + manifest["external_pins"]:
        pins[item["path"]] = item["sha256"]
    pins[str(Path(__file__).resolve())] = sha(Path(__file__).read_bytes())
    diff = DR / "DRIVER_COMPLETE_DIFF_v2.diff"
    require(diff.is_file(), "Driver comparison diff absent")
    pins[str(diff)] = sha(diff.read_bytes())
    checkpins(pins)
    check_native_boundaries()
    operations = make_operations()
    files, originals, payload, recoveries = [], {}, {}, {}
    for op in operations:
        target = A / op["path"]
        old = target.read_bytes() if target.exists() else None
        data, recovery = transform(op, old)
        originals[op["path"]] = old
        payload[op["path"]] = data
        recoveries[op["path"]] = recovery
        files.append(dict(path=op["path"], before_sha256=sha(old) if old is not None else None,
                          after_sha256=sha(data), bytes=len(data)))
    protected = {str(A / "LIBRARY_LINKS.tsv"): sha((A / "LIBRARY_LINKS.tsv").read_bytes()),
                 str(A.parent / "C5_SESSION_STATE.json"): sha((A.parent / "C5_SESSION_STATE.json").read_bytes())}
    checkpins(pins)
    checkpins(protected)
    for item in files:
        p = A / item["path"]
        require((sha(p.read_bytes()) if p.exists() else None) == item["before_sha256"],
                "Concurrent target change during preparation")
    _, inv, _, _ = parse_table(payload["INVENTORY.tsv"])
    counts = {name: len(parse_table(payload[name])[1])
              for name in ("INVENTORY.tsv", "CHECK_EVENTS.tsv", "PROVENANCE.tsv",
                           "LITERATURE.tsv", "HUMAN_ACCESS_TIERS.tsv")}
    _, source_inv = table(P / "INVENTORY_LOCAL_PROPOSED_22COL.tsv")
    canonical_new = inv[-1]
    require(all(canonical_new[k] == source_inv[0][k] for k in source_inv[0] if k != "checks"),
            "Unapproved new INV field change")
    normalization = dict(table="INVENTORY.tsv", row_id=RID, field="checks",
                         before=source_inv[0]["checks"], after=canonical_new["checks"],
                         reason="Wrap the unchanged event list in the canonical checks object",
                         immutable_fragment_sha256=sha((P / "INVENTORY_LOCAL_PROPOSED_22COL.tsv").read_bytes()),
                         other_inventory_fields_changed=0, new_mathematical_CHECK_events=0)
    plan = dict(prepared_at_utc=now(), prepared_by=PREPARER, canonical_writer=WHO,
                files=files, operations=operations, minimal_recovery=recoveries,
                canonical_normalizations=[normalization],
                inputs=pins, protected=protected, counts=dict(
                    inventory=len(inv), statuses=dict(collections.Counter(r["status"] for r in inv)),
                    **counts, body_inputs=payload["TOME_BODY.tex"].count(b"\\input{")),
                local_row_id=RID, new_received_decisions=0, new_local_proved_occurrences=1,
                two_complete_distinct_abstract_proofs=True, actual_math_CHECK_rows=2,
                new_independent_reproof_events=0, old_inventory_raw_prefix_preserved=True,
                full_before_or_staged_register_snapshots=False,
                source_body_byte_identity_verified=True)
    D.mkdir(parents=True)
    (D / "PLAN.json").write_text(json.dumps(plan, ensure_ascii=False, indent=2) + "\n")
    (D / "CANONICAL_NORMALIZATION.json").write_text(
        json.dumps(normalization, ensure_ascii=False, indent=2) + "\n")
    for name, data in payload.items():
        if name.endswith((".md", ".tex", ".bib")):
            before = originals[name]
            diff_text = "".join(difflib.unified_diff(
                before.decode().splitlines(True) if before is not None else [],
                data.decode().splitlines(True), fromfile="before/" + name, tofile="after/" + name))
            (D / (name.replace("/", "__") + ".diff")).write_text(diff_text)
        elif name != "LITERATURE.tsv":
            # Store only the appended records, not the old or complete new register.
            (D / (name + ".append")).write_bytes(data[len(originals[name]):])
    (D / "LITERATURE_FIELD_PATCH.json").write_bytes((P / "LITERATURE_FINAL_FIELD_DELTAS.json").read_bytes())
    print(json.dumps(dict(plan=str(D / "PLAN.json"), sha256=sha((D / "PLAN.json").read_bytes()),
                          files=len(files), counts=plan["counts"],
                          full_register_snapshots=False), ensure_ascii=False, indent=2))


def reconstruct(expected):
    plan_path = D / "PLAN.json"
    require(sha(plan_path.read_bytes()) == expected, "Plan digest mismatch")
    plan = json.loads(plan_path.read_text())
    require(not (D / "INTEGRATION.json").exists(), "Already applied")
    checkpins(plan["inputs"])
    checkpins(plan["protected"])
    check_native_boundaries()
    items = {item["path"]: item for item in plan["files"]}
    originals, payload = {}, {}
    for op in plan["operations"]:
        target = A / op["path"]
        old = target.read_bytes() if target.exists() else None
        require((sha(old) if old is not None else None) == items[op["path"]]["before_sha256"],
                "Canonical CAS failed: " + op["path"])
        data, recovery = transform(op, old)
        require(sha(data) == items[op["path"]]["after_sha256"], "Reconstructed after-hash mismatch")
        require(recovery == plan["minimal_recovery"][op["path"]], "Recovery recipe changed")
        originals[op["path"]], payload[op["path"]] = old, data
    return plan, originals, payload


def atomic_write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=".01v-transaction-", dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)


def apply(expected):
    plan, originals, payload = reconstruct(expected)
    actual = now()
    (D / "APPLICATION_STARTED.json").write_text(json.dumps(
        dict(actual_started_at_utc=actual, actor=WHO, plan_sha256=expected), indent=2) + "\n")
    changed = []
    try:
        for item in plan["files"]:
            path = A / item["path"]
            require((sha(path.read_bytes()) if path.exists() else None) == item["before_sha256"],
                    "Late CAS failed: " + item["path"])
            atomic_write(path, payload[item["path"]])
            changed.append(item["path"])
        for item in plan["files"]:
            require(sha((A / item["path"]).read_bytes()) == item["after_sha256"], "After-hash failure")
        checkpins(plan["protected"])
    except BaseException:
        # Reversible from live memory; the persistent minimal recipes also identify every old state.
        for name in reversed(changed):
            before = originals[name]
            if before is None:
                (A / name).unlink()
            else:
                atomic_write(A / name, before)
        (D / "APPLICATION_ROLLED_BACK.json").write_text(json.dumps(
            dict(recorded_at_utc=now(), plan_sha256=expected,
                 restored_targets=changed, status="Exception; prior bytes restored from memory"),
            ensure_ascii=False, indent=2) + "\n")
        raise
    out = dict(plan, actual_integrated_at_utc=actual, actual_completed_at_utc=now(),
               status="APPLIED with reconstructed payloads and exact byte guards",
               plan_sha256=expected, received_rows_preserved_byte_for_byte=True,
               catalogue_links_unchanged=True, whole_chapter_admitted=False,
               pdf_promotion=False, extra_conversion_CHECK_events=0)
    (D / "INTEGRATION.json").write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(dict(receipt=str(D / "INTEGRATION.json"),
                          sha256=sha((D / "INTEGRATION.json").read_bytes()),
                          actual=actual, counts=out["counts"]), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["prepare", "verify", "apply"])
    parser.add_argument("--plan-sha256")
    args = parser.parse_args()
    if args.action == "prepare":
        prepare()
    else:
        require(bool(args.plan_sha256), "Exact plan digest is required")
        if args.action == "verify":
            plan, _, _ = reconstruct(args.plan_sha256)
            print(json.dumps(dict(verified_at_utc=now(), status="PASS, read-only reconstruction",
                                  files=len(plan["files"]), canonical_mutations=0), indent=2))
        else:
            apply(args.plan_sha256)
