from pathlib import Path
from datetime import datetime,timezone
import csv, json, hashlib
base=Path(__file__).resolve().parent
original=base.parents[3]/'input/B/index/ENTRIES_TOME.tsv'
inventory=base.parents[1]/'INVENTORY.tsv'
ids=['E:SA32:A-C-SA32-'+str(n) for n in range(100171,100187) if n!=100174]
rows={r['source_id']:r for r in csv.DictReader(inventory.open(),delimiter='\t') if r['source_id'] in ids}
with (base/'STATEMENTS.tsv').open('w') as f:
    write=csv.writer(f,delimiter='\t',lineterminator='\n')
    write.writerow(['row','id','cote','scans','lines','items','statement'])
    for r in csv.DictReader(original.open(),delimiter='\t'):
        if r['eid'] not in rows: continue
        src=json.loads(r['text'].rstrip(','))
        inv=rows[r['eid']]
        assert src['statement']==inv['source_title']
        write.writerow([inv['row_id'],r['eid'],src['cote'],str(src['scans']),str(src['lines']),str(src['items']),src['statement']])
print(datetime.now(timezone.utc).isoformat(),len(rows),hashlib.sha256(original.read_bytes()).hexdigest())
