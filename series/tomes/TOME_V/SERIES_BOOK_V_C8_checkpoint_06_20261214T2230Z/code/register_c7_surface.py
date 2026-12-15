#!/usr/bin/env python3
"""HELD once-only root registrar for Milne AV2008 source finding SF0101.

The preparing worker must not execute this script. Root executes only after
reading the complete frozen mathematical package, the additive printed-copy
completion, the seven-field appendix, the exact proposal and this registrar.
The saved CP10 archive is an immutable byte-level baseline: all target TeX,
bibliography and tables must still equal its contents before any writes.
The script does not build, run a completion checker, run finite controls,
make a network call, or modify any prior checkpoint. Two targeted checks and
one current application are recorded; no independent-discovery or computation
event is created. All original dispositions and CURRENT rows remain unchanged.
"""
from pathlib import Path
from datetime import datetime, timezone
import csv
import hashlib
import io
import json
import os
import re
import zipfile

WORKSPACE = Path("/workspace/scratch/4aab80735829")
BOOK = WORKSPACE / "SERIES_BOOK_V_C7/TOME_V"
WIP = BOOK / "records/work_in_progress"
ACTOR = "GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_V; SERIES_BOOK_V_C7"
W = "records/work_in_progress/"
CHAPTER = "chapters/04_period_comparison.tex"
APPENDIX = "chapters/appendix_source_findings.tex"
CHAPTER_MARKER = r"\section{Exact relationships with the human literature}"
FINAL_RECEIPT = "milne_av_surface_final.freeze.json"
WRITER_TIME = "2026-12-14T13:06:25.214057+00:00"
ROOT_TIME = "2026-12-14T13:05:01.219851+00:00"
CP10_STEM = "SERIES_BOOK_V_C7_checkpoint_10"
CP10_SHA = "24338fa07cd0fe2f3563dd022c42082a08679266e3628d3b1c452fa2143a3a34"
CP10_BYTES = 31664127
BASELINE = dict(inventory=5597, blank=4635, current=446, events=1942,
                source_findings=100, links=311, verdicts=275, access=447,
                provenance=801, scoped=0, documentary=5)
PROTECTED_TABLES = {
    "INVENTORY.tsv", "LIBRARY_LINKS.tsv", "VERDICTS.tsv",
    "PROVENANCE_ACCESS.tsv", "PROVENANCE.tsv",
}
ARCHIVE_GUARDS = sorted(PROTECTED_TABLES | {
    CHAPTER, APPENDIX, "TOME_references.bib", "CHECK_EVENTS.tsv",
    "SOURCE_FINDINGS.tsv", "GLOSSARY.tsv", "QUESTIONS.tsv",
})

ARTIFACTS = {'milne_av_surface_chapter_fragment.tex': '771546a479a28848276f7460490a85edb257d4944c40ac179f8b2ca94bf32d77',
 'milne_av_surface_chapter_printable.tex': '0069d291da516dda3b3f17d7e25cc17b624dbb48b2263f1b347df1d66159cefd',
 'milne_av_surface_appendix_fragment.tex': 'b054bc820b98fc808bf254463f9cf34a43b8eb1fe8c8022ded815c5f863de714',
 'milne_av_surface_source_comparison.md': '6fbd08eb4c867156ca29ffd11db3cb7cbcdd744f2bb5c325f4307bd8d83cb39e',
 'milne_av_surface_bibliography_scopes.bib': 'dfe5a83a5adb219a07f2644ceb57e0eb6040f2d9969ea0e0078df87bb81f6a5a',
 'milne_av_surface_source_finding_proposal.tsv': '7c03d6991704f016e0a2ed5d1f39c217b56fcf6d51b01facad4e6ea3d0814fb5'}
IMMUTABLE_INPUTS = {'milne_av_surface_statements_only.md': '32a7fb642ba065a5afad4f9b22c05de3f86971fe20517c4c420b8e410722dbe0',
 'milne_av_surface_statements_only.freeze.json': 'e856f13f844bf27a6f3c53fcacee29509439e866201a312986914e7f6938180d',
 'milne_av_surface_writer_proof.tex': '0842fdbde114030bf108edbb11723cf6659be2ebb486eece9a30597cdda0ea83',
 'milne_av_surface_writer_proof.freeze.json': '322d468b42e77cdbf5036faad43554af724c7e30479a75129d0e9fc0b92f3c2c',
 'milne_av_surface_root_derivation.tex': '762b9b30ae1a2ab01b1dba1898326babc5d21229d0dd9e7b0ebbea5b77b54d9a',
 'milne_av_surface_root_derivation.freeze.json': '64554039a1916bb34efcde7b3fa8dcb197c8ee8e9b7ae6c64d20918c09e522aa'}
