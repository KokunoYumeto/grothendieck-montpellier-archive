#!/usr/bin/env python3
"""Build the Montpellier books from supplied pages and this edition's data.

No cote-specific content is embedded in this program.  All selection, labels,
placements, and exceptional patches are data in the map and report files.
Each generated .tex contains its text and compiles with the delivered styles.
Python 3.10+; LuaLaTeX from a standard TeX Live for --compile (the default).
"""
from __future__ import annotations

import argparse
import collections
import concurrent.futures
import csv
import datetime
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
FORMS = {"FR_lecture": ("fr", "reading"), "FR_complet": ("fr", "full"),
         "EN_reading": ("en", "reading"), "EN_full": ("en", "full")}
RIGHTS_EN = "The rights in the original work belong to its author or the author's representatives or heirs. Our transcription, translation, corrections and typesetting were produced by AI. They have no human author and, in our understanding, are not protected by copyright; where any right of ours exists nonetheless, it is dedicated to the public domain under CC0 1.0. All of this work reproduces or translates the original work, so nothing here licenses or authorizes any reproduction, translation or other use of that work. This edition is published for educational, non-profit purposes, and we claim no rights we do not hold. If you hold rights in this work and object to its publication here, please open a GitHub issue and we will take it down."
RIGHTS_FR = "Les droits sur l’œuvre originale appartiennent à son auteur ou aux représentants ou héritiers de l’auteur. Notre transcription, notre traduction, nos corrections et notre composition ont été produites par une IA. Elles n’ont pas d’auteur humain et, selon notre compréhension, ne sont pas protégées par le droit d’auteur ; si un droit nous appartient néanmoins, il est dédié au domaine public sous CC0 1.0. L’ensemble de ce travail reproduit ou traduit l’œuvre originale : rien ici n’accorde donc de licence ni d’autorisation de reproduction, de traduction ou d’autre utilisation de cette œuvre. Cette édition est publiée à des fins pédagogiques et non lucratives, et nous ne revendiquons aucun droit que nous ne détenons pas. Si vous détenez des droits sur cette œuvre et vous opposez à sa publication ici, veuillez ouvrir une issue GitHub et nous la retirerons."


def rows(path: Path, delimiter: str = "\t", quoting=csv.QUOTE_MINIMAL) -> list[dict]:
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f, delimiter=delimiter, quoting=quoting))


def write_tsv(path: Path, fields: list[str], data: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter="\t", lineterminator="\n", extrasaction="ignore")
        w.writeheader()
        w.writerows(data)


def esc(s: str) -> str:
    replacements = {"\\": r"\textbackslash{}", "{": r"\{", "}": r"\}", "&": r"\&", "%": r"\%",
                    "$": r"\$", "#": r"\#", "_": r"\_", "~": r"\textasciitilde{}", "^": r"\textasciicircum{}",
                    "→": r"\ensuremath{\to}", "≤": r"\ensuremath{\leq}", "≥": r"\ensuremath{\geq}",
                    "π": r"\ensuremath{\pi}", "ν": r"\ensuremath{\nu}", "∂": r"\ensuremath{\partial}",
                    "≠": r"\ensuremath{\ne}", "≃": r"\ensuremath{\simeq}"}
    replacements.update({c: r"\ensuremath{{}_{" + str(n) + "}}" for n, c in enumerate("₀₁₂₃₄₅₆₇₈₉")})
    return "".join(replacements.get(c, c) for c in str(s))


def natural(s: str):
    return tuple((0, int(x)) if x.isdigit() else (1, x) for x in re.split(r"(\d+)", s))


def in_range(scan: int, value: str) -> bool:
    if value.strip() == "all":
        return True
    for token in re.split(r"[;, ]+", value.strip()):
        if not token:
            continue
        match = re.fullmatch(r"(\d+)(?:[-–](\d+))?", token)
        if not match:
            raise ValueError(f"Invalid map scan range: {value!r}")
        if int(match[1]) <= scan <= int(match[2] or match[1]):
            return True
    return False


def module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise ImportError(path)
    result = importlib.util.module_from_spec(spec)
    sys.modules[name] = result
    spec.loader.exec_module(result)
    return result


def lift_leading_landscape(text: str):
    """Place the scan anchor inside a leading landscape block.

    Only comments, whitespace and the structural scanpage marker may precede
    the opening. A whole-source closing wrapper is lifted too, so deferred
    margins flush before landscape ends. A portrait continuation stays in place.
    """
    opening = re.search(r"\\begin\{landscape\}", text)
    if not opening:
        return text, False, False
    prefix = text[:opening.start()]
    structural = re.sub(r"(?m)%[^\n]*", "", prefix)
    structural = re.sub(r"\\scanpage\{\d+\}", "", structural)
    if structural.strip():
        return text, False, False
    text = prefix + text[opening.end():]
    closing = re.search(r"\\end\{landscape\}\s*$", text)
    whole_source = bool(closing)
    if closing:
        text = text[:closing.start()] + text[closing.end():]
    return text, True, whole_source


