#!/usr/bin/env python3
"""Freeze an additive, source-aware Igusa human-provenance proposal.

This script validates identities, source captures, read bounds and immutable
metadata. It does not test mathematics or mutate central statuses.
"""
from pathlib import Path
from datetime import datetime, timezone
import argparse
import collections
import copy
import csv
import hashlib
import importlib.util
import io
import json
import os
import re

ROOT = Path(__file__).resolve().parents[3]
RECORDS = ROOT / "SERIES_BOOK_I/TOME_I_B/records"
WORK = ROOT / "work/tome_b_picard_provenance"
DATA = Path(__file__).with_name("picard_igusa_human_05_data.py")
PREFIX = "HUMAN_PICARD_05_IGUSA"
PAPER_REL = "inputs/TOME_I_B/volumes/VOL_III_C_PICARD/papers/paper_07/VOL_III_C_PICARD_papers_07.tex"
PAPER = ROOT / PAPER_REL
VOLUME = ROOT / "inputs/TOME_I_B/volumes/VOL_III_C_PICARD"
CACHE = ROOT / "work/input_registration_cache_B/PAPER_STATEMENTS.jsonl"
WHO = "GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root/deligne_sa12_check_register; effort not exposed by the session"
EXPECTED_PAPER_HASH = "946b27b054cc7aed5bcb07e904d144e68762e547b138b573fdc72ad2be6a8e3a"
BASE = {
    PREFIX + "_SCOPE_INVENTORY.json": "7e8b227aef306364052a2a429ea0e700b8a9eb29f7c2a2fe46188d72691f3062",
    PREFIX + "_HISTORICAL_BINDINGS.json": "a8a0d1e24d493f42c43ca5b6e0aeeceed814872c5fa78d1edc34dbf3726f6286",
    "HUMAN_PICARD_04_REMAINING_FREEZE.json": "6e6b670149d872e576bd9bf903e8edade59398a11a9b189ab08fb491daa9659d",
    "HUMAN_PICARD_04_REMAINING_ENTRY_MAP.json": "dee811023dc79d3a6c9fa8ea2690e29b4a08231dab99a9f674a7f94c47febef3",
    "HUMAN_PICARD_02_SOURCE_RECEIPTS.json": "f5e3c7970417f8041cbee8157ca4b9fedabd3613d21ba148aaec6c6013270088",
    "HUMAN_PICARD_SOURCE_AUTHOR_ADDENDUM_01.json": "8e68b0e4081d5a69449d900529161b7feee42a66466cdf516b224c54d2214847",
}
SUFFIXES = [
    "ENTRY_MAP.json", "SOURCE_RECEIPTS.json", "AI_EXPOSURE.json",
    "SEARCH_RECORDS.json", "BINDING_CORRECTION.json",
    "SCOPE_COMPARISON.md", "ENTRY_MAP.tsv", "VALIDATION.json", "FREEZE.json",
]


def now():
    return datetime.now(timezone.utc).isoformat()


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    return json.loads(path.read_text())


def rel(path):
    return str(path.relative_to(ROOT))


def bind(path):
    return {"path": rel(path), "sha256": sha(path), "bytes": path.stat().st_size}


def span(path, first, last):
    lines = path.read_bytes().splitlines(keepends=True)
    assert 1 <= first <= last <= len(lines), (str(path), first, last, len(lines))
    return {
        "source_path": rel(path), "line_start": first, "line_end": last,
        "sha256": hashlib.sha256(b"".join(lines[first-1:last])).hexdigest(),
        "whole_file_sha256": sha(path),
        "byte_rule": "UTF-8 splitlines(keepends=True), one-based inclusive bounds",
    }


def check_span(value):
    assert span(ROOT / value["source_path"], value["line_start"], value["line_end"]) == value


def check_binding(value):
    path = ROOT / value["path"]
    assert sha(path) == value["sha256"], value["path"]
    if "bytes" in value:
        assert path.stat().st_size == value["bytes"], value["path"]


def write_new(path, value):
    payload = value if isinstance(value, bytes) else (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()
    fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o444)
    with os.fdopen(fd, "wb") as handle:
        handle.write(payload)
    return bind(path)


def load_data():
    spec = importlib.util.spec_from_file_location("igusa_human_data_05", DATA)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def captures():
    found, logs, failures = {}, [], []
    for number in (22, 23, 24):
        path = WORK / f"PRIMARY_FETCH_{number:02d}.json"
        logs.append(bind(path))
        for value in read(path):
            if value.get("sha256"):
                check_binding(value)
                found[value["key"]] = value
            else:
                failures.append({"receipt_path": rel(path), **value})
    return found, logs, failures


