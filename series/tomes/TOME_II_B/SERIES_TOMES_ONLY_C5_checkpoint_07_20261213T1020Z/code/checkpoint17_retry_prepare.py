"""Record the failed scheduled save and recovery evidence before its lossless retry."""
from datetime import datetime, timezone
from pathlib import Path
import hashlib,json

root=Path(__file__).resolve().parents[1]
out=root/'records/CHECKPOINT_17_RETRY_DECISION.json';assert not out.exists()
now=datetime.now(timezone.utc)
old=json.loads((root/'records/CHECKPOINT_17_CONSTRUCTION_STATE.json').read_text())
observed={}
expected=dict(old['master_sha256'])
expected.update({n+'.pdf':r['sha256'] for n,r in old['pdfs'].items()})
for p,h in expected.items():
 actual=hashlib.sha256((root/p).read_bytes()).hexdigest();assert actual==h
 observed[p]={'sha256':actual,'matches_recorded_checkpoint17_state':True}
lost=Path('/dev/shm/tome_ii_b_checkpoints/TOME_II_B_checkpoint_17.zip');assert not lost.exists()
record={'recorded_utc':now.isoformat(),'checkpoint_ordinal':17,
 'initial_due_utc':'2026-12-06T00:03:25.421807+00:00',
 'initial_candidate':{'path':str(lost),'bytes':571626877,'files':3487,
  'sha256':'3c1ba1431ffd77edf896bcf5f72226a9fba2c026fa9acde6a99a496ed35530ab',
  'verification_observed_before_failure':'2026-12-06T00:05:02.857646+00:00; every member CRC/SHA/size passed; zero nested or unlisted members',
  'upload_result':'definitive pre-upload failure: exceeds536870912-byte limit; no LibraryID returned',
  'current_state':'Lost when the execution environment restarted and /dev/shm and /tmp returned empty; not deleted, renamed or overwritten by this run.'},
 'persistent_predecessor':{'checkpoint':16,'library_file_id':'libfile_fde3_f-f064897786708191a934db0e7464201d_c6789dc4b4d481919ad633aabe6d84d0','sha256':'013ed3c09f6967a61e7fbbfb9fc1fcaff1ebdb281f9668d16b88582d1186a89a'},
 'observed_workspace_preservation':observed,
 'scope_of_recovery_claim':'The work tree remained available. Listed hashes and required current files were checked. The lost archive was not recovered byte-for-byte, and surviving work was not rolled back to16.',
 'options':['Repeat deflate and exceed the known limit','Omit required visual records or earlier notes','Use lossless ZIP-LZMA for the complete current work'],
 'decision':'Retry the still-unsaved scheduled checkpoint17 as one complete ZIP-LZMA archive in a fresh physical directory. It includes the current work and this failure record. The refreshed snapshot is disclosed; it is not falsely called the identical lost snapshot.',
 'reason':'The scheduled save failed before upload. Completing that save protects the work without an extra checkpoint or an omission of required evidence.',
 'benchmark':'records/CHECKPOINT_17_COMPRESSION_BENCHMARK.json',
 'new_archive_path':'/dev/shm/tome_ii_b_checkpoint17_retry/TOME_II_B_checkpoint_17.zip',
 'next_checkpoint_policy':'Ordinal18 no sooner than45minutes after the observed successful17 save; earlier durable checkpoints untouched.',
 'no_extra_checkpoint':True,'no_prior_archive_intentionally_deleted_renamed_or_overwritten':True,
 'last_accepted_telegram':'003','fresh_listing':'records/CHECKPOINT_17_RETRY_TELEGRAM_LISTING.json'}
with out.open('x') as f:json.dump(record,f,indent=2);f.write('\n')
with (root/'OPEN_DECISIONS.md').open('a') as f:
 f.write(f'\n## {now.isoformat()} — Complete the scheduled checkpoint17 after the upload limit and mount loss\n\nCase: the verified571626877-byte candidate was rejected before upload by the536870912-byte limit. Before a smaller representation could be made, the execution environment restarted and its temporary mounts returned empty. The workspace survives; five master hashes and both PDF hashes exactly match the recorded checkpoint17 state. Earlier durable checkpoints remain untouched. Options: repeat a known oversize encoding; omit required evidence; or use lossless ZIP-LZMA for all current deliverables. Decision: the third option, supported by the compression benchmark. This completes still-unsaved ordinal17 with a disclosed refreshed snapshot; it is not an unscheduled new checkpoint or a claim to have reproduced the lost archive bytes. A new physical directory prevents accidental overwrite. Full evidence: records/CHECKPOINT_17_RETRY_DECISION.json. Apply the same rule to definitive pre-upload failures: preserve surviving candidates, disclose any refresh forced by loss, verify every member, and save exactly one successful scheduled checkpoint.\n')
with (root/'REPORT.md').open('a') as f:
 f.write(f'\n## {now.isoformat()} — Scheduled checkpoint17 retry\n\nThe original candidate passed full verification but was rejected before upload for exceeding the limit. The environment subsequently lost its temporary mounts. Current masters and PDFs retain the exact recorded hashes; the working tree and post-candidate worker submissions survive. The complete current work will be saved as outstanding ordinal17 with lossless ZIP-LZMA. No visual or mathematical records are omitted. The original hash, failed response, recovery comparisons, benchmark and decision are retained. The eleventh hourly review records substantive proof progress and schedules the next review at01:15UTC. The tome remains INCOMPLETE.\n')
with (root/'records/HOW_THE_RUN_WORKED.md').open('a') as f:
 f.write(f'\n## {now.isoformat()} — Direct parity check for the central quotient\n\nAfter reading v7, the root opened Amini–Huh–Larson v2 Corollary1.11 and its explicit complex extension on p24. This suggested using the parity pieces directly. The two odd signs in Hermitian symmetry cancel, and (-1)^{{k(k-1)/2}}=(-1)^i for k=2i or2i+1. Both pieces have the exact complex Lefschetz convention. The actual kernel quotient and inherited pairing agree with §4.3 and Lemma4.7. This removes an auxiliary Hodge construction from that step while retaining the genuine lower-weight induction hypothesis. Detailed source-informed audit: records/derivations/ch04_root_central_quotient_parity_audit_2026-12-06.md. It is not a fresh S2 reproof and was not sent to the clean worker.\n')
with (root/'TOME_II_B_checkpoint_17_out.md').open('a') as f:
 f.write(f'\n## Addendum at the actual retry, {now.isoformat()}\n\nThe first candidate exceeded the upload limit and was definitively not saved. A subsequent environment restart lost its temporary mounts, including that candidate. The working tree survives with five master and both PDF hashes matching the recorded state. This outstanding scheduled checkpoint is retried using lossless ZIP-LZMA and includes current work and the full failure/recovery record. Its byte identity is a refreshed snapshot. No earlier durable checkpoint was changed.\n\nRoot has now read all quaternionic v6/v7 arguments and opened Amini–Huh–Larson v2 Corollary1.11, its complex extension, and the exact central quotient/pairing. Direct even/odd complex-module checks supply the signs without auxiliary Hodge doubling. The full theorem remains under deep audit and a new wholly statement-only worker has started. The eleventh review records the completed first three Chapter4 proof/integration gates and the smaller incidence gate. Inventory:9725 rows; events:18551. Next review01:15UTC on6December. A fresh telegram listing still contains only001–003.\n')
print(json.dumps({'recorded_utc':now.isoformat(),'recovery_hashes_verified':len(observed),'checkpoint':17,'completion_status':'INCOMPLETE'},indent=2))
