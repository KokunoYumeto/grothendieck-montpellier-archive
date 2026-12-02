#!/usr/bin/env python3
"""Record observed checkpoint storage outcomes without changing checkpoint ZIPs."""
import datetime
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
reports = root / 'reports'
now = datetime.datetime.now(datetime.timezone.utc).isoformat()
path = reports / 'CHECKPOINTS.json'
records = json.loads(path.read_text())
four = next(x for x in records if x['number'] == 4)
four['persistence'] = 'not saved persistently: Library quota; Drive connector size limit; browser sign-in required'
four['save_attempts'] = four['save_attempts'][:3] + [
    {'attempt': 4, 'route': 'connected Google Drive default root',
     'outcome': 'Automatic approval rejected upload because destination ownership and authorization had not been established. No upload occurred.'},
    {'attempt': 5, 'route': 'connected Google Drive explicit verified owner-only root',
     'outcome': 'After read-only ownership/permissions verification, upload failed before action invocation with HTTP 413: 208662037 bytes exceeds connector limit 104857600 bytes. No file was created.'},
    {'attempt': 6, 'route': 'browser capability inspection only',
     'outcome': 'Google Drive displayed its ordinary sign-in screen. No credentials were requested or entered and no upload was attempted. The page was preserved for a possible later authenticated continuation.'}
]
four['save_checked_utc'] = now
five = next(x for x in records if x['number'] == 5)
five.update({
    'bytes': 263707735,
    'sha256': '0ccc0b22cadeaaf1cc505a654e9264bd9071a1aaf13a1ab8b3d4a41101858f2b',
    'persistence': 'local ZIP complete; no successful persistent-save receipt',
    'save_checked_utc': now,
    'save_attempts': [{'attempt': 1, 'route': 'unmodified trusted Library helper',
        'outcome': 'Library write did not complete successfully; do not retry. No successful receipt or local Library identity was returned. Account quota had already been confirmed full during checkpoint04.'}],
    'alternative_status': 'The ZIP exceeds the observed Drive connector limit. Browser upload requires authentication; no upload was attempted there.'
})
path.write_text(json.dumps(records, indent=2) + '\n')

readme = root / 'README.md'
text = readme.read_text()
start = text.index('Numbered `ARCHIVE_READERS_2_checkpoint_<NN>.zip` files')
end = text.index('\n\n', start)
paragraph = '''Numbered `ARCHIVE_READERS_2_checkpoint_<NN>.zip` files were created separately at the requested 45-minute intervals; `reports/CHECKPOINTS.json` records their actual persistence status. Checkpoints 01–03 have confirmed Library save receipts. Checkpoint 04 (208,662,037 bytes) and checkpoint 05 (263,707,735 bytes) remain intact locally, without a successful persistent-save receipt. Library storage was confirmed full. Automatic approval initially rejected a Drive upload because destination ownership and authorization had not been established; read-only metadata then verified an owner-only My Drive root. The explicit upload to that destination failed before invocation because the connector accepts at most 104,857,600 bytes. The browser alternative reached an ordinary Google sign-in screen; no authentication or browser upload occurred. Checkpoint 05 was created on 2 December 2026 at 15:02:48 UTC, and its own trusted Library save attempt also failed. No existing user file or earlier checkpoint was deleted to make space. Earlier checkpoint ZIPs are never overwritten, renamed, deleted, or nested inside later checkpoints. The final ZIP retains the deliverables and work documentation, not earlier ZIP containers, the attached input archive, runtime packages, or disposable probe builds. Restoring a work session requires a retained checkpoint together with the original supplied package; final compilation from the delivered edition TeX files needs only the dependencies described above.'''
readme.write_text(text[:start] + paragraph + text[end:])

decisions = reports / 'root_OPEN_DECISIONS.md'
text = decisions.read_text()
text = text.replace('Checkpoint ZIPs are created at 45-minute intervals, persisted under new names,',
    'Checkpoint ZIPs are created at 45-minute intervals, with durable saves attempted under new names,')
old = 'The fourth timed checkpoint was created at the required 180-minute boundary. Its Library save returned no successful receipt; subsequent metadata lookup did not show it, and its local file has no Library identity. The ZIP is retained locally, with the failure recorded in CHECKPOINTS.json. The uncertain write was not repeated, avoiding duplicate or conflicting writes; the earlier three saved checkpoints remain intact. This save failure does not certify or interrupt the remaining editorial and PDF work.'
new = 'The fourth timed checkpoint was created at the required 180-minute boundary. Its first Library save returned no successful receipt; subsequent metadata lookup did not show it, and its local file had no Library identity. The ZIP was retained locally while the remaining editorial and PDF work continued. Later confirmed failures and the permitted alternative checks are recorded chronologically below and in CHECKPOINTS.json; the earlier three saved checkpoints remain intact.'
assert old in text
text = text.replace(old, new)
text += '''\n## Final durable-save limitations\n\nThe first connected Drive upload was rejected by automatic approval because ownership and authorization of the destination were not established. The rejection permitted read-only checks to establish a safe destination. Those checks showed a single owner permission on My Drive. A subsequent call named that verified private parent explicitly, but the connector rejected the 208,662,037-byte checkpoint before invocation because its maximum is 104,857,600 bytes. No file or sharing change resulted. The browser alternative reached the Google sign-in page and would require user-provided authentication; no credential request or upload was made while the artifact work continued. This is a storage limitation, not a successful durable save.\n\nThe fifth checkpoint was created at the required 225-minute boundary under a new immutable filename. Its trusted Library save attempt failed without a receipt. It is also larger than the observed Drive connector limit. The earlier saved checkpoints and all local ZIPs remain untouched. No existing user file is deleted, no checkpoint is overwritten, and no authorization or size limit is bypassed. The complete final deliverable is prepared and verified despite these external storage limits; persistence outcomes must be reported honestly rather than inferred from a local download link.\n'''
decisions.write_text(text)

progress = reports / 'CHECKPOINT_PROGRESS.md'
text = progress.read_text()
text += '''\n## Checkpoint 05 — 225 minutes\n\nAll 32 final editions have completed successful two-pass builds. The all-PDF audit passes: 6,719 physical PDF pages, 40,642 of 40,642 required source-mark instances covered, no overfull diagnostics above 2pt, no missing characters, and no ink outside the sheets. Root's final AR10 and AR12 reviews are complete; the last AR148 English full review was being completed. All translation and source-integrity checks remain frozen and complete. The checkpoint ZIP was created at the scheduled time with 263,707,735 bytes and SHA-256 `0ccc0b22cadeaaf1cc505a654e9264bd9071a1aaf13a1ab8b3d4a41101858f2b`. Its Library save failed. The complete persistence chronology is in CHECKPOINTS.json; only checkpoints 01–03 have confirmed durable save receipts.\n'''
progress.write_text(text)
print('Recorded observed persistence status; no ZIP was altered.')
