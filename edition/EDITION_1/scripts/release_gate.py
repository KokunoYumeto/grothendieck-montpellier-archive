#!/usr/bin/env python3
"""Bind the independent release checks to the delivered PDFs and source overlay."""
from pathlib import Path
from collections import Counter
import argparse
import csv
import hashlib
import json

from caption_pdf_evidence import MANIFEST as DIAGNOSTIC_MANIFEST, verify as verify_diagnostic_evidence

ROOT = Path(__file__).resolve().parents[1]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def rows(path):
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def recursive_pdf_inventory(root):
    """Follow packaged directory links and detect PDF suffixes or signatures.

    A renamed PDF is still a PDF. A non-PDF bearing a .pdf suffix also requires
    rejection. Directory-link cycles fail instead of silently skipping files.
    Separate logical paths are counted separately, as in the ZIP packager.
    """
    found = {}
    pending = [(Path(root), frozenset())]
    while pending:
        directory, ancestors = pending.pop()
        resolved = directory.resolve(strict=True)
        if resolved in ancestors:
            raise ValueError("Directory-link cycle in delivery: " + str(directory))
        lineage = ancestors | {resolved}
        for path in sorted(directory.iterdir()):
            if path.is_dir():
                pending.append((path, lineage))
            elif path.is_file():
                with path.open("rb") as handle:
                    prefix = handle.read(1024)
                signature = prefix.lstrip(b"\xef\xbb\xbf\x00\t\r\n ").startswith(b"%PDF-")
                suffix = path.suffix.lower() == ".pdf"
                if signature or suffix:
                    found[path.relative_to(root).as_posix()] = {
                        "sha256": sha(path), "bytes": path.stat().st_size,
                        "pdf_signature": signature, "pdf_suffix": suffix
                    }
    return found


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-dir", type=Path, required=True)
    parser.add_argument("--require-complete", action="store_true")
    args = parser.parse_args()
    pdfs = {p.relative_to(ROOT).as_posix(): sha(p)
            for directory in [ROOT / "books", ROOT / "SAMPLE"]
            for p in sorted(directory.glob("*.pdf"))}
    books = {k: v for k, v in pdfs.items() if k.startswith("books/")}
    full = {k: v for k, v in books.items() if k.endswith(("_full.pdf", "_complet.pdf"))}
    all_full = {k: v for k, v in pdfs.items() if k.endswith(("_full.pdf", "_complet.pdf"))}
    reading = {k: v for k, v in pdfs.items() if k.endswith(("_reading.pdf", "_lecture.pdf"))}
    problems, checks, evidence = [], [], {}

    def require(condition, message):
        if not condition:
            raise ValueError(message)

    def report(relative):
        path = ROOT / relative
        evidence[relative] = sha(path)
        return json.loads(path.read_text())

    def bind(entries, expected, label):
        require(Counter(r["pdf_sha256"] for r in entries) == Counter(expected.values()),
                label + " does not cover precisely the current PDF hashes")

    def run(name, action):
        try:
            detail = action()
            checks.append({"check": name, "pass": True, "detail": detail})
        except (AssertionError, ValueError, KeyError, TypeError, FileNotFoundError) as exc:
            problems.append(name + ": " + str(exc))
            checks.append({"check": name, "pass": False, "detail": str(exc)})

    def inventory():
        forms = ("FR_lecture", "FR_complet", "EN_reading", "EN_full")
        expected_paths = {f"books/{book}_{form}.pdf"
                          for book in ("I", "II", "III", "IV", "V", "VI", "W")
                          for form in forms}
        expected_paths |= {f"SAMPLE/I_{form}.pdf" for form in forms}
        actual = recursive_pdf_inventory(ROOT)
        require(set(pdfs) == expected_paths, "Publication PDF filenames differ from the exact32 required paths")
        require(set(actual) == expected_paths,
                "Recursive PDF inventory differs: extra=" + repr(sorted(set(actual) - expected_paths)) +
                "; missing=" + repr(sorted(expected_paths - set(actual))))
        require(all(row["pdf_signature"] and row["pdf_suffix"] for row in actual.values()),
                "A publication .pdf file lacks a PDF signature")
        require(all(actual[name]["sha256"] == digest for name, digest in pdfs.items()),
                "Publication PDF changed during recursive inventory")
        require(len(pdfs) == 32 and len(books) == 28 and len(full) == 14 and len(reading) == 16 and len(all_full) == 16,
                "Expected28 complete books,4 sample PDFs,14 complete full forms and16 reading PDFs")
        diagnostic = verify_diagnostic_evidence(ROOT, require_no_originals=True)
        evidence[DIAGNOSTIC_MANIFEST] = sha(ROOT / DIAGNOSTIC_MANIFEST)
        evidence["scripts/caption_pdf_evidence.py"] = sha(ROOT / "scripts/caption_pdf_evidence.py")
        for fixture in diagnostic:
            evidence[fixture["encoded_path"]] = fixture["encoded_sha256"]
        for name in pdfs:
            require((ROOT / name).with_suffix(".tex").exists(), "Missing standalone master: " + name)
        required = ["ADVICE.md", "MAP.csv", "NAMES.csv", "MAP_CHANGES.md", "archive.sty",
                    "MACROS.md", "normalize.py", "lint.py", "NORMALIZED.tsv", "FIXES.tsv",
                    "STANDARD_TESTS.tsv", "build_edition.py", "CHANGES_EN.tsv", "README.md",
                    "CHECK_EVENTS.tsv", "OPEN_DECISIONS.md"]
        for name in required:
            require((ROOT / name).is_file() and (ROOT / name).stat().st_size > 0,
                    "Missing required deliverable: " + name)
        changes = rows(ROOT / "CHANGES_EN.tsv")
        require(len(changes) == 7 and len({r["page"] for r in changes}) == 5,
                "The seven authorized English carry hunks on five pages are incomplete")
        events = rows(ROOT / "CHECK_EVENTS.tsv")
        require(len(events) == 1 and events[0]["statement_id"] == "none",
                "This editorial run must not imply mathematical verification")
        return {"complete_book_pdfs": len(books), "sample_pdfs": len(pdfs) - len(books),
                "recursive_actual_pdf_count": len(actual), "recursive_pdf_paths": sorted(actual),
                "encoded_diagnostic_fixtures": len(diagnostic),
                "required_files": len(required), "english_carry_hunks": 7}

    def map_rebuild():
        data = report("reports/MAP_REBUILD_FINAL.json")
        require(data["status"] == "PASS" and len(data["files"]) == 8,
                "Map regeneration is incomplete")
        for item in data["files"]:
            require(item["byte_identical"] and sha(ROOT / item["file"]) == item["sha256"],
                    "Stale map evidence: " + item["file"])
            evidence[item["file"]] = item["sha256"]
        with (ROOT / "MAP.csv").open(newline="") as h:
            mapped = list(csv.DictReader(h))
        with (ROOT / "NAMES.csv").open(newline="") as h:
            names = list(csv.DictReader(h))
        aggregates = [r for r in mapped if r["scans"] == "all"]
        require(len(mapped) == 496 and len(aggregates) == 178 and
                len({r["cote"] for r in aggregates}) == 178, "Incomplete catalogue map")
        require(Counter(r["kind"] for r in names) == {"book": 8, "chapter": 47},
                "Incomplete bilingual names")
        return {"cotes": 178, "scan_range_rows": 318, "books": 8, "chapters": 47,
                "regenerated_files": 8}

    def bounds():
        data = report("reports/bounds_final/SUMMARY.json")
        bind(data, pdfs, "Physical ink bounds")
        require(all(r["pass"] and not r["outside_ink"] for r in data), "Ink extends beyond a physical sheet")
        return {"pdfs": len(data), "outside_ink": 0, "tolerance_pt": 2}

    def colors():
        data = report("reports/READING_COLORS_FINAL.json")
        bind(data, reading, "Reading grayscale")
        require(all(r["pass"] for r in data), "Chromatic reading-form ink remains")
        return {"pdfs": len(data), "chromatic_operators": 0}

    def navigation():
        data = report("reports/NAVIGATION_FINAL.json")
        bind(data["pdfs"], books, "Navigation")
        require(set(data["status_counts"]) <= {"PASS"}, "Heading/contents destination requires review")
        return {"pdfs": len(data["pdfs"]), "destinations": data["outline_destinations"]}

    def margins():
        data = report("reports/MARGIN_LABEL_FINAL.json")
        bind(data["pdfs"], pdfs, "Margin labels")
        for key in ["distinct_label_pairs_intersecting", "label_rectangles_outside_page", "diagnostics"]:
            require(data["counts"][key] == 0, "Margin-label gate: " + key)
        return data["counts"]

    def glyphs():
        data = report("reports/FINAL_FULL_GLYPH_GATE.json")
        bind(data["pdfs"], all_full, "Full-form glyph control")
        require(data["pass"] and not data["errors"] and all(r["pass"] for r in data["pdfs"]),
                "Unresolved full-form glyph difference")
        return {"pdfs": len(data["pdfs"]), "unresolved_differences": 0}

    def note_captions():
        data = report("reports/ORPHAN_NOTE_LABEL_FINAL.json")
        bind(data["pdfs"], pdfs, "Block-note caption census")
        require(data["pass"] and data["true_orphans_remaining"] == 0 and
                data["candidates_requiring_review"] == 0,
                "A marginal-note caption remains detached or unreviewed")
        return {"pdfs": len(data["pdfs"]), "unresolved_orphan_captions": 0}

    def corpus():
        data = report("reports/STANDARD_FINAL_SUMMARY.json")
        require(data["tests"] == 128 and data["passes"] == 128 and data["failures"] == 0,
                "The128 cote/form/language tests are incomplete")
        require(data["missing_glyphs"] == 0 and not data["current_source_and_style_hash_mismatches"],
                "Stale corpus test or missing-character warning")
        hash_path = ROOT / "reports/STANDARD_FINAL_HASHES.tsv"
        evidence[hash_path.relative_to(ROOT).as_posix()] = sha(hash_path)
        checked = 0
        for row in rows(hash_path):
            path = ROOT / row["file"]
            if path.is_file():
                require(sha(path) == row["sha256"], "Stale standard support file: " + row["file"])
                checked += 1
        require(checked >= 8, "Incomplete standard support-file hash inventory")
        lint_path = ROOT / "reports/LINT_after_static.tsv"
        lint = rows(lint_path)
        evidence[lint_path.relative_to(ROOT).as_posix()] = sha(lint_path)
        require(len({r["file"] for r in lint}) == 4486 and not any(r["rule"].startswith("E") for r in lint),
                "Incomplete or blocking final static lint")
        normal_path = ROOT / "reports/NORMALIZER_IDEMPOTENCE.tsv"
        normal = rows(normal_path)
        evidence[normal_path.relative_to(ROOT).as_posix()] = sha(normal_path)
        require(len(normal) == 4486 and all(all(int(r[k]) == 0 for k in
                ["new_edits", "changed_on_final_input", "second_pass_edits", "changed_on_second_pass"])
                for r in normal), "Normalizer is not idempotent on every final language file")
        return {"cote_tests": 128, "language_files": 4486, "blocking_lint": 0,
                "new_normalizer_edits": 0, "support_hashes_checked": checked}

    def overlay():
        data = report("reports/SOURCE_OVERLAY_FINAL.json")
        require(not data["errors"] and not data["extra_files"] and data["source_pages"] == 4486,
                "Incomplete source overlay accounting")
        digest = hashlib.sha256()
        paths = sorted(p for lang in ["en", "fr"]
                       for p in (args.source_dir / "pages" / lang).rglob("*.tex"))
        require(len(paths) == 4486, "Supplied current FR/EN source inventory differs")
        for path in paths:
            relative = path.relative_to(args.source_dir / "pages")
            changed = ROOT / "pages_changed" / relative
            content = (changed if changed.exists() else path).read_bytes()
            digest.update(relative.as_posix().encode() + b"\0" + content + b"\0")
        require(digest.hexdigest() == data["source_corpus_sha256"], "Source overlay hash is stale")
        rebuilt = report("reports/REBUILD_FROM_OVERLAY.json")
        require(rebuilt["status"] == "PASS" and rebuilt["masters_compared"] == 28 and
                rebuilt["equal_source_language_files"] == 4486 and not rebuilt["source_tree_changed_during_check"],
                "Overlay reconstruction is incomplete")
        for item in rebuilt["masters"]:
            path = ROOT / "books" / item["master"]
            require(sha(path) == item["overlay_master_sha256"], "Delivered master is stale: " + item["master"])
        return {"source_files": 4486, "changed_files": data["changed_files"], "masters_reconstructed": 28}

    def scaling():
        data = report("reports/scaling_final/SCALING_SUMMARY.json")
        require(data["compared_files"] == 4486 and not data["parse_errors"], "Incomplete source-scale audit")
        require(data["status"] == "PASS" and not data["runtime_errors"], "Unresolved runtime-scale audit")
        for key in ["sub_point_seven_transform_shape_events", "explicit_source_scalebox_below_point_seven",
                    "nested_box_or_shape_cases", "runtime_below_point_seven", "compound_scale_issues",
                    "below70_compound_issues"]:
            require(data[key] == 0, "Scale gate: " + key)
        manifest_path = ROOT / "reports/scaling_final/SCALING_HASH_MANIFEST.json"
        require(sha(manifest_path) == data["hash_manifest_sha256"], "Stale scale binding manifest")
        manifest = report("reports/scaling_final/SCALING_HASH_MANIFEST.json")
        bind(manifest["runtime_bindings"], pdfs, "Runtime scaling")
        require(data["runtime_log_count"] == 32 and data["runtime_pdf_count"] == 32,
                "Missing zero-event or measured runtime-scale log")
        for item in manifest["runtime_bindings"]:
            for key in ["pdf", "master", "report"]:
                relative = item[key].removeprefix("edition/")
                path = ROOT / relative
                require(sha(path) == item[key + "_sha256"], "Stale scale input: " + relative)
                evidence[relative] = item[key + "_sha256"]
            parent = (ROOT / item["pdf"].removeprefix("edition/")).parent
            for name, digest in item["adjacent_support_sha256"].items():
                require(sha(parent / name) == digest, "Stale scale support: " + name)
        source_path = ROOT / "reports/scaling_final/SCALING_SOURCE_HASHES.tsv"
        require(sha(source_path) == data["source_hashes_manifest_sha256"], "Stale scale source manifest")
        evidence[source_path.relative_to(ROOT).as_posix()] = sha(source_path)
        sources = rows(source_path)
        require(len(sources) == 4486 and len({r["file"] for r in sources}) == 4486,
                "Incomplete scale source hashes")
        for item in sources:
            changed = ROOT / "pages_changed" / item["file"]
            current = changed if changed.exists() else args.source_dir / "pages" / item["file"]
            require(sha(current) == item["current_sha256"], "Stale scale source: " + item["file"])
        return {"source_files": 4486, "pdfs": 32, "measured_events": data["runtime_events"],
                "minimum_local_factor": data["runtime_minimum"], "sub_70_percent_cases": 0,
                "compound_scale_issues": 0}

    for name, action in [("deliverable inventory", inventory), ("map reconstruction", map_rebuild), ("physical ink bounds", bounds),
                         ("reading grayscale", colors), ("heading navigation", navigation),
                         ("margin label geometry", margins), ("full glyph preservation", glyphs),
                         ("marginal-note captions", note_captions),
                         ("complete corpus", corpus), ("overlay reconstruction", overlay),
                         ("local scale floor", scaling)]:
        run(name, action)
    result = {"pass": not problems, "problems": problems, "checks": checks, "pdfs": pdfs,
              "evidence_sha256": evidence,
              "scope": "Technical publication gates. Per-PDF logs, exact source links, coverage, fill and actual visual review are additionally required by write_typesetting_report.py; no mathematical proof checking."}
    (ROOT / "reports/GLOBAL_PUBLICATION_GATES.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"pass": result["pass"], "problems": problems}, ensure_ascii=False))
    if args.require_complete and problems:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
