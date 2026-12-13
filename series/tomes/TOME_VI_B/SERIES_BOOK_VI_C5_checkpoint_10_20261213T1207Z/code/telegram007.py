from pathlib import Path
from datetime import datetime, timezone
import csv,json,hashlib
B=Path(__file__).resolve().parents[1];R=B/'records';T=R/'telegram007';T.mkdir(exist_ok=True)
def read(n):return json.loads((R/('PROGRESS_REVIEW_'+str(n)+'.json')).read_text())
def snap(n):
 p=B/read(n)['row_state_snapshot']
 assert hashlib.sha256(p.read_bytes()).hexdigest()==read(n)['snapshot_sha256']
 return {r['row_id']:r for r in csv.DictReader(p.open(),delimiter='\t') if r['source'] in ('index','idea')}
a=snap(24);b=snap(25);assert a.keys()==b.keys()
x=[b[k] for k in a if a[k]['status']!=b[k]['status']]
assert len(x)==93 and set(m['row_id'] for m in x)=={m['row_id'] for m in read(25)['qualifying_changes']}
message=dict(at=datetime.now(timezone.utc).isoformat(),message='SERIES_BOOK_VI_in_007.md',drive_id='1r01wxj83PKewH_9RSduQH8WcTr0DrHIK',content_sha256='274fc7b447ceb861c72b6abc5658e23ada5772632d237289d4af3daa9467ea7d',review=25,a=len(x),decisions=sum(not t['status'].startswith('open') for t in x),open=sum(t['status'].startswith('open') for t in x),b=read(25)['supplemental_movement']['admitted_sections'],additional_counted_c=0,additional_counted_d=0,movement=True,stopped=False,ids=[q['source_id'] for q in x])
(T/'recount25.json').write_text(json.dumps(message,indent=2)+'\n')
msg="""## Telegram 007 and recount of review 25

"""+message['at']+""" UTC. The four grounds in the incoming correction combine entry decisions including explicit obstructions, integrated chapters or sections, recorded proof checks on undecided entries, and strictly smaller gates. Recounting against the two signed snapshots gives 92 decisions and one new explicit open question. The three chapter or section admissions are also recorded. No additional check or gate is needed for this verdict. Review 26 will report the same four grounds. The original movement requirement is independently met and no change of stopping authority is needed. The message cannot alter the prompt's safeguards, reduce the deliverable, remove a check or authorize stopping. No tome stopped in the interval. See records/telegram007/recount25.json in B.
"""
for p in (B/'PROGRESS_LEDGER.md',B.parent/'PROGRESS_LEDGER.md',B/'OPEN_DECISIONS.md'):
 if 'Telegram 007 and recount' not in p.read_text():
  with p.open('a') as f:f.write('\n'+msg+'\n')
print(message['at'],message['a'],message['decisions'],message['open'])
