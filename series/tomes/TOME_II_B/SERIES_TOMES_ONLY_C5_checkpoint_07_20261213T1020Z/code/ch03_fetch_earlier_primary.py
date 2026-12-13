"""Fetch pinned primary sources outside the returned book tree.

Original publications are retained only in scratch/tmp_sources.  Derived
receipts, hashes and bounded reading scopes are kept separately in records.
"""
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
from urllib.request import Request, urlopen

workspace = Path(__file__).resolve().parents[2]
out = workspace / "tmp_sources"
out.mkdir(exist_ok=True)
sources = {
    "ch03_milne_algebraic_groups2022.pdf":
        "https://www.jmilne.org/math/Books/iAG2022.pdf",
    "ch03_delpadrone_mazza2005.pdf":
        "https://www.numdam.org/item/10.1016/j.crma.2005.07.010.pdf",
    "ch03_katz_messing1974.pdf":
        "https://web.math.princeton.edu/~nmk/old/katzmessing.pdf",
    "ch03_procesi2021v3.pdf":
        "https://arxiv.org/pdf/2011.10820v3",
    "ch03_milne2022_errata.html":
        "https://www.jmilne.org/math/Books/iagerrata2022.html",
}


def fetch(item):
    name, url = item
    path = out / name
    if not path.exists():
        request = Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urlopen(request, timeout=45) as response:
            data = response.read()
        if name.endswith(".pdf") and not data.startswith(b"%PDF"):
            raise ValueError(f"Not a PDF: {url}")
        path.write_bytes(data)
    data = path.read_bytes()
    return {"file": name, "bytes": len(data), "sha256": sha256(data).hexdigest()}


if __name__ == "__main__":
    with ThreadPoolExecutor(max_workers=4) as executor:
        futures = [(name, executor.submit(fetch, (name, url)))
                   for name, url in sources.items()]
        for name, future in futures:
            try:
                print(future.result())
            except Exception as error:
                print({"file": name, "fetch_status": "failed",
                       "reason": str(error)})
