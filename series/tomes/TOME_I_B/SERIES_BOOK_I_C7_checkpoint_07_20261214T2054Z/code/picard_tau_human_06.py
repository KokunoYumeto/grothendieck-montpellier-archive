#!/usr/bin/env python3
"""Create/verify immutable Picard06 provenance metadata, never central statuses."""
from __future__ import annotations
import argparse
import collections
import copy
import csv
import datetime
import hashlib
import importlib.util
import io
import json
import os
from pathlib import Path
import re
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[3]
B = ROOT / "SERIES_BOOK_I/TOME_I_B"
RECORDS = B / "records"
DATA = Path(__file__).with_name("picard_tau_human_06_data.py")
VOLUME = ROOT / "inputs/TOME_I_B/volumes/VOL_III_C_PICARD"
PAPER = VOLUME / "papers/paper_09/VOL_III_C_PICARD_papers_09.tex"
BIB = PAPER.with_name("VOL_III_C_PICARD_papers_09_bibliography.tex")
CACHE = ROOT / "work/input_registration_cache_B/PAPER_STATEMENTS.jsonl"
WORK = ROOT / "work/tome_b_picard_provenance"
PREFIX = "HUMAN_PICARD_06_TAU"
NARROW = RECORDS / "HUMAN_PICARD_06_NARROW_IMPORTS.json"
NARROW_EXPECTED = "b78c2500d75f18ab573a19efd839b4f0dbd74c74aa8c7f3ac394f03aa3e9e064"
APPROVALS = {
    "APPROVED_HUMAN_PICARD_PLACEMENTS_01.json": "275d5f733df9a344f022d96f6fe0b91947540a060434f3dfb5d5596e504e07c1",
    "APPROVED_HUMAN_PICARD_PLACEMENTS_02.json": "57baaeaf7f810c1ff998d763b2eb20e9cc22d415fb58675f9032556d78a81570",
    "APPROVED_HUMAN_PICARD_PLACEMENTS_03.json": "faa2787df7de4505ed8e6575e4a62b3e205f4c7a0a41efc5af87da939e8be3fe",
}
SUFFIXES = [
    "SCOPE_INVENTORY.json", "HISTORICAL_BINDINGS.json", "ENTRY_MAP.json",
    "SOURCE_RECEIPTS.json", "SEARCH_RECORDS.json", "AI_EXPOSURE.json",
    "SCOPE_COMPARISON.md", "ENTRY_MAP.tsv", "VALIDATION.json", "FREEZE.json",
]

def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()

def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def rel(path):
    return str(Path(path).resolve().relative_to(ROOT))

def read(path):
    return json.loads(Path(path).read_text())

def bind(path):
    path = Path(path)
    return {"path": rel(path), "sha256": sha(path), "bytes": path.stat().st_size}

def check_binding(value):
    path = ROOT / value["path"]
    assert path.is_file(), value
    assert sha(path) == value["sha256"], value
    if "bytes" in value:
        assert path.stat().st_size == value["bytes"], value

def span(path, start, end=None):
    path = Path(path)
    lines = path.read_bytes().splitlines(keepends=True)
    if end is None:
        end = len(lines)
    assert 1 <= start <= end <= len(lines), (path, start, end, len(lines))
    return {
        "source_path": rel(path), "line_start": start, "line_end": end,
        "sha256": hashlib.sha256(b"".join(lines[start-1:end])).hexdigest(),
        "whole_file_sha256": sha(path),
        "byte_rule": "UTF-8 splitlines(keepends=True), one-based inclusive bounds",
    }

def check_span(value):
    path = ROOT / value.get("source_path", value.get("path", ""))
    actual = span(path, value["line_start"], value["line_end"])
    assert actual["sha256"] == value["sha256"], value
    assert actual["whole_file_sha256"] == value["whole_file_sha256"], value

def write_new(path, obj):
    data = obj if isinstance(obj, bytes) else (json.dumps(obj, ensure_ascii=False, indent=2) + "\n").encode()
    fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o444)
    with os.fdopen(fd, "wb") as handle:
        handle.write(data)
    return bind(path)

def load_data():
    spec = importlib.util.spec_from_file_location("picard_tau_data", DATA)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    assert module.PREFIX == PREFIX
    assert len(module.CASES) == len(module.PROOFS) == 21
    return module

def tsv(path):
    with path.open(newline="") as handle:
        reader = csv.DictReader(handle, delimiter="\t")
        previous = reader.line_num
        output = []
        for row in reader:
            start = previous + 1
            if start == 1:
                start = 2
            finish = reader.line_num
            output.append((dict(row), span(path, start, finish)))
            previous = finish
    return output

def cache():
    result = {}
    with CACHE.open() as handle:
        for line in handle:
            value = json.loads(line)
            for identity in value["row_ids"]:
                assert identity not in result
                result[identity] = value
    return result

def prior_inputs():
    """Bound immutable prior artifacts only; never snapshot mutable census state."""
    paths = set()
    for digit in range(1,6):
        paths.update(RECORDS.glob(f"HUMAN_PICARD_{digit:02}_*"))
    paths.update(RECORDS.glob("PICARD_ROOT_PROVENANCE_REVIEW_0[1-3].md"))
    for name, expected in APPROVALS.items():
        path = RECORDS / name
        assert sha(path) == expected, name
        paths.add(path)
    paths.update([
        NARROW,
        RECORDS / "HUMAN_PICARD_06_NARROW_IMPORTS.md",
        RECORDS / "HUMAN_PICARD_06_NARROW_IMPORTS_FREEZE.json",
        B / "code/picard06_narrow_imports.py",
    ])
    assert sha(NARROW) == NARROW_EXPECTED
    return [bind(path) for path in sorted(paths) if path.is_file()]

