"""Build statement-packet provenance, not mathematical verification status."""
from pathlib import Path
import csv
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "deliverables"
SOURCE = ROOT / "source"
B = "draft/HEXAGON_SERIES_II_MOTIVES_2_checkpoint_26_20261205T1021Z/work/book"
PD = B + "/03_divided_power_algebra.tex"
TR = B + "/01_infinitesimal_transport.tex"
DIAGNOSTICS = B + "/unit3/audit_a/DIAGNOSTICS_INDEPENDENT_A.md"
PACKET = OUT / "records/BLIND_STATEMENTS_CHAPTER_01.md"


def rows(path):
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


ledger_packets = {
    "PD:TORSION_FREE": "DP-1",
    "PD:FREE": "DP-3",
    "PD:POLYNOMIAL_LAWS": "DP-4",
    "PD:BASE_CHANGE": "DP-3",
    "PD:MODULE_QUOTIENT": "DP-3",
    "PD:QUOTIENT_CRITERION": "DP-5",
    "PD:ENVELOPE": "DP-5",
    "PD:P_OPERATION": "DP-6",
    "PD:DIGIT": "DP-7",
    "PD:VALUATION": "DP-8",
    "PD:CONVERGENCE": "DP-8",
    "HUA:PD:TRUNCATED": "DP-10",
    "HUA:PD:UNIVERSAL": "DP-11",
    "HUA:PD:NORMAL_FORM": "DP-12",
    "HUA:PD:ANNIHILATOR": "DP-12",
    "HUA:PD:LENGTH": "DP-12",
    "HUA:PD:QUOTIENT": "DP-12",
    "PD:NILPOTENCE_BOUND": "DP-14",
    "PD:EXP_LOG": "DP-15",
    "PD:WEAK_LOG": "DP-16",
    "KKM:ABELIAN": "DP-17",
    "KKM:BECK_MODULES": "DP-18",
    "KKM:DERIVATION": "DP-19",
    "KKM:DIFFERENTIALS": "DP-20",
    "KKM:FREE_DIFFERENTIALS": "DP-20",
    "KKM:ONE_VARIABLE": "DP-21",
    "PD:RESTRICTED_DIFFERENTIALS": "DP-21",
    "CLF2025:PD_GLUING": "DP-5",
    "CLF2026:FORMAL_SCOPE": "DOC-1",
    "CLASSICAL:GROTH_CRYSTALS:APPENDIX": "TR-3",
    "CLASSICAL:GROTH_CRYSTALS:4.1": "CI-5",
    "CLASSICAL:OGUS1975:4.7:n1": "CI-6",
}

