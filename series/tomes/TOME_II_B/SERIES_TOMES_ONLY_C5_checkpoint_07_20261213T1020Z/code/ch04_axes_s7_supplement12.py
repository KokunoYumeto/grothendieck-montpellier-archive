#!/usr/bin/env python3
"""Supplement S7 occurrence coverage; never change a frozen packet or master."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
T = ROOT / "TOME_II_B"
OUT = T / "records/derivations/CH04_S7_SUPPLEMENTAL_OCCURRENCES12_2026-12-06.json"
PAIRS = {
    "IDX-07420": ("IDX-05251", "80c74466dfe196d17037ed407d1fa6a2f1d002c7906fe017e8b17241ea6d07a2",
                   ["prop:ch04-axes-coherent-full-orthogonal", "prop:ch04-axes-moment-full-orthogonal", "prop:ch04-axes-blowup-vanishing"]),
    "IDX-07422": ("IDX-05265", "d1a6cdb2a1a8bcd6a83def0237b4ae4ff91665e390b1590e73ad6eb6bdf26967",
                   ["prop:ch04-axes-positive-diagrams", "rem:ch04-axes-cm-trace-model"]),
    "IDX-07423": ("IDX-05258", "1345cbba954c388eb61cff5f921d9629e78e41e70a8af858876d0407b4e2224a",
                   ["lem:ch04-axes-maximal-torus-open", "prop:ch04-axes-density-and-spectrum"]),
}
ALIASES = {"thm:axistransfer": "thm-axes-transfer", "lem:frobeniustorus": "lem-axes-torus"}
BROAD = re.compile(r"(?i)lefschetz|standard.conject|primitive.pair|primitive.form|hodge.standard|numerical.*homological|homological.*numerical|kuenneth|k[uü]nneth.project")


def sha(b):
    return hashlib.sha256(b).hexdigest()


def norm(s):
    s = re.sub(r"\\label\{[^}]*\}", "", s)
    for a, b in ALIASES.items():
        s = s.replace("\\ref{" + a + "}", "\\ref{" + b + "}")
    return re.sub(r"\s+", "", s)


def table(p):
    return list(csv.DictReader(p.open(), delimiter="\t"))


def main():
    assert not OUT.exists(), "Preserve the previous supplement."
    invpath = T / "INVENTORY.tsv"
    raw = invpath.read_bytes()
    inv = {r["row_id"]: r for r in csv.DictReader(raw.decode().splitlines(), delimiter="\t")}
    # csv splitlines is not sufficient for multiline fields: use the actual reader.
    inv = {r["row_id"]: r for r in table(invpath)}
    pools = ["records/CH04_STATEMENT_INTAKE_2026-12-05/MASTER_CORE_OCCURRENCES.tsv",
             "records/CH04_SCOPE_ADJUDICATION_STAGE1_2026-12-05/MASTER_BOUNDARY_OCCURRENCES.tsv",
             "records/CH04_SCOPE_ADJUDICATION_STAGE1_2026-12-05/STRUCTURAL_OCCURRENCES.tsv"]
    pool_records = {p: table(T / p) for p in pools}
    locs = {r["row_id"]: r for r in table(T / "records/INVENTORY_LOCATORS.tsv")}
    oldpacket = T / "records/derivations/CH04_S7_INTEGRATION11_2026-12-06/OCCURRENCE_CONCORDANCE.tsv"
    oldrows = table(oldpacket)
    result = []
    for rid, (counterpart, pin, dest) in PAIRS.items():
        row, other = inv[rid], inv[counterpart]
        assert sha(row["statement"].encode()) == pin
        assert norm(row["statement"]) == norm(other["statement"])
        absent = {p: not any(rid in json.dumps(r, ensure_ascii=False) for r in rr)
                  for p, rr in pool_records.items()}
        assert all(absent.values())
        assert not any(r["occurrence_id"] == rid for r in oldrows)
        assert not BROAD.search(" ".join(row[k] for k in ["source_id", "statement", "place"]))
        checks = json.loads(row["checks"])
        assert len(checks["inherited_events"]) == 2
        result.append({"row_id": rid, "original_current_inventory_row": row,
                       "original_statement_sha256": pin,
                       "status_sha256": sha(row["status"].encode()),
                       "checks_sha256": sha(row["checks"].encode()),
                       "inherited_events": checks["inherited_events"],
                       "locator": locs.get(rid, {}),
                       "counterpart": counterpart,
                       "counterpart_statement_sha256": sha(other["statement"].encode()),
                       "normalized_statement_sha256": sha(norm(row["statement"]).encode()),
                       "exact_normalized_statement_matches_in_complete_inventory":
                           [x for x, q in inv.items() if norm(q["statement"]) == norm(row["statement"])],
                       "destinations": dest, "coverage": "complete retained statement, with the established S7 setup and notation translation",
                       "absent_from_prior_pools": absent,
                       "admission": "none; root owns the master placement"})
    # Negative control: merely retaining the same source alias does not hide a
    # substantive change to the statement. The rank threshold must still match.
    p = inv["IDX-07420"]["statement"]
    changed = p.replace("\\dim W>8", "\\dim W>6")
    assert changed != p and norm(changed) != norm(p)
    receipt = {
        "utc": datetime.now(timezone.utc).isoformat(),
        "identity": "GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed. TOME_II_B; same-model work; no human verification.",
        "phase": "Source/statement occurrence-coverage repair, not another proof or mathematical correction.",
        "trigger": "Root identified and fully read the three complete original occurrences omitted from integration11's positive concordance.",
        "inventory_snapshot": {"path": str(invpath), "sha256": sha(raw), "rows": len(inv)},
        "earlier_packet_unchanged": {"path": str(oldpacket), "sha256": sha(oldpacket.read_bytes())},
        "omission_cause": "The original intake selected explicit Chapter4 placements, exact source-ID/transfer joins, or a broad keyword expression. These three unplaced E:VOL_III_A_MOTIVES_papers lemma aliases were not in the exact selected-ID/join set and their source_id/statement/place text has no broad-pattern hit. Their HODGE_MEETS_OUR_AG counterparts did match the place tag hodge-standard-char-p. The later 775/840 pools inherited that omission, and integration11 did not independently search the complete current INVENTORY for these exact aliases. This is a coverage gap, not an absence of an inherited statement or a mathematical defect.",
        "selector_source": {"path": "records/CH04_STATEMENT_INTAKE_2026-12-05/extract_statements.py", "opened_lines": "32;68-107;145-197", "sha256": sha((T / "records/CH04_STATEMENT_INTAKE_2026-12-05/extract_statements.py").read_bytes())},
        "normalization": {"remove": "label declarations and whitespace only", "reference_aliases": ALIASES,
                          "not_done": "No generic erasure of reference targets and no fuzzy mathematical matching."},
        "rows": result,
        "notation": "The inherited residual W corresponds to production E=V(r), not production's forced W. On even tensor powers the raw and signed residual forms have the same tensor sign. The old ambient H1 tensor square is the image of the normalized-H1 torus used in production, as recorded in integration11.",
        "controls": [{"test": "all three exact normalized statements equal their separately retained counterparts", "passed": True},
                     {"test": "changed residual-rank threshold does not match despite same source alias", "passed": True},
                     {"test": "all six inherited events retained", "passed": True}],
        "exposure": "All three complete current INVENTORY statements and inherited checks read. The earlier selection code and exact pool membership were checked. No new project proof or primary source opened for this supplement.",
        "shared_or_frozen_files_modified": False,
        "program_sha256": sha(Path(__file__).read_bytes()),
    }
    OUT.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"file": str(OUT), "utc": receipt["utc"], "sha256": sha(OUT.read_bytes()), "rows": list(PAIRS)}, indent=2))


if __name__ == "__main__":
    main()