def source_cards(data, capture_map, moment):
    prior = read(RECORDS / "HUMAN_PICARD_02_SOURCE_RECEIPTS.json")
    cards = []
    for source in data.SOURCES:
        if "capture" in source:
            acquisition = copy.deepcopy(capture_map[source["capture"]])
            path = ROOT / acquisition["path"]
        else:
            path = ROOT / source["reuse_path"]
            if "reuse_sha256" in source:
                assert sha(path) == source["reuse_sha256"], source["key"]
            acquisition = {
                **bind(path), "url": source["url"],
                "status": "Existing exact capture reused; no new acquisition clock invented",
            }
            if source["key"] == "Chai2008_05":
                indexed = read(path)
                acquisition["indexed_capture_at_utc"] = indexed["captured_at_utc"]
                acquisition["capture_kind"] = indexed["kind"]
        files = [bind(path)]
        for extra in source.get("extra_capture_keys", []):
            files.append(bind(ROOT / capture_map[extra]["path"]))
        image_files = [bind(WORK / "primary" / name) for name in source.get("images", [])]
        held = [span(ROOT / path, first, last) for path, first, last in source.get("held_spans", [])]
        card = {
            "source_key": source["key"], "full_source": source["title"],
            "human_source": True, "component_access_tier": "a",
            "primary_url": acquisition.get("url", source.get("url")),
            "local_files": files, "viewed_image_bindings": image_files,
            "held_source_read_bindings": held,
            "exact_locator": source["locator"],
            "actual_text_read_pdf_pages": source["pages"],
            "actual_visual_read_pdf_pages": source["visual_pages"],
            "printed_proof_boundary": source["proof"],
            "access_and_scope_boundary": source["boundary"],
            "capture": acquisition, "actual_reader": WHO,
            "reading_confirmed_as_of_utc": moment,
            "fresh_read_in_05": source.get("fresh_read", True),
            "clock_boundary": "Real confirmation clock only. Acquisition clocks and earlier reading clocks remain separate; no per-page start/end clock is fabricated.",
            "recursive_all_references_read": False,
            "new_mathematical_verdict": False,
            "human_expert_review": "none recorded",
        }
        for key in ("credits", "dependencies", "capture_kind"):
            if key in source:
                card[key] = source[key]
        if "reuse_receipt" in source:
            card["earlier_reading_receipt"] = bind(RECORDS / source["reuse_receipt"])
            original_key = {
                "Katz1981_05": "Katz1981",
                "LaurentSchroer_05": "LaurentSchroer",
                "Stacks_04DZ_05": "Stacks_04DZ",
            }[source["key"]]
            original = next(item for item in prior["sources"] if item["source_key"] == original_key)
            card["earlier_reading_source_key"] = original_key
            card["earlier_confirmed_reading_at_utc"] = original["reading_confirmed_as_of_utc"]
            card["earlier_capture_receipt"] = original["capture"]
        for item in files + image_files:
            check_binding(item)
        for item in held:
            check_span(item)
        cards.append(card)
    assert len(cards) == len({c["source_key"] for c in cards}) == 13
    return cards


def check_entry(entry, cached, sources):
    key = entry["row_id"]
    source = cached[key]
    assert source["statement_sha256"] == entry["raw_text_sha256"]
    assert source["whole_file_sha256"] == entry["whole_file_sha256"] == EXPECTED_PAPER_HASH
    assert source["label"] == entry["statement_label"]
    lines = PAPER.read_text().splitlines()
    raw = "\n".join(lines[source["line_start"]-1:source["line_end"]]).strip()
    assert raw == source["raw_statement"]
    assert hashlib.sha256(raw.encode()).hexdigest() == entry["raw_text_sha256"]
    for proof in entry["proof_bindings"]:
        check_span(proof)
    for dependency in entry["local_dependency_proof_bindings"]:
        for proof in dependency["proof_bindings"]:
            check_span(proof)
    assert entry["whole_entry_tier_proposed"] in ("a", "d")
    assert entry["human_source_keys"] and all(key in sources for key in entry["human_source_keys"])
    assert not re.search(r"\\\\[A-Za-z()]", entry["checked_scope_latex"])
    assert entry["mathematical_status"] == "review unfinished; no verdict"
    assert not entry["root_approval"] and not entry["independent_reconstruction"] and not entry["printed"]
    assert not entry["crosswalk_propagated_to_E_or_AG"]