# Locators include the statements' surrounding definitions when needed.
# No source proof text, source key-step field, or audit proof is copied.
body = [
    ("DP-1", PD, "25-52", "subsec:pd-axioms"),
    ("DP-2", PD, "54-70", "ex:pd-square-zero"),
    ("DP-3", PD, "78-116;281-298;840-851", "eq:free-pd-adjunction"),
    ("DP-4", PD, "136-189", "eq:roby-polynomial-laws;ex:gamma-two-torsion"),
    ("DP-5", PD, "191-218;746-754;819-825", "subsec:free-pd-polynomial-laws;subsec:pd-formalization-status"),
    ("DP-6", PD, "220-265", "eq:pd-p-operation;eq:pd-p-operation-reconstruction"),
    ("DP-7", PD, "118-134;267-280", "ex:free-pd-variable;eq:pd-digit-formula"),
    ("DP-8", PD, "301-351", "eq:legendre-factorial;eq:pd-valuations;eq:pd-ramification-boundaries"),
    ("DP-9", PD, "324-335", "subsec:pd-prime-operation"),
    ("DP-10", PD, "353-390", "eq:pd-truncated-free-algebra"),
    ("DP-11", PD, "392-420", "subsec:pd-finite-coefficients"),
    ("DP-12", PD, "423-448;493-545", "eq:pd-coefficient-normal-form;eq:pd-coefficient-length;ex:pd-binary-coefficients"),
    ("DP-13", DIAGNOSTICS, "13-17", ""),
    ("DP-14", PD, "547-575", "subsec:pd-nilpotence-exponential"),
    ("DP-15", PD, "577-597", "eq:pd-exp-log"),
    ("DP-16", PD, "599-623", "subsec:pd-nilpotence-exponential"),
    ("DP-17", PD, "652-685", "eq:beck-pd-module-relations"),
    ("DP-18", PD, "644-707", "eq:beck-pd-module-relations;eq:beck-semidirect-pd"),
    ("DP-19", PD, "709-722", "eq:beck-pd-derivation"),
    ("DP-20", PD, "724-738", "thm:beck-pd-differentials"),
    ("DP-21", PD, "778-814", "ex:pd-free-differentials;eq:pd-differentials-triangular"),
    ("DP-22", DIAGNOSTICS, "23-29", ""),
    ("DOC-1", PD, "816-862", "subsec:pd-formalization-status"),
    ("TR-1", TR, "23-93", "eq:principal-parts-universal;ex:principal-parts-line"),
    ("TR-2", TR, "102-157", "eq:stratification-cocycle;eq:stratified-leibniz;eq:stratified-iterativity"),
    ("TR-3", TR, "159-188", "thm:connection-stratification-Q"),
    ("TR-4", TR, "190-226", "ex:zero-connection-higher-stratification;ex:connection-not-stratified"),
    ("TR-5", TR, "228-271", "eq:prolonged-order-shift"),
    ("TR-6", TR, "273-344", "sec:infinitesimal-transport"),
    ("CI-1", TR, "346-421", "eq:formalization-total;eq:stratified-formalization-ss;eq:single-row-stratified"),
    ("CI-2", TR, "422-500", "eq:formal-power-series-de-rham;ex:formal-integration-denominators"),
    ("CI-3", TR, "501-532", "eq:general-stratified-de-rham-map"),
    ("CI-4", TR, "534-564", "sec:infinitesimal-transport"),
    ("CI-5", TR, "580-610", "thm:infinitesimal-de-rham-Q"),
    ("CI-6", TR, "612-673", "eq:ogus-elliptic-inf"),
    ("DP-9", DIAGNOSTICS, "5-7", ""),
    ("DP-7", DIAGNOSTICS, "9-11", ""),
    ("DP-19", DIAGNOSTICS, "19-21", ""),
]

inventory = rows(OUT / "INVENTORY.tsv")
inventory_by_id = {r["source_id"]: r for r in inventory}
ledger_map = {
    r["source_location"]: r
    for r in rows(OUT / "records/INVENTORY_DRAFT_RESULT_MAP.tsv")
}
out_rows = []


def add(packet_id, **kwargs):
    out_rows.append({
        "packet_id": packet_id,
        "chapter_key": "02" if packet_id.startswith("CI-") else "01",
        "scope": "provisional Chapter 2 handoff" if packet_id.startswith("CI-")
                 else "documentary source-version record" if packet_id == "DOC-1"
                 else "Chapter 1 core",
        "routing_status": "provisional",
        "current_run_status": "Statement extracted; current reproof and source verification pending",
        **kwargs,
    })


seen = set()
ledger_counts = {}
for unit in ["unit3", "unit1"]:
    path = B + f"/{unit}/RESULTS_CITED.tsv"
    source_rows = rows(SOURCE / path)
    ledger_counts[unit] = len(source_rows)
    for line, row in enumerate(source_rows, 2):
        rid = row["id"]
        seen.add(rid)
        loc = f"{path}:{line}"
        identity = ledger_map[loc]
        statement_hash = hashlib.sha256(row["statement"].encode()).hexdigest()
        assert statement_hash == identity["statement_sha256"], loc
        add(
            ledger_packets[rid], source_kind="cited-result ledger statement",
            source_result_id=rid,
            inventory_source_id=identity["inventory_source_id"],
            inventory_row_id=identity["inventory_row_id"],
            source_location=loc,
            source_labels=row["section"],
            source_statement_sha256=statement_hash,
            relation="Exact physical ledger statement version; no semantic merger or status upgrade",
            inherited_check_locations=f"{B}/{unit}/CHECK_EVENTS.tsv;{B}/{unit}/audit_a/"
        )
assert seen == set(ledger_packets), (seen ^ set(ledger_packets))