def approved_ids():
    ids = []
    tiers = []
    for name in APPROVALS:
        obj = read(RECORDS / name)
        assert obj["root_approval"] is True
        for entry in obj["human_placements"]:
            ids.append(entry["eid"])
            tiers.append(entry["human_tier"])
    assert len(ids) == len(set(ids)) == 59
    assert collections.Counter(tiers) == {"a":7, "d":52}
    return set(ids)

def capture_receipts():
    logs = [WORK / f"PRIMARY_FETCH_{i:02}.json" for i in [25,26,27]]
    by_path = {}
    for path in logs:
        for value in read(path):
            if value.get("path") and value.get("status", "").startswith("captured"):
                check_binding(value)
                by_path[value["path"]] = value
    return by_path, [bind(path) for path in logs]

def image_path(source, page):
    key = source["source_key"]
    if key == "SGA6XIII_06":
        return WORK / f"locator_ocr/SGA6_pdf{page:03}.png"
    prefix = {
        "FGA236_06": "FGA236", "FGAErratum_06": "FGA236Erratum_06",
        "SGA3VIB_06": "SGA3_VIB2024_06",
    }.get(key, Path(source["file_paths"][0]).stem)
    return WORK / f"visual06/{prefix}_pdf{page:03}.png"

def source_cards(data, moment):
    capture_map, logs = capture_receipts()
    cards = []
    for item in data.SOURCES:
        s = copy.deepcopy(item)
        s["local_files"] = [bind(ROOT/path) for path in s.pop("file_paths")]
        s["viewed_image_bindings"] = [
            bind(image_path(item, page)) for page in s["actual_visual_read_pdf_pages"]
        ]
        s["held_source_read_bindings"] = [span(ROOT/path, start, end) for path,start,end in s.pop("held_spans")]
        s["human_source"] = True
        s["component_access_tier"] = "a at the stated human scope; whole-entry proposal remains separate"
        s["actual_reader"] = data.WHO
        s["reading_confirmed_as_of_utc"] = moment
        s["fresh_read_in_06"] = s["source_key"] != "Jensen1978_06"
        s["clock_boundary"] = "Real current confirmation only; individual page start/end times are not fabricated."
        s["capture_records"] = [
            copy.deepcopy(capture_map[x["path"]]) if x["path"] in capture_map else
            {"path":x["path"],"sha256":x["sha256"],"status":"Existing exact capture reused; no invented acquisition clock"}
            for x in s["local_files"]
        ]
        earlier = s.pop("earlier_reading")
        if earlier:
            receipt = RECORDS / earlier[0]
            original = next(x for x in read(receipt)["sources"] if x["source_key"] == earlier[1])
            s["earlier_reading_receipt"] = bind(receipt)
            s["earlier_reading_source_key"] = earlier[1]
            s["earlier_confirmed_reading_at_utc"] = original.get("reading_confirmed_as_of_utc", read(receipt).get("recorded_at_utc"))
            s["earlier_actual_reader"] = original.get("actual_reader", read(receipt).get("reader"))
        s["recursive_all_references_read"] = False
        s["new_mathematical_verdict"] = False
        s["human_expert_review"] = "none recorded"
        cards.append(s)
    narrow = read(NARROW)
    assert len(narrow["sources"]) == 9
    parent_readback = {
        "EGAII427_06N": "Original image PDF72 read in full; the locally noetherian connected hypothesis and announcement form were checked.",
        "EGAIII465_06N": "Original images PDF138–139 read; complete printed corollary4.6.2–5 route, only the ending of4.6.1.",
        "Stacks0B9S_06N": "Whole primary statement and complete printed proof freshly opened.",
        "Stacks0BDH_06N": "Whole primary Section36.31 freshly opened and read, including the complete proofs of1–4; the present import is3.",
        "Stacks0A1G_06N": "Same capture content as the main reader's own complete Section36.30 reading; no second independent event.",
        "Stacks01XS_06N": "Delegated reading bound retained; parent read the complete note and card, not this whole primary section anew.",
        "Stacks0BXJ_06N": "Delegated reading bound retained; parent read the complete note and card, not this primary proof anew.",
        "BodnarchukDrozd2003_06N": "Original PDF1 and3 read as text; original images PDF2,6,8 read. Parent does not claim the delegated reader's whole11-page reading as its own.",
        "Stacks0D2G_06N": "Same capture as the main reader's own complete Section15.6 reading; no second independent event.",
    }
    for item in narrow["sources"]:
        key = item["source_key"]
        s = {
            "source_key": key,
            "full_source": item["human_authors"] + ". " + item["exact_locator"],
            "primary_url": item["primary_url"], "human_source":True,
            "component_access_tier": item["component_access"],
            "local_files": copy.deepcopy(item["files"]),
            "viewed_image_bindings": copy.deepcopy(item["viewed_images"]),
            "held_source_read_bindings": [],
            "exact_locator": item["exact_locator"],
            "actual_text_read_pdf_pages": "See exact delegated bound in the immutable narrow receipt",
            "actual_visual_read_pdf_pages": "See exact delegated image list",
            "printed_proof_boundary": item["printed_proof_availability"],
            "access_and_scope_boundary": item["scope_boundary_latex"],
            "dependencies": "The exact uninspected imports and search exposure are preserved in the narrow receipt.",
            "actual_reader": item["actual_reader"],
            "reading_confirmed_as_of_utc": item["reading_confirmed_as_of_utc"],
            "fresh_read_in_06": True,
            "delegated_reading_receipt": bind(NARROW),
            "delegated_read_scope": item["actual_read_scope"],
            "parent_review_reader": data.WHO,
            "parent_review_confirmed_at_utc": moment,
            "parent_review_scope": parent_readback[key],
            "recursive_all_references_read": False,
            "new_mathematical_verdict": False,
            "human_expert_review": "none recorded",
        }
        for b in s["local_files"] + s["viewed_image_bindings"]:
            check_binding(b)
        cards.append(s)
    for b in narrow["capture_logs"]:
        check_binding(b)
        logs.append(copy.deepcopy(b))
    for b in narrow["held_text_read_bindings"]:
        check_span(b)
    assert len(cards) == len({x["source_key"] for x in cards}) == 33
    return cards, logs