FINAL_RECEIPT_HASH = 'e9f57ddf2331ad70b4e3e17516566377bba043e154972726b084c7b6b0bfdca7'
FINAL_TIME = '2026-12-14T13:25:19.024491+00:00'
SCHEME_COMPLETION = 'This is an identity of group-scheme morphisms, hence holds\non points over every test scheme. If \\(\\lambda_H(x)=0\\),\nthen \\(x=(-a_P^\\vee)\\lambda_H(x)=0\\); thus its entire kernel\nscheme is trivial. Every fiber, after a field extension\nproviding a point, is a translate of that kernel, so\n\\(\\lambda_H\\) is quasi-finite. It is proper, hence finite.\nIts closed image has dimension \\(g=\\dim J^\\vee\\), so it is\nsurjective. By the finite-flat isogeny statement of\n\\citet[Chapter~I, Proposition~7.1, p.~32]{PeriodMilneAV2008},\nit is finite flat, with degree equal to the length of its\nkernel, namely one. A finite flat morphism of degree one\nis an isomorphism: locally its rank-one algebra is generated\nby its unit, giving an isomorphism with the base ring.\nThis completes the isomorphism step using the displayed\none-sided identity and its actual scheme-theoretic kernel.\n'


def require(condition, message):
    if not condition:
        raise RuntimeError(message)

def digest(data):
    return hashlib.sha256(data).hexdigest()

def parse_tsv(data):
    reader = csv.DictReader(io.StringIO(data.decode("utf-8"), newline=""),
                            delimiter="\t")
    rows = list(reader)
    require(reader.fieldnames is not None, "Missing TSV header")
    require(all(None not in row and None not in row.values() for row in rows),
            "Malformed TSV row")
    return reader.fieldnames, rows

def encode_rows(fields, rows):
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=fields, delimiter="\t",
                            lineterminator="\n")
    writer.writerows(rows)
    return stream.getvalue().encode("utf-8")

def append_table(old_bytes, fields, old_rows, additions):
    require(old_bytes.endswith(b"\n"), "TSV must have a final newline")
    require(all(set(row) == set(fields) for row in additions),
            "New row does not match the existing schema")
    result = old_bytes + encode_rows(fields, additions)
    new_fields, new_rows = parse_tsv(result)
    require(new_fields == fields and new_rows == old_rows + additions,
            "TSV append changed existing fields")
    require(result.startswith(old_bytes), "TSV old bytes were not preserved")
    return result

def replace_one_record(old_bytes, fields, old_rows, index, replacement):
    """Replace only the selected logical CSV record, preserving other bytes."""
    text = old_bytes.decode("utf-8")
    lines = text.splitlines(keepends=True)
    reader = csv.reader(io.StringIO(text, newline=""), delimiter="\t")
    next(reader)
    start = reader.line_num
    for row_index, unused in enumerate(reader):
        end = reader.line_num
        if row_index == index:
            result = (
                "".join(lines[:start]).encode("utf-8")
                + encode_rows(fields, [replacement])
                + "".join(lines[end:]).encode("utf-8")
            )
            expected = [dict(row) for row in old_rows]
            expected[index] = replacement
            require(parse_tsv(result) == (fields, expected),
                    "Question evidence edit changed another field")
            return result
        start = end
    raise RuntimeError("Question record not found")

def append_bib_field(old, key, field, value):
    hits = list(re.finditer(r"@\w+\s*\{\s*" + re.escape(key) + r"\s*,", old))
    require(len(hits) == 1, "Expected exactly one existing bibliography entry")
    opening = old.index("{", hits[0].start())
    depth, escaped, closing = 1, False, None
    for index in range(opening + 1, len(old)):
        character = old[index]
        if escaped:
            escaped = False
            continue
        if character == "\\":
            escaped = True
        elif character == "{":
            depth += 1
        elif character == "}":
            depth -= 1
            if depth == 0:
                closing = index
                break
    require(closing is not None, "Unbalanced bibliography entry")
    require(re.search(r"(?m)^\s*" + re.escape(field) + r"\s*=", old[opening + 1:closing]) is None,
            "Bounded bibliography field already present in " + key)
    prefix = old[:closing]
    last = len(prefix.rstrip())
    separator = "" if prefix[last - 1] == "," else ","
    prefix = prefix[:last] + separator + prefix[last:]
    block = ("" if prefix.endswith("\n") else "\n")
    block += "  " + field + "={" + value + "}\n"
    new = prefix + block + old[closing:]
    recovered = new.replace(block, "", 1)
    if separator:
        require(recovered[last] == ",", "Missing inserted field separator")
        recovered = recovered[:last] + recovered[last + 1:]
    require(recovered == old, "An old bibliography field was changed")
    return new

