"""Build derived receipts and a literature fragment for the earlier routes.

No original publication is copied into the deliverable.  Reading scopes
below describe actual opened passages, not a whole-publication audit.
"""
import csv
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

root = Path(__file__).resolve().parents[1]
workspace = root.parent
sources = [
    dict(
        source_id="CH03-PRI-MILNE2022-REDUCTIVE",
        bibkey="CH03-MilneGroups2022",
        path="tmp_sources/ch03_milne_algebraic_groups2022.pdf",
        url="https://www.jmilne.org/math/Books/iAG2022.pdf",
        version="Author PDF 5 October 2021, marked as published by CUP 2022",
        citation="Milne, J. S. (2022). Algebraic groups: The theory of group schemes of finite type over a field. Cambridge University Press. Corrected reprint.",
        locator="Theorem4.14 pp88–89; Remark12.53(a) p248; Reynolds operator p249; Theorem22.42 pp478–479",
        statement="Ordinary characteristic-zero reductive representations are semisimple; locally finite rational modules admit Reynolds projection; mixed tensor generation from a faithful representation.",
        reading_scope="Exact statements and full displayed local proofs in these pages opened. Adjacent Proposition22.41 local proof also read. No full book audit.",
        boundary="Author errata p478 opened: first pieces in Theorem22.42 proof are central eigenspaces. Not the 2015 manuscript. No assertion of supergroup reductivity.",
        application="Distinct full-motive pure-even criterion IDX05527",
    ),
    dict(
        source_id="CH03-PRI-PROCESI2021-CLASSICAL-TENSOR",
        bibkey="CH03-Procesi2021",
        path="tmp_sources/ch03_procesi2021v3.pdf",
        url="https://arxiv.org/pdf/2011.10820v3",
        version="arXiv:2011.10820v3, 4 February 2021",
        citation="Procesi, C. (2021). Tensor fundamental theorems of invariant theory. arXiv:2011.10820v3.",
        locator="Rational characteristic-zero convention p2; Theorems1.2–1.5 pp4–5",
        statement="Classical mixed GL invariant contractions and the d+1 antisymmetrizer relation, with rational coefficients.",
        reading_scope="Exact convention, all four classical theorem statements and adjoining explanatory paragraphs opened in pinned PDF and primary HTML. These pages recall classical results rather than supply all original proofs.",
        boundary="Polarization and restitution for the actual arbitrary tensor parameter space are supplied in the own proof; no matrix-only theorem is silently substituted.",
        application="Distinct full-motive pure-even criterion IDX05527",
    ),
    dict(
        source_id="CH03-PRI-KATZMESSING1974-PARITY",
        bibkey="CH03-KatzMessing1974",
        path="tmp_sources/ch03_katz_messing1974.pdf",
        url="https://web.math.princeton.edu/~nmk/old/katzmessing.pdf",
        version="Published 1974 scan hosted on Katz's institutional page",
        citation="Katz, N. M., & Messing, W. (1974). Some consequences of the Riemann hypothesis for varieties over finite fields. Inventiones Mathematicae, 23, 73–77.",
        locator="SectionII pp73–74; Theorem1 and proof pp74–75; Theorem2(1) and proof pp76–77",
        statement="Rational algebraic Kunneth projectors as Frobenius polynomials for the stated l-adic, crystalline and axiomatized Weil theories; parity follows by summing even components.",
        reading_scope="All five mathematical pages73–77 visually opened from rendered images, including full local proofs of Theorems1 and2(1). The scan's extra cover and blank page are not mathematical content.",
        boundary="No Frobenius semisimplicity, no arbitrary unaxiomatized Weil theory, no Chow-idempotent representative asserted.",
        application="Known finite-field parity IDX05529",
    ),
    dict(
        source_id="CH03-PRI-DELPADRONEMAZZA2005-MINIMAL",
        bibkey="CH03-DelPadroneMazza2005",
        path="tmp_sources/ch03_delpadrone_mazza2005.pdf",
        url="https://www.numdam.org/item/10.1016/j.crma.2005.07.010.pdf",
        version="Published Comptes Rendus Mathematique341(5), 2005",
        citation="Del Padrone, A., & Mazza, C. (2005). Schur finiteness and nilpotency. Comptes Rendus Mathematique, 341(5), 283–286. https://doi.org/10.1016/j.crma.2005.07.010",
        locator="Schur convention p284; Theorem2.1 and proof pp284–285; Proposition3.1 and Theorem3.2 and proofs p286",
        statement="Under C+, the full-motive minimal rectangle ((b+1)^(a+1)) vanishes exactly when h(X) is Kimura-finite; the theorem also relates numerical nilpotence on all powers.",
        reading_scope="The exact definitions and complete displayed local proofs on pp284–286 opened. No new blind reproof claim for this known theorem.",
        boundary="Central Schur idempotent and a single Young element have equivalent vanishing by their simple matrix block. No replacement by arbitrary larger Schur partitions.",
        application="Known minimal-rectangle/Kimura scope IDX05563",
    ),
]

