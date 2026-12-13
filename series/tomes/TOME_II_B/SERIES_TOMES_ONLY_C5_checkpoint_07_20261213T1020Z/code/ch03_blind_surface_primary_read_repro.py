#!/usr/bin/env python3
"""Reproduce the bounded primary-source readings for the surface-obstruction audit.

Only original sources listed below are read. Project chapters, candidate proofs,
and other workers' derivations are never searched. Source PDFs, extracted text,
renders, and the execution journal remain outside TOME_II_B.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys
import urllib.request
from datetime import datetime, timezone
from html.parser import HTMLParser

ROOT = Path("/workspace/scratch/5bf771930fc0")
OUT = ROOT / "tmp_sources" / "blind_surface_obstruction_primary_audit"
SOURCES = {
    "KM1976": ("tmp_sources/blind_surface_obstruction_primary_audit/KM1976_primary.pdf", "https://journals.msp.org/mscand/article/download/2000/1999/2031", "59b28ddc3e8f7cc75d227a944c96ea57af0efa16190f9e333880f9feea970c39"),
    "TV2007": ("tmp_sources/ch03_bloch_tv2007_primary.pdf", "https://www.numdam.org/item/ASENS_2007_4_40_3_387_0.pdf", "f5efe983e0ecb934f9c2df2d555f503b45494d7d6b7c4c1d51fee7f68cea2544"),
    "STV2011v4": ("tmp_sources/ch03_bloch_stv11021150_primary.pdf", "https://arxiv.org/pdf/1102.1150v4", "808a433e35a876801ca01d77f95ca093377ed88b50dfe8e4deeda403f61e0027"),
    "BF1996v1": ("tmp_sources/ch03_bloch_bf9601010v1_primary.pdf", "https://arxiv.org/pdf/alg-geom/9601010v1", "897170a45ba22077cda76b1c9c6865e7d37215d003f3d102b35edee8c452bd0a"),
    "GP1997v2": ("tmp_sources/ch03_bloch_gp9708001v2_primary.pdf", "https://arxiv.org/pdf/alg-geom/9708001v2", "ac2cfffa25b20657d6af5b37b702aae36669c7de274ae1618aa0d53b999344aa"),
    "Manolache2008v2": ("tmp_sources/ch03_bloch_manolache08052065v2_primary.pdf", "https://arxiv.org/pdf/0805.2065v2", "ce59a1063e52f59ca932a5d3ab75d3757fbbddf7f8327719c43f09fb5ca1e515"),
    "SGA6": ("source/latex_sources/SGA6_FR/current/main.tex", "https://link.springer.com/book/10.1007/BFb0066283", "4bbfb49c6bbb2c1d7c69fc4883a8031fe79b888cbb6523a50016512136917adc"),
    "EGAIV11": ("source/latex_sources/EGA_FR/source/ega4/ega4-11-fr.tex", "https://numdam.org/item/PMIHES_1966__28__5_0/", "b898bb2f0f89a75d0030278d1ed3f2be9067be7f1e1fe52caa08fad12aa47db5"),
    "FGA221": ("source/latex_sources/FGA_FR/current/fr/221.tex", "https://www.numdam.org/item/SB_1960-1961__6__249_0/", "2485e1297c5aff1346ce7dcb031d5637778a974b47532a13de19a034d9754ee7"),
    "FGA221erratum": ("source/latex_sources/FGA_FR/current/fr/e221.tex", "", "ba1f156eea41e72646b75c956d6caf2482cedabea46911278588e1d7e103075a"),
}

for _tag, _sha in {
    "0AX2": "1966d7943ca4f0a2dc647db04df7a228a26e7cede58be0c8c5e476e1bac6cdbf",
    "0BRT": "b6f5b83d144ea988559cdc1ba9ce779bb51b6d21212972a9d48f54834ccd98c4",
    "0B6S": "c342549afc1c5ac4c678b4a78eb6cafef69e3f91004dfad01d67f232d554a6c9",
    "0G81": "65a3e03f4e01d6ff778e3410bcedecd60471a02ba1353fb4843430ccf48b0848",
    "0FVV": "e091471cc37fd2024727f276efaf72108e07ab0eb4f24ea8a9df08f84ba435d3",
    "02JO": "a16e44e34c208c95a8652b9cf5730d85229b3fbaf69d8fccd7a5d0c15366c02e",
    "02LS": "c0002c37c07b94e8e7838fd23294d9748091316488fc2ea0d6ee136cfbcc3f9f",
    "00NX": "eff659c72d1c4d401af55b2b26f59588f21b98f64ca4c811faeb28eed7cc2ff4",
}.items():
    SOURCES["Stacks_" + _tag] = (
        "tmp_sources/blind_surface_obstruction_primary_audit/Stacks_" + _tag + ".html",
        "https://stacks.math.columbia.edu/tag/" + _tag,
        _sha,
    )


class StacksArticles(HTMLParser):
    """Extract theorem/lemma/remark/proof articles, excluding navigation/comments."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.capture = False
        self.parts = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "article" and any(
            name.startswith("env-") for name in attrs.get("class", "").split()
        ):
            self.capture = True
            self.parts.append("\n")
        if self.capture and tag in {"p", "li", "div", "br", "h2", "h3"}:
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag == "article":
            self.capture = False
            self.parts.append("\n")
        elif self.capture and tag in {"p", "li", "div"}:
            self.parts.append("\n")

    def handle_data(self, data):
        if self.capture:
            self.parts.append(data)

    def result(self):
        lines = [re.sub(r"\s+", " ", x).strip() for x in "".join(self.parts).splitlines()]
        return "\n".join(x for x in lines if x)