def commit(changes, snapshot):
    """Atomic per-file replacement with rollback; no external tool is invoked."""
    temporary = {}
    committed = []
    try:
        for relative, content in changes.items():
            path = BOOK / relative
            temp = path.with_name(path.name + ".c7_surface_" + str(os.getpid()) + ".tmp")
            with temp.open("xb") as handle:
                handle.write(content)
                handle.flush()
                os.fsync(handle.fileno())
            os.chmod(temp, path.stat().st_mode & 0o777)
            temporary[relative] = temp
        for relative, old in snapshot.items():
            require((BOOK / relative).read_bytes() == old,
                    "Concurrent change before commit: " + relative)
        for relative in changes:
            os.replace(temporary[relative], BOOK / relative)
            committed.append(relative)
        for relative, planned in changes.items():
            require((BOOK / relative).read_bytes() == planned,
                    "Post-write byte mismatch: " + relative)
        for relative in PROTECTED_TABLES:
            require((BOOK / relative).read_bytes() == snapshot[relative],
                    "A protected theorem/source table changed")
    except Exception:
        for relative in reversed(committed):
            path = BOOK / relative
            rollback = path.with_name(path.name + ".c7_surface_rollback_" +
                                      str(os.getpid()) + ".tmp")
            with rollback.open("xb") as handle:
                handle.write(snapshot[relative])
                handle.flush()
                os.fsync(handle.fileno())
            os.chmod(rollback, path.stat().st_mode & 0o777)
            os.replace(rollback, path)
        raise
    finally:
        for temp in temporary.values():
            if temp.exists():
                temp.unlink()


def bibliography_parts(source):
    """Two append-only existing-entry fields and two new source entries."""
    first = source.index("@article{PeriodFlynn1990,")
    comments, entries = source[:first], source[first:]
    scopes, key, parts = [], None, []
    def finish():
        if key is not None:
            match = re.fullmatch(r"([A-Za-z0-9_]+)=\{(.*)\}", " ".join(parts).strip())
            require(match is not None, "Malformed bibliography scope")
            scopes.append((key, match.group(1), match.group(2)))
    for raw in comments.splitlines():
        require(raw.startswith("%") or not raw.strip(), "Unexpected scope-file content")
        line = raw[1:].strip() if raw.startswith("%") else ""
        match = re.fullmatch(r"APPEND to ([A-Za-z0-9_]+):", line)
        if match:
            finish()
            key, parts = match.group(1), []
        elif key is not None and line:
            parts.append(line)
    finish()
    require([(k, f) for k, f, value in scopes] == [
        ("PeriodMilneAV2008", "c7_surface_scope_20261214"),
        ("StacksCurveRR", "c7_surface_scope_20261214"),
    ], "Unexpected bounded bibliography instructions")
    require(re.findall(r"@\w+\s*\{\s*([^,]+),", entries) == [
        "PeriodFlynn1990", "PeriodCasselsFlynn1996",
    ], "Unexpected new bibliography entries")
    original = entries
    replacements = [
        ("pagination1--21", "pagination 1--21"),
        ("publication18April1996", "publication 18 April 1996"),
        ("publication10November2010", "publication 10 November 2010"),
    ]
    for old, new in replacements:
        require(entries.count(old) == 1 and new not in entries,
                "Ambiguous printed bibliography spacing")
        position = entries.index(old)
        note_spans = [m.span(1) for m in re.finditer(
            r"(?m)^\s*note\s*=\{([^{}]*)\}", entries)]
        require(any(left <= position < right for left, right in note_spans),
                "A spacing change would leave a note field")
        entries = entries.replace(old, new, 1)
    recovered = entries
    for old, new in reversed(replacements):
        recovered = recovered.replace(new, old, 1)
    require(recovered == original, "Bibliographic metadata was changed")
    return scopes, entries


def require_saved_checkpoint(snapshot_reader):
    """Use the already checked and saved archive, never repack or re-save it."""
    out = WORKSPACE / "deliverables"
    archive_path = out / (CP10_STEM + ".zip")
    receipt_path = out / (CP10_STEM + "_receipt.json")
    saves_path = out / (CP10_STEM + "_save_receipts.json")
    require(archive_path.is_file() and receipt_path.is_file() and saves_path.is_file(),
            "CP10 archive and durable save receipts must exist before registration")
    archive = archive_path.read_bytes()
    require(len(archive) == CP10_BYTES and digest(archive) == CP10_SHA,
            "The immutable CP10 archive changed")
    receipt = json.loads(receipt_path.read_text())
    require(receipt["sha256"] == CP10_SHA and receipt["bytes"] == CP10_BYTES,
            "CP10 local integrity receipt differs")
    require(receipt["census"] == BASELINE, "CP10 recorded census differs")
    saves = json.loads(saves_path.read_text())
    results = saves["library"]["structuredContent"]["results"]
    succeeded = {row["file_name"]: row for row in results if row.get("status") == "succeeded"}
    require(CP10_STEM + ".zip" in succeeded and CP10_STEM + "_out.md" in succeeded,
            "Both CP10 durable file saves must have succeeded")
    require(succeeded[CP10_STEM + ".zip"]["file_size_bytes"] == CP10_BYTES,
            "Saved archive size differs from the checked CP10 bytes")
    with zipfile.ZipFile(io.BytesIO(archive)) as source:
        for relative in ARCHIVE_GUARDS:
            require(snapshot_reader(relative) == source.read("TOME_V/" + relative),
                    "Active canonical baseline differs from saved CP10: " + relative)
    return {"archive_sha256": CP10_SHA, "archive_bytes": CP10_BYTES,
            "local_receipt_sha256": digest(receipt_path.read_bytes()),
            "save_receipts_sha256": digest(saves_path.read_bytes())}