def build_history(data, moment, crosswalk_rows):
    labels = set(data.PROOFS)
    all_events = tsv(VOLUME / "CHECK_EVENTS.tsv")
    selected_ids = set()
    for row in crosswalk_rows:
        if row["paper_label"] in labels:
            selected_ids.update(re.findall(r"CE-[0-9a-f]+",row["check"]))
    events = [(row,b) for row,b in all_events if row["event_id"] in selected_ids]
    assert len(selected_ids) == len(events) == 21
    refs = [(row,b) for row,b in tsv(VOLUME/"LITERATURE.tsv") if row["paper"]=="paper_09"]
    earlier = [(row,b) for row,b in tsv(VOLUME/"OUR_EARLIER_WORK.tsv") if row["paper"]=="paper_09"]
    assert len(refs) == 20 and len(earlier) == 8
    reports = [VOLUME/"REFEREE_09.md", VOLUME/"records/paper09_AUTHOR_AUDIT.md"]
    return {
        "packet": PREFIX, "recorded_at_utc": moment, "reader": data.WHO,
        "classification": "Inherited evidence, preserved exactly; not current validation",
        "canonical_crosswalk_rows": crosswalk_rows,
        "crosswalk_boundary": "All31 paper09 relation rows retained; only21 exact PAPER identities proposed here. No E/AG propagation.",
        "earlier_work_rows": [x for x,b in earlier],
        "earlier_work_raw_row_bindings": [b for x,b in earlier],
        "check_events": [x for x,b in events],
        "check_event_raw_row_bindings": [b for x,b in events],
        "reference_rows": [x for x,b in refs],
        "reference_raw_row_bindings": [b for x,b in refs],
        "additional_check_documents": [
            {"file":bind(p),"whole_document_read_binding":span(p,1),
             "interpretation":"Historical AI proof-aware review/author audit, read in full; no current verdict adopted"}
            for p in reports
        ],
        "source_bindings":[bind(VOLUME/name) for name in ["CROSSWALK.tsv","OUR_EARLIER_WORK.tsv","CHECK_EVENTS.tsv","LITERATURE.tsv"]],
        "historical_report_reading": {
            "main_paper_and_bibliography":"Complete main1408lines and bibliography read.",
            "referee_and_author_audit":"Both complete documents read.",
            "reference_rows":"All20 author/title/full-reference/scope fields read; relation excerpts also occur in the completely read main paper. Long raw JSON printouts were truncated and are not claimed as complete fresh reads of every serialized field.",
            "independent_closedness_attempt":"Preserved as incomplete at the full nonprojective scope.",
            "finite_checks":"Inherited minor, group and Weierstrass checks remain finite checks, not proofs.",
            "Xie_author":"Historical mistaken hosting-author attribution and subsequent correction remain in the original audit; actual source is by Lingyao Xie.",
        },
        "current_credits_added":0, "new_mathematical_verdicts":0, "central_mutations":0,
    }

def make_inventory(data, moment, cached, crosswalk_rows, earlier):
    cross = {x["paper_label"]:x for x in crosswalk_rows}
    old = {x["label"]:x for x in earlier["entries"] if x["paper"]=="paper_09"}
    entries = []
    for label in data.PROOFS:
        row_id = "PAPER:"+data.EXPECTED_PAPER_HASH[:12]+":"+label
        source = cached[row_id]
        assert source["whole_file_sha256"] == data.EXPECTED_PAPER_HASH
        assert old[label]["statement_sha256"] == source["statement_sha256"]
        assert old[label]["exact_paper_row_ids"] == [row_id]
        entry = {
            "row_id":row_id, "case_key":label, "paper":"paper_09",
            "statement_label":label, "environment":source["environment"], "title":source["title"],
            "source_locators":[f"{rel(PAPER)}:{source['line_start']}-{source['line_end']}"],
            "raw_text_sha256":source["statement_sha256"],
            "whole_file_sha256":source["whole_file_sha256"],
            "raw_statement_byte_rule":"UTF-8 newline-joined one-based inclusive source lines, then strip; matches frozen cache exactly",
            "statement_binding":span(PAPER, source["line_start"], source["line_end"]),
            "byte_identical_source_paths":source["source_paths"],
            "proof_bindings":[span(PAPER,a,b) for a,b in data.PROOFS[label]],
            "proof_binding_policy":"Manually located complete own argument plus explicitly listed construction/convention spans; no nearest-proof fallback",
            "historical_crosswalk":copy.deepcopy(cross[label]),
            "crosswalk_propagated_to_E_or_AG":False,
            "whole_entry_tier_proposed":None, "placement_state":"prepared exact scope; proposal below",
            "mathematical_status":"review unfinished; no verdict",
            "root_approval":False,"independent_reconstruction":False,"printed":False,
        }
        entries.append(entry)
    excluded = [x["label"] for x in earlier["entries"] if x["paper"]=="paper_09" and x["label"] not in data.PROOFS]
    assert len(excluded) == 10
    return {
        "packet":PREFIX, "recorded_at_utc":moment, "reader":data.WHO,
        "kind":"Exact next coherent selection from the frozen whole-volume inventory",
        "entries":entries, "counts":{"selected":21,"canonical_volume":349,"prior_approved":59,"uncovered_before_packet":290,"excluded_paper09":10},
        "target_bindings":[bind(PAPER),bind(BIB),bind(CACHE)],
        "standing_convention_binding":span(PAPER,62,90),
        "whole_main_read_binding":span(PAPER,1,1408),
        "whole_bibliography_read_binding":span(BIB,1),
        "inherited_ai_credit_bindings":[span(PAPER,1375,1408)],
        "bounded_credit_window_note":"Frozen inventory01 recorded an end at1409; the file has1408lines. This packet binds the actual1375–1408 bytes without editing that inherited metadata or any source.",
        "current_reading":"All21 selected statements, listed own proofs and named local dependencies read source-aware. Main file complete; separate shearing include unread.",
        "excluded_exact_paper09_labels":excluded,
        "scope_boundaries":data.GLOBAL_LIMITS,
        "source_search_order":"Input credits and histories, held French-school sources and human library, then precise open primary sources",
        "prior_immutable_binding":bind(RECORDS/"HUMAN_PICARD_01_SCOPE_INVENTORY.json"),
        "root_approval":False,"central_status_mutations":0,"independent_credits_added":0,
        "new_mathematical_verdicts":0,"printed_statements":[],"whole_volume_human_phase_complete":False,
    }