def build_search(moment, acquisition_logs, failures, inventory):
    historical_receipt = VOLUME / "records/paper07_primary_source_receipts.json"
    return {
        "packet": PREFIX, "recorded_at_utc": moment, "actual_reader": WHO,
        "search_key": "igusa-human-provenance-05",
        "scope": "Seventeen exact paper07 occurrences only; no general novelty search conclusion",
        "prescribed_order_followed": [
            {
                "stage": 1, "scope": "Input credits and exact local histories",
                "read": "The entire paper07, its bibliography, all seventeen statements and local proofs, complete REFEREE_07.md, matching CROSSWALK/LITERATURE/OUR_EARLIER_WORK rows, and the historical primary-source receipt were read.",
                "binding": bind(RECORDS / (PREFIX + "_HISTORICAL_BINDINGS.json")),
                "historical_primary_receipt": bind(historical_receipt),
                "boundary": "Inherited source-read claims and referee conclusions do not become current readings or verdicts.",
            },
            {
                "stage": 2, "scope": "Attached books and held French-school sources",
                "read": "Relevant FGA236 and errata text and SGA7 VIII passages were read, followed by the original scans at the recorded bounds.",
                "searched": "Available input trees and source filenames were searched for GIT, Igusa, Picard, Jensen, Katz, Chai, Partsch, relevant formal/abelian material and the cited archive.",
                "boundary": "An original GIT Proposition 6.15 body and cote57 scan311 were not found in the active capture set. Their historical locators and hashes remain preserved.",
            },
            {
                "stage": 3, "scope": "Held human library and existing current-run source captures",
                "read": "Partsch and Fong–Maccan–Modin held texts at the stated bounds; reused exact Katz, Laurent–Schröer and Stacks captures, with fresh rereadings where separately recorded.",
                "searched": "The library, latex_sources, field, Stacks materials and AG_LITERATURE entries were consulted at the relevant named references. No LIBRARY_INDEX file was present; the stratified/literature directory was absent in the active B input.",
                "boundary": "AI-authored source bodies and historical AI reports were not treated as human sources. Uncertain crosswalk links remain relations.",
            },
            {
                "stage": 4, "scope": "Open primary online sources",
                "read": "Original Numdam FGA scan; official Jensen journal scan; Cambridge Partsch PDF; arXiv Fong–Maccan–Modin PDF; original indexed Chai text; Moonen's posted duality chapter and official bibliographic paragraph; Stacks tags listed in the source cards.",
                "access_failures": failures,
                "boundary": "Jensen's obsolete endpoint failed before the official current journal endpoint succeeded. Chai's binary endpoint failed; only the complete indexed primary text was available. Chai–Oort's attempted binary endpoint failed and its current body was not read. No access restriction was bypassed.",
            },
        ],
        "acquisition_receipt_bindings": acquisition_logs,
        "excluded_evidence": [
            "AI-written search hits and AI paper mirrors were not used as human provenance.",
            "Unopened search snippets, publisher metadata alone and historical proof-read receipts were not counted as newly read original proofs.",
            "Third-party unauthorized book mirrors were not used to replace the unavailable GIT original.",
        ],
        "uninspected_imports": [
            {"source": "Mumford–Fogarty–Kirwan, Geometric invariant theory, third enlarged edition (1994), Proposition 6.15, printed 124–126.",
             "state": "Historical exact receipt retained; current original body not read."},
            {"source": "Mumford, Abelian varieties, Lemma 1(ii), printed 223, imported by Jensen Lemma 2.11.",
             "state": "Exact import identified in the human proof; original passage not read."},
            {"source": "Grothendieck archive, cote57 scan311/manuscript folio310.",
             "state": "Historical locator and ambiguity record retained; original scan not newly read."},
            {"source": "Chai–Oort, Life and work of Alexander Grothendieck (2017), Section 3.9(iv), printed 35.",
             "state": "Historical credit retained; direct attempted current acquisition failed."},
            {"source": "Original complete proof of exact duality for arbitrary-base exact sequences of abelian schemes.",
             "state": "Relative extension-sheaf statement and field duality read; complete arbitrary-base proof chain not closed."},
            {"source": "All recursive SGA3 Cartier-duality/torus, Picard representability, norm, formal inverse-function, hull, ampleness and degree-constancy imports.",
             "state": "Not all recursively opened; no closure claim."},
        ],
        "tier_c_proposals": 0, "universal_absence_claim": False,
        "current_mathematical_verdicts": 0,
        "original_statement_count": len(inventory["entries"]),
    }


