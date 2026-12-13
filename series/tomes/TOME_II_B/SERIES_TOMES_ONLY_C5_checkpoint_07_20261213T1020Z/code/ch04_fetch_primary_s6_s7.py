"""Cache consulted primary PDFs outside the deliverable and record their hashes.

No EGA/SGA/FGA scan is fetched: the supplied LaTeX is the sole source for those.
Run once with an explicit external cache directory and a new receipt path.
"""
from __future__ import annotations
import argparse, concurrent.futures, datetime, hashlib, json, pathlib, urllib.request

SOURCES = {
    "saito1979": "https://www.cambridge.org/core/services/aop-cambridge-core/content/view/8BE754AE13330E3050F3588FCD123D87/S0027763000024855a.pdf/abelian_varieties_attached_to_cycles_of_intermediate_dimension.pdf",
    "oda1969": "https://www.numdam.org/article/ASENS_1969_4_2_1_63_0.pdf",
    "deligne_weil_ii": "https://publications.ias.edu/sites/default/files/Number40.pdf",
    "chin2004v4": "https://arxiv.org/pdf/math/0206147",
    "daddezio2020": "https://link.springer.com/content/pdf/10.1007/s00029-020-00569-3.pdf",
    "mazur_messing1974_front": "https://link.springer.com/content/pdf/bfm:978-3-540-37933-1/1",
}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("cache")
    parser.add_argument("receipt")
    args = parser.parse_args()
    cache, receipt = pathlib.Path(args.cache), pathlib.Path(args.receipt)
    if receipt.exists():
        raise SystemExit("Refusing to overwrite an existing receipt")
    cache.mkdir(parents=True, exist_ok=True)
    def fetch(item):
        key, url = item
        row = {"key": key, "requested_url": url}
        try:
            request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(request, timeout=35) as response:
                body = response.read()
                row.update(final_url=response.url, content_type=response.headers.get("Content-Type"))
            if not body.startswith(b"%PDF-"):
                raise ValueError("Response is not a PDF")
            path = cache / (key + ".pdf")
            with path.open("xb") as stream:
                stream.write(body)
            row.update(status="cached", path=str(path), bytes=len(body), sha256=hashlib.sha256(body).hexdigest())
        except Exception as error:
            row.update(status="failed", error=f"{type(error).__name__}: {error}")
        return row
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
        rows = list(pool.map(fetch, SOURCES.items()))
    out = {"utc": datetime.datetime.now(datetime.timezone.utc).isoformat(), "purpose": "Exact raw-PDF hashes for already consulted primary sources; caches remain outside TOME_II_B", "sources": rows}
    with receipt.open("x", encoding="utf-8") as stream:
        json.dump(out, stream, indent=2)
        stream.write("\n")
    print(json.dumps(out, indent=2))

if __name__ == "__main__":
    main()
