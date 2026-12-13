"""Refresh checkpoint08 construction state without promoting Chapter3 rows."""
from pathlib import Path
from datetime import datetime, timezone
import json, hashlib, csv
import fitz

root = Path(__file__).resolve().parents[1]
p = root / "REPORT.md"
text = p.read_text()
text = text.replace(
    "Last accepted incoming number:001.",
    "Last accepted incoming number:002. The source-ownership correction and its retrospective audit are recorded below.",
)
state = {
    "saved_utc": datetime.now(timezone.utc).isoformat(),
    "chapter3_admitted": False,
    "last_accepted_telegram": "002",
    "master_rows": sum(1 for _ in csv.DictReader((root / "INVENTORY.tsv").open(), delimiter="\t")),
    "current_events": sum(
        row["provenance"] == "current run"
        for row in csv.DictReader((root / "CHECK_EVENTS.tsv").open(), delimiter="\t")
    ),
    "pdfs": {
        name: {
            "pages": len(fitz.open(root / (name + ".pdf"))),
            "sha256": hashlib.sha256((root / (name + ".pdf")).read_bytes()).hexdigest(),
        }
        for name in ("TOME", "TOME_WITH_HIS_TEXT")
    },
    "census": json.loads((root / "records/research/CH03_SEMANTIC_CENSUS_RECEIPT.json").read_text())["counts"],
    "build": json.loads((root / "records/BUILD_REPORT.json").read_text()),
}
(root / "records/CHECKPOINT_08_CONSTRUCTION_STATE.json").write_text(json.dumps(state, indent=2) + "\n")

text += """

## Checkpoint08: current Chapter3 construction and correction002

Chapter3 now has a compiled body, following Chapter2's admission. It includes the full unconditional finite criterion and explicit rational-table bound; the distinct pure-even and parity-assisted mixed-tensor routes; pointed graph/rank calculations; abelian marking and finite quotient/Albanese proofs; curve and regular-surface criteria; the K3 determinant, transcendental reduction and stable range; both product/parity counterexample methods; exact Spink/Fermat credit; and the higher-modified-diagonal primary comparison. The same-model independent attempts, exposed prose reviews and computation receipts remain separate. No human review is claimed.

The Chapter3 semantic census records139 existing master occurrences,184 result occurrences with66 literal IDs,51 versioned IDEA occurrences with17 literal IDs,30 paired-leaf clauses,72 preserved Chapter1 transfers,80 scope groups and62 exact library-survivor joins. These are overlapping documentary units. They are not added as a theorem total, and no Chapter3 master row has been promoted by this census. The chapter remains unadmitted. The remaining surface/incidence proofs, proposed Kuga--Satake/Bloch claims, classical input gates, all individual coverage decisions, printed library links, notation and new-finding reconciliation remain active work.

Two graph displays initially used the wrong alignment environment and were repaired. The first successful Chapter3 full build had seven horizontal overflows in each edition (6.84001,17.20993,4.14941,6.00043,11.73627,6.53531 and11.18541pt). Precise prose reflow, one shorter heading and split displays removed all seven. The earlier reader-passage line remains0.98972pt, within the threshold. Current final build and rendered-review hashes, rather than the older Chapter2 hashes, determine the PDFs in this checkpoint.

The six extra Hua inputs are credited only for their ungraded commutative formal scope. Spink2018 Corollary2.6 p5 has a boundary-index typo: G0 is the whole relation lattice, whereas the no-relation endpoint is G_(m+1)=0. Its definition-based correction and six positive/three negative controls are retained. The known Fermat modified-diagonal failure is credited to Ellenberg--Logan--Srinivasan2024 Corollary4.6 and Bloch1984; the short Ceresa pushforward bridge is not called a new theorem.

Voisin's later primary text reports the universal-cycle input and dependent Section5 proofs of the2015 paper incomplete. The unaffected eventual-vanishing theorem in Section3 is retained. The particular Hilbert-scheme modified-diagonal statement is proved here from the independently published Neguț--Oberdieck--Yin multiplicative Chow--Künneth decomposition, with the marked unit normalized explicitly. This source-status correction does not establish a general K3 Kimura determinant.

Incoming correction002 was accepted from the authorized folder. It requires ownership checking of every inherited known-source classification: our earlier project papers and records remain full-proof obligations. In the supplied Tome integration table,269 of379 rows have origin=known; only one currently appears as a printed result, and it has a complete Chapter1 proof. The remaining268 retain pending status. A separate ownership audit covers all226 master known-status rows and their exact external-source/formal-proof matches. Its initial join is not a blanket certificate for those226 rows. The sender's4233/4662 figures concern the whole integration and are not represented as the Tome's independently recomputed counts. Correction002 is an explicit chapter-admission gate.
"""
p.write_text(text)
print(json.dumps({"saved_utc": state["saved_utc"], "pdfs": state["pdfs"], "chapter3_admitted": False}, indent=2))
