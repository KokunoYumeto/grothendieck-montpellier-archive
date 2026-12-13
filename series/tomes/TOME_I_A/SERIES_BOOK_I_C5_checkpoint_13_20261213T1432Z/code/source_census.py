#!/usr/bin/env python3
"""Census the supplied Tome A source references without certifying their claims.

This program records metadata and candidate locations.  Source-access tiers and
mathematical verdicts require an actual reading and are never inferred from a
previous run's labels.  No source text is copied into the deliverable.
"""
from __future__ import annotations

import argparse
import collections
import csv
import hashlib
import json
from pathlib import Path


def read_tsv(path: Path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(path: Path, fields, rows):
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    root = args.source
    out = args.destination / "records"
    out.mkdir(parents=True, exist_ok=True)
    catalogue = read_tsv(root / "library/CATALOGUE.tsv")
    literature = read_tsv(root / "index/AG_LITERATURE.tsv")
    literature_by_key = {row["key"]: row for row in literature}
    catalogue_by_key = {row["key"]: row for row in catalogue}
    integration = [json.loads(line) for line in (root / "index/STACKS_INTEGRATION.jsonl").read_text().splitlines() if line.strip()]

    candidate_locations = {
        "Stacks": "stacks/TAGS.tsv; stacks/ (resolve the exact cited tag before use)",
        "EGAIV4": "latex_sources/EGA_FR/source/ega4/; latex_sources/EGA_EN/",
        "Le1968Meromorphic": "his_french/23/23_scan045.tex; his_french/23/23_scan046.tex; his_french/23/23_scan047.tex",
        "Kleiman1979Meromorphic": "https://www.e-periodica.ch/cntmng?bot=1&pid=ens-001:1979:25::101",
        "GrothCote42Networks": "his_french/42/",
    }
    access = {}
    targets = {
        "E:VOL_III_D_SCHEMES_papers:thm-meromorphic-realization",
        "E:VOL_III_D_SCHEMES_papers:thm-meromorphic-support",
        "E:VOL_III_D_SCHEMES_papers:cor-meromorphic-cartier",
        "E:RESEARCH_SA23:SA23-D-13",
        "E:VOL_III_D_SCHEMES:proposition-meromorphic-units-pullbacks",
        "E:VOL_III_D_SCHEMES:proposition-canonical-cartier-coefficient",
    }
    # These are explicit readings by /root/sources, not automatic inheritance.
    for identity in targets:
        access[(identity, "Kleiman1979Meromorphic")] = "inspected: pp. 203–206, including page images 204–205"
        access[(identity, "Le1968Meromorphic")] = "inspected: supplied transcription, scans 045–047; original scan not independently collated"
    access[("E:VOL_III_D_SCHEMES_papers:thm-meromorphic-realization", "Stacks")] = "inspected: Tags 01WZ and 01X2 in supplied divisors.tex"
    access[("E:VOL_III_D_SCHEMES_papers:thm-meromorphic-support", "Stacks")] = "inspected: Tag 02OV(1), statement and complete proof"
    access[("E:VOL_III_D_SCHEMES_papers:cor-meromorphic-cartier", "Stacks")] = "inspected: section 01WQ; sharpen to Definition 01WR and Lemma 01WS"
    access[("E:RESEARCH_SA23:SA23-D-13", "Stacks")] = "inspected: Tags 01X3 and 02OV, statement and proof where printed"
    access[("E:VOL_III_D_SCHEMES:proposition-meromorphic-units-pullbacks", "Stacks")] = "inspected: Tag 02OU, statement and complete proof"
    access[("E:VOL_III_D_SCHEMES:proposition-canonical-cartier-coefficient", "EGAIV4")] = "inspected: IV 21.2.9 in supplied French edition, printed p. 261"
    for label in ("theorem-network-reconstruction", "theorem-network-source"):
        access[(f"E:VOL_III_D_SCHEMES_papers:{label}", "FerrandLocalizationLimit2004")] = "inspected: complete primary three-page February 2004 note; Proposition 3 p. 3 and introductory Noetherian-module application p. 1"
    access[("E:VOL_III_D_SCHEMES_papers:theorem-network-reconstruction", "HuaMontpellierV3")] = "inspected: public §32 printed pp. 154–159; separated-target theorem and arbitrary-base remark; no formal-code run"
    access[("E:VOL_III_D_SCHEMES_papers:lemma-network-automatic-continuity", "Stacks")] = "inspected: Tags 0541 and 0542, statements and complete printed proofs in pinned topology.tex"

    mapped = []
    for row in integration:
        references = row.get("literature", [])
        if not references:
            mapped.append({
                "integration_id": row["id"], "eid": row.get("eid", ""),
                "input_origin": row.get("origin", ""), "citation_key": "",
                "relation": "", "names_as_recorded": "", "work_as_recorded": "",
                "locator_as_recorded": "", "candidate_location": "",
                "input_own_flag": "", "current_access": "no direct reference in this row; inspect dependency chain",
                "current_tier": "", "decision": "pending source placement; not assigned to tier (c)",
            })
            continue
        for reference in references:
            key = reference.get("ref", "")
            bib = literature_by_key.get(key, {})
            cat = catalogue_by_key.get(key, {})
            place = cat.get("path_in_package", "") or candidate_locations.get(key, "")
            if not place:
                place = "resolve against catalogue and recorded where_read; not yet located"
            inspected = access.get((row["id"], key), "not inspected at this locator in the current run")
            is_own = bib.get("own", "")
            mapped.append({
                "integration_id": row["id"], "eid": row.get("eid", ""),
                "input_origin": row.get("origin", ""), "citation_key": key,
                "relation": reference.get("relation", ""), "names_as_recorded": bib.get("authors", ""),
                "work_as_recorded": bib.get("title", ""), "locator_as_recorded": reference.get("locator", ""),
                "candidate_location": place, "input_own_flag": is_own,
                "current_access": inspected, "current_tier": "a" if inspected.startswith("inspected:") else "",
                "decision": "AI/project source is not human provenance" if is_own == "yes" else "human-source candidate; bibliographic flag alone is not certification",
            })
    fields = ["integration_id", "eid", "input_origin", "citation_key", "relation", "names_as_recorded", "work_as_recorded", "locator_as_recorded", "candidate_location", "input_own_flag", "current_access", "current_tier", "decision"]
    write_tsv(out / "HUMAN_SOURCE_MAP.tsv", fields, mapped)

    report = {
        "source_root": str(root),
        "catalogue_rows": len(catalogue),
        "catalogue_form_counts": dict(collections.Counter(row["form_in_package"] for row in catalogue)),
        "catalogue_rows_with_local_paths": sum(bool(row["path_in_package"]) for row in catalogue),
        "catalogue_nonempty_paths_absent": [row["path_in_package"] for row in catalogue if row["path_in_package"] and not (root / row["path_in_package"]).exists()],
        "ag_bibliography_rows": len(literature),
        "ag_bibliography_input_own_flags": dict(collections.Counter(row["own"] for row in literature)),
        "integration_rows": len(integration),
        "integration_input_origins": dict(collections.Counter(row.get("origin", "absent") for row in integration)),
        "integration_citation_objects": sum(len(row.get("literature", [])) for row in integration),
        "integration_unique_citation_keys": len({reference["ref"] for row in integration for reference in row.get("literature", [])}),
        "integration_rows_without_direct_citations": sum(not row.get("literature") for row in integration),
        "kept_rows_without_direct_citations": sum(row.get("action") == "keep" and not row.get("literature") for row in integration),
        "source_map_rows": len(mapped),
        "source_map_citations_inspected": sum(row["current_access"].startswith("inspected:") for row in mapped),
        "ag_open_records_exists": (root / "index/AG_OPEN_RECORDS.md").exists(),
        "excluded_mellin_folder_exists": (root / "ours/E_IIID_17_MELLIN").exists(),
        "stage2_paper_folders": sorted(p.name for p in (root / "volumes/VOL_III_D_SCHEMES/VOL_III_D_SCHEMES_papers_stage2/papers").iterdir() if p.is_dir()),
        "note": "Counts are input metadata, not current proof-verification or provenance-completion counts.",
    }
    (out / "SOURCE_CENSUS.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({key: value for key, value in report.items() if not isinstance(value, (dict, list))}, indent=2))


if __name__ == "__main__":
    main()
