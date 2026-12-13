"""Reproduce the recorded root primary-PDF fetches outside the deliverable tree.

Written after the original HTTP fetches, to preserve the method and exact
inputs using standard-library HTTP. This is not a new reading event. A download
does not certify a proof. EGA/SGA/FGA supplied LaTeX is never downloaded here.
"""
from pathlib import Path
import argparse
import hashlib
import json
import urllib.request

R=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser()
parser.add_argument('--destination',type=Path,required=True)
parser.add_argument('--keys',nargs='*')
args=parser.parse_args()
destination=args.destination.resolve()
assert destination != R and R not in destination.parents, 'External sources must stay outside the deliverable'
sources=json.loads((R/'records/CH03_BLOCH_CLASSICAL_PRIMARY_ROOT_CONTINUATION.json').read_text())['sources']
destination.mkdir(parents=True,exist_ok=True)
for source in sources:
    if args.keys and source['key'] not in args.keys:
        continue
    name=Path(source['path_outside_deliverable']).name
    path=destination/name
    if not path.exists():
        with urllib.request.urlopen(source['url'],timeout=60) as response:
            data=response.read()
        assert data.startswith(b'%PDF'), 'Response is not a PDF'
        assert hashlib.sha256(data).hexdigest()==source['sha256'], 'Source bytes changed; preserve and inspect separately'
        path.write_bytes(data)
    digest=hashlib.sha256(path.read_bytes()).hexdigest()
    assert digest==source['sha256'], 'Existing source bytes differ'
    print(json.dumps({'key':source['key'],'path':str(path),'sha256':digest,
                      'bytes':path.stat().st_size,'reading_claim':False}))