def exposure(moment):
    referee = VOLUME / "REFEREE_07.md"
    receipts = VOLUME / "records/paper07_primary_source_receipts.json"
    lines = PAPER.read_text().splitlines()
    return {
        "packet": PREFIX, "recorded_at_utc": moment, "actual_reader": WHO,
        "kind": "Source-aware exposure to supplied AI statements/proofs and inherited checking records",
        "target": bind(PAPER),
        "whole_target_read_binding": span(PAPER, 1, len(lines)),
        "bibliography": bind(PAPER.with_name("VOL_III_C_PICARD_papers_07_bibliography.tex")),
        "credit_spans": [span(PAPER, 37, 42), span(PAPER, 1138, 1168)],
        "raw_header_credit_lines": lines[36:42],
        "raw_closing_credit_lines": lines[1137:1168],
        "historical_referee": bind(referee),
        "whole_referee_read_binding": span(referee, 1, len(referee.read_text().splitlines())),
        "historical_primary_source_receipts": bind(receipts),
        "current_target_reader": WHO,
        "reading_mode": "Source-aware comparison after complete exposure to the supplied proof text; no statement-only reconstruction",
        "historical_conclusions_adopted_as_current_verdicts": False,
        "inherited_events": {
            "binding": bind(RECORDS / (PREFIX + "_HISTORICAL_BINDINGS.json")),
            "count": 17,
            "payload_boundary": "Exact existing event payloads, authors, dates, effort information and the additional referee document remain in the immutable inventory history. No inherited event is rerun or upgraded here.",
        },
        "external_human_source_AI_disclosure": {
            "source_key": "FMM2026_05", "exact_locator": "Original PDF page5",
            "disclosure": "The human authors disclose ChatGPT and Claude assistance for proofreading and reference identification and retain responsibility for the statements and proofs.",
            "boundary": "The disclosure is not erased, and no AI-authored proof is inferred from it.",
        },
        "independent_reconstruction": False,
        "full_main_independent_accepted": False,
        "new_check_event_registered": False,
        "current_mathematical_verdict": False,
        "human_expert_review": "none recorded",
        "clock_boundary": "This is the real confirmation time of the assembled exposure record, not a fabricated earlier time for individual page readings.",
    }


