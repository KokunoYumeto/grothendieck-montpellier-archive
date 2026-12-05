# TOME_II_A external audit: reproducible operations

Worker: GPT-6 Astra (OpenAI), ChatGPT Pro mode, inherited effort setting not exposed; TOME_II_A / sources, 5 December 2026.

These are source-retrieval and screening operations, not mathematical tests. The fetch manifest records the original retrieval's SHA-256 values. Rerunning against mutable pages may produce different hashes.

## Source retrieval and hashes

The following Python code is the same operation used for retrieval. The output files belong in scratch, outside the deliverable archive.

```python
from pathlib import Path
import urllib.request, hashlib, json, concurrent.futures, datetime

root = Path('/workspace/scratch/0e748bc84120')
out = root / 'external_sources'
out.mkdir(exist_ok=True)
sources = [
    ('DuZhao2026', 'https://arxiv.org/pdf/2611.37653'),
    ('LeZuevsky2026', 'https://arxiv.org/pdf/2612.02526v1'),
    ('ZhangStacky2026', 'https://arxiv.org/pdf/2610.28149'),
    ('ZhangHN2026', 'https://arxiv.org/pdf/2609.27089'),
    ('ZhangDomino2026', 'https://arxiv.org/pdf/2607.26323'),
    ('ALRCSPrism2026', 'https://people.mpim-bonn.mpg.de/scholze/analytic_prismatization.pdf'),
    ('AlpogeRemark2026', 'https://alpo.ge/remark.pdf'),
    ('SutherlandOriginal2026', 'https://math.mit.edu/~drew/grh/'),
    ('SutherlandShort2026', 'https://math.mit.edu/~drew/shortgrh/'),
    ('OpenAIEffort2026', 'https://developers.openai.com/api/docs/guides/reasoning'),
    ('AnthropicEffort2026', 'https://platform.claude.com/docs/en/build-with-claude/effort'),
]

def fetch(item):
    key, url = item
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=25) as f:
            data = f.read()
            final_url = f.url
        path = out / (key + ('.pdf' if data.startswith(b'%PDF') else '.html'))
        path.write_bytes(data)
        return dict(key=key, url=url, resolved_url=final_url,
                    local_path=str(path), size=len(data),
                    sha256=hashlib.sha256(data).hexdigest(),
                    fetched_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
                    status='fetched')
    except Exception as exc:
        return dict(key=key, url=url, status='fetch failed', error=str(exc))

with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
    records = list(pool.map(fetch, sources))
for record in records:
    print(record['key'], record['status'], record.get('size'), record.get('sha256'))
```

Result of this initial batch: all eleven URLs fetched. Later source attribution added the documents listed in `EXTERNAL_FETCHES.json`; that manifest is authoritative for the complete retrieval list, exact hashes and locators used. The Alpöge hash matches the attachment byte for byte. The Elkies Pfaffian page was opened successfully through the web service, but its direct byte fetch returned HTTP 403; the manifest records that failure without a fabricated hash.

## RH screening

```python
from pathlib import Path
import csv, re

root = Path('/workspace/scratch/0e748bc84120/source')
entries = list(csv.DictReader((root / 'index/ENTRIES_TOME.tsv').open(), delimiter='\t'))
names = list(csv.DictReader((root / 'RH_AND_AFTER/ours/NAMES_RH.tsv').open(), delimiter='\t'))
ids = {r['eid'] for r in entries}
exact = [r for r in names if r['eid'] in ids]
pattern = re.compile(r'Riemann hypothesis|Dirichlet.{0,30}GRH|\bGRH\b|Alp[oö]ge', re.I)
broad = [r for r in entries if pattern.search(r['text'])]
print(len(entries), len(exact), len(broad))
```

Observed output: `6897 2 10`. Full match contexts and source locations are in `EXTERNAL_RH_MATCHES.json`.

## Literature-screening strings

The queries included exact titles and the strings `prismatic cohomology`, `crystalline cohomology`, `Dieudonné`, `p-curvature`, `prismatization`, and `de Rham-Witt`, with searches restricted to the period through 5 December 2026 where a date filter was used. Search results were followed to primary sources. Secondary aggregators were used as discovery leads only. A 3 December seminar announcement was not treated as a proved theorem.

For overlap screening, the index text was searched case-insensitively for `minimal subcomplex` (0), `Hodge homotopy` (0), `F-gauge` (7), `Nygaard` (0), `domino` (0), `prismatic Herr` (0), and `rational analytic prismatization` (0). These counts test literal text only. They are not a semantic novelty check. The seven F-gauge hits concern derived crystalline objects for finite flat groups and enriched reconstruction, mainly cote 8, scans 002–018.

The PDFs were opened in the web retrieval service and read locally with `pypdf.PdfReader`, extracting the first four pages for the two Zhang classification papers and the stated pages for the other papers. No extracted text is included in deliverables.

## CT9 attribution follow-up

The follow-up read `BLIND_STATEMENTS_FIRST.md` and searched for the quotient pairing `C(f dg)`, exact-differential duality, the Pfaffian normalization, characteristic-two theta characteristics, imperfect conics and Cartier–Frobenius duality. Exact title searches were followed to original PDFs. The opened source/statement matches are recorded in `EXTERNAL_CT9_ATTRIBUTION.md`. No inference of novelty is made from absent search matches.

The independent boundary-pairing derivation was completed in `BOUNDARY_BLIND_SOURCES.md` before exposure to the supplied proof files. Later, the search found the established Mehta–Srinivas duality through Pine's arXiv:2610.28464. That source exposure is an attribution step subsequent to the derivation, not part of the blind check.

For scanned pages the audit used `pdftoppm` and viewed the resulting images: Grothendieck Nice1970 PDF page 3 (printed p.433), Serre Mexico1958 PDF pages 13 and 17 (printed pp.36 and 40), and Mehta–Srinivas1987 PDF page 5 (printed p.194). These scratch images are not deliverable content.

Tong's preprint and published copy were both opened. The initial conventions and §1.2 standing assumptions allow p=2, and §1.2.2 explicitly invokes Proposition1.2.1.1 there. A search of the full text for odd-characteristic conventions did not reveal a restriction applicable to §1.2.1. The record therefore qualifies the word `alternée` at that exact location; it does not challenge the main theorems or infer the absence of an erratum from a bounded search.
