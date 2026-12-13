#!/usr/bin/env python3
"""Reproduce the primary-source downloads and bounded page openings.

The program is part of the deliverable. All downloaded papers, metadata,
rendered pages, OCR, and extraction manifests are written outside TOME_II_B.

Requirements: Python 3, PyMuPDF (import fitz), and Tesseract for scanned pages.
Example:
    python code/ch03_blind_ks_import_sources.py --seed-dir /tmp

The optional seed directory reuses byte-verified downloads from the audit.
Without it, the same public URLs are downloaded normally. No authenticated
request, credential, session, or access-control workaround is used.
"""

from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import hashlib
import html
import json
from pathlib import Path
import re
import shutil
import subprocess
import urllib.request

import fitz


DELIVERABLE = Path(__file__).resolve().parents[1]
DEFAULT_CACHE = DELIVERABLE.parent / "tmp_sources" / "ch03_blind_ks_imports"

SOURCES = [
    {
        "id": "zarhin_1983",
        "url": "https://gdz.p.sub.uni-goettingen.de/download/pdf/PPN243919689_0341/LOG_0016.pdf",
        "sha256": "148ce5ce39388d213b4ed6b019e8d7783e21b898f0d164c3191df69a43d73689",
        "seed_name": "ch03_blind_ks_zarhin1983.pdf",
        "printed_pages": [206, 207, 210, 211, 212, 213],
        "pdf_index_offset": -192,
        "ocr": True,
    },
    {
        "id": "rizov_ks_2006",
        "url": "https://arxiv.org/pdf/math/0608497v1",
        "sha256": "6b962d10d084a0b9756b5ca26371b7d2b123eb48c7716e9d6688c054e15faf9c",
        "seed_name": "ch03_blind_ks_rizov_ks_2006.pdf",
        "printed_pages": list(range(5, 14)),
        "pdf_index_offset": -1,
        "ocr": False,
    },
    {
        "id": "rizov_moduli_2006",
        "url": "https://arxiv.org/pdf/math/0506120v2",
        "sha256": "c3f4a828f17baf37575d47aea7ecf5dd3a5208bf62ee50c958565d9f66ad82ac",
        "seed_name": "ch03_blind_ks_rizov_moduli_2006.pdf",
        "printed_pages": [5, 32, 33, 34, 35, 36],
        "pdf_index_offset": -1,
        "ocr": False,
    },
    {
        "id": "van_geemen_2006",
        "url": "https://arxiv.org/pdf/math/0609839v1",
        "sha256": "59ca2359bf970179bc709f0589ae60e77d9dcfa9f795679ab78bed8cec3889c6",
        "seed_name": "ch03_blind_ks_van_geemen_2006.pdf",
        "printed_pages": [8, 9, 10],
        "pdf_index_offset": -1,
        "ocr": False,
    },
    {
        "id": "kunnemann_1993",
        "url": "https://gdz.sub.uni-goettingen.de/download/pdf/PPN356556735_0113/LOG_0011.pdf",
        "sha256": "dafb9dfe1faa2e8de061a0ae0eaeb638be6c977a767e4f33e9c67d300fbf0cd3",
        "seed_name": "ch03_blind_ks_kunnemann_1993.pdf",
        "printed_pages": [95, 96],
        "pdf_index_offset": -84,
        "ocr": True,
    },
]


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def public_get(url: str) -> tuple[bytes, str]:
    request = urllib.request.Request(
        url, headers={"User-Agent": "Primary-source mathematical audit"}
    )
    with urllib.request.urlopen(request, timeout=40) as response:
        return response.read(), response.url


def walk_dicts(value):
    if isinstance(value, dict):
        yield value
        for child in value.values():
            yield from walk_dicts(child)
    elif isinstance(value, list):
        for child in value:
            yield from walk_dicts(child)


def resolve_zarhin(cache: Path) -> dict:
    """Reproduce the ordinary EuDML -> GDZ -> public IIIF rendering route."""
    metadata = cache / "metadata"
    metadata.mkdir(parents=True, exist_ok=True)
    eudml_url = "https://eudml.org/doc/152536"
    data, final = public_get(eudml_url)
    (metadata / "zarhin_eudml.html").write_bytes(data)
    text = data.decode("utf-8", "replace")
    links = [
        html.unescape(link)
        for link in re.findall(r'href=["\']([^"\']+)', text)
    ]
    legacy = next(
        link
        for link in links
        if "gdz.sub.uni-goettingen.de/dms/resolveppn/" in link
        and "GDZPPN002200503" in link
    )
    if legacy.startswith("http://"):
        legacy = "https://" + legacy[len("http://") :]
    viewer, viewer_final = public_get(legacy)
    (metadata / "zarhin_gdz_viewer.html").write_bytes(viewer)
    viewer_text = viewer.decode("utf-8", "replace")
    manifest_url = html.unescape(
        re.search(r'data-manifest-url=["\']([^"\']+)', viewer_text).group(1)
    )
    manifest_data, manifest_final = public_get(manifest_url)
    (metadata / "zarhin_volume_iiif_manifest.json").write_bytes(manifest_data)
    manifest = json.loads(manifest_data)
    article = next(
        item
        for item in walk_dicts(manifest.get("structures", []))
        if item.get("label") == "Hodge groups of K3 surfaces."
    )
    rendering = next(
        item["@id"]
        for item in article["rendering"]
        if item.get("format") == "application/pdf"
    )
    if rendering != SOURCES[0]["url"]:
        raise RuntimeError(f"Unexpected public rendering URL: {rendering}")
    return {
        "eudml_url": eudml_url,
        "eudml_final_url": final,
        "legacy_resolver": legacy,
        "viewer_final_url": viewer_final,
        "manifest_url": manifest_final,
        "article_range": article["@id"],
        "rendering_url": rendering,
        "manifest_sha256": digest(manifest_data),
    }