def make_markdown(packet, sources, correction, search):
    lines = [
        "# Human Picard 05 — famille formelle et abélienne d'Igusa",
        "",
        "Ce dossier propose des placements de provenance humaine pour les 17 occurrences exactes de paper07. Il ne les approuve pas et ne donne aucun verdict mathématique. Les textes 01–04, les approbations existantes et les registres centraux restent inchangés.",
        "",
        f"Confirmation réelle des lectures et de l'assemblage : {packet['recorded_at_utc']}. Lecteur : {WHO}.",
        "",
        "## Résultat proposé et périmètre",
        "",
        "Une occurrence relève du niveau (a), les multiples canoniques de relèvements chez Katz. Seize relèvent du niveau (d), avec composants humains identifiés et étapes de raccord propres au texte fourni. Aucune occurrence n'est proposée en (b) ou (c). Une proposition (d) ne certifie ni le raccord ni la fermeture de toutes ses dépendances.",
        "",
        "Les 17 identités sont distinctes des 42 occurrences des dossiers précédents. Leur réunion couvre 59 occurrences et 58 groupes de provenance parmi les 349 énoncés canoniques du volume. Les 290 autres occurrences restent hors de cette comparaison. Cette réunion descriptive ne réapprouve aucune ancienne ligne.",
        "",
        r"Le cadre commun est \(k\) algébriquement clos de caractéristique \(2\), \(W=W(k)\), \(E_0\) elliptique, \(F_0\) elliptique ordinaire et \(P\in F_0[2](k)\) non nul. Le quotient initial est \(X_0=(E_0\times F_0)/\langle(-1,t_P)\rangle\). Les bases artiniennes, les schémas arbitraires et le trait entier \(W(k)\) sont distingués dans chaque fiche.",
        "",
        "## Corrections et limites communes",
        "",
        r"Le lien de preuve de l'exemple \((\mathbf Z/2)_R\to\mu_{2,R}\) est corrigé par un enregistrement additif : son argument est dans son propre environnement, lignes884–902, et non dans la preuve du théorème sur le trait, lignes910–1026. L'inventaire initial et ses empreintes sont conservés.",
        "",
        "Jensen est Sven Toft Jensen, comme l'indique le titre original. Son article comporte déjà une formulation relative, Remarque2.14. La comparaison conserve la base localement noethérienne, la condition sur les fonctions structurales, l'existence du Picard relatif et la condition cohomologique imprimées. Il serait inexact de résumer sa portée au seul cas sur un corps.",
        "",
        r"La platitude de \(\operatorname{Pic}^{\tau}\), l'existence d'un sous-schéma abélien relatif et le relèvement de la fibration d'Albanese sont des assertions distinctes. De même, la rigidité des homomorphismes de groupes divisibles complets ne se transforme pas ici en rigidité d'un groupe fini de torsion.",
        "",
        "Le niveau (a) suit la règle du prompt : un énoncé humain exact et accessible suffit pour la provenance. Une annonce, une esquisse et une preuve imprimée complète sont indiquées séparément. Les annonces de FGA, les assertions de Chai et de Partsch et leurs dépendances ne reçoivent aucun verdict mathématique dans ce dossier.",
        "",
        "Les dépendances non relues comprennent notamment GIT Proposition6.15 dans l'original, la page223 de Mumford importée par Jensen, le scan311 de cote57, le texte actuel de Chai–Oort2017, et la preuve originale complète de la dualité exacte relative sur une base arbitraire. Les sources ouvertes et les imports non ouverts sont détaillés ci-dessous et dans SOURCE_RECEIPTS.",
        "",
        "## Tableau des occurrences",
        "",
        "| Étiquette exacte | Niveau proposé | Sources humaines principales |",
        "|---|---|---|",
    ]
    for entry in packet["entries"]:
        lines.append("| " + entry["statement_label"] + " | (" + entry["whole_entry_tier_proposed"] + ") | " + ", ".join(entry["human_source_keys"]) + " |")
    for entry in packet["entries"]:
        lines += [
            "", "## " + entry["statement_label"], "",
            "**Identité :** " + entry["row_id"], "",
            "**Énoncé brut :** " + entry["raw_text_sha256"], "",
            "**Portée comparée.** " + entry["checked_scope_latex"], "",
            "**Proposition (" + entry["whole_entry_tier_proposed"] + ").** " + entry["whole_statement_reason"], "",
            "| Partie | Composant humain lu | Raccord ou limite |",
            "|---|---|---|",
        ]
        for component in entry["scope_comparison_matrix"]:
            lines.append("| " + " | ".join(component[key].replace("|", r"\|") for key in ("part", "human_component", "current_joining_step_or_limit")) + " |")
        lines += ["", "**Limites de lecture et de décision.**", ""]
        lines += ["- " + value for value in entry["remaining_limitations"]]
        lines += ["", "Statut mathématique : review unfinished; no verdict. Aucun crédit indépendant ni énoncé imprimé."]
    lines += ["", "## Cartes des sources humaines", ""]
    for source in sources:
        lines += [
            "### " + source["source_key"], "",
            source["full_source"], "",
            "[Source primaire](" + source["primary_url"] + "). " + source["exact_locator"], "",
            "**Lecture effective.** " + source["printed_proof_boundary"], "",
            "**Portée et imports.** " + source["access_and_scope_boundary"], "",
        ]
        if source.get("credits"):
            lines += [source["credits"], ""]
        if source.get("dependencies"):
            lines += [source["dependencies"], ""]
        for item in source["local_files"]:
            lines += ["Capture : " + item["path"] + "; SHA-256 " + item["sha256"] + ".", ""]
    lines += [
        "## Validation administrative", "",
        "Les contrôles portent sur les 17 identités exactes, les empreintes des énoncés bruts et du fichier entier, les bornes des preuves et dépendances, les captures humaines, les images effectivement lues et les anciens dossiers liés. Ils ne sont pas des tests mathématiques.",
        "",
        "Les 17 événements historiques restent dans leur inventaire gelé. Les crédits d'IA du texte fourni sont conservés. L'assistance de ChatGPT et Claude déclarée par les auteurs humains de Fong–Maccan–Modin est également conservée. Les dates d'acquisition, de lectures antérieures et de confirmation présente sont séparées.",
        "",
        "Aucun registre central, verdict, approbation, chapitre, événement de preuve ou mouvement strict n'est créé. Les sources intégrales restent dans le répertoire de travail et ne sont pas recopiées dans ce dossier.",
        "",
    ]
    return "\n".join(lines).encode()