def clean_math_strings(value):
    if isinstance(value,str):
        assert not re.search(r"\\\\[A-Za-z()]",value), ("doubled LaTeX",value)
        assert not any(ord(c)<32 for c in value), ("control character",value)
    elif isinstance(value,list):
        for item in value: clean_math_strings(item)
    elif isinstance(value,dict):
        for item in value.values(): clean_math_strings(item)

def check_entry(entry,cached,source_map):
    s=cached[entry["row_id"]]
    assert entry["raw_text_sha256"]==s["statement_sha256"]
    assert entry["whole_file_sha256"]==s["whole_file_sha256"]
    raw="\n".join(PAPER.read_text().splitlines()[s["line_start"]-1:s["line_end"]]).strip()
    assert raw==s["raw_statement"]
    assert hashlib.sha256(raw.encode()).hexdigest()==entry["raw_text_sha256"]
    check_span(entry["statement_binding"])
    for b in entry["proof_bindings"]:check_span(b)
    for d in entry.get("local_dependency_proof_bindings",[]):
        for b in d["proof_bindings"]:check_span(b)
    assert entry["whole_entry_tier_proposed"] in ("a","d")
    assert entry["human_source_keys"] and all(x in source_map for x in entry["human_source_keys"])
    clean_math_strings(entry["checked_scope_latex"])
    clean_math_strings(entry["scope_comparison_matrix"])
    clean_math_strings(entry["remaining_limitations"])
    assert entry["mathematical_status"]=="review unfinished; no verdict"
    assert not any(entry[x] for x in ["root_approval","independent_reconstruction","printed","crosswalk_propagated_to_E_or_AG"])

def search_record(data,moment,logs):
    return {
        "packet":PREFIX,"recorded_at_utc":moment,"actual_reader":data.WHO,
        "search_key":"picard-tau-human-provenance-06",
        "scope":"Twenty-one exact occurrences only; no general novelty or absence conclusion",
        "prescribed_order_followed":[
            {"stage":1,"scope":"Input statements, credits, check histories and bibliography",
             "read":"Complete paper09 main and bibliography; complete REFEREE_09 and author audit; selected statements/proofs; all31 crosswalk rows and8 earlier-work rows. All20 literature metadata/scope fields; serialized relation-field reading limits retained in history.",
             "boundary":"Inherited source-read and proof-check claims do not become current readings or verdicts."},
            {"stage":2,"scope":"Held French-school sources and books",
             "read":"FGA, SGA6 XIII, corrected SGA3 VI_B, EGA and cote57 at the explicit bounds, with original captures/images checked.",
             "boundary":"No complete-volume reading. Cancelled or uncertain handwritten hypotheses are not repaired by inference."},
            {"stage":3,"scope":"Held human library and current-run primary captures",
             "read":"Kleiman, Cotner–Zavyalov and Mukai held bodies at the stated bounds; prior Jensen receipt reused; named prior original captures reused.",
             "searched":"Available library, latex_sources, index/AG_LITERATURE and source filenames. No LIBRARY_INDEX file was found; no exhaustive absence claim."},
            {"stage":4,"scope":"Open original human primary sources",
             "read":"Original arXiv/Numdam/author-hosted PDFs and official Stacks tags listed in the source cards.",
             "boundary":"Only actual opened sources are mathematical provenance. Search snippets and bibliographic metadata do not establish proof access."},
        ],
        "recorded_queries":[
            'site.stacks.math.columbia.edu "fibre products of rings" "invertible"',
            'site.stacks.math.columbia.edu "054F"',
            'site.stacks.math.columbia.edu "Picard" "torsor" "characters"',
            'site:stacks.math.columbia.edu "fibre products of rings" "projective"',
            'site:stacks.math.columbia.edu "cohomology" "Künneth formula" "proper"',
            '"Picard group" "projective bundle"',
            '"cuspidal" "Picard" "additive"',
            '"Picard" "torsor" "character group" "noncommutative"',
            '"Mukai" "DUALITY BETWEEN" "1981" pdf, primary Cambridge domain',
            'site.stacks.math.columbia.edu "cohomology and base change" "finite complex"',
            '"projective bundle" "Picard" site:stacks.math.columbia.edu',
            '"4.2.7" "faisceau" "EGA" "projectif", primary Numdam domain',
        ],
        "query_clock_boundary":"Queries occurred before this real confirmation. No earlier per-query clock is reconstructed.",
        "acquisition_receipt_bindings":logs,
        "delegated_search_receipt":bind(NARROW),
        "search_snippet_exposure":[
            "Openmaths AI course snippets and Trough/AxiomMath/StacksFrontier drafts surfaced in broad searches; no such page was opened or used as human provenance.",
            "A translated Stacks mirror, an AI-integrated mirror and an unrelated TauCeti/GitHub hit surfaced; only official primary Stacks pages were used.",
            "Secondary Wikipedia, MathOverflow, blog and unauthorized book-mirror results were not used as substitutes for original proofs.",
            "An unrelated Stacks0A2H group-cohomology page was opened during locator searching; it is excluded from source cards because it supplies no selected import.",
        ],
        "access_failures":"New acquisition receipts25–27 contain no failed final capture. Earlier failures remain only in their original receipts; no current success is backdated.",
        "uninspected_imports":data.GLOBAL_LIMITS[-1],
        "tier_c_proposals":0,"universal_absence_claim":False,"new_mathematical_verdicts":0,
    }