for source in sources:
    source["sha256"] = hashlib.sha256((workspace / source["path"]).read_bytes()).hexdigest()
    source["status"] = "verified, exact opened scope"

receipt = {
    "saved_utc": datetime.now(timezone.utc).isoformat(),
    "worker": "/root/proof_structure",
    "supplied_preferred_source_search": {
        "checked": "rg --files source plus author/title and arXiv-id searches in supplied source/library",
        "result": "No supplied matching primary LaTeX for these four works recovered; downloaded pinned primary PDFs used. The existing Milne2015 PDF was not substituted for the2022 book.",
    },
    "pure_even_first_save": json.loads((root / "records/research/CH03_PURE_EVEN_FIRST_SAVE.json").read_text()),
    "sources": sources,
    "milne_author_erratum": {
        "url": "https://www.jmilne.org/math/Books/iagerrata2022.html",
        "locator": "p478, proof of22.42 entry",
        "opened": True,
        "reading_method": "Primary author web page retrieved and read through web tool",
        "local_download_status": "HTTP406; no local original or invented hash",
        "scope": "The first decomposition must be into central eigenspaces; this is the author's existing correction.",
    },
    "inherited_comparison": {
        "pure_even": "Full proof at source/index/LIBRARY_UNITS.jsonl3181, exact id E:RESEARCH_SA05:c:finite-even-criterion; read after own freeze and primary opening.",
        "finite_field": "Full proof at source/index/LIBRARY_UNITS.jsonl3210, exact id E:RESEARCH_SA05:c:finite-field-sign; read after Katz–Messing primary opening, known-result comparison only.",
        "minimal_rectangle": "Full embedded IDX05563 statement/argument read after Del Padrone–Mazza primary opening, known-result comparison only.",
        "report": "records/derivations/ch03_pure_even_primary_comparison.md",
    },
    "originals_excluded_from_book_tree": True,
}
destination = root / "records/CH03_EARLIER_PRIMARY_RECEIPTS.json"
destination.write_text(json.dumps(receipt, indent=2, ensure_ascii=False) + "\n")

columns = ["source_id", "statement", "locator", "citation", "version", "primary_receipt",
           "reading_scope", "application", "status", "boundary"]
table = root / "records/CH03_EARLIER_LITERATURE_PROPOSED.tsv"
with table.open("w", newline="") as handle:
    writer = csv.DictWriter(handle, fieldnames=columns, delimiter="\t")
    writer.writeheader()
    for source in sources:
        row = {key: source.get(key, "") for key in columns}
        row["primary_receipt"] = "records/CH03_EARLIER_PRIMARY_RECEIPTS.json"
        writer.writerow(row)
print(json.dumps({"sources": len(sources), "receipt": str(destination), "literature": str(table)}))
