"""Prepare immutable checkpoint 07 after CP06's save time plus 45 minutes.

This file is a draft until root runs it. Importing it performs no work.
It does not build PDFs, modify the completion checker, conduct a formal
review, upload files, or enter Tome A. All counts are read at execution.
Root must first create records/CHECKPOINT_07_DELTA_ADMISSION.json with
final_pdf_sha256 for both editions. Its optional remaining_mathematical_gates
overrides the continuing gates recorded by the latest formal review.
"""

from pathlib import Path
from collections import Counter
import csv
import datetime as dt
import hashlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import zipfile


CHECKPOINT = 7
PREVIOUS = 6
UTC = dt.timezone.utc
STEMS = ("TOME", "TOME_WITH_HIS_TEXT")
ORIGINAL_SOURCES = {"index", "idea"}
WIP_SUFFIXES = {".py", ".md", ".tsv", ".json", ".tex", ".bib", ".log", ".aux", ".out"}
EXCLUDED_DIRS = {
    "TOME_VI_A", "source_a", "source_b", "library", "upload",
    "source_inspection", "revloc_primary", "recovered_originals",
    "raw_sources", "human_sources", "source_cache", "source_downloads",
    "downloaded_sources", "original_supplement", "original_supplement2",
    "tex-runtime", "texmf-var", "texmf-config", "_check", "__pycache__",
}
EXCLUDED_SOURCE_NAMES = {
    "DER_LOCALIZERS_paper.tex", "groth_derivators.tex", "tilting3.tex",
    "tilting4.tex", "highertopoi.tex",
}
LINK_FIELDS = ["eid", "library_number", "tome", "label", "theorem_number", "page"]


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def sha(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def read_table(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, delimiter="\t")
        return list(reader), list(reader.fieldnames or [])


def archive_table(archive, relative_path):
    # Read this exact Tome B member; do not extract or inspect Tome A.
    member = "SERIES_BOOK_VI/TOME_VI_B/" + relative_path
    raw = archive.read(member)
    return list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig")), delimiter="\t")), hashlib.sha256(raw).hexdigest()


def write_table(path, rows, fields):
    temporary = path.with_suffix(path.suffix + ".tmp")
    with temporary.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)
    temporary.replace(path)


def write_text(path, text):
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(text, encoding="utf-8")
    temporary.replace(path)


def append(path, text):
    with path.open("a", encoding="utf-8") as stream:
        stream.write(text)


def utc_timestamp(value):
    parsed = dt.datetime.fromisoformat(value.replace("Z", "+00:00"))
    require(parsed.tzinfo is not None, "Checkpoint timestamps must include their UTC offset")
    return parsed.astimezone(UTC)


def is_open(row):
    return row.get("status", "").strip().lower().startswith("open")


def indexed_counts(rows):
    original = [r for r in rows if r["source"] == "index"]
    adjudicated = [r for r in original if r["status"].strip()]
    opened = [r for r in adjudicated if is_open(r)]
    return {
        "original_index_rows": len(original),
        "indexed_current_statuses": len(adjudicated),
        "indexed_decisions": len(adjudicated) - len(opened),
        "indexed_open": len(opened),
        "indexed_unadjudicated": len(original) - len(adjudicated),
    }


def printed_rows(rows):
    return [r for r in rows if r["source"] not in ORIGINAL_SOURCES
            and r["status"].strip() and r["printed_label"].strip()
            and r["printed_label"].strip() != "not printed"]


