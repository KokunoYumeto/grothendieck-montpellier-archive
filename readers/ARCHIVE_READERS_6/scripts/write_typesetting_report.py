#!/usr/bin/env python3
"""Build TYPESETTING.md only from current, validated reader evidence.

This program does not compile, render files, alter readers, or claim to view
images. It verifies actual inspection records, re-rasterizing their current PDF
pages in memory at the recorded rendering scale. A failed gate writes an
explicitly INCOMPLETE report and returns 1; it cannot leave a complete report
silently in place. Requires PyMuPDF and the adjacent audit_pdf.py.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import fitz

from audit_pdf import log_stats


FORMS = (("fr", "lecture", "reading"), ("fr", "complet", "full"),
         ("en", "reading", "reading"), ("en", "full", "full"))
REQUIRED_KINDS = {"scanpage", "mspage", "unsure", "illegible"}
NUMERIC_LOG_FIELDS = ("overfull_hboxes", "overfull_gt_2pt",
                      "max_overfull_pt", "missing_characters", "errors")
ZERO_AUDIT_FIELDS = ("unlinked", "missing_pdf_markers", "wrong_urls",
                     "automatic_source_ids", "missing_scans",
                     "ink_outside_sheet", "scale_below_floor")
RASTER_SCALE = 1.5


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def pages(value) -> list[int]:
    if isinstance(value, list):
        return sorted({int(n) for n in value})
    return sorted({int(n) for n in str(value).split(",") if n.strip()})


def page_text(value) -> str:
    return ", ".join(map(str, sorted(value))) or "—"


def fmt(value) -> str:
    return f"{value:.5f}".rstrip("0").rstrip(".") if value else "0"


def md_table(headers, rows) -> list[str]:
    def cell(value):
        return str(value).replace("|", r"\|").replace("\n", " ")
    return ["| " + " | ".join(map(cell, headers)) + " |",
            "| " + " | ".join("---" for _ in headers) + " |"] + [
                "| " + " | ".join(map(cell, row)) + " |" for row in rows] + [""]


class Report:
    def __init__(self, root: Path, source: Path):
        self.root = root.resolve()
        self.source = source.resolve()
        self.issues = []
        self.inputs = {}
        self.rows = []
        self.source_checks = {}
        self.books = []
        self.expected = []
        self.gate = {}
        self.audits = {}
        self.book_qa = {}
        self.census = []
        self.top_views = defaultdict(list)
        self.top_comparisons = {}
        self.lm_views = defaultdict(list)
        self.lm_metrics = {}
        self.alg_views = defaultdict(list)

    def label(self, path: Path) -> str:
        return Path(os.path.relpath(path, self.root)).as_posix()

    def use(self, path: Path) -> Path:
        if not path.is_file():
            raise ValueError("missing evidence file: " + self.label(path))
        name, digest = self.label(path), sha(path)
        original = self.inputs.setdefault(name, digest)
        self.require(original == digest,
                     "evidence changed during report validation: " + name)
        return path

    def json(self, path: Path):
        return json.loads(self.use(path).read_text())

    def table(self, path: Path) -> list[dict]:
        with self.use(path).open(newline="") as handle:
            return list(csv.DictReader(handle, delimiter="\t"))

    def require(self, condition, message):
        if not condition:
            self.issues.append(message)

    def load(self):
        self.use(Path(__file__).resolve())
        self.books = self.table(self.source / "records/BOOKS.tsv")
        self.records = self.table(self.source / "records/PAGES.tsv")
        self.expected = [
            f"{b['book']}_{lang.upper()}_{suffix}"
            for b in self.books for lang, suffix, _ in FORMS
        ]
        self.require(len(self.expected) == 40, "expected edition count is not 40")
        self.gate = self.json(self.root / "qa/FINAL_VALIDATION.json")
        self.require(self.gate.get("passed") is True and
                     not self.gate.get("structure_only") and
                     self.gate.get("edition_pdfs") == 40 and
                     not self.gate.get("issues"),
                     "root final source/PDF gate is incomplete or failed")
        audit_list = self.json(self.root / "qa/ALL_PDF_AUDITS.json")
        self.audits = {a["stem"]: a for a in audit_list}
        self.require(len(audit_list) == len(self.audits) == 40 and
                     set(self.audits) == set(self.expected),
                     "ALL_PDF_AUDITS must contain exactly the expected 40 editions")
        self.census = self.table(self.root / "qa/READER_SOURCE_MARKS.tsv")
        for path in sorted(self.root.glob("review_*/BOOK_QA.tsv")):
            for row in self.table(path):
                stem = row["stem"]
                self.require(stem not in self.book_qa,
                             f"{stem}: duplicate BOOK_QA row")
                self.book_qa[stem] = (path, row)
        self.require(set(self.book_qa) == set(self.expected),
                     "BOOK_QA inventories do not contain exactly all 40 editions")
        for row in self.table(self.root / "review_topology/VISUAL_QA.tsv"):
            self.top_views[(row["stem"], int(row["pdf_page"]))].append(row)
        for row in self.table(self.root / "review_topology/VISUAL_FINAL_COMPARISON.tsv"):
            self.top_comparisons[(row["stem"], int(row["pdf_page"]))] = row
        for row in self.table(self.root / "review_147_129/typesetting/INSPECTION.tsv"):
            self.lm_views[row["book"]].append(row)
        metrics = self.json(self.root / "review_147_129/typesetting/FINAL_METRICS.json")
        self.lm_metrics = {r["stem"]: r for r in metrics}
        for row in self.table(self.root / "review_algebra/VISUAL_INSPECTIONS.tsv"):
            if row["stage"].lower() == "final":
                self.alg_views[row["edition"]].append(row)
        # Owner prose qualifies the measurements; it is part of the evidence.
        for relative in ("review_topology/BOOK_QA.md",
                         "review_147_129/TYPESETTING.md",
                         "review_algebra/LAYOUT_QA.md"):
            self.use(self.root / relative)

    def validate_source(self, book, lang):
        key = (book["book"], lang)
        if key in self.source_checks:
            return self.source_checks[key]
        selected = [
            r for cote in book["cotes"].split()
            for r in sorted((x for x in self.records if x["cote"] == cote),
                            key=lambda x: int(x["scan"]))
        ]
        stem = f"{book['book']}_{lang.upper()}"
        master_path = self.use(self.root / (stem + "_master.tex"))
        master = master_path.read_text()
        hashes = re.findall(r"^% SOURCE (\S+) SHA256 ([a-f0-9]{64})", master, re.M)
        self.require([p for p, _ in hashes] == [r["page"] for r in selected],
                     f"{stem}: master source order is stale")
        by_page = dict(hashes)
        for record in selected:
            base = self.source / "french" if lang == "fr" else self.root / "english_new"
            path = self.use(base / record["cote"] / (record["page"] + ".tex"))
            normalized = hashlib.sha256(path.read_text().encode()).hexdigest()
            self.require(by_page.get(record["page"]) == normalized,
                         f"{stem}: stale source content {record['page']}")
        census = [r for r in self.census if
                  r["book"] == book["book"] and r["language"] == lang]
        all_ids = {r["source_id"] for r in census}
        required = {r["source_id"] for r in census if r["kind"] in REQUIRED_KINDS}
        mspage = {r["source_id"] for r in census if r["kind"] == "mspage"}
        present = set(re.findall(r"\\ARsourceMark\{([^}]+)\}", master))
        self.require(len(census) == len(all_ids),
                     f"{stem}: duplicated source census IDs")
        self.require(present == all_ids,
                     f"{stem}: master/census source-marker mismatch")
        value = dict(master=master, all_ids=all_ids, required=required,
                     mspage=mspage, expected_scans={r["page"] for r in selected},
                     kinds=dict(Counter(r["kind"] for r in census)))
        self.source_checks[key] = value
        return value

    def baseline(self, stem, book_row):
        explicit = book_row.get("baseline_log")
        candidates = ([self.root / explicit] if explicit else []) + [
            self.root / "review_147_129/typesetting/baseline" / stem / (stem + ".log"),
            self.root / "review_algebra/layout_before" / (stem + ".log"),
            self.root / "qa/AR120/baseline" / (stem + ".log"),
            self.root / "qa" / stem / "baseline.log",
        ]
        path = next((p for p in candidates if p.is_file()), None)
        if path is None:
            raise ValueError(stem + ": no retained completed baseline log")
        self.use(path)
        complete = "Output written on" in path.read_text(errors="replace")
        self.require(complete, stem + ": selected baseline did not complete a PDF")
        stats = log_stats(path)
        diagnostics = sorted(
            list((self.root / "review_algebra/layout_before").glob(stem + ".*.log")) +
            list((self.root / "review_147_129/typesetting/initial_failed_logs").glob(stem + ".log"))
        )
        diagnostic_rows = []
        for diagnostic in diagnostics:
            self.use(diagnostic)
            diagnostic_rows.append(dict(
                path=self.label(diagnostic),
                completed="Output written on" in diagnostic.read_text(errors="replace"),
                log=log_stats(diagnostic)))
        scope = ("later retained successful run; first successful log was overwritten"
                 if stem == "AR147_EN_reading" else
                 "earliest retained completed run after restoration")
        return dict(path=self.label(path), completed=complete, scope=scope,
                    log=stats, diagnostics=diagnostic_rows)

    def visual(self, stem, pdf_sha, book_path, book_row, audit, doc):
        owner = book_path.parent.name
        evidence = {}
        rendered = []
        ledger = ""
        if owner == "review_topology":
            rendered = pages(book_row["rendered_and_viewed_pages"])
            ledger = "review_topology/VISUAL_QA.tsv"
            for page in rendered:
                image_path = self.root / "qa" / stem / f"p{page:04d}.png"
                current_image_sha = sha(self.use(image_path))
                candidates = self.top_views.get((stem, page), [])
                accepted = None
                for item in reversed(candidates):
                    if (item["pdf_sha256"] == pdf_sha and
                            item["image_sha256"] == current_image_sha):
                        accepted = ("current PDF hash in inspection row", item)
                        break
                    bridge = self.top_comparisons.get((stem, page), {})
                    if (bridge.get("pixels_identical", "").lower() == "true" and
                            bridge.get("prior_pdf_sha256") == item["pdf_sha256"] and
                            bridge.get("final_pdf_sha256") == pdf_sha and
                            bridge.get("prior_image_sha256") == item["image_sha256"] and
                            bridge.get("final_image_sha256") == current_image_sha and
                            item["image_sha256"] == current_image_sha):
                        accepted = ("recorded prior view; final raster identical", item)
                        break
                self.require(accepted is not None,
                             f"{stem} p{page}: no valid actual-view hash chain")
                if accepted:
                    proof, item = accepted
                    self.require(bool(item["assessment"]) and bool(item["viewed_utc"]),
                                 f"{stem} p{page}: empty inspection evidence")
                    evidence[page] = dict(image=self.label(image_path),
                                          proof=proof,
                                          assessment=item["assessment"])
        elif owner == "review_147_129":
            metrics = self.lm_metrics[stem]
            self.require(metrics["status"].lower() == "pass",
                         stem + ": LM final metrics are not passed")
            rendered = pages(metrics["rendered_pages"])
            ledger = "review_147_129/typesetting/INSPECTION.tsv"
            for item in self.lm_views[stem]:
                page = int(item["physical PDF page"])
                self.require(item["PDF SHA256"] == pdf_sha,
                             f"{stem} p{page}: stale LM inspection PDF hash")
                self.require(bool(item["inspection"]) and bool(item["timestamp UTC"]),
                             f"{stem} p{page}: empty inspection evidence")
                evidence[page] = dict(image=item["image"],
                                      proof="current PDF hash in inspection row",
                                      assessment=item["inspection"])
            self.require(int(book_row["rendered_pages"]) == len(rendered) and
                         int(book_row["viewed_pages"]) == len(evidence),
                         stem + ": LM BOOK_QA page counts do not match its ledgers")
            self.require(pages(metrics["viewed_pages"]) == sorted(evidence),
                         stem + ": LM metrics/inspection page lists differ")
        elif owner == "review_algebra":
            folder = self.root / owner / "rendered_final" / stem
            folder_sha = self.use(folder / "PDF_SHA256.txt").read_text().strip()
            self.require(folder_sha == pdf_sha, stem + ": stale rendered-folder PDF hash")
            manifest = self.table(folder / "RENDERED.tsv")
            rendered = pages([int(r["physical_page"]) for r in manifest])
            ledger = "review_algebra/VISUAL_INSPECTIONS.tsv"
            for item in self.alg_views[stem]:
                page = int(item["physical PDF page"])
                image_path = (self.root / owner / item["image"]).resolve()
                self.require(bool(item["observed result"]),
                             f"{stem} p{page}: empty actual-view observation")
                evidence[page] = dict(image=self.label(image_path),
                                      proof="final view ledger + current folder and BOOK_QA hashes",
                                      assessment=item["observed result"])
            self.require(pages(book_row["rendered_pages"]) == rendered and
                         pages(book_row["viewed_pages"]) == sorted(evidence),
                         stem + ": algebra BOOK_QA lists do not match final ledgers")
        elif owner == "review_integration":
            rendered = pages(book_row["rendered_pages"])
            ledger = self.label(book_path)
            for page in pages(book_row["viewed_pages"]):
                evidence[page] = dict(image=f"qa/{stem}/p{page:04d}.png",
                                      proof="actual-view attestation in current-hash BOOK_QA row",
                                      assessment="Actual viewed-page list recorded by root worker.")
        else:
            raise ValueError(stem + ": unsupported visual-evidence owner " + owner)

        self.require(bool(rendered) and bool(evidence), stem + ": no recorded visual sample")
        self.require(set(rendered) == set(evidence),
                     stem + ": planned rendered pages and actual viewed pages differ")
        verified = []
        for page in sorted(evidence):
            self.require(1 <= page <= len(doc), f"{stem}: impossible visual page {page}")
            if not 1 <= page <= len(doc):
                continue
            item = evidence[page]
            image_path = self.use(self.root / item["image"])
            recorded = fitz.Pixmap(str(image_path))
            current = doc[page - 1].get_pixmap(
                matrix=fitz.Matrix(RASTER_SCALE, RASTER_SCALE), alpha=False)
            identical = (recorded.width == current.width and
                         recorded.height == current.height and
                         recorded.n == current.n and
                         recorded.samples == current.samples)
            self.require(identical, f"{stem} p{page}: inspected image differs from current PDF")
            item["image_sha256"] = sha(image_path)
            item["pixels_match_current_pdf"] = identical
            item["pdf_page"] = page
            if identical:
                verified.append(page)
        return dict(rendered_pages=rendered, viewed_pages=sorted(evidence),
                    validated_pages=verified, ledger=ledger,
                    proof_methods=sorted({e["proof"] for e in evidence.values()}),
                    images=[evidence[p] for p in sorted(evidence)])

    def edition(self, book, lang, suffix, form):
        stem = f"{book['book']}_{lang.upper()}_{suffix}"
        start_issues = len(self.issues)
        audit = self.audits[stem]
        book_path, book_row = self.book_qa[stem]
        source = self.validate_source(book, lang)
        pdf_path = self.use(self.root / (stem + ".pdf"))
        pdf_sha = sha(pdf_path)
        self.require(audit.get("pdf_sha256") == pdf_sha,
                     stem + ": final root audit has a stale PDF hash")
        self.require(book_row["pdf_sha256"] == pdf_sha,
                     stem + ": BOOK_QA has a stale PDF hash")
        if "status" in book_row:
            self.require(book_row["status"].lower() in {"pass", "passed"},
                         stem + ": BOOK_QA is not passed")
        else:
            self.require(book_row.get("current_receipt") == "True",
                         stem + ": BOOK_QA receipt is not current")
        receipt = self.json(self.root / "logs" / (stem + ".success.json"))
        self.require(receipt.get("passes", 0) >= 2, stem + ": fewer than two TeX passes")
        self.require(set(receipt["sha256"]) == {stem + ".tex", stem + ".pdf", "style.tex"},
                     stem + ": incomplete build-receipt hash set")
        for name, digest in receipt["sha256"].items():
            self.require(sha(self.use(self.root / name)) == digest,
                         stem + ": stale build receipt: " + name)
        self.require(audit["current_build_receipt"] is True,
                     stem + ": root audit does not certify its receipt")
        audit_sidecars = audit.get("audit_input_sha256", {})
        required_sidecars = {
            "logs/" + stem + suffix
            for suffix in (".log", ".ar-links.tsv", ".ar-scans.tsv", ".ar-scales.tsv")
        }
        self.require(required_sidecars <= set(audit_sidecars),
                     stem + ": root audit lacks sidecar input hashes")
        for name, digest in audit_sidecars.items():
            self.require(sha(self.use(self.root / name)) == digest,
                         stem + ": root audit has a stale sidecar: " + name)
        expected_tex = source["master"].replace(
            r"\providecommand\ARedition{full}", r"\def\ARedition{" + form + "}", 1)
        self.require((self.root / (stem + ".tex")).read_text() == expected_tex,
                     stem + ": edition/master source drift")

        log_path = self.use(self.root / "logs" / (stem + ".log"))
        stats = log_stats(log_path)
        self.require("Output written on" in log_path.read_text(errors="replace"),
                     stem + ": final log did not complete a PDF")
        for key in NUMERIC_LOG_FIELDS:
            self.require(stats[key] == audit["log"][key],
                         f"{stem}: stale root numerical audit: {key}")
        self.require(not any(stats[k] for k in ("overfull_gt_2pt", "missing_characters", "errors")),
                     stem + ": final log exceeds the accepted error/glyph/width limits")
        for key in ZERO_AUDIT_FIELDS:
            self.require(not audit[key], f"{stem}: failed root audit: {key}")

        links = self.table(self.root / "logs" / (stem + ".ar-links.tsv"))
        linked = {r["source_id"] for r in links if int(r["linked_runs"]) > 0}
        ids = {r["source_id"] for r in links}
        anchor_only = sorted(r["source_id"] for r in links if int(r["direct_runs"]) == 0)
        self.require(source["required"] <= linked,
                     stem + ": required source marks lack links")
        self.require(ids <= source["all_ids"], stem + ": unknown registered PDF source IDs")
        self.require(len(ids) == len(links) == audit["source_markers"] == audit["source_ids"],
                     stem + ": registered source-marker counts differ")
        self.require(anchor_only == sorted(audit["anchor_only"]),
                     stem + ": anchor-only source counts differ")
        self.require(audit["required_source_links"] == len(source["required"]) and
                     audit["required_source_links_found"] == len(source["required"] & linked) and
                     audit["master_source_markers"] == len(source["all_ids"]),
                     stem + ": root source census counts differ")
        scales = self.table(self.root / "logs" / (stem + ".ar-scales.tsv"))
        minimum_ratio = min((float(r["scale"]) for r in scales), default=1)
        minimum_effective = min((float(r["effective_vs_11pt"]) for r in scales), default=1)
        self.require(len(scales) == audit["resize_calls"] and
                     abs(minimum_ratio - audit["minimum_resize_ratio"]) < 1e-10 and
                     abs(minimum_effective - audit["minimum_effective_vs_11pt"]) < 1e-10,
                     stem + ": stale measured-resize audit")
        self.require(minimum_ratio >= .7 - 1e-6 and minimum_effective >= .7 - 1e-6,
                     stem + ": measured size falls below 70%")
        scan_rows = self.table(self.root / "logs" / (stem + ".ar-scans.tsv"))
        scan_map = {r["cote"] + "_scan" + r["scan"].zfill(3): pages(r["physical_pages"])
                    for r in scan_rows}
        self.require(set(scan_map) == source["expected_scans"],
                     stem + ": missing or unexpected scan in final PDF inventory")
        self.require(audit["source_scans"] == audit["linked_scans"] == len(scan_map),
                     stem + ": root scan counts differ")
        baseline = self.baseline(stem, book_row)
        with fitz.open(pdf_path) as doc:
            self.require(len(doc) == audit["pdf_pages"], stem + ": stale PDF page count")
            numeric_book_columns = {
                "pages": audit["pdf_pages"], "pdf_pages": audit["pdf_pages"],
                "source_markers": len(links), "source_marks": len(links),
                "pdf_links": audit["raw_pdf_links"], "scan_count": len(scan_map),
                "source_scans": len(scan_map),
                "named_link_runs": audit["named_source_link_runs"],
                "after_overfull_gt_2pt": stats["overfull_gt_2pt"],
                "final_overfull_gt_2pt": stats["overfull_gt_2pt"],
                "missing_characters": stats["missing_characters"],
                "final_missing_characters": stats["missing_characters"],
            }
            for key, expected in numeric_book_columns.items():
                if key in book_row:
                    self.require(int(book_row[key]) == expected,
                                 f"{stem}: BOOK_QA disagrees with current audit: {key}")
            visual = self.visual(stem, pdf_sha, book_path, book_row, audit, doc)
            for page, physical in scan_map.items():
                self.require(bool(physical) and all(1 <= p <= len(doc) for p in physical),
                             f"{stem}: invalid scan physical-page range for {page}")

        # Cover every positive overflow in retained complete or aborted logs,
        # including small accepted overflows and the current final log.
        overflow_sources = set()
        prior_logs = [baseline["log"], stats] + [d["log"] for d in baseline["diagnostics"]]
        for prior in prior_logs:
            overflow_sources.update(x["source_page"] for x in prior["overflows"]
                                    if x["points"] > 0)
        lost_history = []
        if book["book"] == "AR150":
            lost_history = ["150_scan053", "150_scan094"]
            overflow_sources.update(lost_history)
        overflow_pages = sorted({n for page in overflow_sources for n in scan_map.get(page, [])})
        unmapped = sorted(overflow_sources - set(scan_map))
        self.require(not unmapped,
                     stem + ": prior overflow cannot be mapped to current source pages: " +
                     ", ".join(unmapped))
        self.require(set(overflow_pages) <= set(visual["validated_pages"]),
                     stem + ": overflow-history pages not actually viewed in current form: " +
                     page_text(set(overflow_pages) - set(visual["validated_pages"])))
        row = dict(
            stem=stem, book=book["book"], language=lang, form=form, pdf_sha256=pdf_sha,
            pdf_pages=audit["pdf_pages"], final_log=self.label(log_path), baseline=baseline,
            log=stats, source_scans=len(scan_map), annotated_source_items=len(source["all_ids"]),
            required_source_links=len(source["required"]),
            required_source_links_found=len(source["required"] & linked),
            manuscript_page_marks=len(source["mspage"]),
            manuscript_page_links_found=len(source["mspage"] & linked),
            source_marks=len(links), source_mark_kinds=source["kinds"],
            raw_pdf_links=audit["raw_pdf_links"],
            named_source_link_runs=audit["named_source_link_runs"],
            anchor_only_source_marks=len(anchor_only),
            direct_source_marks=len(ids) - len(anchor_only),
            resize_calls=len(scales), minimum_resize_ratio=minimum_ratio,
            minimum_effective_vs_11pt=minimum_effective,
            off_sheet_ink=len(audit["ink_outside_sheet"]),
            overflow_history_sources=sorted(overflow_sources),
            overflow_history_physical_pages=overflow_pages,
            lost_log_overflow_sources=lost_history,
            book_qa=self.label(book_path), visual=visual,
            passed=len(self.issues) == start_issues)
        self.rows.append(row)
        print(f"{stem}: {len(visual['validated_pages'])} current raster/view records validated",
              flush=True)

    def run(self):
        self.load()
        for book in self.books:
            for lang, suffix, form in FORMS:
                stem = f"{book['book']}_{lang.upper()}_{suffix}"
                try:
                    self.edition(book, lang, suffix, form)
                except Exception as error:
                    self.issues.append(f"{stem}: {type(error).__name__}: {error}")
        self.require(len(self.rows) == 40, "not all 40 editions completed report validation")
        self.require(sum(r["pdf_pages"] for r in self.rows) ==
                     self.gate.get("physical_pdf_pages"), "root total PDF page count differs")
        # Detect evidence changes during verification rather than accepting a
        # mixed snapshot while another worker is writing final records.
        for name, digest in list(self.inputs.items()):
            path = self.root / name
            self.require(path.is_file() and sha(path) == digest,
                         "evidence changed during report validation: " + name)

    def summary(self):
        rows = self.rows
        unique_ids = {r["source_id"] for r in self.census}
        unique_required = {r["source_id"] for r in self.census
                           if r["kind"] in REQUIRED_KINDS}
        return dict(
            schema_version=1, passed=not self.issues and len(rows) == 40,
            editions=len(rows), expected_editions=40,
            physical_pdf_pages=sum(r["pdf_pages"] for r in rows),
            validated_visual_page_pairs=sum(len(r["visual"]["validated_pages"]) for r in rows),
            rendered_visual_page_pairs=sum(len(r["visual"]["rendered_pages"]) for r in rows),
            recorded_viewed_page_pairs=sum(len(r["visual"]["viewed_pages"]) for r in rows),
            validated_visual_editions=sum(bool(r["visual"]["validated_pages"]) for r in rows),
            annotated_source_items=sum(r["annotated_source_items"] for r in rows),
            source_marks=sum(r["source_marks"] for r in rows),
            required_source_links=sum(r["required_source_links"] for r in rows),
            required_source_links_found=sum(r["required_source_links_found"] for r in rows),
            manuscript_page_marks=sum(r["manuscript_page_marks"] for r in rows),
            manuscript_page_links_found=sum(r["manuscript_page_links_found"] for r in rows),
            distinct_archival_source_item_ids=len(unique_ids),
            distinct_required_archival_source_ids=len(unique_required),
            raw_pdf_links=sum(r["raw_pdf_links"] for r in rows),
            named_source_link_runs=sum(r["named_source_link_runs"] for r in rows),
            anchor_only_source_marks=sum(r["anchor_only_source_marks"] for r in rows),
            direct_source_marks=sum(r["direct_source_marks"] for r in rows),
            overfull_hboxes=sum(r["log"]["overfull_hboxes"] for r in rows),
            max_overfull_pt=max((r["log"]["max_overfull_pt"] for r in rows), default=0),
            overfull_gt_2pt=sum(r["log"]["overfull_gt_2pt"] for r in rows),
            missing_characters=sum(r["log"]["missing_characters"] for r in rows),
            errors=sum(r["log"]["errors"] for r in rows),
            off_sheet_ink=sum(r["off_sheet_ink"] for r in rows),
            resize_calls=sum(r["resize_calls"] for r in rows),
            minimum_resize_ratio=min((r["minimum_resize_ratio"] for r in rows), default=1),
            minimum_effective_vs_11pt=min((r["minimum_effective_vs_11pt"] for r in rows), default=1),
            size_floor=.70, geometry_tolerance_pt=.01, raster_scale=RASTER_SCALE,
            raster_engine="PyMuPDF " + fitz.VersionBind,
            source_positions=self.gate.get("source_pages"),
            retained_body_pages=self.gate.get("retained_body_pages"),
            omission_notices=self.gate.get("omission_notices"),
            issues=self.issues, edition_details=rows,
            evidence_sha256=dict(sorted(self.inputs.items())),
            generator_sha256=sha(Path(__file__)),
        )

    def markdown(self, summary):
        out = ["# Typesetting and PDF verification", ""]
        if summary["passed"]:
            out += [
                "**COMPLETE: all 40 editions pass the current source, build, PDF, and "
                "recorded-visual-evidence gates.**", "",
                f"The delivered readers contain {summary['physical_pdf_pages']:,} physical PDF "
                f"pages. {summary['validated_visual_page_pairs']:,} distinct edition/page pairs "
                "have actual inspection records whose retained images match the current PDFs "
                "pixel for pixel. Numerical checks cover every PDF page; visual inspection is "
                "a documented sample, including every source span implicated by the retained "
                "overflow history.", "",
            ]
        else:
            out += ["**INCOMPLETE: this report must not be treated as final approval.**", ""]
            out += ["- " + issue for issue in self.issues] + [""]
        out += [
            "The final root gate is qa/FINAL_VALIDATION.json, with the forty numerical audits "
            "in qa/ALL_PDF_AUDITS.json. The machine-readable counterpart of this report is "
            "qa/TYPESETTING_SUMMARY.json. It includes the full current PDF hashes, image hashes, "
            "per-page validation results, baseline paths, and hashes of every input used here.", "",
            "## Scope and baseline limitations", "",
            "The execution environment was lost during the work. Only retained checkpoint "
            "material survived; the earlier engine logs and PDFs were not recoverable. "
            "The main before/after table therefore uses each edition's earliest retained "
            "**completed** engine log after restoration, not an invented measurement of the "
            "untouched package. Some source-local and shared-style repairs were already in "
            "place when these complete baselines were captured.", "",
            "AR147_EN_reading has an additional limitation: its first validated completed "
            "log was overwritten during the later visual repair before it was copied. Its "
            "retained completed baseline is a later successful run. It is explicitly labeled "
            "below and is not called the initial unrepaired or first successful measurement.", "",
            "Earlier aborted attempts and intermediate diagnostic logs are listed separately. "
            "An aborted log measures only the material reached before its source-LaTeX error. "
            "In particular, the AR147/AR129 worker's BOOK_QA before-counts use those aborted "
            "attempts; the global complete-baseline table deliberately uses the completed "
            "snapshots instead. The old AR150 overflow locations 150_scan053 and 150_scan094 "
            "were retained as inspection targets, but no pre-outage width is reconstructed.", "",
            "## Whole-PDF numerical result", "",
        ]
        out += md_table(
            ["Measure", "Final result"],
            [
                ("Editions / physical PDF pages", f"{summary['editions']} / {summary['physical_pdf_pages']:,}"),
                ("Log errors / missing characters", f"{summary['errors']} / {summary['missing_characters']}"),
                ("Horizontal overfull boxes / boxes >2pt",
                 f"{summary['overfull_hboxes']} / {summary['overfull_gt_2pt']}"),
                ("Largest horizontal overflow", fmt(summary["max_overfull_pt"]) + "pt"),
                ("Ink items beyond the physical sheet", summary["off_sheet_ink"]),
                ("Geometry tolerance", "0.01pt for floating-point bounds"),
                ("Measured resize calls", summary["resize_calls"]),
                ("Minimum measured resize ratio", f"{summary['minimum_resize_ratio']:.6f}"),
                ("Minimum measured effective size / 11pt", f"{summary['minimum_effective_vs_11pt']:.6f}"),
                ("Required floor", "0.70 for both measured ratios"),
            ])
        out += [
            "The size measurements come from the emitted resize inventory, including the "
            "enclosing font size. Discarded measurement trials are excluded. A ratio of 1 "
            "with zero calls means no resizebox operation was used. Explicit 10pt displays "
            "are 90.9% of the 11pt body size; unresized 8pt diagram labels are 72.7%. "
            "Ordinary mathematical subscripts retain their mathematical role. The report "
            "does not infer a universal font-size census from the resize log.", "",
            "## Before and after, every edition", "",
            "All counts in this table are horizontal overfull boxes. The all-box count "
            "includes positive widths within the accepted 2pt limit; the >2pt column "
            "separates failures. Maxima are in points. Missing-character counts are from "
            "the same retained complete baseline and the final log. Every final error "
            "count and off-sheet-ink count is zero in a complete report.", "",
        ]
        out += md_table(
            ["Edition", "PDF pp.", "All boxes before → after", ">2pt before → after",
             "Max pt before → after", "Missing chars before → after"],
            [(r["stem"], r["pdf_pages"],
              f"{r['baseline']['log']['overfull_hboxes']} → {r['log']['overfull_hboxes']}",
              f"{r['baseline']['log']['overfull_gt_2pt']} → {r['log']['overfull_gt_2pt']}",
              f"{fmt(r['baseline']['log']['max_overfull_pt'])} → {fmt(r['log']['max_overfull_pt'])}",
              f"{r['baseline']['log']['missing_characters']} → {r['log']['missing_characters']}")
             for r in self.rows])
        out += ["### Exact completed-baseline provenance", ""]
        out += md_table(
            ["Edition", "Retained complete baseline", "Scope"],
            [(r["stem"], r["baseline"]["path"], r["baseline"]["scope"]) for r in self.rows])
        out += ["### Earlier and intermediate diagnostic logs", "",
                "These are historical evidence, not an additional delivered edition. "
                "They also contribute overflow locations to the required visual sample.", ""]
        out += md_table(
            ["Log", "Completed PDF?", "All / >2pt boxes", "Max pt", "Missing chars", "Errors"],
            [(d["path"], "yes" if d["completed"] else "no — partial attempt",
              f"{d['log']['overfull_hboxes']} / {d['log']['overfull_gt_2pt']}",
              fmt(d["log"]["max_overfull_pt"]), d["log"]["missing_characters"], d["log"]["errors"])
             for r in self.rows for d in r["baseline"]["diagnostics"]])
        out += [
            "## Source marks and actual PDF links", "",
            "**Annotated items** includes insertions, deletions, margin notes, scan marks, "
            "manuscript-page marks, doubts and illegible passages. **Required source IDs** "
            "counts scan marks, manuscript-page marks, doubts and illegible passages, "
            "including nested marks and marks inside cancellations. These IDs must be "
            "linked in every edition. Manuscript-page marks are also shown separately.", "",
            "**Registered IDs** is the unique source-marker inventory used for PDF links. "
            "**Named runs** counts actual PDF link annotations with source-marker names. "
            "**Raw links** counts all PDF link annotations, including ordinary links. A "
            "single annotation can carry several nested source IDs, while a source mark "
            "can appear in several runs after wrapping or repetition in the full apparatus. "
            "Consequently, raw link counts cannot be substituted for unique-source coverage.", "",
            "**Anchor-only** identifies required marks with no direct visible-content run, "
            "but with a working scan anchor. This preserves access to doubts inside "
            "canceled material omitted from reading editions. They are covered IDs, not "
            "missing links. Direct and anchor runs remain separate in logs/*.ar-links.tsv. "
            "The root gate checked each named PDF annotation against the exact archival "
            "viewer URL and scan number.", "",
        ]
        out += md_table(
            ["Edition", "Scans", "Annotated items", "Required IDs found / expected",
             "Mspage found / expected", "Registered IDs", "Named runs", "Raw links", "Anchor-only"],
            [(r["stem"], r["source_scans"], r["annotated_source_items"],
              f"{r['required_source_links_found']} / {r['required_source_links']}",
              f"{r['manuscript_page_links_found']} / {r['manuscript_page_marks']}",
              r["source_marks"], r["named_source_link_runs"], r["raw_pdf_links"],
              r["anchor_only_source_marks"]) for r in self.rows])
        out += [
            f"Across all forty editions there are {summary['required_source_links_found']:,} "
            f"covered required source-ID instances out of {summary['required_source_links']:,}, "
            f"including {summary['manuscript_page_links_found']:,} manuscript-page instances. "
            f"The PDFs contain {summary['named_source_link_runs']:,} named source-link runs "
            f"and {summary['raw_pdf_links']:,} raw link annotations. "
            f"These are per-edition totals; deduplicating the archival IDs across languages "
            f"and forms gives {summary['distinct_required_archival_source_ids']:,} required "
            "archival source IDs. No hyperlink count is described as a mathematical check.", "",
            "## Measured resize floor, every edition", "",
        ]
        out += md_table(
            ["Edition", "Resize calls", "Minimum ratio", "Minimum effective / 11pt"],
            [(r["stem"], r["resize_calls"], f"{r['minimum_resize_ratio']:.6f}",
              f"{r['minimum_effective_vs_11pt']:.6f}") for r in self.rows])
        out += [
            "## Actual rendered and viewed physical pages", "",
            "The page numbers below are one-based positions in the delivered PDF, not "
            "archival scan numbers. Each table entry lists the worker's planned rendered "
            "sample and actual inspected sample. The generator validates every retained "
            "PNG by re-rasterizing that page from the current PDF in memory at 1.5×, "
            "then comparing dimensions, channels and every pixel. This automated "
            "comparison is a freshness check; the human/model observations remain in "
            "the named inspection ledgers and are not generated by this script.", "",
            "Current inspection PDF hashes bind AR147/AR129 directly. Algebra's final "
            "inspection rows are bound by the current BOOK_QA hash and each rendered "
            "folder's PDF_SHA256.txt. AR120's current-hash BOOK_QA row records the actual "
            "viewed pages. For the topology volumes, a current-hash inspection row or "
            "the recorded prior-view → identical-final-raster chain is required. Changed "
            "sample images were re-viewed and have new inspection rows.", "",
            "The overflow check includes every positive horizontal or vertical overflow "
            "found in the retained baseline, intermediate, aborted and final logs, with "
            "all final physical pages associated with that source span. This includes "
            "accepted sub-2pt warnings. The samples also span early, middle and late text; "
            "front matter, repaired diagrams, apparatus and editorial notices are included "
            "where selected in the workers' ledgers.", "",
        ]
        out += md_table(
            ["Edition", "Rendered pages", "Actually viewed pages", "Current raster validations", "Ledger"],
            [(r["stem"], page_text(r["visual"]["rendered_pages"]),
              page_text(r["visual"]["viewed_pages"]),
              len(r["visual"]["validated_pages"]), r["visual"]["ledger"])
             for r in self.rows])
        out += ["### Current PDF hashes", "",
                "These are the hashes against which receipts and visual evidence were checked.", ""]
        out += md_table(["Edition", "SHA-256"], [(r["stem"], r["pdf_sha256"]) for r in self.rows])
        out += [
            "## Presentation repairs and verification limits", "",
            "Presentation changes are source-local substitutions applied by the build "
            "script to generated reader source. The raw French and the mathematical "
            "readings of english_new remain the source of record. Exact substitutions "
            "are in scripts/*presentation_patches*.json; worker mappings and observations "
            "are in review_topology/PRESENTATION_CHANGES.tsv, "
            "review_147_129/typesetting/PRESENTATION_CHANGES.tsv, and "
            "review_algebra/PRESENTATION_REPAIRS.tsv.", "",
            "The repair methods include breaking long displays at existing mathematical "
            "boundaries, spacing diagrams locally, carrying canceled diagrams' local "
            "styles into the apparatus, placing ordinary accented labels in text mode, "
            "using a landscape page for the elliptic-curve classification table, and "
            "keeping margin material within the sheet. A visually colliding English "
            "diagram on 147_scan138 required a repair despite a clean width log; its "
            "changed page was inspected again. The 129_scan112 notice describes the "
            "absence of transcribed body text, without asserting anything about the "
            "unseen scan.", "",
            "No scan image was used to settle a transcription. Neither successful "
            "typesetting nor a visual inspection establishes a mathematical statement. "
            "Linguistic decisions and suspected readings remain in their separate "
            "review tables; actual mathematical checks remain in CHECK_EVENTS.tsv.", "",
            "## Reproduction and refusal conditions", "",
            "Run from the deliverable directory:", "",
            "    python scripts/verify_deliverable.py",
            "    python scripts/write_typesetting_report.py", "",
            "The second command reads the final root audits, the live receipts and "
            "source/master hashes, link/scan/scale inventories, retained baseline logs, "
            "worker BOOK_QA tables, and inspection evidence. It writes this report and "
            "qa/TYPESETTING_SUMMARY.json only. It does not rebuild or change the PDFs. "
            "Use --check-only to validate without replacing either output. A custom "
            "--root or --source can locate the same package and original source tree.", "",
            "The command exits nonzero and labels the report INCOMPLETE if an edition "
            "is missing, a receipt or audit is stale, source coverage fails, a numerical "
            "limit fails, any planned or historical-overflow page lacks an actual view, "
            "an image differs from its current PDF, or evidence changes while the "
            "report is being assembled. It never manufactures a successful baseline "
            "or converts rendering alone into a visual-inspection claim.", "",
        ]
        return "\n".join(out)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--source", type=Path)
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    root = args.root.resolve()
    report = Report(root, args.source or root.parent / "source")
    try:
        report.run()
    except Exception as error:
        report.issues.append("report prerequisite failure: " +
                             type(error).__name__ + ": " + str(error))
    summary = report.summary()
    if not args.check_only:
        markdown = report.markdown(summary)
        (root / "TYPESETTING.md").write_text(markdown, encoding="utf-8")
        summary["typesetting_md_sha256"] = hashlib.sha256(markdown.encode()).hexdigest()
        (root / "qa/TYPESETTING_SUMMARY.json").write_text(
            json.dumps(summary, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
            encoding="utf-8")
    concise = {k: v for k, v in summary.items()
               if k not in {"edition_details", "evidence_sha256"}}
    print(json.dumps(concise, ensure_ascii=False, indent=2))
    return 0 if summary["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
