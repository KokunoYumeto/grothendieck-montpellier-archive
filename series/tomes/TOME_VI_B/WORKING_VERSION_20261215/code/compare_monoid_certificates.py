"""Compare complete labelled orbit representatives, not just numeric totals."""
from pathlib import Path
import csv,json,hashlib
from datetime import datetime,timezone
B=Path(__file__).resolve().parents[1]
a=B/'records/residue/BASE_TABLES.tsv';b=Path('/tmp/SERIES_BOOK_VI/independent_monoids_review/classes.tsv')
if not b.is_file():b=B/'records/independent_monoids_review/classes.tsv'
def read(p):
 with p.open() as f:return list(csv.DictReader(f,delimiter='\t'))
x=read(a);y=read(b)
def sig(r):return (r.get('order',r.get('n')),r.get('canonical',r.get('row_major_zero_unit')),r['orbit'])
X=set(map(sig,x));Y=set(map(sig,y))
assert len(X)==len(x)==len(y)==len(Y)==273
assert X==Y,(len(X-Y),len(Y-X))
for r in x:
 t=next(q for q in y if sig(r)==sig(q))
 assert (r['principal_ideal']=='rectangular')==(not t['G'])
 assert int(r['group_order'])==len(t['G']) or r['principal_ideal']=='rectangular'
assert not (X-{next(iter(X))})==Y
data=dict(at=datetime.now(timezone.utc).isoformat(),who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; root',count=len(Y),hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in [a,b]},result='Exact equality of order, unit-fixed canonical table and orbit size. The exceptional row agrees; on each other row the order of the group agrees. Removing a class spoils equality.',scope='Numerical comparison only. We do not assume the same choice of idempotent, side, or proof.')
(a.parent/'BASE_COMPARISON.json').write_text(json.dumps(data,indent=2)+'\n')
print(data)