def original_status_delta(before, after):
    def keyed(rows):
        result = {}
        for row in rows:
            if row["source"] in ORIGINAL_SOURCES:
                key = (row["source"], row["source_id"])
                require(key not in result, "Duplicate original inventory key: " + str(key))
                result[key] = row
        return result

    old, current = keyed(before), keyed(after)
    require(old.keys() == current.keys(), "Original inventory keys differ from the saved CP06 archive")
    changes = []
    for key in sorted(old):
        previous = old[key]["status"].strip()
        present = current[key]["status"].strip()
        if previous != present:
            row = current[key]
            changes.append({
                "source": key[0], "source_id": key[1],
                "previous": previous or "unadjudicated",
                "current": present or "unadjudicated",
                "reason": row.get("reason", ""),
                "printed_components": row.get("printed_components", "") or row.get("printed_label", ""),
                "newly_adjudicated": not previous and bool(present),
                "withdrawn": bool(previous) and not present,
            })
    return changes


def allowed_directory(name):
    return name not in EXCLUDED_DIRS and "preview" not in name.lower()


def excluded_filename(name):
    return (name in EXCLUDED_SOURCE_NAMES or "_preview" in name.lower()
            or name.startswith("review_fragment"))


def copy_wip(work, book):
    require(work.is_dir(), "The authored work directory is missing: " + str(work))
    copied = 0
    for current, dirs, files in os.walk(work, followlinks=False):
        current = Path(current)
        dirs[:] = [name for name in dirs if allowed_directory(name)
                   and not (current / name).is_symlink()]
        for name in files:
            source = current / name
            if source.is_symlink() or source.suffix.lower() not in WIP_SUFFIXES or excluded_filename(name):
                continue
            target = book / "records/work_in_progress" / source.relative_to(work)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, target)
            copied += 1
    return copied


def archive_files(root, book, current_out):
    for current, dirs, files in os.walk(root, followlinks=False):
        current = Path(current)
        if current == root:
            # Positive allowlist: no traversal of another tome, even if added later.
            dirs[:] = [name for name in dirs if name == book.name
                       and not (current / name).is_symlink()]
        else:
            dirs[:] = [name for name in dirs if allowed_directory(name)
                       and not (current / name).is_symlink()]
        for name in sorted(files):
            path = current / name
            if path.is_symlink() or name == "CHECKPOINT_MANIFEST.json" or excluded_filename(name):
                continue
            if path.suffix.lower() in {".zip", ".tar", ".tgz", ".tmp"}:
                continue
            if "preview" in name.lower():
                continue
            if re.fullmatch(r"SERIES_BOOK_VI_checkpoint_\d+_out\.md", name) and path != current_out:
                continue
            # Only the two authored production PDFs are redistributed.
            if path.suffix.lower() == ".pdf" and not (path.parent == book and path.stem in STEMS):
                continue
            yield path


def current_formal_review(book):
    candidates = []
    for path in (book / "records").glob("PROGRESS_REVIEW_*.json"):
        match = re.fullmatch(r"PROGRESS_REVIEW_(\d+)\.json", path.name)
        if match:
            candidates.append((int(match[1]), path))
    require(candidates, "No formal-review record found")
    number, path = max(candidates)
    review = read_json(path)
    require(review["review_number"] == number, "Formal-review filename and number disagree")
    return review, path


def continuing_gates(admission, review):
    if "remaining_mathematical_gates" in admission:
        gates = admission["remaining_mathematical_gates"]
    else:
        names = {
            "Proper-class interval inclusion",
            "Unrestricted strict-bifibration existence",
            "Strict primary intermediate reversible localizer",
            "Non-fixed stable closure with zero finite part",
            "Older REVLOC sphere-null convention",
        }
        gates = [g for g in review.get("main_question_gates", []) if g.get("question") in names]
    require(gates, "No continuing mathematical gates recorded")
    if isinstance(gates, dict):
        gates = [{"question": key, "gate": value} for key, value in gates.items()]
    return "\n\n".join(
        "- **" + g["question"] + ".** " + g["gate"] if isinstance(g, dict) else "- " + str(g)
        for g in gates
    )