def exposure(data,moment,history_binding):
    return {
        "packet":PREFIX,"recorded_at_utc":moment,"actual_reader":data.WHO,
        "kind":"Source-aware comparison after exposure to supplied AI statements, proofs and inherited reviews",
        "target":bind(PAPER),"whole_target_read_binding":span(PAPER,1,1408),
        "bibliography":bind(BIB),"whole_bibliography_read_binding":span(BIB,1),
        "credit_spans":[span(PAPER,1375,1408)],
        "raw_method_credit_lines":PAPER.read_text().splitlines()[1374:1408],
        "historical_check_documents":[bind(VOLUME/"REFEREE_09.md"),bind(VOLUME/"records/paper09_AUTHOR_AUDIT.md")],
        "inherited_events":{"count":21,"binding":history_binding,"payload_boundary":"Exact historical event fields, exposure, dates and effort claims retained; none rerun or upgraded."},
        "historical_incomplete_attempt_preserved":True,
        "historical_finite_checks_not_proofs":True,
        "historical_conclusions_adopted_as_current_verdicts":False,
        "delegated_source_reader_receipt":bind(NARROW),
        "delegate_independent_credit":False,
        "search_exposure_record":rel(RECORDS/(PREFIX+"_SEARCH_RECORDS.json")),
        "new_GCT_or_Igusa_statement_only_packets_opened":False,
        "other_domain_incidental_exposure":"The collaboration inventory displayed a completed GCT reader's short status/final summary while checking slot availability. No GCT proof packet or new Igusa statement-only file was opened or used for these Picard comparisons. No independence is claimed.",
        "current_target_reader":data.WHO,
        "independent_reconstruction":False,"full_main_independent_accepted":False,
        "new_check_event_registered":False,"current_mathematical_verdict":False,
        "human_expert_review":"none recorded",
        "clock_boundary":"This is the real confirmation time of the assembled exposure record; source acquisition and prior source-reader clocks are preserved separately.",
    }