def main():
    now = datetime.now(timezone.utc).isoformat()
    snapshot = {}
    def read(relative):
        data = (BOOK / relative).read_bytes()
        if relative in snapshot:
            require(data == snapshot[relative], "Concurrent change during planning: " + relative)
        snapshot[relative] = data
        return data
    def table(relative):
        return parse_tsv(read(relative))

    checkpoint_guard = require_saved_checkpoint(read)
    receipt_bytes = (WIP / FINAL_RECEIPT).read_bytes()
    require(digest(receipt_bytes) == FINAL_RECEIPT_HASH, "Final package receipt changed")
    receipt = json.loads(receipt_bytes)
    require(receipt["completed_at_utc"] == FINAL_TIME and
            receipt["new_control_runs"] == 0 and not receipt["canonical_changes"],
            "Final package scope changed")
    require({item["name"]: item["sha256"] for item in receipt["files"]} == ARTIFACTS,
            "Final mathematical package manifest changed")
    for item in receipt["files"]:
        data = (WIP / item["name"]).read_bytes()
        require(digest(data) == item["sha256"] and len(data) == item["bytes"] and
                len(data.splitlines()) == item["lines"],
                "Final artifact changed: " + item["name"])
    require(receipt["immutable_inputs"] == IMMUTABLE_INPUTS,
            "Frozen input manifest changed")
    for name, expected in IMMUTABLE_INPUTS.items():
        require(digest((WIP / name).read_bytes()) == expected,
                "Frozen source/proof/receipt changed: " + name)
    primary = WORKSPACE / "reference_inputs/period_real_cm_sources/Milne_AV_2008.pdf"
    require(digest(primary.read_bytes()) ==
            "f5ca4e63e5092a4b102daad1470e4cbed5fe8f82115e3a28c8881e3f67f6aaef",
            "The exact Milne primary edition changed")
    flynn = WORKSPACE / "reference_inputs/milne_av_surface_sources/Flynn1990_author.pdf"
    require(digest(flynn.read_bytes()) ==
            "38a0510782893357e3db90af0f68980882294c66bbf0a42d090e803d34f2eea4",
            "The exact bounded Flynn source copy changed")

    ih, inventory = table("INVENTORY.tsv")
    eh, events = table("CHECK_EVENTS.tsv")
    fh, findings = table("SOURCE_FINDINGS.tsv")
    lh, links = table("LIBRARY_LINKS.tsv")
    vh, verdicts = table("VERDICTS.tsv")
    ah, access = table("PROVENANCE_ACCESS.tsv")
    ph, provenance = table("PROVENANCE.tsv")
    gh, glossary = table("GLOSSARY.tsv")
    qh, questions = table("QUESTIONS.tsv")
    before_counts = dict(
        inventory=len(inventory), blank=sum(not row["status"].strip() for row in inventory),
        current=sum(row["row_id"].startswith("BV-CURRENT-") for row in inventory),
        events=len(events), source_findings=len(findings), links=len(links),
        verdicts=len(verdicts), access=len(access), provenance=len(provenance),
        scoped=sum(row["status"].strip() == "SCOPED" for row in inventory),
        documentary=sum(row["status"] == "documentary record retained" for row in inventory),
    )
    require(before_counts == BASELINE, "Measured canonical census differs from CP10")
    require(len(glossary) == 142 and len(questions) == 16, "Definition/question baseline changed")
    require(eh == ["statement_id", "date", "who", "type", "outcome"], "Event schema changed")
    require(fh == receipt["source_finding_fields"] and len(fh) == 24,
            "Source finding schema changed")
    proposal_fields, proposals = parse_tsv(
        (WIP / "milne_av_surface_source_finding_proposal.tsv").read_bytes())
    require(proposal_fields == fh and len(proposals) == 1, "Unexpected proposal shape")
    finding = dict(proposals[0])
    fid = finding["finding_id"]
    require(fid == "BV-SF-0101", "Reserved source-finding ID changed")
    require(not any(row["finding_id"] == fid or
                    row["finding_key"] == finding["finding_key"] for row in findings),
            "The finding was already registered; this script is once-only")

    frozen = (WIP / "milne_av_surface_chapter_fragment.tex").read_text()
    printed = (WIP / "milne_av_surface_chapter_printable.tex").read_text()
    appendix_fragment = (WIP / "milne_av_surface_appendix_fragment.tex").read_text()
    require(printed.count(SCHEME_COMPLETION) == 1 and SCHEME_COMPLETION not in frozen,
            "The additive scheme completion changed")
    require(printed.replace(SCHEME_COMPLETION, "", 1) == frozen,
            "The unchanged 697-line mathematical derivative cannot be recovered")
    require(len(frozen.splitlines()) == 697 and len(printed.splitlines()) == 712 and
            len(SCHEME_COMPLETION.splitlines()) == 15,
            "Unexpected printed-copy delta")
    require(appendix_fragment.count(r"\findingfield{") == 7,
            "The source appendix must have seven complete fields")
    require(printed.count(r"\begin{counterexample}") == 1 and
            printed.count(r"\end{counterexample}") == 1 and
            printed.count(r"\begin{proof}") == 1 and printed.count(r"\end{proof}") == 1,
            "The whole counterexample statement/proof wrapper changed")
    chapter = read(CHAPTER).decode()
    appendix = read(APPENDIX).decode()
    require(chapter.count(CHAPTER_MARKER) == 1, "Chapter insertion anchor changed")
    for fragment, old in [(printed, chapter), (appendix_fragment, appendix)]:
        labels = re.findall(r"\\label\{([^}]+)\}", fragment)
        require(len(labels) == len(set(labels)), "Duplicate new label")
        require(all(r"\label{" + label + "}" not in old for label in labels),
                "A new mathematical/source-finding label already exists")
        require(r"\tag{" not in fragment and r"\paragraph" not in fragment,
                "Manual equation tag or internal paragraph sectioning found")
        require(re.search(r"\bfibres?\b", fragment) is None, "Use the common US spelling")
    insertion = printed.rstrip() + "\n\n"
    new_chapter = chapter.replace(CHAPTER_MARKER, insertion + CHAPTER_MARKER, 1)
    require(new_chapter.replace(insertion + CHAPTER_MARKER, CHAPTER_MARKER, 1) == chapter,
            "An existing chapter byte was changed")
    new_appendix = appendix + "\n\n" + appendix_fragment
    require(new_appendix.startswith(appendix), "An existing appendix byte was changed")
    chapter_hash = digest(new_chapter.encode())

    scopes, new_entries = bibliography_parts(
        (WIP / "milne_av_surface_bibliography_scopes.bib").read_text())
    old_bib = read("TOME_references.bib").decode()
    for key in ["PeriodFlynn1990", "PeriodCasselsFlynn1996"]:
        require(re.search(r"@\w+\s*\{\s*" + key + r"\s*,", old_bib) is None,
                "A new bibliography key already exists")
    new_bib = old_bib
    for key, field, value in scopes:
        if key == "PeriodMilneAV2008":
            value += (
                " Root read all 697 merged mathematical lines, 186 comparison "
                "lines and 77 bibliography-scope lines with full agreement, "
                "then read the complete final 15-line additive scheme-kernel "
                "completion, 103-line seven-field appendix, 197-line final "
                "comparison, 24-field proposal and this held registrar before "
                "execution. Removing the printed 15-line completion recovers "
                "the frozen 697-line derivative exactly. The completion uses "
                "the entire scheme kernel and the exact I.7.1 finite-flat "
                "isogeny statement on32, whose displayed statement and proof "
                "were reread as extracted text by the writer; earlier actual "
                "native32 scope is retained. Finding BV-SF-0101 records the "
                "complete universal-sentence counterexample, without a new "
                "CURRENT row or inherited period disposition."
            )
        new_bib = append_bib_field(new_bib, key, field, value)
    new_bib += "\n\n" + new_entries

    new_events = []
    def event(who, kind, outcome, date):
        require(kind in {"targeted proof check", "used and rechecked in this run"},
                "This finding has neither a computation nor an independent-discovery event")
        new_events.append(dict(statement_id=fid, date=date, who=ACTOR + "; " + who,
                               type=kind, outcome=outcome))
        return "CHECK_EVENTS.tsv:" + str(len(events) + len(new_events) + 1)
    refs = [event(
        "/root/restore_state", "targeted proof check",
        "Complete source-exposed writer 584-line proof frozen at " + WRITER_TIME + ". "
        + W + "milne_av_surface_writer_proof.tex SHA256 "
        + IMMUTABLE_INPUTS["milne_av_surface_writer_proof.tex"] + ". "
        "The observation and proposed two-CM-field product had been disclosed. "
        "The proof-free 126-line packet was frozen first. Writer actually viewed "
        "complete native Milne2 and 105--108 and exact Flynn author 1--3 at the "
        "recorded bounded scopes. The complete writer file was written before "
        "root's freeze notification, but its outline and E-times-E control "
        "arrived before the writer hash freeze; that exposure is retained. "
        "No full root proof was opened before this freeze. Both Hom vanishings, "
        "explicit CM maps, product-dual and block inverses, every principal "
        "bundle and section divisor, theta inverse and arbitrary-f pullback "
        "were proved in full. No independent discovery or program is claimed.",
        WRITER_TIME,
    )]
    refs.append(event(
        "/root", "targeted proof check",
        "Separate complete root 290-line derivation frozen at " + ROOT_TIME
        + " before opening the writer proof. " + W
        + "milne_av_surface_root_derivation.tex SHA256 "
        + IMMUTABLE_INPUTS["milne_av_surface_root_derivation.tex"] + ". "
        "Root had the disclosed witness, previous native 2 exposure, the full "
        "proof-free 126-line packet and named input statements, but not the "
        "new writer proof. It proves both Hom groups, the two inverse Picard "
        "maps, every-line-bundle axis factorization, principal degrees 1,1, "
        "scalar evaluation inverses, irreducible theta support and the "
        "origin-normalized variety-isomorphism transport. The exact product "
        "positive case and the E-times-E shear/inverse are algebraic controls. "
        "Native105--108 proof reading occurred after this freeze, and is "
        "recorded in the current-application event. This is post-disclosure "
        "verification, not a second independent discovery.",
        ROOT_TIME,
    ))
    refs.append(event(
        "/root/restore_state; /root", "used and rechecked in this run",
        "Writer read all 290 root lines after its freeze. Root actually viewed "
        "complete native 105,106,107,108 in four image tools after its 13:05 "
        "freeze and before 13:06:20, including every displayed 6.6--6.9 proof "
        "and the principal-polarization conclusion; no full III.7 reading "
        "is claimed. Root read writer 584-line and its receipt, then complete "
        "merged 697-line proof, 186-line comparison and 77-line bibliography scopes, and the final printable "
        "delta, 103-line appendix, 197-line comparison, exact 24-field proposal "
        "and held registrar before execution. " + W
        + "milne_av_surface_source_comparison.md SHA256 "
        + ARTIFACTS["milne_av_surface_source_comparison.md"] + ". "
        "Printed 712-line proof retains every statement, map and both proof routes; its "
        "added 15 lines complete the scheme-kernel/finite degree-one step, "
        "and exact removal recovers the frozen 697 bytes. The two f/v line "
        "bundles and divisors are related by their explicit Picard-zero "
        "twist and translation, not silently equated. Whole-source scope, "
        "both section inverse pairs, all polarizations and both support "
        "transport maps are checked. The exact Flynn opening and publisher "
        "metadata scopes and the Cassels--Flynn metadata-only limit remain. "
        "Only printed note spacing changes in the new bibliography entries, "
        "with exact reversal recovery. No computation, fresh build or checker "
        "is run; registration time records this completed application/read.",
        now,
    ))
    finding.update(
        printed_source_sha256=chapter_hash,
        printed_location_basis=(
            "Complete counterexample and proof at corr:av-surface-jacobian-footnote, "
            "ex:av-surface-not-jacobian and proof:av-surface-not-jacobian; "
            "next scheduled matching PDF/AUX binding pending."
        ),
        root_resolution_needed=(
            "No outstanding mathematical clause; final concrete materials and "
            "registrar read, actual printing complete, next scheduled matching "
            "build/AUX binding pending."
        ),
        registration_status="registered; printed; scheduled matching AUX pending",
        check_event_refs=json.dumps(refs),
    )
    finding["finding_specific_check_limits"] += (
        " Root read the final 15-line printable completion, 103-line appendix, "
        "197-line final comparison, 24-field proposal and held registrar before "
        "this execution; no new mathematical admission cycle or finite test."
    )
    require(len(new_events) == 3, "Unexpected event delta")

    definitions = [
        ("Principal polarization", "lambda_L:A->A^vee",
         "For the complex abelian varieties here, the isomorphism "
         "a->t_a^*L tensor L^-1 associated with an ample line bundle L; "
         "the sign and all inverse maps are explicit.", "ex:av-surface-not-jacobian"),
        ("Genus-two theta divisor", "Theta=W^1=a_P(C)",
         "The proper Abel-map image Q->[Q-P] for a smooth complete genus-two "
         "curve; its support is irreducible and O(Theta) gives the checked "
         "canonical principal polarization.", "proof:av-surface-not-jacobian"),
        ("External product of line bundles", "N1 boxtimes N2=p1^*N1 tensor p2^*N2",
         "The tensor product of the two specified projection pullbacks; "
         "axis restriction gives the proved inverse on the Picard-zero "
         "classes, and on every line bundle of the particular surface.",
         "proof:av-surface-not-jacobian"),
    ]
    require(len(gh) == 9, "Glossary schema changed")
    new_terms = []
    for english, notation, meaning, label in definitions:
        require(not any(row["english"] == english for row in glossary),
                "Glossary term already exists: " + english)
        row = {field: "" for field in gh}
        row.update(english=english, notation=notation, meaning=meaning,
                   defined_tome=label,
                   notes="Exact complex-object and morphism scope in the printed counterexample; no manuscript notation is invented.")
        new_terms.append(row)
    match = [i for i, row in enumerate(questions) if row["item"] == "10"]
    require(len(match) == 1, "Question 10 is not unique")
    qi = match[0]
    q10 = dict(questions[qi])
    q10["evidence"] += (
        "; SF0101 prints the complete counterexample to Milne AV2008 p2's "
        "unqualified abelian-surface/Jacobian sentence. The exact two-CM-field "
        "product, both mixed Hom vanishings, every line bundle and principal "
        "polarization, both section-space inverses and arbitrary variety "
        "isomorphism/theta transport are proved. The Flynn construction and "
        "Cassels--Flynn references receive no verdict. This local primary "
        "finding changes no inherited period disposition or CURRENT count."
    )
    require(all(q10[k] == questions[qi][k] for k in qh if k != "evidence"),
            "A question status or scope field changed")

    changes = {
        CHAPTER: new_chapter.encode(), APPENDIX: new_appendix.encode(),
        "TOME_references.bib": new_bib.encode(),
        "SOURCE_FINDINGS.tsv": append_table(
            read("SOURCE_FINDINGS.tsv"), fh, findings, [finding]),
        "CHECK_EVENTS.tsv": append_table(read("CHECK_EVENTS.tsv"), eh, events, new_events),
        "GLOSSARY.tsv": append_table(read("GLOSSARY.tsv"), gh, glossary, new_terms),
        "QUESTIONS.tsv": replace_one_record(read("QUESTIONS.tsv"), qh, questions, qi, q10),
    }
    after_counts = dict(BASELINE, events=1945, source_findings=101)
    summary = (
        "Printed the complete Milne AV2008 p2 abelian-surface counterexample "
        "as SF0101, with no CURRENT row or inherited disposition change. "
        "The two actual elliptic curves have different explicitly computed "
        "CM fields; scalar lifts prove both mixed Hom groups zero. The "
        "product-dual and four-block maps have both inverse identities. "
        "Every line bundle factors by axis restrictions; every ample "
        "principal bundle has degrees 1,1 and a unique two-component divisor. "
        "The genus-two theta support is irreducible. Every proposed variety "
        "isomorphism is handled through its exact origin translation, inverse "
        "analytic matrices, dual pullbacks, and both polarization inverses. "
        "The f- and normalized-v pullbacks are related by an explicit "
        "Picard-zero twist and translated divisor. The complete root 290-line "
        "and writer 584-line proofs remain frozen. Printed 712-line proof adds only the "
        "requested 15-line scheme-kernel/finite degree-one completion; "
        "removing it recovers the unchanged 697-line derivative. Native2 "
        "and 105--108 were actually viewed by both readers at their recorded "
        "times. The exact product/unit and E-times-E shear controls are "
        "proved on paper, without a finite program or computation event. "
        "The precise Flynn opening and publisher metadata and the "
        "Cassels--Flynn metadata-only scopes are retained; neither reference "
        "receives a finding. Three honest check/application events give "
        "events 1945 and source findings 101; inventory 5597, blank 4635, "
        "current 446, links 311, verdicts 275, access 447, provenance 801, "
        "SCOPED 0 and documentary 5 remain unchanged. The saved CP10 archive "
        "is untouched. No build or checker is run; the next scheduled "
        "matching PDF/AUX binding remains pending."
    )
    for relative in ["REPORT.md", "PROGRESS_LEDGER.md", "OPEN_DECISIONS.md"]:
        old = read(relative)
        changes[relative] = old + (
            "\n\n## " + now + " — An abelian surface and its full polarization obstruction\n\n"
            + summary + "\n").encode()
        require(changes[relative].startswith(old), "Historical narrative changed")
    decisive = r"""

## SF0101: all principal polarizations of the actual surface — REGISTRATION_TIME

For E1=C/(Z+iZ), E2=C/(Z+zeta Z), zeta=(-1+i sqrt(3))/2,
a nonzero mixed scalar lift would put i in Q(zeta), or zeta in Q(i).
Exact rational real/imaginary coefficient comparisons force sqrt(3) to
be rational. Thus both Hom groups are zero. The actual CM generator
maps are (x,y)->(-x,iy) and (x,y)->(zeta x,y), with their displayed
inverse maps; their rational endomorphism fields are Q(i) and Q(zeta).

The product-Picard maps Phi(N1,N2)=p1^*N1 tensor p2^*N2 and
Psi(N)=(j1^*N,j2^*N) have both inverse identities. The actual Hom
blocks are F_ij=j_i^vee F j_j and their inverse is
F=sum_(i,j) p_i^vee F_ij p_j. Composing a mixed block with the
elliptic polarization inverse puts it in one of the zero Hom groups.
For every line bundle L, comparison with the external product of its
axis restrictions leaves a Picard-zero ratio with two trivial axis
restrictions; the inverse identity makes that ratio trivial.

With beta_i=lambda_O(o_i)=phi_i[-1], every restriction degree d_i
gives the exact block beta_i[d_i]. Ampleness gives d_i>0. A principal
map has no nonzero class of 1/d_i in its kernel, so d_i=1. The full
kernel computation is (d_i^-1 Lambda_i)/Lambda_i, of size d_i^2.
The degree-one factors are O(q_i), and fiber restriction divided by
a chosen nonzero section value is inverse to tensoring with that
section. A second evaluation gives the explicit scalar inverse pair.
Every nonzero section therefore has exactly the two simple components
{q1} times E2 and E1 times {q2}, meeting at (q1,q2).

Positive control: O_E1(o1) boxtimes O_E2(o2) is an actual ample
principal bundle on the chosen surface, with inverse polarization
(beta1^-1 times beta2^-1) Psi and the two zero-axis divisors.
Both compositions are identities through the actual product maps.

Failing control for dropping the mixed maps: on E times E take
U(x,y)=(x+y,y), inverse U^-1(x,y)=(x-y,y). Pullback of the product
principal bundle has polarization matrix [[1,1],[1,2]] in the
beta_E coordinates and inverse [[2,-1],[-1,1]]. Both matrix products
are the identity. Its restriction degrees are1,2 and its two mixed
maps are 1_E. Discarding those maps would leave a false two-torsion
kernel inference. This is an exact automorphism/bundle comparison,
not a claim about all other products or an added-hypothesis theorem.

For every complete nonsingular genus-two curve C, Theta=W1 is the
proper irreducible Abel-map image, and its ample principal map has
inverse minus Abel pullback. The native one-sided identity makes the
whole scheme kernel trivial. Proper plus quasi-finite gives finite;
equal dimension gives surjectivity; I.7.1 gives finite-flat degree one,
hence an isomorphism. The second inverse composite then follows.

For any proposed variety isomorphism f:A->J, put b=f(0), v=t_-b f,
w=f^-1 t_b. Based lifts give inverse matrices B,B', and v,w are
inverse algebraic group maps. The actual f-pullback has
lambda=v^vee lambda_Theta v, inverse w(-a_P^vee)w^vee, with both
composites identity. Its support is transported through f and f^-1
and stays irreducible, contradicting every principal-bundle divisor
on A. The normalized-v route is also printed; the two bundles differ
by v^*(t_b^*O(Theta) tensor O(Theta)^-1), and the divisors satisfy
f^-1(Theta)=v^-1(t_-b Theta). No unproved identification is used.

Root290 and writer 584-line were frozen after disclosure of the observation
and proposed witness. Their exact input exposure and the notification
received after writer completion but before hash freeze are retained.
Root read the entire writer and merged proof, every final additive
line, the appendix, comparison, proposal, bibliography and registrar.
The other footnote clauses and the two cited works receive no verdict.
No finite program or computational event is claimed. All historical
rows and frozen proofs remain unchanged; matching next-build binding
is pending after this actual source-finding registration.
"""
    changes["DECISIVE_STEPS.md"] = read("DECISIVE_STEPS.md") + decisive.replace(
        "REGISTRATION_TIME", now).encode()

    require(not PROTECTED_TABLES & changes.keys(), "A protected theorem/source table would change")
    require(parse_tsv(changes["CHECK_EVENTS.tsv"])[1] == events + new_events,
            "An old check event was changed")
    require(parse_tsv(changes["SOURCE_FINDINGS.tsv"])[1] == findings + [finding],
            "An old source-finding row was changed")
    require(len(parse_tsv(changes["CHECK_EVENTS.tsv"])[1]) == 1945 and
            len(parse_tsv(changes["SOURCE_FINDINGS.tsv"])[1]) == 101 and
            len(parse_tsv(changes["GLOSSARY.tsv"])[1]) == 145,
            "Unexpected canonical count delta")
    for relative, content in changes.items():
        require(not any(byte < 32 and byte not in (9,10,13) for byte in content),
                "Unexpected control character: " + relative)
    commit(changes, snapshot)
    print(json.dumps({
        "registered_at_utc": now, "finding_id": fid,
        "before": before_counts, "after": after_counts,
        "checkpoint_guard": checkpoint_guard,
        "new_current_rows": 0, "inherited_disposition_changes": 0,
        "new_check_events": 3, "new_control_runs": 0,
        "new_glossary_definitions": len(new_terms),
        "chapter_sha256": chapter_hash,
        "frozen_derivative_sha256": ARTIFACTS["milne_av_surface_chapter_fragment.tex"],
        "printed_derivative_sha256": ARTIFACTS["milne_av_surface_chapter_printable.tex"],
        "printed_delta": "15 additive lines; exact removal recovers frozen 697 bytes",
        "bibliography_delta": "Two existing-entry scoped fields; two new exact references; only three note-spacing substitutions, with exact reversal recovery",
        "changed_files": {relative: {"before_sha256": digest(snapshot[relative]),
                                      "after_sha256": digest(content)}
                          for relative, content in changes.items()},
        "history_preservation": "All old event/finding rows and protected tables unchanged; Question 10 evidence append only; narrative records append only",
        "build": "Not run; next scheduled matching PDF/AUX binding pending",
        "status_checker": "Not run",
    }, indent=2))


if __name__ == "__main__":
    main()