def main():
    book = Path(__file__).resolve().parents[1]
    root = book.parent
    run_root = book.parents[2]
    package = run_root / "source_b"
    work = Path(os.environ.get("SERIES_BOOK_VI_WORK", "/workspace/scratch/09f3b1492ff9/work"))
    previous_receipt_path = root / f"CHECKPOINT_{PREVIOUS:02d}_SAVE_RECEIPTS.json"
    previous = read_json(previous_receipt_path)
    saved_at = utc_timestamp(previous["saved_at_utc"])
    due_at = saved_at + dt.timedelta(minutes=45)
    now_dt = dt.datetime.now(UTC)
    now = now_dt.isoformat()
    # This is an exact not-before gate; no rounded minute or review timestamp.
    require(now_dt >= due_at,
            "Scheduled interval not reached; CP07 is due at " + due_at.isoformat())
    archive_path = run_root / f"SERIES_BOOK_VI_checkpoint_{CHECKPOINT:02d}.zip"
    require(not archive_path.exists(), "Immutable checkpoint already exists: " + str(archive_path))
    previous_archive = run_root / f"SERIES_BOOK_VI_checkpoint_{PREVIOUS:02d}.zip"
    require(previous_archive.is_file(), "The saved CP06 archive is missing")
    require(sha(previous_archive) == previous["zip_sha256"], "CP06 ZIP differs from its save receipt")
    require(previous_archive.stat().st_size == previous["zip_bytes"], "CP06 ZIP byte count differs")

    # All production gates and inputs are read before any checkpoint mutation.
    audit_path = book / "build/BUILD_AUDIT.json"
    admission_path = book / "records/CHECKPOINT_07_DELTA_ADMISSION.json"
    audit, admission = read_json(audit_path), read_json(admission_path)
    require(audit["build_success"] and audit["typesetting_log_gate"], "Final build/log admission is pending")
    import fitz
    pages, pdf_hashes = {}, {}
    for stem in STEMS:
        path = book / (stem + ".pdf")
        pdf_hashes[stem] = sha(path)
        require(pdf_hashes[stem] == audit["final"][stem]["pdf_sha256"]
                == admission["final_pdf_sha256"][stem], "PDF hash mismatch for " + stem)
        with fitz.open(path) as document:
            pages[stem] = len(document)

    rows, _ = read_table(book / "INVENTORY.tsv")
    inventory_sha = sha(book / "INVENTORY.tsv")
    with zipfile.ZipFile(previous_archive) as archive:
        old_rows, old_inventory_sha = archive_table(archive, "INVENTORY.tsv")
        old_registry, _ = archive_table(archive, "RESULTS_REGISTRY.tsv")
    changes = original_status_delta(old_rows, rows)
    index_changes = [r for r in changes if r["source"] == "index"]
    idea_changes = [r for r in changes if r["source"] == "idea"]
    counts = {"inventory": len(rows), **indexed_counts(rows)}
    counts.update({
        "original_ideas": sum(r["source"] == "idea" for r in rows),
        "adjudicated_ideas": sum(r["source"] == "idea" and bool(r["status"].strip()) for r in rows),
        "original_status_changes_since_cp06": len(changes),
        "indexed_status_changes_since_cp06": len(index_changes),
        "idea_status_changes_since_cp06": len(idea_changes),
        "newly_adjudicated_originals_since_cp06": sum(r["newly_adjudicated"] for r in changes),
        "withdrawn_original_adjudications_since_cp06": sum(r["withdrawn"] for r in changes),
    })
    printed = printed_rows(rows)
    printed_labels = {r["printed_label"] for r in printed}
    require(len(printed) == len(printed_labels), "Duplicate numbered printed labels in INVENTORY.tsv")
    old_printed_labels = {r["printed_label"] for r in printed_rows(old_rows)}
    added_labels = printed_labels - old_printed_labels
    removed_labels = old_printed_labels - printed_labels
    tiers, _ = read_table(book / "SOURCE_TIERS.tsv")
    require({r["printed_label"] for r in tiers} == printed_labels and len(tiers) == len(printed_labels),
            "SOURCE_TIERS.tsv and the numbered inventory disagree")
    require(all(r["tier"] in "abcd" and len(r["tier"]) == 1 for r in tiers), "Unknown source-access tier")
    census = {tier: sum(r["tier"] == tier for r in tiers) for tier in "abcd"}
    statuses, _ = read_table(book / "STATEMENT_STATUS.tsv")
    require(printed_labels <= {r["printed_label"] for r in statuses}, "A printed statement lacks its status record")
    registry, registry_fields = read_table(book / "RESULTS_REGISTRY.tsv")
    counts.update({"printed_statements": len(printed), "numbered_added_since_cp06": len(added_labels),
                   "numbered_removed_since_cp06": len(removed_labels), "statement_status_records": len(statuses),
                   "routine_registry": len(registry), "routine_registry_change_since_cp06": len(registry) - len(old_registry),
                   "pdf_pages": pages})

    aux = (book / "TOME.aux").read_text(encoding="utf-8")
    labels = {m[1]: (m[2], m[3]) for m in re.finditer(r"\\newlabel\{([^}]+)\}\{\{([^}]*)\}\{([^}]*)\}", aux)}
    require(printed_labels <= labels.keys(), "Final auxiliary file lacks printed labels")
    require(all(re.fullmatch(r"\d+(?:\.\d+)+", labels[label][0]) for label in printed_labels),
            "A numbered inventory entry has no chapter/theorem number in the final auxiliary file")
    chapter_counts = dict(sorted(Counter(labels[label][0].split(".")[0] for label in printed_labels).items(), key=lambda item: int(item[0])))
    counts["chapter_statements"] = chapter_counts
    source_library, _ = read_table(package / "index/LIBRARY.tsv")
    library = {r["eid"]: r for r in source_library}
    links = []
    for row in rows:
        if row["source"] == "index" and row["status"].strip() and row["source_id"] in library and row["printed_label"] in labels:
            number, page = labels[row["printed_label"]]
            links.append(dict(eid=row["source_id"], library_number=library[row["source_id"]]["library_number"],
                              tome="TOME_VI_B", label=row["printed_label"], theorem_number=number, page=page))
    for row in registry:
        source = library.get(row["instance"], {})
        row["results_library_number"] = source.get("library_number", "No number assigned in the supplied library index")
        row["results_library_url"] = source.get("url", "No link assigned in the supplied library index")
    for field in ("results_library_number", "results_library_url"):
        if field not in registry_fields:
            registry_fields.append(field)

    formal, formal_path = current_formal_review(book)
    review_number = formal["review_number"]
    streak = formal["consecutive_reviews_without_movement"]
    next_review = utc_timestamp(formal["next_formal_review_utc"]).isoformat()
    gates = continuing_gates(admission, formal)
    checker = package / "tools/tome_done.py"
    checker_sha = sha(checker)
    write_table(book / "LIBRARY_LINKS.tsv", links, LINK_FIELDS)
    write_table(book / "RESULTS_REGISTRY.tsv", registry, registry_fields)
    checked = subprocess.run([sys.executable, str(checker), str(package)], cwd=book, capture_output=True, text=True)
    require(checked.returncode == 0, "The unchanged completion checker failed to run: " + checked.stderr)
    require(sha(checker) == checker_sha, "The completion checker changed during execution")
    completion = checked.stdout + checked.stderr
    require(checked.stdout.strip(), "The completion checker returned no status")
    finish = checked.stdout.strip().splitlines()[-1]
    require(finish != "complete", "Checker returned complete; use the final-completion workflow")
    write_text(book / "build/COMPLETION_CHECK.txt", completion)

    movement = "\n".join(
        f'- {r["source_id"]}: `{r["previous"]}` → `{r["current"]}`. {r["reason"]}' for r in changes
    ) or "No original inventory status changed since the saved CP06 archive."
    error_addendum = r"""The three original editorial decisions have concrete corrections: I.3 requires a chosen skeleton for the rigid-embedding example (the two distinct singleton sets are the counterexample); I.4 uses the opposite-index pair \((I^{\mathrm{op}},J^{\mathrm{op}})\); I.5 identifies right Kan preservation with the manuscript's left exactness. Their complete proofs and primary locators are printed.

A separate WIP comparison found that A345's unqualified join needs its ambient ordered class specified. The corrected theorem proves the join among reversible fundamental localizers. If it is interpreted among all fundamental localizers, the total localizer is a counterexample: its primary and rational components preserve \(\pi_0\), so their fundamental join omits \(\varnothing\to e\). The proof and convention-search limits are retained in the arithmetic WIP packet; no original A345 status has yet been changed by this checkpoint. The original missing convention is not invented.

The higher-connectivity and relative locally constant descent packets are retained as candidates awaiting distinct reviews. A worker also recorded a possible 'trivial fibration'/'trivial cofibration' typo in the supplied Higher Topos Theory LaTeX, at the proof of the lemma labelled rugg in Section 2.2.5. This is explicitly a supplied-text anomaly, not an assertion about an uninspected printed edition."""

    status_names = {r["printed_label"]: r.get("printed_name", "") for r in statuses}
    ordered_added = sorted(added_labels, key=lambda label: tuple(map(int, labels[label][0].split("."))))
    added_text = "\n".join(f'- {labels[label][0]} — {status_names.get(label) or label} (`{label}`), p. {labels[label][1]}.'
                           for label in ordered_added) or "No numbered printed statement was added since CP06."
    chapter_text = "; ".join(f"Chapter {chapter}: {count}" for chapter, count in chapter_counts.items())
    state = (
        f'{counts["indexed_current_statuses"]} original indexed entries have a current adjudication: '
        f'{counts["indexed_decisions"]} decisions and {counts["indexed_open"]} recorded open scopes. '
        f'{counts["indexed_unadjudicated"]} original indexed entries remain without adjudication. '
        f'The book contains {counts["printed_statements"]} numbered statements and '
        f'{counts["routine_registry"]} additional full-scope routine corollaries in RESULTS_REGISTRY.tsv. '
        f'The CC0 edition has {pages["TOME"]} pages and the reader edition {pages["TOME_WITH_HIS_TEXT"]} pages. '
        f'Tome B remains incomplete. Tome A remains unopened. The existing completion checker reports `{finish}`.'
    )
    source_test = (
        f'For the {len(printed)} numbered statements, SOURCE_TIERS.tsv records '
        + ", ".join(f"({tier}) {census[tier]}" for tier in "abcd")
        + ". Source access, mathematical origin, statement faithfulness, AI/formal checking, and human expert review remain separate fields. "
        + ("There is no tier-(c) numbered entry. " if not census["c"] else "The tier-(c) entries remain explicitly identified in SOURCE_TIERS.tsv. ")
        + "No tier-(c) entry is a statement in a human text we hold or could open, since this tier is empty; no tier-(c) search ledger is needed. No entry's human provenance rests on AI material: earlier-run drafts and current deductions retain their separate AI credits. "
        + "The tier census excludes unadjudicated original rows. Inclusion of a work-in-progress proof in this archive is not an admission."
    )
    log_table = "\n".join(
        f'| {stem} | {audit["final"][stem]["overfull_all"]} | {audit["final"][stem]["missing_characters"]} | '
        f'{audit["final"][stem]["undefined_references_or_citations"]} | {pages[stem]} |' for stem in STEMS
    )
    delta_summary = (
        f'{len(changes)} original statuses changed against INVENTORY.tsv inside the saved CP06 ZIP: '
        f'{len(index_changes)} indexed rows and {len(idea_changes)} draft-idea rows. '
        f'{len(added_labels)} numbered statements were added and {len(removed_labels)} removed. '
        f'The routine registry changed by {len(registry) - len(old_registry):+d} entries. '
        "These are archive-to-current comparisons, not comparisons against a formal-review snapshot."
    )
    production = (
        "The build audit and CHECKPOINT_07_DELTA_ADMISSION.json identify exactly the packaged PDFs: "
        "their SHA256 values were checked against both records. The admission receipt records the actual source, proof, "
        "and visual reviews at its stated scope, together with any earlier admissions it reuses. "
        "This preparation script performs no fresh mathematical or visual review and records no human expert review."
    )
    schedule = (
        f'CP06 was saved at {saved_at.isoformat()}; this checkpoint was not prepared before '
        f'{due_at.isoformat()}, exactly forty-five minutes later. '
        f'The latest formal review remains {review_number:02d}, with no-movement streak {streak}. '
        f'The next formal review is due at {next_review}. This scheduled save is not a formal review or a stopping point.'
    )
    report = f'''INCOMPLETE

# Book VI, Tome B — checkpoint {CHECKPOINT:02d}

Prepared at {now}.

{state}

## Mathematical changes since checkpoint {PREVIOUS:02d}

{delta_summary}

{movement}

## Corrections and unadmitted findings

{error_addendum}

## Numbered additions and chapter counts

{added_text}

{chapter_text}.

## Production and review boundary

{production}

| Edition | Overfull boxes | Missing glyphs | Undefined references or citations | Pages |
|---|---:|---:|---|---:|
{log_table}

The initial compilation of the new finite-loop section failed because the runtime font map lacked the installed Euler font entry used for the continuum symbol. The exact failed log and runtime-map repair are recorded. The final build audit and delta admission give the before-and-after overflow and missing-character counts, the actual page inspection, and the hashes of the packaged PDFs. No mathematical conclusion follows from the font repair.

The result-number/page links are rebuilt from the actual final auxiliary file and the supplied library index. The routine registry retains its complete arguments and independent status fields. Typography, provenance maintenance, builds, file copies, and saves are not mathematical movement.

## Human-source test

{source_test}

## Remaining mathematical boundaries

{gates}

Further authored proofs are retained as work in progress. Their presence does not change the admitted scope. Most of the original inventory still awaits treatment at its full statement scope.

## Schedule and continuation

{schedule}

Human input caches, private runtime files, previous checkpoint ZIPs and previous checkpoint output notes are excluded. The current output note is included. No Tome A directory is traversed.
'''
    write_text(book / "REPORT.md", report)
    write_text(book / "README.md", "# Book VI, Tome B\n\n" + state + "\n\n"
               "TOME.pdf is the CC0 edition; TOME_WITH_HIS_TEXT.pdf is the annotated reader edition. "
               "REPORT.md gives the actual archive-to-current changes and remaining gates. INVENTORY.tsv preserves all original entries; "
               "RESULTS_REGISTRY.tsv contains routine full-scope corollaries. Source access, origin, AI/formal verification and human review "
               "remain separate. Authored WIP is retained without admission. Human source caches and the private TeX runtime are excluded.\n")
    append(book / "PROGRESS_LEDGER.md", f"\n## Scheduled checkpoint {CHECKPOINT:02d} — {now}\n\n{state}\n\n{delta_summary}\n\n{schedule}\n\n{movement}\n")
    append(root / "PROGRESS_LEDGER.md", f"\n## Scheduled checkpoint {CHECKPOINT:02d} — {now}\n\n{state}\n\n{delta_summary}\n\n{schedule}\n")
    append(book / "NEW_FINDINGS.md", f"\n## Checkpoint {CHECKPOINT:02d} printed additions — {now}\n\n{added_text}\n\nThe actual original-status changes are recorded in REPORT.md. These counts imply no novelty or priority claim.\n")
    append(book / "DECISIVE_STEPS.md", f"\n## Checkpoint {CHECKPOINT:02d} original-status changes — {now}\n\n{movement}\n")
    append(book / "REFEREE.md", f"\n## Checkpoint {CHECKPOINT:02d} production boundary — {now}\n\n{production}\n\n{schedule}\n\nThe incomplete whole tome has not thereby received final whole-tome expert, referee, or newcomer reads.\n")
    append(book / "TOME_PLAN.md", f"\n## Checkpoint {CHECKPOINT:02d} scope — {now}\n\n{chapter_text}.\n\n{delta_summary}\n\n{gates}\n\nAdditional drafts remain WIP until their own mathematical, source and production admissions are recorded.\n")
    out = root / f"SERIES_BOOK_VI_checkpoint_{CHECKPOINT:02d}_out.md"
    write_text(out, f'''# SERIES_BOOK_VI — checkpoint {CHECKPOINT:02d}

Prepared at {now}. Work continues on Tome B; Tome A remains unopened.

The incoming telegram folder was listed for this checkpoint and contained no files. No new numbered telegram was taken in; the actual read is recorded in records/TELEGRAM_CP07.json.

{state}

## Actual mathematical movement

{delta_summary}

{movement}

## Corrections and unadmitted findings

{error_addendum}

## Printed additions

{added_text}

## Human-source test and production

{source_test}

{production}

## Continuing boundaries

{gates}

## Schedule

{schedule}

All authored WIP is retained without turning drafts into admissions. The archive excludes human input caches, runtime dependencies, previous ZIPs and previous output notes. This script performs no upload.
''')

    copied = copy_wip(work, book)
    require(sha(book / "INVENTORY.tsv") == inventory_sha, "Inventory changed during checkpoint preparation")
    for stem in STEMS:
        require(sha(book / (stem + ".pdf")) == pdf_hashes[stem], "PDF changed during checkpoint preparation: " + stem)
    manifest = {
        "checkpoint": CHECKPOINT, "created_at_utc": now, "status": "INCOMPLETE; continuing",
        "previous_save_receipt": str(previous_receipt_path.relative_to(root)),
        "previous_saved_at_utc": saved_at.isoformat(), "not_before_utc": due_at.isoformat(),
        "previous_zip_sha256": previous["zip_sha256"], "baseline_inventory_sha256": old_inventory_sha,
        "current_inventory_sha256": inventory_sha, "counts": counts, "tiers": census,
        "original_status_delta_since_cp06": changes,
        "numbered_labels_added_since_cp06": ordered_added, "numbered_labels_removed_since_cp06": sorted(removed_labels),
        "completion_check": finish, "completion_checker_sha256": checker_sha,
        "admission_record": str(admission_path.relative_to(root)), "admission_record_sha256": sha(admission_path),
        "pdf_sha256": pdf_hashes, "formal_review": review_number,
        "formal_review_record": str(formal_path.relative_to(root)), "no_movement_streak": streak,
        "next_formal_review_utc": next_review, "formal_review_performed_by_this_script": False,
        "wip_files_copied": copied, "tome_a_opened": False, "entries": [],
    }
    for path in sorted(archive_files(root, book, out)):
        manifest["entries"].append({"path": str(path.relative_to(root)), "bytes": path.stat().st_size, "sha256": sha(path)})
    manifest_path = root / "CHECKPOINT_MANIFEST.json"
    write_text(manifest_path, json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
    with zipfile.ZipFile(archive_path, "x", zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
        for entry in manifest["entries"]:
            path = root / entry["path"]
            require(path.stat().st_size == entry["bytes"] and sha(path) == entry["sha256"],
                    "An archive member changed after the manifest was made: " + entry["path"])
            archive.write(path, "SERIES_BOOK_VI/" + entry["path"])
        archive.write(manifest_path, "SERIES_BOOK_VI/CHECKPOINT_MANIFEST.json")
    print(json.dumps({"zip": str(archive_path), "bytes": archive_path.stat().st_size,
                      "sha256": sha(archive_path), "files": len(manifest["entries"]) + 1,
                      "counts": counts, "tiers": census, "completion": finish,
                      "not_before_utc": due_at.isoformat(), "out": str(out)}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
