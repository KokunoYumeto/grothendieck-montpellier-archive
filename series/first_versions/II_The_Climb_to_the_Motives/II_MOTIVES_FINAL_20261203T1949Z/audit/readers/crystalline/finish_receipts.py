"""Normalize original source access receipts without copying source documents."""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
meta = json.loads((HERE / "paper_metadata.json").read_text())
old = json.loads((HERE / "source_receipts.json").read_text())
extents = {
    "jiang": (["Introduction, pp. 1–5", "Theorem 0.7 (=Theorem 6.3), Appendix B pointer"],
              "Comparison statement and introductory descent hypotheses read; not a full independent reading of all derived-category proofs."),
    "lau": (["2245–2249"],
            "Remark 6.3, Corollary 6.7, Proposition 7.1 and start of its proof; Frobenius-pullback and Hodge-filtration convention checked."),
    "ogus": (["314–316"],
             "Lemma 4.8, Theorem 4.9 and proof, Remark 4.10, Corollary 4.11; embeddability and stable-extraction scopes read."),
    "illusie": (["Theorem 2 and local Cartier calculation", "834–835"],
                "Cartier theorem, coordinate computation and crystalline/de Rham comparison discussion read."),
    "zink": (["226", "238–241", "247"],
             "Mumford Proposition 106 and proof; display-pairing construction equations 216–218; Proposition 121 and proof opening; Theorem 122 and hypotheses."),
    "caradot": (["1", "19–20"],
                "Title/version identity; Theorem 3.9, Proposition 3.10 and their proofs read against the supplied counterexamples. No assertion about remaining homotopy Lie results."),
    "lau_divided": (["8–9", "Remark 3.4, p. 11"],
                    "Crystalline-site/Dieudonné conventions and cited classical nonreduced counterexample read."),
    "oda": (["126–131"],
            "Theorem 5.10 through Corollary 5.11, with the first de Rham/finite-group and Hodge-sequence identification."),
    "katzoda": (["199–204", "209–210"],
                "Smoothness setup, filtration construction and Theorem 1; connecting-map description in Theorem 2."),
    "zibrowius": (["arXiv pp. 2–3"],
                  "Introduction, GW→W quotient, Theorems 1 and 2, scope of induced gamma filtration; general proof not independently re-proved."),
    "prisms": (["2–4"],
               "Definitions 1.1 and 1.4 and Theorem 1.8(1),(3), including completed derived Frobenius base change."),
    "katz81": (["668–669", "672"],
               "Scanned pages visually inspected: Theorem 1.6, Corollary 1.8, and Theorem 3.11's translate-sum condition and first bound."),
    "cartan_correct": (["261", "269–271"],
                       "Scanned title identity and all of Section 7 visually inspected. Coefficient tails, fixed-weight endpoint, and binomial product factor checked."),
}
valid = []
rejected = []
for r in old:
    name = r.get("name") or Path(r.get("local_path", "")).stem
    if r.get("url", "").endswith("LOG_0030.pdf"):
        name = "cartan_correct"
    if not name or name not in extents:
        # Preserve the failed/rejected discovery attempts as audit metadata only.
        r["disposition"] = "Not cited: failed retrieval or wrong-article segment rejected on identity check."
        rejected.append(r)
        continue
    candidates = [p for p in meta.values() if p.get("stem") == name]
    assert candidates, name
    p = candidates[0]
    file = Path(r["local_path"])
    data = file.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    assert digest == r["sha256"], (name, digest, r["sha256"])
    pages, extent = extents[name]
    valid.append(dict(title=p["title"], url=r["url"], sha256=digest,
                      pages_used=pages, local_path=str(file),
                      read_extent=extent))
assert len(valid) == 13, len(valid)
(HERE / "source_receipts.json").write_text(json.dumps(valid, indent=2, ensure_ascii=False) + "\n")
(HERE / "rejected_source_receipts.json").write_text(json.dumps(rejected, indent=2, ensure_ascii=False) + "\n")
print("Verified exact bytes and normalized 13 primary-source receipts.")
