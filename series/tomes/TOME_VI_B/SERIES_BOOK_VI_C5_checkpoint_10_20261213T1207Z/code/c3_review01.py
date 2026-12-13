#!/usr/bin/env python3
"""The first scheduled C3 review; never modify the original completion gate."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json

B = Path(__file__).resolve().parents[1]
R = B / 'records/C3_REVIEW_01'
NOW = datetime.now(timezone.utc)
DUE = datetime(2026, 12, 12, 8, 18, 51, tzinfo=timezone.utc)
assert NOW >= DUE, 'This is a scheduled review, not an early milestone review.'
R.mkdir(exist_ok=False)
ATTR = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C3, TOME_VI_B'

def read(p):
    with p.open(newline='') as f:
        z = csv.DictReader(f, delimiter='\t')
        return z.fieldnames, list(z)

def write(name, fields, rows):
    with (R/name).open('w', newline='') as f:
        z = csv.DictWriter(f, fieldnames=fields, delimiter='\t', lineterminator='\n')
        z.writeheader(); z.writerows(rows)

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

fields, rows = read(B/'INVENTORY.tsv')
baseline = B/'records/C3_RECOVERY/cp10_before_xvi/INVENTORY.tsv'
_, old = read(baseline)
old = {r['row_id']:r for r in old}
source = [r for r in rows if r['source']=='index']
assert len(source)==4623
is_open = lambda r: any(s in r['status'].lower() for s in ('open', 'partial'))
pending = [r for r in source if not r['status'].strip()]
opened = [r for r in source if is_open(r)]
determinate = [r for r in source if r['status'].strip() and not is_open(r)]
allstates = [dict(r, review_state=('pending individual adjudication' if not r['status'].strip() else r['status'])) for r in rows]
write('ALL_ROW_STATES.tsv', fields+['review_state'], allstates)
write('ALL_OPEN_ROWS.tsv', fields+['review_state'], [r for r in allstates if not r['status'].strip() or is_open(r)])
write('PENDING_ORIGINAL_ROWS.tsv', fields, pending)
gatefields = ['review','row_id','source_id','status','label','strongest_recorded_gate','components','movement_this_review']
gates = []
for r in opened:
    changed = r['status'] != old[r['row_id']]['status'] or r['reason'] != old[r['row_id']]['reason']
    gates.append(dict(review=NOW.isoformat(),row_id=r['row_id'],source_id=r['source_id'],status=r['status'],label=r['printed_label'],strongest_recorded_gate=r['reason'],components=r['printed_components'],movement_this_review=('Current revalidation and printed criterion; no unrestricted solution claimed.' if changed else 'Inherited gate unchanged; not counted as new movement.')))
write('GATES.tsv', gatefields, gates)
changes = [r for r in source if r['status'] != old[r['row_id']]['status']]
write('SOURCE_STATUS_CHANGES.tsv', ['row_id','before','after','place','reason'], [dict(row_id=r['row_id'],before=old[r['row_id']]['status'],after=r['status'],place=r['place'],reason=r['reason']) for r in changes])
cf, checks = read(B/'CHECK_EVENTS.tsv')
currentchecks = [r for r in checks if 'SERIES_BOOK_VI_C3' in r['who']]
write('C3_CHECK_EVENTS_AT_REVIEW.tsv', cf, currentchecks)
pendingids = {r['row_id'] for r in pending}
pendingchecks = [r for r in currentchecks if r['original_statement_id'] in pendingids]
write('CHECKED_PENDING_ROWS.tsv', cf, pendingchecks)
_, statements = read(B/'STATEMENT_STATUS.tsv')
report = dict(at_utc=NOW.isoformat(),scheduled_at_utc=DUE.isoformat(),active_start_utc='2026-12-12T05:18:51+00:00',attribution=ATTR,review=1,current_tome='TOME_VI_B',tome_a_opened=False,baseline=dict(path=str(baseline.relative_to(B)),sha256=sha(baseline)),inventory_sha256=sha(B/'INVENTORY.tsv'),counts=dict(original=4623,determinate=len(determinate),open_or_partial=len(opened),pending=len(pending),source_status_changes=len(changes),statement_status_rows=len(statements),current_session_check_events=len(currentchecks),check_events_for_still_pending_original_rows=len(pendingchecks)),movement=dict(a=bool(changes),b=True,c=bool(currentchecks),d='The two new XVI open scopes record a precise checked criterion under the relative axiom. No claim that an inherited general open problem was solved.'),excluded_from_movement=['restoration and unpacking','source inventory alone','provenance and gates','builds and visual checks','checkpoint packaging and transfers'],no_movement_streak_before=0,no_movement_streak_after=0,decision='Continue Tome B; original completion checker remains the completion gate. Tome A stays unopened.',next_review_due_utc='2026-12-12T09:18:51+00:00')
assert changes and pendingchecks, 'Expected recorded mathematical movement must be evidenced.'
(R/'REVIEW.json').write_text(json.dumps(report,indent=2)+'\n')
text = f'''# First formal C3 progress review

Scheduled: {DUE.isoformat()}. Recorded: {NOW.isoformat()}.

Attribution: {ATTR}.

Decision: continue Tome B. The consecutive no-movement count remains zero.
The next formal review is due at 09:18:51 UTC. Tome A is unopened.

There are {len(determinate)} determinate original source entries, {len(opened)}
open or partial entries, and {len(pending)} pending entries, out of 4623.
Exactly {len(changes)} original source statuses differ from the independently
verified restoration baseline. Every current row is captured in ALL_ROW_STATES.tsv;
ALL_OPEN_ROWS.tsv includes undecided rows as well as mathematically open rows.
GATES.tsv records the strongest current proved reduction and remaining issue for
every original source row marked open or partial, without counting an unchanged
inherited gate as new progress.

Movement (a) is evidenced by SOURCE_STATUS_CHANGES.tsv. Movement (b) comprises
the revalidated and integrated Chapter 46 material and its finite-group extension,
the new NET section, Chapter 47, the path/subdivision section in Chapter 4, and
Chapter 48. Their exact admissions and printed scopes are in the dated records.
Movement (c) is evidenced centrally: {len(pendingchecks)} current-session events
still concern original entries pending at review time. FIRST seals and post-seal
source-exposed checks remain distinguished. Their existence is not an inventory
admission. Restoration, source preparation, production, attribution and this
checkpoint do not count as mathematical movement.

The broad size, accessibility, reconstruction, spectral-kernel and localizer
questions retain their explicit unresolved gates. No unrestricted resolution or
human proof certificate is claimed. Finished pieces are being integrated within
this review period; sections still undergoing required comparison or typesetting
remain explicitly in progress.
'''
(R/'REVIEW.md').write_text(text)
for p in (B/'PROGRESS_LEDGER.md', B.parent/'PROGRESS_LEDGER.md'):
    with p.open('a') as f:
        f.write('\n## C3 formal review 01 — '+NOW.isoformat()+'\n\n'+text.split('Decision: ',1)[1]+'\n')
print(json.dumps(report,indent=2))
