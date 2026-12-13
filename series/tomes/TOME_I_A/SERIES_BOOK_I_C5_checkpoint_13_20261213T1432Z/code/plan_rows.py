#!/usr/bin/env python3
"""Plan from explicit source associations, leaving unplaced rows visible.

No keyword classification, mathematical verdict, omission or chapter admission
is performed by this program.
"""
from pathlib import Path
import csv
import json
import collections
import re

root = Path(__file__).resolve().parents[1]
source = Path("inputs/TOME_I_A")
chapters = [
 ("01", "Local algebra and complete presentations", "00AO 05E3 07BW 09FA"),
 ("02", "Schemes, points and local-ring networks", "01H8 01LE 01OH 0GNG"),
 ("03", "Morphisms, dimension and flatness", "01QL 02GX 057M"),
 ("04", "Coherent modules, divisors and meromorphic functions", "01AC 01X6 01WO 0838"),
 ("05", "Descent and limits", "0238 01YT 022L 04LA 0437 04P4 048A"),
 ("06", "Representable functors and moduli", "0266 03BO 03H8 049F 046A 04SL 06TF 05XE 07SZ 05X4 072H 0BPK 0DLT 0DMG 0AHW 0AM7"),
 ("07", "Infinitesimal lifting and divided powers", "09PD 06G7 08KW 08P5 0DVK 07GI"),
 ("08", "Sheaves, derived categories and simplicial topoi", "0007 0011 004C 006A 00UZ 00ZU 05QI 0162 03A4 01D4 01DW 01FQ 09JD 01FX 08CU 0FY0 071T 08EY 09VI"),
 ("09", "Local cohomology and Lefschetz questions", "0DWN 0EI5"),
 ("10", "Duality, differentials and discriminants", "08XG 0DWE 0DWH 0FK4"),
 ("11", "Finite étale covers and fundamental groups", "024J 0BQ6"),
 ("12", "Étale cohomology, purity and traces", "03N1 0F4U 0F5P 0FFG"),
 ("13", "Geometric applications of arithmetic bounds", "0209 02P3 0AZ6 0BRV 0ADW 0C2P 0H4B 026Z"),
]
chapter_by_tag = {tag: number for number, _, tags in chapters for tag in tags.split()}
by_unit = collections.defaultdict(set)
structure = json.loads((source / "index/AG_STRUCTURE.json").read_text())
for part in structure["parts"]:
    for chapter in part["chapters"]:
        plan = chapter_by_tag.get(chapter["id"], "BOUNDARY_REVIEW")
        for section in chapter["sections"]:
            for unit in section["units"]:
                by_unit[unit].add((plan, chapter["id"], section["id"]))
with (root / "INVENTORY.tsv").open(newline="") as handle:
    inventory = list(csv.DictReader(handle, delimiter="\t"))
variants = collections.defaultdict(list)
for line in (root / "records/SOURCE_RECORDS.jsonl").open():
    row = json.loads(line); variants[row["row_id"]].append(row)
paper_routes = {"cohen":"01", "networks":"02", "natural_bundles":"03",
    "meromorphic":"04", "integer_valued":"06", "ega":"07", "divided_powers":"07",
    "diagrams":"08", "nerve_defects":"08", "depth":"09", "henselian":"11"}
paper_by_id = collections.defaultdict(set)
for line in (root / "records/PAPER_STATEMENTS.jsonl").open():
    row = json.loads(line)
    routes = set()
    for path in row.get("source_paths", []):
        match = re.search(r"/papers/([^/]+)/", path)
        if match and match.group(1) in paper_routes:
            routes.add(paper_routes[match.group(1)])
    for identifier in row["row_ids"]:
        paper_by_id[identifier].update(routes)
