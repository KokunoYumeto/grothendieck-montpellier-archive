#!/usr/bin/env python3
"""Pin the opened diagonal-decomposition sources; originals remain outside TOME.

Run with --fetch to retrieve missing originals. This writes derived receipts only
inside the returned tree. It makes no chapter or master-inventory changes.
"""
import argparse, hashlib, json, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTSIDE = ROOT.parent / "tmp_sources"
SOURCES = [
    dict(id="CH02-DIAG-MURRE2010", author="Jacob Murre",
         title="Lectures on Algebraic Cycles and Chow Groups", date="2010",
         url="https://jfresan.wordpress.com/wp-content/uploads/2010/11/lectures-murre.pdf",
         filename="murre_lectures_chow_2010.pdf",
         locator="Section5.3, Theorem5.9 and Lemma5.10, printed p33 (PDF page33); frontmatter pp1–2 and bibliography p35",
         read_scope="Full theorem, lemma and proof read in text and p33 screenshot; author/title and2010 ICTP lecture provenance read in frontmatter. No full audit of other lectures.",
         correction="Finite-extension norm proves kernel killed by extension degree, not finiteness. Algebraically closed base extension is injective by spreading/specialization, not generally an isomorphism. Direct-limit display needs the dimension/codimension indexing appropriate to the varying base. Corrected facts suffice for the theorem.",
         provenance="Author's lecture manuscript hosted by Javier Fresan, whom the author credits in the frontmatter with LaTeXing the notes. Not the original Bloch–Srinivas1983 paper."),
    dict(id="CH02-DIAG-VOISIN2014", author="Claire Voisin",
         title="Chow Rings, Decomposition of the Diagonal, and the Topology of Families",
         date="2014; opened author camera-ready file dated2013-09-03",
         url="https://webusers.imj-prg.fr/~claire.voisin/Articlesweb/weyllecturesformat.pdf",
         filename="voisin_chow_rings_camera_ready_2013.pdf",
         locator="Theorem3.10, p39; Theorem3.1, pp36–37; frontmatter and author's homepage monograph link",
         read_scope="Exact diagonal statement and surrounding localization explanation read; Theorem3.1 expressly refers elsewhere for its proof. Not counted as a full proof audit.",
         correction="Earlier unformatted author file numbers the diagonal theorem2.1.7 atp42; current author-linked formatted file numbers it3.10 atp39. Do not mix numbering/pagination.",
         provenance="Annals of Mathematics Studies187, Princeton University Press,2014. Author-hosted camera-ready copy linked from the author's homepage.")
]

def main():
    parser=argparse.ArgumentParser();parser.add_argument("--fetch",action="store_true")
    args=parser.parse_args()
    assert ROOT not in OUTSIDE.resolve().parents
    OUTSIDE.mkdir(exist_ok=True)
    rows=[]
    for spec in SOURCES:
        row=dict(spec);p=OUTSIDE/spec["filename"]
        if args.fetch and not p.exists():
            req=urllib.request.Request(spec["url"],headers={"User-Agent":"Mozilla/5.0"})
            with urllib.request.urlopen(req,timeout=45) as r:data=r.read()
            if not data.startswith(b"%PDF"):raise ValueError("Not a PDF: "+spec["url"])
            p.write_bytes(data)
        row["local_original_outside_returned_tree"]=str(p.relative_to(ROOT.parent))
        row["sha256"]=hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else None
        row["downloaded_original_in_deliverable"]=False
        rows.append(row)
    out={"date":"2026-12-05","reviewer":"/root/proof_structure",
         "mode":"post-source comparison and corrected proof; not blinded",
         "sources":rows,
         "original_1983_paper":"metadata verified; original proof not recovered/opened in this search",
         "closure":"records/CH02_DIAGONAL_PRIMARY_CLOSURE.md"}
    target=ROOT/"records/CH02_DIAGONAL_PRIMARY_RECEIPT.json"
    target.write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps({"receipt":str(target),"source_count":len(rows),"hashes":[r["sha256"] for r in rows]}))

if __name__=="__main__":main()
