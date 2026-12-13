#!/usr/bin/env python3
"""Retrieve only the additional primary sources for the cover/spreading addendum.

External PDFs, extracted text, and page images are saved outside TOME_II_B.
Previously audited Kunnemann/Rizov/Zarhin sources are referenced by the frozen
audit and are not redownloaded. Ordinary public URLs only; no access bypass.
"""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import urllib.request

import fitz


SOURCES = [
    {
        "key": "grothendieck_hilbert_1961",
        "url": "https://www.numdam.org/article/SB_1960-1961__6__249_0.pdf",
        "title": "Techniques de construction et theoremes d'existence en geometrie algebrique IV: les schemas de Hilbert",
        "author": "Alexander Grothendieck",
        "year": 1961,
        "expected_sha256": "abbf37780fdc514bebd2f1811bfc94e706e44fa8751402ce171510a3f1520968",
        "pages": [{"printed": p, "pdf_index": p - 248} for p in (259, 260, 264, 265)],
        "locators": ["Theorem 3.1, p.259", "Theorem 3.2, p.260",
                     "Properness proof and Lemma 3.7, pp.264-265",
                     "Hilbert specialization of Quot, p.265"],
    },
    {
        "key": "grothendieck_hilbert_erratum_1962",
        "url": "https://www.numdam.org/item/SB_1961-1962__7__302_1.pdf",
        "title": "Erratum a l'expose no.221",
        "author": "Alexander Grothendieck",
        "year": 1962,
        "expected_sha256": "007990d289e767a54a273ca45e8491f0052f9f015820ddb451d1e2b2d0fe27f9",
        "pages": [{"printed": 302, "pdf_index": 1}],
        "locators": ["p.302; corrections to the boundedness proof and ancillary remarks"],
    },
    {
        "key": "fulton_1998_ch19_public_preview",
        "url": "https://page-one.springer.com/pdf/preview/10.1007/978-1-4612-1700-8_20",
        "title": "Intersection Theory, Chapter 19: Algebraic, Homological, and Numerical Equivalence",
        "author": "William Fulton",
        "year": 1998,
        "expected_sha256": "fe9edddedc53cdac2fa052371eab690e567bc3dd786d61660e2ac91840c7ac01",
        "pages": [{"printed": 370, "pdf_index": 0}, {"printed": 371, "pdf_index": 1}],
        "locators": ["Chapter 19, Summary, p.370: regular-embedding compatibility of cycle classes",
                     "Section 19.1, p.371: Borel-Moore orientation and cap-product setup"],
        "scope": "Publisher's public two-page preview only; not a claim to have opened the complete chapter proof",
    },
]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    root = Path(__file__).resolve().parents[1]
    parser.add_argument("--cache", type=Path,
                        default=root.parent / "tmp_sources/ch03_blind_ks_cover_spread")
    args = parser.parse_args()
    cache = args.cache.resolve()
    if cache == root or root in cache.parents:
        raise ValueError("External source files must remain outside the deliverable.")
    cache.mkdir(parents=True, exist_ok=True)
    records = []
    for source in SOURCES:
        path = cache / f"{source['key']}.pdf"
        if not path.exists():
            request = urllib.request.Request(source["url"], headers={"User-Agent": "Primary-source-research/1.0"})
            with urllib.request.urlopen(request, timeout=60) as response:
                data = response.read()
            if not data.startswith(b"%PDF"):
                raise ValueError(f"Not a PDF: {source['url']}")
            path.write_bytes(data)
        data = path.read_bytes()
        digest = sha256(data).hexdigest()
        if source["expected_sha256"]:
            assert digest == source["expected_sha256"], source["key"]
        document = fitz.open(path)
        pages = []
        for selected in source["pages"]:
            page = document[selected["pdf_index"]]
            stem = cache / f"{source['key']}_p{selected['printed']}"
            text = page.get_text()
            stem.with_suffix(".txt").write_text(text)
            page.get_pixmap(matrix=fitz.Matrix(1.7, 1.7)).save(stem.with_suffix(".png"))
            pages.append({**selected, "text_path": str(stem.with_suffix(".txt")),
                          "image_path": str(stem.with_suffix(".png")),
                          "extracted_characters": len(text)})
        records.append({**source, "path": str(path), "bytes": len(data), "sha256": digest,
                        "pdf_page_count": len(document), "processed_pages": pages})
    manifest = {
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "program": str(Path(__file__).resolve()),
        "program_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "scope": "New primary-source retrieval only; the fixed older import audit is unchanged",
        "sources": records,
    }
    output = cache / "opening_manifest.json"
    output.write_text(json.dumps(manifest, indent=2) + "\n")
    print(json.dumps({"manifest": str(output), "manifest_sha256": sha256(output.read_bytes()).hexdigest(),
                      "sources": [{"key": r["key"], "sha256": r["sha256"], "bytes": r["bytes"]}
                                  for r in records]}, indent=2))


if __name__ == "__main__":
    main()
