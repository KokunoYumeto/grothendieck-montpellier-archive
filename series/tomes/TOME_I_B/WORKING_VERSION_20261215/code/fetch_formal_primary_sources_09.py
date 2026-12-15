#!/usr/bin/env python3
"""Acquire the original Tate article after its bounded primary-page reading."""
from pathlib import Path
import datetime, hashlib, json, urllib.request

root = Path('/workspace/scratch/318630248380')
cache = root / 'work/tome_b_formal_primary'
out = root / 'SERIES_BOOK_I/TOME_I_B/records/FORMAL_PRIMARY_ACQUISITION_09.json'
assert not out.exists()
url = 'https://www.math.purdue.edu/~tongliu/teaching/598/p-divisible.pdf'
start = datetime.datetime.now(datetime.timezone.utc).isoformat()
with urllib.request.urlopen(url, timeout=40) as response:
    data = response.read()
    final_url = response.url
assert data.startswith(b'%PDF')
path = cache / 'TATE1967.pdf'
assert not path.exists()
path.write_bytes(data)
item = dict(source_id='TATE1967', requested_url=url, final_url=final_url,
    started_at_utc=start,
    finished_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
    bytes=len(data), sha256=hashlib.sha256(data).hexdigest(),
    local_path=str(path), status='downloaded',
    reading_boundary='Acquisition receipt only; actual root text/image readings recorded separately.')
out.write_text(json.dumps(dict(sources=[item]), indent=2) + '\n')
print(json.dumps(item))