class Edition:
    def __init__(self, source: Path, output: Path, page_dir: Path | None, build_date: str):
        self.source, self.output, self.page_dir, self.date = source, output, page_dir, build_date
        self.map = rows(HERE / "MAP.csv", ",")
        self.names = rows(HERE / "NAMES.csv", ",")
        self.book_layout = rows(HERE / "BOOK_LAYOUT.tsv") if (HERE / "BOOK_LAYOUT.tsv").exists() else []
        self.front_layout = rows(HERE / "FRONT_LAYOUT.tsv") if (HERE / "FRONT_LAYOUT.tsv").exists() else []
        self.records = rows(source / "records/PAGES.tsv")
        self.credits = rows(source / "records/CREDITS.tsv")
        self.held = rows(source / "records/HELD.tsv")
        self.independent = {r["cote"]: r["edition_elsewhere"] for r in rows(source / "records/COTES.tsv", quoting=csv.QUOTE_NONE) if r.get("edition_elsewhere")}
        self.by_page = {r["page"]: r for r in self.records}
        if len(self.by_page) != len(self.records):
            raise ValueError("Duplicate page identities in records/PAGES.tsv")
        self.available = collections.defaultdict(list)
        self.recorded_by_cote = collections.defaultdict(list)
        for record in self.records:
            self.recorded_by_cote[record["cote"]].append(record)
        self.source_paths = {}
        self.unavailable = {}
        self.text_flags = {}
        fp = HERE / "reports/MAP_TEXT_FLAGS.tsv"
        if fp.exists():
            for flag in rows(fp):
                identity = (flag["cote"], flag["scans"])
                if identity in self.text_flags:
                    raise ValueError(f"Duplicate map text flag: {identity}")
                self.text_flags[identity] = flag
        self.dispositions = {}
        dp = HERE / "reports/PAGE_DISPOSITIONS.tsv"
        if dp.exists():
            self.dispositions = {r["page"]: r for r in rows(dp)}
        self.labels = {}
        self.held_reasons = {}
        hp = HERE / "reports/HELD_REASON_TRANSLATIONS.tsv"
        if hp.exists():
            self.held_reasons = {r["source_reason"]: r for r in rows(hp)}
        lp = HERE / "reports/PAGE_HEADINGS.tsv"
        if lp.exists():
            self.labels = {r["page"]: r for r in rows(lp)}
        projection_path = HERE / "scripts/page_projection.py"
        self.projector = module(projection_path, "page_projection") if projection_path.exists() else None
        self.annotator = module(HERE / "mark_projection.py", "mark_projection") if (HERE / "mark_projection.py").exists() else None
        # Ranged rows replace the aggregate row for actual text selection.
        split = {r["cote"] for r in self.map if r["scans"] != "all"}
        self.units = [r for r in self.map if r["scans"] != "all" or r["cote"] not in split]
        self.book_names = {r["key"]: r for r in self.names if r["kind"] == "book"}
        self.chapters = [r for r in self.names if r["kind"] == "chapter"]
        self.coverage = []
        self.verify_map()
        self.verify_sources()

    def verify_map(self):
        self.unit_by_page = {}
        for record in self.records:
            match = re.fullmatch(re.escape(record["cote"]) + r"_scan(\d+)", record["page"])
            if not match or int(match[1]) != int(record["scan"]):
                raise ValueError(f"Page identity disagrees with cote/scan metadata: {record['page']}")
            matches = [u for u in self.units if u["cote"] == record["cote"] and in_range(int(record["scan"]), u["scans"])]
            if len(matches) != 1:
                raise ValueError(f"Expected exactly one executable map row for {record['page']}; got {len(matches)}")
            self.unit_by_page[record["page"]] = matches[0]
        for u in self.units:
            if u["book"] not in self.book_names:
                raise ValueError(f"Unknown book {u['book']} for {u['cote']}/{u['scans']}")
            if not any(n["key"] == u["chapter"] and n["book"] == u["book"] for n in self.chapters):
                raise ValueError(f"Unknown chapter {u['chapter']}")
        keys = {(u["cote"], u["scans"]) for u in self.map}
        for identity, flag in self.text_flags.items():
            if identity not in keys or flag["policy"] not in {"external_pointer", "independent_edition"}:
                raise ValueError(f"Invalid map text flag: {identity} / {flag['policy']}")

    def page_candidates(self, record, lang):
        relative = Path(lang) / record["cote"] / (record["page"] + ".tex")
        candidates = [HERE / "pages_changed" / relative]
        if self.page_dir:
            candidates.insert(0, self.page_dir / relative)
        candidates.append(self.source / "pages" / relative)
        return candidates

    def verify_sources(self):
        """Inventory every recorded page before selecting only complete pairs.

        A record with neither language supplied is explicitly unavailable. One
        supplied language is an error, as are page files absent from PAGES.
        Selection never silently incorporates or drops an unrecorded new page.
        """
        roots = [self.source / "pages", HERE / "pages_changed"]
        if self.page_dir:
            roots.insert(0, self.page_dir)
        diagnostics = []
        seen_roots = set()
        for root in roots:
            if root.resolve() in seen_roots:
                continue
            seen_roots.add(root.resolve())
            for lang in ("fr", "en"):
                langroot = root / lang
                if not langroot.exists():
                    continue
                for path in sorted(langroot.rglob("*.tex")):
                    record = self.by_page.get(path.stem)
                    if record is None:
                        diagnostics.append({"kind": "unrecorded page file", "file": str(path),
                                            "detail": "Add a matching PAGES.tsv record and MAP allocation before building."})
                    elif path.relative_to(langroot).parts != (record["cote"], path.name):
                        diagnostics.append({"kind": "wrong cote directory", "file": str(path),
                                            "detail": "The file directory differs from its PAGES.tsv cote."})
        availability = []
        for record in self.records:
            found = {}
            for lang in ("fr", "en"):
                path = next((p for p in self.page_candidates(record, lang) if p.is_file()), None)
                if path:
                    found[lang] = path
                    self.source_paths[record["page"], lang] = path
            if len(found) == 2:
                status = "available"
                self.available[record["cote"]].append(record)
            elif not found:
                status = "not supplied"
                self.unavailable[record["page"]] = record
            else:
                status = "incomplete language pair"
                diagnostics.append({"kind": status, "file": record["page"],
                                    "detail": "Both French and English page files are required; supplied: " + ", ".join(found)})
            availability.append({"page": record["page"], "cote": record["cote"], "scan": record["scan"],
                                 "status": status, "fr_file": str(found.get("fr", "")), "en_file": str(found.get("en", ""))})
        reportdir = self.output / "reports"
        write_tsv(reportdir / "PAGE_AVAILABILITY.tsv", ["page", "cote", "scan", "status", "fr_file", "en_file"], availability)
        write_tsv(reportdir / "SOURCE_DIAGNOSTICS.tsv", ["kind", "file", "detail"], diagnostics)
        if diagnostics:
            raise ValueError(f"Source inventory has {len(diagnostics)} error(s); see {reportdir / 'SOURCE_DIAGNOSTICS.tsv'}")
        self.availability_counts = dict(collections.Counter(r["status"] for r in availability))

    def unit_flag(self, unit):
        flag = self.text_flags.get((unit["cote"], unit["scans"]))
        if flag:
            return flag
        if unit["cote"] in self.independent:
            return {"policy": "independent_edition", "reason_fr": "Voir l’édition indépendante.",
                    "reason_en": "See the independent edition."}
        return {}

    def page_disposition(self, page, unit=None):
        # A page-level retained annotation is more specific than the policy for
        # its foreign printed carrier. The explicit local decision takes priority.
        flag = self.unit_flag(unit or self.unit_by_page[page["page"]])
        if flag.get("policy") == "independent_edition":
            return {"action": "exclude", "reason": flag["reason_en"],
                    "reason_fr": flag["reason_fr"], "reason_en": flag["reason_en"]}
        disposition = self.dispositions.get(page["page"])
        if disposition:
            return disposition
        if flag.get("policy") in {"external_pointer", "independent_edition"}:
            return {"action": "exclude", "reason": flag["reason_en"],
                    "reason_fr": flag["reason_fr"], "reason_en": flag["reason_en"]}
        return {}

    def body_pages(self, unit):
        if self.unit_flag(unit).get("policy") == "independent_edition":
            return []
        return [p for p in self.unit_pages(unit) if self.page_disposition(p, unit).get("action") != "exclude"]

    def unit_pages(self, unit):
        return sorted([r for r in self.available.get(unit["cote"], []) if in_range(int(r["scan"]), unit["scans"])], key=lambda x: int(x["scan"]))

    def unit_records(self, unit):
        return [r for r in self.recorded_by_cote.get(unit["cote"], []) if in_range(int(r["scan"]), unit["scans"])]

    def book_keys(self):
        keys = {u["book"] for u in self.units if self.body_pages(u)}
        return sorted(keys, key=lambda x: float(self.book_names[x]["order"]))

    def read_page(self, record, lang):
        path = self.source_paths.get((record["page"], lang))
        if path is None:
            raise FileNotFoundError(f"No {lang} source for {record['page']}")
        text = path.read_text(encoding="utf-8")
        if self.projector:
            text = self.projector.project_page(record["page"], lang, text)
        return text, path

    def front(self, key, lang, form, subset):
        fr = lang == "fr"
        policies = [r for r in self.front_layout if r["book"] == key and
                    r["language"] in ["all", lang] and r["form"] in ["all", form]]
        if len(policies) > 1:
            raise ValueError("Ambiguous editorial frontmatter layout policy: " + str(key))
        policy = policies[0] if policies else None
        dimensions = {}
        if policy:
            for name in ("guide_font_pt", "guide_leading_pt", "toc_font_pt", "toc_leading_pt",
                         "heading_font_pt", "heading_leading_pt", "heading_after_pt",
                         "chapter_gap_pt", "contents_before_pt", "contents_after_pt", "preface_gap_pt"):
                value = float(policy[name])
                if not (0 <= value <= 18):
                    raise ValueError("Invalid editorial frontmatter dimension: " + name)
                dimensions[name] = f"{value:g}"
            for prefix in ("guide", "toc"):
                size, leading = float(policy[prefix + "_font_pt"]), float(policy[prefix + "_leading_pt"])
                if not (9 <= size <= 11 and size < leading <= 15):
                    raise ValueError("Invalid editorial frontmatter font policy: " + prefix)
            if not (11 <= float(policy["heading_font_pt"]) < float(policy["heading_leading_pt"]) <= 18):
                raise ValueError("Invalid editorial frontmatter heading policy")
        title = self.book_names[key]["title_" + lang]
        formname = {("fr", "reading"): "Édition de lecture", ("fr", "full"): "Édition complète",
                    ("en", "reading"): "Reading edition", ("en", "full"): "Full edition"}[lang, form]
        label = ("Livre " if fr else "Book ") + key if key in {"I", "II", "III", "IV", "V", "VI"} else ("Entrée" if fr else "Front door") if key == "D" else ("Atelier" if fr else "Workshop")
        out = [r"\documentclass[11pt,oneside,openany]{book}", r"\usepackage[" + form + r"]{archive}", r"\usepackage{edition-book}",
               r"\ARCHIVEreading" + ("true" if form == "reading" else "false"), r"\ArchiveFrench" + ("true" if fr else "false"),
               r"\renewcommand\contentsname{" + ("Table des matières" if fr else "Contents") + "}",
               r"\hypersetup{pdftitle={" + esc(title + " — " + formname) + r"},pdfauthor={Alexander Grothendieck},bookmarksopen=false}",
               r"\begin{document}", r"\begin{titlepage}\thispagestyle{empty}\centering",
               r"{\Large Alexander Grothendieck\par}\vspace{20mm}",
               r"{\LARGE " + ("Les manuscrits de Montpellier" if fr else "The Montpellier manuscripts") + r"\par}\vspace{15mm}",
               r"{\large " + esc(label) + r"\par}\medskip", r"{\LARGE\bfseries " + esc(title) + r"\par}\vspace{13mm}",
               r"{\large " + esc(formname) + r"\par}"]
        if subset:
            out.append(r"\medskip " + esc(("Extrait : " if fr else "Selection: ") + subset) + r"\par")
        out += [r"\vfill " + esc(self.date) + r"\par\end{titlepage}", r"\pagenumbering{arabic}"]
        guide_open = r"\begingroup\small\setlength\parskip{1pt}"
        preface_gap = r"\bigskip"
        if policy:
            d = dimensions
            heading = r"\fontsize{" + d["heading_font_pt"] + "pt}{" + d["heading_leading_pt"] + r"pt}\selectfont"
            # This group ends immediately after the contents. It changes only
            # editorial frontmatter; manuscript and shared style state are intact.
            out += [r"\begingroup", r"\makeatletter",
                    r"\def\@makeschapterhead#1{\vspace*{0pt}{\parindent\z@\raggedright\normalfont" + heading + r"\bfseries #1\par\nobreak\vskip" + d["heading_after_pt"] + "pt}}",
                    r"\patchcmd{\l@chapter}{\vskip1.0em \@plus\p@}{\vskip" + d["chapter_gap_pt"] + r"pt}{}{\PackageError{edition-front}{Cannot apply contents chapter spacing}{The book class chapter entry must retain its expected spacing token.}}",
                    r"\renewcommand\EditionContents{\par\addvspace{" + d["contents_before_pt"] + r"pt}\Needspace{6\baselineskip}\noindent{" + heading + r"\bfseries\contentsname\par}\vspace{" + d["contents_after_pt"] + r"pt}\begingroup\fontsize{" + d["toc_font_pt"] + "pt}{" + d["toc_leading_pt"] + r"pt}\selectfont\parskip=0pt\@starttoc{toc}\endgroup}",
                    r"\makeatother"]
            guide_open = r"\begingroup\fontsize{" + d["guide_font_pt"] + "pt}{" + d["guide_leading_pt"] + r"pt}\selectfont\setlength\parskip{0pt}"
            preface_gap = r"\vspace{" + d["preface_gap_pt"] + "pt}"
        out += [r"\chapter*{" + ("Quel livre lire" if fr else "Which book to read") + "}", r"\markboth{}{}", guide_open]
        if fr:
            choices = [
                ("Français, édition de lecture.", "Lisez cette forme pour suivre le texte français avec les insertions intégrées et les passages biffés omis. Les mots douteux portent un discret soulignement pointillé relié au scan."),
                ("Français, édition complète.", "Lisez cette forme pour voir les lectures alternatives, les suppressions, les insertions et les notes marginales. Les marques apparaissent à leur place dans le texte."),
                ("Anglais, édition de lecture.", "Lisez cette forme pour une traduction suivant les mêmes choix de lecture que le français. Les passages écrits en anglais par Grothendieck conservent leur langue originale."),
                ("Anglais, édition complète.", "Lisez cette forme pour suivre la traduction avec toutes les variantes et marques. Les numéros de scan permettent de la comparer à l’édition française complète.")]
            preface = "La mention première lecture, à côté du numéro de scan, signifie que cette page n’a pas encore été relue une seconde fois contre son scan."
            scope = "Les numéros de scan et de page manuscrite, les lectures douteuses et les lacunes illisibles sont reliés aux scans de l’archive. Les textes à venir figurent dans la table des matières."
        else:
            choices = [
                ("French reading edition.", "Read this form to follow the French text with insertions integrated and canceled passages omitted. Doubtful words carry a faint dotted underline linked to the scan."),
                ("French full edition.", "Read this form to see alternative readings, deletions, insertions, and marginal notes. The marks appear at their positions in the text."),
                ("English reading edition.", "Read this form for a translation following the same reading choices as the French. Passages written in English by Grothendieck retain their original language."),
                ("English full edition.", "Read this form to follow the translation with every alternative and mark. Scan numbers allow comparison with the French full edition.")]
            preface = "The label first reading beside a scan number means that the page has not yet been read a second time against its scan."
            scope = "Scan and manuscript page numbers, uncertain readings, and illegible places link to the archive scans. Texts to come appear in the contents."
        for name, paragraph in choices:
            out.append(r"\noindent\textbf{" + esc(name) + "} " + esc(paragraph) + "\n\n")
        out += [preface_gap + r"\noindent " + esc(preface), "\n\n" + esc(scope),
                r"\par\endgroup", r"\EditionContents"]
        if policy:
            out.append(r"\par\endgroup")
        return out

    def metadata(self, unit, lang, ranges):
        fr = lang == "fr"
        records = self.unit_records(unit)
        link = records[0]["archive_viewer"].split("#", 1)[0] if records else f"https://grothendieck.umontpellier.fr/web/viewer.html?file=../{unit['cote']}.pdf"
        return [r"{\small\noindent " + esc(("Titre de l’archive : " if fr else "Archive title: ") + unit["archive_title"]) + r"\par",
                r"\noindent " + esc("Cote " + unit["cote"] + " · " + unit["years"] + " · scans " + ", ".join(ranges)) + r"\quad\href{" + link + "}{" + ("Voir les scans" if fr else "Open the scans") + r"}\par}\smallskip"]

    def build(self, key, suffix, chapter_filter=None, cote_filter=None):
        lang, form = FORMS[suffix]
        fr = lang == "fr"
        subset = ", ".join((chapter_filter or []) + (["cote " + c for c in cote_filter] if cote_filter else []))
        out = self.front(key, lang, form, subset)
        included, assigned, chapter_starts, mark_rows = [], [], [], []
        unavailable, pointers = [], []
        chapters = sorted([n for n in self.chapters if n["book"] == key and (not chapter_filter or n["key"] in chapter_filter)], key=lambda n: float(n["order"]))
        for chapter in chapters:
            units = sorted([u for u in self.units if u["book"] == key and u["chapter"] == chapter["key"] and (not cote_filter or u["cote"] in cote_filter)], key=lambda u: natural(u["position"]))
            if not units and cote_filter:
                continue
            present = any(self.body_pages(u) for u in units)
            if present:
                out.append(r"\EditionChapter{" + esc(chapter["key"]) + "}{" + esc(chapter["title_" + lang]) + "}")
                out.append(r"\label{chapter-" + chapter["key"] + "}")
                chapter_starts.append(chapter["key"])
            else:
                policies = [self.unit_flag(u).get("policy") or
                            ("external_pointer" if self.unit_pages(u) and not self.body_pages(u) else "") for u in units]
                if policies and all(p == "independent_edition" for p in policies):
                    status = " — édition indépendante" if fr else " — independent edition"
                elif policies and all(p in {"external_pointer", "independent_edition"} for p in policies):
                    status = " — renvois documentaires" if fr else " — documentary references"
                else:
                    status = " — à venir" if fr else " — to come"
                out.append(r"\EditionPlanned{chapter}{" + esc(chapter["key"] + " " + chapter["title_" + lang] + status) + "}")
            # Adjacent residual ranges of one text are one reading unit.
            groups = []
            for unit in units:
                identity = (unit["cote"], unit["title_fr"], unit["title_en"], self.unit_flag(unit).get("policy", ""))
                if groups and groups[-1][0] == identity:
                    groups[-1][1].append(unit)
                else:
                    groups.append((identity, [unit]))
            for _, group in groups:
                unit = group[0]
                group_pages = sorted([p for g in group for p in self.unit_pages(g)], key=lambda p: int(p["scan"]))
                unavailable.extend(p for g in group for p in self.unit_records(g) if p["page"] in self.unavailable)
                title = unit["title_" + lang]
                toc = title + " (cote " + unit["cote"] + ")"
                flag = self.unit_flag(unit)
                policy = flag.get("policy")
                assigned.extend(group_pages)
                body_pages = [] if policy == "independent_edition" else [p for p in group_pages if self.page_disposition(p).get("action") != "exclude"]
                if policy == "independent_edition" or (policy == "external_pointer" and not body_pages) or (group_pages and not body_pages):
                    pointer = (" — édition indépendante" if fr else " — independent edition") if policy == "independent_edition" else (" — document extérieur non reproduit" if fr else " — external document not reproduced")
                    out.append(r"\EditionPlanned{section}{" + esc(toc + pointer) + "}")
                    reason = flag.get("reason_" + lang)
                    if not reason:
                        reason = "; ".join(dict.fromkeys(self.page_disposition(p).get("reason_" + lang) or self.page_disposition(p).get("reason", "") for p in group_pages))
                    pointers.append({"unit": unit, "ranges": [g["scans"] for g in group], "policy": policy or "external_pointer", "reason": reason})
                    continue
                if not group_pages:
                    out.append(r"\EditionPlanned{section}{" + esc(toc + (" — à venir" if fr else " — to come")) + "}")
                    continue
                out.append(r"\EditionText{" + esc(title) + "}{" + esc(toc) + "}")
                out += self.metadata(unit, lang, [g["scans"] for g in group])
                for p in body_pages:
                    text, path = self.read_page(p, lang)
                    source_hash = hashlib.sha256(path.read_bytes()).hexdigest()
                    pid = p["page"]
                    text, landscape_open, landscape_close = lift_leading_landscape(text)
                    out += [f"% BEGIN_SOURCE {pid} {lang} {source_hash}", r"\begingroup"]
                    if landscape_open:
                        out.append(r"\begin{landscape}")
                    out += [r"\ArchiveContext{" + p["cote"] + "}{" + p["scan"] + "}{" + p["archive_viewer"] + "}{" + ("1" if p["reading"] == "first reading" else "0") + "}",
                            r"\renewcommand\ArchiveScanAnchor[1]{\phantomsection\label{scan-" + pid + "}}"]
                    heading = self.page_disposition(p).get("heading_" + lang) or self.labels.get(pid, {}).get("heading_" + lang)
                    if heading:
                        out.append(r"\EditionPageHeading{" + esc(heading) + "}")
                    if self.annotator:
                        text, inventory = self.annotator.annotate(text, pid, form)
                        mark_rows.extend([dict(r, book=key, edition=suffix) for r in inventory])
                    out += [text, r"\ArchiveEndScan"]
                    if landscape_close:
                        out.append(r"\end{landscape}")
                    out += [r"\endgroup", f"% END_SOURCE {pid}"]
                    included.append(p)
        # Every assigned page is either present or an explicit source exclusion.
        excluded = [p for p in assigned if p["page"] not in {q["page"] for q in included}]
        self.back(out, assigned, included, excluded, unavailable, pointers, lang, form, key)
        out.append(r"\end{document}")
        name = key + "_" + suffix
        self.output.mkdir(parents=True, exist_ok=True)
        target = self.output / (name + ".tex")
        target.write_text("\n".join(out) + "\n", encoding="utf-8")
        manifests = self.output / "reports"
        manifests.mkdir(exist_ok=True)
        data = {"book": key, "edition": suffix, "language": lang, "form": form, "date": self.date,
                "chapters": chapter_starts, "assigned_pages": [p["page"] for p in assigned],
                "included_pages": [p["page"] for p in included], "excluded_pages": [p["page"] for p in excluded],
                "unavailable_recorded_pages": [p["page"] for p in unavailable],
                "pointers": [{"cote": p["unit"]["cote"], "scans": p["ranges"], "policy": p["policy"]} for p in pointers],
                "source_availability": self.availability_counts,
                "tex_sha256": hashlib.sha256(target.read_bytes()).hexdigest()}
        (manifests / (name + ".json")).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        if mark_rows:
            write_tsv(manifests / (name + "_marks.tsv"), list(mark_rows[0]), mark_rows)
        for p in assigned:
            self.coverage.append({"book": key, "edition": suffix, "page": p["page"], "status": "included" if p["page"] in data["included_pages"] else "excluded", "reason": self.page_disposition(p).get("reason", "")})
        for p in unavailable:
            self.coverage.append({"book": key, "edition": suffix, "page": p["page"], "status": "not supplied", "reason": "Recorded page; neither language source supplied in this build."})
        return target

    def back(self, out, assigned, included, excluded, unavailable, pointers, lang, form, key=None):
        fr = lang == "fr"
        prologue = r"\par\markboth{}{}\begingroup\small\setlength\parskip{1pt}"
        policies = [r for r in self.book_layout if r["book"] == key and
                    r["language"] in ["all", lang] and r["form"] in ["all", form]]
        if len(policies) > 1:
            raise ValueError("Ambiguous editorial backmatter layout policy: " + str(key))
        if policies:
            policy = policies[0]
            size, leading = float(policy["font_pt"]), float(policy["leading_pt"])
            if not (9 <= size <= 11 and size < leading <= 15):
                raise ValueError("Invalid editorial backmatter font policy")
            prologue = (r"\par\markboth{}{}\begingroup\renewcommand\small{\fontsize{" +
                        f"{size:g}pt" + "}{" + f"{leading:g}pt" +
                        r"}\selectfont}\small\setlength\parskip{1pt}")
        out += [prologue, r"\EditionBackHeading{" + ("Index des scans" if fr else "Scan index") + "}",
                r"{\small\begin{multicols}{3}\setlength\parindent{0pt}"]
        for p in sorted(assigned, key=lambda p: (natural(p["cote"]), int(p["scan"]))):
            omit = p["page"] in {q["page"] for q in excluded}
            label = ("omitted-" if omit else "scan-") + p["page"]
            out.append(esc(p["cote"] + " / " + p["scan"]) + (r"\textsuperscript{*}" if omit else "") + r"\hfill\pageref{" + label + r"}\par")
        out.append(r"\end{multicols}}")
        if excluded:
            out.append(r"{\small * " + esc("Document non reproduit : renvoi à la liste des exclusions." if fr else "Unreproduced document: reference to the exclusion list.") + "}")
        if pointers:
            out.append(r"\EditionBackHeading{" + ("Éditions indépendantes et documents de référence" if fr else "Independent editions and documentary references") + "}")
            for pointer in pointers:
                unit = pointer["unit"]
                out.append(r"\par\smallskip\Needspace{4\baselineskip}\noindent\textbf{" + esc(unit["title_" + lang]) + r"}\par")
                out += self.metadata(unit, lang, pointer["ranges"])
                out.append(r"{\small " + esc(pointer["reason"]) + r"\par}")
        out.append(r"\EditionBackHeading{" + ("Crédits" if fr else "Credits") + "}")
        bases = {p["french_base"] for p in included}
        translators = {p["english_by"] for p in included}
        for c in self.credits:
            if (c["layer"] == "french" and c["key"] in bases) or (c["layer"] == "english" and c["key"] in translators):
                out.append(r"\noindent\textbf{" + esc(c["key"]) + "}. " + esc(c["what it did"] + " — " + c["by"]) + r".\par\smallskip")
        if any(p["english"] == "older: carry the changes" for p in included):
            out.append(esc("Les sept changements signalés du français ont été reportés dans l’anglais par GPT-6 Astra (ChatGPT Pro mode)." if fr else "The seven specified French changes were carried into English by GPT-6 Astra (ChatGPT Pro mode).") + r"\par\smallskip")
        out.append(esc("this edition built by GPT-6 Astra (ChatGPT Pro mode)") + r".\par\smallskip")
        out.append(esc("Le projet Commutator de Michel Hua a été lu comme témoin là où les travaux antérieurs en signalent l’usage ; cette transcription témoin n’est pas reproduite. Les données fournies ne donnent pas une attribution exhaustive de cet usage par page." if fr else "Michel Hua’s Commutator project was read as a witness where its use is recorded in the earlier work; that witness transcription is not reproduced. The supplied records do not give an exhaustive page-by-page attribution of that use.") + r"\par")
        out.append(r"\EditionBackHeading{" + ("Droits" if fr else "Rights") + "}")
        out.append(esc(RIGHTS_FR if fr else RIGHTS_EN))
        if form == "full":
            out.append(r"\EditionBackHeading{" + ("Lecture et traduction de chaque page" if fr else "Reading and translation of every page") + "}")
            fields = [("reading", "R"), ("french_base", "F"), ("english", "E"), ("english_by", "T")]
            codes = {}
            for field, prefix in fields:
                vals = sorted({p[field] for p in assigned})
                codes[field] = {val: prefix + str(i + 1) for i, val in enumerate(vals)}
                legend = [r"\textbf{" + codes[field][val] + "}: " + esc(val or ("non indiqué" if fr else "not stated")) for val in vals]
                out.append(r"{\small\noindent " + r"\quad ".join(legend) + r"\par}")
            out += [r"\smallskip{\small\setlength\tabcolsep{3pt}\begin{longtable}{@{}llcccc@{\hspace{5mm}}llcccc@{\hspace{5mm}}llcccc@{}}",
                    " & ".join([r"\textbf{Cote}&\textbf{Scan}&\textbf{R}&\textbf{F}&\textbf{E}&\textbf{T}"] * 3) + r"\\\hline\endhead"]
            ordered = sorted(assigned, key=lambda p: (natural(p["cote"]), int(p["scan"])))
            height = (len(ordered) + 2) // 3
            for i in range(height):
                cells = []
                for column in range(3):
                    index = column * height + i
                    if index < len(ordered):
                        p = ordered[index]
                        cells.extend([esc(p["cote"]), p["scan"]] + [codes[f][p[f]] for f, _ in fields])
                    else:
                        cells.extend([""] * 6)
                out.append(" & ".join(cells) + r"\\")
            out.append(r"\end{longtable}}")
        out.append(r"\EditionBackHeading{" + ("Pages absentes ou non reproduites" if fr else "Pages absent or not reproduced") + "}")
        cotes = {p["cote"] for p in assigned + unavailable}
        held = [h for h in self.held if h["page"].split("_scan")[0] in cotes]
        if not held and not excluded and not unavailable and not any(self.page_disposition(p).get("action") == "partial" for p in included):
            out.append(esc("Aucune page signalée comme retenue ou exclue pour les cotes présentes." if fr else "No pages are recorded as held or excluded for the cotes present."))
        omission_groups = collections.defaultdict(list)
        for p in excluded + included:
            d = self.page_disposition(p)
            if d.get("action") in {"exclude", "partial"}:
                omission_groups[(d["action"], d.get("reason_" + lang) or d["reason"])].append(p)
        for (action, reason), group in omission_groups.items():
            labels = "".join(r"\phantomsection\label{omitted-" + p["page"] + "}" for p in group) if action == "exclude" else ""
            links = ", ".join(r"\href{" + p["archive_viewer"] + "}{" + esc(p["cote"] + "/" + p["scan"]) + "}" for p in group)
            out.append(r"\par\smallskip\noindent " + labels + links + ": " + esc(reason))
        held_groups = collections.defaultdict(list)
        for h in held:
            reason = h["why it is not in this package"]
            translated = self.held_reasons.get(reason, {}).get("reason_" + lang, reason)
            held_groups[translated].append(h["page"].replace("_scan", "/"))
        for reason, pages in held_groups.items():
            out.append(r"\par\smallskip\noindent " + esc(", ".join(pages) + ": " + reason))
        if unavailable:
            text = "Pages enregistrées dont la transcription n’est pas fournie pour cette construction : " if fr else "Recorded pages whose transcription is not supplied for this build: "
            links = ", ".join(r"\href{" + p["archive_viewer"] + "}{" + esc(p["cote"] + "/" + p["scan"]) + "}" for p in unavailable)
            out.append(r"\par\smallskip\noindent " + esc(text) + links)
        out.append(r"\par\endgroup")