def markdown(packet,sources):
    lines=[
        "# Human Picard 06 — variation du groupe de Picard numériquement trivial","",
        "Ce paquet propose la provenance humaine de 21 occurrences exactes de paper09. Il n'approuve aucun placement et ne décide aucun statut mathématique. Les gels01–05, les approbations existantes et les sources fournies sont conservés.","",
        "Confirmation réelle : "+packet["recorded_at_utc"]+". Lecteur : "+packet["reader"]+".","",
        "## Résultat proposé","",
        "Une occurrence est proposée au niveau (a), la détection numérique sous un recouvrement propre, dont l'énoncé exact et la preuve imprimée sont dans SGA6 XIII4.5 et Kleiman B.21. Vingt occurrences sont proposées au niveau (d), avec les composants humains et les raccords propres au texte fourni distingués ci-dessous. Aucun niveau (b) ou (c) n'est proposé.","",
        "Les 21 identités sont disjointes des 59 déjà approuvées. Leur réunion descriptive couvre 80 occurrences et 79 groupes parmi les349 occurrences canoniques du volume ;269 demeurent hors de cette réunion. Ces nombres ne constituent aucune approbation du présent paquet.","",
        "## Distinctions de portée qui commandent la comparaison","",
        r"La fermeture du lieu numériquement trivial d'un fibré \(L\) déjà défini sur \(X\) diffère du prolongement d'une classe donnée seulement sur la fibre générique. La fermeture de \(\operatorname{Pic}^{\tau}\) dans \(\operatorname{Pic}\) diffère aussi de sa propreté, de sa platitude et de l'ouverture de son morphisme structural.","",
        "Les annonces et exercices humains accessibles gardent leur niveau d'accès à portée exacte ; leur absence de preuve imprimée n'est pas un motif de classement(d). Une proposition(d) indique ici un assemblage réel de résultats nommés, et ne certifie pas les raccords.","",
        "Raynaud porte la priorité du procédé de groupe fini et de la non-platitude. Les équations de degré fixé et le calcul relatif sur tous les schémas tests sont distingués de ses assertions. Cotner–Zavyalov fournit l'énoncé schématique sur les intersections complètes, plus fort que le seul quotient de groupes de Picard de Česnavičius–Scholze.","",
        "Xie est Lingyao Xie. Son texte travaille principalement sur les complexes avec projectivité et stabilité ; il n'est pas cité comme preuve littérale du cas propre général ou du cas de caractéristique mixte. Les qualifications héritées et la correction d'auteur sont conservées.","",
        "La source de négativité effectivement prouvée chez Bhatt et al. exige un morphisme birationnel projectif entre schémas normaux excellents ; le passage projectif est visible dans le texte fourni. Les hypothèses et imports de Zheng sont séparés du raccord par moyennisation et normalisation.","",
        "Pour le double, les restrictions noethériennes de l'annonce EGA ne sont pas supprimées. La note étroite ajoute les résultats de cohomologie sur base arbitraire. Pour la cuspide, Bodnarchuk–Drozd donne l'assertion additive sans exclusion de caractéristique ; le prolongement au foncteur fppf et l'action sur le trait entier restent des étapes distinctes.","",
        "## Tableau des occurrences","",
        "| Étiquette exacte | Niveau proposé | Sources humaines |",
        "|---|---|---|",
    ]
    for e in packet["entries"]:
        lines.append("| "+e["statement_label"]+" | ("+e["whole_entry_tier_proposed"]+") | "+", ".join(e["human_source_keys"])+" |")
    for e in packet["entries"]:
        lines += ["","## "+e["statement_label"],"",
                  "**Identité :** "+e["row_id"],"",
                  "**Énoncé brut, SHA-256 :** "+e["raw_text_sha256"],"",
                  "**Portée exacte comparée.** "+e["checked_scope_latex"],"",
                  "**Proposition ("+e["whole_entry_tier_proposed"]+").** "+e["whole_statement_reason"],"",
                  "| Partie | Résultat humain lu | Raccord ou limite |",
                  "|---|---|---|"]
        for row in e["scope_comparison_matrix"]:
            lines.append("| "+" | ".join(row[k].replace("|",r"\|") for k in ["part","human_component","current_joining_step_or_limit"])+" |")
        lines+=["","**Limites explicites.**",""]+["- "+x for x in e["remaining_limitations"]]
        lines+=["","Statut mathématique : review unfinished; no verdict. Aucun crédit indépendant, aucune impression."]
    lines+=["","## Cartes des sources humaines",""]
    for s in sources:
        lines += ["### "+s["source_key"],"",s["full_source"],"",
                  "[Source primaire]("+s["primary_url"]+"). "+s["exact_locator"],"",
                  "**Lecture et forme de preuve.** "+s["printed_proof_boundary"],"",
                  "**Portée.** "+s["access_and_scope_boundary"],"",
                  "**Lecteur et confirmation.** "+s["actual_reader"]+" — "+str(s["reading_confirmed_as_of_utc"])+"."]
        if s.get("parent_review_scope"):
            lines+=["","**Relecture du coordinateur du paquet.** "+s["parent_review_scope"]]
        if s.get("dependencies"):lines+=["","**Imports.** "+s["dependencies"]]
        if s.get("credits"):lines+=["",s["credits"]]
        for b in s["local_files"]:
            lines+=["","Capture : "+b["path"]+" ; SHA-256 "+b["sha256"]+"."]
        lines+=[""]
    lines += [
        "## Validation et limites du dossier","",
        "Les validations sont administratives : identités du cache, empreintes brutes, bornes exactes des arguments, fichiers sources et images effectivement lues, liaisons historiques et absence de chevauchement avec les59 placements approuvés. Elles ne sont pas des tests mathématiques.","",
        "Les21 événements historiques restent liés à leurs payloads exacts. Les deux rapports historiques sont intégralement lus mais leurs conclusions ne sont pas adoptées comme verdicts présents. L'essai indépendant incomplet de fermeture reste incomplet ; les contrôles finis ne deviennent pas des preuves.","",
        "Le corps principal de paper09 et sa bibliographie sont lus intégralement. Les dix occurrences exclues comprennent les constructions de cisaillement, le bloc de tiré-en-arrière affine générique et les deux questions. Le fichier séparé de preuve des cisaillements n'est pas lu ici.","",
        "Le dossier conserve la borne héritée1375–1409 du premier inventaire comme histoire, et lie maintenant les octets réellement présents1375–1408 sans modifier l'ancien fichier. Les preuves sont repérées manuellement ; aucune preuve d'une assertion suivante n'est attribuée par défaut à une remarque.","",
        "Aucune recherche de nouveauté exhaustive, aucun registre central, aucune approbation, aucun chapitre, aucun événement de preuve et aucun mouvement strict. Les corps des sources, les scans et l'OCR demeurent dans le répertoire de travail.","",
    ]
    return "\n".join(lines).encode()

