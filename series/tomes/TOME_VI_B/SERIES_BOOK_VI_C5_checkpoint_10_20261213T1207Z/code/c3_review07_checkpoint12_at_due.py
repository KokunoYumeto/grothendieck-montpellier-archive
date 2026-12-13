#!/usr/bin/env python3
"""One root-owned due process: Review07, then CP12 paused-live stream.
Preparation/installing this file does not run either operation.
GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C3, TOME_VI_B.
"""
from datetime import datetime,timezone
from pathlib import Path
import hashlib,json,subprocess,sys,time
B=Path(__file__).resolve().parents[1]
assert B.name=='TOME_VI_B' and Path(__file__).resolve().parent==B/'code', 'Install the reviewed source in code before running it.'
P=B/'records/C3_REVIEW07_CP12_PREPARATION'
DUE=datetime(2026,12,12,14,18,51,tzinfo=timezone.utc)
SOFT=datetime(2026,12,12,14,17,45,tzinfo=timezone.utc)
HARD=datetime(2026,12,12,14,18,30,tzinfo=timezone.utc)
ATTR='GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C3, TOME_VI_B'

def now():return datetime.now(timezone.utc)
def sha(path):
 with Path(path).open('rb') as stream:return hashlib.file_digest(stream,'sha256').hexdigest()
def write_once(name,data):
 with (P/name).open('x') as stream:stream.write(json.dumps(data,indent=2)+'\n')
def validate_pause():
 path=P/'WRITERS_PAUSED.json';receipt=json.loads(path.read_text())
 assert receipt['all_active_writers_paused'] is True
 assert datetime.fromisoformat(receipt['scheduled_cut_utc'])==DUE
 assert datetime.fromisoformat(receipt['soft_pause_utc'])==SOFT
 assert datetime.fromisoformat(receipt['requested_pause_utc'])==HARD
 paused=datetime.fromisoformat(receipt['at_utc']);assert paused.tzinfo is not None and paused<=now()
 expected=set(receipt['expected_active_writers']);acks=receipt['acknowledgments']
 assert 'root' in expected and len(expected)==len(acks)
 assert {item['worker'] for item in acks}==expected
 for item in acks:
  at=datetime.fromisoformat(item['actual_pause_utc']);assert at.tzinfo is not None and at<=paused
  assert item['evidence'].strip() and item['owned_processes_running']==[]
  assert item['pending_file_writes'] is False
 assert receipt['only_permitted_cut_process'].strip()
 return receipt,sha(path)

def run_script(name,log_name):
 path=B/'code'/name;log=P/log_name;started=now()
 with log.open('x') as stream:
  result=subprocess.run([sys.executable,str(path)],cwd=B,stdout=stream,stderr=subprocess.STDOUT)
 return dict(script='code/'+name,script_sha256=sha(path),started_at_utc=started.isoformat(),
     finished_at_utc=now().isoformat(),scheduled_at_utc=DUE.isoformat(),
     start_delay_seconds=(started-DUE).total_seconds(),exit_code=result.returncode,
     stdout_log=str(log.relative_to(B)),stdout_log_sha256=sha(log))