def build():
    for suffix in SUFFIXES:
        assert not (RECORDS / (PREFIX + "_" + suffix)).exists(), "Frozen output already exists"
    parent_bindings = []
    for name, expected in BASE.items():
        path = RECORDS / name
        assert sha(path) == expected, name
        parent_bindings.append(bind(path))
    assert sha(PAPER) == EXPECTED_PAPER_HASH
    data = load_data()
    moment = now()
    inventory = read(RECORDS / (PREFIX + "_SCOPE_INVENTORY.json"))
    history = read(RECORDS / (PREFIX + "_HISTORICAL_BINDINGS.json"))
    previous = read(RECORDS / "HUMAN_PICARD_04_REMAINING_ENTRY_MAP.json")
    assert len(history["check_events"]) == 17
    assert len(previous["entries"]) == 42
    capture_map, capture_logs, failures = captures()
    sources = source_cards(data, capture_map, moment)
    source_map = {source["source_key"]: source for source in sources}
    cached = {}
    with CACHE.open() as handle:
        for line in handle:
            item = json.loads(line)
            if item.get("whole_file_sha256") == EXPECTED_PAPER_HASH:
                for row_id in item["row_ids"]:
                    cached[row_id] = item
    assert len(cached) == 17
    entries = copy.deepcopy(inventory["entries"])
    by_label = {entry["statement_label"]: entry for entry in entries}
    corrected = by_label["example-seven-etale-connected"]
    original_proofs = copy.deepcopy(corrected["proof_bindings"])
    replacement_proofs = [span(PAPER, 884, 902)]
    assert [(value["line_start"], value["line_end"]) for value in original_proofs] == [(910, 1026)]
    corrected["inherited_inventory_proof_bindings"] = original_proofs
    corrected["proof_bindings"] = replacement_proofs
    correction = {
        "packet": PREFIX, "recorded_at_utc": moment, "reader": WHO,
        "kind": "Additive operative binding correction; frozen inventory preserved",
        "row_id": corrected["row_id"],
        "inherited_inventory": bind(RECORDS / (PREFIX + "_SCOPE_INVENTORY.json")),
        "old_binding": original_proofs,
        "operative_binding": replacement_proofs,
        "reason": "The example contains its own argument. The inventory's nearest-following-proof fallback incorrectly selected the next trait proof.",
        "statement_raw_sha256_unchanged": corrected["raw_text_sha256"],
        "whole_file_sha256_unchanged": corrected["whole_file_sha256"],
        "source_bytes_changed": False, "old_inventory_bytes_changed": False,
        "mathematical_status_changed": False,
    }
    for case in data.CASES:
        entry = by_label[case["label"]]
        entry.update({
            "whole_entry_tier_proposed": case["tier"],
            "placement_state": "proposal for root review; not accepted by this packet",
            "checked_scope_latex": case["scope"],
            "human_source_keys": case["keys"],
            "whole_statement_reason": case["reason"],
            "scope_comparison_matrix": [
                dict(zip(("part","human_component","current_joining_step_or_limit"), value))
                for value in case["matrix"]
            ],
            "remaining_limitations": case["limits"],
            "local_dependency_row_ids": [by_label[label]["row_id"] for label in case["local_dependencies"]],
            "local_dependency_proof_bindings": [
                {"row_id": by_label[label]["row_id"], "proof_bindings": copy.deepcopy(by_label[label]["proof_bindings"])}
                for label in case["local_dependencies"]
            ],
            "human_source_locators": [
                {"source_key": key, "full_source": source_map[key]["full_source"],
                 "exact_locator": source_map[key]["exact_locator"],
                 "local_files": source_map[key]["local_files"]}
                for key in case["keys"]
            ],
            "reading_confirmed_as_of_utc": moment,
            "search_record_key": "igusa-human-provenance-05",
            "all_imported_proofs_read": False,
            "independent_credits_added": 0,
            "new_mathematical_verdict": False,
            "full_main_independent_accepted": False,
            "current_proof_verdict": "not adjudicated by this provenance packet",
        })
    prior_ids = {entry["row_id"] for entry in previous["entries"]}
    new_ids = {entry["row_id"] for entry in entries}
    assert len(new_ids) == 17 and not prior_ids.intersection(new_ids)
    assert set(by_label) == {case["label"] for case in data.CASES}
    for entry in entries:
        check_entry(entry, cached, source_map)
    counts = collections.Counter(entry["whole_entry_tier_proposed"] for entry in entries)
    assert counts == {"a": 1, "d": 16}
    groups = [
        {"group_id": "PICARD05:" + entry["statement_label"], "row_ids": [entry["row_id"]],
         "whole_entry_tier_proposed": entry["whole_entry_tier_proposed"],
         "grouping_basis": "One exact occurrence in this packet; no inferred relation or source-text identity merge"}
        for entry in entries
    ]
    stats = {
        "new_exact_occurrences": 17, "new_provenance_groups": 17,
        "proposed_tier_a_occurrences": 1, "proposed_tier_b_occurrences": 0,
        "proposed_tier_c_occurrences": 0, "proposed_tier_d_occurrences": 16,
        "pending_within_selected_17": 0, "new_human_source_cards": len(sources),
        "historical_events_retained_by_binding": 17,
        "prior_selected_occurrences_01_to_04": 42,
        "combined_selected_occurrences": 59, "combined_provenance_groups": 58,
        "combined_proposed_tier_a_occurrences": 7, "combined_proposed_tier_d_occurrences": 52,
        "combined_proposed_tier_a_groups": 6, "combined_proposed_tier_d_groups": 52,
        "canonical_volume_statements": 349,
        "volume_statements_outside_combined_selection": 290,
        "accepted_by_this_packet": 0, "new_mathematical_verdicts": 0,
        "independent_credits_added": 0, "new_check_events": 0, "printed_statements": 0,
    }
    packet = {
        "packet": PREFIX, "recorded_at_utc": moment, "reader": WHO,
        "kind": "New immutable human-provenance proposal for the coherent formal/abelian Igusa family",
        "application_boundary": "Only these seventeen exact PAPER occurrences. No old proposal is replaced, no approval is made and no E/AG relation is propagated.",
        "inherited_immutable_inputs": parent_bindings,
        "inventory": bind(RECORDS / (PREFIX + "_SCOPE_INVENTORY.json")),
        "history": bind(RECORDS / (PREFIX + "_HISTORICAL_BINDINGS.json")),
        "entries": entries, "groups": groups, "counts": stats,
        "new_whole_entry_proposal_row_ids": [entry["row_id"] for entry in entries],
        "standing_convention_binding": inventory["standing_convention_binding"],
        "source_receipts_file": rel(RECORDS / (PREFIX + "_SOURCE_RECEIPTS.json")),
        "ai_exposure_file": rel(RECORDS / (PREFIX + "_AI_EXPOSURE.json")),
        "search_records_file": rel(RECORDS / (PREFIX + "_SEARCH_RECORDS.json")),
        "binding_correction_file": rel(RECORDS / (PREFIX + "_BINDING_CORRECTION.json")),
        "global_reading_and_decision_limits": data.GLOBAL_LIMITS,
        "human_statement_access_rule": "Exact visible human statements qualify for tier(a) by access, independently of whether the source gives an announcement, sketch or complete proof. Proof availability is separately recorded.",
        "root_approval": False, "whole_volume_human_phase_complete": False,
        "all_selected_target_statements_and_local_proofs_read": True,
        "all_imported_proofs_read": False, "all_key_primary_dependencies_read": False,
        "central_status_mutations": 0, "independent_credits_added": 0,
        "new_mathematical_verdicts": 0, "strict_movement": False,
        "printed_statements": [], "mathematical_status": "review unfinished; no verdict",
    }
    search = build_search(moment, capture_logs, failures, inventory)
    source_packet = {
        "packet": PREFIX, "recorded_at_utc": moment, "reader": WHO,
        "sources": sources, "source_count": len(sources),
        "source_body_policy": "Only locators, capture hashes and reading metadata are delivered. Full originals, OCR and images remain in work.",
        "capture_receipt_bindings": capture_logs,
        "raw_source_copies_in_deliverable": 0,
        "new_mathematical_verdicts": 0,
    }
    exposed = exposure(moment)
    markdown = make_markdown(packet, sources, correction, search)
    buffer = io.StringIO()
    writer = csv.writer(buffer, delimiter="\t", lineterminator="\n")
    writer.writerow(["row_id", "case_key", "tier_proposed", "raw_statement_sha256", "whole_file_sha256", "source_keys", "placement_state", "mathematical_status", "printed"])
    for entry in entries:
        writer.writerow([entry["row_id"], entry["case_key"], entry["whole_entry_tier_proposed"],
                         entry["raw_text_sha256"], entry["whole_file_sha256"],
                         ";".join(entry["human_source_keys"]), entry["placement_state"],
                         entry["mathematical_status"], "false"])
    source_files = {
        value["path"]: value
        for source in sources
        for value in source["local_files"] + source["viewed_image_bindings"]
    }
    validation = {
        "packet": PREFIX, "validated_at_utc": now(), "validator": WHO,
        "scope": "Administrative consistency only; no mathematical test or proof check",
        "checks": {
            "all_seventeen_exact_cache_identities_and_raw_statement_hashes": True,
            "whole_paper_hash_unchanged": True,
            "all_statement_and_proof_bounds_verified": True,
            "one_additive_proof_binding_correction": True,
            "old_inventory_and_history_hashes_unchanged": True,
            "all_prior_bound_packets_unchanged": True,
            "no_overlap_with_previous_42_occurrences": True,
            "all_human_source_keys_resolve": True,
            "all_original_capture_and_viewed_image_hashes_verified": True,
            "all_held_source_span_hashes_verified": True,
            "correct_single_latex_delimiters_in_new_scopes": True,
            "historical_seventeen_events_preserved_by_binding": True,
            "no_central_status_mutation": True,
            "no_root_approval_or_independent_credit": True,
        },
        "counts": stats, "unique_source_and_viewed_image_files": len(source_files),
        "target_local_proof_bindings": sum(len(entry["proof_bindings"]) for entry in entries),
        "all_recursive_dependencies_read": False,
        "mathematical_verdict": "review unfinished; no verdict",
    }
    objects = [
        ("ENTRY_MAP.json", packet), ("SOURCE_RECEIPTS.json", source_packet),
        ("AI_EXPOSURE.json", exposed), ("SEARCH_RECORDS.json", search),
        ("BINDING_CORRECTION.json", correction), ("SCOPE_COMPARISON.md", markdown),
        ("ENTRY_MAP.tsv", buffer.getvalue().encode()), ("VALIDATION.json", validation),
    ]
    outputs = [write_new(RECORDS / (PREFIX + "_" + suffix), value) for suffix, value in objects]
    for name, expected in BASE.items():
        assert sha(RECORDS / name) == expected
    code_bindings = [bind(Path(__file__)), bind(DATA)]
    freeze = {
        "packet": PREFIX, "frozen_at_utc": now(), "reader": WHO,
        "kind": "Immutable proposal freeze, not approval",
        "outputs": outputs, "code": code_bindings,
        "immutable_parent_bindings": parent_bindings,
        "counts": stats,
        "scope": "Seventeen exact Igusa provenance proposals; no central changes",
        "verification_command": "python SERIES_BOOK_I/TOME_I_B/code/picard_igusa_human_05.py --verify-frozen",
        "root_approval": False, "new_mathematical_verdicts": 0,
        "new_independent_credits": 0, "strict_movement": False,
    }
    frozen = write_new(RECORDS / (PREFIX + "_FREEZE.json"), freeze)
    os.chmod(Path(__file__), 0o444)
    os.chmod(DATA, 0o444)
    print(json.dumps({"freeze": frozen, "counts": stats, "outputs": outputs, "code": code_bindings}, ensure_ascii=False, indent=2))