def build():
    for suffix in SUFFIXES:
        assert not (RECORDS/(PREFIX+"_"+suffix)).exists(), "Frozen output already exists"
    data=load_data()
    assert sha(PAPER)==data.EXPECTED_PAPER_HASH
    old=prior_inputs()
    prior=approved_ids()
    moment=now()
    cached=cache()
    earlier=read(RECORDS/"HUMAN_PICARD_01_SCOPE_INVENTORY.json")
    assert len(earlier["entries"])==349
    cw=[row for row,b in tsv(VOLUME/"CROSSWALK.tsv") if row["paper"]=="paper_09"]
    assert len(cw)==31
    history=build_history(data,moment,cw)
    inventory=make_inventory(data,moment,cached,cw,earlier)
    sources,logs=source_cards(data,moment)
    source_map={s["source_key"]:s for s in sources}
    entries=copy.deepcopy(inventory["entries"])
    by_label={e["statement_label"]:e for e in entries}
    for case in data.CASES:
        e=by_label[case["label"]]
        e.update({
            "whole_entry_tier_proposed":case["tier"],
            "placement_state":"proposal for root review; not accepted by this packet",
            "checked_scope_latex":case["scope"],
            "human_source_keys":case["keys"],
            "whole_statement_reason":case["reason"],
            "scope_comparison_matrix":[dict(zip(["part","human_component","current_joining_step_or_limit"],r)) for r in case["matrix"]],
            "remaining_limitations":case["limits"],
            "local_dependency_row_ids":[by_label[k]["row_id"] for k in case["local_dependencies"]],
            "local_dependency_proof_bindings":[{"row_id":by_label[k]["row_id"],"proof_bindings":copy.deepcopy(by_label[k]["proof_bindings"])} for k in case["local_dependencies"]],
            "human_source_locators":[
                {k:copy.deepcopy(source_map[x][k]) for k in ["source_key","full_source","exact_locator","local_files","actual_reader","reading_confirmed_as_of_utc"]}
                for x in case["keys"]],
            "reading_confirmed_as_of_utc":moment,
            "search_record_key":"picard-tau-human-provenance-06",
            "all_imported_proofs_read":False,"independent_credits_added":0,
            "new_mathematical_verdict":False,"full_main_independent_accepted":False,
            "current_proof_verdict":"not adjudicated by this provenance packet",
        })
        check_entry(e,cached,source_map)
    new_ids={e["row_id"] for e in entries}
    assert len(new_ids)==21 and not new_ids.intersection(prior)
    assert collections.Counter(e["whole_entry_tier_proposed"] for e in entries)=={"a":1,"d":20}
    for s in sources:
        clean_math_strings(s["access_and_scope_boundary"])
    stats={
        "new_exact_occurrences":21,"new_provenance_groups":21,
        "proposed_tier_a_occurrences":1,"proposed_tier_b_occurrences":0,
        "proposed_tier_c_occurrences":0,"proposed_tier_d_occurrences":20,
        "pending_within_selected_21":0,"new_source_cards":33,
        "main_reader_cards":24,"bounded_delegated_cards":9,
        "historical_events_retained_by_binding":21,
        "prior_approved_occurrences":59,"prior_approved_groups":58,
        "combined_selected_occurrences":80,"combined_provenance_groups":79,
        "combined_approved_or_proposed_tier_a_occurrences":8,
        "combined_approved_or_proposed_tier_d_occurrences":72,
        "combined_approved_or_proposed_tier_a_groups":7,
        "combined_approved_or_proposed_tier_d_groups":72,
        "canonical_volume_statements":349,
        "volume_statements_outside_combined_selection":269,
        "accepted_by_this_packet":0,"new_mathematical_verdicts":0,
        "independent_credits_added":0,"new_check_events":0,"printed_statements":0,
    }
    invbinding=write_new(RECORDS/(PREFIX+"_SCOPE_INVENTORY.json"),inventory)
    histbinding=write_new(RECORDS/(PREFIX+"_HISTORICAL_BINDINGS.json"),history)
    packet={
        "packet":PREFIX,"recorded_at_utc":moment,"reader":data.WHO,
        "kind":"New immutable human-provenance proposal for numerical Picard variation",
        "application_boundary":"Only21 exact PAPER occurrences; no prior proposal overwritten, no approval, no E/AG relation propagated",
        "inherited_immutable_inputs":old,"inventory":invbinding,"history":histbinding,
        "entries":entries,
        "groups":[{"group_id":"PICARD06:"+e["statement_label"],"row_ids":[e["row_id"]],"whole_entry_tier_proposed":e["whole_entry_tier_proposed"],
                   "grouping_basis":"One exact current occurrence; no relation-based identity merger"} for e in entries],
        "counts":stats,"new_whole_entry_proposal_row_ids":[e["row_id"] for e in entries],
        "standing_convention_binding":inventory["standing_convention_binding"],
        "source_receipts_file":rel(RECORDS/(PREFIX+"_SOURCE_RECEIPTS.json")),
        "ai_exposure_file":rel(RECORDS/(PREFIX+"_AI_EXPOSURE.json")),
        "search_records_file":rel(RECORDS/(PREFIX+"_SEARCH_RECORDS.json")),
        "narrow_imports_receipt":bind(NARROW),
        "global_reading_and_decision_limits":data.GLOBAL_LIMITS,
        "human_statement_access_rule":"An exact accessible human statement qualifies(a), regardless of announcement, exercise, sketch or full proof. Proof availability and scope are separate.",
        "root_approval":False,"whole_volume_human_phase_complete":False,
        "all_selected_target_statements_and_local_proofs_read":True,
        "all_imported_proofs_read":False,"all_key_primary_dependencies_read":False,
        "central_status_mutations":0,"independent_credits_added":0,
        "new_mathematical_verdicts":0,"strict_movement":False,"printed_statements":[],
        "mathematical_status":"review unfinished; no verdict",
    }
    source_packet={
        "packet":PREFIX,"recorded_at_utc":moment,"reader":data.WHO,
        "sources":sources,"source_count":33,"capture_receipt_bindings":logs,
        "delegated_receipt":bind(NARROW),
        "source_body_policy":"Only metadata, locators, hashes and reading bounds; original bodies, OCR and images stay in work.",
        "raw_source_copies_in_deliverable":0,"new_mathematical_verdicts":0,
    }
    search=search_record(data,moment,logs)
    exposed=exposure(data,moment,histbinding)
    buffer=io.StringIO()
    writer=csv.writer(buffer,delimiter="\t",lineterminator="\n")
    writer.writerow(["row_id","case_key","tier_proposed","raw_statement_sha256","whole_file_sha256","source_keys","placement_state","mathematical_status","printed"])
    for e in entries:
        writer.writerow([e["row_id"],e["case_key"],e["whole_entry_tier_proposed"],e["raw_text_sha256"],e["whole_file_sha256"],";".join(e["human_source_keys"]),e["placement_state"],e["mathematical_status"],"false"])
    source_paths={x["path"] for s in sources for x in s["local_files"]+s["viewed_image_bindings"]}
    validation={
        "packet":PREFIX,"validated_at_utc":now(),"validator":data.WHO,
        "scope":"Administrative consistency only; not mathematical tests",
        "checks":{
            "twenty_one_exact_cache_identities_and_raw_hashes":True,
            "whole_target_hash_and_manual_argument_bounds":True,
            "all_local_dependency_bindings":True,
            "no_overlap_with_fifty_nine_root_approved_occurrences":True,
            "all_prior_bound_artifacts_unchanged":True,
            "all_primary_capture_and_viewed_image_hashes":True,
            "all_held_reading_span_hashes":True,
            "delegated_clocks_and_exposure_preserved":True,
            "twenty_one_historical_payloads_preserved":True,
            "single_latex_delimiters_and_no_control_characters_in_new_scope_fields":True,
            "no_central_output_path_in_writer":True,
            "no_approval_verdict_independent_credit_or_printed_statement":True,
        },
        "counts":stats,"unique_source_and_viewed_image_files":len(source_paths),
        "target_local_argument_bindings":sum(len(e["proof_bindings"]) for e in entries),
        "all_recursive_dependencies_read":False,
        "mathematical_verdict":"review unfinished; no verdict",
    }
    outputs=[invbinding,histbinding]
    for suffix,obj in [
        ("ENTRY_MAP.json",packet),("SOURCE_RECEIPTS.json",source_packet),
        ("SEARCH_RECORDS.json",search),("AI_EXPOSURE.json",exposed),
        ("SCOPE_COMPARISON.md",markdown(packet,sources)),
        ("ENTRY_MAP.tsv",buffer.getvalue().encode()),("VALIDATION.json",validation),
    ]:
        outputs.append(write_new(RECORDS/(PREFIX+"_"+suffix),obj))
    for value in old:check_binding(value)
    freeze={
        "packet":PREFIX,"frozen_at_utc":now(),"reader":data.WHO,
        "kind":"Immutable human-provenance proposal, not approval",
        "outputs":outputs,"code":[bind(Path(__file__)),bind(DATA)],
        "immutable_parent_bindings":old,"counts":stats,
        "scope":"Twenty-one exact new Picard human-provenance proposals; no central changes",
        "verification_command":"python SERIES_BOOK_I/TOME_I_B/code/picard_tau_human_06.py --verify-frozen",
        "root_approval":False,"new_mathematical_verdicts":0,"new_independent_credits":0,"strict_movement":False,
    }
    frozen=write_new(RECORDS/(PREFIX+"_FREEZE.json"),freeze)
    os.chmod(Path(__file__),0o444);os.chmod(DATA,0o444)
    print(json.dumps({"freeze":frozen,"counts":stats,"outputs":outputs,"code":freeze["code"]},ensure_ascii=False,indent=2))