def main():
 # Fail safely rather than silently overwrite or restart a prior partial run.
 for name in ('ORCHESTRATION_STARTED.json','REVIEW_EXECUTION.json','EXECUTION.json','FAILURE.json','STREAM_EXECUTION.json','STREAM_FAILURE.json'):
  assert not (P/name).exists(), 'Prior execution evidence exists: '+name
 assert not (B/'records/C3_REVIEW_07').exists(), 'Review07 already exists; preserve it.'
 assert not (B/'records/C3_CHECKPOINT_12').exists(), 'CP12 already exists; preserve it.'
 preparation=json.loads((P/'PREPARATION.json').read_text())
 for name,digest in preparation['installed_script_hashes'].items():
  assert sha(B/'code'/name)==digest, 'Installed script differs: '+name
 print('Waiting for joint Review07/CP12 due14:18:51UTC and actual writer acknowledgments; soft pause14:17:45, hard pause14:18:30.',flush=True)
 soft_notice=hard_notice=False
 while now()<DUE or not (P/'WRITERS_PAUSED.json').exists():
  if now()>=SOFT and not soft_notice:
   print('Soft pause reached: root collects actual acknowledgments; review/checkpoint have not started.',flush=True);soft_notice=True
  if now()>=HARD and not hard_notice:
   print('Hard pause reached: all ordinary writers/processes must stop; complete acknowledgment receipt still required.',flush=True);hard_notice=True
  time.sleep(0.25)
 receipt,pause_hash=validate_pause();started=now()
 write_once('ORCHESTRATION_STARTED.json',dict(attribution=ATTR,scheduled_at_utc=DUE.isoformat(),
     actual_started_at_utc=started.isoformat(),start_delay_seconds=(started-DUE).total_seconds(),
     soft_pause_utc=SOFT.isoformat(),hard_pause_utc=HARD.isoformat(),writer_pause_sha256=pause_hash,
     writers_paused_at_utc=receipt['at_utc'],expected_active_writers=receipt['expected_active_writers'],
     sequence=['formal Review07','CP12 paused-live stream and CRC/payload verification'],
     all_writers_must_remain_paused=True))
 try:
  review=run_script('c3_review07.py','REVIEW_EXECUTION.stdout.log')
  if review['exit_code']:
   write_once('REVIEW_EXECUTION.json',dict(review,attribution=ATTR,status='FAILED',writers_must_remain_paused=True))
   raise RuntimeError('Review07 failed; no checkpoint was started. Preserve all partial evidence.')
  R=B/'records/C3_REVIEW_07';report=json.loads((R/'REVIEW.json').read_text())
  assert report['review']==7 and datetime.fromisoformat(report['scheduled_at_utc'])==DUE
  assert DUE<=datetime.fromisoformat(report['at_utc'])<=now()
  seal_lines=(R/'RECORD_SHA256SUMS').read_text().splitlines()
  for line in seal_lines:
   digest,name=line.split(None,1);assert sha(R/name.strip())==digest
  for item in json.loads((R/'INPUT_HASHES.json').read_text()):
   assert sha(B/item['path'])==item['sha256'], 'Reviewed input changed: '+item['path']
  assert sha(P/'WRITERS_PAUSED.json')==pause_hash
  review.update(attribution=ATTR,status='COMPLETE',review_json_sha256=sha(R/'REVIEW.json'),
      review_seal_sha256=sha(R/'RECORD_SHA256SUMS'),review_seal_entries=len(seal_lines),
      inventory_unchanged=True,checkpoint_started=False,decision=report['decision'],
      next_review_due_utc=report['next_review_due_utc'])
  write_once('REVIEW_EXECUTION.json',review)
  print('Review07 completed and sealed; beginning CP12 at its actual post-review time.',flush=True)
  checkpoint=run_script('c3_snapshot12.py','c3_snapshot12.py.stdout.log')
  if checkpoint['exit_code']:raise RuntimeError('CP12 failed; keep all writers paused and preserve partial stream/logs.')
  completion=json.loads((P/'STREAM_EXECUTION.json').read_text())
  assert completion['checkpoint']==12 and completion['exit_code']==0
  assert completion['payload_hashes_match'] is True and completion['all_writers_held_paused'] is True
  assert completion['independent_copy'] is False
  assert sha(P/'WRITERS_PAUSED.json')==pause_hash
  write_once('EXECUTION.json',dict(attribution=ATTR,status='COMPLETE',scheduled_at_utc=DUE.isoformat(),
      actual_started_at_utc=started.isoformat(),finished_at_utc=now().isoformat(),
      review=review,checkpoint=checkpoint,stream_execution_sha256=sha(P/'STREAM_EXECUTION.json'),
      writer_pause_sha256=pause_hash,independent_copy=False,checkpoint_is_additional_formal_review=False,
      next_checkpoint_due_utc='2026-12-12T15:03:51+00:00',next_review_due_utc='2026-12-12T15:18:51+00:00',
      release='Root must collect this success, preserve post-stream receipts in the reassembly helper, and explicitly release the writer pause.'))
  print('Review07 and CP12 finished. Root may release writers only after collecting and checking this success.',flush=True)
 except BaseException as error:
  write_once('FAILURE.json',dict(attribution=ATTR,at_utc=now().isoformat(),error=repr(error),
      writers_must_remain_paused=True,partial_outputs_preserved=True,
      scope='No automatic retry, overwrite, early second review, or silent writer resumption. Root diagnoses the preserved failure.'))
  raise

if __name__=='__main__':main()