def compile_tex(path: Path, passes: int = 2):
    env = os.environ.copy()
    if (HERE / "tex_environment.py").exists():
        mod = module(HERE / "tex_environment.py", "tex_environment")
        if hasattr(mod, "environment"):
            env = mod.environment()
    started = time.monotonic()
    results = []
    settled = False
    for n in range(max(passes, 5)):
        before_aux = {suffix: hashlib.sha256(path.with_suffix(suffix).read_bytes()).hexdigest() if path.with_suffix(suffix).exists() else None for suffix in (".aux", ".toc", ".out")}
        r = subprocess.run(["lualatex", "-interaction=nonstopmode", "-halt-on-error", "-file-line-error", path.name], cwd=path.parent, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, errors="replace", timeout=7200)
        (path.parent / "reports" / (path.stem + f"_pass{n+1}.stdout")).write_text(r.stdout, encoding="utf-8")
        results.append(r.returncode)
        if r.returncode:
            break
        after_aux = {suffix: hashlib.sha256(path.with_suffix(suffix).read_bytes()).hexdigest() if path.with_suffix(suffix).exists() else None for suffix in (".aux", ".toc", ".out")}
        settled = before_aux == after_aux
        if n + 1 >= passes and settled:
            break
    logpath = path.with_suffix(".log")
    log = logpath.read_text(encoding="utf-8", errors="replace") if logpath.exists() else ""
    over = [float(x) for x in re.findall(r"Overfull \\[hv]box \(([\d.]+)pt too (?:wide|high)", log)]
    pages = re.search(r"Output written on .*?\((\d+) pages?", log, re.S)
    return {"book": path.stem, "ok": results[-1] == 0 and settled and path.with_suffix(".pdf").exists(), "references_settled": settled, "returncodes": ",".join(map(str, results)),
            "over_2pt": sum(x > 2 for x in over), "max_over_pt": max(over or [0]), "missing_characters": log.count("Missing character:"),
            "pdf_pages": int(pages[1]) if pages else 0, "seconds": round(time.monotonic() - started, 2),
            "error": next((x for x in log.splitlines() if x.startswith("!") or re.search(r"\.tex:\d+: ", x)), "")}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--source-dir", type=Path, required=True, help="Unpacked original ARCHIVE_EDITION_1 input")
    ap.add_argument("--output-dir", type=Path, default=HERE / "books")
    ap.add_argument("--page-dir", type=Path, help="Optional prepared pages root containing fr/ and en/")
    ap.add_argument("--book", action="append")
    ap.add_argument("--chapter", action="append")
    ap.add_argument("--cote", action="append")
    ap.add_argument("--form", choices=list(FORMS), action="append")
    ap.add_argument("--date", default=datetime.date.today().isoformat())
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--passes", type=int, default=2)
    ap.add_argument("--no-compile", action="store_true")
    args = ap.parse_args(argv)
    ed = Edition(args.source_dir.resolve(), args.output_dir.resolve(), args.page_dir.resolve() if args.page_dir else None, args.date)
    keys = args.book or ed.book_keys()
    if args.chapter:
        keys = [k for k in keys if any(c["key"] in args.chapter and c["book"] == k for c in ed.chapters)]
    if args.cote:
        keys = [k for k in keys if any(u["cote"] in args.cote and u["book"] == k for u in ed.units)]
    for selector, values, possible in [("book", args.book, ed.book_names), ("chapter", args.chapter, {x["key"] for x in ed.chapters}), ("cote", args.cote, {x["cote"] for x in ed.map})]:
        if values and any(x not in possible for x in values):
            ap.error(f"Unknown {selector} selector")
    if not keys:
        ap.error("No supplied pages match the requested selection")
    paths = [ed.build(k, form, args.chapter, args.cote) for k in keys for form in (args.form or FORMS)]
    # A standalone master depends only on these delivered support files.
    for pattern in ("*.sty", "archive*.lua"):
        for file in HERE.glob(pattern):
            if file.resolve() != (ed.output / file.name).resolve():
                shutil.copyfile(file, ed.output / file.name)
    write_tsv(ed.output / "reports/PAGE_COVERAGE.tsv", ["book", "edition", "page", "status", "reason"], ed.coverage)
    print(f"Generated {len(paths)} masters for {', '.join(keys)}", flush=True)
    if not args.no_compile:
        results = []
        with concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as pool:
            jobs = {pool.submit(compile_tex, p, args.passes): p for p in paths}
            for future in concurrent.futures.as_completed(jobs):
                result = future.result()
                results.append(result)
                print(json.dumps(result, ensure_ascii=False), flush=True)
        write_tsv(ed.output / "reports/COMPILE.tsv", list(results[0]), sorted(results, key=lambda r: r["book"]))
        if any(not r["ok"] for r in results):
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