def verify():
    data=load_data()
    freeze=read(RECORDS/(PREFIX+"_FREEZE.json"))
    for b in freeze["outputs"]+freeze["code"]+freeze["immutable_parent_bindings"]:check_binding(b)
    assert sha(PAPER)==data.EXPECTED_PAPER_HASH
    prior=approved_ids()
    packet=read(RECORDS/(PREFIX+"_ENTRY_MAP.json"))
    source_packet=read(RECORDS/(PREFIX+"_SOURCE_RECEIPTS.json"))
    sources=source_packet["sources"]
    sm={s["source_key"]:s for s in sources}
    cached=cache()
    for e in packet["entries"]:check_entry(e,cached,sm)
    assert len(packet["entries"])==21 and not prior.intersection(e["row_id"] for e in packet["entries"])
    checked_sources=set()
    for s in sources:
        for b in s["local_files"]+s["viewed_image_bindings"]:
            check_binding(b);checked_sources.add(b["path"])
        for b in s["held_source_read_bindings"]:check_span(b)
        clean_math_strings(s["access_and_scope_boundary"])
    for b in source_packet["capture_receipt_bindings"]:check_binding(b)
    narrow=read(NARROW)
    for b in narrow["held_text_read_bindings"]:check_span(b)
    history=read(RECORDS/(PREFIX+"_HISTORICAL_BINDINGS.json"))
    assert len(history["check_events"])==21
    for key in ["earlier_work_raw_row_bindings","check_event_raw_row_bindings","reference_raw_row_bindings"]:
        for b in history[key]:check_span(b)
    for b in history["source_bindings"]:check_binding(b)
    for item in history["additional_check_documents"]:
        check_binding(item["file"]);check_span(item["whole_document_read_binding"])
    inventory=read(RECORDS/(PREFIX+"_SCOPE_INVENTORY.json"))
    for b in inventory["target_bindings"]:check_binding(b)
    for key in ["standing_convention_binding","whole_main_read_binding","whole_bibliography_read_binding"]:check_span(inventory[key])
    for b in inventory["inherited_ai_credit_bindings"]:check_span(b)
    assert collections.Counter(e["whole_entry_tier_proposed"] for e in packet["entries"])=={"a":1,"d":20}
    assert packet["counts"]==freeze["counts"]
    print(json.dumps({
        "verified_at_utc":now(),"result":"PASS administrative frozen-binding verification",
        "freeze":bind(RECORDS/(PREFIX+"_FREEZE.json")),"counts":packet["counts"],
        "unique_source_and_viewed_image_files_verified":len(checked_sources),
        "own_argument_spans_verified":sum(len(e["proof_bindings"]) for e in packet["entries"]),
        "mathematical_verdict":"review unfinished; no verdict",
        "new_independent_credits":0,"central_mutations":0,
    },ensure_ascii=False,indent=2))

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--verify-frozen",action="store_true")
    args=parser.parse_args()
    verify() if args.verify_frozen else build()