def digest(data):
    return hashlib.sha256(data).hexdigest()

def spans(spec):
    result = []
    for part in spec.split(","):
        a, sep, b = part.strip().partition("-")
        lo, hi = int(a), int(b) if sep else int(a)
        if lo < 1 or hi < lo:
            raise ValueError("Ranges use positive inclusive page/line numbers.")
        result.append((lo, hi))
    return result

def get_source(key):
    rel, url, expected = SOURCES[key]
    path = ROOT / rel
    if not path.is_file():
        if not url or path.suffix.lower() not in {".pdf", ".html"}:
            raise RuntimeError(f"Attached original absent; refusing to substitute an HTML landing page: {path}")
        OUT.mkdir(parents=True, exist_ok=True)
        path = OUT / (key + path.suffix.lower())
        if not path.is_file():
            request = urllib.request.Request(url, headers={"User-Agent": "Primary-source-audit/1.0"})
            with urllib.request.urlopen(request, timeout=45) as response:
                data = response.read()
            if path.suffix.lower() == ".pdf" and not data.startswith(b"%PDF"):
                raise RuntimeError(f"Not a PDF response for {key}")
            if digest(data) != expected:
                raise RuntimeError(f"Retrieved bytes differ from the frozen source version for {key}: {digest(data)}")
            path.write_bytes(data)
    data = path.read_bytes()
    if digest(data) != expected:
        raise RuntimeError(f"Source hash mismatch: {key}")
    return path, data, url