def verify_frozen():
    freeze_path = RECORDS / (PREFIX + "_FREEZE.json")
    freeze = read(freeze_path)
    for item in freeze["outputs"] + freeze["code"] + freeze["immutable_parent_bindings"]:
        check_binding(item)
    for name, expected in BASE.items():
        assert sha(RECORDS / name) == expected, name
    packet = read(RECORDS / (PREFIX + "_ENTRY_MAP.json"))
    sources = read(RECORDS / (PREFIX + "_SOURCE_RECEIPTS.json"))["sources"]
    source_map = {source["source_key"]: source for source in sources}
    source_paths = set()
    for source in sources:
        for value in source["local_files"] + source["viewed_image_bindings"]:
            check_binding(value)
            source_paths.add(value["path"])
        for value in source["held_source_read_bindings"]:
            check_span(value)
    for value in read(RECORDS / (PREFIX + "_SOURCE_RECEIPTS.json"))["capture_receipt_bindings"]:
        check_binding(value)
    cached = {}
    with CACHE.open() as handle:
        for line in handle:
            item = json.loads(line)
            if item.get("whole_file_sha256") == EXPECTED_PAPER_HASH:
                for row_id in item["row_ids"]:
                    cached[row_id] = item
    for entry in packet["entries"]:
        check_entry(entry, cached, source_map)
    assert collections.Counter(entry["whole_entry_tier_proposed"] for entry in packet["entries"]) == {"a":1,"d":16}
    correction = read(RECORDS / (PREFIX + "_BINDING_CORRECTION.json"))
    for value in correction["old_binding"] + correction["operative_binding"]:
        check_span(value)
    exposed = read(RECORDS / (PREFIX + "_AI_EXPOSURE.json"))
    for value in [exposed["target"], exposed["bibliography"], exposed["historical_referee"], exposed["historical_primary_source_receipts"], exposed["inherited_events"]["binding"]]:
        check_binding(value)
    for value in exposed["credit_spans"] + [exposed["whole_target_read_binding"], exposed["whole_referee_read_binding"]]:
        check_span(value)
    assert packet["counts"] == freeze["counts"]
    print(json.dumps({
        "verified_at_utc": now(), "freeze": bind(freeze_path),
        "result": "all frozen outputs, code, parents, exact statements, proof spans and source files match",
        "counts": packet["counts"], "unique_source_and_viewed_image_files": len(source_paths),
        "new_mathematical_verdicts": 0, "independent_credits_added": 0,
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--verify-frozen", action="store_true")
    args = parser.parse_args()
    if args.verify_frozen:
        verify_frozen()
    else:
        build()
