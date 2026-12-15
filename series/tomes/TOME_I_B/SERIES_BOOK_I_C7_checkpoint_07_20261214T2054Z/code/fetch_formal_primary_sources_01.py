#!/usr/bin/env python3
"""Fetch identified primary sources to scratch; record acquisition, never reading."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import hashlib
import json
import urllib.request

ROOT = Path('/workspace/scratch/318630248380')
CACHE = ROOT / 'work/tome_b_formal_primary'
OUT = ROOT / 'SERIES_BOOK_I/TOME_I_B/records/FORMAL_PRIMARY_ACQUISITION_01.json'
SOURCES = [
    ('BK2016', 'https://www.numdam.org/article/AIF_2016__66_2_521_0.pdf'),
    ('KATZ1977', 'https://www.numdam.org/article/AST_1977__41-42__55_0.pdf'),
    ('KATZ1981', 'https://web.math.princeton.edu/~nmk/old/divcongCartier.pdf'),
    ('BKY2017', 'https://link.springer.com/content/pdf/10.1007/s00209-016-1783-x.pdf'),
]

def fetch(item):
    key, url = item
    started = datetime.now(timezone.utc).isoformat()
    result = {'source_id': key, 'requested_url': url, 'started_at_utc': started,
              'scope': 'Acquisition only; no reading or theorem validation implied.'}
    try:
        request = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(request, timeout=45) as response:
            data = response.read()
            result['response_url'] = response.url
            result['http_status'] = response.status
            result['content_type'] = response.headers.get('Content-Type')
        result['bytes'] = len(data)
        result['sha256'] = hashlib.sha256(data).hexdigest()
        if not data.startswith(b'%PDF'):
            raise ValueError('Response was not a PDF; no source file accepted.')
        dest = CACHE / f'{key}.pdf'
        dest.write_bytes(data)
        result['local_path'] = str(dest)
        try:
            import fitz
            doc = fitz.open(dest)
            result['pages'] = len(doc)
            parts = [f'\n===== PDF PAGE {i + 1} =====\n' + p.get_text(sort=True)
                     for i, p in enumerate(doc)]
            text_path = CACHE / f'{key}.txt'
            text_path.write_text(''.join(parts))
            result['text_path'] = str(text_path)
            result['text_sha256'] = hashlib.sha256(text_path.read_bytes()).hexdigest()
            result['extraction'] = 'Text layer only; no OCR or interpretation.'
        except Exception as exc:
            result['extraction_error'] = str(exc)
        result['status'] = 'downloaded'
    except Exception as exc:
        result['status'] = 'unavailable in this acquisition attempt'
        result['error'] = f'{type(exc).__name__}: {exc}'
    result['finished_at_utc'] = datetime.now(timezone.utc).isoformat()
    return result

if __name__ == '__main__':
    if OUT.exists():
        raise SystemExit('Receipt already exists; refusing to overwrite this acquisition.')
    CACHE.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(max_workers=4) as pool:
        results = list(pool.map(fetch, SOURCES))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({'worker': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_B',
                               'sources': results}, indent=2, ensure_ascii=False) + '\n')
    print(json.dumps([{'source_id': r['source_id'], 'status': r['status'],
                       'pages': r.get('pages'), 'sha256': r.get('sha256'),
                       'error': r.get('error')} for r in results], indent=2))