def record(key, path, url, action, scope, output_path=None):
    OUT.mkdir(parents=True, exist_ok=True)
    entry = {
        "at_utc": datetime.now(timezone.utc).isoformat(),
        "reader": "/root/blind_surface_final",
        "source": key,
        "source_path": str(path),
        "source_url": url,
        "sha256": digest(path.read_bytes()),
        "action": action,
        "scope": scope,
        "output_path": str(output_path) if output_path else None,
        "scope_note": "Execution log establishes extraction/display, not an automatic claim that all returned text was substantively read."
    }
    with (OUT / "execution_journal.jsonl").open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(entry, ensure_ascii=False) + "\n")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", choices=sorted(SOURCES))
    parser.add_argument("--pages", help="One-based inclusive PDF pages, e.g. 7-9,14-16")
    parser.add_argument("--lines", help="One-based inclusive attached-TeX lines")
    parser.add_argument("--find", help="Regular expression searched only within this original source")
    parser.add_argument("--render", type=int, help="Render one PDF page to an external PNG")
    parser.add_argument("--ocr-pages", help="OCR scanned PDF pages; output remains outside the project")
    parser.add_argument("--html-articles", action="store_true", help="Extract only the original Stacks result and proof articles")
    parser.add_argument("--no-print", action="store_true")
    args = parser.parse_args()
    path, data, url = get_source(args.source)
    OUT.mkdir(parents=True, exist_ok=True)
    blocks = []
    if path.suffix.lower() == ".pdf":
        import fitz
        document = fitz.open(path)
        if args.ocr_pages:
            import subprocess
            import os
            from concurrent.futures import ThreadPoolExecutor
            page_numbers = [p for a,b in spans(args.ocr_pages) for p in range(a,b+1)]
            def read_scan(number):
                png = OUT / f"{args.source}_ocr_p{number:03d}.png"
                if not png.exists():
                    with fitz.open(path) as local_document:
                        local_document[number-1].get_pixmap(matrix=fitz.Matrix(2,2)).save(png)
                cache = OUT / f"{args.source}_ocr_p{number:03d}.txt"
                if not cache.exists():
                    env = dict(os.environ, OMP_THREAD_LIMIT="1")
                    result = subprocess.run(["tesseract", str(png), "stdout", "--psm", "3"], check=True, capture_output=True, text=True, env=env)
                    cache.write_text(result.stdout, encoding="utf-8")
                return f"\n===== {args.source}: OCR PDF page {number}; verify formulas against scan =====\n" + cache.read_text(encoding="utf-8")
            with ThreadPoolExecutor(max_workers=4) as pool:
                blocks.extend(pool.map(read_scan, page_numbers))
        if args.pages:
            for lo, hi in spans(args.pages):
                for page in range(lo, hi + 1):
                    if page > len(document):
                        raise ValueError(f"{args.source} has {len(document)} PDF pages")
                    blocks.append(f"\n===== {args.source}: PDF page {page} =====\n" + document[page-1].get_text(sort=True))
        if args.find:
            pattern = re.compile(args.find, re.IGNORECASE)
            for number, page in enumerate(document, 1):
                lines = page.get_text(sort=True).splitlines()
                for index, line in enumerate(lines):
                    if pattern.search(line):
                        blocks.append(f"{args.source} PDF page {number}: " + " ".join(lines[max(0,index-2):index+4]))
        if args.render:
            output = OUT / f"{args.source}_p{args.render:03d}.png"
            document[args.render-1].get_pixmap(matrix=fitz.Matrix(1.7,1.7)).save(output)
            record(args.source, path, url, "render", args.render, output)
            print(json.dumps({"render":str(output),"sha256":digest(output.read_bytes())}))
    elif path.suffix.lower() == ".html" and args.html_articles:
        extractor = StacksArticles()
        extractor.feed(data.decode("utf-8"))
        blocks.append(f"\n===== {args.source}: original result/proof articles, comments excluded =====\n" + extractor.result())
    else:
        text = data.decode("utf-8")
        lines = text.splitlines()
        if args.lines:
            for lo, hi in spans(args.lines):
                blocks.append(f"\n===== {args.source}: lines {lo}-{hi} =====\n" +
                    "\n".join(f"{i+1}: {lines[i]}" for i in range(lo-1, min(hi, len(lines)))))
        if args.find:
            pattern = re.compile(args.find, re.IGNORECASE)
            for i, line in enumerate(lines):
                if pattern.search(line):
                    blocks.append(f"{args.source}:{i+1}: {line}")
    if blocks:
        suffix = re.sub(r"[^a-zA-Z0-9._-]+", "_", args.ocr_pages or args.pages or args.lines or ("articles" if args.html_articles else "find"))
        output = OUT / f"{args.source}_{suffix}.txt"
        output.write_text("\n".join(blocks), encoding="utf-8")
        record(args.source, path, url, "extract_and_display" if not args.no_print else "extract_only",
               {"pages":args.pages,"ocr_pages":args.ocr_pages,"lines":args.lines,"html_articles":args.html_articles,"find":args.find}, output)
        if not args.no_print:
            print("\n".join(blocks))
        else:
            print(json.dumps({"extraction":str(output),"sha256":digest(output.read_bytes())}))
    elif not args.render:
        print(json.dumps({"source":args.source,"path":str(path),"bytes":len(data),"sha256":digest(data),"url":url}))

if __name__ == "__main__":
    main()

