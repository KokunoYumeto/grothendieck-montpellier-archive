"""Read only selected statement and scan IDs in the window in c2_expand_change.py."""
from pathlib import Path
from datetime import datetime,timezone
import csv,json
D=Path(__file__).resolve().parent
root=D.parents[3]
for v in csv.DictReader((root/'input/B/index/ENTRIES_TOME.tsv').open(),delimiter='\t'):
    if v['source']!='SA32' or v['eid'] not in {'E:SA32:A-C-SA32-100'+str(n) for n in (188,189,190,191,195,196,197)}:continue
    q=json.loads(v['text'].strip().rstrip(','))
    assert q['cote']=='157-2' and any(j in range(178,195) for j in q['scans'])
    print(v['eid'],q['scans'],q['statement'])
print(datetime.now(timezone.utc).isoformat())