def obtain(source: dict, cache: Path, seed_dir: Path | None) -> dict:
    path = cache / "papers" / f"{source['id']}.pdf"
    path.parent.mkdir(parents=True, exist_ok=True)
    method = "existing_verified_cache"
    if path.exists():
        data = path.read_bytes()
        final_url = source["url"]
    elif seed_dir is not None and (seed_dir / source["seed_name"]).is_file():
        data = (seed_dir / source["seed_name"]).read_bytes()
        final_url = source["url"]
        method = "verified_audit_seed"
    else:
        data, final_url = public_get(source["url"])
        method = "ordinary_public_download"
    actual = digest(data)
    if actual != source["sha256"]:
        raise RuntimeError(
            f"{source['id']}: byte hash differs from the inspected source "
            f"({actual}); no source was silently substituted."
        )
    if not path.exists():
        path.write_bytes(data)
    return {
        "id": source["id"],
        "url": source["url"],
        "final_url": final_url,
        "method": method,
        "path": str(path),
        "bytes": len(data),
        "sha256": actual,
    }


def extract(source: dict, obtained: dict, cache: Path) -> dict:
    directory = cache / "extracts" / source["id"]
    directory.mkdir(parents=True, exist_ok=True)
    tesseract = shutil.which("tesseract")
    if source["ocr"] and not tesseract:
        raise RuntimeError("Tesseract is required for the inspected scanned pages.")
    pages = []
    with fitz.open(obtained["path"]) as document:
        for printed in source["printed_pages"]:
            index = printed + source["pdf_index_offset"]
            page = document[index]
            image_path = None
            if source["ocr"]:
                image_path = directory / f"page_{printed}.png"
                page.get_pixmap(matrix=fitz.Matrix(2.2, 2.2)).save(image_path)
                result = subprocess.run(
                    [tesseract, str(image_path), "stdout"],
                    check=True, capture_output=True, text=True,
                )
                text = result.stdout
            else:
                text = page.get_text()
            text_path = directory / f"page_{printed}.txt"
            text_path.write_text(text, encoding="utf-8")
            pages.append({
                "printed_page": printed,
                "pdf_page_one_based": index + 1,
                "method": "tesseract_ocr" if source["ocr"] else "embedded_pdf_text",
                "text_path": str(text_path),
                "text_sha256": digest(text_path.read_bytes()),
                "image_path": str(image_path) if image_path else None,
            })
    return {**obtained, "opened_pages": pages}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache-dir", type=Path, default=DEFAULT_CACHE)
    parser.add_argument("--seed-dir", type=Path)
    parser.add_argument("--skip-metadata", action="store_true")
    args = parser.parse_args()
    cache = args.cache_dir.resolve()
    if cache == DELIVERABLE or DELIVERABLE in cache.parents:
        parser.error("External sources and extracts must remain outside TOME_II_B.")
    cache.mkdir(parents=True, exist_ok=True)
    provenance = None if args.skip_metadata else resolve_zarhin(cache)
    with ThreadPoolExecutor(max_workers=4) as pool:
        obtained = list(pool.map(
            lambda source: obtain(source, cache, args.seed_dir), SOURCES
        ))
    # Keep OCR sequential to limit shared-workspace CPU contention.
    opened = [
        extract(source, item, cache)
        for source, item in zip(SOURCES, obtained)
    ]
    manifest = {
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "program_path": str(Path(__file__).resolve()),
        "program_sha256": digest(Path(__file__).read_bytes()),
        "cache_outside_deliverable": True,
        "zarhin_public_resolution": provenance,
        "sources": opened,
    }
    manifest_path = cache / "opening_manifest.json"
    manifest_path.write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print(json.dumps({
        "manifest_path": str(manifest_path),
        "manifest_sha256": digest(manifest_path.read_bytes()),
        "source_count": len(opened),
        "opened_page_count": sum(len(item["opened_pages"]) for item in opened),
    }, indent=2))


if __name__ == "__main__":
    main()