out = []
counts = collections.Counter()
for row in inventory:
    linked = set()
    reasons = []
    excluded = False
    for variant in variants[row["row_id"]]:
        excluded |= bool(variant.get("excluded_by_prompt"))
        identifiers = [variant.get("source_id"), variant.get("imported_assertions", {}).get("id")]
        for identifier in identifiers:
            if identifier in by_unit:
                linked.update(item[0] for item in by_unit[identifier])
                reasons.append("AG_STRUCTURE explicit unit " + identifier)
    for identifier in [row["row_id"], row["source_id"]]:
        if identifier in by_unit:
            linked.update(item[0] for item in by_unit[identifier])
            reasons.append("AG_STRUCTURE explicit unit " + identifier)
        if identifier in paper_by_id:
            linked.update(paper_by_id[identifier]); reasons.append("current manuscript crosswalk")
    if excluded:
        route = "EXCLUDED_BY_PROMPT"
    elif len(linked) == 1:
        route = next(iter(linked))
    elif len(linked) > 1:
        route = "PLACEMENT_CONFLICT"
    else:
        route = "UNPLACED"
    counts[route] += 1
    out.append(dict(row_id=row["row_id"], source_id=row["source_id"],
        planned_chapter=route, candidate_chapters=";".join(sorted(linked)),
        evidence="; ".join(dict.fromkeys(reasons)),
        state="provisional source placement; no chapter admitted"))
with (root / "records/PLAN_ROWS.tsv").open("w", newline="") as handle:
    writer=csv.DictWriter(handle, fieldnames=list(out[0]), delimiter="\t")
    writer.writeheader(); writer.writerows(out)
lines = ["# Tome A: mathematical plan and full row-placement register", "",
 "Worker: GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A. Recorded on 10 December 2026.", "",
 "This is the active plan, not an admitted table of contents or a substitute for the tome. The human-provenance phase remains open. Each of the 10,440 current inventory work rows has a row in records/PLAN_ROWS.tsv. Explicit inherited section and current-manuscript associations determine the provisional routes below. Missing and conflicting routes remain visible instead of being assigned by keyword or dropped.", "",
 "| Chapter | Subject | Rows with this sole provisional route |", "|---|---|---:|"]
for number, title, _ in chapters:
    lines.append(f"| {number} | {title} | {counts[number]} |")
lines += ["", "## Placement work still required", ""]
for key in ["UNPLACED", "PLACEMENT_CONFLICT", "BOUNDARY_REVIEW", "EXCLUDED_BY_PROMPT"]:
    lines.append(f"- {key}: {counts[key]} rows; exact identifiers and competing evidence are retained in the row register.")
lines += ["", "The boundary-review category preserves required Tome A rows whose inherited headings also touch a subject assigned to another tome. It does not open Tome B or transfer those rows away. The Mellin exclusion is a separate scope decision mandated by the prompt. No other unplaced row is omitted.", "",
 "## Order of the proof work", "",
 "Local algebra precedes its scheme applications. Ordinary versus completed modules, localizations and finite presentations must be fixed before formal lifting. The local-ring network theorem belongs with the reconstruction of scheme morphisms; meromorphic localization belongs with divisors. Descent and representability then supply the language for families. Divided-power and cotangent constructions lead into the derived and simplicial comparisons. Local cohomology, duality and finite étale theory prepare the cohomology and trace chapters.", "",
 "The eleven current manuscript families and their source-reading obligations are described in records/PAPER_PLAN.md. Their substantial results are integrated with the subject of each chapter, preserving the distinctions between existing human results, preceding AI refinements and this run's checks. No independent proof file is substituted for a complete printed proof in the eventual tome.", "",
 "The December arithmetic inputs have a complete file-level reading register in records/ALPOGE_41_READINGS.tsv. Tome A applications currently being proved include exceptional closed subschemes, finite cover counts, the functor-of-points distinction, the exact Artin-function deductions and the comparison between analytic positivity and geometric constructions. Abelian and Néron-model applications are routed for the later tome without opening its package.", "",
 "## Admission gates", "",
 "No chapter is admitted. Every printed statement will acquire its exact inventory wording, label, provenance and current checks when the complete chapter is written after the source census. The two requested editions, the two full readings and the independent final referee report remain required. This plan records work still to be done and cannot produce a complete verdict by itself.", ""]
(root / "TOME_PLAN.md").write_text("\n".join(lines))
(root / "records/PLAN_COUNTS.json").write_text(json.dumps(dict(counts), indent=2)+"\n")
print(json.dumps(dict(counts), indent=2))
