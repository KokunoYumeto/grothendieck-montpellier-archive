"""Run the unchanged supplied checker after preserving its previous quote output."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, shutil, subprocess, sys

root=Path(__file__).resolve().parents[1]
source=root.parent/'source'
checker=source/'tools/tome_done.py'
out=root/'records/CHECKPOINT21_CHECKER_FINAL_RECEIPT.json'
assert not out.exists()
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
old=root/'QUOTE_CANDIDATES.tsv'
backup=root/'records/history/ch04_quote_candidates_before_checkpoint21_final.tsv'
assert not backup.exists()
shutil.copyfile(old,backup)
inputs={p:sha(root/p) for p in ['TOME.tex','TOME.pdf','TOME.log','TOME_WITH_HIS_TEXT.pdf','TOME_WITH_HIS_TEXT.log','INVENTORY.tsv','CHECK_EVENTS.tsv','LIBRARY_LINKS.tsv','QUOTE_REVIEW.tsv']}
before=sha(checker)
started=datetime.now(timezone.utc).isoformat()
run=subprocess.run([sys.executable,str(checker),str(source)],cwd=root,capture_output=True,text=True)
log=root/'logs/tome_done_checkpoint21_final.txt'
assert not log.exists()
log.write_text(run.stdout+run.stderr)
assert sha(checker)==before
receipt={'started_utc':started,'completed_utc':datetime.now(timezone.utc).isoformat(),
         'source_checker':str(checker),'source_checker_sha256':before,
         'source_checker_unchanged':True,'returncode':run.returncode,
         'result':run.stdout.strip().splitlines()[-1] if run.stdout.strip() else '',
         'log':str(log.relative_to(root)),'log_sha256':sha(log),'inputs':inputs,
         'quote_candidates_before_sha256':sha(backup),'quote_candidates_after_sha256':sha(old),
         'qualification':'A mechanical complete result does not certify the full tome. The first line of REPORT.md remains INCOMPLETE; Chapter 4 and later chapters retain their recorded gates.'}
out.write_text(json.dumps(receipt,indent=2)+'\n')
assert (root/'REPORT.md').read_text().splitlines()[0]=='INCOMPLETE'
print(run.stdout+run.stderr)
print(json.dumps(receipt,indent=2))