for packet_id, source_path, lines, labels in body:
    source_text = (SOURCE / source_path).read_text()
    source_labels = set(re.findall(r"\\label\{([^}]+)\}", source_text))
    if source_path.endswith(".tex"):
        assert set(labels.split(";")) <= source_labels, (packet_id, labels)
    for interval in lines.split(";"):
        start, stop = map(int, interval.split("-"))
        assert 1 <= start <= stop <= len(source_text.splitlines()), (packet_id, interval)
    matched = [r for r in inventory if r["source_location"].startswith(source_path + ":")
               and r["source_labels"] in labels.split(";")]
    add(
        packet_id, source_kind="source body or diagnostic",
        source_result_id="",
        inventory_source_id=";".join(r["source_id"] for r in matched),
        inventory_row_id=";".join(r["row_id"] for r in matched),
        source_location=f"{source_path}:{lines}", source_labels=labels,
        source_statement_sha256="",
        relation="Statement and definition locator; blank inventory ID means no exact existing body-row identity was found",
        inherited_check_locations=f"{B}/unit{'3' if packet_id.startswith('DP-') or packet_id == 'DOC-1' else '1'}/audit_a/",
    )

claim_packets = {
    "CL-SA15-005": "DP-11", "CL-SA15-006": "DP-10;DP-12",
    "CL-SA15-007": "DP-10;DP-12", "CL-SA15-008": "DP-12",
    "CL-SA15-009": "DP-12", "CL-SA15-010": "DP-10",
    "CL-SA15-011": "DP-12",
}
for suffix, packet_id in claim_packets.items():
    source_id = "E:DOSSIER_CRISTAUX_DESCENTES:" + suffix
    r = inventory_by_id[source_id]
    add(packet_id, source_kind="indexed finite-PD component",
        source_result_id=suffix, inventory_source_id=source_id,
        inventory_row_id=r["row_id"], source_location=r["source_location"],
        source_labels=r["source_labels"], source_statement_sha256="",
        relation="Specific component or specialization only; not identity with every statement in the packet theorem",
        inherited_check_locations="records/CARTIER_ROW_MAP.tsv:PD-FINITE; original indexed record",
    )

fields = ["packet_id", "chapter_key", "scope", "routing_status", "source_kind",
          "source_result_id", "inventory_source_id", "inventory_row_id",
          "source_location", "source_labels", "source_statement_sha256",
          "relation", "inherited_check_locations", "current_run_status"]
target = OUT / "records/CHAPTER_01_STATEMENT_MAP.tsv"
with target.open("w", newline="") as handle:
    writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t", lineterminator="\n")
    writer.writeheader()
    writer.writerows(out_rows)

packet_text = PACKET.read_text()
headers = re.findall(r"^### ((?:DP|TR|CI|DOC)-\d+)\.", packet_text, re.M)
assert len(headers) == len(set(headers)) == 35
assert set(headers) == {x[0] for x in body}
for row in out_rows:
    assert set(row["packet_id"].split(";")) <= set(headers)

record = {
    "kind": "statement-extraction provenance and coverage; not a mathematical test",
    "packet_path": str(PACKET.relative_to(OUT)),
    "packet_sha256": digest(PACKET),
    "map_sha256": digest(target),
    "statement_groups": len(headers),
    "core_chapter_1_groups": sum(h.startswith(("DP-", "TR-")) for h in headers),
    "chapter_2_handoff_groups": sum(h.startswith("CI-") for h in headers),
    "documentary_groups": 1,
    "ledger_statement_counts": ledger_counts,
    "all_32_ledger_statements_mapped": len(seen) == 32,
    "indexed_finite_pd_components_mapped": len(claim_packets),
    "map_rows": len(out_rows),
    "mathematical_correctness_verified_by_this_script": False,
    "source_publications_opened_by_this_script": False,
    "proof_or_key_step_fields_copied": False,
    "current_reproof_status": "pending",
    "current_chapter_draft_written": False,
    "source_identities": {
        p: digest(SOURCE / p) for p in [PD, TR, DIAGNOSTICS,
            B + "/unit3/RESULTS_CITED.tsv", B + "/unit1/RESULTS_CITED.tsv",
            B + "/unit3/CHECK_EVENTS.tsv", B + "/unit3/audit_a/CHECK_EVENTS.tsv",
            B + "/unit1/CHECK_EVENTS.tsv", B + "/unit1/audit_a/INDEPENDENT_CHECK_EVENTS_A.tsv"]
    },
}
check_path = OUT / "checks/chapter_01_statement_packet.json"
check_path.write_text(json.dumps(record, indent=2) + "\n")
print(json.dumps({k: record[k] for k in ["statement_groups", "ledger_statement_counts", "map_rows", "packet_sha256"]}))
