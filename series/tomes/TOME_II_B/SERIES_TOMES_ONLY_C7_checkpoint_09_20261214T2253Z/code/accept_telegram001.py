"""Verify the first authorized source telegram without overwriting old sources.

Retrieve the raw attachment from the recorded Drive file if absent; original
bytes remain outside the deliverable. This script makes only evidence/queue
records and never certifies or admits its mathematical statements.
"""
from pathlib import Path
from datetime import datetime,timezone
import csv,hashlib,json,zipfile
R=Path(__file__).resolve().parents[1];B=R.parent
U=B/'source_updates/TOME_II_B_in_001'
Z=U/'FIRST_VERSION_II_cp26_to_cp30.zip'
E=U/'extracted'
OLD=B/'source/draft/HEXAGON_SERIES_II_MOTIVES_2_checkpoint_26_20261205T1021Z'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(Z)=='84890eed95e880b66f29a210d06ff47c456021bfd4b6d857b881b2987e25d4e6'
with zipfile.ZipFile(Z) as z:assert z.testzip() is None
with (E/'MANIFEST.tsv').open() as f:rows=list(csv.DictReader(f,delimiter='\t'))
assert len(rows)==193
out=[]
for x in rows:
    q=Path(x['path']);assert not q.is_absolute() and '..' not in q.parts
    new=E/q;old=OLD/q
    assert new.stat().st_size==int(x['bytes']) and sha(new)==x['sha256']
    oldhash=sha(old) if old.exists() else ''
    out.append(dict(path=str(q),new_bytes=x['bytes'],new_sha256=x['sha256'],old_sha256=oldhash,
        version_relation=('same bytes' if oldhash==x['sha256'] else 'changed current text') if oldhash else 'new relative to exact original path',
        incoming_manifest_classification=x['new_or_changed'],
        current_source='telegram001 overlay at the exact relative path',
        review_state='pending statement and provenance reconciliation; no automatic mathematical admission'))
with (R/'records/TELEGRAM_001_SOURCE_VERSION_QUEUE.tsv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=out[0].keys(),delimiter='\t');w.writeheader();w.writerows(out)
now=datetime.now(timezone.utc).isoformat()
receipt=dict(number='001',kind='SOURCE',accepted_utc=now,
 sender_recorded='Series session: Claude Opus5.5, effort max; telegram dated2026-12-05 14:57UTC',
 message_drive_id='1ZYVxfUZToJRGsvNESXY9SkZo_G_Z_2Fu',
 attachment_drive_id='195uvgVWyEp0d5Nl46rk71DXLcvRgCYju',
 target_folder_id='1mEpCYL_gM5fhmFLo8XxhxAUV8VFn0hj7',
 source_zip_sha256=sha(Z),source_zip_bytes=Z.stat().st_size,manifest_members_verified=len(out),crc_passed=True,
 supersedes='Current versions of the same relative paths under the first-version checkpoint26 draft; original source bytes preserved separately.',
 affected_subjects=['incidence and heights','Lefschetz algebras','lifting cycles','local cycles','new findings and aggregate records'],
 incorporation='Source overlay accepted; enriched per-file queue saved. New mathematical obligations and inherited check events require exact version-aware census. No new proof or admission inferred.',
 original_files_inside_deliverable=False,
 queue_sha256=sha(R/'records/TELEGRAM_001_SOURCE_VERSION_QUEUE.tsv'))
(R/'records/TELEGRAM_001_ACCEPTANCE.json').write_text(json.dumps(receipt,indent=2)+'\n')
with (R/'records/TELEGRAMS.tsv').open('a') as f:
    f.write(now+'\t05\tPRO_SOURCES/TELEGRAMS/TOME_II_B\tTarget folder now present; read SOURCE001 and its attachment;193manifest members and CRC verified; newer source overlay accepted, exact mathematical census pending.\t001\n')
with (R/'PROGRESS_LEDGER.md').open('a') as f:
    f.write('\n## '+now+' — incoming source001 accepted\n\nThe permitted target folder is now present. SOURCE001 supplies193 new/changed text files from the earlier book session through checkpoint30. The attachment manifest and CRC were verified. Newer exact-path versions are current sources; older bytes and their proof hashes remain preserved. A separate version queue tracks incidence/heights, Lefschetz algebras, cycle lifting, local cycles and aggregate findings/check records. Their new results are obligations; they receive no automatic proof status. Last accepted incoming number:001.\n')
print(json.dumps(receipt,indent=2))
print('Changed/new TeX units:',*[x['path'] for x in out if x['path'].endswith('.tex')],sep='\n')
