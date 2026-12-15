#!/usr/bin/env python3
"""Acquire identified formal-moduli and divided-power sources, not reading credit."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
import hashlib
import importlib.util
import json
import urllib.request

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('acquire_formal', HERE / 'fetch_formal_primary_sources_01.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
OUT = HERE.parent / 'records/FORMAL_PRIMARY_ACQUISITION_02.json'
PDFS = [
    ('LT1966', 'https://www.numdam.org/article/BSMF_1966__94__49_0.pdf'),
    ('LAZARD1955', 'https://www.numdam.org/article/BSMF_1955__83__251_0.pdf'),
]

if __name__ == '__main__':
    if OUT.exists():
        raise SystemExit('This immutable acquisition receipt already exists.')
    with ThreadPoolExecutor(max_workers=2) as pool:
        results = list(pool.map(module.fetch, PDFS))
    url = 'https://stacks.math.columbia.edu/tag/07H4'
    r = {'source_id': 'STACKS_07H4', 'requested_url': url,
         'started_at_utc': datetime.now(timezone.utc).isoformat(),
         'scope': 'Acquisition only; covers section containing Tag07H5 and preceding definition.'}
    try:
        with urllib.request.urlopen(url, timeout=45) as response:
            data = response.read()
            r.update(response_url=response.url, http_status=response.status,
                     content_type=response.headers.get('Content-Type'))
        dest = module.CACHE / 'STACKS_07H4.html'
        dest.write_bytes(data)
        r.update(status='downloaded', local_path=str(dest), bytes=len(data),
                 sha256=hashlib.sha256(data).hexdigest())
    except Exception as exc:
        r.update(status='unavailable in this acquisition attempt', error=str(exc))
    r['finished_at_utc'] = datetime.now(timezone.utc).isoformat()
    results.append(r)
    OUT.write_text(json.dumps({'worker': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_B',
                               'sources': results}, indent=2, ensure_ascii=False) + '\n')
    print(json.dumps([{'source_id': x['source_id'], 'status': x['status'],
                       'sha256': x.get('sha256')} for x in results], indent=2))
