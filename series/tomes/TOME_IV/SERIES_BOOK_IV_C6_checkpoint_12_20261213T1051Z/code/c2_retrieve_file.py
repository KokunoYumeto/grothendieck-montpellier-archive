"""Stream an authenticated Drive file reference; never record its signed URL."""
import datetime
import hashlib
import json
import os
from pathlib import Path
import sys
import urllib.request

data = json.load(sys.stdin)
path = Path(data['path'])
path.parent.mkdir(parents=True, exist_ok=True)
tmp = path.with_name(path.name + '.download')
digest = hashlib.sha256()
size = 0
try:
    with urllib.request.urlopen(data['download_url'], timeout=60) as source, tmp.open('wb') as target:
        while True:
            block = source.read(1024 * 1024)
            if not block:
                break
            target.write(block)
            digest.update(block)
            size += len(block)
    if size != data['expected_size']:
        raise ValueError('size mismatch')
    if data.get('sha256') and digest.hexdigest() != data['sha256']:
        raise ValueError('SHA-256 mismatch')
    os.replace(tmp, path)
    receipt = {'utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
               'file': path.name, 'size': size, 'sha256': digest.hexdigest(),
               'source': data['source'], 'verified': True}
    path.with_name(path.name + '.receipt.json').write_text(json.dumps(receipt, indent=2) + '\n')
    print(json.dumps(receipt))
except Exception as error:
    print(json.dumps({'file': path.name, 'error_type': type(error).__name__}))
    sys.exit(1)
