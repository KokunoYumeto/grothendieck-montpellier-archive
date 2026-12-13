"""Record bounded source comparison after the already sealed fresh derivation."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, zipfile

A = Path(__file__).resolve().parents[1]
S = A.parent
W = S.parent
R = A / "records/C5_root/f61"
def sha(p):
    with Path(p).open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()

freeze = R / "ROOT_FRESH_FREEZE_01.json"
assert sha(freeze) == "cb277a5f025a1d38dbc9d55f6329424218f70430cb2d532c02bf5f8055d0e28b"
proof = R / "FULL_DERIVATION_01.tex"
assert sha(proof) == "317e313f41acc036a7cfcbeca076be981aba74d22c3f12a3c612a7ab55694b7e"
sources = [
    ("background/ag_inputs/F61/order9_root_first_20261204/FIRST_PROOF.md",
     "cd232be6e58e4d47597586458320eb6a5d01b762bb1a4cc8bbf76f8d34982ca9",
     "Complete 63-line text."),
    ("background/ag_inputs/F61/odd_restriction_20261204/degree7_candidate/08_ORDER_NINE_PROOF_AND_FULL_GT_APPLICATION.md",
     "4643039fdf1ef9454b7f803d90a32cef3c079fbe13388f62791135c302c62852",
     "Only lines 1–108: first-target statement and proof, sections 1–2. No full-group application body.")
]
entries = []
archive = W / "upload/TOME_III_A(4).zip"
with zipfile.ZipFile(archive) as z:
    for member, expected, scope in sources:
        data = z.read(member)
        assert hashlib.sha256(data).hexdigest() == expected
        entries.append(dict(archive=str(archive), member=member,
                            bytes=len(data), sha256=expected, actual_root_read=scope))
record = {
    "schema": "C5_A_F61_ROOT_SOURCE_COMPARISON_I_v1",
    "recorded_at_utc": datetime.now(timezone.utc).isoformat(),
    "who": "GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root",
    "chronology": "The root personally read the stated source scopes after the fresh freeze, during the preceding active context. This receipt is recorded now; it does not invent an exact earlier reading timestamp.",
    "fresh_freeze": {"path": str(freeze.relative_to(A)), "sha256": sha(freeze)},
    "root_derivation": {"path": str(proof.relative_to(A)), "sha256": sha(proof), "actual_complete_read_lines": 230},
    "inherited_source_reads": entries,
    "comparison": "The historical and current proofs use the same classical Schreier and relation-module method. The current R-basis uses breadth-first vertex-discovery order, whereas the producer orders the quotient vertices differently. The K-basis agrees. Coordinate changes and a second chain implementation do not establish a distinct conceptual proof method or a new theorem.",
    "historical_identity": "GPT-6 Astra (OpenAI), ChatGPT Pro mode, 4 December 2026. Preserve the explicitly stated Pro mode; a separate effort setting is not exposed.",
    "historical_independence_limit": "The historical FIRST_PROOF explicitly records prior linearization/Smith-factor method exposure. It is not recast as a strictly blind reconstruction.",
    "current_exposure": "The current root's actual statement and normalization/control exposure remains exactly as declared in ROOT_FRESH_FREEZE_01.json. No historical target-I proof or code was opened before that freeze.",
    "target_I": "Complete at the cited human interfaces and accepted by the separate source-aware nonwriter review; no canonical print integration claimed by this record.",
    "target_II": "The root's separate partial attempt remains frozen. Historical full-group application proof bodies remain unread by root.",
    "novelty_claim": False,
    "new_qualifying_progress_credit": 0,
    "canonical_inventory_changes": 0
}
p = R / "ROOT_SOURCE_COMPARISON_I.json"
with p.open("x") as f:
    json.dump(record, f, ensure_ascii=False, indent=2)
    f.write("\n")
print(json.dumps({"path": str(p), "sha256": sha(p), "recorded_at_utc": record["recorded_at_utc"]}, indent=2))
